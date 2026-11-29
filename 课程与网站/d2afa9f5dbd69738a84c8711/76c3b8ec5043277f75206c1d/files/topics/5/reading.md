# Method overriding

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Overriding methods

###### Method overriding

            - Java 的 **[method overriding](https://hyperskill.org/learn/step/3572)** 是一个 pivotal feature，它允许 subclasses 去 redefine 从它们的 superclasses 继承来的 behaviors。可以把它想成 Java 让 classes 给 inherited methods 添加自己独特风格的方式。就像给一道经典食谱加上你自己的特别风味。在本教程中，我们将探讨 Java 中 [instance method](https://hyperskill.org/learn/step/3572) overriding 的 essentials、它的 rules，以及 `@Override` annotation 的作用。

            - Overriding instance methods

              - Java 提供了在 subclass 中 [declare](https://hyperskill.org/learn/step/3572) 一个与 superclass 中某个 method 同名的 method 的机会。这被称为 **method overriding**。overriding 的好处是，subclass 可以给 superclass method 提供它自己特定的 implementation。

              - 在 subclasses 中 **[Overriding methods](https://hyperskill.org/learn/step/3572)** 允许一个 class 从一个 behavior **"close enough"** 的 superclass 继承，然后按 subclass 的需要改变这个 behavior。

              - Instance methods 如果被 subclass 继承，就可以被 overridden。overriding method 必须具有与 overridden method 相同的 name、parameters（parameters 的数量和 type）以及 return type（或该 type 的 subclass）。

              - **Example.** 这里 是一个 overriding 的例子。

              - 
                ~~~
                class Mammal {
                
                    public String sayHello() {
                        return "ohlllalalalalalaoaoaoa";
                    }
                }
                
                class Cat extends Mammal {
                
                    @Override
                    public String sayHello() {
                        return "meow";
                    }
                }
                
                class Human extends Mammal {
                
                    @Override
                    public String sayHello() {
                        return "hello";
                    }
                }
                ~~~
                

              - 这个 hierarchy 包含三个 classes：`Mammal`、`Cat` 和 `Human`。class `Mammal` 有 method `sayHello`。每个 subclass 都 overrides 这个 method。`@Override` annotation 表示这个 method 被 overridden。这个 annotation 是可选的，但很有帮助。

              - 让我们创建 instances 并 invoke 这个 method。

              - 
                ~~~
                Mammal mammal = new Mammal();
                System.out.println(mammal.sayHello()); // it prints "ohlllalalalalalaoaoaoa"
                
                Cat cat = new Cat();
                System.out.println(cat.sayHello()); // it prints "meow"
                
                Human human = new Human();
                System.out.println(human.sayHello()); // it prints "hello"
                ~~~
                

              - 如你所见，每个 subclass 都有自己对 method `sayHello` 的 implementation。

              - You can invoke the base class method in the overridden method using the keyword `super`.

            - Overriding methods 的 rules

              - 对于 subclasses 中应当 override superclass methods 的 methods，有几条 rules：

                - 这个 method 必须具有与 superclass 中相同的 name；

                - arguments 应当与 superclass method 中完全相同；

                - return type 应当是 superclass 的 method 中声明的 return type 的相同 type 或 subtype；

                - access level 必须与 overridden method 的 access level 相同或更开放；

                - private method 不能被 overridden，因为它不会被 subclasses 继承；

                - 如果 superclass 和它的 subclass 在同一个 package 中，那么 package-private methods 可以被 overridden；

                - [static methods](https://hyperskill.org/learn/step/3572) 不能被 overridden。

              - 为了验证这些 rules，有一个特殊的 annotation `@Override`。它让你知道一个 method 是否会被真正 **overridden**。如果由于某种原因，compiler 判定这个 method 不能被 overridden，它就会产生一个 error。但是请记住，这个 annotation 不是必需的，它只是为了方便。

            - Forbidding overriding

              - 如果你想禁止对一个 method 进行 overriding，就用 keyword `final` 来 declare 它。

              - 
                ~~~
                public final void method() {
                    // do something
                }
                ~~~
                

              - 现在，如果你尝试在 subclass 中 override 这个 method，就会发生一个 compile-time error。

            - Overriding 与 overloading methods 一起使用

              - 回想一下，**[overloading](https://hyperskill.org/learn/step/3572)** 是一种 feature，它允许一个 class 拥有多个同名 method，只要它们的 arguments 不同。

              - 我们也可以同时在 subclass 中 override 和 overload 一个 instance method。Overloaded methods 不会 override superclass instance methods。它们是新的 methods，为 subclass 所独有。

              - 下面的 example 演示了这一点。

              - 
                ~~~
                class SuperClass {
                
                    public void invokeInstanceMethod() {
                        System.out.println("SuperClass: invokeInstanceMethod");
                    }
                }
                
                class SubClass extends SuperClass {
                
                    @Override
                    public void invokeInstanceMethod() {
                        System.out.println("SubClass: invokeInstanceMethod is overridden");
                    }
                    
                    // @Override -- method doesn't override anything
                    public void invokeInstanceMethod(String s) {
                        System.out.println("SubClass: overloaded invokeInstanceMethod(String)");
                    }
                }
                ~~~
                

              - 下面的 code 创建一个 instance 并调用这两个 methods：

              - 
                ~~~
                SubClass clazz = new SubClass();
                
                clazz.invokeInstanceMethod();    // SubClass: invokeInstanceMethod() is overridden
                clazz.invokeInstanceMethod("s"); // SubClass: overloaded invokeInstanceMethod(String)
                ~~~
                

              - 记住，overriding 和 overloading 是不同的 mechanisms，但你可以把它们混合在一个 class hierarchy 中。

            - Hiding static methods

              - Static methods 不能被 overridden。如果一个 subclass 有一个 static method，其 [signature](https://hyperskill.org/learn/step/3572)（name 和 parameters）与 superclass 中的一个 static method 相同，那么这个 subclass 中的 method 就 hides superclass 中的那个。这与 method overriding 完全不同。

              - 看看这个 **example：**

              - 
                ~~~
                class Main {
                    public static void main(String[] args) {
                        SuperClass.staticMethod();          // it prints "super"
                        new SuperClass().staticMethod();    // it prints "super"
                        SubClass.staticMethod();            // it prints "sub"
                        new SubClass().staticMethod();      // it prints "sub"
                
                        SuperClass ss = new SubClass();
                        ss.staticMethod();                  // it prints "super", because static method belongs to a class, not to an instance
                    }
                }
                
                class SuperClass {
                    public static void staticMethod() {
                        System.out.println("super");
                    }
                }
                
                class SubClass extends SuperClass {
                    public static void staticMethod() {
                        System.out.println("sub");
                    }
                }
                ~~~
                

              - 如果一个 subclass 有一个 static method，其 signature 与 superclass 中的一个 instance method 相同，或者反过来，你就会得到一个 [compile-time error](https://hyperskill.org/learn/step/3572)。但如果这些 methods 同名而 parameters 不同，就不应该有问题。

              - 
                ~~~
                class SuperClass {
                    public void instanceMethod() {
                        System.out.println("super");
                    }
                }
                
                class SubClass extends SuperClass {
                    // Static method instanceMethod() in SubClass cannot override instance method instanceMethod() in SuperClass
                    public static void instanceMethod() {
                        System.out.println("sub");
                    }
                }
                ~~~
                

            - Conclusion

              - **Method overriding** 允许一个 subclass 使用与 superclass 中同名的 method，但带有它自己的 implementation。被 overridden 的 method 必须与 superclass 中的 method 具有相同的 name、parameters 和 return type。为了表示 overriding，你应该使用 `@Override` annotation。请记住，被标记为 **final** 或 **static** 的 methods 不能被 subclasses overridden。
