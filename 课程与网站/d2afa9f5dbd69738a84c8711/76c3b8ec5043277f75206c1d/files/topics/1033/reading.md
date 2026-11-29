# Calling methods

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Calling methods

        - 你可能记得，一个 method 是一个由 [statements](https://hyperskill.org/learn/step/10973) 组成的 sequence，可以通过它的 name 来 invoked 或 referred to。没什么特别的，对吧？但如果我们告诉你，你可以在程序中任何需要的时候、任何想要的地方，只需用一行代码 invoking 它就能使用它呢？希望我们现在已经引起了你的注意！

        - 开始之前，我们将 call 任意一个 method：

        - 
          ~~~
          getVolume(a, b, h);
          ~~~
          

        - 这里，`getVolume` 是 method 的 name，例如它 calculates 某个 geometric shape 的 volume，而变量 `a`、`b` 和 `h` 是它的 parameters。从技术上讲，method 的 parameter 是 method 内部使用的某个 value。name 与 method parameters 在 [parentheses](https://hyperskill.org/learn/step/10973) 中的组合，就是我们 call 或 invoke 这个 method 的方式。让我们更详细地关注它。

        - 什么是 calling 一个 method

          - 假设存在一个 method，它 calculates 一个 box 的 volume：

          - 
            ~~~
            static void calculateVolume(int length, int width, int height) {
                int volume = length * width * height;
                System.out.println(volume);
            }
            ~~~
            

          - 别担心，目前你不需要完全理解整个代码。那被称为 [method declaration](https://hyperskill.org/learn/step/10973)，将在后续主题中讨论。不过，为了更详细地理解，让我们来分解它：

            - 这个 method 被 called `calculateVolume`，当我们之后想要 **call** 它时，就会使用这个 name。

            - 括号中的部分是我们 [declare](https://hyperskill.org/learn/step/10973) 一些 [variables](https://hyperskill.org/learn/step/10973)，method 将在其代码中使用这些 variables，当我们 **call** 一个 method 时，我们为这些 variables 设置 values。在上面的例子中有三个：box 的 length、width 和 height。

            - 花括号内的代码是一个 statements 的 sequence，当我们 **call** 这个 method 时将被执行。在例子中，它只是 multiplies 作为 parameters 传入的三个 values 并 prints 结果。

          - 如果你想在程序中 call（或 invoke）一个 method，你应该写出它的 name 并在 parentheses 中传入它的 parameters 的 values。下面是做法：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    calculateVolume(3, 7, 2);
                }
            
                static void calculateVolume(int length, int width, int height) {
                    int volume = length * width * height;
                    System.out.println("The volume of a box is equal to " + volume);
                }
            }
            ~~~
            

          - 这里我们 call 一个 `calculateVolume` method，带有三个 parameters：**3**、**7** 和 **2。**这基本上意味着 `length`、`width` 和 `height` 这些 variables 分别被设置为这些 values。接下来，花括号内的代码被执行，calculating volume 并 printing 结果。因此，整个程序的 execution 产生以下 output：

          - 
            ~~~
            The volume of a box is equal to 42
            ~~~
            

          - 也就是说，call 一个 method 意味着指示程序执行该 method 内的一组特定代码。它涉及使用 method 的 name 并提供必要的 arguments。

        - 用不同的 parameters Invoking 一个 method

          - 由于我们 calling（或 invoking）的 method 取决于传入的 parameters，如果我们向它传入其他 values，程序的结果也会改变：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    calculateVolume(3, 7, 2); // The volume of a box is equal to 42
                    calculateVolume(14, 6, 8); // The volume of a box is equal to 672
                    calculateVolume(2, 2, 2); // The volume of a box is equal to 8
                }
            
                static void calculateVolume(int length, int width, int height) {
                    int volume = length * width * height;
                    System.out.println("The volume of a box is equal to " + volume);
                }
            }
            ~~~
            

          - 然而，当 calling 一个 method 时，你应始终提供该 method 所期望的正确数量和类型的 arguments。也就是说，以下 calls 将产生 compile error：

            - `calculateVolume(1, 2);`

            - `calculateVolume("Hello", true, 6);`

          - 假设有另一个 method，它 takes 一个 student 的 name 和 average score 作为 parameters 并 prints 它们：

          - 
            ~~~
            static void printStudent(String name, double averageScore) {
                System.out.println("Name: " + name);
                System.out.println("Average score: " + averageScore);
            }
            ~~~
            

          - 在这种情况下，这个 method 期望我们传入两个不同类型的 values。因此，这个 method 的正确用法示例将是：

          - 
            ~~~
            printStudent("John", 3.14); 
            // Name: John
            // Average score: 3.14
            ~~~
            

          - 并非所有 methods 都期望任何 parameters；有些被设计为在没有任何提供数据的情况下 operate。当 invoking 这样的 methods 时，你不需要提供任何 arguments，只需像下面这样让 parentheses 为空：`doSomething()`。

        - 不同的方式

          - 有些 methods 以略有不同的方式被 called。让我们看看其中一些。

          - 要从它所属的 class 外部 call 一个 method，你需要指明一个 class 作为 prefix。检查这些 methods：

          - 
            ~~~
            Math.round(79.378); // method with Math class name
            Character.isLetter('a'); // method with Character class name
            ~~~
            

          - 让我们通过 invoking 一个 method 来尝试执行一个小任务：

          - 
            ~~~
            double weight = 63.85;
            weight = Math.round(weight); // now weight equals 64.0
            ~~~
            

          - 对特定 instances 进行操作的 methods 被称为 [instance methods](https://hyperskill.org/learn/step/10973)。像这样的 methods 需要一个 object 才能被 invoked。看一看：

          - 
            ~~~
            String s = "HellO, WoRlD!";
            s = s.toLowerCase(); // hello, world!
            ~~~
            

          - 在我们 called `toLowerCase()` method 之前，我们创建了一个 `String` type 的 object，名为 `s`，因为所讨论的 method 处理 strings。现在我们可以为这个特定的 instance*，*call 这个 method，这会导致将我们 string 中的所有 letters decapitalizing。

          - 如你所见，这个 method 需要先创建一个 instance 才能被 called，这就是为什么它被称为 **instance method**。我们稍后会讨论这种 type 的 method。

        - Built-in methods

          - 为什么你需要重写已经写好的 algorithms？当然，我们不是在谈论像 educational tasks 这样的某些特殊情况。不过，使用始终对用户可用的 pre-defined methods 更高效。这就是为什么 Java 中有两种 types 的 methods：**built-in** 和 **user-defined** methods。

          - [Built-in methods](https://hyperskill.org/learn/step/10973) 属于 Standard Java library。现在有很多 built-in methods 可以 convert 或 compare values、round doubles、find 最大值或最小值，并执行许多有用的 operations。我们已经处理过 `round()` 和 `isLetter()` methods，但 built-in methods 的数量巨大且不断增长。你可以在 Oracle documentation 中找到你需要的 method。例如，查看指向 [Math library](https://docs.oracle.com/javase/8/docs/api/java/lang/Math.html) 的链接。

          - 与 built-in methods 相比，user-defined methods 是由 programmer 创建的。为特定目的创建定制的 subprogram 是一种常见做法。稍后，我们将学习为什么使用 user-defined methods 是一种好做法，以及如何实际创建它们。

        - Conclusion

          - 一般来说，method 是追求整洁且可复用 code style 的 programmer 的必要工具。借助 methods，你可以执行你需要的任何特定 task。它们使 program 看起来更具可读性，而且你不需要一遍又一遍地重复 routine code lines。有些 tasks 被包装在特殊的 built-in methods 中，这些 methods 是 standard Java library 的一部分。此外，还有由 programmer 创建的 user-defined methods。我们将在其他 topics 中讨论这些 methods。
