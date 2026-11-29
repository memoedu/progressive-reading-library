# Errors in programs

## Computer science

### Programming languages

#### Java

##### Basics

###### Simple programs

###### Errors in programs

        - 假设，你正在写一个 Java program。在它的 compilation 或 execution 期间，可能发生不同的 errors。我们将把所有可能的 errors 分成两组：**[compile-time errors](https://hyperskill.org/learn/step/3536)** 和 **[run-time errors](https://hyperskill.org/learn/step/3536)**。

        - 让我们看看 errors 发生的各种情况以及如何避免它们。

        - Compile-time errors

          - Compile-time errors 是阻止一个 Java program 被 compiled 的 errors：

            - 一个 [syntax error](https://hyperskill.org/learn/step/3536)：一个不正确的 keyword，一个在 statement 末尾被遗忘的 `;` symbol；

            - 一个糟糕的 source code file name；

            - invoking 一个 non-existing method；

            - 以及许多其他情况。

          - 考虑一个 compile-time errors 的例子。下面的 program 应该输出字符串 **"Hello!"** 但它不 compile。

          - 
            ~~~
            public class MyClass {
            
                public ztatic void main(String[] args) {
                    System.out.printn("Hello!");
                }
            }
            ~~~
            

          - 这个 program 中有两个 errors：

            - keyword `static` 中的一个 typo；

            - method `println` 的不正确 name。

          - 如果你修正这些 mistakes，就有可能 compile 这个 program。

          - 为了避免这样的 errors，programmers 使用带有 static code analyzer 的现代 IDE（Integrated Development Environment）。这个 tool 让 programmers 能够在 compilation 之前识别 compile-time errors。此外，它能够高亮关于更复杂 errors 和你的 code 中 weak places 的 warnings，以及关于如何改进 code 的 tips。

          - 随着时间的推移，你将写出包含更少甚至没有 compile-time errors 的 code。

        - Run-time errors

          - Run-time errors（也称为 "bugs"）是在 program 运行期间发生的 errors。Run-time errors 会导致你的 program 行为异常，甚至可能停止 execution。

          - Run-time errors 有两个 subtypes：

            - **[logic errors](https://hyperskill.org/learn/step/3536)** —— 当 program 因为 code 不正确而产生一个错误结果时（例如，你的 program 输出 **"Hi!"** 而不是 **"Hello!"**）；

            - **unhandled exceptional events**，比如 division by zero、not found files 以及其他意外情况。

          - 我们将在后续课程中学习如何处理 exceptional events（exceptions）。

          - 避免这类 run-time errors 比避免 compile-time errors 是更困难的任务。如果你的 program compiles successfully，并不能保证它没有 bugs。有不同的策略来找出这类 errors：

            - 对你的 program 进行 **debug**；

            - 为你的 program 编写 **automated tests**；

            - 将 **[code review](https://hyperskill.org/learn/step/3536)** 这一实践作为 development process 的一部分来使用。一般来说，这一实践指的是这样一种情形：一个或多个 developers visually inspect 一个 program 的 source code。

        - 结论

          - Compile-time errors 发生在 program fails to compile 时。它们包括 typos 和 incorrect method invocations。

          - IDEs 中的 Static code analyzers 有助于在 program compilation 之前 spot compile-time errors。

          - Run-time errors，即 bugs，发生在 compilation 之后、program is running 时。它们可能导致 unexpected program behavior 和 crashes。

          - Debugging 是识别你 program 中 run-time errors 的有用工具。
