# Overloading

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Overloading

        - **Method overloading** 是一个 programming concept，它允许你设计众多 methods，这些 methods 共享同一个 name 但具有不同的 arguments。当一个 method 被调用时，语言根据所给 arguments 的 number、types 和 order 来决定运行哪个版本的 method。借助 method overloading，你可以声明同一个 name 的不同版本的 method，从而创建更简洁、更易理解的 code，同时仍能处理各种 inputs。

        - Overloading 允许你改变一个 method 的 signature：parameters 的 number、它们的 type，或两者。如果 methods 具有相同的 name，但 parameters 的 number 或 type 不同，那么它们就是 **overloaded**。这意味着你可以通过传递不同的 arguments 来以同一个 name 调用不同的 methods。

        - 什么是 method signature？

          - 一个 [method signature](https://hyperskill.org/learn/step/3525) 是一个 method 的唯一标识符，它由该 method 的 name 和它的 argument types 组成。它指定了一个 method 作为 arguments 所期望的 parameters 的 number、type 和 order，以确定它的 input。

          - 
            ~~~
            public int sum(int a, int b)
            
            ~~~
            

          - 这里，method name 是 "sum"，它接受两个名为 "a" 和 "b" 的 integer parameters。这个 signature 表明 "sum" function 接受两个 integer inputs。Method signatures 用于区分具有相同 name 但接受不同种类或数量 parameters 的 methods，并因此可能被 overloaded。当一个 method 被调用时，[compiler](https://hyperskill.org/learn/step/3525) 将它的 signature 与 method specification 的 method signature 进行比较，以识别哪个 method 被调用。

        - 如何 overload methods

          - 作为例子，让我们考虑来自标准 class `Math` 的一些 overloaded methods：

          - 
            ~~~
            public static int abs(int a) { return (a < 0) ? -a : a; }
            
            public static float abs(float a) { return (a <= 0.0F) ? 0.0F - a : a; }
            ~~~
            

          - 由于这些 methods 中一个具有 integer parameter，另一个具有 float parameter，但它们具有相同的 name，所以它们使用了 method overloading。

          - 不可能声明多个具有相同 signature（method name 以及 parameters 的 number、types 和 order）的 methods。下面的 code snippet 会导致 compilation error `abs(int) is already defined`。尽管这些 methods 具有不同的 return types，它们的 signatures 却是相同的：

          - 
            ~~~
            public static int abs(int a) { return (a < 0) ? -a : a; } // abs(int) is already defined
            
            public static float abs(int a) { return (a < 0.0F) ? 0.0F - a : a; } // abs(int) is already defined
            ~~~
            

          - 这里有四个用于打印不同 values 的 methods `print`。

          - 
            ~~~
            public static void print(String stringToPrint) {
                System.out.println(stringToPrint);
            }
            
            public static void print(String stringToPrint, int times) {
                for (int i = 0; i < times; i++) {
                    System.out.println(stringToPrint);
                }
            }
            
            public static void print(int times, String stringToPrint) {
                for (int i = 0; i < times; i++) {
                    System.out.println(stringToPrint);
                }
            }
            
            public static void print(int val) {
                System.out.println(val);
            }
            ~~~
            

          - 第一个 method 打印一个 input string，第二个和第三个打印一个 input string 给定次数，最后一个打印一个 integer value。这些 methods 是 overloaded。

          - 让我们调用这些 methods：

          - 
            ~~~
            print("some string");
            print("another string", 2);
            print(2, "another string again");
            print(5);
            ~~~
            

          - 如你所见，可以通过同一个 name 传递合适的 arguments 来调用这些 methods 中的任意一个。该 code 输出：

          - 
            ~~~
            some string
            another string
            another string
            another string again
            another string again
            5
            ~~~
            

          - 注意，在 methods 具有相同 types of parameters 的情况下，改变这些 parameters 的 order 是 overloading 的一种有效情形，正如你在上面例子的第二个和第三个 methods 中所见。

          - overloading mechanism 允许我们不必为执行类似 operations 的 methods 编写不同的 names。

        - Overloading 与 casting

          - 为了理解 overloading 如何处理**[type casting](https://hyperskill.org/learn/step/3525)**，让我们考虑一个 overloaded methods 的例子，这些 methods 仅在单个 argument 的 type 上不同，并看看它们各自何时会被调用以及为什么。

          - 
            ~~~
            public class OverloadingExample {
            
                public static void print(short a) {
                    System.out.println("short arg: " + a);
                }
            
                public static void print(int a) {
                    System.out.println("int arg: " + a);
                }
            
                public static void print(long a) {
                    System.out.println("long arg: " + a);
                }
            
                public static void print(double a) {
                    System.out.println("double arg: " + a);
                }
            
                public static void main(String[] args) {
                    print(100);
                }
            }
            ~~~
            

          - 现在，如果我们调用 `print(100)`，程序输出：

          - 
            ~~~
            int arg: 100
            ~~~
            

          - 我们在这里看到的是，100 被当作 `int` 处理，并且相应的 method 被调用。

          - 在 method parameter type 与所传递 argument 的 type 不完全相同的情况下，compiler 会按照 [implicit casting](https://hyperskill.org/learn/step/3525) 的顺序选择具有最接近 argument type 的 method。

          - 由于所有 integer literals 默认都被当作 `int`，所以 `int` 将是 starting point。然后最接近的那个将是 `long`。

          - 让我们 remove 或 comment out 方法 `public static void print(int a)`，然后重新 compile 并再次 run 这个 program。结果如预期：

          - 
            ~~~
            long arg: 100
            ~~~
            

          - 好，现在我们也 remove `public static void print(long a)`。由于我们没有带 `float` argument 的方法，按 implicit type casting 顺序的下一个 type 将是 `double`。重新 compile 后，这个 program 输出：

          - 
            ~~~
            double arg: 100.0
            ~~~
            

          - 如果我们 remove 方法 `public static void print(double a)`，剩下的唯一方法就是带 `short` type of argument 的那个。如果我们像之前那样只 call `print(100)`，这个 program 将无法 compile。

          - 原因如下：当我们向这个方法 pass 某个 value 时，compiler 不会 [evaluate](https://hyperskill.org/learn/step/3525) 它。已知的只是它是一个 [integer literal](https://hyperskill.org/learn/step/3525)，所以它具有 integer type。

          - 在我们的情况下，100 默认被当作一个 `int`，而 JVM 不知道所 pass 的 value 是否能安全地 cast 到 `short`。所以，pass `short` argument 的唯一方式是显式地 cast 这个 value：

          - 
            ~~~
             public class OverloadingExample {
            
                public static void print(short a) {
                    System.out.println("short arg: " + a);
                }
            
                public static void main(String[] args) {
                    print((short) 100);  // explicit casting 
                }
            }
            ~~~
            

        - Conclusion

          - Method overloading 是 [object-oriented](https://hyperskill.org/learn/step/3525) programming 中的一个 essential concept，它使代码更简洁、更易读和 maintain，并使其可 reuse。通过理解 method signature 以及 compiler 在将 method calls 与 method definitions 匹配时的行为，开发者可以利用 method overloading 的灵活性，创建更通用、更可 reuse 的代码。
