# Local work

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### GitHub

###### Local work

        - work 的 model

          - 想象你有一个 hosted 在 GitHub 上的 repository，其中有一个你将要 develop 的 project。它可能是一个 forked repository，也可能是一个 original 的，重点是你能对它 full access。

          - work with 一个 project 的 standard approach 是：拥有这个 repository 的一个 local copy，并把你的 changes commit 到这个 copy，而不是通过 web interface commit 到 hosted 在 GitHub 上的 remote repo。这个 local repository 拥有这个 project 的 full version history，在没有 internet connection 时 work 会很有用。在你 changed 了 local repo 中的某些东西之后，你可以把你的 changes push 到 remote repository，使它们对其他 developers 可见。

          - 下图展示了 how to work with GitHub 的 model。

          - ![](../../media/ad602b974508cfd5d69fe405573aebad51788c1ed701e722fa13ae0374a05e07.png)

          - 首先，考虑与 GitHub 相关的 block。有两个 repositories：

            - **upstream** 是你 forked 的这个 project 的 original repo；

            - **origin** 是你在 GitHub 上的 fork（copy），你对它有 full access。

          - 要把 changes 从你的 fork implement 到这个 project 的 original repo，你需要像我们之前那样发起一个 pull request 。

          - 如果你想在你的 repo（fork）中做 small changes，你可以使用 GitHub 的 web interface。然而，在 developing programs 时这种方法并不方便，因为你经常需要在本地 run 和 debug 它们。standard way 是创建一个 remote repository 的 local clone，并在本地 work with 它，不时地把 changes push 到 remote repo。

        - Cloning 一个 repo

          - 现在你需要把[我们的 educational repository](https://github.com/hyperskill/intro-to-github) 的你的 fork（origin）clone 到你的计算机上。点击绿色的 *\<\>* *Code* 按钮。有多种方式可以用来继续 work on 这个 repository 的你的 copy。第一个选项提供了可用于 cloning 的 repository URL：

          - ![](../../media/e4e405adcecdaf916db7cf9257bfe46aa194a561add460318e78158cbdbb6683.png)

          - 点击 *copy icon* 把链接 copy 到 clipboard。然后，打开你的 command line 或 terminal，navigate 到你想 copy 这个 repository 的 directory。然后写 `git clone` 并插入地址：

          - 
            ~~~
            $ git clone https://github.com/hyperskill/intro-to-github.git
            ~~~
            

          - 欢迎探索其他方式，例如使用 GitHub CLI 来 clone 这个 repo，或把代码作为 .zip 文件 download。你也可以切换到 *Codespaces* tab，在 cloud-based development environment 中 work with 这个 repo 的一个 clone。

          - 现在，你有了这个 project 的一个 local repository。

          - 注意 你可以切换到 SSH protocol 而不是 HTTPS（SSL）来 clone 一个 repo。我们在这里不会考虑它，但如果你感兴趣，你可以学习如何做并去做（例如，developers 在实践中经常 prefer SSH）。

        - 在本地 Creating branch

          - Navigate 到这个 repository 的 directory，并看看内容。这个 local repo 包含所有 files、branches 和 commits history，就像 remote repository 一样。输入这条 command 来 verify 你的 repo 的 state：

          - 
            ~~~
            $ git status
            
            On branch master
            Your branch is up-to-date with 'origin/master'.
            ~~~
            

          - 现在你的 working copy 实际上位于你 local repo 的 *master* branch 上。并且它类似于 origin（fork）的 *master* branch。要在你的 repo 中 make changes，首先你应该创建一个 branch 来 protect 你的 *master* branch。输入下面的 command：

          - 
            ~~~
            $ git branch edit-readme
            ~~~
            

          - 这条 command 执行后，一个新的 branch *edit-readme* 被 created，但你仍然在 *master* branch 上。你可以像上一个例子那样用 status 来 check 它。

          - 要得到另一个 branch，使用 `checkout` 加上 branch name：

          - 
            ~~~
            $ git checkout edit-readme
            
            ~~~
            

          - 现在你位于你已创建的 branch 上。

          - 
            ~~~
            $ git status
            
            On branch edit-readme
            nothing to commit, working tree clean
            ~~~
            

          - 我们已准备好在一个新的 branch 上做一些 changes。

        - Modifying content

          - 基本的 workflow 看起来是这样的：

            - Modify 你的 working copy 中的 files。

            - Select 并 stage 你希望成为下一次 commit 一部分的 changes。

            - Perform 一个包含你的 changes 的 commit。

          - 那么让我们做一些 changes 吧！打开 *README.md* 文件并在其中写几行。然后再次检查 repo 的 status，你会看到该文件已被 changed。现在，使用 `add` stage 这些 changes：

          - 
            ~~~
            $ git add README.md
            ~~~
            

          - 你可以用一条描述性的 comment 将这些 changes commit 到你的 local repo：

          - 
            ~~~
            $ git commit -m "Add information about local repository in readme file"
            ~~~
            

          - 你可以按需进行任意多次 commits。Changes 可以各不相同：添加新 files、删除或修改已有的 files。不要忘记在 `commit` 之前使用 `add` stage 它们。

        - Pull and push

          - 重要的是要记住，`commit` 只将 changes 添加到你的 local repository。如果你想将它们 propagate 到 GitHub 上的 origin repository，你需要使用 `push`。

          - 第一次时，你还需要 push 你的 local branch，因为它在 remote repo 中并不存在。

          - 
            ~~~
            $ git push --set-upstream origin edit-readme
            ~~~
            

          - 下一次就会更容易：

          - 
            ~~~
            $ git push
            ~~~
            

          - 要获取别人所做的 changes，请使用 `pull`：

          - 
            ~~~
            $ git pull
            ~~~
            

          - 一个好习惯是定期 execute pull，尤其是在 pushing 之前，以防止当别人在同一 branch 中更改了 repository 里的 files 时可能出现的 conflicts。

          - 在 push 带有 changes 的 branch 之后，你可以在 GitHub 上找到它，并像我们之前所做的那样，向原始（upstream）repo 创建一个 *Pull Request*。

          - 还有一个我们尚未考虑的问题：当你在自己的 fork 中工作时，有人可能更改了原始 repository，而你需要用这些 changes 同步你的 local 和 remote repositories。我们将在其他主题中更仔细地探讨这个问题。

        - Conclusion

          - 目前，你需要记住什么是 local repository，以及如何在本地更改 files，然后将这些 changes propagate 到托管在 GitHub 上的 remote repository。尽管对初学者来说，用命令行操作 Git 可能显得困难，但不要担心。我们之后会学习如何使用便捷的用户界面以更简单的方式 perform 相同的 commands。
