# Publishing your project on GitHub

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### GitHub

###### Publishing your project on GitHub

        - 你的 project 已经完成了！现在是时候考虑把它分享给全世界了，这样你的朋友或潜在的雇主就能看到它。

        - 一个展示你 projects 的 portfolio 可以增加你获得新工作的机会。一个精心制作、包含 real-world projects 的 portfolio 能帮助你 stand out，并可能让 employers 更有可能 choose 你。在本节中，你将学习两种在 GitHub 上分享你的 Hyperskill projects 的方法。

        - 你也可以在我们的 Hyperskill [support pages](https://support.hyperskill.org/hc/en-us/articles/4409262403092-Publishing-your-project-to-GitHub-) 中找到这些信息。

        - Create 这个 repository

          - 首先，你需要为你未来的 project create 一个 repository。

          - repository 是 GitHub stores 所有 project files 的地方。

          - 要做到这一点，请前往 [GitHub](https://github.com/) 并 sign in 到你的 account。然后点击你 Dashboard 左上角的 "*New*" 按钮，或者给你的 repo 起一个名字，然后点击 "*Create new repository*"：

          - ![](../../media/3f4a2e5f2dfdf0814f0d38454bfbc75cbf09370a86775e7741e885a995b67814.png)

          - 如果你选择 "*New*"，会出现一个新页面，你可以在其中输入所有必要的信息：repository 的名称以及 repository 的可选简要描述：

          - ![](../../media/4be27507bef54b535f9be6f2ed84d59dbbab1ed0c9ccc6c9b7a3103dd356af70.png)

          - 如果你勾选了 "*Add a README file*"、选择了一个 license，或者添加了一个 `.gitignore` template，那么新的 repo 会在各自对应的文件中包含这些内容：[README.md](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)、[LICENSE](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) 和 [.gitignore](https://docs.github.com/en/get-started/getting-started-with-git/ignoring-files)。你可以在提供的链接中了解更多关于它们的信息。点击 "*Create repository*" 后，你将被重定向到新的 repository。

          - ![](../../media/116453447f0a4af1879f550149f0cb36366179850c9588bf34aec07f73959a10.png)

          - 否则，你的 repository 将没有任何文件，页面会给出如何向你的新 repo 添加文件的说明：

          - ![](../../media/8b569afac77aec697676f7a2002d016d71da5ee7eb4227e0de00ee6aa33ad1d3.png)

          - 很好，你现在有一个托管在 GitHub 上的 repository 了！

        - 找到你的 project files

          - 现在是时候切换到你开发 project 所用的 IDE 了。取决于 programming language 和 IDE，你的 project files 会位于不同的位置。在 IDE 左侧的 project panel 中，你可以查看该 project 的 course structure（记得从 "Course" 视图切换到 "Project" 视图）。让我们从一个像 [Web Calendar](https://hyperskill.org/projects/170) 这样的 Python project 开始：

          - ![](../../media/adf3f15f4b13ae9299f3f280a2f500ec6ca043d760ad9f3dd717cf685851774b.png)

          - 对于 Python projects，`app.py` 是你需要添加到 repository 的唯一文件，因为这是你编写 code 的文件。它可能有其他名称，比如 `main.py` 或 `task.py`。你还可以包含 `requirement.txt`，其中包含运行你的 code 所需的所有 packages。其他文件与平台直接相关，是检查你的 solutions 所必需的。它们不属于你的 project repository。你可以右键点击这个文件并选择 "Open In Explorer"。在大多数情况下，project 存在于 project directory 内的 `task` 文件夹中：在 Windows OS 上是 `~/PycharmProjects/ProjectName/ProjectName/task/` 或 `%USERPROFILE%/PycharmProjects/ProjectName/ProjectName/task/`。

          - 如果你在 IntelliJ IDEA 或 WebStorm 中处理 Java/Kotlin/Scala projects，你会在 `src` 文件夹中找到 project files。在 Android Studio 中，它们可以在 `src/main/` 中找到。同样，你可以在 Explorer/Finder 中查看它们。一般来说，路径如下：`~/[IdeaProjects|WebstromProjects]/ProjectName/ProjectName/task/src/ProjectName` 或 `%USERPROFILE%/[IdeaProjects|WebstromProjects]/ProjectName/ProjectName/task/src/ProjectName`。让我们以 [Maze Runner (Kotlin)](https://hyperskill.org/projects/308) 为例来看一看：

          - ![](../../media/ad1ad211ecf57256f2bf8040c19c2d9808110adca68e9d8839560f202a853038.png)

          - 在这里，你还可以添加 configuration files：`build.gradle` 以及 `settings.gradle`。

          - 现在你知道了你的 project files 在哪里，有几种方式可以将它们 publish 到 GitHub 上。你可以使用 GitHub web interface、command line、内置 IDE tools，甚至 [GitHub Desktop](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-an-existing-project-to-github-using-github-desktop) 来添加文件。这由你决定。在本主题中，我们将介绍通过 IDE 以及 GitHub web interface 进行发布。

        - 通过 IDE 将 Hyperskill Projects Publish 到 GitHub

          - JetBrains IDEs 通过提供内置的 version control system (VCS) interface 来集成 Git functionality。你可以 clone repositories、manage branches、commit changes、resolve conflicts，并直接从 IDE push updates。这极大地简化了 development workflows，无需外部的 Git tools 或 command-line usage。这意味着你可以直接将你的 projects post 到 GitHub，以及其他操作。

          - 一旦你完成所有 stages，你会在 check panel 上找到一个 "*Post project to GitHub*" 链接：

          - ![](../../media/75677aeee8318b170362258415c8555f8a5be049ce8a59ad3a4771672a3f59f5.png)

          - 或者，你可以使用 IDE 中的 VCS tab：

          - ![](../../media/3e07a3f3145bb0e69d07f9544aaea2f930b43b9ae1a2b855051651de1e0a1635.png)

          - 你会看到一个标准的 IDEA dialog，提示 posting 到 GitHub：

          - ![](../../media/9f51e596658f4ddf0ee33d565f02525bcb2aefbc90762abecb9191f6d30149fc.png)

          - 在下一个 dialog 中，你将能够 select 想要 add 到你的 repository 的 files。记住，只有你的 project files 和 settings/dependencies（Python requirements 和 Gradle configuration）是必要的：

          - ![](../../media/ea98d60248d759e69b4f7cea1a93a0896cba8780fd9ae4865dd59eae3515f7ca.png)

        - 通过 GitHub web interface 来 Adding files

          - 该回到第一个 repository 的页面了。通过 web interface 来 adding files 的过程相当直观。点击 "*Add file*" 按钮并选择 "*Upload files*"：

          - ![](../../media/f92f789c004d42ad00454e1b8046589af9ef3973b6061a4053cd62b05f90447d.png)

          - 你将看到以下页面：

          - ![](../../media/896192dc67b434ccfbf4808bfcee895a6ef492ae8a1811b9cf839039af372022.png)

          - 转到你在上一节中找到的 directory，把必要的 file 拖到这个窗口，或者选择 "choose your files" 并选择该 file。按照 [Conventional Commits](https://www.conventionalcommits.org/en/) specification 来填写 commit information，并添加一些关于你所 add 的 files 的 description，这是一个好做法。完成后，点击 "*Commit changes*" 按钮。GitHub 会把你的 file add 到 repository 中！

          - ![](../../media/f9305e8fb8badf518652649cc3f92f09262ab84e76f92fd9dde5d31201ecc1c2.png)

          - 为了验证一切是否按预期工作，你可以做以下事情：

            - Post project 到 GitHub；

            - 在本地 Clone 它；

            - 检查该 solution 能否被 run。

          - 干得好，现在你全都准备好了！你的同事和未来的雇主现在可以看到你一直在做的所有精彩 projects。

        - Conclusion

          - 恭喜你完成了你的 project！你现在知道如何将它 publish 到 GitHub 上了。有几种方法可以做到这一点，包括使用 Integrated Development Environment (IDE)、web interface、console application 或 GitHub Desktop。无论你选择哪种方法，你的 project 现在都对全世界可见了。

          - 随着你 enhance 你的 portfolio，adding 多样化的 projects 将显著增加它的 impact。通过包含各种各样的 projects，你可以 strengthen 并 enrich 你的 portfolio 的 breadth。这不仅会 sharpen 你的 skills，还有助于创建一个 well-rounded portfolio，给朋友和潜在雇主都留下深刻印象。Happy coding
