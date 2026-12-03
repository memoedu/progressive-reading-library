# 复积分、柯西定理与留数定理｜Complex Integration, Cauchy's Theorem, and the Residue Theorem

## 阅读前置卡

- 价值判断：高。以微小贡献求和、参数化及向量场解释串联复积分，并进一步推导 Cauchy's theorem、Cauchy integral formula 与 Residue theorem；兼顾直观、条件与应用，具有较高学习价值。
- 信息密度判断：高。正文持续引入定义、计算方法、定理条件和推导，覆盖路径依赖、功与通量、轮廓变形和留数计算；虽有重复流程图及赞助段，实质数学内容仍较密集。
- 是否继续阅读：4 精细阅读。适合精细阅读：参数化中的增量转换、共轭向量场的作用、定理适用条件和轮廓方向都影响后续论证；实积分应用还留下需自行完成的极限证明与留数计算。

## 核心洞察

一、实积分统一于微小贡献求和：Real integration 的两种常见解释是图像下方的面积，以及从 a 延伸到 b、以 $f(x)$ 为密度函数的长杆质量。两者都对微小贡献求和：矩形条的高度为 $f(x)$、宽度为 dx，其面积贡献为 $f(x) dx$；小杆的密度为 $f(x)$、长度为 dx，积分将各小杆的质量相加。积分符号是拉长的 s，表示求和。
[正文跳转](#pr-2689ad168224)

二、复积分必须指定有向路径：Complex integration 延续微小贡献求和的思想，将被积函数换成复函数，并将 dx 换成微小复增量 dz；在长杆解释中，密度以及小杆长度的对应物现在都取复数值。在实数线上，从 a 到 b 只有一个方向；复平面中的直线与不同曲线则可以连接相同端点，沿不同曲线积分可能得到不同结果，因此必须指定路径，而不只是端点。有向路径称为 contour，以 gamma 表示；闭合路径可用特殊积分符号标示，只要正确指定 gamma，普通积分符号也足够。
[正文跳转](#pr-3c2ad42ae664)

三、参数化将复积分化为实参数积分：直接对所有 dz 的贡献求和符合定义，但效率不高。Direct parameterisation 寻找将实区间映到复路径的函数 phi，使路径从 phi of a 走到 phi of b，参数 x 对应的函数值为 f of phi of x。在 z 为 $φ(x)$ 的参数化下，用 $φ'(x)$ 缩放 dx 得到 dz，从而将复积分表示为实区间上的积分；即使被积函数取复数值，也可以分开实部与虚部分别积分。
[正文跳转](#pr-ea61097f35c3)

四、以共轭值构造向量场：Pólya vector field 在复平面的每个点 z 处附上与 $f(z)$ 的共轭对应的向量。将 z 和函数写成实部与虚部后，向量的分量为 u 和 minus v，其中 u、v 都是 x、y 的函数。绘图时，即使只选取一些点，过长的向量也可能使图像杂乱，因此通常将向量长度标准化，并在需要时用颜色表示大小。
[正文跳转](#pr-03455d34b881)

五、方程对应零散度与零旋度：Pólya vector field 的 divergence 是偏导数之差，2D curl 是偏导数之和的负值。第一个 Cauchy-Riemann equation 等价于该向量场的 divergence 为零，第二个等价于其 2D curl 为零。因此，若 f 满足 Cauchy-Riemann equations，其 Pólya vector field 的 divergence 和 2D curl 均为零。
[正文跳转](#pr-03455d34b881)

六、共轭向量连接乘法与点积：将 integrand 和 dz 视为向量，分别令其辐角为 alpha 和 beta。复数相乘时模长相乘、辐角相加；Pólya vector $\overline{f(z)}$ 的辐角为负 alpha，因此它与 dz 的夹角 theta 对应 alpha 加 beta。
[正文跳转](#pr-cc720a4d97d0)

七、实部是沿路径做的总功：Euler's formula 将微小积分贡献分为余弦项和正弦项。实部是两个向量的模长之积乘以夹角余弦，即点积。把 $\overline{f(z)}$ 视为力、dz 视为位移，该点积就是微小位移上的功；沿 gamma 积分得到该向量场做的总功。
[正文跳转](#pr-0f8043823666)

八、虚部是穿过路径的总通量：dz 对应的法向量与 $\overline{f(z)}$ 的夹角为 $\frac{\pi}{2}-\theta$。利用 $\sin\theta = \cos\left(\frac{\pi}{2}-\theta\right)$，虚部的微小贡献可识别为共轭向量与该法向量的点积。把共轭向量场视为流体流动，这就是垂直于 dz 的速度分量所产生的通量；累加后得到穿过整条 contour 的总通量。
[正文跳转](#pr-875bd98df32b)

九、穿越方向可定性判断虚部：如果共轭向量场在几乎每一点都从左向右穿过有向路径 gamma，那么无需计算即可判断复积分的虚部为正。
[正文跳转](#pr-43fc7e73bc4f)

十、零功与零通量导出积分为零：设 gamma 是围住区域 D 的 closed contour。Green's theorem 将沿 gamma 的功与区域内 2D curl 的面积积分联系起来，divergence theorem 将穿过 gamma 的通量与区域内 divergence 的积分联系起来。如果 Cauchy-Riemann equations 在 D 内处处成立，且偏导数连续，那么 Pólya vector field 的 divergence 和 2D curl 均为零，总功与总通量也均为零。它们分别是复积分的实部和虚部，因此该积分为零。
[正文跳转](#pr-399ca2a0be2b)

十一、闭曲线条件需要精确表述：功与通量的推导给出了整体图景，但隐含若干假设。f 须在整个 U 上 holomorphic，gamma 须为 U 内的 piecewise smooth 闭曲线。一种版本要求 U 为 simply connected domain，即任意闭曲线都能连续收缩为一点；移除一点可能使围绕该点的闭曲线无法完全收缩，所举例子中的区域因此不再 simply connected。更一般的版本要求 U 为 open，且 gamma 为 homologous 0，即 gamma 关于 U 外任一点的 winding number 都为零。在这些条件下，沿 gamma 的积分为零，而不能仅要求 gamma 是 U 内任意闭曲线。
[正文跳转](#pr-5b31c9a5eeee)

十二、一点不全纯也会阻断定理适用：Cauchy's theorem 要求 f 在所要求的整个集合 U 上 holomorphic；即使仅有一个点不满足，该定理也不适用。倒数函数在通常复平面的 origin 处不 holomorphic。
[正文跳转](#pr-6ac0ecc700a2)

十三、两曲线之间全纯即可保持积分：若 f 在两条闭曲线之间的区域 holomorphic，且两条曲线同为 anticlockwise 或同为 clockwise，则它们的积分相等；全纯区域不必覆盖整个围成的内部区域。将相关的一段反向并应用 Cauchy's theorem，各段积分之和为零，再利用反向积分带来的负号，即得两条曲线积分相等，因此可以变形积分轮廓而不改变积分值。
[正文跳转](#pr-51d2c89793f1)

十四、由功与通量预测积分：对于绕原点逆时针行进的圆周，$1/z$ 的 Pólya vector field 处处垂直于轮廓，因此总功应当为零；它处处从路径左侧穿向右侧，因此通量应当为正。由此预测，该复积分应当是纯虚数，且虚部为正。
[正文跳转](#pr-8eb1475ac081)

十五、参数化算出圆周积分：以辐角 theta 参数化原点为圆心、半径为 r 的圆周，Phi 为 r 乘以角度的复指数；theta 从零到 two pi 时逆时针遍历圆周一次。将 $1/z$ 代入得到 $\frac{1}{re^{i\theta}}$，再乘以 $\varphi'(\theta)$，分母消去后被积函数只剩 i，因此积分为 $2\pi i$；这里的 anticlockwise orientation 很重要。
[正文跳转](#pr-5a70654b1eaf)

十六、半径改变而积分不变：绕原点的圆周轮廓依赖半径 r，但 $1/z$ 沿该轮廓的积分不依赖 r。对于两个不同半径的同向圆周，函数在覆盖两圆周之间空间的区域内是 holomorphic，因此 Cauchy's theorem 使两条圆周上的积分相等。
[正文跳转](#pr-e22960eff93a)

十七、平方倒数的功与通量相消：对于 reciprocal square，只要圆周轮廓围绕原点，半径并不重要。其 Pólya vector field 在上半周通常与行进方向一致，产生正功，在下半周通常与行进方向相反，产生负功，上下对称使总功为零；在右半周通常指向环外，产生正通量，在左半周通常指向环内，产生负通量，左右对称使总通量为零。因此，$1/z²$ 沿该圆周的复积分为零。
[正文跳转](#pr-3f21e781b2f0)

十八、源汇合并解释积分为零：对称性也能说明 1/z³ 的积分为零，但组合场提供了更一般的论证。将倒数场的平移副本作为源，将其负场的平移副本作为汇；包围两者的大闭曲线可变形成分别逆时针包围源、汇的两个圆环及连接路径。两个圆环积分互为相反数，连接路径往返贡献也相消，因此原积分为零，与源汇距离无关。叠加两场并在合并过程中适当缩放，可得到 1/z² 场，而积分始终保持为零。
[正文跳转](#pr-5deff439b665)

十九、合并论证推广至更高负幂：在右侧放置平移后的 1/z² 场，在左侧放置平移后的负场，合并并适当缩放可得到 1/z³ 场，同样的抵消论证使积分为零；重复此过程可推广至 1/z⁴ 及后续更高负整数幂。对 n 大于 1，需验证极限 $\lim_{z_0\to0}\frac{1}{2nz_0}\left(\frac{1}{(z-z_0)^n}-\frac{1}{(z+z_0)^n}\right)=\frac{1}{z^{n+1}}$，其中括号内两项表示相反场，$\frac{1}{2nz_0}$ 是缩放因子。该极限本质上是负幂函数的导数。
[正文跳转](#pr-dfcb5923f090)

二十、整数幂中只有负一次幂贡献：在本节逆时针绕原点一周的闭合轮廓上，1/z 的积分为 2πi；1/zⁿ 在整数 n 大于 1 时积分为零；非负整数幂全纯，由 Cauchy's theorem 知其积分也为零。因此整数幂中只有负一次幂项对积分有贡献。
[正文跳转](#pr-21c60420067f)

二十一、缩圈导出积分公式：设闭合轮廓围绕 a，且 f 在轮廓所围的整个区域内全纯；带有平移倒数因子的被积函数仅在 a 处可能不全纯。由 Cauchy's theorem，可将轮廓缩到 a 附近而不改变积分。小轮廓上的函数值接近 $f(a)$，可用它近似分子并作为常数提出积分，剩下的是平移到 a 的倒数函数积分。随着轮廓进一步缩向 a，近似成为等式，整理便得到 Cauchy integral formula。
[正文跳转](#pr-903de05f172f)

二十二、边界值确定内部每一点：柯西积分公式仅使用 f 在 gamma 上的函数值，却能确定 gamma 内部每一点的函数值，展示了 holomorphic functions 的 rigidity。
[正文跳转](#pr-472e41005a4a)

二十三、全纯函数可任意多次求导：对柯西积分公式中的 a 求导，先对 $\frac{1}{z-a}$ 因子求导，再对 $\frac{1}{(z-a)^2}$ 求导时引入因子 2；继续求导得到 n 阶导数的一般公式。因此，全纯函数可以任意多次求导，而且仅用 f 在 gamma 上的函数值就能计算其导数。
[正文跳转](#pr-23c08ec23fe8)

二十四、留数定理处理有限个奇点：Residue theorem 是计算闭合回路积分的一种通用方法。如果 f 在所需的整个区域内全纯，Cauchy's theorem 已经给出积分为零；这里考虑的是 f 仅可能在有限个点不全纯的情形，这些点称为 singularities。
[正文跳转](#pr-25cad6892fdc)

25、将积分分解到各奇点周围：将原闭合回路变形为分别围绕各个 singularities、彼此连接的较小逆时针回路，依次绕行并最终返回起点。由 Cauchy's theorem，连接这些回路的三角形回路积分为零，因此只剩下各奇点周围的回路积分。
[正文跳转](#pr-7a70b89bdcb8)

26、只有负一次幂贡献积分：将 $f(z)$ 在 a 周围展开为 Laurent series，绕该奇点的逆时针小环积分中，除负一次幂外，所有负整数幂项及非负整数幂项的积分都为零。因此积分为 2πi 乘以负一次幂系数 $c_{-1}$，该系数称为 a 处的 residue。展开要求 f 在以 a 为中心的一个环域内 holomorphic；这里所考虑的用途通常能满足这一假设。
[正文跳转](#pr-91002c3c8c36)

27、闭合积分归结为留数之和：在轮廓内仅有有限个非全纯点的情形下，将逆时针轮廓变形为各奇点周围的小环及连接回路。全纯区域内的连接回路积分为零，每个奇点小环贡献 2πi 乘以该处的 residue，因此原积分为 2πi 乘以轮廓所围各奇点的 residue 之和；这里轮廓必须沿逆时针方向遍历。
[正文跳转](#pr-fc213518188c)

28、展开函数并提取留数：计算 residue 通常最有效的方法是展开函数并提取负一次幂系数。求 $\operatorname{Res}_{e^{1/z}}(0)$ 时，将 $\frac{1}{z}$ 代入通常的指数函数幂级数；其中 $\frac{1}{z}$ 项的系数为 1，所以 residue 为 1。
[正文跳转](#pr-add24456ddc9)

29、Feynman 与 Paul 的积分较量：在 *Surely You're Joking, Mr Feynman* 的回忆中，Feynman 谈及实积分时曾声称，别人需要 contour integration 才能计算的任何积分，他都能用其他方法计算。据这段回忆，Paul 从一个自己知道答案的 complex function 出发，取出其实部、只留下复数部分，拆出一个极其复杂、只能通过 contour integration 计算的积分。Feynman 说 Paul 总是这样挫他的锐气，并称他非常聪明。
[正文跳转](#pr-25f6d2089725)

30、具体积分未知，另有构造尝试：没人知道 Feynman 指的是哪个积分。一个 Stack Exchange 讨论串尝试使用 Cauchy's integral formula 构造这样的积分；这种构造会产生看起来很复杂的积分，可能曾让 Feynman 束手无策。
[正文跳转](#pr-25f6d2089725)

31、用复指数处理余弦积分：对 $\int_{-\infty}^{\infty}\frac{\cos x\,dx}{x^2+1}$，直接用 z 替换 x 是自然的首次尝试，但经验上 cosine 在 complex integration 中通常不方便，因此改用 complex exponential 并取其实部。本例中，相应积分相等以 gamma 1 为实轴为条件；说明虚部为何自动为零，以及具体计算细节，留作练习。
[正文跳转](#pr-02130c19ccbc)

32、上半圆闭合后仍须证明趋零：先沿实轴从 −R 到 R，再沿上半圆逆时针返回 −R。被积函数的奇点为 $\pm i$，这里的闭合轮廓恰好只包围 i。由 Residue theorem，直线段与半圆段积分之和为 2πi 乘以 i 处的 residue。当 R 趋于无穷时，直线段积分趋于所需积分，本例的半圆段积分趋于零；确立这一趋零极限后，就只剩 residue 的计算。证明半圆段趋零及计算 i 处的 residue 均留作练习。
[正文跳转](#pr-a9c1ecbbc5e4)

---

## 正文

# Complex Integration、Cauchy's Theorem 与 Residue Theorem

- Real integration 及其 complex analogue

  - Real integration 有两种常见的解释。
    - 即 area under a graph。
    - 即 mass，对应一根 spanning from a to b 的长 rod，以 $f(x)$ 作为其 density function。

  - 两种解释都 sum 小的 contributions. <a id="pr-2689ad168224"></a>
    - 对于 area，每个 rectangular strip 都有 height $f(x)$ 和一个小的 width dx.
    - integral sums 这些 contributions $f(x) dx$.
    - ![实积分的矩形条求和](images/shot_00_00_55.png)
    - integration symbol 是一个 elongated s，表示 sum.

    - 对于这根 rod，integral sums 这些 masses，它们属于 small rods.
      - $f(x)$ represents density，位置在一个 point.
      - dx 是 length，它属于一根 small rod.

  - Complex integration 将 extends 这一关于 summing small contributions. <a id="pr-3c2ad42ae664"></a>
    - Replace 这个 integrand 为一个 complex function.
      - 在这个 rod interpretation 中，这意味着将 density 作为 complex-valued.
    - Replace dx 为 dz，即一个 small complex increment.
      - 这个 small rod 的 length 的 analogue 现在是一个 complex number.
    - Specify 一个 path，而不只是这些 endpoints.
      - 在这条 real line 上，从 a 到 b 只有一个 direction.
      - 在这个 complex plane 上，一个 straight path 和一些 curved paths 可以 connect 相同的 endpoints.
      - ![复平面中连接同一端点的不同路径](images/shot_00_02_47.png)
      - Integrating 沿着不同的 curves 可能给出不同的 results。
    - ```mermaid
      flowchart TD
      A["复平面中从 A 到 B 有不同路径"] --> B["沿不同曲线的积分可能不同"]
      B --> C["必须指定所取路径"]
      ```

    - Denote 这个 directed path 为 gamma.
      - 一个 directed path 被称为一个 contour.
      - 对于一个 closed contour，一个特殊的 integration symbol 可以 indicate 一个 closed loop.
      - 普通的 integration symbol 也足够，只要 gamma 被正确 specified。

- Direct parameterisation <a id="pr-ea61097f35c3"></a>
  - Summing 所有 dz contributions 直接 follows 这个 definition，但并不 efficient。
  - Integration 在一个 real interval 上即使其 integrand 是 complex-valued.
    - Separate 其 real and imaginary parts.
    - Integrate 每个部分，分别进行。
  - Find 一个 function phi，它将 maps 一个 real interval 到这个 complex path.
    - Finding phi 是一种 parameterisation.
    - 这个 path runs，起自 phi of a，止于 phi of b。
    - 在一个 real parameter x 处，对应的 function value 是 f of phi of x。
  - Convert 这个 real increment 为这个 complex increment.
    - Scale dx，以 $φ'(x)$ 来 obtain dz.
    - 在这个 parametrization 下，z 是 $φ(x)$.
    - 这个 scaling factor 将 dz 与 dx relating 的值是 $φ'(x)$.
    - 这将这个 complex integral represents 为一个 integral，其所在范围为一个 real interval.
    - ![参数化与复积分换元](images/shot_00_05_49.png)
  - ```mermaid
    flowchart TD
    A["寻找将实区间映到复路径的参数化 phi"] --> B["用 f 与 phi 的复合表示对应函数值"]
    B --> C["用 phi 的导数将 dx 缩放为 dz"]
    C --> D["将复积分表示为实参数积分"]
    D --> E["分别积分实部与虚部"]
    ```

- Pólya vector field <a id="pr-03455d34b881"></a>
  - 在 every point z 处（位于 complex plane），附上 vector，它对应于 conjugate，后者取自 $f(z)$.
    - 把 z 和该 function 写成 real and imaginary parts，得到一个 vector，其 components 为 u 和 minus v。
    - u 和 v 都是 functions，以 x 和 y 为自变量。
  - 显示该 field
    - 过长的 vectors 可能使 plot 显得杂乱，即使只选取一些 points.
    - 通常，vector lengths 会被 standardised.
    - 颜色可以表示 magnitude，在需要时使用。
  - ![波利亚向量场的绘制](images/shot_00_06_56.png)

  - Divergence, 2D curl，以及 Cauchy-Riemann equations
    - 该 divergence 对于这个 field 而言是一个 difference，其项为 partial derivatives.
    - 它的 2D curl 是 negative，作用于一个 sum，其项为 partial derivatives.
    - 第一个 Cauchy-Riemann equation 是 equivalent to zero divergence，针对该 Pólya vector field.
    - 第二个是 equivalent to zero 2D curl.
    - 如果 f satisfies the Cauchy-Riemann equations，则 divergence 和 2D curl（属于它的 Pólya vector field）均为 zero.
    - ![柯西—黎曼方程与散度、旋度](images/shot_00_08_08.png)
  - ```mermaid
    flowchart TD
    A["f 满足柯西—黎曼方程"] --> B["波利亚向量场的散度为零"]
    A --> C["波利亚向量场的二维旋度为零"]
    ```

- Complex integration 作为 work 和 flux

  - 进行 Integrate，从 a 到 b 沿 gamma，方法是 summing contributions 来自小 complex increments dz。

  - 将 integrand 和 dz 视为 vectors. <a id="pr-cc720a4d97d0"></a>
    - 令 argument 对于 function value 为 alpha，并令 argument 对于 dz 为 beta.
    - Multiplication multiplies their moduli 并且 adds their arguments.
    - 这个 Pólya vector $\overline{f(z)}$ 具有 argument $-\alpha$.
    - 这个 angle theta 位于 $\overline{f(z)} and dz$ 之间，是 difference，所涉及的两者是 beta 和 negative alpha: alpha plus beta.
    - ![共轭向量与路径增量的夹角](images/shot_00_09_38.png)

  - 这个 real part represents work. <a id="pr-0f8043823666"></a>
    - Euler's formula 将 contribution separates 为 cosine 和 sine terms.
    - Multiplying 这两个 magnitudes，它们是两个 vectors，再乘以其 cosine，对应于它们的 angle，得到它们的 dot product.
    - 把 $\overline{f(z)}$ 视为 force，并把 dz 视为 displacement.
      - 它们的 dot product 就是在那个小 work done 上的 displacement.
      - Integrating 给出 total work done，来自这个 field 沿着 gamma.

  - imaginary part 表示 flux. <a id="pr-875bd98df32b"></a>
    - 考虑这个 normal，它对应于 dz.
    - angle 位于那个 normal 与 $\overline{f(z)}$ 之间，是 $\frac{\pi}{2}-\theta$.
    - 使用 $\sin\theta = \cos\left(\frac{\pi}{2}-\theta\right)$ 可将这个 imaginary contribution 识别为一个 dot product.
    - 具体来说，它是一个 dot product，其对象是 $\overline{f(z)}$ 和这个 normal.
    - ![虚部对应的法向点积](images/shot_00_11_03.png)
    - 把 $\overline{f(z)}$ 视为 fluid flow.
      - Dotting 它与这个 normal 会得到 flux：fluid passing directly across dz，由其 velocity component normal 于 dz.

    - Summing 这些 contributions 会得到 total flux across 这个 contour.

  - 因此，这个 complex integral combines 沿 work 所在的 gamma 的部分作为其 real part，并将 flux across gamma 作为其 imaginary part。

  - ```mermaid
    flowchart TD
    A["沿 gamma 的复积分"] --> B["实部：共轭向量场沿路径做的总功"]
    A --> C["虚部：共轭向量场穿过路径的总通量"]
    ```

  - Qualitative example <a id="pr-43fc7e73bc4f"></a>
    - 如果这个 vector field crosses gamma 时在几乎 every point 都是 from left to right，那么这个 imaginary part 就是 positive，而无需 calculation。

- Cauchy's theorem

  - Work-and-flux derivation <a id="pr-399ca2a0be2b"></a>
    - 假设 gamma 是一个 closed contour，enclosing 一个 region D。
    - Green's theorem 将 work around gamma 与 area integral（其对象为 2D curl）联系起来。
    - 这个 divergence theorem 将 flux across gamma 与 integral（其对象为 divergence，范围为 enclosed region）联系起来。
    - 如果这些 Cauchy-Riemann equations 在 D 中 everywhere hold，且具有 continuous partial derivatives，那么 divergence 和 2D curl（均属于这个 Pólya vector field）都是 zero。
    - 沿着 Total work 所在的 gamma 的部分以及 total flux across gamma 因此都是 zero。

    - 由于这些是 real and imaginary parts（属于这个 complex integral），所以这个 integral 是 zero。
    - ![柯西定理的功与通量推导](images/shot_00_13_38.png)

  - ```mermaid
    flowchart TD
    A["D 内处处满足 CR 方程且偏导连续"] --> B["散度与二维旋度均为零"]
    B --> C["格林定理：沿闭曲线总功为零"]
    B --> D["散度定理：穿过闭曲线总通量为零"]
    C --> E["复积分的实部与虚部均为零"]
    D --> E
    ```

  - Conditions 的 precise formulation <a id="pr-5b31c9a5eeee"></a>

    - 假设 gamma 和 D 都位于一个更大的 set U 内，且 f 是 holomorphic，或 complex differentiable，在整个 U 上均如此。
    - 仅仅说 gamma 是任意一个 closed loop，位于 U 内，还不够精确。
    - 一种版本要求 $U$ 是一个 simply connected domain.
      - 任意一个 closed loop 都可以被 continuously shrunk 到一个 single point.
      - 移除一个 point 可能阻止一个 loop，它 surrounding 那个 point，使其无法 shrinking 完全。
      - ![移除一点后的非单连通区域](images/shot_00_14_52.png)
      - 在那个例子中，U minus the point 不是 simply connected.

    - 一个更一般的版本要求 U 是 open，并且 gamma 是 homologous 0.
      - For any point 在 $U$ 之外，这个 winding number 是 gamma 关于那个 point 的，必须为 zero.
    - 这两个版本都要求 gamma 是 piecewise smooth.

    - 这个 work-and-flux derivation 给出整体 picture，同时让若干 assumptions implicit.

  - ```mermaid
    flowchart TD
    A["f 在 U 内全纯；gamma 为 U 内分段光滑闭曲线"] --> B["版本一：U 为单连通域"]
    A --> C["版本二：U 开且 gamma 同调于零"]
    C --> D["对 U 外任一点，gamma 绕数为零"]
    B --> E["沿 gamma 的积分为零"]
    D --> E
    ```

  - Limits of the theorem <a id="pr-6ac0ecc700a2"></a>
    - f 必须是 holomorphic，遍及所要求的 set U。
    - 如果 f 不是 holomorphic，即使仅在一个 point，这个 theorem 也不适用。
    - 稍后讨论的 reciprocal function 不是 holomorphic，在 origin 处、在 traditional complex plane 上。

  - Contour deformation <a id="pr-51d2c89793f1"></a>
    - 这个 region，其中 f 是 holomorphic，不必 cover 整个 enclosed region，也能使两个 contour integrals agree。
    - 如果 f 是 holomorphic，所在的 region 位于两个 loops 之间，而且两个 loops 都是 anticlockwise 或都是 clockwise，那么它们的 integrals 是 equal。
    - ```mermaid
      flowchart TD
      A["f 在两闭曲线之间的区域全纯"] --> C["两条曲线积分相同"]
      B["两曲线均逆时针或均顺时针"] --> C
      C --> D["可据此变形积分轮廓"]
      ```
    - 要看出这一点，沿一个相关的 section 进行 reverse the direction，并应用 Cauchy's theorem。
      - 这些 section integrals sum to zero。
      - Reversing the direction 会 cancels 这个 negative sign。
    - 这就允许 deformation of contours，而不改变 integral。
    - ![保持积分不变的轮廓变形](images/shot_00_17_14.png)

- Datacamp 赞助
  - Datacamp 是一个学习 data science 的在线平台。
    - 它提供超过 350 门课程，涵盖 basic 和 intermediate Python、SQL 和 R，包括使用这些 languages 进行 data visualisation。
  - 我正在学习 Introduction to R，因为我之前没有机会学习 R。
  - 它的 XP system 会区分错误答案和提示。
    - 错误答案不会影响 XP。
    - 使用提示会获得较少的 XP。
    - 我喜欢这一点，因为它鼓励尝试，而不是等着别人把答案喂给你。
  - Data science 在 field work 中很有用。
  - description 中的链接可让你免费学习任意 Data Camp 课程的第一章。

- Integrating the reciprocal function，绕 origin

  - Setup
    - Gamma 是一个 circle，且 centred at the origin，具有 radius r。
    - Traverse 它，按 anticlockwise。
    - 考虑这个 Pólya vector field，它对应于 $1/z$。

  - Qualitative prediction <a id="pr-8eb1475ac081"></a>
    - 这个 field 是 perpendicular 于这个 contour everywhere 的，因此 total work 应当是 zero。

    - 这个 field 从 left 到 right crosses the contour everywhere，因此 flux 应当是 positive。
    - 因此，这个 integral 应当是 purely imaginary，并具有一个 positive imaginary part。

  - ![1/z 的向量场与圆周](images/shot_00_19_26.png)

  - Direct parameterisation <a id="pr-5a70654b1eaf"></a>
    - Parameterise，按照这个 argument theta.
      - Zero corresponds to 所标示的 point，位于 real axis.
      - 从 zero 到 two pi traverses gamma 一次。
      - Phi 是 r times 这个 complex exponential of i theta.
    - Substitute 到这个 parameterisation formula.
      - 这个 denominator 是 $\varphi(\theta)$.
      - 由于这个 function 是 $1/z$, substitution 得到 $\frac{1}{re^{i\theta}}$.
      - 剩余的 factor 是 $\varphi'(\theta)$.
      - 这个 denominator cancels，留下 i 作为 integrand.
      - 这个 integral 是 $2\pi i$.
      - ![1/z 圆周积分的参数化结果](images/shot_00_21_34.png)

  - ```mermaid
    flowchart TD
    A["逆时针圆周：phi 为 r 乘以角度的复指数"] --> B["角度从 0 到 2π"]
    B --> C["代入函数与参数化导数"]
    C --> D["分母消去，被积函数剩下 i"]
    D --> E["积分为 2πi，与半径无关"]
    ```

  - Independence from radius <a id="pr-e22960eff93a"></a>
    - 这个 contour depends on r，但这个 integral 并不如此。

    - 对于两个不同的 radii，f 是 holomorphic，遍及一个 region，它 covering 这些 loops 之间的空间。
    - Cauchy's theorem 使它们的 integrals equal。

  - 这个 anticlockwise orientation 很重要。

- Integrals：其他 integer powers 的情形

  - reciprocal square <a id="pr-3f21e781b2f0"></a>
    - 这个 radius 并不重要，只要这个 contour encircles the origin.
    - Work cancels，依据 up-down symmetry.
      - 在 upper half，这个 field 通常 aligns with direction of travel，产生 positive work.
      - 在 lower half，它通常 opposes direction of travel，产生 negative work.
      - Total work 是 zero.
    - ![1/z² 向量场的功抵消](images/shot_00_23_25.png)

    - Flux cancels，依据 left-right symmetry.
      - 在 right half，这个 field 通常 points out of 这个 loop，产生 positive flux.
      - 在 left half，它通常 points into 这个 loop，产生 negative flux.
      - Total flux 是 zero.
    - 这个 integral 因此是 zero.

  - ```mermaid
    flowchart TD
    A["上半周功为正、下半周功为负"] --> B["上下对称使总功为零"]
    C["右半周通量为正、左半周通量为负"] --> D["左右对称使总通量为零"]
    B --> E["复积分为零"]
    D --> E
    ```

  - 一个 source-and-sink explanation <a id="pr-5deff439b665"></a>
    - Symmetry 也给出 zero，对于 reciprocal cube 而言，但 combining fields 提供了一个更 general 的 argument.

    - Superpose 两个 translated fields.
      - 一个是 source：一个 translated copy，来自 reciprocal field.
      - 另一个是 sink：一个 translated copy，来自它的 negative.
      - 将它们合在一起，并采用适当的 scaling，便 produces 这个 reciprocal-square field.
    - 从 separated 的 source 和 sink 开始，它们位于一个大的 closed loop.
      - Deform the contour 成两个 circular loops，surrounding 这个 source 和 sink anticlockwise，joined 所用的是一个 connecting path.
      - 这些 circular integrals 具有 opposite values，并且 cancel.

      - 这个 connecting path 被 traversed 来回进行，因此它的 contributions cancel.
    - ![源汇场的双环轮廓与连接段](images/shot_00_25_40.png)
    - 这个 original integral 是 zero，无论 distance 是多少，该量位于 source 和 sink.
    - 它保持 zero，贯穿整个 merging process，从而给出 zero，对于 reciprocal square.
    - ```mermaid
      flowchart TD
      A["大闭曲线包围源与汇"] --> B["变形成两个圆环及连接段"]
      B --> C["两个圆环积分互为相反数"]
      B --> D["连接段往返积分相消"]
      C --> E["原轮廓积分为零，与源汇距离无关"]
      D --> E
      E --> F["适当缩放并合并后，1/z² 的积分仍为零"]
      ```

  - Generalising 这个 merging argument <a id="pr-dfcb5923f090"></a>

    - 放置一个 translated reciprocal-square field 在右侧，并放置一个 translated negative reciprocal-square field 在左侧。
    - Merge 它们，并采用适当的 scaling，以得到 reciprocal-cube field.
    - 同样的 cancellation argument 得到 zero.
    - 重复这个 argument 会得到 zero，适用于 reciprocal fourth power 以及 subsequent powers.
    - 这个 limit 需要 verify，这里针对 n larger than 1 的情形，其表达式为 $\lim_{z_0\to0}\frac{1}{2nz_0}\left(\frac{1}{(z-z_0)^n}-\frac{1}{(z+z_0)^n}\right)=\frac{1}{z^{n+1}}$.
      - $\frac{1}{(z-z_0)^n} and -\frac{1}{(z+z_0)^n}$ 是这些 opposite fields.
      - $\frac{1}{2nz_0}$ 是适当的 scaling.
    - ![相反场合并的极限表达式](images/shot_00_27_17.png)

    - 这个 limit 本质上是如下的 derivative，其对象是 negative powers，以 z 为底数。

  - Summary：一个 closed loop，围绕 origin
    - 这个 reciprocal function 给出先前 calculated 的 nonzero integral。
    - Negative integer powers 在 n larger than 1 时给出 zero。
    - Positive powers 给出 zero，因为它们是 holomorphic，且 Cauchy's theorem applies。
    - 在 integer powers 中，只有 negative-first-power term contributes。

<a id="pr-21c60420067f"></a>

  - ```mermaid
    flowchart TD
    A["本节逆时针绕原点一周的闭合轮廓"] --> B["1/z 项"]
    A --> C["1/z 的 n 次幂，n 大于 1"]
    A --> D["非负整数幂"]
    B --> E["积分为 2πi"]
    C --> F["积分为零"]
    D --> G["全纯，由柯西定理积分为零"]
    ```

- Cauchy integral formula

  - Setup
    - Gamma 是一个围绕 a 的 closed loop。
    - f 是 holomorphic，在整个 region（enclosed by gamma）内均如此。
    - 这个 integrand 的 numerator 中有 f，而 translated reciprocal factor 位于 denominator 中。
    - 它是 holomorphic，在 gamma 内均如此，但 a 处可能例外。

  - Shrinking the contour <a id="pr-903de05f172f"></a>
    - By Cauchy's theorem, shrink the loop 至 a 附近，而不改变这个 integral.
    - Function values 在这个 small loop 都接近 $f(a)$.
    - Approximate the numerator 用 $f(a)$.
    - ![柯西积分公式中的缩圈近似](images/shot_00_29_23.png)
    - $f(a)$ 是 constant，并且可以被 taken outside the integral.
    - 剩下的 integral 是这个 reciprocal-function integral translated 了 a。

    - 随着这个 loop 进一步向 a shrinks，这个 approximation 就成为一个 equality.
    - Rearranging 得到这个 Cauchy integral formula.

  - ```mermaid
    flowchart TD
    A["f 在轮廓内全纯；被积函数仅在 a 可能不全纯"] --> B["将轮廓缩向 a，积分不变"]
    B --> C["轮廓上 f 的值接近 f(a)"]
    C --> D["用常数 f(a) 近似分子并提出积分"]
    D --> E["剩余平移后的 1/z 积分为 2πi"]
    E --> F["继续缩圈，近似成为等式"]
    F --> G["整理得到柯西积分公式"]
    ```

  - Boundary values determine interior values。 <a id="pr-472e41005a4a"></a>
    - 这个 formula 仅使用 f 的 values，且仅限于 gamma 上。
    - 然而，它能确定 value，其位置是 every point，位于 gamma 内部。
    - 这展示了 rigidity，它是 holomorphic functions 的性质。

  - Differentiating 这个 formula <a id="pr-23c08ec23fe8"></a>
    - Differentiate with respect to a。
      - 首先，differentiate 这个 $\frac{1}{z-a}$ factor.
      - Differentiate 再次进行，现在作用于 $\frac{1}{(z-a)^2}$ 并 introducing 一个 factor，其值为 2。
      - 继续以获得 general formula，对应于 nth derivative.
      - ![柯西积分公式的高阶导数形式](images/shot_00_31_07.png)

    - Theoretical consequence
      - 一个 holomorphic function 可以被 differentiated，次数可以任意多。
    - Practical consequence
      - Derivatives（f 的）可以仅使用它的 values（在 gamma.

  - ```mermaid
    flowchart TD
    A["柯西积分公式"] --> B["路径上的函数值确定内部函数值"]
    A --> C["对 a 反复求导"]
    C --> D["得到 n 阶导数公式"]
    D --> E["全纯函数可任意多次求导"]
    D --> F["仅用路径上的函数值计算导数"]
    ```

- Residue theorem

  - Scope <a id="pr-25cad6892fdc"></a>
    - 这个 residue theorem 是一种通用方法，用于 computing an integral，沿着一个 closed loop 进行。
    - 如果 f 是 holomorphic，且在所需的整个 region 中都如此，Cauchy's theorem 就已经会给出 zero。
    - 对于这里所考虑的 setting，f 可能不是 holomorphic，但仅限于 finite number of points。
      - 这些 points 被称为 singularities。

  - Deforming the contour around singularities <a id="pr-7a70b89bdcb8"></a>
    - 进行 Deform：使 original loop 成为较小的 anticlockwise loops，分别围绕各个 singularities，并彼此连接。
    - 沿着一个 singularity loop 前行，再移到下一个，最终返回 starting point。
    - 这个 integral 沿着 connecting triangular loop 的值是 zero，这是由 Cauchy's theorem 得到的。
    - 只剩下 loops around singularities。

  - ![多个奇点周围的变形轮廓](images/shot_00_32_45.png)

  - Isolating the contributing power <a id="pr-91002c3c8c36"></a>
    - 尝试 expand $f(z)$ 为 integer powers，围绕 a。
    - 所有 negative powers，除了 negative first power contribute zero.
    - 所有 non-negative powers 也 contribute zero.
    - integral 因此是 two pi i 乘以该 coefficient，它属于 negative-first-power term.
    - 所需的 expansion，针对 $f(z)$，是一个 Laurent series.
    - coefficient $c_{-1}$ 被称为 residue，位于 a。
    - ![级数中的留数系数](images/shot_00_34_18.png)

    - 一个 Laurent series 要求 f 是 holomorphic，所在范围是一个 annulus，围绕其 centre a。
      - 这个 assumption 对于这里所考虑的用途，通常都能满足。

  - Combining the singularities
    - 对 integral 而言，$f(z)$ 绕 a 所得的是 two pi i 乘以其 residue 在 a 处的值。
    - 我使用 notation “res sub f of a.”
    - 每个 singularity loop 都贡献 two pi i 乘以该处的 residue。
    - 原来的 original integral 是 two pi i 乘以 sum of the residues，其中各项位于 singularities enclosed by gamma。

    - Gamma 必须被 traversed anticlockwise。

<a id="pr-fc213518188c"></a>

  - ```mermaid
    flowchart TD
    A["轮廓内仅有有限个非全纯点；轮廓逆时针"] --> B["将轮廓变形为各奇点周围的小环及连接回路"]
    B --> C["全纯区域内的连接回路积分为零"]
    C --> D["分别在奇点附近作整数幂级数展开"]
    D --> E["需在以该点为中心的环域内全纯"]
    E --> F["除负一次幂外，各项积分为零"]
    F --> G["负一次幂系数称为留数"]
    G --> H["总积分为 2πi 乘以所围奇点留数之和"]
    ```

  - Computing a residue，通过 series expansion <a id="pr-add24456ddc9"></a>
    - 通常，最有效的方法是 expand the function 并 extract the negative-first-power coefficient.
    - 为了 find $\operatorname{Res}_{e^{1/z}}(0)$, substitute $\frac{1}{z}$ 到通常的 exponential power series.
    - ![e 的 1/z 次方的留数示例](images/shot_00_36_12.png)
    - 这个 residue 是 1，因为它是 coefficient 对应的 $\frac{1}{z}$.

- Real integrals，通过 contour integration

  - Feynman's account <a id="pr-25f6d2089725"></a>
    - 在 *Surely You're Joking, Mr Feynman* 中，Feynman 回忆道：
      - “I can do by other methods any integral anybody else needs contour integration to do.”
      - “So Paul 就摆出了这个大得要命的 integral；他先从一个自己知道答案的 complex function 出发，取出它的 real part，只留下 complex part，从而得到了它。他把它拆开了，所以只能通过 contour integration 来做。”
      - “他总是这样挫我的锐气，他是个非常聪明的家伙。”

    - 他当时讨论的是 real integrals。
    - 没人知道他指的是哪个 integral。
    - 一个 Stack Exchange 讨论串尝试 construct 一个。
      - 这个想法使用 Cauchy's integral formula。
      - 它会产 rod 生看起来很复杂的 integrals，可能曾让 Feynman 束手无策。

  - A standard example <a id="pr-02130c19ccbc"></a>
    - 考虑 $\int_{-\infty}^{\infty}\frac{\cos x\,dx}{x^2+1}$。
    - ![待转换为围道积分的实积分](images/shot_00_37_37.png)
    - 这些 calculation 细节留作一个 exercise。
    - 直接用 z replacing x 是很自然的首次尝试。

    - 根据经xp验，cosine 在 complex integration 中通常不方便。
      - 改用 complex exponential，并取其 real part。
      - 在这种情况下，当 integrals 为 equal 的条件是 gamma 1 是 real line。
      - Exercise：说xp明为什么 imaginary part 自动为 zero。

  - Closing the contour <a id="pr-a9c1ecbbc5e4"></a>
    - 首先使用一条 finite straight path，起自 $-R to R$.
    - 将它 Close，方法是沿着 $on a semicircular path anticlockwise from R$ 返回 $-R$.
    - singularities 是 $\pm i$，这些位置的 denominator 是 zero.
    - closed contour encloses exactly one，即 i。
    - ![上半圆闭合轮廓及奇点](images/shot_00_38_54.png)
    - 根据 residue theorem，straight and semicircular integrals sum 为 two pi i 倍的 residue（在 i 处）。
    - straight part approaches 所需的 integral，当 $R$ tends to infinity.

    - 在这种情况下，semicircular contribution tends to zero “as r tends to infinity.”
    - 只剩下 residue calculation，只要那个 limit 得以确立。
    - 剩余的 exercise 细节
      - 说明为什么 semicircular integral tends to zero，在那个 limit.
      - Calculate the residue（在 i 处）。

  - ```mermaid
    flowchart TD
    A["用复指数替代余弦并考虑实部"] --> B["先积分实轴上负 r 到 r 的线段"]
    B --> C["用逆时针上半圆闭合轮廓"]
    C --> D["奇点为正负 i，轮廓仅包围 i"]
    D --> E["两段积分之和为 2πi 乘以 i 处留数"]
    E --> F["本例中 r 趋于无穷时，半圆段积分趋于零"]
    F --> G["实轴段趋于目标积分，需计算 i 处留数"]
    G --> H["半圆段趋零的证明及留数计算细节留待补足"]
    ```

  - 说明cr中的链接提供了省略的细节。

---

## 原文

# Complex Integration, Cauchy's Theorem, and the Residue Theorem

- Real integration and its complex analogue

  - Real integration has two common interpretations.
    - The area under a graph.
    - The mass of a long rod spanning from a to b, with $f(x)$ as its density function.

  - Both interpretations sum small contributions.
    - For area, each rectangular strip has height $f(x)$ and a small width dx.
    - The integral sums the contributions $f(x) dx$.
    - ![实积分的矩形条求和](images/shot_00_00_55.png)
    - The integration symbol is an elongated s, standing for sum.

    - For the rod, the integral sums the masses of small rods.
      - $f(x)$ represents the density at a point.
      - dx is the length of a small rod.

  - Complex integration extends this idea of summing small contributions.
    - Replace the integrand with a complex function.
      - In the rod interpretation, this means treating density as complex-valued.
    - Replace dx with dz, a small complex increment.
      - The analogue of the small rod's length is now a complex number.
    - Specify a path, not merely the endpoints.
      - On the real line, going from a to b has only one direction.
      - On the complex plane, a straight path and curved paths can connect the same endpoints.
      - ![复平面中连接同一端点的不同路径](images/shot_00_02_47.png)
      - Integrating along different curves can give different results.
    - ```mermaid
      flowchart TD
      A["复平面中从 A 到 B 有不同路径"] --> B["沿不同曲线的积分可能不同"]
      B --> C["必须指定所取路径"]
      ```

    - Denote the directed path by gamma.
      - A directed path is called a contour.
      - For a closed contour, a special integration symbol can indicate a closed loop.
      - The ordinary integration symbol is also sufficient if gamma is specified correctly.

- Direct parameterisation
  - Summing all dz contributions directly follows the definition but is inefficient.
  - Integration over a real interval remains manageable even when the integrand is complex-valued.
    - Separate the real and imaginary parts.
    - Integrate each part separately.
  - Find a function phi that maps a real interval to the complex path.
    - Finding phi is a parameterisation.
    - The path runs from phi of a to phi of b.
    - At a real parameter x, the corresponding function value is f of phi of x.
  - Convert the real increment into the complex increment.
    - Scale dx by $φ′(x)$ to obtain dz.
    - Under the parametrization, z is $φ(x)$.
    - The scaling factor relating dz to dx is $φ′(x)$.
    - This represents the complex integral as an integral over a real interval.
    - ![参数化与复积分换元](images/shot_00_05_49.png)
  - ```mermaid
    flowchart TD
    A["寻找将实区间映到复路径的参数化 phi"] --> B["用 f 与 phi 的复合表示对应函数值"]
    B --> C["用 phi 的导数将 dx 缩放为 dz"]
    C --> D["将复积分表示为实参数积分"]
    D --> E["分别积分实部与虚部"]
    ```

- Pólya vector field
  - At every point z in the complex plane, attach the vector corresponding to the conjugate of $f(z)$.
    - Writing z and the function in real and imaginary parts gives a vector with components u and minus v.
    - Both u and v are functions of x and y.
  - Displaying the field
    - Long vectors can clutter the plot, even at a selection of points.
    - Usually, vector lengths are standardised.
    - Colours can indicate magnitude when needed.
  - ![波利亚向量场的绘制](images/shot_00_06_56.png)

  - Divergence, 2D curl, and the Cauchy-Riemann equations
    - The divergence of the field is a difference of partial derivatives.
    - Its 2D curl is the negative of a sum of partial derivatives.
    - The first Cauchy-Riemann equation is equivalent to zero divergence of the Pólya vector field.
    - The second is equivalent to zero 2D curl.
    - If f satisfies the Cauchy-Riemann equations, both divergence and 2D curl of its Pólya vector field are zero.
    - ![柯西—黎曼方程与散度、旋度](images/shot_00_08_08.png)
  - ```mermaid
    flowchart TD
    A["f 满足柯西—黎曼方程"] --> B["波利亚向量场的散度为零"]
    A --> C["波利亚向量场的二维旋度为零"]
    ```

- Complex integration as work and flux

  - Integrate from a to b along gamma by summing contributions from small complex increments dz.

  - Interpret the integrand and dz as vectors.
    - Let the argument of the function value be alpha and the argument of dz be beta.
    - Multiplication multiplies their moduli and adds their arguments.
    - The Pólya vector $\overline{f(z)}$ has argument $-\alpha$.
    - The angle theta between $\overline{f(z)} and dz$ is the difference between beta and negative alpha: alpha plus beta.
    - ![共轭向量与路径增量的夹角](images/shot_00_09_38.png)

  - The real part represents work.
    - Euler's formula separates the contribution into cosine and sine terms.
    - Multiplying the magnitudes of two vectors by the cosine of their angle gives their dot product.
    - Treat $\overline{f(z)}$ as force and dz as displacement.
      - Their dot product is the work done over that small displacement.
      - Integrating gives the total work done by the field along gamma.

  - The imaginary part represents flux.
    - Consider the normal to dz.
    - The angle between that normal and $\overline{f(z)}$ is $\frac{\pi}{2}-\theta$.
    - Using $\sin\theta = \cos\left(\frac{\pi}{2}-\theta\right)$ identifies the imaginary contribution as a dot product.
    - Specifically, it is the dot product of $\overline{f(z)}$ and the normal.
    - ![虚部对应的法向点积](images/shot_00_11_03.png)
    - Treat $\overline{f(z)}$ as fluid flow.
      - Dotting it with the normal gives flux: fluid passing directly across dz, determined by the velocity component normal to dz.

    - Summing these contributions gives the total flux across the contour.

  - The complex integral therefore combines work along gamma as its real part and flux across gamma as its imaginary part.

  - ```mermaid
    flowchart TD
    A["沿 gamma 的复积分"] --> B["实部：共轭向量场沿路径做的总功"]
    A --> C["虚部：共轭向量场穿过路径的总通量"]
    ```

  - Qualitative example
    - If the vector field crosses gamma from left to right at essentially every point, the imaginary part is positive without needing calculation.

- Cauchy's theorem

  - Work-and-flux derivation
    - Suppose gamma is a closed contour enclosing a region D.
    - Green's theorem relates the work around gamma to the area integral of 2D curl.
    - The divergence theorem relates flux across gamma to the integral of divergence over the enclosed region.
    - If the Cauchy-Riemann equations hold everywhere in D with continuous partial derivatives, both divergence and 2D curl of the Pólya vector field are zero.
    - Total work along gamma and total flux across gamma are therefore zero.

    - Since these are the real and imaginary parts of the complex integral, the integral is zero.
    - ![柯西定理的功与通量推导](images/shot_00_13_38.png)

  - ```mermaid
    flowchart TD
    A["D 内处处满足 CR 方程且偏导连续"] --> B["散度与二维旋度均为零"]
    B --> C["格林定理：沿闭曲线总功为零"]
    B --> D["散度定理：穿过闭曲线总通量为零"]
    C --> E["复积分的实部与虚部均为零"]
    D --> E
    ```

  - Conditions for a precise formulation

    - Suppose gamma and D lie inside a larger set U, with f holomorphic, or complex differentiable, throughout U.
    - Saying only that gamma is any closed loop inside U is not precise enough.
    - One version requires $U$ to be a simply connected domain.
      - Any closed loop can be continuously shrunk to a single point.
      - Removing a point can prevent a loop surrounding that point from shrinking completely.
      - ![移除一点后的非单连通区域](images/shot_00_14_52.png)
      - In that example, U minus the point is not simply connected.

    - A more general version requires U to be open and gamma to be homologous 0.
      - For any point outside $U$, the winding number of gamma about that point must be zero.
    - Both versions require gamma to be piecewise smooth.

    - The work-and-flux derivation gives the big picture while leaving several assumptions implicit.

  - ```mermaid
    flowchart TD
    A["f 在 U 内全纯；gamma 为 U 内分段光滑闭曲线"] --> B["版本一：U 为单连通域"]
    A --> C["版本二：U 开且 gamma 同调于零"]
    C --> D["对 U 外任一点，gamma 绕数为零"]
    B --> E["沿 gamma 的积分为零"]
    D --> E
    ```

  - Limits of the theorem
    - f must be holomorphic throughout the required set U.
    - If f is not holomorphic even at one point, the theorem does not apply.
    - The reciprocal function, considered later, is not holomorphic at the origin on the traditional complex plane.

  - Contour deformation
    - The region where f is holomorphic need not cover the entire enclosed region for two contour integrals to agree.
    - If f is holomorphic in the region between two loops, and both loops are anticlockwise or both are clockwise, their integrals are equal.
    - ```mermaid
      flowchart TD
      A["f 在两闭曲线之间的区域全纯"] --> C["两条曲线积分相同"]
      B["两曲线均逆时针或均顺时针"] --> C
      C --> D["可据此变形积分轮廓"]
      ```
    - To see this, reverse the direction along one relevant section and apply Cauchy's theorem.
      - The section integrals sum to zero.
      - Reversing the direction cancels the negative sign.
    - This permits deformation of contours without changing the integral.
    - ![保持积分不变的轮廓变形](images/shot_00_17_14.png)

- Datacamp sponsorship
  - Datacamp is an online platform for learning data science.
    - It offers more than 350 courses covering basic and intermediate Python, SQL, and R, including data visualisation with those languages.
  - I am taking Introduction to R because I had not previously had the opportunity to learn R.
  - Its XP system distinguishes wrong answers from hints.
    - Wrong answers do not affect XP.
    - Taking a hint earns less XP.
    - I like this because it encourages trying rather than being spoon-fed.
  - Data science is useful in field work.
  - The link in the description provides free access to the first chapter of any Data Camp course.

- Integrating the reciprocal function around the origin

  - Setup
    - Gamma is a circle centred at the origin with radius r.
    - Traverse it anticlockwise.
    - Consider the Pólya vector field for $1/z$.

  - Qualitative prediction
    - The field is perpendicular to the contour everywhere, so total work should be zero.

    - The field crosses the contour from left to right everywhere, so flux should be positive.
    - The integral should therefore be purely imaginary with a positive imaginary part.

  - ![1/z 的向量场与圆周](images/shot_00_19_26.png)

  - Direct parameterisation
    - Parameterise by the argument theta.
      - Zero corresponds to the indicated point on the real axis.
      - Going from zero to two pi traverses gamma once.
      - Phi is r times the complex exponential of i theta.
    - Substitute into the parameterisation formula.
      - The denominator is $\varphi(\theta)$.
      - Since the function is $1/z$, substitution gives $\frac{1}{re^{i\theta}}$.
      - The remaining factor is $\varphi'(\theta)$.
      - The denominator cancels, leaving i as the integrand.
      - The integral is $2\pi i$.
      - ![1/z 圆周积分的参数化结果](images/shot_00_21_34.png)

  - ```mermaid
    flowchart TD
    A["逆时针圆周：phi 为 r 乘以角度的复指数"] --> B["角度从 0 到 2π"]
    B --> C["代入函数与参数化导数"]
    C --> D["分母消去，被积函数剩下 i"]
    D --> E["积分为 2πi，与半径无关"]
    ```

  - Independence from radius
    - The contour depends on r, but the integral does not.

    - For two different radii, f is holomorphic throughout a region covering the space between the loops.
    - Cauchy's theorem makes their integrals equal.

  - The anticlockwise orientation matters.

- Integrals of other integer powers

  - The reciprocal square
    - The radius does not matter as long as the contour encircles the origin.
    - Work cancels by up-down symmetry.
      - On the upper half, the field generally aligns with the direction of travel, giving positive work.
      - On the lower half, it generally opposes the direction of travel, giving negative work.
      - Total work is zero.
    - ![1/z² 向量场的功抵消](images/shot_00_23_25.png)

    - Flux cancels by left-right symmetry.
      - On the right half, the field generally points out of the loop, giving positive flux.
      - On the left half, it generally points into the loop, giving negative flux.
      - Total flux is zero.
    - The integral is therefore zero.

  - ```mermaid
    flowchart TD
    A["上半周功为正、下半周功为负"] --> B["上下对称使总功为零"]
    C["右半周通量为正、左半周通量为负"] --> D["左右对称使总通量为零"]
    B --> E["复积分为零"]
    D --> E
    ```

  - A source-and-sink explanation
    - Symmetry also gives zero for the reciprocal cube, but combining fields provides a more general argument.

    - Superpose two translated fields.
      - One is a source: a translated copy of the reciprocal field.
      - The other is a sink: a translated copy of its negative.
      - Bringing them together with appropriate scaling produces the reciprocal-square field.
    - Start with the separated source and sink inside a large closed loop.
      - Deform the contour into two circular loops surrounding the source and sink anticlockwise, joined by a connecting path.
      - The circular integrals have opposite values and cancel.

      - The connecting path is traversed back and forth, so its contributions cancel.
    - ![源汇场的双环轮廓与连接段](images/shot_00_25_40.png)
    - The original integral is zero regardless of the distance between source and sink.
    - It remains zero throughout the merging process, giving zero for the reciprocal square.
    - ```mermaid
      flowchart TD
      A["大闭曲线包围源与汇"] --> B["变形成两个圆环及连接段"]
      B --> C["两个圆环积分互为相反数"]
      B --> D["连接段往返积分相消"]
      C --> E["原轮廓积分为零，与源汇距离无关"]
      D --> E
      E --> F["适当缩放并合并后，1/z² 的积分仍为零"]
      ```

  - Generalising the merging argument

    - Put a translated reciprocal-square field on the right and a translated negative reciprocal-square field on the left.
    - Merge them with appropriate scaling to obtain the reciprocal-cube field.
    - The same cancellation argument gives zero.
    - Repeating the argument gives zero for the reciprocal fourth power and subsequent powers.
    - The limit to verify, stated for n larger than 1, is $\lim_{z_0\to0}\frac{1}{2nz_0}\left(\frac{1}{(z-z_0)^n}-\frac{1}{(z+z_0)^n}\right)=\frac{1}{z^{n+1}}$.
      - $\frac{1}{(z-z_0)^n} and -\frac{1}{(z+z_0)^n}$ are the opposite fields.
      - $\frac{1}{2nz_0}$ is the appropriate scaling.
    - ![相反场合并的极限表达式](images/shot_00_27_17.png)

    - This limit is essentially the derivative of the negative powers of z.

  - Summary for a closed loop around the origin
    - The reciprocal function gives the previously calculated nonzero integral.
    - Negative integer powers with n larger than 1 give zero.
    - Positive powers give zero because they are holomorphic and Cauchy's theorem applies.
    - Among integer powers, only the negative-first-power term contributes.

  - ```mermaid
    flowchart TD
    A["本节逆时针绕原点一周的闭合轮廓"] --> B["1/z 项"]
    A --> C["1/z 的 n 次幂，n 大于 1"]
    A --> D["非负整数幂"]
    B --> E["积分为 2πi"]
    C --> F["积分为零"]
    D --> G["全纯，由柯西定理积分为零"]
    ```

- Cauchy integral formula

  - Setup
    - Gamma is a closed loop around a.
    - f is holomorphic throughout the region enclosed by gamma.
    - The integrand has f in the numerator and a translated reciprocal factor in the denominator.
    - It is holomorphic inside gamma except possibly at a.

  - Shrinking the contour
    - By Cauchy's theorem, shrink the loop close to a without changing the integral.
    - Function values on the small loop are close to $f(a)$.
    - Approximate the numerator by $f(a)$.
    - ![柯西积分公式中的缩圈近似](images/shot_00_29_23.png)
    - $f(a)$ is constant and can be taken outside the integral.
    - The remaining integral is the reciprocal-function integral translated by a.

    - As the loop shrinks further towards a, the approximation becomes an equality.
    - Rearranging gives the Cauchy integral formula.

  - ```mermaid
    flowchart TD
    A["f 在轮廓内全纯；被积函数仅在 a 可能不全纯"] --> B["将轮廓缩向 a，积分不变"]
    B --> C["轮廓上 f 的值接近 f(a)"]
    C --> D["用常数 f(a) 近似分子并提出积分"]
    D --> E["剩余平移后的 1/z 积分为 2πi"]
    E --> F["继续缩圈，近似成为等式"]
    F --> G["整理得到柯西积分公式"]
    ```

  - Boundary values determine interior values.
    - The formula uses only values of f on gamma.
    - Nevertheless, it determines the value at every point inside gamma.
    - This demonstrates the rigidity of holomorphic functions.

  - Differentiating the formula
    - Differentiate with respect to a.
      - First, differentiate the $\frac{1}{z-a}$ factor.
      - Differentiate again, now acting on $\frac{1}{(z-a)^2}$ and introducing a factor of 2.
      - Continue to obtain the general formula for the nth derivative.
      - ![柯西积分公式的高阶导数形式](images/shot_00_31_07.png)

    - Theoretical consequence
      - A holomorphic function can be differentiated however many times we want.
    - Practical consequence
      - Derivatives of f can be computed using only its values on gamma.

  - ```mermaid
    flowchart TD
    A["柯西积分公式"] --> B["路径上的函数值确定内部函数值"]
    A --> C["对 a 反复求导"]
    C --> D["得到 n 阶导数公式"]
    D --> E["全纯函数可任意多次求导"]
    D --> F["仅用路径上的函数值计算导数"]
    ```

- Residue theorem

  - Scope
    - The residue theorem is a general method for computing an integral around a closed loop.
    - If f were holomorphic throughout the required region, Cauchy's theorem would already give zero.
    - For the setting considered here, f may fail to be holomorphic at only a finite number of points.
      - These points are called singularities.

  - Deforming the contour around singularities
    - Deform the original loop into smaller anticlockwise loops around individual singularities, linked together.
    - Follow one singularity loop, move to the next, and eventually return to the starting point.
    - The integral around the connecting triangular loop is zero by Cauchy's theorem.
    - Only the loops around singularities remain.

  - ![多个奇点周围的变形轮廓](images/shot_00_32_45.png)

  - Isolating the contributing power
    - Try to expand $f(z)$ into integer powers around a.
    - All negative powers except the negative first power contribute zero.
    - All non-negative powers also contribute zero.
    - The integral is therefore two pi i times the coefficient of the negative-first-power term.
    - The required expansion of $f(z)$ is a Laurent series.
    - The coefficient $c_{-1}$ is called the residue at a.
    - ![级数中的留数系数](images/shot_00_34_18.png)

    - A Laurent series requires f to be holomorphic in an annulus around its centre a.
      - This assumption is generally satisfied for the purposes considered here.

  - Combining the singularities
    - The integral of $f(z)$ around a is two pi i times its residue at a.
    - I use the notation “res sub f of a.”
    - Each singularity loop contributes two pi i times the residue there.
    - The original integral is two pi i times the sum of the residues at the singularities enclosed by gamma.

    - Gamma must be traversed anticlockwise.

  - ```mermaid
    flowchart TD
    A["轮廓内仅有有限个非全纯点；轮廓逆时针"] --> B["将轮廓变形为各奇点周围的小环及连接回路"]
    B --> C["全纯区域内的连接回路积分为零"]
    C --> D["分别在奇点附近作整数幂级数展开"]
    D --> E["需在以该点为中心的环域内全纯"]
    E --> F["除负一次幂外，各项积分为零"]
    F --> G["负一次幂系数称为留数"]
    G --> H["总积分为 2πi 乘以所围奇点留数之和"]
    ```

  - Computing a residue by series expansion
    - Often, the most efficient method is to expand the function and extract the negative-first-power coefficient.
    - To find $\operatorname{Res}_{e^{1/z}}(0)$, substitute $\frac{1}{z}$ into the usual exponential power series.
    - ![e 的 1/z 次方的留数示例](images/shot_00_36_12.png)
    - The residue is 1 because it is the coefficient of $\frac{1}{z}$.

- Real integrals through contour integration

  - Feynman's account
    - In *Surely You're Joking, Mr Feynman*, Feynman recalled:
      - “I can do by other methods any integral anybody else needs contour integration to do.”
      - “So Paul puts up this tremendous damn integral he had obtained by starting out with a complex function that he knew the answer to, taking out the real part of it,and leaving only the complex part.He had unwrapped it,so it was only possible by contour integration.”
      - “He was always deflating me like that, he was a very smart fellow.”

    - He was discussing real integrals.
    - Nobody knows which integral he meant.
    - A Stack Exchange thread attempts to construct one.
      - The idea uses Cauchy's integral formula.
      - It produces complicated-looking integrals that could have stumped Feynman.

  - A standard example
    - Consider $\int_{-\infty}^{\infty}\frac{\cos x\,dx}{x^2+1}$.
    - ![待转换为围道积分的实积分](images/shot_00_37_37.png)
    - The calculation details are left as an exercise.
    - Simply replacing x with z is the natural first attempt.

    - From experience, cosine is usually inconvenient in complex integration.
      - Use the complex exponential instead and take its real part.
      - In this case, the integrals are equal when gamma 1 is the real line.
      - Exercise: explain why the imaginary part is automatically zero.

  - Closing the contour
    - First use a finite straight path from $-R to R$.
    - Close it by travelling $on a semicircular path anticlockwise from R$ back to $-R$.
    - The singularities are $\pm i$, where the denominator is zero.
    - The closed contour encloses exactly one of them: i.
    - ![上半圆闭合轮廓及奇点](images/shot_00_38_54.png)
    - By the residue theorem, the straight and semicircular integrals sum to two pi i times the residue at i.
    - The straight part approaches the desired integral as $R$ tends to infinity.

    - In this case, the semicircular contribution tends to zero “as r tends to infinity.”
    - Only the residue calculation remains once that limit is established.
    - Remaining exercise details
      - Show why the semicircular integral tends to zero under that limit.
      - Calculate the residue at i.

  - ```mermaid
    flowchart TD
    A["用复指数替代余弦并考虑实部"] --> B["先积分实轴上负 r 到 r 的线段"]
    B --> C["用逆时针上半圆闭合轮廓"]
    C --> D["奇点为正负 i，轮廓仅包围 i"]
    D --> E["两段积分之和为 2πi 乘以 i 处留数"]
    E --> F["本例中 r 趋于无穷时，半圆段积分趋于零"]
    F --> G["实轴段趋于目标积分，需计算 i 处留数"]
    G --> H["半圆段趋零的证明及留数计算细节留待补足"]
    ```

  - Links in the description provide the omitted details.