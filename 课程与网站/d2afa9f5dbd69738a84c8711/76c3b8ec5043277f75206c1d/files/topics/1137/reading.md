# Anonymous class

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Nested classes

###### Anonymous class

            - 有时开发者需要使用一个小的 class，它只 **once** overrides 另一个 class 或 interface 的一些 methods。在这种情况下，[declaring](https://hyperskill.org/learn/step/11896) 一个新的 class 可能是多余的。幸运的是，Java 提供了一种机制，可以在单个 [statement](https://hyperskill.org/learn/step/11896) 中创建一个 class，而无需 declare 一个新的 named class。这样的 classes 被称为 **anonymous**，因为它们没有像 `String` 或 `MyClass` 这样的 name identifiers（但它们确实有一个 internal name）。

            - 什么是 anonymous class？

              - [Anonymous classes](https://hyperskill.org/learn/step/11896) 使你能够同时 declare 和 [instantiate](https://hyperskill.org/learn/step/11896) 一个 class。

              - 一个 anonymous class 总是 implements 一个 interface 或 extends 另一个 class（concrete 或 abstract）。以下是创建 anonymous class 的常见 syntax：

              - 
                ~~~
                new SuperClassOrInterfaceName() {
                
                    // fields
                
                    // overridden methods
                };
                ~~~
                

              - 一个 anonymous class 的 [syntax](https://hyperskill.org/learn/step/11896) 是一个 [expression](https://hyperskill.org/learn/step/11896)。它类似于一个 constructor call，不同之处在于有一个包含在 code block 中的 class definition。

              - An anonymous class must override all abstract methods of the superclass. That is, all interface methods must be overridden except default methods. If an anonymous class extends a class that has no abstract methods, it doesn't have to override anything.

            - 编写 anonymous classes

              - 假设我们有以下带有两个 methods 的 interface：

              - 
                ~~~
                interface SpeakingEntity {
                
                    void sayHello();
                
                    void sayBye();
                }
                ~~~
                

              - 以下是一个表示说英语的人的 anonymous class：

              - 
                ~~~
                SpeakingEntity englishSpeakingPerson = new SpeakingEntity() {
                            
                    @Override
                    public void sayHello() {
                        System.out.println("Hello!");
                    }
                
                    @Override
                    public void sayBye() {
                        System.out.println("Bye!");
                    }
                };
                ~~~
                

              - 这个 anonymous class 同时被 declare 和 instantiate——作为一个 expression。它 overrides 这个 interface 的两个 methods。

              - 我们将 **anonymous class** 的一个 instance 赋给 interface 类型的 variable。现在，我们可以 invoke 被 overridden 的 methods：

              - 
                ~~~
                englishSpeakingPerson.sayHello();
                englishSpeakingPerson.sayBye();
                ~~~
                

              - 当然，结果是

              - 
                ~~~
                Hello!
                Bye!
                ~~~
                

              - 让我们 declare 并 instantiate 另一个 anonymous class：

              - 
                ~~~
                SpeakingEntity cat = new SpeakingEntity() {
                
                    @Override
                    public void sayHello() {
                        System.out.println("Meow!");
                    }
                
                    @Override
                    public void sayBye() {
                        System.out.println("Meow!");
                    }
                };
                ~~~
                

              - 当我们 invoke 相同的 methods 时，我们得到以下结果：

              - 
                ~~~
                Meow!
                Meow!
                ~~~
                

              - 因此，`englishSpeakingPerson` 和 `cat` 是不同 anonymous classes 的 instances，它们 implements 同一个 interface。

            - 访问 context variables

              - 在一个 anonymous class 的 body 中，可以从定义它的 context 中 capture variables：

                - 一个 anonymous class 可以 capture 其 enclosing class（outer class）的 members；

                - 一个 anonymous class 可以 capture 被 declare 为 `final` 或 **effectively final** 的 local variables（即该 variable 未被改变，但它没有 `final` keyword）。

              - 以下是另一个 implements `SpeakingEntity` interface 的 anonymous class：

              - 
                ~~~
                public class AnonymousClassExample {
                
                    private static String BYE_STRING = "Auf Wiedersehen!"; // static constant
                
                    public static void main(String[] args) {
                
                        final String hello = "Guten Tag!"; // final local variable
                
                        SpeakingEntity germanSpeakingPerson = new SpeakingEntity() {
                
                            @Override
                            public void sayHello() {
                                System.out.println(hello); // it captures the local variable
                            }
                
                            @Override
                            public void sayBye() {
                                System.out.println(BYE_STRING); // it captures the constant field
                            }
                        };
                
                        germanSpeakingPerson.sayHello();
                
                        germanSpeakingPerson.sayBye();
                    }
                }
                ~~~
                

              - 这个 anonymous class captures 常量字段 `BYE_STRING` 和 local [final variable](https://hyperskill.org/learn/step/11896) `hello`。这段代码成功编译并打印出我们期望的结果：

              - 
                ~~~
                Guten Tag!
                Auf Wiedersehen!
                ~~~
                

              - A declaration of a variable or a method in an anonymous class shadows any other declaration in the enclosing scope that has the same name. You cannot access any shadowed declarations by their names.

            - 何时使用 anonymous classes

              - 一般来说，当以下情况时，你应该考虑使用 anonymous class：

                - 只需要这个 class 的一个 instance

                - 这个 class 有一个非常短的 body

                - 这个 class 在它被 defined 之后立即被 used

              - 在本主题中，我们考虑了相当简单的 anonymous classes，以理解 basic syntax，但在 real-life applications 中，它们提供了一种强大的 mechanism，用于创建 encapsulate behaviors 的 classes 并将它们传递给 suitable methods。这是一种与我们的 application 的各个部分或与某些 third-party libraries 交互的便捷方式。

              - 而在下一个关于 anonymous classes 的主题中，你将熟悉更困难的 examples，并将深入了解 anonymous classes 的 intricacies。很快再见！
