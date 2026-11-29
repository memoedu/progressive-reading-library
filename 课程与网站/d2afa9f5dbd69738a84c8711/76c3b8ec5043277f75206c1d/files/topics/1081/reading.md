# Git internal structure

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### Git

###### Git commands

###### Git internal structure

          - 正如你可能记得的，Git 是一个 version control system。但这个 definition 背后是什么？这个 system 如何工作，以及为什么使用它如此方便？

          - 在 practical topics 中，我们将展示具体示例，说明你如何对项目进行 version control。但首先，让我们总体谈谈 basic concepts，以便更好地理解这些 processes**。** 使用 git 工作时的 main task 是 project versioning。为此，你需要：

            - 包含在 .git folder 中的 work tools，该 folder 在声明 new repository 后立即被创建；

            - tracking 文件的状态，以便理解项目现在处于工作的哪个阶段以及之后将走向哪里；

            - 当工作完成时，committing 对 project files 所做的 changes。

          - 因此，描述 Git 工作逻辑的三个 main notions 是 **.git folder**、**git commit** 和 **git files stages**。现在让我们依次来看这些 concepts，并从 .git folder 开始。

          - .git folder

            - 创建 new repository 后，你将拥有一个 .git folder。这个 folder 包含使用 Git 所需的一切。如果你的项目中不需要 Git，你也可以删除它。project files 将保留在磁盘上。

            - 以下是首次 commit 之前典型 .git folder 的内容：

              - *HEAD* 是一个 file，包含指向当前（对于该 repository）branch 或当前 commit 的 pointer；

              - *config* – 在 Git repository 中，有一个名为 `.git/config` 的 file，它确实包含特定于该 repository 的 settings。这些 settings 可以包括 remote repository URL、与该 repository 关联的 user's name 和 email，以及其他 configuration options。

              - *description* 被 Gitweb interface 用于显示 repository 的 description；

              - *hooks* – 这个 folder 包含可在 Git execution 的各个 stages 执行的 scripts。hook 的一个示例是 pushing 到 repository 之前的 style check script；

              - *info-exclude* – 这里描述你不想包含在 repository 中的 files。

          - Git file stages

            - 以下是你的 files 可以处于的三个 main states：

              - *committed*，即该 file 已保存在你的 local database 中；

              - *modified*，即 files 中有一些 unsaved changes；

              - 以及 prepared（*staged*），即一个 modified file 被标记为包含在下一个 commit 中。

            - 因此，相应地，关于 Git 的 architecture 有三个 main concepts：一个 Git project 的三个 main sections。

            - ![](../../media/59afbda0a51b4c9c0fc482605e649e6c2bca8d4fb0c075ea24718bdf292f3dc4.png)
               

            - **Git directory**（.git）是 Git 存储项目的 metadata 和 object base 的地方。这是 Git 最重要的部分，当你从另一台机器 clone 一个 repository 时，它会被复制。
              
              **working directory** 是项目 version 的一个 snapshot。这些文件从 compressed database 解包到 Git directory 中，并放到磁盘上，以便你可以使用和修改它们。
              
              **staging area** 是位于你的 Git directory 中的一个文件，它包含关于哪些 changes 将进入下一个 commit 的信息。这个区域也被称为“*index*”，但把它称为 *stage area* 也很常见。当你 add 一个文件时，它首先正好进入 index，只有在 commit 之后它才出现在 repository 中。
              
              总结起来，基本的 Git 方法看起来是这样的：

              - 你在你的 working directory 中修改文件。

              - 你把文件 add 到 index，从而把它们的 snapshots 添加到 staging area。

              - 当你 commit 时，来自 index 的文件被原样使用，而这个 snapshot 被保存到你的 Git directory（.git）中。

          - Git Commit

            - Git 的整个结构在很大程度上基于保存项目当前 version 的需要。想象一下，如果我们完全没有这个会是什么样，以及处理文件会有多么不方便。如果文件被修改了，但由于比如错误的 changes 而需要回到之前的 version，那就不可能恢复 status quo 并纠正错误。

            - 这就是为什么 Git 中最重要的概念之一是 **commit**，它意味着保存你的项目的 state。每次你 make 一个 commit，系统都会记住每个文件在那一刻的样子，并保存一个指向这个 snapshot 的 link。为了提高效率，如果没有任何 changes，Git 不会再次记住这些文件，而只是创建一个指向已经保存的相同文件的之前 version 的 link。

            - 所有 changes 都存储在一个 local database 中，它在你的计算机上安装 Git 之后立即被创建。这意味着你几乎可以立即看到项目的历史。如果你需要查看一个文件的当前 version 与一个月前创建的 version 之间所做的 changes，Git 可以找到那个一个月前的文件并在本地 compute 这些 changes。

            - 在搜索时，Git 会引用一个之前保存的 string。这意味着你不能在 Git 不知情的情况下直接拿走并修改一个文件的内容。这个 functionality 在低层次上内置于 Git 中。这样，你就不会在传输过程中丢失信息，也不会在 Git 不知情的情况下得到一个损坏的文件。

          - 结论

            - Git 所做的主要事情是 archive 你的 working folder，并把它连同一些附加信息放入 object 的 folder 中。如果你熟悉 Git，那么你就能完全控制哪些文件被包含在 commit 中，哪些不被包含。
