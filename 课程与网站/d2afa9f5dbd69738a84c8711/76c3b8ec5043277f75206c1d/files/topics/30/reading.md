# Comments

## Computer science

### Programming languages

#### Java

##### Code organization

###### Code style

###### Comments

        - 在一个 Java program 内部，你可以写一段会被 Java compiler 忽略的特殊文本——称为 **comment**。Comments 允许你将 code 从 compilation process 中排除（disable 它），或者向你自己或其他 developers 阐明一段 code。在我们的材料中，我们在 theory 和 practice lessons 中使用 comments 来解释我们的 code 如何以及为何工作。

        - Java programming language 支持三种 comments。

        - End-of-line comments

          - Java compiler 会忽略从 `//` 到该行末尾的任何文本。

          - 
            ~~~
            class Program {
                public static void main(String[] args) {
                    // The line below will be ignored
                    // System.out.println("Hello, World");
                    // It prints the string "Hello, Java"
                    System.out.println("Hello, Java"); // Here can be any comment
                }
            }
            ~~~
            

          - 在上面的例子中，`//` 之后的文本会被 compiler 忽略。

        - Multi-line comments

          - compiler 会忽略从 `/*` 到最近的 `*/` 的任何文本。它可用于 multiple 和 single-line comments。

          - 
            ~~~
            class Program {
                public static void main(String[] args) {
                    /* This is a single-line comment */
                    /*  This is an example of
                        a multi-line comment */
              }
            }
            ~~~
            

          - 你可以在 [end-of-line comments](https://hyperskill.org/learn/step/3520) 内部嵌套 [multi-line comments](https://hyperskill.org/learn/step/3520)：

          - 
            ~~~
            class Program {
                public static void main(String[] args) {
                    /*
                    System.out.println("Hello"); // print "Hello"
                    System.out.println("Java");  // print "Java"
                    */
                }
            }
            ~~~
            

          - 上面 code 的这一部分由于 `/* ... */` 字符而被 compiler 忽略。

        - Java documentation comments

          - compiler 会忽略从 `/**` 到 `*/` 的任何文本，就像它忽略 multi-line comments 一样。

          - 这些种类的 comments 可用于通过 **[javadoc](https://hyperskill.org/learn/step/3520)**  tool 自动生成关于你的 [source code](https://hyperskill.org/learn/step/3520) 的 documentation。通常，这些 comments 被放在 classes、interfaces、methods 等的 [declarations](https://hyperskill.org/learn/step/3520) 上方。一些特殊 labels 如 `@param` 或 `@return` 常用于控制该 tool。然而，它们是可选的，我们暂时不会处理它们。只是如果你看到它们，不要感到惊讶。

          - 见下面的例子。

          - 
            ~~~
            class Program {
                /**
                 * The main method accepts an array of string arguments
                 *
                 * @param args from the command line
                 */
                public static void main(String[] args) {
                    // do nothing
                }
            }
            ~~~
            

          - 如果你还没有完全理解 **the documentation comments**，不要害怕。这将在其他 topics 中考虑。
