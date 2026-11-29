# Writing first program

## Computer science

### Programming languages

#### Java

##### Basics

###### Introduction to Java

###### Writing first program

        - 在这个 topic 中，我们将构建我们第一个 Java program。我们的 program 将只是 print **"Hello, World!"** 到屏幕上（大多数 programmers 在学习新 languages 时的一个 tradition）。我们的 code 一开始可能看起来不太令人兴奋，然而，我们将学习所有 Java programs 都需要遵循的 basic template。

        - 这个 Hello World program

          - 这里是这个 program 的 Java code：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    System.out.println("Hello, World!");
                }
            } 
            ~~~
            

          - 你可以在[这里](https://www.jdoodle.com/online-java-compiler)的 **Your Code** 部分输入这段 code，然后按 **execute** 按钮。在 **result** 部分，你将看到：

          - 
            ~~~
            Hello, World!
            ~~~
            

          - 如果你已经安装了 Java，你可以在你的计算机上 run 这个 program。如果没有，现在没有必要安装它。我们稍后会做那件事。

        - 基本的 terminology

          - 既然你已经看到了 result，让我们学习一些 basic terminology，然后试着理解这个 program。

            - **Program** – 一个 instructions 的 sequence（称为 [statements](https://hyperskill.org/learn/step/3521)），它们以可预测的方式一个接一个地执行。[Sequential](https://hyperskill.org/learn/step/8419) flow 是最常见、最直接的 statements 的 sequence，其中 statements 按照它们被写下的顺序执行——从上到下，以 sequential 的方式；

            - **Statement** – 一个单一的 action（比如 print 一些 text），以分号（`;`）终止；

            - **Block** – 一组零个、一个或多个 statements，用一对大括号 `{...}` 括起来；上面的 program 中有两个这样的 blocks；

            - **Method** – 一个 statements 的 sequence，表示一个 high-level operation（也称为 subprogram 或 procedure）；

            - **Syntax** – 一组 rules，定义一段 code 需要如何写才能是 valid 的；Java 有它自己特定的 [syntax](https://hyperskill.org/learn/step/3521)，我们将学习它。

            - **Keyword** – 一个在 programming language 中有特殊含义的词（`public`、`class` 以及许多其他词）。这些词不能在你自己的 program 中用作 variable names；

            - **Identifier or name** – 一个在 program 中指向某个东西的词（比如一个 [variable](https://hyperskill.org/learn/step/3521) 或一个 function name）；

            - **Comment** – 对 code 做什么的文本解释。Java comments 以 `//` 或 `/*` 开头；

            - **Whitespace** – 所有不可见的 characters（space、tab、newline 等）。

        - 在显微镜下的 Hello World program

          - 这个 **Hello World** program 说明了 Java programs 的基本 elements。目前，我们只讨论最重要的 elements。

          - 1. **The** **public class****.** 它是 program 的基本 unit。每个 Java program 必须至少有一个 class。一个 class 的 definition 由 `class` keyword 后跟 class name 组成。一个 class 可以有任意 name，比如 `App`、`Main` 或 `Program`，但它不能以数字开头。一对大括号 `{...}` 括住一个 class 的 body。

          - 
            ~~~
            public class Main {
                // ...
            }
            ~~~
            

          - `//` 之后的 text 只是一个 comment，不是 program 的一部分。我们将在后面的 topics 中详细学习 comments。

          - **2. 这个** **[main method](https://hyperskill.org/learn/step/3521)****。**为了让程序 runnable，我们把一个名为 `main` 的 method 放在一个 class 里面，否则它就不会 run。它是 Java program 的 entry point。同样，花括号 `{...}` 包围着这个 method 的 body，其中包含 programming statements。

          - 
            ~~~
            public static void main(String[] args) {
                // statements go here
            }
            ~~~
            

          - 这些 keywords `public`、`static` 和 `void` 稍后会讨论，所以现在只需记住它们。这个 method 的名字（`main`）是 predefined 的，并且应该始终相同。Capitalization 很重要：如果你把你的第一个 method 命名为 **Main**、**MAIN** 或其他什么，这个 program 就无法 start。

          - 元素 `String[] args` 表示从外部世界传递给这个 program 的一串 arguments。现在不用担心它们。

          - **3. Printing "Hello, World!"**。这个 method 的 body 由 programming statements 组成，它们决定这个 program 在 start 之后应该做什么。我们的 program 使用下面的 statement 来 print 字符串 **"Hello, World!"**：

          - 
            ~~~
            System.out.println("Hello, World!"); //  each statement has to end with ;
            ~~~
            

          - 这是从 **Hello World** program 中要理解的最重要的事情之一。我们 invoke 一个特殊的 method `println`，在屏幕上 display 一个字符串，后面跟着一个 new line。我们经常会用这种方式在屏幕上 print 一些感兴趣的内容。这段文本被 print 时没有双引号。

          - 重要的是，**"Hello, World!"** 不是 keyword，也不是 identifier；它只是一些要被 print 的文本。

        - Keywords

          - 如你所见，即使是一个简单的 Java program 也由许多元素组成，包括作为这门语言组成部分的 **keywords**。总的来说，Java 提供了 50 多个 keywords，你会在这个平台上逐渐学到它们。完整列表在[这里](https://en.wikipedia.org/wiki/List_of_Java_keywords)，不过你现在不需要记住全部。

          - 注意，`main` 不在给定的列表里，因为它不是 keyword。

          - 恭喜你学会了如何创建你的第一个 Java program！这个简单的 "Hello, World!" 例子只是一个开始。随着你的进步，你会 build 更复杂的 projects，你可以把它们添加到你在 GitHub 上的 portfolio 中，并向潜在的雇主 showcase。随意完成你喜欢的 projects，并与他人 share 它们。记住，学习是一段旅程，我们会在每一步都帮助你！

        - Conclusion

          - 我们已经讨论了你能用 Java 写的最简单的 program。它有一个单一的 class，带有一个单一的 `main` method。每个 Java program 都必须有一个 `main` method，因为它是这个 program run 时第一个被 execute 的。 不要担心记住这个主题中用到的每一个术语（syntax、statement、block）。这些术语会在后续材料中再次出现。不要忘记把提供的 **Hello World** program 作为你自己 programs 的 template。
