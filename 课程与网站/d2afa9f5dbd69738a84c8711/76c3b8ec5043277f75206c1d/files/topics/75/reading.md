# Anonymous classes properties

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Nested classes

###### Anonymous classes properties

            - 正如你所记得的，在 Java 的世界里有 **[anonymous classes](https://hyperskill.org/learn/step/3564)**。它们没有 name identifiers，并且它们使你能够同时 declare 和 instantiate 一个 class。但你没有以为整个理论在第一个主题里就讲完了吧？
               所以，今天是特别的一天——你最终会学到关于 anonymous classes 的所有细节！

            - 如何 create？

              - create 一个 anonymous class 最流行的方式是 implement 一个 interface，而你已经见过它了。所以，现在让我们尝试一些新的东西——让我们 create 一个继承自另一个 class 的 anonymous class。

              - 想象一个人：他们有一个 brain，里面有许多许多 thoughts。每隔几秒他们就会 produce 一个新的 thought。而我们想用 Java 语言来描述它。那么，我们会怎么做呢？

              - 
                ~~~
                abstract class HumanThought {
                    public void print() {
                        System.out.println("This is a very important thought.");
                    }
                }
                ~~~
                

              - 这是我们的 superclass `HumanThought`，它有一个用于打印标准 thought 的 method。而现在 anonymous classes 会帮助我们。通过继承自 `HumanThought`，我们可以拥有任意多不同的 thoughts——而这一切都不需要新的 `.java` 文件。

              - 所有新的 thoughts 都会是我们 superclass 的 children，并且会有它们自己的 method print：

              - 
                ~~~
                class Human {
                
                    public void takeMilkshake() {
                
                        // creation of anonymous class by inheriting from class HumanThought
                        HumanThought thought = new HumanThought() {
                            public void print() {
                                System.out.println("What to take? Chocolate or strawberry milkshake..");
                            }
                        };
                        thought.print();
                    }
                }
                ~~~
                

              - 而如果我们想 create 一个真正的人并 invoke method `takeMilkshake`——输出会是什么？

              - 
                ~~~
                public class Main {
                
                    public static void main(String[] args) {
                
                        Human human = new Human();
                        human.takeMilkshake();
                    }
                }
                ~~~
                

              - 当然，你想到的是正确的 thought：

              - 
                ~~~
                What to take? Chocolate or strawberry milkshake..
                ~~~
                

              - 你有没有注意到 class `HumanThought` 是 abstract？是的，它是——不要忘记，我们可以通过继承 **concrete** 和 **abstract** 两种 classes 来 create 一个 anonymous class。

              - 但要成为编程大师，你应该熟悉 create anonymous classes 的另一种情况：当我们 create 一个 anonymous class 并将它作为 argument 传入一个 constructor。

              - 那么，在下面的例子中发生了什么？首先，`Thread` 是一个标准的 Java class。而如果你们彼此还不认识，别害怕——丰硕的合作在等着你。而 `Runnable` 是一个描述某种 action 的 interface——任何你想要的 action。在我们的例子中，`Runnable` 有一个只打印一个短语的 action。

              - `Thread` 有几个 constructors，这是正常情况，而它的其中一个 constructor 接受一个 implement interface `Runnable` 的 anonymous class 作为 argument。

              - 结果，这个 anonymous class 被作为 constructor 的 argument 传入：

              - 
                ~~~
                class MyExample {
                    public static void main(String[] args) {
                
                        //Anonymous class is created as a constructor argument
                        Thread t = new Thread(new Runnable() {
                            public void run() {
                                System.out.println("Run, Forrest, run!");
                            }
                        });
                    }
                }
                ~~~
                

            - 通过例子学习 callbacks

              - 另外，通常，在 create 一个 anonymous class 的 instance 之后，我们会将它作为 argument 传给某个 method。在这种情况下，这个 anonymous class 被称为 **callback**。一个 callback 是一段可执行代码，它被传给另一段代码，后者在方便的时候执行它（执行一次 call back）。那么，我们能把之前的例子称为 callback 吗？是的，我们可以——因为 constructor 是一个特殊的 method。

              - 让我们考虑一个例子。有一种特殊的 calculator，它只能 divide numbers。这个 calculator 接受一个 callback 作为它的 argument，并执行这个 callback，传入 calculation 的结果或一条 error message。

              - `Callback` interface 有两个 [abstract methods](https://hyperskill.org/learn/step/3564)：

              - 
                ~~~
                interface Callback {
                
                    /**
                     * Takes a result and processes it
                     */
                    void calculated(int result);
                
                    /**
                     * Takes an error message
                     */
                    void failed(String errorMsg);
                }
                ~~~
                

              - class `Divider` 只有一个 [static method](https://hyperskill.org/learn/step/3564)（只是一个例子，所演示的技术适用于任何 methods）：

              - 
                ~~~
                class Divider {
                
                    /**
                     * Divide a by b. It executes the specified callback to process results
                     */
                    public static void divide(int a, int b, Callback callback) {
                
                        if (b == 0) {
                            callback.failed("Division by zero!");
                            return;
                        }
                
                        callback.calculated(a / b);
                    }
                }
                ~~~
                

              - 当然，在这种情况下，你可以执行 division 并返回结果，而不需要任何 callbacks。不过一般来说，callbacks 可以在具有多个部分和层次的大型应用程序中帮助你（尤其是在 multithreaded programs 中）。

              - 用 callback 调用一个 method：

              - 
                ~~~
                public class CallbacksExample {
                
                    public static void main(String[] args) {
                        Scanner scanner = new Scanner(System.in);
                
                        int a = scanner.nextInt();
                        int b = scanner.nextInt();
                
                        Divider.divide(a, b, new Callback() { // passing callback as an argument
                
                            @Override
                            public void calculated(int result) {
                                String textToPrint = String.format("%d / %d is %d", a, b, result);
                                print(textToPrint);
                            }
                
                            @Override
                            public void failed(String errorMsg) {
                                print(errorMsg);
                            }
                        });
                    }
                
                    public static void print(String text) {
                        System.out.println(text);
                    }
                }
                ~~~
                

              - 如你所见，我们 instantiate 并 pass 这个 callback，而无需任何 `Callback` 类型的额外变量。这是处理 callbacks 时非常常见的做法，尤其是当它们很小时。

              - 这个 callback 从其上下文中 captures 这个 static method `print` 以及 local variables `a` 和 `b`。变量 `a` 和 `b` 在这里是 **[effectively final](https://hyperskill.org/learn/step/3564)** 。（也就是说，这些变量没有被改变，你不需要写关键字 `final`）。

              - 让我们运行这个程序。

              - Input 1：

              - 
                ~~~
                8 2
                ~~~
                

              - Output 1：

              - 
                ~~~
                8 / 2 is 4
                ~~~
                

              - Input 2：

              - 
                ~~~
                10 0
                ~~~
                

              - Output 2：

              - 
                ~~~
                Division by zero!
                ~~~
                

              - 因此，anonymous classes 连同 context capture mechanism 允许你在程序的各个部分之间 transfer logic。它们被用作大型应用程序中的 callbacks，以及在处理 external libraries 时。

            - 对 anonymous classes 的 restrictions

              - 而且，当然，anonymous classes 有一些 restrictions：

                - 它们不能有 static initializers 或 interface declarations

                - 它们不能有 [static members](https://hyperskill.org/learn/step/3564)，除了 constant variables（`final static` fields）

                - 它们不能有 constructors

              - 让我们考虑以下带有 anonymous class `SpeakingEntity` 的示例。没有 static initializers、static members 或 interface declarations——这没什么大不了的。但没有 constructor 呢？如何 initialize 我们的 fields？

              - 
                ~~~
                final String robotName = "Bug";
                final int robotAssemblyYear = 2112;
                
                SpeakingEntity robot = new SpeakingEntity() {
                
                    static final int MAGIC_CONSTANT = 10;
                
                    private String name;
                    private int assemblyYear;
                
                    { /* instance initialization block for setting fields */
                        name = robotName;
                        assemblyYear = robotAssemblyYear;
                    }
                
                    @Override
                    public void sayHello() {
                        System.out.println("1010001" + MAGIC_CONSTANT);
                    }
                
                    @Override
                    public void sayBye() {
                        System.out.println("0101110" + MAGIC_CONSTANT);
                    }
                };
                ~~~
                

              - 对于像这样的示例，你应该与经典理论交朋友！还记得 instance initializers 以及它们的用途吗？是的，instance initializer 允许我们 substitute 一个 constructor。每次创建该类的对象时它都会运行。因此，fields `name` 和 `assemblyYear` 将被 initialized，我们的 robot 将拥有名字 "Bug" 和出生年份！

            - Summary

              - 也许你想知道去哪里看看 anonymous classes 在"现实生活"中是如何使用的？那样的话，我们可能有一个建议。

              - Anonymous classes 在使用名为 **Swing** 的标准 Java 库编写 user interfaces 时被积极使用。使用 **Google Web Toolkit (GWT)** 开发 web user interface 时也是如此。很常见的情况是有很多 listeners 只为一个 button 使用一次，因此使用 anonymous classes 允许我们避免编写大量类以及在代码开发中产生无用的文件。
                 一些通过 **HTTP** protocol 工作的广泛使用的库也使用 anonymous classes。例如，[这个 HttpAsyncClient](https://hc.apache.org/httpcomponents-asyncclient-4.1.x/quickstart.html)。

              - 最后一点——anonymous classes 的 **advantages** 是什么？Anonymous classes 使你能够使代码更简洁并减少 `.java` 文件的数量。那 encapsulation 呢？是的，你想得对——每个 anonymous class 都有非常局部的 scope，它被定义在恰好需要它的地方，并且永远不能在其他任何地方使用。因此，它无疑增强了 encapsulation，并为你提供了一个爱上 Java 的绝佳理由！
