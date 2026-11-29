# Introduction to software architecture

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software architecture

###### Introduction to software architecture

        - 在一个由多个 components 组合而成的复杂 application 的 development cycle 开始时，你可能会注意到，你需要有一个合适的 structure 来表示其中发生的所有 interactions。**Software architecture** 就是定义这样一种 structure 的术语。它帮助你理解每个主要 system component 之间的 relationships，同时为 developers 和 clients 提供必要的 documentation。

        - 每个由多个不同 components 组合而成的 project 都必须有一个清晰的 software architecture，用来为这个 system 定义 technical and structural requirements。这让你能够在创建 project 时减少可能的风险。如果你需要在短时间内完成 project 并在 team 内建立 communications，你就需要掌握 software architecture。

        - 什么是 software architecture？

          - 例如，你想开发一个全新的 application，它有可能做任何你想做的事。你首先会做什么？你的答案应该是：“把我的 application 分成几个 components，写 documentation，并画出其中所有 connections 的 scheme”。

          - 基本上，**software architecture 或 SA** 是一种 pattern，它描述 system 的所有 inner components 以及它们之间的 interactions。它有你可以归类为 Direct 和 Indirect 的 spheres of influence。通过 direct influence，你可以对 project 本身做出任何 changes。比如 security and quality attributes 的改进、optimizing project structure，以及对 used technologies 的任何影响。

          - Indirect influence 指的是对 project 的 environment 做出 changes。在下面的图片中你可以看到这种 classification 是如何进行的。SA 直接影响 **Project Structure、IT environment** 和 **Quality Attributes**。而 indirect influence 则涵盖 **Human Dynamics** 和 **Business Strategy**。
            
            ![](../../media/fd8860896f59a7a99ae0191d4d800a5a4289d636d13567c1ee9dbc0ed9a2a7fe.png)

        - 为什么你会需要 software architecture？

          - 在处理一个复杂的 project 时，developers 需要理解他们在做什么、接下来会做什么，以及最终应该得到什么。一个描述 system 内每个 connection 的 architectural pattern 可以帮助 developers 理解他们的 project 并调整 workflow。

          - 以下是 software architecture 的一系列 advantages：

            - 它以简单的方式描述 system，而不涉及 implementation details。

            - 它显示所有 working scenarios。

            - 它区分 functional and quality requirements。

            - 它改善 working and business environment。

          - 如果你在 SA 的 elements 之间合理地分配 functions，你就有可能为正在 implementing new features 的 developers 节省时间。此外，新的 team members 也会更容易适应 workflow。

          - 不过，尽管创建 software architecture 能带来真正的改变，它并不总是得到恰当对待。因此我们会遇到表示 SA 的 methods 短缺，以及在制定 SA 时缺乏 prioritization 的问题。

        - software architecture 的类型

          - 你并不总是需要创建一个完全独特的 software architecture，因为有许多不同的 pattern types 是作为常见问题的 optimal solutions 而创建的。有几种 pattern types，比如 *Layered*、*Primary-Secondary*、*Peer-to-Peer* 等。你将在未来的 topics 中进一步了解它们。要表示任何 pattern，你可以使用 schemes、models、diagrams，甚至收集每个 architectural decision 的 documents（比如 **Architecture Decision Record (ADR)**）。此外，你可以通过 Unified Modeling Language 或 **UML** 来可视化 SA。**UML** 是一种 visual language，它组合了为各自目的而指定的不同类型的 diagrams。

          - 为了更好地理解，以下是几种基本的 software architecture 类型：

            - **Application architecture** —— 对构建一个 application 所需的 patterns 的描述。这种类型的 architecture 为 team 提供构建一个结构良好的 app 的 roadmap。

            - **Information architecture** —— 对 content organization、structure 和 labeling 的描述，其方式让 users 能够方便地访问他们需要的信息。

            - **Database architecture** – 一个 concept，它 focuses on 一个 database management system (DBMS) 的 design、development、implementation 和 maintenance。简单来说，它是一个 architecture，它 describes 实现和维护一个 database 所需的全部 steps，同时为用户和管理员提供对其 functions 的适当 access。

            - **Network architecture** – 对一个 network system 的 physical and logical design 的 description。基本上，它 depicts network components 之间的 relations 以及它们的 logical functions。

        - Conclusion

          - Software architecture 是一个 complex concept，它 combines IT 的 knowledge 与一种表示它的方式。为一个 project 拥有一个 software architecture 会带来一些 benefits，例如 written documentation 和 plans，它们帮助 developers 朝着一个 common goal 工作。通过创建一个 software architecture，你有可能在将来节省你的时间，确保你的 project 在其核心拥有一个 solid structure。
