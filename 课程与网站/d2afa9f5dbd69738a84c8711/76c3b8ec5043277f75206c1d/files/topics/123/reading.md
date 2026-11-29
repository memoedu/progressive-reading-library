# Abstract class vs interface

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Interfaces and abstract classes

###### Abstract class vs interface

            - abstract classes 与 interfaces 之间的 Differences

              - **[Abstract classes](https://hyperskill.org/learn/step/3563)** 和 **interfaces** 都是实现 abstraction 的工具，它们允许我们声明 [abstract methods](https://hyperskill.org/learn/step/3563)。我们不能直接创建 abstract classes 和 interfaces 的 instances，只能通过继承它们的 classes 来做到这一点。

              - 自 Java 8 起，一个 interface 可以拥有包含实现的 default 和 [static methods](https://hyperskill.org/learn/step/3563)。这使得 interface 更加类似于一个 abstract class。所以，重要的问题是：interfaces 和 abstract classes 之间的 difference 是什么？

              - 下面你可以看到这两个概念之间一些重要 differences 的列表。

                - 一个 **abstract class** 可以拥有 *abstract* 和 *non-abstract* 的 [instance methods](https://hyperskill.org/learn/step/3563)，而一个 **interface** 只能拥有 *abstract* 或 *default* 的 instance methods；

                - 一个 **abstract class** 可以 extend 另一个 abstract 或 regular class，而一个 **interface** 只能 extend 另一个 interface；

                - 一个 **abstract class** 只能 extend 一个 class，而一个 **interface** 可以 extend 任意数量的 interfaces；

                - 一个 **abstract class** 可以拥有 *final*、*non-final*、*static*、*non-static* 的 *variables*（regular fields），而一个 interface 只能拥有 *static* *[final variables](https://hyperskill.org/learn/step/3563)*；

                - 一个 **abstract class** 可以提供某个 interface 的 implementation，而一个 **interface** 不能提供某个 abstract class 的 implementation；

                - 一个 **abstract class** 可以拥有一个 constructor，而一个 **interface** 不能；

                - 在一个 **abstract class** 中，关键字 `abstract` 是声明一个方法为 *abstract* 所必需的，而在一个 **interface** 中这个关键字是可选的。

              - 记住，一个 class **extends** 另一个 class，一个 class **implements** 一个 interface，但一个 interface **extends** 另一个 interface。

              - 所提供的 differences 列表绝非完整。**Abstract classes** 和 **interfaces** 还有许多其他 differences，但主要的 difference 是它们的 purpose。

              - 通常，interfaces 用于将一个 component（class）的 interface 与其 implementation 解耦，而 abstract classes 常被用作带有 common fields 的 base classes，由 subclasses 来 extend。下图展示了最后这一陈述。

              - ![](../../media/b41cedc677b1c4b9e4dba3a2bd4975d2e1595a88943a8db32efbd56f25a056c1.png)

              - **abstract classes 和 interfaces 的典型用法**

            - 将 abstract classes 和 interfaces 一起使用

              - 有时 interfaces 和 abstract classes 会被一起使用，以使 class hierarchy 更加灵活。在这种情况下，一个 abstract class 包含 common members 并 implements 一个或多个 interfaces，而 [concrete classes](https://hyperskill.org/learn/step/3563) extend 这个 abstract class，并可能 implements 其他 interfaces。

              - 请看下面这个简单的例子。

              - 
                ~~~
                interface ManagedDevice {
                
                    void on();
                
                    void off();
                }
                
                abstract class AbstractDevice implements ManagedDevice {
                
                    protected String serialNumber;
                    protected boolean on;
                    
                    public AbstractDevice(String serialNumber) {
                        this.serialNumber = serialNumber;
                    }
                
                    protected void setOn(boolean on) {
                        this.on = on;
                    }
                }
                
                class Kettle extends AbstractDevice {
                
                    protected double volume;
                
                    public Kettle(String serialNumber, double volume) {
                        super(serialNumber);
                        this.volume = volume;
                    }
                
                    @Override
                    public void on() {
                        // do complex logic to activate all electronic components
                        setOn(true);
                    }
                
                    @Override
                    public void off() {
                        // do complex logic to stop all electronic components
                        setOn(false);
                    }
                }
                
                ~~~
                

              - 同时使用这两个概念（interfaces 和 abstract classes）会使你的代码更加灵活。在设计你的 class hierarchies 时，请使用合适的 abstractions 或它们的组合。

              - 作为一个例子，你可以在标准 Java class library 中看到 class hierarchies。其中一个例子就是 collections hierarchy。它结合了 abstract classes 和 interfaces，使这个 hierarchy 更易于维护，并在你的代码中更灵活地使用。
