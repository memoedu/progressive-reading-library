# Local repository

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### Git

###### Git commands

###### Local repository

          - 在我们弄清楚了 Git 是什么、它有什么用以及如何安装它之后，我们可以创建我们的第一个 Git repository，也就是包含文件的 file system directory。如你所见，这个 repository 是我们使用 Git 工作的空间，所以首先我们应该创建它。

          - 还记得两种 repositories：local 和 remote 吗？由于一开始一切都是本地完成的，然后才被转移到 remote access，所以我们应该先创建一个 local repository。在本主题中，你将了解如何做到这一点，以及如何添加文件、检查 repository status 并编写你的第一个 commit。

          - Git init

            - 你可能还记得，Git 将它的文件和 history 直接存储在项目文件夹中。要创建一个新的 repository，我们需要打开一个终端，进入我们的项目文件夹，并运行 `git init` command：

            - 
              ~~~
              $ git init
              ~~~
              

            - 这会将应用程序包含在那个特定的文件夹中，并创建一个隐藏的 `.git` directory，repository history 和 settings 将存储在其中。结果，你将看到：

            - 
              ~~~
              Initialized empty Git repository in /path to the folder with the repository / repository_name/.git/
              ~~~
              

            - 这意味着你的 repository 已成功创建，但它仍然是空的。那么，为什么不添加一些文件呢？

          - Git add

            - 现在你可以创建一个文件，或者使用你已经编写好的程序，并将其保存在 git directory 中。你可以拥有任意数量的具有不同 extensions 的文件。这里我们有两个选项：你可以使用 `git add` command 逐个添加文件，或者通过 `git add -A` 添加所有文件：

            - 
              ~~~
              # adding one concrete file
              
              $ git add my_file.txt
              
              # adding all files from your directory
              
              $ git add -A
              ~~~
              

            - 很好，现在我们有文件了，但这还不是全部。

          - 检查 repository status

            - 为了确保我们做的一切都是正确的，并且也检查 changes，你可以使用 `git status` command 跟踪 repository 的 status。例如，现在我们将检查我们新创建的 repository 发生了什么。运行 `git status` 应该会给出：

            - 
              ~~~
              $ git status
              On branch master
              Initial commit
              Changes to be committed:
              (use "git rm --cached ..." to unstage)
              new file: my_file.txt
              ~~~
              

            - 该 command output 显示我们有一个包含文件的新的 repository。请注意，你可以在使用 repository 的任何阶段使用这个 command，因此你始终可以检查一切是否正确。在 output 中，仍然有一些可能难以理解的概念，比如 *On branch master*。我们将在接下来的主题中解释它们。现在，让我们进入本主题的最后一步，即对 repository 的 changes 进行 **commit**，也就是在那里添加文件。为此，我们将使用 `git commit` command。

          - Git commit

            - 一个 **commit** 表示 repository 在特定时间点的 state。这样，每个 commit 都会固定 changes，并使以后更容易跟踪它们。要 commit changes，我们至少需要一个 staging change，例如像我们之前那样添加新文件。之后，我们输入：

            - 
              ~~~
              $ git commit -m "First commit."
              ~~~
              

            - 这个 command 将创建一个包含所有 staging changes 的新 commit。`-m` 代表 "message"，而 `"First commit."` 就是这个 message，或者换句话说，就是你添加到 commit 的 comment。频繁 commit 并始终编写有意义的 comments 被认为是良好的做法，因为这使你和其他人更容易理解和记住你做了什么。

          - 结论

            - 让我们总结一下你在本主题中学到的内容：

              - 要创建一个新的 repository，使用 `git init `command

              - 要将文件添加到你的 repository，使用 `git add <filename.extension> `或 `git add -A` 来添加你目录中的所有文件

              - 要 commit 你的 changes，使用 `git commit `并且不要忘记编写 comments！

              - 要随时 check 这个 repository status，请使用 `git status` command
