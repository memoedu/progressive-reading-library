# Fundamentals of interfaces in Java

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Interfaces and abstract classes

###### Fundamentals of interfaces in Java

            - 在之前的主题中，我们学习了 interfaces 的 usage 以及一个 class 如何 implement 一个 interface 及其中的 methods。我们几乎没有提到 access modifications 和不同的 method types。现在让我们谈谈它们的 rules 以及它们揭示的可能性。

            - Multiple inheritance

              - 但如果我们想让一个 class 从多个 interfaces inherit 呢。这个 use case 很简单：class amphibians 的 animals 既能生活在水中也能生活在陆地上，所以它们都必须具有来自这些种类的某些 characteristics。这被称为 [**multiple inheritance**](https://hyperskill.org/learn/step/43830)。

              - 
                ~~~
                interface Fish { }
                interface Terrestrial { }
                    
                class Amphibian implements Fish, Terrestrial { }
                ~~~
                

              - 或者如果我们事先知道我们将需要从一个具有 multiple inheritance 的 class 创建多个 classes，我们可以创建一个新的 interface，它将使用关键字 `extends` extend 一个或多个其他 interfaces：

              - 
                ~~~
                interface Fish { }
                interface Terrestrial { }
                
                interface Amphibian extends Fish, Terrestrial { }
                ~~~
                

              - 如果你需要组合一些 properties，一个 class 也可以 extend 另一个 class 并 implement 多个 interfaces，像这样：

              - 
                ~~~
                class A { }
                
                interface B { }
                interface C { }
                    
                class D extends A implements B, C { }
                ~~~
                

              - interfaces 的 multiple inheritances 也经常用于 Java standard class library 中。例如，class String 同时 implements 三个 interfaces：

              - 
                ~~~
                public final class String 
                    implements java.io.Serializable, Comparable<String>, CharSequence {
                // ...
                }
                ~~~
                

              - 现在让我们讨论 method types。有三种：**abstract**、**default** 和 **static。**

            - Abstract methods

              - 所以默认情况下，如果我们不提供一个带有 body 的 method，它将是 **abstract**。这意味着它只能有一个 [declaration](https://hyperskill.org/learn/step/43830)，而不是一个 definition。不过它们必须在 implementing classes 中稍后 define。这里是一个简单的 interface 示例，带有一个 [abstract method](https://hyperskill.org/learn/step/43830) breathe：

              - 
                ~~~
                interface Fish {
                    abstract void breathe();
                }
                ~~~
                

              - 你可以省略 abstract 关键字。

            - Default methods

              - [Default methods](https://hyperskill.org/learn/step/43830) 使用 `default` modifier 定义，意味着这些 methods 可以从 implementing 该 interface 的 classes 中 accessible：

              - 
                ~~~
                interface Fish {
                    default void breathe(){
                        System.out.println("A breath was taken!");
                    }
                }
                ~~~
                

            - Static methods

              - 除了 default methods 之外，你还可以通过 `static` 关键字在 interface 中 declare 并 implement 一个 **static** method。
                这些 methods 你可以通过直接从 interface 中 invoke 它来使用：

              - 
                ~~~
                interface Car {
                    static double convertToMilesPerHour(double kmh) {
                        return 0.62 * kmh;
                    }
                }
                
                Car.convertToMilesPerHour(4.5);
                ~~~
                

              - [static methods](https://hyperskill.org/learn/step/43830) 的主要目的是定义对所有 implementing 该 interface 的 classes 都通用的 utility functionality。它们有助于避免 code duplication 并创建额外的 utility classes。例如 `System.out.println` 也是一个 static method。

            - Marker interfaces

              - 在某些情况下，一个 interface 完全没有 members。这样的 interfaces 被称为 **marker** 或 **tagged interfaces**。例如，一个众所周知的 interface `Serializable` 就是一个 [marker interface](https://hyperskill.org/learn/step/43830)：

              - 
                ~~~
                public interface Serializable { 
                }
                
                ~~~
                

              - marker interfaces 的其他例子有 `Cloneable`、`Remote` 等。它们用于向 JVM 提供 essential information。

            - Functional interfaces

              - 在上面所有其余的 interfaces 中，我们暗示了 methods implementation。

              - 那些只有一个 **abstract** method 以及任意数量 **static**、**default,** 和 **public** 的 interfaces 被称为 **functional** ，否则我们把具有多个 abstract methods 的 interfaces 称为 normal。

              - 还有一个 annotation *@FunctionalInterface* ，它确保这个 interface 只有一个 abstract method，尽管使用那个 annotation 不是 mandatory。为了 lambda functions 正常工作，需要遵守这个 restriction。

              - 
                ~~~
                interface Fish {
                    void breathe();
                }
                ~~~
                

              - 来自 default library 的一个典型 [functional interface](https://hyperskill.org/learn/step/43830) example 是 **ActionListener** ，它只包含 actionPerformed() method。

            - Access modifiers

              - 在上一部分，我们简要地使用了带有 interface methods 的 [**access modifiers**](https://hyperskill.org/learn/step/43830)。让我们讨论一个 method 在 interface 中能拥有的所有可能的 modifiers。

              - 在最新的 Java versions 中，我们可以定义：

                - **public**——一个我们可以从任何 class 或 package 使用的 method；

                - **private**——一个我们只能从<u>同一个</u> interface 访问的 method。我们也可以把它与 static 一起使用。

              - 注意，所有 methods 默认都是 public。

              - 现在，让我们在这个 example 中总结 interface contents 的所有选项：

              - 一个 interface 不能包含 constructors、non-public abstract methods，或除 `public static final`（**constants**）以外的任何 fields。以下是我们如何声明一个包含所有可能 members 的 interface：

              - 
                ~~~
                interface Interface {
                        
                    int INT_CONSTANT = 0; // it's a constant, the same as public static final int INT_CONSTANT = 0
                        
                    void instanceMethod();  // An abstract method 
                        
                    static void staticMethod() {
                        System.out.println("Interface: static method");
                    }
                
                    private static void staticPrivateMethod() {
                        System.out.println("Interface: private static method");
                    }
                        
                    default void defaultMethod() {
                        System.out.println("Interface: default method. It can be overridden");
                    }
                
                    private void privateMethod() {
                        System.out.println("Interface: private methods in interfaces are acceptable but should have a body");
                    }
                }
                ~~~
                

            - Conclusion

              - 在本主题中，我们学习了 class 实现多个 interfaces 以及 interface 扩展多个 interfaces 的方式。了解了 interface 中所有类型的 methods 以及它们的 access modifications，这样我们就可以 predefined overriding strategies 并限制对某些 methods 的访问。
