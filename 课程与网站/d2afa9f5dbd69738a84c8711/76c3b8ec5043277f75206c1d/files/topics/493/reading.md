# Frameworks

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software distribution

###### Frameworks

        - 所有 programs 都各不相同，就像雪花一样，然而它们在 code 中有一些 similarities，我们想引起你注意，或者更确切地说，这些 similarities 如何能被用于 developer 的优势。在 programming 中，常见做法是复用打包进 libraries 的 code，以简化 development 并避免一遍又一遍地犯同样的 errors。这样的 libraries 存在于大多数 programming languages 中；它们提供良好的 documentation 和经过充分测试的 code，被许多人使用。

        - 像 Internet stores、online banks 或 social networks 这样的大型 applications 往往需要相同的典型 components 和 functionality，例如 user authorization、database interaction、sending notifications 等等。为了复用它们，developers 为所有流行的 programming languages 创建了一种特殊的 software，称为 **frameworks**。

        - 一个 **framework** 是一种通用的、可复用的 software，它 facilitates 典型 applications 或其部分的 development。它由结构化的 code templates 组成，并提供 generic functionality，可以轻松地 extended 以满足特定 application 的需求。为了 relinquish 对 low-level tasks 的控制并专注于 high-level problems，你应该使用 framework 提供的 API。它可以显著减少总的 development time。

        - 有些 frameworks 如此之大，以至于它们实际上是不同 frameworks 和 libraries 在单一名称下的联合。

        - Frameworks vs libraries

          - 乍一看，frameworks 和 libraries 似乎非常相似，但事实并非完全如此。

          - 使用 frameworks 的 applications 构建在它们之上，并 extend 它们的 code 以获得特定 functionality。在某种意义上，framework 充当 application 或其部分的 skeleton，并设定“the rules of the game”。另一方面，library 只提供一些特定的 operations，而没有这种全局影响。这就是 frameworks 和 libraries 之间的关键区别。然而，libraries 可以作为 frameworks 的一部分被提供。

          - 当然，frameworks 和 libraries 之间明显的 similarities 是无法避免的。使用 framework 的 programmer 不修改其 source code，只作为其 user 行事。

        - Inversion of Control

          - frameworks 附带的最常见原则是 **Inversion of Control (IoC)**。

          - 在 framework 中，与 libraries 或标准 user applications 不同，整个 program 的 flow of control 不是由 caller 决定，而是由 framework 决定。这意味着 framework calls 你的 code，而不是反过来：

          - ![](../../media/7dd154c3d234eca739072203e140f12eacdda9779bc7d70661429095e6b93d17.png)

          - 这种情况发生是因为 framework 提供了用于解决可能任务的 templates，而 templates 之间的 interaction 已由 framework 的 developers 定义。framework 的 user 只是取用 templates，并用 application-specific code 来 extend 它们。

        - Advantages and disadvantages

          - 是时候权衡一切了。先从积极的一面说起，使用 frameworks 有许多强大的 advantages：

            - 快速的 prototyping 和 development；

            - project structures 的 standardization：具有相同结构的类似 projects 更容易理解；

            - 在世界各地的公司中被广泛使用；

            - 由作者进行 bug fixes 和 security updates；

            - 设计良好的 skeleton：通常，frameworks 使用最新的 practices 和 patterns 来为 applications 提供坚实的 skeleton。

          - 尽管有这些 advantages，也存在一些常见的 drawbacks：

            - 选择一个不合适的 framework 会使 application 更难 implement；

            - Application slowdown：frameworks 经常做很多对 programmers 隐藏的 heavyweight things；

            - 很难用一个不再合适的 framework 替换成另一个，而 libraries 可以很容易地被替换；

            - 你可能会遇到 framework 中的一个 bug，它可能影响你的工作。

          - 这可能不是 advantages 和 disadvantages 的完整列表，但随着你在使用 frameworks 上获得更多 practice，你会自己发现它们。

        - 如何选择 frameworks

          - 通常，每种 programming language 都有几个 frameworks 可供选择。当然，如果你来到一家已经在使用某个 framework 的公司，你可能没有选择。但如果你确实有选择，在做决定时尽量考虑所有可能的 benefits 和 problems。

          - 以下是选择合适 framework 的一些一般建议：

            - 注意那些有良好 documentation 的 well-known frameworks。这会大大简化使用，并让你轻松找到已经熟悉这个 framework 的 developers。一些流行的 frameworks 甚至成为开发特定类型 applications 的 **de facto standard**。这样的 frameworks 应该首先考虑。

            - 如果你编写一个很可能永远不会改变的小 application，你可以在没有 frameworks 的情况下开发它。此外，对于这样的 application，它们可能引入不必要的额外 complexity。但你也可以考虑使用所谓的 **lightweight frameworks**，或者只为 application 的某些部分选择一个 framework。

          - 这是一般信息；正如我们所说，programs 各不相同，那里可能的 frameworks 也各不相同。最好的部分是了解具体的 frameworks 并密切地与它们一起工作。

        - Conclusion

          - 如你所见，framework 只是整个 application 或其某些部分的 skeleton。developers 围绕这个 carcass 构建他们需要的 application。这体现在 frameworks 的普遍原则中：'the Inversion of control'。这意味着是 framework，而不是你，调用你的 code 和 libraries。

          - 使用 frameworks 的重要 benefits 中，首先是快速的 development，以及 application 的标准且设计良好的 structure。然而，你不应忘记可能的 flaws，例如为特定 task 选择了糟糕的 framework、application 可能的 slowdown，以及将来用一个 framework 替换另一个 framework 的潜在 problems。

          - 当你为特定 task 选择 framework 时，我们建议你先看看那些有良好 documentation 的 well-known ones，对于简单的 tasks——考虑更简单的 lightweight frameworks 或根本不用 frameworks。
