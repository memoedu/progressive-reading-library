# Abstract class

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Interfaces and abstract classes

###### Abstract class

            - 有时你有一组 fields 和 methods，需要在 hierarchy 中的所有 classes 里复用。可以把所有 common members 放到一个特殊的 base class 中，然后声明可以访问这些 members 的 subclasses。同时，你不需要创建 base class 的 objects。要做到这一点，你可以在 hierarchy 中使用一个 **[abstract class](https://hyperskill.org/learn/step/3597)** 作为 base class。

            - 什么是 abstract class？

              - 一个 **abstract class** 是用关键字 **`abstract`** 声明的 class。它表示一个 abstract concept，被用作 subclasses 的 base class。

              - Abstract classes 有一些特殊特性：

                - 不可能创建 abstract class 的 instance；

                - 一个 abstract class 可以包含 [abstract methods](https://hyperskill.org/learn/step/3597)，这些 methods 必须在 non-abstract subclasses 中实现；

                - 它可以包含 fields 和 non-abstract methods（包括 static）；

                - 一个 abstract class 可以 extend 另一个 class，包括 abstract 的；

                - 它可以包含一个 constructor。

              - As you can see, an abstract class has two main differences from regular (concrete) classes: **no instances** and **abstract methods**.

              - **Abstract methods** 是通过添加关键字 **`abstract`** 来 [declared](https://hyperskill.org/learn/step/3597) 的。它们有一个 [declaration](https://hyperskill.org/learn/step/3597)（modifiers、一个 return type 和一个 signature），但没有 implementation。每个 concrete（non-abstract）subclass 必须实现这些 methods。

              - Note, static methods can't be abstract!

            - 示例

              - 这里有一个 abstract class `Pet`：

              - 
                ~~~
                public abstract class Pet {
                
                    protected String name;
                    protected int age;
                
                    protected Pet(String name, int age) {
                        this.name = name;
                        this.age = age;
                    }
                
                    public abstract void say(); // an abstract method
                }
                ~~~
                

              - 这个 class 有两个 fields、一个 constructor 和一个 abstract method。

              - 由于 `Pet` 是一个 abstract class，我们无法创建这个 class 的 instances：

              - 
                ~~~
                Pet pet = new Pet("Unnamed", 5); // this throws a compile time error
                ~~~
                

              - method `say()` 被声明为 abstract，因为在这个 abstraction 层次上，它的 implementation 是未知的。这个 class `Pet` 的 [Concrete subclasses](https://hyperskill.org/learn/step/3597) 应该具有这个 method 的 implementation。

              - 下面是 `Pet` 的两个 concrete subclasses。你可以看到它们 override 了这个 abstract method：

              - 
                ~~~
                class Cat extends Pet {
                
                    // It can have additional fields as well
                
                    public Cat(String name, int age) {
                        super(name, age);
                    }
                
                    @Override
                    public void say() {
                        System.out.println("Meow!");
                    }
                }
                
                class Dog extends Pet {
                
                    // It can have additional fields as well
                
                    public Dog(String name, int age) {
                        super(name, age);
                    }
                
                    @Override
                    public void say() {
                        System.out.println("Woof!");
                    }
                }
                ~~~
                

              - 我们可以创建这些 classes 的 instances 并调用 `say()` method。

              - 
                ~~~
                Dog dog = new Dog("Boss", 5);
                Cat cat = new Cat("Tiger", 2);
                        
                dog.say(); // it prints "Woof!"
                cat.say(); // it prints "Meow!"
                ~~~
                

              - 不要忘记 Java 不支持 classes 的 [multiple inheritance](https://hyperskill.org/learn/step/3597)。因此，一个 class 只能 extend 一个 abstract class。
