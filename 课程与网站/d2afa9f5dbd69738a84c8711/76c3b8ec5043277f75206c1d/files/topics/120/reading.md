# Multiple constructors

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Multiple constructors

            - 有时我们需要在创建对象时 initialize 它的所有 fields，但在某些情况下，只 initialize 一个或几个 fields 可能更合适。幸运的是，为此，一个 class 可以有多个 constructors，它们以不同方式为 fields assign values。在本主题中，你将学习如何使用 multiple constructors，并定义它们彼此交互的方式。

            - Constructor overloading

              - 你可以定义任意多个 constructors。每个 constructor 都应有一个与 class name 匹配的 name，但 parameters 应不同。当一个 class 包含多个 constructors 时，这种情况称为 **[constructor overloading](https://hyperskill.org/learn/step/3538)**。

              - 下面是一个例子：

              - 
                ~~~
                public class Robot {
                    String name;
                    String model;
                
                    public Robot() {
                        this.name = "Anonymous";
                        this.model = "Unknown";
                    }
                
                    public Robot(String name, String model) {
                        this.name = name;
                        this.model = model;
                    }
                }
                ~~~
                

              - class `Robot` 有两个 constructors：

                - `Robot()` 是一个 no-argument constructor，它用 [default values](https://hyperskill.org/learn/step/3538) 来 initialize fields；

                - `Robot(String name, String model)` 接受两个 parameters，并将它们 assign 到对应的 fields。

              - 要创建 class `Robot` 的一个 instance，我们可以使用这两个 constructors 中的任意一个：

              - 
                ~~~
                Robot anonymous = new Robot(); // name is "Anonymous", model is "Unknown"
                Robot andrew = new Robot("Andrew", "NDR-114"); // name is "Andrew", model is "NDR-114"
                ~~~
                

              - 请记住，你不能定义两个具有相同 number、types 和 order of parameters 的 constructors！

            - 从其他 constructors 中 Invoking constructors

              - 我们也可以从一个 constructor 中 invoke 另一个 constructor。它允许你用一个 constructor initialize 对象的一部分，用另一个 constructor initialize 另一部分。

              - 在另一个 constructor 内部调用一个 constructor 是通过 `this` 完成的。例如：

              - 
                ~~~
                this(); // calls a no-argument constructor
                
                ~~~
                

              - 如果你调用一个带有 parameters 的 constructor，你可以传入一些 arguments：

              - 
                ~~~
                this("arg1", "arg2"); // calls a constructor with two string arguments
                ~~~
                

              - 记住，用于 invoking 一个 constructor 的 statement 应当是 caller constructor 的 body 中的第一条 statement。

              - 下面是 class `Robot` 的一个扩展示例：

              - 
                ~~~
                public class Robot {
                    String name;
                    String model;
                    int lifetime;
                
                    public Robot() {
                        this.name = "Anonymous";
                        this.model = "Unknown";
                    }
                
                    public Robot(String name, String model) {
                        this(name, model, 20);
                    }
                
                    public Robot(String name, String model, int lifetime) {
                        this.name = name;
                        this.model = model;
                        this.lifetime = lifetime;
                    }
                }
                ~~~
                

              - 现在，这个 class 有三个 constructors：

                - `Robot()` 是一个 no-argument constructor；

                - `Robot(String name, String model)` 是一个 two-argument constructor，它 invokes 另一个 constructor；

                - `Robot(String name, String model, int lifetime)` 是一个 three-argument constructor，它 fills 所有 fields。

              - 第二个 constructor invokes 第三个，并向它传入 `name`、`model` 和 `lifetime = 20`。第三个 constructor 则 initialize 所创建对象的所有 fields。

              - 让我们给第三个 constructor 添加一个 output，然后看看结果：

              - 
                ~~~
                public Robot(String name, String model, int lifetime) {
                    this.name = name;
                    this.model = model;
                    this.lifetime = lifetime;
                    System.out.println("The third constructor is invoked");
                }
                ~~~
                

              - 现在让我们使用 two-argument constructor 创建一个 instance。

              - 
                ~~~
                Robot andrew = new Robot("Andrew", "NDR-114");
                ~~~
                

              - 这个 program outputs：

              - 
                ~~~
                The third constructor is invoked
                ~~~
                

            - Conclusion

              - 在这个 topic 中，我们已经涵盖了 constructor overloading —— 为这个 class 创建多个 constructors。Constructor overloading 允许我们根据具体情况以不同的方式创建这个 class 的一个 object。

              - 我们也可以在其他 constructors 内部 invoke constructors。总而言之，Java 为编写 constructors 以及定义它们之间的 interactions 提供了许多有用的 features。
