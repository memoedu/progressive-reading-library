# Instance methods

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Instance methods

            - 如你所知，一个 class 是 Java 中的 fundamental concepts 之一。你通过在 classes 内创建 fields 和 methods 来开发程序的 logic。Fields 描述一个 object 的 properties，methods 描述一个 object 做什么。在本主题中，我们将继续讨论 Java 中 methods 的本质。所有 methods 可以分为两组：**instance** 和 **static**。之前我们主要关注 static 的那些，所以现在让我们进一步了解 [instance methods](https://hyperskill.org/learn/step/3495)，以更好地理解两者之间的差异。

            - 区别是什么？

              - 让我们看看下面的代码。这里我们有一个名为 `Human` 的 class，它有两个 fields 和两个 methods。

              - 
                ~~~
                class Human {
                    String name;
                    int age;
                
                    public static void printStatic() {
                        System.out.println("It's a static method");
                    }
                
                    public void printInstance() {
                        System.out.println("It's an instance method");
                    }
                }
                ~~~
                

              - modifier `public` 现在对我们来说不重要。它只是意味着其他 classes 也可以访问我们的 methods。

              - 如你所见，methods `printStatic` 和 `printInstance` 在 [declaration](https://hyperskill.org/learn/step/3495) 上有差异。当你看到一个 method 时，你可以很容易地理解：如果有单词 `static`，那么这个 method 是 **static**；如果没有单词 `static`，那么这个 method 是一个 **instance** 的。

              - 现在让我们看看这真正意味着什么！

            - 理解：static 和 instance

              - 要 invoke 一个 [static method](https://hyperskill.org/learn/step/3495)，我们不需要创建一个 object。我们只需用 class name 调用这个 method。

              - 
                ~~~
                public static void main(String[] args) {
                
                    Human.printStatic(); // will print "It's a static method"
                }
                
                ~~~
                

              - 换句话说，你可以说一个 static method 属于一个 class（因为我们不需要一个 object）。

              - 一个 instance method 需要不同的 invocation。正如你已经猜到的，要 invoke 一个 instance method，我们必须先创建一个 object。否则，就没有办法使用一个 instance method。

              - 它被称为 instance method，因为一个 instance 是一个 object 的具体表示。

              - 这里我们为两个不同的 objects 调用 method `printInstance`：

              - 
                ~~~
                public static void main(String[] args) {
                        
                    Human peter =  new Human();
                    peter.printInstance(); // will print "It's an instance method"
                
                    Human alice =  new Human();
                    alice.printInstance(); // will print "It's an instance method"
                }
                ~~~
                

              - 所以，我们可以说一个 instance method 是一个属于我们创建的特定 class 的每个 object 的 method。

            - Instance methods：features

              - Instance methods 有一个很大的优势：它们可以访问 class 的特定 object 的 fields。

              - 为了说明这个 feature，让我们修改我们的 class `Human`。我们有一个 static method `averageWorking` 和两个 instance methods：`work` 和 `workTogetherWith`。

              - 
                ~~~
                class Human {
                    String name;
                    int age;
                
                    public static void averageWorking() {
                        System.out.println("An average human works 40 hours per week.");
                    }
                
                    public void work() {
                        System.out.println(this.name + " loves working!");
                    }
                
                    public void workTogetherWith(Human other) {
                        System.out.println(this.name + " loves working with " + other.name + '!');
                    }
                }
                ~~~
                

              - keyword `this` 代表 class 的一个特定 instance。

              - 通过一个例子更容易理解：

              - 
                ~~~
                public static void main(String[] args) {
                        
                    Human.averageWorking(); // "An average human works 40 hours per week."
                
                    Human peter =  new Human();
                    peter.name = "Peter";
                    peter.work(); // "Peter loves working!"
                
                        
                    Human alice =  new Human();
                    alice.name = "Alice";
                    alice.work(); // "Alice loves working!"
                
                    peter.workTogetherWith(alice); // "Peter loves working with Alice!"
                }
                ~~~
                

              - 看，现在 method `work` 有不同的 outputs，因为两个不同的 objects 对 `name` 有不同的 values。首先，我们创建了 `peter` 并给了他一个名字，然后通过 invoking `peter.work()`，我们实际上在 output 中看到了他的名字。我们对 `alice` 做了同样的事，也在 output 中看到了她的名字。

              - 看看 `workTogetherWith` method。keyword `this` 允许我们访问特定 object 的一个 field，并将它与另一个 object 的同一个 field 区分开来。

              - 在这种情况下，keyword `this` 是 optional 的，所以没有它代码也会以相同方式工作。但添加它是一个好做法，以避免混淆。

              - 当然，instance methods 可以接受 arguments 和 [return values](https://hyperskill.org/learn/step/3495)，正如你在之前主题中看到的那样。Return values 可以是任何 type，包括与所定义 class 相同的 type。

            - Summary

              - 在 Java 中，每个 method 都应该在一个 class 内声明。Instance methods 与 static methods 之间的区别在于它们是否与一个 object 交互。让我们回顾一下：

                - static method 与整个 class 相关联；

                - 一个 instance method 只能通过一个 class 的 instance 来 invoked，因此你必须先创建一个 object；

                - instance methods 可以用 `this` keyword 访问 class 的 fields。

              - Instance methods 允许程序员操作一个 class 的特定 objects。正因为如此，它们为我们提供了更多 functionality，并且比 static methods 更常被使用！
