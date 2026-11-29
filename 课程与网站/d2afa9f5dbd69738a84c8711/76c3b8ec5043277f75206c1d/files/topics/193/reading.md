# Printing data

## Computer science

### Programming languages

#### Java

##### Basics

###### Introduction to Java

###### Printing data

        - 当你编写 programs 时，你经常需要 print calculation results、text 或任何其他类型的 data。此外，在整个这个 educational platform 中，你会编写大量在屏幕上 print data 的 programs。让我们学习如何使用 Java 中的 standard approach 来做到这一点。

        - 使用 println() 和 print() 显示 text

          - [**Standard output**](https://hyperskill.org/learn/step/3749) 是一个 receiver，program 可以向它发送作为 text 的 information。它被所有常见的 operating systems 支持。Java 提供了一个特殊的 `System.out` object 来与 standard output 配合工作。我们会经常用它来 print data。

          - `println` method 在屏幕上显示传入的 string，后跟一个 new line（**print-line**）。例如，下面的 code snippet 会 print 四行。

          - 
            ~~~
            System.out.println("I ");
            System.out.println("know ");
            System.out.println("Java ");
            System.out.println("well.");
            
            ~~~
            

          - 以下是我们得到的 output：

          - 
            ~~~
            I
            know
            Java
            well.
            ~~~
            

          - 所有 strings 都按原样被 printed，没有 double quotes。

          - 这个 method 允许你在没有给出 string 时 print 一个 empty line：

          - 
            ~~~
            System.out.println("Java is a popular programming language.");
            System.out.println(); // prints empty line
            System.out.println("It is used all over the world!");
            ~~~
            

          - 以下是 output：

          - 
            ~~~
            Java is a popular programming language.
            
            It is used all over the world!
            ~~~
            

          - `print` method 显示传入的 value，并把 cursor（我们显示 value 的位置）放在它之后。例如，下面的 code 在一行中 outputs 所有 strings。

          - 
            ~~~
            System.out.print("I ");
            System.out.print("know ");
            System.out.print("Java ");
            System.out.print("well.");
            
            ~~~
            

          - 我们收到以下 output：

          - 
            ~~~
            I know Java well.
            ~~~
            

          - 注意 words 之间的 spaces。我们把它们传给 method 用于 printing。

          - 在 IntelliJ IDEA development environment 中输入 4 个字母 **sout** 并按下 **Tab** 键，会自动为你写入 `System.out.println()`

        - 使用 escape characters 实现 new line

          - 在许多 programming languages 中，包括 Java，你可以使用 [escape character](https://hyperskill.org/learn/step/3749) `\n`，它把 cursor 移到下一行 output 的开头。当你在传给 `System.out.print` 的 string 中包含 `\n` 时，它会在该处断开 text，并在下一行继续 printing。例如，语句 `System.out.print("Hello\nWorld");` 会 output 以下内容：

          - 
            ~~~
            Hello
            World
            ~~~
            

          - 当你需要在多个位置把长 text 分成 new lines，或当你需要多个 new lines 时，这个选项很有用：

          - 
            ~~~
            Hello
            
            
            
            World
            ~~~
            

          - 以下内容可以通过使用四个 `\n` characters 来实现：

          - 
            ~~~
            System.out.print("Hello\n\n\n\nWorld");
            ~~~
            

        - Printing numbers 和 characters

          - `println` 和 `print` 两个 methods 都允许 program print 不仅是 strings 和 characters，还有 numbers。

          - 让我们 print 两个 secret codes。

          - 
            ~~~
            System.out.print(108);   // printing a number
            System.out.print('c');   // printing a character that represents a letter
            System.out.print("Q");   // printing a string
            System.out.println('3'); // printing a character that represents a digit
            
            System.out.print(22);
            System.out.print('E');
            System.out.print(8);
            System.out.println('1');
            
            ~~~
            

          - 以下是我们的 output：

          - 
            ~~~
            108cQ3
            22E81
            ~~~
            

          - 与 strings 一样，这些 printed characters 中没有任何一个包含 quotes。

        - Concatenating data

          - 在实践中，你可能需要将 `System.out.println` 内的 strings 或其他 literals concatenate 成单个 output。你可以通过简单地将它们彼此相邻放置并使用 + operator 来 join 它们，从而实现这一点。例如，如果你想打印带有 name 的 greeting，你可能会这样写：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    String name = "John";
            
                    System.out.println("Hello, " + name + "!"); // Hello, John!
                }
            }
            
            
            ~~~
            

          - `+` operator 将这些 elements merges 成一个 cohesive string，然后将其传递给 `System.out.println`，以在 console 上 display 结果。同样，你可以将 strings 与 integers 或其他 types concatenate：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    int age = 33;
            
                    System.out.println("Hello, I am " + age + " years old."); // Hello, I am 33 years old.
                }
            }
            
            ~~~
            

          - 在这种情况下，该 type 的 value 会被 converted 为 string，并与 `+` operator 左侧的 string merged。

          - 请记住，当你在 Java 中将一个 string 与多个 integers concatenate 时，这些 integers 会被 converted 为它们的 string representations，并按顺序 concatenated。以下是它逐步工作的方式：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    System.out.println("Hello, I am " + 3 + 3 + " years old."); // Hello, I am 33 years old.
                }
            }
            
            ~~~
            

          - 你可能期望结果是 "**Hello, I am 6 years old**"，但当你将第一个 integer 与 string concatenate 时，你会得到 "**Hello, I am 33**" 作为结果。然后第二个 `+` operator 将这个 string 与另一个 `3` merges，再次将 integer converted 为 string。

        - Conclusion

          - 在 Java 中，你可以使用 `System.out` object 通过 standard output 来 print data。你可以使用 `println` method 在新的一行中 display 传入的 string，并使用 `print` method 在单行中 output 所有传入的 strings。这两个 methods 也都允许你 print numbers 和 characters。
