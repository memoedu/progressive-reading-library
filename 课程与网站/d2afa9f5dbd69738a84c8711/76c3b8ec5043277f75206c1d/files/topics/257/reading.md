# Starting with GitHub

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### GitHub

###### Starting with GitHub

        - **GitHub** 是一个 code hosting platform。它是一个地方，developers 可以在那里 store 他们的 projects 并 work together 来 develop 新的 projects。这样更容易 control program versions 并 collaborate。**GitHub** 基于一个流行的 version control system，叫做 **Git**，并提供一些额外的 features，例如 web interface、collaboration tools、issue tracker、project statistics 等。

        - 注意 Github 经常被用作 portfolio。你可以在那里 publish 你的 projects，并把你的 Github profile 的链接发给 employers。在你的 Github profile 中有 projects 会增加你得到工作的机会。

        - **GitHub** 是世界上最大的 source code host。有许多流行的 open-source projects 托管在 GitHub 上，你可以 contribute 到其中。

        - 在本课中，你将学习如何通过你的 web browser 开始使用 GitHub。我们建议你一步一步地重复我们在这里做的所有事情。

        - 在 GitHub 上创建 account

          - 要完成本课，首先，你需要在 [GitHub](https://github.com/) 上创建一个免费 account（或使用现有的 account）。profile 是你在 GitHub 上的 public page，就像你的 social network profile 一样。当你在找 programmer 的工作时，潜在的 employers 可能会查看你的 GitHub profile，并在考虑你是否适合这份工作时将其纳入考量。

          - 当你创建 account 时，在最后一步选择 "Continue for free"：

          - ![](../../media/d1dd24286e6b8470e35a4b04e3246566ca9c20bf26317ebcc253399ffbdc148b.png)

          - 在你完成 registration 后，你会看到一个 dashboard。你可以选择创建一个新的 repository，或点击右上角的 profile icon 来探索 settings 和其他 GitHub features。dashboard 看起来像下面截图中的那个：

          - ![](../../media/5eec5cbd2490b89b403d459459e34965ebdda3dcc625671334094ad743c70463.png)

          - 你可以打开 **你的 profile** 并进行更改（例如，你可以 add 一个 bio 或 upload 一张图片）。

          - 你也可以使用 GitHub Bot 提供的 exercises 来入门。只需在 dashboard 上寻找 [Getting started](https://docs.github.com/get-started/quickstart/hello-world) exercise。

        - 探索一个 repository

          - **GitHub** 托管着数以百万计的用不同 programming languages 编写的 projects。每个 project 都放在它自己的 container 中，称为 **repository** **(repo)**，它可以 store 你 project 中包含的 code、configurations、datasets、pictures 和其他 files。对 repo 内 files 的任何更改都将通过 version control 进行 tracked。

          - 在你刚获得 account 之后，你没有任何 repositories。为了创建一个，点击右上角的 profile icon 并选择 *Your repositories.* 你将被重定向到你的 repositories tab。在这里，你可以通过点击 *New* 按钮来创建一个新的 repository

          - 如果你想找到某个 project 的特定 repository，在 search box 中输入它的名称或名称的一部分。你会看到一个合适的 repositories 列表。

          - ![](../../media/031532a7b18c67dda76093d7ba29a907cc8e5c0d7b6575e9b80858bf57b0e0f3.png)

          - 有时，一个 repository 的名称可能太长，或者可能有很多具有相同名称的 repositories。例如，尝试搜索 **intro-to-github** 而不带 **hyperskill/**。

          - 通常，你有一个指向 repository 的链接。许多 open-source projects 在它们的个人网站上 publish 链接，或者你的 colleagues 可能会给你一个指向某个 project 的 repository 的链接。

          - 这里是指向我们现有 [demo repository](https://github.com/hyperskill/intro-to-github/) 的直接链接。继续打开这个 repo，看看它的内部结构。

          - ![](../../media/02fe35ac9c5bc2c4414a892b8ef939d26078d0fbf115576550fd74574287f7ec.png)

          - 从 1 年 2020 月起，[Github 上的 master branch 已被重命名为 main](https://github.com/github/renaming)。现在，在所有将要创建的 repositories 中，main branch 将被称为 main，今年十月之前创建的旧 repositories 保持不变。

          - **Code** tab 中有两个 files。**README.md** 是一个描述 project 的 file；每个 repository 都应该有这个 file。GitHub 找到这个 file 并在 repo 下方显示其内容。另一个 file 是 **.gitignore**；它指定 Git 应该 ignore 哪些 files 和 directories。

          - 尽管这个 repo 是 public 的，你不能直接修改这个 repo 中的 files，因为你对任何 public repository 都有 read-only access。要修改 files，你必须是这个 project 的 **collaborator**。

          - **Pull requests** 标签页包含对 repository 中文件的更改提议（adding、deleting 或 modifying 文件）。repo 的 owners 可以 review 一个 request，并在你的 changes 足够好时 approve 它们。

          - 你可以创建一个 **Issue** 或发起一个 **Pull request (PR)** 来为项目做贡献，即使你不是 collaborator。

          - 在我们的项目中，**Wiki** 标签页是空的，但它实际上正是应该存放项目 documentation 的地方（如何使用它、它是如何被设计的、它的 core principles 等等）。而 **README.md** 是让读者快速了解你的项目能做什么，wikis 则有助于提供额外信息。

          - 本课中我们不讨论 **Projects** 标签页。

          - 在 **Insight** 标签页中，你可以找到关于该 repository 的 stats 和 information。

          - 你也可以查看 **commit(s)**，它们代表 repo 内容的 changes。这里有一个[link](https://github.com/hyperskill/intro-to-github/commits/master)可以直接查看。我们将在后面进一步了解 commits。

        - Conclusion

          - **GitHub** 是一个 web platform，人们可以在上面把他们的项目存储为 Git-repos。使用它的 web interface，你可以创建一个 account、一个 repo，并搜索其他项目的 repos。平台上的每个 repo 内部都有几个标签页，例如带有 **README.md** 文件的 **Code**、可以提交文件 changes 的 **Pull requests**、带有项目 documentation 的 **Wiki** 标签页，以及带有关于该 repository 的 statistics 的 **Insights** 。

          - 在 Hyperskill Blog 上阅读更多关于此主题的内容：[Bridging the Gap by Understanding DevOps](https://hyperskill.org/blog/post/bridging-the-gap-between-development-and-operations-by-understanding-devops)。
