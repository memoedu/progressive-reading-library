# Git branches

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### Git

###### Git commands

###### Git branches

          - 想象你正在做一个 collaborative project，比如和你的团队一起开发一个 task management app。每个 team member 负责一个不同的 feature，而你想在不干扰 teammates 的 progress 的情况下处理你负责的部分。这正是 Git branching 发挥作用的地方。

          - 在本主题中，我们将探讨 Git 中的 branching 如何帮助管理 parallel workstreams，确保你的 project 保持 stable，同时允许 continuous development。我们将涵盖如何 create 和 switch between branches、merge changes、stash changes 以及 resolve conflicts。到最后，你将看到 branching 如何让 collaboration 更顺畅、更高效，使你的 project 保持 organized，让你的 team 保持 productive。

          - Branching

            - 想象你正在做一个 team project，比如构建一个名为 "TaskFlow" 的 task management app。团队中的每个 developer 负责一个不同的 feature：

              - Bob 正在添加 drag-and-drop functionality。

              - Alice 正在创建一个 notification system。

              - Mike 正在实现 real-time updates。

            - 他们为自己的 features 创建单独的 branches，以避免干扰彼此的工作。这正是 Git 中的 branching 变得必不可少的地方。下图展示了这一点的可视化表示：

            - ![](../../media/9d5e3d54bef4af2ac3609147a4f2de63729552f55f165e2e65c7007fd9cb7ba0.png)

            - Git 中的 **branch** 是一种处理你的 project 的单独 version 的方式。它从你的 main code 的最新 version 开始，随着你做出 changes，新的 branch 会跟踪它们。这让你能够单独开发 modules、创建 alternative versions，或对你的 project 进行 fixes，而不影响 main codebase。

            - 与 project 的字面 copy 不同，一个 branch 不会复制所有 files；相反，它引用 project 在特定时间点的 state。这就是 branch 上的 latest commit。随着你在新的 branch 上做出 new commits，它将与 main branch 分叉，创建自己单独的 history。Branches 拥有各自的 commit history，changes 彼此隔离，直到你决定 merge 它们。

            - 这之所以至关重要，有几个原因：

              - 已经可用的、stable 的 code version 被保存下来。

              - 各种 new functions 可以由不同的 programmers 并行开发。

              - Developers 可以使用自己的 branches 工作，而不必担心 codebase 会因他人的 changes 而改变。

              - 如有疑问，你可以在不同的 branches 中开发同一 idea 的不同 implementations，然后对它们进行比较。

            - 换句话说，branching 是拆分一个 project 的 versions 并单独处理它们的能力，从而实现 flexibility 和 parallel development。

            - 根据团队的 workflow，有各种 branch management strategies：

              - **Git flow**：一种结构化的 model，为 features、releases 和 hotfixes 设有单独的 branches。

              - **GitHub flow**：一种更简单的 model，所有工作都在 feature branches 中完成，然后 merge 到 main branch。

              - **GitLab flow**：结合了 Git Flow 和 GitHub Flow，并额外支持 environment-specific branches（例如 staging、production）以管理 deployments。

              - **Trunk-based development**：开发者频繁地直接 commit 到 main branch，使用 short-lived feature branches。

          - 创建一个 branch

            - 每个 repository 中的 main branch 通常被称为 `main` branch。要创建另一个 branch，使用 `git branch <name>` command：

            - 
              ~~~
              $ git branch new_branch
              ~~~
              

            - 这会创建一个新的 branch，它目前是指向与 `main` branch 相同 commit 的一个 pointer。然后你可以 switch 到它，进行更改，并在不影响 `main` branch 的情况下获得代码的新版本。如果出现错误或失败，你可以 switch 回 `main` branch 并创建另一个 branch。

            - 你可以拥有的 branch 数量没有限制。

            - 创建 branch 时，使用清晰且具有描述性的名称至关重要。这有助于识别 branch 的用途，并使协作更容易。例如：

              - Feature branches：`feature/drag-and-drop`

              - Bug fixes：`bugfix/fix-drag-drop`

              - Hotfixes：`hotfix/urgent-fix`

            - 根据 branch 的用途来命名有助于保持 repository 的整洁和有序，尤其是在较大的项目中。

            - clone 一个 repository 之后，你可以使用 `git branch` command 列出所有 branches，包括 remote ones。要同时查看 remote ones，使用 `-a` flag：

            - 
              ~~~
              $ git branch -a
                feature/drag-and-drop
              * main
                remotes/origin/HEAD -> origin/main
                remotes/origin/main
              ~~~
              

            - 在此输出中，`main` 是当前 active 的 branch，由 asterisk（`*`）指示。要创建 remote branch 的本地副本，你可以 check it out：

            - 
              ~~~
              $ git checkout -b local_branch_name origin/remote_branch_name
              ~~~
              

            - 我们将在下一节详细讨论 git checkout command。要使你的本地 repository 与 remote repository 保持同步，你可以使用：

              - `git fetch`：从 remote repository 下载更改，但不会将它们应用到你的 local branches。

              - `git pull`：从 remote repository 获取更改，并将它们 merge 到你的 current branch。

            - 要删除 branches，你可以使用 `-d` flag：`git branch -d new_branch`。

            - 要强制删除一个 branch，即使它尚未被 merged，使用 `-D` flag。这可能导致数据丢失，因此请谨慎使用。

          - 在 branches 之间切换

            - 现在你有了多个 branches，你需要在它们之间切换以更改你的文件。有两个 command 可以让你做到这一点：

              - git checkout；

              - git switch。

            - 传统上，`git checkout` command 一直被用于在 branches 之间 switch。要 switch 到 `another_branch`，你会运行：

            - 
              ~~~
              $ git checkout another_branch
              ~~~
              

            - 这个 command 将 active branch 改为 `another_branch`，让你可以处理它的 contents。此外，`git checkout` 有一个有用的 flag，`-b`，它允许你 create 一个新的 branch 并同时 switch 到它：

            - 
              ~~~
              $ git checkout -b new_branch
              Switched to branch 'another_branch'
              ~~~
              

            - `git switch` command 更 focused，并且只处理 changing branches，不像 `git checkout`，它有多个 functions（例如，switching branches、checking out files 等）。要使用 `git switch` switch 到 `another_branch`，你会运行：

            - 
              ~~~
              $ git switch another_branch
              Switched to branch 'another_branch'
              ~~~
              

            - `git switch` 也有 `-c` flag，它类似于 `git checkout -b`。它允许你一步 create 一个新的 branch 并 switch 到它：

            - 
              ~~~
              $ git switch -c new_branch
              Switched to branch 'new_branch'
              ~~~
              

            - 以下是 `git checkout` 和 `git switch` 之间的一些 differences：

              - Purpose：`git checkout` 是一个更 general-purpose 的 command，可以 switch branches、check out files 等等。另一方面，`git switch` 专门为 switching branches 设计，使它成为这项任务更 intuitive 的选项。

              - Syntax：`git switch` 有更简单、更 focused 的 syntax，对于 branch management 来说更容易理解和使用。

            - 总之，虽然 `git checkout` 仍然被广泛使用且 versatile，但 `git switch` 对于 branch-switching 任务来说是更 modern、更 straightforward 的选项。取决于你的 Git version 和个人偏好，你可以选择任一 command 来有效地管理你的 branches。

          - Merging branches

            - 所以，你已经 switch 到一个新的 branch；现在，你可以开始处理它了。例如，Bob 可以为 task board add 并 commit drag-and-drop functionality：

            - 
              ~~~
              $ git add drag_and_drop.js
              $ git commit -m "Added drag-and-drop functionality"
              [feature/drag-and-drop 4a16dac] Added drag-and-drop functionality
               1 file changed, 1 insertion(+)
              ~~~
              

            - 既然 changes 已完成，Bob 可以 switch 回 `main` branch：

            - 
              ~~~
              $ git switch main
              Switched to branch 'main'
              ~~~
              

            - 现在，如果我们在 file manager 中打开我们的 project，我们不会看到 `drag_and_drop.js` file，因为我们 switch 回了 `main` branch，而那里不存在这样的 file。要把新 version 的 files 放入 `main` branch，我们使用 `git merge` command。**Merging** 只是意味着把新 branch 的 changes 应用到 project 的 `main` version。

            - 
              ~~~
              $ git merge new_branch
              Already up to date.
              ~~~
              

            - 当你在 Git 中 merge branches 时，你是在把一个 branch 的 changes 合并到另一个 branch。取决于 branches 的状态，Git 会以两种主要方式之一处理 merge：fast-forward merge 或带新 commit 的 merge。

            - **fast-forward merge** 发生在你 merge 进的 branch 尚未与你 merge 的 branch diverged 时。在这种情况下，Git 只是把 branch pointer 向前移动到被 merge 进的 branch 上的 latest commit。这种 merge 很 straightforward，并且不会 create 新的 commit。

            - 
              ~~~
              $ git merge feature_branch
              ~~~
              

            - 如果 `main` branch 尚未从 `feature_branch` diverged，Git 会把 `main` branch pointer 向前移动，以包含来自 `feature_branch` 的 commits。history 保持 linear，不会 create 额外的 commits。

            - 如果 branches 已经 diverged——意味着两个 branches 上都有对方没有的 commits——Git 会执行一个 merge，结果会产生一个新的 commit。这个新 commit 代表两个 branches 的 changes 的组合，并把它们的 histories 联系在一起。使用 `--no-ff` flag 会强制这种行为，即使 fast-forward merge 是可能的。这对于保留 feature branches 的 history 很有用。

            - 
              ~~~
              $ git merge feature_branch
              ~~~
              

            - 在这个场景中，如果 `main` 和 `feature_branch` 都独立地 progressed，Git 会 create 一个新的 commit，纳入两个 branches 的 changes。这个新 commit 会有两个 parent commits：每个 branch 各一个，从而有效地 merge 它们的 histories。

          - Resolving merge conflicts

            - 在 merging branches 时可能会发生 conflicts。最常见的情况是一个 file 被 commit 了两次。让我们以我们的 TaskFlow app 为例，更详细地看一个 version conflict。

            - 场景：Bob 和 Mike 都对同一个文件 `TaskBoard.js` 做了 changes。Bob 添加了 drag-and-drop functionality，而 Mike 添加了 real-time updates。当他们尝试将各自的 branches merge 到 `main` 时，Git 检测到一个 conflict，因为两个 branches 都修改了 `TaskBoard.js` 中的相同 lines。

            - 
              ~~~
              Auto-merging TaskBoard.js
              CONFLICT (content): Merge conflict in TaskBoard.js
              Automatic merge failed; fix conflicts and then commit the result
              ~~~
              

            - Git 会像这样在文件中插入 conflict markers：

            - 
              ~~~
              <<<<<<< HEAD
              function updateTaskBoard() {
                  // Bob's drag-and-drop code
              }
              =======
              function updateTaskBoard() {
                  // Mike's real-time update code
              }
              >>>>>>> mike-real-time
              ~~~
              

            - 要 resolve 这个 conflict，Bob 必须手动编辑该文件，将他和 Mike 的 changes 合并，然后移除 conflict markers 并 commit 已 resolve 的文件：

            - 
              ~~~
              $ git add TaskBoard.js
              $ git commit -m "Resolved merge conflict between drag-and-drop and real-time updates"
              ~~~
              

            - 下面是这个 setup 的可视化表示：

            - ![](../../media/3c94c4d4779b87fe33d25bd9715731216346eee3f97464384c719e201fb031a1.png)

            - 展开下面的部分，查看 merge conflict 的 demo 以及它是如何被 resolved 的：

            - Resolving merge conflicts demo

              - 
                ~~~
                $ # initialize a new git repository
                $ git init conflict-demo
                Initialized empty Git repository in /root/conflict-demo/.git/
                $ cd conflict-demo
                $ # create a new file, add some content, and commit
                $ echo "This is the original content." > conflict-demo.txt
                $ git add conflict-demo.txt
                $ git commit -m "Initial commit"
                [main (root-commit) 95784df] Initial commit
                 1 file changed, 1 insertion(+)
                 create mode 100644 conflict-demo.txt
                $ # create a new feature branch, make changes, and commit
                $ git checkout -b feature-branch
                Switched to a new branch 'feature-branch'
                $ echo "This is content from the feature branch." > conflict-demo.txt
                $ git add conflict-demo.txt
                $ git commit -m "Modified conflict-demo.txt on feature-branch"
                [feature-branch d06059a] Modified conflict-demo.txt on feature-branch
                 1 file changed, 1 insertion(+), 1 deletion(-)
                $ # switch back to main and make conflicting changes
                $ git switch main
                Switched to branch 'main'
                $ echo "This is content from the main branch." > conflict-demo.txt
                $ git add conflict-demo.txt
                $ git commit -m "Modified conflict-demo.txt on main"
                [main 8bce1dd] Modified conflict-demo.txt on main
                 1 file changed, 1 insertion(+), 1 deletion(-)
                $ # try to merge the feature branch into main
                $ git merge feature-branch
                Auto-merging conflict-demo.txt
                CONFLICT (content): Merge conflict in conflict-demo.txt
                Automatic merge failed; fix conflicts and then commit the result.
                $ # check file
                $ cat conflict-demo.txt
                <<<<<<< HEAD
                This is content from the main branch.
                =======
                This is content from the feature branch.
                >>>>>>> feature-branch
                $ nvim conflict-demo.txt
                $ git add conflict-demo.txt
                $ git commit -m "Resolved merge conflicts"
                $ git merge feature-branch
                Already up to date.
                ~~~
                

            - 如你所见，这个过程可能很繁琐，在更大的项目中可能变得复杂。许多开发者更喜欢使用 GUI clients 来 resolve conflicts，但对于像我们这里讨论的这种简单的 conflict 来说并不是必需的。总之，在做任何事情之前，最好先与你的同事讨论一下。

            - 在协作项目中，通常会设置 **branch protection rules**，以防止对像 `main` 这样的关键 branches 进行 direct commits。这些 rules 可以强制执行 code reviews、要求通过 tests，或限制谁可以 push 到该 branch。虽然这些 rules 不是 Git command，但它们通常在你的 Git hosting platform（例如 GitHub、GitLab）中配置，有助于保持 code quality 和 stability。

          - Stashing changes

            - 有时，你可能正在处理一个 branch 的过程中，却需要切换到另一个 branch。然而，你可能还没准备好 commit 你的 changes。在这种情况下，你可以使用 `git stash` 来临时保存你的工作而不 commit 它。

            - 
              ~~~
              $ git stash
              ~~~
              

            - 这个 command 会保存你的 changes，并将你的 working directory 还原以匹配最后一次 commit。你可以切换 branches，当你准备好继续在原来的 branch 上工作时，可以 apply 已 stashed 的 changes：

            - 
              ~~~
              $ git stash apply
              ~~~
              

            - 展开下面的部分，查看 stashing changes 然后 restoring 它们的 demo：

            - `git stash` demo

              - 
                ~~~
                $ # initialize a git repository
                $ git init stash-demo
                Initialized empty Git repository in /root/stash-demo/.git/
                $ cd stash-demo
                $  # create a file, add content, and commit
                $  echo "<h1>Initial version</h1>" > index.html
                $  git add index.html
                $  git commit -m "Initial commit with index.html"
                [main (root-commit) e0a10e1] Initial commit with index.html
                 1 file changed, 1 insertion(+)
                 create mode 100644 index.html
                $  # create a new branch to start working on a feature
                $  git checkout -b feature-branch
                Switched to a new branch 'feature-branch'
                $  echo "<p>Working on a new feature...</p>" >> index.html
                $  # check the file's content
                $  cat index.html
                <h1>Initial version</h1>
                <p>Working on a new feature...</p>
                $  # stash your changes
                $  git stash
                Saved working directory and index state WIP on feature-branch: e0a10e1 Initial commit with index.html
                $  # check the file's content and notice the feature branch changes are gone
                $  cat index.html
                <h1>Initial version</h1>
                $  # switch back to the main branch to make some changes
                $  git switch main
                Switched to branch 'main'
                $  echo "<p>Bug fix applied</p>" >> index.html
                $  git add index.html
                $  git commit -m "Fixed a bug in index.html"
                [main 4a16dac] Fixed a bug in index.html
                 1 file changed, 1 insertion(+)
                $  # now go back to feature branch and restore stashed changes
                $  git switch feature-branch
                Switched to branch 'feature-branch'
                $  git stash apply
                On branch feature-branch
                Changes to be committed:
                  (use "git restore --staged <file>..." to unstage)
                        modified:   index.html
                
                $  cat index.html
                <h1>Initial version</h1>
                <p>Working on a new feature...</p>
                $  git commit
                ~~~
                

          - Conclusion

            - 以下是你所学内容的回顾：

              - Git 中的 Branches 允许你同时处理一个项目的不同 versions。你可以使用 `git branch <branch_name>` 创建一个 branch。

              - 要在 branches 之间切换，使用 `git switch` 或较旧的 `git checkout`。

              - Merging branches 会将一个 branch 的 changes 应用到另一个 branch。使用 `git merge` 来完成这件事。

              - 要 delete 一个 branch，使用 `git branch -d`。

              - 注意 merge conflicts，当不同的 branches 修改一个文件的相同部分时就会发生。跟踪 changes，尤其是在协作项目中。

              - 你可以设置 branch protection rules 来 enforce best practices，比如要求 code reviews 或 passing tests 在 merging 之前。

              - 使用 `git stash` 来 temporarily save 你的工作，如果你需要 switch branches 而不 committing 你的 changes。

            - 通过 mastering Git branches，你可以 manage parallel development、avoid conflicts，并确保你的 projects 中顺畅的 collaboration 和 integration。
