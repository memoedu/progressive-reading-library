# Command-line arguments

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Command-line arguments

        - 正如你已经知道的，`main` method 是每个 Java program 的 entry point。

        - 
          ~~~
          public static void main(String[] args) {}
          ~~~
          

        - 由于它作为 usual method 工作，它可以通过 `String[] args` 部分接收一些 parameters。但因为它是一个程序的 [main method](https://hyperskill.org/learn/step/3566)，你可以把它们看作整个程序的 arguments，也就是所谓的 **[command-line arguments](https://hyperskill.org/learn/step/3566)**。 

        - 所以，这里我们将更仔细地看看这些 arguments 是如何被使用的。

        - 不同数量的 parameters + passing 示例

          - 向程序提供 command-line args 有不同的方式。例如，你可以用你的 IDE tools 定义它们，或者手动把它们写为 program run command parameters：

          - 
            ~~~
            java Main myArg
            
            ~~~
            

          - 我们可以传递不同数量的 parameters，用 space 分隔它们，并在 `main(...)` 中以 array members 的形式得到这些 values：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    System.out.println(args[0]);
                    System.out.println(args[1]);
                }
            }
            
            ~~~
            

          - 现在，如果我们从 `Main` class 所在的目录用 

          - 
            ~~~
            javac Main.java 
            ~~~
            

          - 编译它，然后用两个 arguments 调用它，我们就会得到预期的 output：

          - 
            ~~~
            java Main myFirstArg mySecondArg
            myFirstArg
            mySecondArg
            ~~~
            

          -  如果我们想传递一个由多个用 blank space 分隔的 "words" 组成的 argument，我们必须把这样的 argument 放在 double quotes 中：

          - 
            ~~~
            java Main myFirstArg "multiple word arg"
            myFirstArg
            multiple word arg
            ~~~
            

          - 我们不必传递任何 arguments，但程序在尝试获取一个未提供的 argument 时会 fail：

          - 
            ~~~
            java Main
            Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: 0
                    at Main.main(Main.java:5)
            ~~~
            

        - Argument types

          - command-line arguments 总是以 `Strings` 的 array 形式提供。你仍然可以传递 number values，但它们会被接受为 `Strings`。Casting 为 number 或你期望的任何 type 应该在程序中手动完成：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    int i = Integer.parseInt(args[0]);
                    System.out.println("Provided number : " + i);
                }
            }
            ~~~
            

          -  我们在这里使用 standard output tools 来简化示例。这不是真实应用程序中 logging/showing error information 的常见方式。

          - 现在我们需要用 `javac` 重新编译这个 class。

          - 然后，如果我们用一个正确的 integer value 测试它，它看起来像：

          - 
            ~~~
            java Main 5
            Provided number : 5
            
            ~~~
            

        - 带 arguments 还是不带？

          - 如果有两个不同的 `main` methods：一个带 args，一个不带 args，会发生什么？ 

          - 
            ~~~
            public class Main {
                
                public static void main(String[] args) {
                    System.out.println("Method with arguments called!");
                    System.out.println(args[0]);
                }
            
                public static void main() {
                    System.out.println("No arguments method called!");
                }
                
            }
            ~~~
            

          - 如果你重新编译并尝试用空的 arguments list 调用程序，然后用任意 argument 调用，第一次和第二次都会调用第一个 method。

          - 这意味着，在 Java 中 `main` method 总是必须接受 arguments，但你不必总是提供它们。

          - 所以，如果你的程序不需要任何 arguments，它的 `main` method 仍然必须把 `String[] args` 作为 parameter。Java programmers 也不允许改变 `args` array 的 type：它必须是 `String[]`。

        - Summary

          - 现在你对 Java 中的 command-line arguments 了解更多了。你可以将它们作为 `Strings` 传递给程序，并在 `main` method 中处理它们，使你的 application 更加 flexible 和 configurable。

          - 是时候通过一些任务来复习你所学的内容了！
