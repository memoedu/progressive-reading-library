# Markdown

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Standards and formats

###### Markup languages

###### Markdown

        - **Markdown** 是一种 lightweight markup language，它允许你对 plain text 进行 format。借助它，你可以在文章中 add titles、让 words 变为 bold 或 italicized、insert lists，以及做更多事情。同时，original text 对人们来说仍然是 understandable 且 easily readable 的。使用 Markdown 是设计 short and simple text 的好办法，例如 messengers 和 forums 中的 posts、README files。在本主题中，你将学习基本的 Markdown syntax 以及在哪里使用它。

        - Headings

          - 为了将 text 划分为 sections 并更好地组织 document 内部的 hierarchy，我们使用 headings。它们帮助读者更快速地 navigate 这个 text。

          - 要在 Markdown 中 make 一个 heading，只需在 text 前面 write hash（`#`）。一个符号表示 first-level heading，两个符号表示 second-level heading，依此类推。让我们看一些关于如何 create headings 的清晰示例。

          - **Markdown**	**Result**
            # Solar System	![](../../media/456e41485661bd6d0d36640f996d3244e88f2768375b006c1abf67d90bc9c552.png)
            ## Planets	![](../../media/1d2d364640f5647f4105eca9da2a5a1a5579aa2d566db59b39e2ec0d046590fd.png)
            ### Jupiter	![](../../media/7c806b8459d64410c2cbf341e6c8f06194538840ae221eef47711bd54f37d055.png)

          - headings 一共有 *six levels* 。这对于实际用途来说绰绰有余，大多数 documents 使用两到三个 levels。记住只使用一次 first-level heading。遵循 hierarchy：second-level headings 建议只在 first-level headings 之后使用。

        - Font style

          - 使用 Markdown 你可以 change 这个 font style。例如，要以 bold 突出显示 text，在这个 text 前后 add 两个 asterisks（`**`）。当你想要 emphasize 某些 words 或 phrases 时，使用 bold type。例如，你可以用它来突出显示重要的 terms 或某物的 names。

          - **Markdown**	**Result**
            **Jupiter** is the fifth planet from the Sun.	**Jupiter** is the fifth planet from the Sun.

          - 你也可以通过使用 italics 来 draw 读者对 words 的 attention。要做到这一点，在 text 前后 add 一个 asterisk（`*`）。

          - **Markdown**	**Result**
            *Galileo Galilei* discovered Jupiter's four largest moons.	*Galileo Galilei* discovered Jupiter 的四颗 largest moons。

          - 你也可以借助 `~~` 创建一个 crossed out text：

          - **Markdown**	**Result**
            ~~Pluto is a planet~~。就目前而言，Pluto 被 classified 为 dwarf planet。	Pluto is a planet。就目前而言，Pluto 被 classified 为 dwarf planet。

          - 你可以组合这些 features 来 format 你的 text。

        - Lists

          - Markdown syntax 还允许你创建 ordered/unordered lists 并将它们相互 nest。Ordered lists 是 numbered，而 unordered lists 是 marked。

          - 对于 **ordered** lists，你只需在 text 前面加上带数字并后跟点的 positions。要创建 **an unordered list**，你需要在将成为你的 unordered list 中某一项的 text 前面加上 `-`、`*` 或 `+` 符号。要将一个 list nest 到另一个中，请像下面的示例那样添加 spaces。

          - **Markdown**	**Result**
            
            ~~~
            - Moons of Jupiter
              - Io
              - Europa
              - and so on
            - Spacecrafts in flyby missions
              1. Pioneer 10
              2. Pioneer 11
              3. and others
            ~~~
            	![](../../media/87b3fdbe844908d05eece488c962415eb2c447ed9eed414854f7d73c2b311923.png)

        - Quotes

          - 如果你需要 quote 某人，Markdown 也能帮你做到。要将一段 text 变成 quote，请在它前面加上一个 angle bracket（`>`）。

          - **Markdown**	**Result**
            > Jupiter 是 Solar System 中最大的 planet。	![](../../media/3bb464c46870a063d9537de0c879c447ef401822af84633b0ec406ccd3e75c0a.png)

          - 这个 feature 使 Markdown 在允许人们相互交流的 websites 上很方便。

        - Conclusion

          - Markdown 为 formatting textual information 提供了许多 options，我们只是向你介绍了其中一些。你可以访问 [markdownguide.org](https://www.markdownguide.org/basic-syntax) 站点，找到更多关于 Markdown syntax 的信息。

          - Markdown 经常被用于在 *Github* 和 *Gitlab* 上撰写 blogs、documentation 和 project descriptions。text design 的 usability 和 simplicity 受到了 *Stack Overflow* 站点的欣赏，在那里 programmers 可以 ask questions 并 exchange experiences。Markdown syntax 被用于帮助组织项目团队协作的产品中，比如 *Trello* 或 *Jira*。现在，让我们继续到 tasks。
