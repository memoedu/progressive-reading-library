# Kernel Selection, CUDA Graph 和 TMS

## 阅读前置卡

- 价值判断：低。节选对 GPU 显存卸载排障有具体价值，但与读者关注的知识管理、Agent 应用和教育科技工作流距离较远；核心 TMS 用法又被截断，不宜优先投入全文阅读。
- 信息密度判断：高。包含 profiler、CUDA Graph 捕获与重放、kernel 名称解释及 NCCL 显存管理代码，技术信息具体；但结构提示重复正文，且中段缺失、结尾代码残缺，降低了可直接使用程度。
- 是否继续阅读：2 概览与关键结论。适合先掌握三类显存的排查边界与关键示例；只有实际承担 PyTorch 训练、推理或 colocate 显存排障时，才值得进一步精读完整来源。

## 核心洞察

一、TMS 卸载要检查三类显存：使用 TMS 时，不能只看普通计算图显存，还需要检查 CUDA Graph 和 NCCL 通信组这三块是否都表现正常。
[正文跳转](#pr-0571d177c9f8)

二、通信组显存有独立管理路径：NCCL 通信额外占用的显存不在文中所述 TMS 的管理范围内。节选给出 slime 劫持并销毁通信组的处理方式，以及 NCCL 2.29.7、PyTorch 2.13 对应的 memory_stats、suspend 和 resume 接口示例；挂起前要求相关 rank 到达交接点、通信器操作完成，挂起期间不能使用该通信器通信。
[正文跳转](#pr-9aabed66e1c3)

三、样例内核名不能确定硬件：样例中的 sm80 标记不能据此确定实际 GPU 型号，名称带有 xmma 也不能直接认定使用了 Tensor Core；表中的 ffma 仅暗示 FP32 融合乘加指令路径。
[正文跳转](#pr-c669b7261a03)

---

## 正文

## 前言

最近一个月频繁遇到了 torch memory saver （简称 TMS）的问题，这个玩意儿在 colocate 算法中会经常遇到，今天就系统整理一下和它有关的上下游，做点技术博客。

TMS 是一个依赖 PyTorch 的 python 库，它提供了一组非常简单的接口，可以让当前 PyTorch 程序的变量暂时从 GPU 搬到 CPU 上，也就是我们常说的 offload。

不过，和多年前不一样，现代 PyTorch 程序实际占用的显存不仅有变量本身，还有 CUDA Graph，所以我打算从 kernel selection 开始讲讲。

## 一次 PyTorch 矩阵运算发生了什么

我们来看一段非常简单的矩阵乘法：

```python
import torch

x = torch.randn(512, 512, device="cuda")
w = torch.randn(512, 512, device="cuda")

y = x @ w
```

上面这一段程序，实际上会经历如下的几个步骤完成计算。

![图片](https://kirigaya.cn/api/storage/image/89bf70cd-4ae5-44d4-ab77-e3d46719efa9.webp)

顺带一提，CUDA 这种提交式的架构设计和我们在 [AI Infra 软核教程（三）通信原语与 NCCCL](https://kirigaya.cn/blog/article?seq=391) 中讲到的 NCCL 选择算法非常类似。如下图所示，这种提交式的异步设计模式在深度学习框架中很常见。

![图片](https://kirigaya.cn/api/storage/image/f04cb489-cf85-4c8f-baec-4e28e0f1183b.webp)

所以，我经常说，PyTorch 的本质就是 CUDA 和 NCCL 的前端胶水。当然，作为 PyTorch 社区的白金会员，华为也把 PyTorch 的某个版本变成了 CANN 和 HCCL 的前端胶水。

## Kernel Selection

GPU 在计算这段矩阵乘法时，并非直接计算“两个矩阵相乘”。不同规格的 GPU 可以采用不同的算法，让计算比“直接计算两个矩阵相乘”来得更加高效。比如使用 split-K 算法来完成矩阵计算，这可以增大矩阵计算的并行度，让更多的 GPU 单元参与运算。

大名鼎鼎的 OpenBLAS 数学库在 CPU 上做过类似的矩阵优化。当然，这是 intel 资助的项目，它内部含有大量针对不同规格的 CPU 和内存的条件编译。这也是为什么很多只懂数学的书呆子写的矩阵乘法永远不可能比 OpenBLAS 高效：你怎么可能考虑到所有不同规格的硬件呢？只有数学形式漂亮，不考虑实际工程要素，和废纸没什么区别。

而这种选择底层使用什么算法来完成基础运算的步骤就被称为 kernel selection，这与 CPU 或者是 GPU 无关。

NVIDIA 也开发了 CuBLAS 来满足 GPU 上矩阵计算的需求，CuBLAS 库也是 PyTorch 的矩阵运算的默认后端。

在 PyTorch 中，我们可以通过 torch 的 profiler 来方便地看到 kernel selection 实际选择的算法配置是什么样子的：

```python
import torch
from torch.profiler import ProfilerActivity, profile

x = torch.randn(512, 512, device="cuda")
w = torch.randn(512, 512, device="cuda")

# 排除输入创建产生的 GPU 工作
torch.cuda.synchronize()

with profile(
    activities=[ProfilerActivity.CPU, ProfilerActivity.CUDA],
) as prof:
    y = x @ w
    torch.cuda.synchronize()

# 只打印实际的 GPU 事件，避免和 aten::mm 等 CPU 事件混在一起
for event in prof.events():
    if event.device_type == torch.autograd.DeviceType.CUDA:
        print(
            f"kernel: {event.name}\n"
            f"time:   {event.device_time_total:.3f} us\n"
        )
```

我在随便找的某张卡上跑了一下，结果如下：

```
kernel: sm80_xmma_gemm_f32f32_f32f32_f32_nn_n_tilesize64x64x8_stage3_warpsize1x4x1_ffma_aligna4_alignc4_execute_kernel__5x_cublas
time:   10.272 us

kernel: sm80_xmma_gemm_f32f32_f32f32_f32_nn_n_tilesize64x64x8_stage3_warpsize1x4x1_ffma_aligna4_alignc4_execute_split_k_kernel__5x_cublas
time:   3.040 us
```

可以看到，上述简单矩阵运算被解析为下面的配置，通过两阶段的 split-K 运算完成了一次矩阵运算：

<a id="pr-c669b7261a03"></a>

| 名称片段 | 含义 |
| :--- | :--- |
| `sm80` | 面向 SM80 架构的 kernel 实现标记；不能据此确定实际 GPU 型号 |
| `gemm` | 通用矩阵乘法 |
| `f32...` | 表示 FP32 相关的数据与计算类型 |
| `tilesize64x64x8` | 内部矩阵分块配置，通常对应 $M,N,K$ 方向的 tile |
| `stage3` | 内部流水线阶段配置 |
| `ffma` | 暗示使用 FP32 融合乘加指令路径，不能因为名称有 `xmma` 就认定用了 Tensor Core |
| `...cublas` | cuBLAS 内部 kernel |

当然，PyTorch 并非所有操作后端都是走的 cuBLAS，一些深度学习强相关的算子会走 cuDNN，和大模型 transformer 相关的则会走 Flash Attention2 这个库，也有一些零零碎碎的操作是 PyTorch 自己的算子。

## CUDA Graph

从之前的流程图中，我们能看到，PyTorch C++（这也是实际上的 PyTorch 实现）需要先通过 cuBLAS 这一层，再走到 CUDA 来提交 kernel 任务。能不能一步到位，把上一步 cuBLAS 实际确定的底层 GPU 操作信息缓存下来，等到下一次直接使用、直接提交 kernel 呢？

这就是 CUDA Graph，一项从 CUDA 10.0 开始提供的功能。它原本是 C++ 库，PyTorch 提供了它的 python 封装，我们可以轻松在 python 中使用它：

```python
import torch

x = torch.randn(512, 512, device="cuda")
w = torch.randn(512, 512, device="cuda")

# 1. 预热：完成首次库初始化等准备工作
y = x @ w
torch.cuda.synchronize()

# 2. 捕获矩阵乘法
graph = torch.cuda.CUDAGraph()
with torch.cuda.graph(graph):
    y = x @ w

# 3. 执行捕获的图，结果写入 y
graph.replay()
torch.cuda.synchronize()

print(y)

# 4. 原地更新输入，然后再次执行
x.fill_(2.0)
graph.replay()
torch.cuda.synchronize()

print(y)
```

下图描述了使用 CUDA Graph 的第二次 graph.replay() 完成的计算，与之前不用 CUDA Graph 的区别：

![图片](https://kirigaya.cn/api/storage/image/05aab3db-31e5-45a5-91a5-62555a4eaea4.webp)

CUDA Graph 在目前的大模型训练和推理框架，比如 sglang 和 megatron 广泛使用。

需要注意，启用 CUDA Graph 需要占用额外的显存。为什么要提到这一点呢？你继续看就知道了。

## TMS

### 开启内存卸载的两种方法

我们在开头已经介绍过 TMS 是干啥的了，TMS 的使用方法一共有两种。一种是通过 TMS 本身提供的函数，基于

## 文章结构提示

- 前言
- 一次 PyTorch 矩阵运算发生了什么
- Kernel Selection
  - 排除输入创建产生的 GPU 工作
  - 只打印实际的 GPU 事件，避免和 aten::mm 等 CPU 事件混在一起
- CUDA Graph
  - 1. 预热：完成首次库初始化等准备工作
  - 2. 捕获矩阵乘法
  - 3. 执行捕获的图，结果写入 y
  - 4. 原地更新输入，然后再次执行
- TMS
  - 开启内存卸载的两种方法
    - 启动时已默认开启管理，不需要 with region()
  - TMS 的 hook mode
  - CUDA Graph 的卸载
    - 必须是 preload 模式，可以不设置，但是一定不能设置为 torch
    - 假设 x 已创建，相关算子已预热
  - 显存卸载的地点
    - 1. Pinned 内存
    - 2. 普通可分页内存
    - 3. 磁盘；不要放在 tmpfs / ramfs 上
    - 分别卸载到上面指定的目标
    - 分别恢复到 GPU
    - Pinned CPU 内存
    - Pageable CPU 内存
    - 磁盘
  - NCCL 通信组的显存
    - 所有相关 rank 已到达交接点，且该通信器上的操作已完成
    - 此时不能使用这个通信器进行通信
    - ……执行 rollout……

## 结尾节选

TMS_INIT_ENABLE_DISK_BACKUP=0 \
python train.py

<a id="pr-9aabed66e1c3"></a>

# 磁盘
LD_PRELOAD="$TMS_HOOK" \
TMS_INIT_ENABLE=1 \
TMS_INIT_ENABLE_CPU_BACKUP=0 \
TMS_INIT_ENABLE_DISK_BACKUP=1 \
TMS_DISK_BACKUP_DIR=/mnt/nvme/tms-backup \
python train.py
```

### NCCL 通信组的显存

在多机训练中，通信随时都会发生，现代 NCCL 通信结合 NVLS 让很多通信时的简单计算在传输的过程中顺便做了，提升了复杂集合通信的性能，但是也让这个环境的临时显存占用更加复杂和不透明。

> 对 NCCL 这部分内容不熟悉的朋友可以阅读我之前的文章 [AI Infra 软核教程（三）通信原语与 NCCL](https://kirigaya.cn/blog/article?seq=391)

这些 NCCL 通信中额外占用的显存是目前的 TMS 无法管理的，想要解决这个问题只能我们手动管理显存卸载时 NCCL 通信组的生命周期。

slime 是在 slime/utils/reloadable_process_group.py 中对 torch 的 dist 打了猴子补丁实现的，它通过补丁劫持了 torch.distributed 下全部的通信函数，集中管理他们的通信组。需要卸载显存时，除了使用 TMS 的 pause 卸载 TMS 能管得到显存外，还会通过销毁全部劫持通信组，强制释放它们占用的显存来实现。

NCCL **2.29.7** 正式加入了一个新功能，那就是可以控制 NCCL 通信组的显存，并在 PyTorch 2.13 版本中对这些功能进行了绑定，暴露了 python 接口：

```python
import torch
import torch.distributed as dist

pg = dist.group.WORLD  # 也可以换成 Megatron 的某个原生子组
device = torch.device("cuda", torch.cuda.current_device())

backend = pg._get_backend(device)
print(backend.memory_stats())

# 所有相关 rank 已到达交接点，且该通信器上的操作已完成
backend.suspend()

# 此时不能使用这个通信器进行通信
# ……执行 rollout……

backend.resume()
```

<a id="pr-0571d177c9f8"></a>

想要用 TMS，需要注意普通计算图显存、CUDA Graph 和 NCCL 通信组这三块是否都表现正常。