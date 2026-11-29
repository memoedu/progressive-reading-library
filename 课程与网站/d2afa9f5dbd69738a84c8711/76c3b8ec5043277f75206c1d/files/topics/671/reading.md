# Libraries

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software distribution

###### Libraries

        - 如果你已经熟悉至少一种 programming language，你就知道任何 programming language 都有 human-readable design。它们中的大多数使用 Latin-script symbols 来表示 functions、keywords 和 operators。然而，这并不是机器能理解的语言，这就是为什么我们使用 interpreters、compilers 和 assemblers。所以，为了让创建 machine code 的过程更容易，我们需要一个 high-level interface，使我们能够用 verbal commands 进行操作，而这些命令会被程序本身转换为 'zeros and ones'。

        - ![](../../media/c17f6798a792749d16fe7486f5f557bcf95f389a28a2c8ecdfa6297b6255e933.png)

        - 当你想要复用提供 high-level functions 和 methods 的现有代码，而不是自己再写一遍时，同样的想法也可以应用。我们在这里不是要谈论乏味的 copy-paste，而是 programming libraries 的用处。

        - High-level 意味着你调用的每个 function 都为你 orchestrate 了 low-level work。例如，某个想象中的 function `WRITE_DATA` 在底层 opens 一个 file，writes data 到其中，最后 closes 这个 file。

        - 什么是 library

          - 一个 **programming library** 是 reusable 且 redistributable code 的 collection，它具有 well-defined interface 可供使用。

          - 一个 library 为你提供 high-level functions 和 methods。我们可以期望一个 library 有 documentation 来帮助你熟悉 inner implementation 的 behavior。你应该把一个 library 当作 black box：你有它 interface 的 documentation，但你不需要知道 implementation。就像 programming languages 把你与 machine code 的工作隔离开来一样，libraries 把你与 low-level operations 的工作隔离开来。

          - 那么，你怎么想：一大堆不连贯的 functions 能成为一个 library 吗？当然可以，但不太可能有人会用它！让我们试着强调在 usability 方面我们认为重要的主要 features。一个好的 library：

            - 属于一个 knowledge domain，例如，reading 和 writing 到 files，仅此而已

            - 提供 documentation

            - 有清晰的 interface，其中每个 object 的 name 反映它的 function

            - 其中没有 malicious code

            - 有 tests

            - 遵循 programming language 的 code style

          - ![](../../media/b7c6d8ea8b6d0a8061ca6821d169a05cabee85c5c3240339ec1f745873915af2.png)

          - 现在你知道如何判断你选择的 library 是否写得好。我们究竟该如何使用它？

        - Standard 和 third-party libraries

          - libraries 有几种类型，但你在哪里能找到它们？

          - Programming language implementations 是你可以安装到计算机上的常见 software，大多数 implementations 都附带 standard libraries。**standard library** 是用于 development process 基本需求的稳定且标准化的 modules collection。通常，standard libraries 由常见 utilities 组成，例如 working with the file system、making network connections 或 parsing JSON files，并且是 programming language specification 的一部分。

          - standard library 几乎无法覆盖你的所有需求。例如，你可能想做一个 desktop application 或一个 web crawler，但 standard library 并没有为此提供方便的工具。在这种情况下，你可以在互联网上搜索，在像 [GitHub](https://github.com/) 这样的网站上找到一个 third-party library。一个 **third-party library** 是 high-level modules 的 collection，独立于 programming language 的 standard library。这些 libraries 通常是 open source。

          - 要在你的 program 中包含一个 library，你应该使用一个 keyword 和它的 name。如果你使用 third-party tools，你应该先查阅 documentation，了解如何将它安装到你的计算机上；library 的作者在 [README](https://en.wikipedia.org/wiki/README) 文件中提供了这一信息。

          - 所以，现在你可能觉得自己已经学会了使用 libraries 的所有 basics。不过，你也许还有一个问题：它是否比你自己写代码更高效？答案是：在许多情况下，是的。

        - 为什么使用 libraries

          - libraries 并不是所有 programming problems 的 silver bullet。并非所有 libraries 都足够 mature，可用于 production code，其中一些还是 buggy。如果问题太 narrow，即使存在一个 library，也很难找到它来解决。

          - 让我们假设针对你的问题存在一个 library。我们无法覆盖所有情况，但可以给你几个使用它的理由：

            - 它减少了开发 end product 的时间。我们可以专注于 implementing 这个 application 的 logic，而不是制作 auxiliary software。

            - 一个 library 的开发是 community-driven 的。这意味着许多人支持一个 library，而如果一个 library 是 open source 并且你愿意，你也可以加入他们。

            - 如果一个 library 是 popular 的，许多公司和程序员都会使用它。这意味着这个 library 已经被不同的人 tested 和 used，而你团队中的新开发者很可能也认识这个 library。

            - libraries 有 documentation。你只需读一个 tutorial，就可以开始使用一个 library，而无需了解 inner implementation。

          - libraries 的主要目标是防止人们把同样的工作做两遍。你可以遵循这条规则，在制作你的 software 时不被其他问题分心。

          - 如果你的 code 使用了一个 library，你总是可以用自己的实现 replace 一个 library function，而不会 breaking 这个 program。你掌控着自己想使用什么。

        - 结论

          - 让我们总结一下到目前为止所学的内容。本质上，一个 library 是为特定 situations 而制作的、带有可理解 interface 的 code 的 compilation。libraries 可以是 standard 或 third-party。在许多情况下，使用 third-party libraries 而不是编写自己的 code 是合理的，仅仅因为它节省时间和精力。此外，popular libraries 通常经过充分 tested，而且如果它们是 open-source，你甚至可以加入其支持者的 community。
