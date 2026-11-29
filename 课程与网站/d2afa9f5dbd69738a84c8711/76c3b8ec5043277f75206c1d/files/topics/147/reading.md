# Basic literals: numbers, strings and characters

## Computer science

### Programming languages

#### Java

##### Basics

###### Introduction to Java

###### Basic literals: numbers, strings and characters

        - 无论其 complexity 如何，一个 program 总是对 numbers、strings 和其他 values 执行 operations。这些 values 被称为 **literals**。Java 中有许多不同种类的 literals，但在本 topic 中我们只关注其中少数几个：那些在日常生活中始终围绕我们的。

        - **Java 中的 Basic literals**

        - ![](../../media/1d74414fce5694801cb3780749974abd67a3626515b509d1d01061c4cb80b4b7.png)

        - 把 literals 看作 groceries。要使用它们，通常需要把它们存放在某处。通常，它们被存储在 [variables](https://hyperskill.org/learn/step/3522) 中，你可以把它们想象成旨在容纳特定 type of data 的 containers。

        - Variables 只能存储匹配的 data。你不会想不小心把 honey 放进 cardboard cereal box，或把 cereal 倒进 salt shaker。为防止这类错误，要学会区分 basic literals：integer numbers、strings 和 characters。

        - Integer numbers

          - 你用这些 numbers 作为 natural numbers 来计数现实世界中的事物。Integer numbers 还包括 zero 和 negative ones。以下是几个用逗号分隔的 valid integer number literals 示例：`0, 1, 2, 10, 11, -100`。

          - 以下是 integers 在 code 中的使用方式：

          - 
            ~~~
            int numApples = 1000;
            ~~~
            

          - 阅读 code 对任何从事 IT 的人都至关重要，所以让我们一起解析它。这里你把 integer 1000 放入一个 integer type 的 variable，名为 numApples。这类似于用其指定内容填充一个 container！

          - 你可以通过用 underscores 将 digit 分成 blocks 来提高 code readability：`1_000_000` 比 `1000000` 更易读。所以让我们把 apples 打包，以便更容易出售它们：

          - 
            ~~~
            int numPackedApples = 1_000_000;
            ~~~
            

          - 如果这些 code snippets 对你来说还不够 100% clear，不必担心！它们旨在帮助你培养 code reading 的技能。只要把握整体含义并遵循你的 study plan，你很快就能编写自己的 code！

        - Characters

          - 一个 character 是单个 symbol，用 single quotes 表示。你可以使用 [character literals](https://hyperskill.org/learn/step/3522) 来表示像 `'A', 'x'` 这样的单个 letters、从 `'0'` 到 `'9'` 的 digits、whitespaces `(' ')`，以及像 `'$'` 这样的其他 characters 或 symbols。

          - 注意 quotes，避免把表示 digits 的 characters 与 digits 本身混淆：

          - 
            ~~~
            char charOne = '1'
            int numOne = 1
            ~~~
            

          - 有趣的事实：characters 介于 integers 和 strings 之间：它们类似 strings，但你可以用它们做 math。

        - Strings

          - 一个 string 是 characters 的 sequence，由 double quotes 包围。它表示基于文本的信息，例如 advertising line、webpage address 或 website login name。以下是一些 valid examples：`"text", "I want to know Java", "123456", "e-mail@gmail.com"`。如你所见，一个 string 可以同时包含 letters、digits、whitespaces 和其他 characters。

          - 由像 `"A"` 这样的单个 character 组成的 string 也是 valid string，但不要把它与 `'A'` character 混淆。注意 quotes 的差异！

          - 
            ~~~
            char singleQuoted = 'A'
            String doubleQuoted = "A"
            ~~~
            

        - 使用 variables 打印 literals

          - 在 Java 中，将 literals 赋值给 variables 并使用 `System.out.println` 打印它们是 fundamental operation。要将 literal 赋值给 variable，你首先用其 type [declare](https://hyperskill.org/learn/step/3522) 这个 variable，然后用 literal value 初始化它。例如，你可能会声明一个像 `int number = 42;` 这样的 integer variable，其中 `42` 是赋值给 `number` 的 literal value。类似地，对于 string variable，你可以写 `String greeting = "Hello";`，其中 `"Hello"` 是赋值给 `greeting` 的 string literal。一旦 variables 被初始化，你就可以使用 `System.out.println` 将它们的 values 打印到 console：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    int number = 42;
                    String greeting = "Hello";
                    
                    System.out.println(number);
                    System.out.println(greeting);
                }
            }
            ~~~
            

          - 例如，`System.out.println(number);` 将输出 value `42`，而 `System.out.println(greeting);` 将显示 `Hello`。这种方法允许你在 variables 中存储和操作 literal values，然后根据 Java programs 中的各种需要输出它们。

        - Conclusion

          - 你已经学会区分以下 literals：

            - 123 是一个 integer number，"123" 是一个 string；

            - 'A' 是一个 character，"A" 是一个 string；

            - '1' 是一个 character，1 是一个 integer number。

          - 你已经学习了 integer types 的基础知识，并且准备好创建简单的程序。Java 是为广泛的应用而设计的，作为一名开发者，你会用它来构建各种项目，比如 games、web services 和有用的工具。继续练习并运用你的知识！
