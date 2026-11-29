# Starting with Git

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### Git

###### Git commands

###### Starting with Git

          - 在本主题中，我们将开始探索 Git，这是 control 和 merge 你的 code versions 的 essential tool。我们将学习 Git 是什么、为什么我们需要使用它、如何安装它，以及一些重要的 configuration settings。

          - Git 是什么？

            - **Git** 是一个 distributed version control system，它帮助 developers track 和 record files 中的 changes。这些 files 可以包含任何你想处理的内容，但在大多数情况下，Git 主要用于在 software development projects 中管理 **source code**。使用 Git，你可以：

              - Track 对 files 所做的每一个 modification；

              - 如果引入了 error，就 Roll back —— 你可以轻松地将你的 project revert 到一个 previous version；

              - Compare 你的 files 的不同 versions，帮助你 analyze 发生了什么变化；

              - 与他人同时 Collaborate 在同一个 project 上，使 coordinate changes 更加容易。

              - Merge 不同 contributors 所做的 changes 到 project 的单个 version 中。

            - 这被称为 **version control。** 这些 files 存储在你硬盘上的 folders 中。这被称为 **repository** （通常缩写为 repo）。Git 中有两种类型的 repositories：

              - **Local repo：**

                - 它只存在于你计算机的 local storage 上；

                - 它允许你独立工作，无需 internet connection；

                - 所有 changes 和 version history 都存储在本地，提供快速高效的工作流程。

              - **Remote repo：**

                - 它是你 local repository 的在线副本，通常托管在 GitHub、GitLab 或 Bitbucket 等平台上。

                - 它允许你通过互联网分享你的 code 和 changes，从而与他人 collaborate。

                - remote repository 充当 backup，确保你的工作安全且可从任何地方访问。

            - 在 local 和 remote repositories 之间 synchronize changes 的能力使 Git 成为团队合作和 distributed development 的出色工具。Git 是 *distributed* 的，也就是说，每个用户都拥有 repository 的完整副本，并可在发生故障时用于 restore 它。

            - 许多服务为 Git repositories 提供 hosting，其中最著名的包括 [GitHub](https://github.com/)、[Bitbucket](https://bitbucket.org/)、[GitLab](https://gitlab.com/gitlab-com)、[Codebase](https://www.codebasehq.com/)、[SourceForge](https://sourceforge.net/index/) 和 [SourceHut](https://sourcehut.org/)。我们只讨论 GitHub，因为它是这些资源中最受欢迎的。不过，如果你愿意，也可以改用上面列出的其他服务。

            - Git 是一款 free and open-source software，主要为 Linux 开发， 但它也支持大多数主流 operating systems，包括 macOS 和 Windows。接下来你将学习如何在这些系统上 install Git。

            - ![](../../media/33f83c2ceba057eb18cd10b57ef90d7695835dec2e253c584cea5e00f3936a03.png)

          - 安装 Git

            - **1. Windows**

            - 在 Windows 上有几种方式 install Git。最简单的方式是使用[graphical installer](http://git-scm.com/download/win)，你可以从官方网站下载它。安装之后，你需要选择所需的选项。对于 unattended installation，你也可以使用[Git Chocolatey package](https://chocolatey.org/packages/git)。

            - 另一种 install Git 的简单方式是安装 GitHub for Windows。这个 installer 包含 command-line utilities 和 GUI Git。你可以从[GitHub Desktop website](https://desktop.github.com/)下载 GitHub for Windows。

            - **2. Linux**

            - 对于 Linux，你只需打开一个 terminal，并使用你的 distribution package manager 来安装该应用程序。如果你有 Fedora（或其他类似的 distribution，例如 RHEL 或 CentOS），你可以使用 `dnf`：

            - 
              ~~~
              $ sudo dnf install git-all
              ~~~
              

            - 如果你有基于 Debian 的 distribution，例如 Ubuntu，请尝试 `apt`：

            - 
              ~~~
              $ sudo apt install git
              ~~~
              

            - **3. macOS**

            - 在 Mac 上有几种方式 install Git。

            - 你可以通过在 terminal 中输入以下 command 来安装 `Xcode Command Line Tools`：

            - 
              ~~~
              xcode-select --install
              ~~~
              

            - 然后你可以简单地检查 Git 是否已经 installed：

            - 
              ~~~
              $ git --version
              ~~~
              

            - 如果 Git 未 installed，系统会提示你 install 它。

            - 另一种方式是使用 `homebrew`，它可以从 terminal 中使用下面的 command 来 installed：

            - 
              ~~~
              /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install.sh)"
              ~~~
              

            - 关于 `homebrew` 的更多信息可以在[official homebrew website](https://brew.sh/)上找到。安装它之后，在 terminal 中运行：

            - 
              ~~~
              brew install git
              ~~~
              

            - 你也可以在安装 GitHub for Mac 时 install Git。它们的 GUI Git tool 有 install command line tools 的选项。你可以下载[GitHub client for Mac](https://desktop.github.com)。

            - 通常，installation 是成功的，但以防万一，我们建议你通过在 terminal 中运行 `git --version` command 来检查 Git 的最新 version 是否确实已经 installed。结果会类似下面这样：

            - 
              ~~~
              git version 2.33.1
              ~~~
              

            - Versions 会更新，所以你可能有不同的一个。在我们的示例中，这是 *2.33.1* version。

            - 这意味着 Git 已 installed，你可以开始使用它了。

          - Git settings

            - 既然我们已经成功 installed Git，现在是时候配置一些 settings 来个性化你的 Git environment 了。让我们从设置两个最关键的 settings 开始：你的 username 和 email address。这些 identifiers 会附加到你做的每一个 commit 上，有助于在 collaborative environment 中跟踪谁做了更改。这对于知道谁贡献了什么至关重要，这促进了 transparency 并保持了 accountability。

            - 打开 terminal 并 run 这些 commands：

            - 
              ~~~
              git config --global user.name "My Name"
              git config --global user.email myEmail@example.com
              ~~~
              

            - 现在你的 actions 会被标记上你的 name 和 e-mail address。因此，users 将始终知道谁对某些 changes 负责。通过添加 `--global` flag，你正在为系统上的所有 repositories 设置这些 configurations。然而，如果你想为某个特定 project 设置不同的 username 或 email，你可以省略 `--global` flag 并在该 project 的 directory 内 run 这些 commands：

            - 
              ~~~
              git config user.name "My Name"
              git config user.email projectEmail@example.com
              ~~~
              

            - 为了确认你的 settings 已被正确保存，你可以使用以下 command：

            - 
              ~~~
              git config --global --list # you can omit the --global flag
              ~~~
              

            - 这会显示当前为 Git 设置的所有 global configurations。查找类似这样的行：

            - 
              ~~~
              user.name=My Name  
              user.email=myEmail@example.com  
              ~~~
              

            - 如果一切看起来都正确，你就可以开始了！

          - Additional options

            - 让我们看看一些你可以 configure 的 additional settings。

              - 设置你偏好的 editor 来写 commit messages：

              - 
                ~~~
                git config --global core.editor "code"  # VS Code example
                ~~~
                

              - 将 default branch name 从 `master` 改为 `main`（或任何偏好的名称）：

              - 
                ~~~
                git config --global init.defaultBranch main
                ~~~
                

              - 阻止 Git tracking 文件中的 permission changes：

              - 
                ~~~
                git config --global core.fileMode false
                ~~~
                

              - 配置 line endings 以避免不同 operating systems 之间的 conflicts：

              - 
                ~~~
                git config --global core.autocrlf true  # Windows
                git config --global core.autocrlf input  # macOS/Linux
                ~~~
                

              - 为常用的 Git commands 创建 shortcuts：

              - 
                ~~~
                git config --global alias.co checkout
                git config --global alias.br branch
                git config --global alias.st status
                ~~~
                

            - 还有许多你可以为 git configure 的 settings。你可以在[文档中](https://git-scm.com/book/ms/v2/Customizing-Git-Git-Configuration)查看全部。

          - Conclusion

            - 让我们总结一下你在这个 topic 上学到的内容：

              - Git 是一组 console utilities，用于 store、control、change 和 merge 你的 code。

              - 你可以轻松地在 Windows、Linux 或 macOS 上 install 它。

              - 使用 Git，你可以将 projects 保存在本地 hard drive 上，也可以使用在线 service。

            - 现在，既然你已经熟悉 Git，你可能有兴趣在接下来的 topics 中了解更多。但首先，让我们来做一些 tasks！

            - 在 Hyperskill Blog 上的[Bridging the Gap by Understanding DevOps](https://hyperskill.org/blog/post/bridging-the-gap-between-development-and-operations-by-understanding-devops)中阅读更多关于这个 topic 的内容。
