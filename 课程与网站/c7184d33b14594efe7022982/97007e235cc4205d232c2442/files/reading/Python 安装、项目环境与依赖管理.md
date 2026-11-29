# Python 安装、项目环境与依赖管理

## 安装 Python 并验证运行环境

### 后端代码也需要运行环境

- 上一节已经调用过两个 API，接下来要用 Python 给网站编写自己的 API。
- 运行代码之前，电脑上必须先有对应的运行环境。
  - 前端使用 JavaScript，Vite、Next 等工具需要 Node 才能运行。
  - 本课后端使用 Python，因此要先安装 Python。
- 本课会逐步完成安装、环境隔离、运行脚本和依赖管理。
  - 目前不要求掌握 Python 语法，后面先通过两个小脚本认识代码的样子，重点是学会运行和管理代码。

### 检查电脑上已有的 Python

在系统终端中检查版本即可，此时不需要进入项目目录。

1. macOS、Linux 通常先尝试：

   ```bash
   python3 --version
   ```

2. Windows 的 PowerShell 或命令提示符通常使用：

   ```powershell
   python --version
   ```

3. 根据实际返回判断：
   - 出现 `Python 3.x` 版本号：当前命令已经能找到 Python 3。
   - 出现 `Python 2.x` 版本号：找到的是旧版 Python。
     - Python 2 已于 2020 年结束官方支持，本课不使用它。
   - 出现 `command not found`，或 Windows 提示“不是内部或外部命令”：当前终端找不到这个命令。
     - 可能尚未安装，也可能已经安装但当前命令没有找到它，不能只凭这一条报错断定电脑上完全没有 Python。
     - 可以再尝试另一个命令；安装后仍找不到时，继续下一节核对解释器路径。

**根据版本检查结果判断下一步**

```mermaid
flowchart TD
    A["macOS、Linux：python3 --version"] --> C{"返回什么？"}
    B["Windows：python --version"] --> C
    C -->|"Python 3.x"| D["当前命令可用"]
    C -->|"Python 2.x"| E["旧版不适用于本课"]
    C -->|"找不到命令"| F["尝试另一个命令"]
    F --> G{"能找到 Python 3？"}
    G -->|"能"| D
    G -->|"不能"| H["确认安装情况；已安装则核对路径"]
```

### 从官网安装 Python 3

- 如果没有安装 Python 3，先完成安装。
- 如果已有 Python，但平时并不使用当前安装的版本，也可以按课程建议从官网安装最新稳定版。
  - 同一台电脑可以共存多个 Python 版本，不必为了这次安装先删除旧版本。
  - 安装成功与终端当前选中了哪个版本是两件事，下一节会专门处理版本选择。

1. 打开 [Python 官网下载页](https://www.python.org/downloads/)。
2. 下载适合当前操作系统的最新稳定版安装包。
   - macOS 安装包是 `.pkg`。
   - Windows 安装包是 `.exe`。
   - 官网会根据当前系统显示对应的下载入口。

   ![Python 官网 Downloads 菜单中的 macOS 下载入口，演示时版本为 Python 3.14.6](assets/shot_00_03_52.png)

3. 双击安装包，按安装器提示继续，使用默认选项完成安装。
4. **安装完成后，重新打开一个终端窗口**，再执行前面的版本检查命令。
   - 不要只在安装前已经打开的终端里检查。
   - 应当能看到 Python 3 的版本号。
   - 现场演示安装前后都是 `Python 3.14.6`，因此版本号没有变化并不代表安装失败。
   - 如果显示的不是刚安装的版本，也先不要反复安装；电脑上可能有其他 Python，或 conda 环境正在生效，后续会分别核对。

   ![重新打开 macOS 终端后，python3 --version 返回 Python 3.14.6](assets/shot_00_04_56.png)

### 为什么有时用 `python3`，有时用 `python`

- Python 于 1991 年发布，后来经历了从 Python 2 到 Python 3 的不兼容大版本升级。
  - Python 3 为修复历史设计问题，改变了一些语法和行为。
  - 为 Python 2 编写的代码不能保证直接在 Python 3 上运行。
  - 因此，很长一段时间里，老项目需要 Python 2，新项目使用 Python 3，一台电脑上往往要同时保留两者。
- 为了区分版本，许多 macOS 和 Linux 系统曾采用这样的约定：
  - `python` 指向 Python 2，或者不提供这个命令。
  - `python3` 明确指向 Python 3。
- Python 2 停止维护后，命令的对应关系又发生了变化。
  - Windows 官方安装器、许多现代 Linux 发行版，以及一些 Python 管理工具，会让 `python` 指向 Python 3。
  - 即使同为 macOS 或 Linux，也不能一概而论。

实际操作时，可以分别检查两个命令，选择**能够返回 Python 3 版本号**的那个：

```bash
python --version
python3 --version
```

- 现场 macOS 演示中，`python --version` 返回：

  ```text
  zsh: command not found: python
  ```

- 同一终端中的 `python3 --version` 则返回：

  ```text
  Python 3.14.6
  ```

  ![同一台 Mac 上 python 命令不存在，但 python3 能正常返回 Python 3 版本](assets/shot_00_07_26.png)

### macOS 上的 Python 应用不是本课入口

- 安装后，macOS 的应用搜索或启动台里可能出现不止一个 Python 应用，也可能看到 Python Launcher。
  - 这些应用不是本课运行 Python 代码的入口。
  - 不需要操作它们，也不要因为暂时用不到就删除。
  - 双击后看起来没有反应，不代表 Python 没有安装成功；本处以终端中的版本检查结果为准。

  ![macOS 应用搜索中出现多个 python.app 和 Python Launcher 结果](assets/shot_00_48_45.png)

- 后续统一在终端中使用 Python。
  - 可以使用系统自带终端。
  - 也可以使用 VS Code 内置终端。

完成本任务后，你应当能在**新开的终端**中，用 `python` 或 `python3` 查到 Python 3 的版本号，并记住当前可用的命令。如果版本与刚安装的不一致，接下来定位当前解释器，而不是把应用图标是否能打开当作判断依据。

## 定位当前解释器并选择 Python 版本

### 查清当前命令调用的是哪个 Python

- 一台电脑可以同时安装多个 Python。
  - 即使你从未主动安装过，电脑上也可能已经有 Python：它可能随操作系统提供，也可能随其他软件一起安装。
  - 多个解释器都可能是 Python 3，但具体版本不同。因此，输入 `python3` 或 `python` 时，不能只凭命令名判断调用了哪一个。
- 本节操作可在终端的任意目录执行，不需要进入项目目录。

1. 按当前操作系统和终端，查询解释器的位置。

   | 操作系统与终端 | 输入的命令 | 查看内容 |
   | --- | --- | --- |
   | macOS | `which python3` | 当前 `python3` 对应的路径 |
   | Linux | `which python3` 或 `command -v python3` | 当前 `python3` 对应的路径 |
   | Windows CMD | `where python` | 匹配到的 Python 路径列表 |
   | Windows PowerShell | `Get-Command python` | 当前 `python` 命令的信息 |
   | Windows PowerShell | `where.exe python` | 匹配到的 Python 路径列表 |

   - 查询的命令名应与实际运行时一致：运行 `python3` 就查询 `python3`，运行 `python` 就查询 `python`。
   - PowerShell 中使用表内的 `Get-Command` 或明确写成 `where.exe`，不要直接照搬 CMD 的 `where python`。

2. 在 macOS 或 Linux 中，进一步列出 `python3` 的候选路径。

   ```bash
   which -a python3
   ```

   - `-a` 中的 `a` 是小写。
   - 列表最前面的路径，就是当前输入 `python3` 时生效的解释器。
   - 这里列出的是该命令能找到的候选路径，不应把它当作电脑上所有 Python 安装的完整清单。

   现场 macOS 的输出为：

   ```text
   /Library/Frameworks/Python.framework/Versions/3.14/bin/python3
   /Library/Frameworks/Python.framework/Versions/3.14/bin/python3
   /Library/Frameworks/Python.framework/Versions/3.12/bin/python3
   /usr/local/bin/python3
   /usr/bin/python3
   ```

   - 前两行路径完全相同，表示同一个 Python 被重复列出，并不代表安装了两个不同的 Python 3.14。
   - 列表还出现了 Python 3.12 的路径，以及 `/usr/local/bin/python3`、`/usr/bin/python3`。
   - 再执行 `which python3`，返回的仍是第一行的 3.14 路径。

   ![查询当前 Python 路径，并列出多个候选解释器](assets/shot_00_09_15.png)

### 不改默认命令，也能选择其他版本

- 想临时使用另一个 Python，不必先修改默认的 `python3` 指向。
- 可以直接使用解释器的完整路径，也可以使用已安装且能找到的带版本号命令。

1. **使用完整路径调用。**

   在现场 macOS 的候选列表中，选择 `/usr/bin/python3`，查看它的版本：

   ```bash
   /usr/bin/python3 --version
   ```

   观察结果：

   ```text
   Python 3.9.6
   ```

   - 这次执行的是明确指定的 `/usr/bin/python3`，而不是默认的 Python 3.14。
   - 这个路径来自演示电脑；在自己的电脑上，应使用刚才查询到的实际路径。

   ![通过完整路径调用 Python，得到 3.9.6 版本](assets/shot_00_10_20.png)

2. **使用带版本号的命令调用。**

   演示电脑同时安装了 Python 3.12 和 Python 3.14。先查看默认命令的版本：

   ```bash
   python3 --version
   ```

   观察结果：

   ```text
   Python 3.14.6
   ```

   再明确调用 Python 3.12：

   ```bash
   python3.12 --version
   ```

   观察结果：

   ```text
   Python 3.12.9
   ```

   - `python3.12` 是另一个命令名，不是在 `python3` 后面添加版本参数。
   - 这种方式的前提是对应版本已经安装，并且终端能够找到这个命令。
   - 两个 Python 项目可以选择不同版本的解释器运行，不必都使用默认版本。

   ![使用 python3.12 命令明确选择 Python 3.12](assets/shot_00_10_36.png)

### 把路径核对作为环境排查的第一步

- 遇到以下情况，先查当前解释器路径，再核对版本：
  - 运行出来的版本与预期不符。
  - 明明安装了 Python，终端却找不到。
  - 某个 Python 包明明安装过，运行程序时却无法导入。
    - 一种可能是：安装包时使用的 Python，与当前运行程序的 Python 不是同一个。
- 不要只记住“电脑上装过哪个版本”，要能确认“这个终端此刻正在使用哪一个”。

## 识别 conda 并切换环境管理方式

### 先看终端是否进入了 conda

- 打开终端后，如果命令行最前面总有 `(base)`，通常说明你安装了 Miniconda 或 Anaconda，并且当前已进入 conda 的默认环境。
  - 本课将这两类工具统称为 **conda**。
  - `base` 是环境名，不是项目目录名。
  - 按默认安装方式配置后，conda 可能在每次启动终端时自动激活 `base`；此时输入 `python`，运行的是 conda 环境中的 Python。

- 现场在 macOS 的 `(base)` 环境中，用下面两条命令检查了版本和解释器位置。这些查询不要求进入特定项目目录：

  ```bash
  python --version
  which python
  ```

  - 对应结果分别是：

    ```text
    Python 3.13.12
    ```

    ```text
    /Users/libo/miniconda3/bin/python
    ```

  - 路径中的 `miniconda3` 说明，此时使用的不是此前安装的系统级 Python，而是 Miniconda 中的解释器。
  - 现场曾将 `--version` 误写成 `--versin`，出现 `unknown option --versin`；这是参数拼写错误，改正后即可查询。

  ![base 环境中的 Python 版本与 Miniconda 解释器路径](assets/shot_00_28_55.png)

- 如果你没有使用 conda，可以跳过下面的切换操作，继续下一节创建项目虚拟环境。
- 如果看到了 `(base)`，先选择环境管理路线，不要立即跟着下一节创建 `.venv`。

### conda 与项目内的 venv 有什么不同

- conda 在系统中集中管理多个**命名环境**。
  - 默认环境叫 `base`，也可以自行创建 `myenv312`、`myenv314` 等环境。
  - 每个环境可以有自己的 Python 版本和第三方包。
  - 系统 Python 与 conda 可以共存。

- 本课使用的 venv 方式，会把环境放在项目内的 `.venv` 目录中；conda 的这套集中管理方式则不在项目中创建这样的目录。
  - 例如，`project_A` 约定使用 `myenv312`，`project_B` 约定使用 `myenv314`。
  - 哪个项目对应哪个 conda 环境，需要开发者自己维护这层对应关系，不能仅靠项目目录中的 `.venv` 判断。
  - 项目内的 `.venv` 更直观。在 vibe coding 场景中，AI Agent 也更容易从项目结构中识别环境上下文。

  ![conda 集中管理命名环境，项目通过约定选择各自的环境](assets/handout-02.webp)

- 接下来选择一条路线：
  1. **继续使用 conda**：保留已有的环境管理方式，不要再在 conda 环境上叠加 venv。
  2. **跟随课程改用 venv**：先取消 conda 的自动激活，并离开当前 conda 环境，再创建项目的 `.venv`。
     - 本课程后续统一使用这条路线。
     - 两套环境叠在一起容易混淆当前解释器和依赖的归属。

**conda 与 venv 的路线选择**

```mermaid
flowchart TD
    A["选择环境管理方式"] --> B{"使用哪条路线？"}
    B -->|"保留 conda"| C["集中管理命名环境"]
    C --> D["自行维护项目与环境的对应关系"]
    D --> E["不再叠加 venv"]
    B -->|"跟随课程使用 venv"| F["取消 conda 自动激活"]
    F --> G["离开当前 conda 环境"]
    G --> H["创建项目内的 .venv"]
```

### 改用 venv：关闭 conda 自动激活

以下操作不要求进入项目目录，可以在当前能够运行 `conda` 的终端中完成。

1. 查看 conda 版本。

   ```bash
   conda --version
   ```

2. 根据版本选择一条配置命令，关闭自动激活。

   - 早于 `24.9` 的版本使用：

     ```bash
     conda config --set auto_activate_base false
     ```

   - `24.9` 及以后的版本使用：

     ```bash
     conda config --set auto_activate false
     ```

   - 这里存在配置项改名的版本差异。
     - 新版仍接受 `auto_activate_base`，但可能打印该配置项已弃用的警告。
     - 旧版使用前者；新版两者都认。选择你机器上不报错的写法即可，不需要把两条都执行一遍。
     - 课堂演示使用的是较新的 `26.1` 版本，因此选择了 `auto_activate`。

3. 关闭终端，再重新打开一个终端窗口。

   - 新窗口的提示符前应不再出现 `(base)`。
   - 修改配置后，旧窗口仍可能显示 `(base)`；不要据此判断设置失败。
   - 现场重开窗口后，新窗口已经没有 `(base)`，后方旧窗口仍保留该标记。

   ![重开终端后，新窗口不再带 base，旧窗口仍保留原环境状态](assets/shot_00_29_27.png)

### 需要时重新进入或退出 conda

- 关闭自动激活**不等于卸载 conda**。以后需要使用默认 conda 环境时，仍可执行：

  ```bash
  conda activate
  ```

- 需要退出当前 conda 环境时，执行：

  ```bash
  conda deactivate
  ```

  - 这用于退出当前会话中的 conda 环境。
  - 前面的配置命令用于控制以后新开终端时是否自动激活，两者作用不同。

- 进入下一节前，完成一次条件检查：
  - 已明确选择继续使用 conda，还是跟随课程使用 venv。
  - 若选择 venv，新开的终端不再自动出现 `(base)`，当前也未处于其他已激活的环境。
  - 后续创建项目 `.venv` 时，不在 conda 环境上叠加操作。

## 为后端创建并管理项目虚拟环境

### 为什么每个项目都需要自己的环境

- 一台电脑上可能有多个 Python，不同项目也可能需要不同的 Python 版本。
  - 前一节已经学会选择解释器；接下来还要解决第三方依赖的归属问题。
- 第三方库是别人开发、供项目使用的工具，例如前端用过的 anime.js；Python 生态中也有大量这样的库。
  - 不使用项目虚拟环境时，库通常安装到所用 Python 的 `site-packages` 中，跟着 Python 安装环境走，而不是跟着项目走。

假设电脑上只有一个 Python 3.14，三个项目共用它：

- `project_A` 和 `project_C` 需要 `pandas 2.2.1`。
- `project_B` 需要 `pandas 2.3.0`。
- 如果把公共环境中的 pandas 更新成 `2.3.0`，原来的 `2.2.1` 就被替换了。
  - `project_B` 的需求得到满足，`project_A` 和 `project_C` 却可能因此报错。

![三个项目共用一个 Python，所需 pandas 版本不同导致冲突](assets/shot_00_12_33.png)

解决办法沿用前端依赖管理的规矩：**依赖应该跟着项目走。**

- 前端项目各有自己的 `node_modules`。
- Python 项目各有自己的**虚拟环境（virtual environment）**。
  - Python 自带的 `venv` 工具可以创建这种环境。
  - 每个环境使用选定的 Python，并分别保存第三方包及其版本，不与其他项目共用一份安装。

![一台电脑上的多个 Python，通过 venv 为各项目提供独立的解释器与依赖环境](assets/handout-01.webp)

### 保留现有前端结构，给后端安个家

本次只在贯穿课程的 `zero-to-tech` 项目中操作，不需要另外创建 `project_A`、`project_B`。

1. 确认已经完成上一节的环境路线检查。
   - 跟随本课使用 venv 时，当前终端不要处于 conda 环境中，也不要叠加其他已激活的环境。
   - 先用前面学过的版本与路径查询方法，确认创建环境时要使用哪个 Python。

2. 进入已有项目，创建后端目录。

   macOS、Linux：

   ```bash
   cd ~/zero-to-tech
   mkdir backend
   cd backend
   ```

   - Windows 先进入自己实际存放的 `zero-to-tech` 目录，再执行相同的 `mkdir backend` 和 `cd backend`。
   - `backend` 就是“后端”的意思，后续后端代码放在这里。
   - 用 VS Code 打开现有项目；现场是在项目根目录执行 `code .` 打开的。

3. **不要为了目录对称，把前端搬进新建的 `frontend/`。**
   - 新建全栈仓库时，常见 `frontend/` 与 `backend/` 并列。
   - 当前仓库从模块 3 的静态页，逐步发展成 React、Next 项目，前端一直放在根目录。
   - 只要现有结构不妨碍工作，就不必为了对称重构。
     - 前端仍在根目录运行 `npm run dev`。
     - 后端在 `backend/` 中独立工作。
     - 4.6 已配置的 Nginx 路径继续有效，不需要调整。
   - 将来确实需要拆分仓库等结构变化时，再考虑移动。

前后端的独立，不在于目录是否对称，而在于**独立的进程、独立的依赖和独立的部署方式**。

### 创建并激活 `backend/.venv`

1. 确认当前目录是 `zero-to-tech/backend`，创建虚拟环境。

   macOS、Linux：

   ```bash
   python3 -m venv --prompt=zero-to-tech .venv
   ```

   Windows 使用此前已确认可用的 Python 3 命令，例如：

   ```powershell
   python -m venv --prompt=zero-to-tech .venv
   ```

   - **用哪个 Python 执行创建命令，环境就使用哪个 Python 版本。**
     - 如果当前 `python3` 是 Python 3.14，创建的就是 Python 3.14 环境。
     - 需要其他已安装的版本时，按前节的方法选择对应解释器，再执行创建命令。
     - `venv` 不会因为目录名或提示符名称而替你选择版本。
   - `.venv` 是实际创建的目录名。
     - 名称并非强制，但这是约定俗成的写法，VS Code 等工具和 AI 容易识别，建议保留。
   - `--prompt=zero-to-tech` 指定激活后显示的提示符名称。
     - 它只改变显示名称，不会把目录改成 `zero-to-tech`。

2. 查看创建结果。

   macOS、Linux：

   ```bash
   ls -a
   ```

   Windows 可以在 VS Code 资源管理器中查看 `backend`。

   - 应当看到新增的 `.venv` 文件夹。
   - 现场使用 `ls -la` 查看，也列出了这个目录。
   - **这个文件夹就是项目虚拟环境本身**，其中有项目使用的 Python，以及后面会用到的 pip 工具。
   - 此时只是创建完成，还没有让当前终端使用它。

   ![backend 中已创建 .venv，终端尚未出现激活标记](assets/shot_00_32_35.png)

3. 在当前 `backend` 目录中，按终端类型激活环境。

   - macOS、Linux：

     ```bash
     source .venv/bin/activate
     ```

   - Windows CMD：

     ```bat
     .venv\Scripts\activate
     ```

   - Windows PowerShell：

     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```

4. 观察提示符。

   现场 macOS 提示符变为：

   ```text
   (zero-to-tech) libo@Mac backend %
   ```

   - 前面的 `(zero-to-tech)` 表示当前终端已激活这个项目环境。
   - 后面的 `backend` 表示当前所在目录；它与括号中的环境提示名称不是同一回事。

   ![激活 backend/.venv 后，提示符前出现 zero-to-tech](assets/shot_00_32_54.png)

### 核对版本与解释器路径

保持终端位于 `backend`，并处于刚激活的环境中。

1. 查看 Python 版本。

   ```bash
   python --version
   ```

   macOS、Linux 还可以检查：

   ```bash
   python3 --version
   ```

   - 版本应与创建环境时选用的 Python 一致。
   - 在本课 macOS 环境中，激活后 `python` 与 `python3` 都指向项目解释器。
   - 即使环境外只有 `python3`、不认识 `python`，激活后也可以直接使用 `python`。

2. 按前节对应平台的方法核对路径。

   macOS、Linux：

   ```bash
   which python
   which python3
   ```

   应分别指向类似下面的位置：

   ```text
   /Users/你的用户名/zero-to-tech/backend/.venv/bin/python
   /Users/你的用户名/zero-to-tech/backend/.venv/bin/python3
   ```

   Windows PowerShell：

   ```powershell
   Get-Command python
   ```

   Windows CMD：

   ```bat
   where python
   ```

   - Windows 当前生效的解释器应位于项目的 `backend\.venv\Scripts\` 中。
   - 用户名和项目绝对路径可以不同，关键是路径属于**当前项目的 `.venv`**，不是全局或其他项目。

**激活后核验项目解释器**

```mermaid
flowchart TD
    A["在已激活的 backend 终端中检查"] --> B{"Python 版本与创建时一致？"}
    B -->|"是"| C{"解释器路径属于当前项目 .venv？"}
    B -->|"否"| D["核对创建时选用的解释器与当前环境"]
    C -->|"是"| E["版本与项目归属均已确认"]
    C -->|"否"| D
```

### 用现场对照理解版本和提示符

下面是演示中的差异，不需要再照着创建两个练习项目：

| 对照项目 | 创建时选择 | 观察结果 |
| --- | --- | --- |
| `project_A` | Python 3.12，不指定提示符 | 激活后显示 `(.venv)`；`python`、`python3` 都返回 `Python 3.12.9`；退出后 `python3` 恢复为 `Python 3.14.6` |
| `project_B` | 默认的 Python 3.14，指定提示符 `project_B` | 激活后显示 `(project_B)`，实际目录仍是 `.venv` |

- 书面示例也给 `project_A` 指定过 `project_A` 提示符；这只是名称变体，不是另一种环境管理方式。
- 前面的隔离示意图把 A 配为 Python 3.14、B 配为 Python 3.12，与现场选择相反。
  - 示意图表达的是“各项目可以独立选择”，并非要求 A、B 固定使用某个版本。
  - 实际版本以创建时调用的解释器，以及激活后的查询结果为准。

### 退出、重新激活与终端会话

1. 在当前已激活的 `backend` 终端中退出环境：

   ```bash
   deactivate
   ```

   - `(zero-to-tech)` 应从提示符前消失。
   - 当前目录仍是 `backend`，但 Python 命令恢复使用激活前的环境。
   - 退出不会删除 `.venv`，不需要重新创建。

2. 保持在 `backend`，使用前面对应平台的激活命令重新进入。
   - 验收：提示符重新出现 `(zero-to-tech)`，解释器路径再次指向 `backend/.venv`。
   - 此后养成习惯：**进项目干活，先激活环境。**

3. 理解激活只影响当前终端会话。
   - 关闭终端会话，也就结束了该会话中的激活状态。
   - 另开一个普通终端，不会自动继承旧终端的虚拟环境。
   - 即使两个窗口进入同一个目录，也不能据此认定它们都已激活。
   - 现场新开的未激活 macOS 终端执行 `python --version`，返回：

     ```text
     zsh: command not found: python
     ```

     - 背景中的旧终端仍能使用环境里的 Python 3.12.9。
     - 这说明两个会话使用的环境不同，不是 Python 突然失效。

**虚拟环境的终端会话状态**

```mermaid
flowchart TD
    A["当前终端未激活项目环境"] -->|"执行激活命令"| B["当前终端使用项目环境"]
    B -->|"deactivate"| A
    B -->|"关闭终端"| C["该会话结束"]
    B -->|"另开普通终端"| D["新会话不继承激活状态"]
    D -->|"在新会话中激活"| E["新会话使用项目环境"]
    A --- F["退出不删除 .venv；当前目录不变"]
```

### 让 VS Code 帮助激活环境

1. 打开 VS Code 左侧“扩展”面板，搜索 `Python`。
   - 安装 Microsoft 发布的 **Python** 扩展，获得 Python 语法高亮、补全和调试等支持。
   - 现场还展示了 Microsoft 的 Python Debugger、Pylance 和 **Python Environments**；其中 Python Environments 提供环境识别与管理能力。

   ![VS Code 中搜索 Python，可见 Microsoft 发布的 Python 相关扩展](assets/shot_00_33_37.png)

2. 让扩展识别项目中的 `.venv`，然后**新开一个集成终端**。
   - 自动激活针对新终端，不要只观察此前已经打开的终端。
   - 现场验证时，VS Code 打开的是 `backend` 文件夹；其中直接包含 `.venv`。
   - 新终端自动执行了该环境的激活命令，随后显示 `(zero-to-tech)`。

   ![VS Code 打开 backend 后，新集成终端自动激活其中的 .venv](assets/shot_00_34_25.png)

- 这类自动激活是编辑器提供的便利，不代表所有新终端都会继承旧会话。
- 如果新终端没有激活，仍按前面的平台命令手动激活，并核对解释器路径。

### 把虚拟环境排除在 Git 之外

- `.venv` 与前端的 `node_modules` 一样，是本地生成、体积不小、可以重建的内容，不应提交到 Git。

1. 打开 **`zero-to-tech` 根目录**中的现有 `.gitignore`。
2. 保留已有前端等忽略规则，追加一行并保存：

   ```gitignore
   backend/.venv/
   ```

   ![项目根目录的 .gitignore 已追加 backend/.venv/](assets/shot_00_35_33.png)

本节只建立环境，不安装第三方包。继续下一节前，让 `backend` 终端保持激活状态。

## 运行 JSON 脚本并识别 Python 代码结构

### 创建并运行第一个 Python 程序

API 返回给调用方的数据通常是 JSON。先用 Python 生成一段 JSON，体验后端程序最基本的运行方式。

1. 确认终端位于 `zero-to-tech/backend/`，并且已经激活上一节创建的虚拟环境。
   - 提示符前应带有 `(zero-to-tech)`。
   - 如果尚未激活，按上一节对应平台的步骤重新激活，不要重新创建环境。
   - 运行前还要确认：当前目录下确实有接下来要执行的文件。

2. 在 VS Code 的 `backend/` 目录中新建 `first_json.py`，写入并保存以下代码。
   - Python 代码文件的后缀是 `.py`。
   - 现场演示在 macOS 终端中用 `touch first_json.py` 创建空文件；直接在 VS Code 中新建同名文件也可以。

   ```python
   import json

   site_name = "zero-to-tech"

   def make_data():
       data = {"message": "hello, world", "from": site_name}
       return json.dumps(data)

   print(make_data())
   ```

3. 回到已激活环境、当前目录为 `backend/` 的终端，运行脚本：

   ```bash
   python3 first_json.py
   ```

   - 现场演示使用的是下面这条命令：

     ```bash
     python first_json.py
     ```

   - 在本课已核对过的虚拟环境中，`python` 和 `python3` 指向同一份解释器，因此可以直接用 `python`，不必强制输入 `python3`。

4. 观察终端输出：

   ```json
   {"message": "hello, world", "from": "zero-to-tech"}
   ```

   - 出现这段 JSON，随后返回提示符且没有报错，说明这个脚本已成功运行，当前 Python 环境可以工作。

   ![在已激活的 backend 环境中运行 first_json.py，终端成功输出 JSON](assets/shot_00_37_49.png)

运行 Python 脚本的基本方式，就是 **`python` 或 `python3` 加一个 `.py` 文件名**。本例不需要手动构建、编译，也不需要浏览器：此前的 JavaScript 代码由浏览器运行，这里的 Python 代码由终端调用的 Python 解释器运行。

### 顺着脚本认识代码结构

这里不要求一次掌握全部语法。先做到看到代码时，能辨认引入工具、保存数据、定义函数和输出结果的位置；具体语法可以边用边查。

1. **`import json`：引入处理 JSON 的工具。**
   - `import` 用来引入库。
   - `json` 随 Python 一起提供，属于标准库，不需要另外安装。

2. **`site_name = "zero-to-tech"`：定义变量。**
   - 基本写法是 `名字 = 值`。
   - 变量名是 `site_name`，保存的字符串是 `"zero-to-tech"`。
   - 后面构造数据时使用 `site_name`，取到的就是这个值。

3. **`def make_data():`：定义函数。**
   - `def` 用来定义函数，这里的函数名是 `make_data`。
   - 函数体由下面缩进的两行组成。
   - JavaScript 用花括号 `{}` 圈定代码块；Python 用缩进表示代码块，缩进本身就是语法。
     - 同一层缩进对齐的行属于同一块。
     - 缩进写错可能导致报错。有人开玩笑说学 Python 要准备“游标卡尺”，调侃的就是这条规矩。

4. **`data = {"message": "hello, world", "from": site_name}`：在函数里构造字典。**
   - 字典（dictionary）用键和值组织数据。
   - 本例包含两项：
     - `"message"` 对应 `"hello, world"`。
     - `"from"` 对应变量 `site_name` 的值。
   - 这里的花括号用于表示字典，不是用来圈定函数体。

5. **`return json.dumps(data)`：把字典转换为 JSON 文本并返回。**
   - `json.dumps(data)` 将 Python 字典转换成 JSON 格式的字符串。
   - `return` 指定函数返回的结果。
   - 因此，调用 `make_data()` 得到的是这段 JSON 文本，而不是直接把字典输出到终端。

6. **`print(make_data())`：调用函数并打印结果。**
   - `make_data()` 先执行函数，取得返回值。
   - `print(...)` 再把这个返回值显示到终端。
   - 这一行顶格书写，位于函数外，不属于函数体。

### 分清标准库与第三方库

- **标准库随 Python 提供，使用时直接 `import`，不用另行安装。**
  - 本例的 `json` 用于处理 JSON。
  - 其他常见成员包括：
    - `datetime`：处理日期和时间。
    - `random`：生成随机数。
    - `os`：与操作系统打交道，例如处理文件、路径和环境变量。
    - `http.server`：提供一个能接收网络请求的小服务器，后续课节会用到。

- **第三方库不是 Python 自带的，需要先安装，才能 `import`。**
  - 例如前面提到的 `pandas`。
  - 这与前端使用 `npm install` 安装 anime.js 的逻辑相似：先取得别人发布的工具，再在代码里使用。
  - 本项目的第三方库应安装到项目专属的 `.venv` 环境中；下一节再实际安装并验证它的落点，本节不需要安装任何第三方库。

## 安装 requests 并调用 API

### 先运行一次，读懂缺少模块的报错

- 前一节 `first_json.py` 使用的 `json` 是标准库，Python 自带，直接 `import` 就能用。
- 本次使用第三方库 `requests` 发起网络请求，可以把它理解成“代码版的 curl”。
  - 我们要重做前课 5.1 用 curl 查询公网 IP 的操作，只不过这次由 Python 程序调用 ipify API。

1. 在已有的 `zero-to-tech/backend` 目录中，新建并保存 `api_demo.py`：

   ```python
   import requests

   resp = requests.get("https://api.ipify.org?format=json")
   print(resp.json())
   ```

   - `import requests`：导入发送网络请求所需的库。
   - `requests.get(...)`：请求指定地址，把响应保存在变量 `resp` 中。
   - `resp.json()`：把响应中的 JSON 解析为 Python 数据。
   - `print(...)`：把解析结果打印到终端。

2. 确认终端当前位于 `backend`，并沿用前一节已激活的项目虚拟环境，运行脚本：

   ```bash
   python3 api_demo.py
   ```

   - 课堂在已激活的环境中使用的是 `python api_demo.py`；这里沿用前面已核对过、指向项目环境的命令即可。

3. 如果环境尚未安装 `requests`，会看到：

   ```text
   ModuleNotFoundError: No module named 'requests'
   ```

   - **报错是线索**：Python 找不到名为 `requests` 的模块。
   - 失败发生在第 1 行 `import requests`，此时还没有请求 API。
   - `requests` 不是标准库，必须先安装，才能导入使用。

   ![运行 api_demo.py 后，报错指向第 1 行缺少 requests 模块](assets/shot_00_42_15.png)

### 用 pip 安装，并确认安装位置

- **pip 是 Python 的包管理器**，本课安装 Python 时已一并安装。
  - 第三方库发布在 PyPI 上，可以通过 pip 安装。
  - 它之于 Python，类似 npm 之于 Node；前面用 `npm install` 安装 anime.js，这里改用 `pip install`。

1. 安装前，先看终端提示符，确认带有 `(zero-to-tech)`。

   - 如果没有，先按前节的方法激活 `backend/.venv`，再继续。
   - **养成习惯：每次装包前先确认项目环境。** 忘记激活，可能把包装到环境外；随后用项目解释器运行代码，仍然会报“找不到模块”。

2. 在已激活环境的 `backend` 终端中安装：

   ```bash
   pip install requests
   ```

   - 留意安装输出：除了 `requests`，还会安装 `certifi`、`charset-normalizer`、`urllib3`、`idna`。
   - 这些不是多装了无关内容，而是 `requests` 自身需要的依赖，即**依赖还有依赖**；npm 中也有同样的关系。
   - 课堂安装完成时的输出如下；你实际安装到的版本可能不同：

     ```text
     Successfully installed certifi-2026.6.17 charset_normalizer-3.4.9 idna-3.18 requests-2.34.2 urllib3-2.7.0
     ```

   - 课堂中，安装完成后，编辑器里 `requests` 下方的黄色波浪线也消失了。

3. 查询包的信息，重点检查它装到了哪里：

   ```bash
   pip show requests
   ```

   课堂输出中的关键字段：

   ```text
   Name: requests
   Version: 2.34.2
   Location: /Users/libo/zero-to-tech/backend/.venv/lib/python3.14/site-packages
   Requires: certifi, charset_normalizer, idna, urllib3
   ```

   - `Version` 是已安装版本。
   - `Requires` 列出它依赖的包。
   - **`Location` 应指向当前项目的 `.venv` 内部**，而不是其他项目或全局环境。
     - 用户名、Python 版本和平台路径会不同；核对的是安装位置是否属于当前项目环境。
     - 如果包明明装过却仍无法导入，就回到前节的解释器路径核对，检查运行脚本与安装包是否使用同一个环境。

   ![pip show requests 的 Location 指向 backend/.venv 内的 site-packages](assets/shot_00_44_32.png)

4. 在 VS Code 资源管理器中展开 `pip show` 给出的 `site-packages` 路径，查看包目录。

   - 课堂 macOS 环境中的位置是 `.venv/lib/python3.14/site-packages`，其中可以看到 `requests` 及其依赖。
   - macOS、Linux 也可以在 `backend` 目录执行以下命令查看：

     ```bash
     ls .venv/lib/python*/site-packages/
     ```

   - 这一步把虚拟环境的隔离作用落到了实处：包安装在项目自己的环境里，不占用全局环境，也不与其他项目共用同一份安装。

   ![site-packages 中可见 requests、certifi、charset_normalizer、idna 和 urllib3 等目录](assets/shot_00_44_55.png)

**安装 requests 并核验依赖归属**

```mermaid
flowchart TD
    A{"已激活 backend/.venv？"} -->|"否"| B["先激活项目环境"]
    B --> C["pip install requests"]
    A -->|"是"| C
    C --> D["pip show requests"]
    D --> E{"Location 属于当前项目 .venv？"}
    E -->|"是"| F["在对应 site-packages 中查看包与依赖"]
    E -->|"否"| G["核对安装与运行是否使用同一环境"]
```

- pip 的其他常用操作可以按需查用；下面是命令格式，`包名` 和 `版本` 是需要替换的占位内容，不必在本次练习中逐条执行：

  | 用途 | 命令格式 |
  |---|---|
  | 安装包 | `pip install 包名` |
  | 安装指定版本 | `pip install 包名==版本` |
  | 查看已安装的包 | `pip list` |
  | 查看某个包的信息 | `pip show 包名` |
  | 卸载包 | `pip uninstall 包名` |

### 重新调用 API，区分字典与 JSON 文本

1. 保持终端位于 `backend`，项目环境仍处于激活状态，再次运行：

   ```bash
   python3 api_demo.py
   ```

2. 这次应打印包含公网 IP 的结果。书面示例为：

   ```text
   {'ip': '114.86.123.45'}
   ```

   - 课堂使用 `python api_demo.py`，实际得到的是 `{'ip': '209.141.46.182'}`。
   - 你的 IP 不必与示例一致；关键是请求成功，返回结果中有 `ip` 字段。

   ![安装 requests 后重新运行 api_demo.py，成功打印公网 IP](assets/shot_00_45_30.png)

- 这与前课用 curl 查询公网 IP 做的是同一件事，但现在是**程序在调用 API**。
  - API 是面向计算机程序使用的接口；以后自己的后端程序，也可以这样调用其他服务的 API。

- 这次输出里的单引号，与前节 JSON 输出里的双引号，反映的是两种不同的数据形态：

  | 表达式 | 得到的内容 | 打印时的表现 |
  |---|---|---|
  | `resp.json()` | 将响应中的 JSON 解析成 Python 字典 | 本例显示为 `{'ip': '...'}` |
  | `json.dumps(...)` | 将 Python 数据转换为 JSON 文本 | JSON 的键名和字符串使用双引号 |

  - `print(resp.json())` 打印的是 **Python 字典**，本例中字典的字符串显示为单引号。
  - 前节 `first_json.py` 打印的是 `json.dumps(...)` 生成的 **JSON 文本**，JSON 规定字符串使用双引号。
  - 可以先用“字典 ≈ JSON”帮助理解二者的对应关系，但不要把它们当成同一种东西：一个是程序内的数据，另一个是文本。

**JSON 文本与 Python 字典的转换**

```mermaid
flowchart LR
    A["响应中的 JSON 文本"] -->|"resp.json()"| B["Python 字典"]
    B -->|"json.dumps(...)"| C["JSON 文本"]
    B -->|"print(...)"| D["本例显示单引号字典"]
    C -->|"print(...)"| E["键名和字符串使用双引号"]
```

## 记录并恢复项目依赖

### 用清单交付依赖，而不是交付 `.venv`

- 项目的 `.venv` 已被 Git 忽略，但代码仍然需要其中安装的第三方库。
  - 别人拿到项目时，需要知道应当安装 `requests` 以及它依赖的包。
  - 以后把代码拉到服务器上，也需要重新安装这些依赖。
- Python 用 `requirements.txt` 记录依赖清单。
  - 它需要手动生成，不会因为安装了包就自动出现。
  - `.venv` 留在各自的机器上，`requirements.txt` 则跟着项目代码走。

### 生成并查看 `requirements.txt`

1. 在 `zero-to-tech/backend` 目录中操作，并确认已激活此前创建的项目虚拟环境。
   - 本次沿用上一任务已经安装好 `requests` 的环境。
   - 现场终端的环境提示符为 `(zero-to-tech)`；自定义提示符不改变虚拟环境目录仍为 `.venv` 这一点。

2. 导出当前环境中的依赖及其版本：

   ```bash
   pip freeze > requirements.txt
   ```

   - `>` 将命令输出写入 `requirements.txt`。
   - 现场执行后直接返回提示符，没有额外的终端输出；生成的文件位于 `backend/requirements.txt`。

3. 查看生成的文件。
   - 可以直接在 VS Code 中打开它。
   - macOS、Linux 终端可使用：

     ```bash
     cat requirements.txt
     ```

   - Windows PowerShell 可使用：

     ```powershell
     Get-Content requirements.txt
     ```

   现场生成的文件内容为：

   ```text
   certifi==2026.6.17
   charset-normalizer==3.4.9
   idna==3.18
   requests==2.34.2
   urllib3==2.7.0
   ```

   ![在 backend 中导出依赖清单，生成的 requirements.txt 列出五个包及固定版本](assets/shot_00_47_36.png)

   - 每个包占一行，`==` 后面是固定的版本号。
   - 清单不只有直接安装的 `requests`，还包括它需要的包，也就是“依赖的依赖”（传递依赖）。
   - 书面示例中的 `charset-normalizer` 为 `3.4.8`，现场实际导出的是 `3.4.9`；其余四行相同。应保留自己环境实际导出的版本，不必为了对齐示例手改清单。

### 在其他机器上恢复依赖

1. 别人或服务器拿到项目后，先按前面的步骤准备 Python、创建并激活项目虚拟环境。
   - 依赖清单负责记录包，不代替 Python 安装和虚拟环境创建。
   - 执行安装前仍要确认当前使用的是项目环境，避免装到全局环境中。

2. 在包含 `requirements.txt` 的 `backend` 目录执行：

   ```bash
   pip install -r requirements.txt
   ```

   - 注意 `-r` 前有一个短横线；它让 `pip` 按文件中的清单安装。
   - 这条命令会安装清单所记录的依赖及其指定版本，可类比前端拿到项目后执行 `npm install`。
   - 本次现场展示了恢复命令，没有实际执行恢复安装，也没有展示安装结果。

3. 将 `backend/requirements.txt` 纳入 Git。
   - 沿用此前的 Git 提交流程，让它与代码一起提交。
   - 截图中该文件旁的 `U` 表示它当时仍是未跟踪文件；生成文件不等于已经提交。
   - 继续保留项目根目录 `.gitignore` 中的 `backend/.venv/` 忽略规则，不要把虚拟环境一并提交。
   - 到模块 7 在服务器上安装依赖时，将继续使用这份清单。

**在其他机器上恢复项目依赖**

```mermaid
flowchart TD
    A["随代码提交 backend/requirements.txt"] --> B["其他机器取得项目"]
    B --> C["准备 Python"]
    C --> D["创建并激活项目虚拟环境"]
    D --> E["确认当前使用项目环境"]
    E --> F["进入含 requirements.txt 的 backend 目录"]
    F --> G["pip install -r requirements.txt"]
    G --> H["按清单安装依赖及指定版本"]
    A --- I["backend/.venv/ 继续由 Git 忽略"]
```

### 对照前端与后端的依赖管理

| 作用 | 前端 | Python 后端 |
| --- | --- | --- |
| 安装第三方包的工具 | `npm` | `pip` |
| 本机安装目录，不进 Git | `node_modules/` | `.venv/` |
| 随代码提交的依赖清单 | `package.json` | `requirements.txt` |

- 这里对照的是角色，不是文件格式。
  - 前端已有的 `package.json` 用 JSON 记录依赖，也包含 `scripts` 等配置。
  - 本次生成的 `requirements.txt` 是逐行记录包名和固定版本的文本清单。

现在已经能够用 Python 生成 JSON，并通过请求接收 JSON。下一节再进入 HTTP 与 API 服务的实现。

## 课后自测

### 定位当前解释器并选择 Python 版本

**独立检查：**

- 在自己的终端中查出当前 Python 命令对应的路径与版本。
- 查看候选路径，判断是否存在不同版本或重复路径。
- 如果已有其他版本，任选一种方式明确调用它，并用版本输出确认选择结果；不必为了练习额外安装版本。

### 独立检查

用现有项目完成检查，不要重新创建环境：

- `backend/.venv` 已存在，前端仍保留在项目根目录，既有 Nginx 配置未改动。
- 能退出并重新激活环境，确认提示符与解释器路径对应当前项目。
- 能区分 `.venv` 目录名、`zero-to-tech` 提示符名称和 Python 版本。
- 知道新终端需要重新激活；VS Code 自动激活时，也会检查实际生效的路径。
- 根目录 `.gitignore` 已包含 `backend/.venv/`。

### 独立检查

- 在已激活的 `backend` 环境中运行 `first_json.py`，确认终端输出与上面的 JSON 一致。
- 对照脚本指出：
  - 哪一行引入标准库。
  - 哪一行定义变量。
  - 哪两行属于 `make_data()` 的函数体。
  - 哪一步把字典转换成 JSON 文本。
  - 哪一行真正把结果显示到终端。

### 独立检查

- 不修改 `api_demo.py`，独立确认：
  - 能说明首次报错为什么发生在导入阶段，而不是 API 请求阶段。
  - 能用包信息找到 `requests` 的安装位置，并确认它属于 `backend/.venv`。
  - 能成功运行脚本，取得带 `ip` 字段的结果。
  - 能解释为什么这次打印出单引号，而前节生成的 JSON 文本使用双引号。

### 独立检查：项目是否已经能够交接

不必重做前面所有操作，用现有项目检查以下结果：

- **运行环境可确认**：能验证 Python 版本，并按当前平台查询解释器路径；发现版本不符、命令找不到或包无法导入时，先核对实际使用的解释器。
- **项目环境可管理**：能进入、退出并重新激活 `backend` 的 `.venv`；进项目干活先激活，安装包前先看环境提示符，不叠加使用 conda 与 venv。
- **程序可运行、结构可辨认**：能运行已有的 `.py` 文件，并在 `first_json.py` 中认出 `import`、变量、`def`、缩进、`return`、字典和 `print`。
- **两类库可区分**：知道 `json`、`datetime`、`random`、`os`、`http.server` 等标准库随 Python 提供，而 `requests` 这样的第三方库需要另行安装。
- **依赖落点可核对**：能用前面学过的 `pip show` 检查包是否装在项目环境中，并能运行已有的 `api_demo.py` 发起请求。
- **依赖可交付**：`backend/requirements.txt` 已记录当前依赖并纳入 Git，`.venv` 仍被忽略；知道如何在准备好的项目环境中按清单安装。
