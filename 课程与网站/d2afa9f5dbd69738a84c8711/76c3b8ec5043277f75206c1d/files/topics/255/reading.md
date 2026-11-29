# Fork and pull request

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### GitHub

###### Fork and pull request

        - 假设你想更改别人的 project，或者把别人的 project 作为你自己想法的起点。如果你不是 collaborator，你就不能修改这个 project 的 repo 中的文件。

        - 在这种情况下，GitHub 让你有可能成为 contributor。你需要 **fork** 这个 repo，修改它的内容，并通过 **pull request** 提出你的 changes。如果这个 project 的 owners 喜欢你的 changes，他们可能会把它们放进原来的 repository。

        - Forking 一个 repo

          - 一个 **fork** 是一个 repository 的副本。它让你可以自由地用它做实验，而不影响原来的 project。要做一个 fork，你必须登录 GitHub。

          - 请打开[我们的 educational repository](https://github.com/hyperskill/intro-to-github)，然后点击页面右上角的 **Fork**。创建 fork 时，系统会提示你修改 repository 的名称和 description。完成后，继续点击 **Create fork**。

          - ![](../../media/3dd059ee24cd4ea20b1e6d0dd5a25463ecb25167952cea6b03c8dc6be24d5453.png)

          - 你会被自动重定向到原来 repository 的你的 fork。你也可以在 **Your repositories** 页面上找到它（点击页面右上角的你的 profile）。

          - ![](../../media/ea3745ffc334e86d18ad3f9eb9beee8ed7f917af96177f5312eccbe577d3e8c7.png)

          - 一个 fork 只是一个像原来那个一样托管在 GitHub 上的普通 repository。你可以在你的 fork 中添加新文件并修改它们，或者删除已有的文件。

        - Branching

          - 在我们开始对 repo 的内容做 changes 之前，我们需要学习一个重要的概念，叫做 **branching**。它提供了一种同时处理一个 repository 的不同 versions 的方式。

          - 默认情况下，任何 repository 都有一个叫做 **main** 的 branch，它代表一个 project 的实际 version。如果你想更改 repo 中的某些内容，首先你需要基于 **main** 创建一个新的 branch，以获得这个 project 的一个隔离的 snapshot。通常，一个 branch 代表当前正在开发的一个 feature 或一个 fix。它让你可以保护 **main** 免受可能的不想要的 changes，并进行 rollback。你也可以基于另一个处于活动状态的 branch（非 main）创建一个新的 branch。

          - **Branching** 特别有助于组织团队开发流程。几个 programmers 同时处理不同的 features，每个人都在自己的 branch 中。工作完成后，code 被 merged 到一起。

          - 现在你可能还不太容易理解 branching，所以只要遵循我们的建议，使用特殊的 branches，而不是直接在 **main** 上工作。如果你想了解更多关于 branches 的内容，请查看 GitHub 写的[一篇短文](https://guides.github.com/introduction/flow/)。

        - 在特殊 branch 中修改内容

          - 在我们开始修改内容之前，让我们创建一个新的 branch。点击 **main** branch，这会打开一个下拉菜单。为你的 branch 输入一个唯一的描述性名称，比如 **edit-readme** ，然后按 **Enter** 或点击 **Create branch: name.**

          - ![](../../media/1612e3f9479c089a646b03014eb9d0fa452511d4ecb497832f13831508635016.png)

          - 让我们修改 **README.md** 文件，我们可以在新的 branch 中找到它。打开这个文件并点击 edit 按钮（铅笔），或者点击 repo 下方的同一个按钮。做一些 changes；例如，写下一些你学到的关于 forks 或 branches 的信息。

          - 要应用这些 changes，滚动到下方的 **Commit changes** 部分，写一条关于你的 changes 的有意义的 message，然后点击 **Commit changes**。这会把你的 repository 中的这些 changes 放进 **edit-readme** branch。原来的 repo 和你 fork 的 **main** branch 不会发生任何 changes。

          - ![](../../media/3c13fd6cc0f67bfc6791ba3a083ed480e8ac6ae7bb8e2024f18d17ccdca86283.png)

          - 然后检查你在 **README.md** 文件中的 changes。

          - 你可以在同一个 branch 中执行几次带有不同 changes 的 commits，以更好地理解这个过程。如果你愿意，你也可以在这个 repo 中创建或上传一个新文件。

          - 接下来我们将学习如何使用 IntelliJ IDEA 和 Terminal 而不是 web browser 来修改某个 repo 的内容。

        - Pull request

          - 在你 change 一个 repo 的 content 之后，你可以 create 一个 **pull request (PR)**，用来向 original repository propose 你的 changes。确保你处在做出 changes 的那个 new branch 中。会有一条 message 显示尚未 merged 到 main branch 的 commits 数量。点击 **Contribute** dropdown ，然后选择 **Open pull request**。还有一个 **Sync fork** button，允许你从你 fork 出来的 main repository fetch changes。

          - ![](../../media/ff1be139119429a7f4b3b78a2ea98accfdc1455bd0ddaa1bb730199d7bbf3220.png)

          - 然后你会看到一个用于 create **pull request** 的特殊页面。

          - ![](../../media/e7c75d0c94df6e67bea9380a33c4c806326f82f958d8f1915962ae360aabe922.png)

          - 你可以看到绿色文字 **Able to merge**，这意味着你的项目版本与 repo 中的 original version 不 conflict。在某些情况下，文字可能不同；那意味着 original repository 有一些 recent changes，但你仍然可以 create 一个 PR。稍后我们会学习如何将你的 fork 与 original repository synchronize。

          - 确保你已将 base fork 指定为带有 **main** branch 的 original repo（**hyperskill/intro-to-github**），并且 head fork 是带有 non-main branch 的你的 repo。

          - 在提供 title 以及可选的 comment 之后，点击 **Create pull request**。你会在本项目 repo 的 **Pull requests** 部分看到你已 create 的 PR。你的 pull request 会被 reviewed，如果你 propose 的 changes 被 accepted，它们将与 main branch merged。PR 的 status 随后会变为 **closed**。如果你在 open 一个 pull request 之后改变主意，也可以在它被 accepted 之前 close 这个 pull request。为避免你的 repository 中有过多 branches，你可以在 merge 之后 delete 这个 branch。

          - 我们不会在这个 repository 中回应你的 requests，不要惊讶 :)

          - **Finally**， 你也可以为一个新项目 create 一个全新的 repository，而无需 forking。为此，进入你的 repository 并点击 New。为你的 repository 输入一个描述性名称。作为它的 owner，你将拥有对这个 repository 的完全访问权限，因此你不需要 fork 它就能 make changes。如果你愿意，可以用你自己的 repository 练习。

        - Conclusion

          - 让我们快速总体回顾一下我们在这里做了什么。首先，我们 copied 了 repo，换句话说，我们 created 了那个 repo 的一个 fork。然后，在我们的 fork 中，我们 created 一个 new branch。接着，我们在 new branch 内对 file made changes。最后，我们通过用 new branch 对我们的 fork make 一个 pull request，向 original repository offered 了我们的 modifications。
