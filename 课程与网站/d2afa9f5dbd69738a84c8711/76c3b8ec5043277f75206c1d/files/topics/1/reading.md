# Method "main"

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Method "main"

        - **Java 中的** **[main method](https://hyperskill.org/learn/step/3489)** 是通往 Java programming 世界的 gateway。它是每个 Java application 的 starting point，是 execution 开始的地方，也是你的 code 所建立于其上的 foundation。在本 topic 中，我们将探讨 main method 的 significance、structure，以及它如何 kick-starts 你的 Java programs。

        - main method 的 declaration

          - Java 主要是一种 [object-oriented](https://hyperskill.org/learn/step/3489) language。这意味着一个 Java program 可以被视为一组 objects，它们通过调用彼此的 methods 来 communicate。一个典型的 Java program 包含许多 classes、interfaces、objects 以及 object-oriented programming 中的其他 concepts。

          - 即使是最简单的 "procedural-style" program，也至少应该有一个 class，并且其中包含 main method 来启动 program。main method 是任何 application 的 entry point。这意味着任何 program 的 execution 都从这里开始。自从 Java 7 以来，除了用这个 method 之外，没有其他方式可以启动 application（不包括在特殊的 application container 内启动 application 的情况，但我们的 materials 中不考虑这种情况）。

          - 让我们看一个最简单的 application 示例，它把文本 **"Hello, Java"** 打印到 [standard output](https://hyperskill.org/learn/step/3489)：

          - 
            ~~~
            public class Main {
            
                public static void main(String[] args) {
                    System.out.println("Hello, Java");
                }
            }
            ~~~
            

          - 这里有一个名为 `Main` 的 class。这个 class 包含用于启动 program 的 **the main method**。

          - 值得一提的是，包含 main method 的 class 可以有任何名称，但 main method 应该始终具有名称 `main`。

          - 让我们更仔细地看看 main method 的 declaration：

          - 
            ~~~
            public static void main(String[] args)
            ~~~
            

            - keyword `public` 表示这个 method 可以从任何地方被 invoked；

            - keyword `static` 表示这个 method 可以在不创建 class 的 instance 的情况下被 invoked；

            - keyword `void` 表示这个 method 不 return 任何 value；

            - array variable `args` 包含在 command line 输入的 arguments，如果没有 arguments，则这个 array 为空。

          - 如你所见，即使是最简单的 Java application 也包含许多 concepts。它们都将在接下来与 methods 和 object-oriented programming 相关的 topics 中学习。现在你只需要理解如何编写和运行一个带有 **the main method** 的简单 Java program。

          - **Shortcut** **key\:** 在 IntelliJ IDEA development environment 中输入 4 个字母 **psvm** 并按下 **Tab** 键，将自动创建一个带有 args arguments 的 **main method**。

        - main method 的 Invalid declarations

          - 如果 main method 有一个 invalid declaration，则可能有两种情况：

            - 你的 program 无法被 compiled

            - 你的 program 被成功 [compiled](https://hyperskill.org/learn/step/3489)，但无法被 started

          - **你的 program 无法被 compiled。**这种情况是当 main [method declaration](https://hyperskill.org/learn/step/3489) 破坏了 Java 的 [syntax](https://hyperskill.org/learn/step/3489)。

          - Examples：

            - invalid method declaration：没有 return value（甚至 `void`）。

          - 
            ~~~
            public static main(String[] args)
            ~~~
            

            - invalid method declaration：keyword 中有一处错误（`pulic` 而不是 `public`）。

          - 
            ~~~
            pulic static void main(String[] args)
            ~~~
            

          - **一个 program 可以被 compiled 但不能被 run。**当 main method 有一个正确的 declaration 作为 regular method，但不满足 main method 的特定要求时，就是这种情况。

          - 示例：

            - invalid arguments（应该是 `String[] args`）

          - 
            ~~~
            public static void main(String args) {
                System.out.println("Hello, Java");
            }
            ~~~
            

            - 这个 method declaration 没有 keyword `static`

          - 
            ~~~
            public void main(String[] args) { 
                System.out.println("Hello, Java");
            } 
            ~~~
            

          - 在这两种情况下，一个 error 在 runtime 发生。

        - 结论

          - 所以，main method 是任何 Java program 的 entry point。它有一个非常特定的 syntax，你需要记住。这个 method 的 declaration 必须遵守某些规则，包括 keywords `public`、`static` 和 `void`，以及 parameter `String[] args`。main method 的 incorrect declaration 可能导致这个 program 无法 compile。
