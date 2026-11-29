# Introduction to Java

## Computer science

### Programming languages

#### Java

##### Basics

###### Introduction to Java

###### Introduction to Java

        - 是否曾想过为什么 Java 的 logo 是一杯冒着热气的咖啡？Java 的创造者在为他们的新语言头脑风暴名字时，选择了 'Java'，这是 'coffee' 的一个俚语。正如 coffee 为我们的一天提供能量，Java 以其 robust 和 versatile 的 features 为 tech world 提供动力。

        - 在本主题中，我们将探讨为什么 Java 在二十多年里一直是 developers 中的 popular choice，以及它如何在 various domains 中 brewed success。我们还将向你介绍你的第一个 Java program。所以，拿起你的那杯 coffee，加入我们这段进入 Java 世界的激动人心的旅程吧！

        - ![](../../media/bf970b124057ac01cf6220e693ec8e6b03c07a7a7e7d0c72c7f793897ee36d31.png)

        - **Java language 的 logo**

        - 什么是 Java

          - **Java** 是一种 high-level、class-based、[object-oriented](https://hyperskill.org/learn/step/38627) programming language。James Gosling 在 Sun Microsystems（现为 Oracle Corporation 的一部分）设计了它，它于 1995 年发布。这门语言是本着 "**Write Once, Run Anywhere**"（WORA）philosophy 开发的。这一原则凸显了 Java 的关键 feature——[**platform independence**](https://hyperskill.org/learn/step/38627)，使得同一个 Java program 无需修改即可在多个 platforms 上运行。

          - Java 被设计得既 **simple** 又 **powerful**。它从 C 和 C++ 借用了它的 [syntax](https://hyperskill.org/learn/step/38627)，但消除了某些 low-level programming complexities，例如 C++ 中的 explicit memory management 和 multiple inheritance。与这两种语言不同，Java 不要求你手动清理 application memory，因为它有一个 garbage collector 会自动执行这项任务。Java 以其 robustness、security 和 simplicity 著称，已成为全世界 developers 中的 popular choice。它支持不同的 programming techniques，包括 generic programming、multithreaded and concurrent programming 以及 functional programming。

        - Java 应用在哪里

          - 让我们回顾一个典型的一天，看看 Java 如何在我们甚至没有意识到的情况下影响我们的生活。

          - 想象一下在你 <u>Android</u> alarm 中醒来。当你伸手去 snooze 它时，你正在与一个用 Java 构建的 <u>application</u> 交互。你决定使用像 <u>IntelliJ IDEA</u> 或 <u>Eclipse</u> 这样的 development tool 来处理一个 project。当你编写并 [compile](https://hyperskill.org/learn/step/38627) 你的 code 时，Java 就在那里，构成这些 development tools 的 backbone。午餐时，你欣赏 <u>Netflix</u> 节目或 <u>Spotify</u> 音乐，这两项服务都由 Java 提供动力。之后，你完成 project 并收到 payment。在幕后，Java 正在勤勉地工作，处理你的 request。晚上，你用一局 <u>Minecraft</u> 放松，这又是一个基于 Java 的 application。

          - Java 就像一位沉默的朋友，从我们醒来的那一刻直到我们结束一天，以无数方式帮助我们，让我们的生活更轻松。

        - 一个 Java 的示例

          - 让我们创建经典的 "Hello, World!" program，这是来自你计算机的友好问候。

          - 这是该 program：

          - 
            ~~~
            public class HelloWorld {
                public static void main(String[] args) {
                    System.out.println("Hello, World!");
                }
            }
            ~~~
            

          - 如果它现在看起来有点晦涩，不要担心。你很快就会掌握它。

          - 这个 program 只是将短语 "Hello, World!" 打印到 console。但这里有很多内容在发生：

            - **public class HelloWorld** - 在 Java 中，你编写的所有 code 都将位于 classes 内部。我们在告诉 Java 我们正在创建一个新的 public class（一种 blueprint），并将它命名为 HelloWorld。每个 Java application 都必须至少有一个 class。

            - **public static void main(String\[\] args)** - 这是我们 program 的核心，execution 从这里开始。

            - **System.out.println("Hello, World!");** - 这是我们 program 的第一句话！这条 command 指示 Java 通过 `System.out.println()` method 将 "Hello, World!" 打印到 console，提供即时反馈。

          - 注意，在 Java code 中，我们使用不同类型的 brackets，如果你打开任何 bracket，你都需要关闭它。

          - 就这样，你的第一个 Java program！这是一小步，但它标志着一段进入 Java programming 的激动人心的旅程的开始。

        - Conclusion

          - Java，以其 robust features 和 platform independence 而闻名，stands 作为一个 top programming language。它的 clear syntax 和 automatic memory management 促成了它的 popularity。随着你在学习中不断进步，你会更深入地探索 Java 的 key concepts 和 methods。有 Hyperskill 为你指引，你正在用 Java 做 great things 的路上！
