# Inner classes

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Nested classes

###### Inner classes

            - 如果你想创建自己的 superhero，你会怎么做？当然，你会打开一个喜欢的 development environment 并创建一个 class `Superhero`！

            - 要成为一个合格的 superhero，我们的 character 需要一组 special items，例如包括一个 magic cloak 或一个 hammer。这里我们可能有个问题。组织描述 equipment 的 classes 的最佳方式是什么？我们又如何标记只有唯一一个 class，也就是 `Superhero`，可以使用它们？

            - 这里出现了我们的救星——一个叫做 **[nested classes](https://hyperskill.org/learn/step/11505)** 的 instrument。它们帮助我们逻辑地 group classes 并增加我们 code 的 encapsulation。

            - 什么是 nested class？

              - 基本上，当一个 class 被声明在另一个 class 内部时，你可以称它为 **nested**。

              - 这就是我们的 superhero 会是什么样子：

              - 
                ~~~
                class Superhero {
                    
                    class MagicCloak {
                        
                    }
                    
                    class Hammer {
                
                    }
                }
                ~~~
                

              - classes`MagicCloak` 和 `Hammer` 都是 nested classes。`Superhero` class 通常被称为 **[outer class](https://hyperskill.org/learn/step/11505)***,* ，而一个 nested class 被称为 outer class 的 **member** 。

              - 在本主题中，我们将讨论 **non-static nested classes，**它们通常被称为 **[inner classes](https://hyperskill.org/learn/step/11505)**。

            - Inner class

              - 让我们继续看另一个例子。想象你正在编写一个表示 cats 的 class `Cat`。`Cat` class 可能有很多 fields 和 methods，但我们也可能使用 inner class 结构。例如，假设你希望一只 cat 有一个 bow。那么你需要创建一个新的 class `Bow`。这个 class `Bow` 会相当小且具体，而且你知道没有 cat 就不需要 bow。解决方案是在 `Cat` class 内部创建 class `Bow`：

              - 
                ~~~
                public class Cat {
                
                    private String name;
                
                    public Cat(String name) {
                        this.name = name;
                    }
                
                    public class Bow {
                        private String color;
                
                        public Bow(String color) {
                            this.color = color;
                        }
                
                        public void printColor() {
                            System.out.println("Cat " + Cat.this.name + " has a " + this.color + " bow.");
                        }
                    }
                }
                ~~~
                

              - 让我们创建一只带红色 bow 的 cat `Bob`：

              - 
                ~~~
                public class Main {
                
                    public static void main(String[] args) {
                
                        Cat cat = new Cat("Bob");
                        Cat.Bow bow = cat.new Bow("red");
                
                        bow.printColor();
                    }
                }
                ~~~
                

              - 看，我们创建了一个 `Cat` 的 instance，然后使用相当有趣的 syntax 创建了一个 `Bow` 的 instance。

              - 这里，output 将会是：

              - 
                ~~~
                Cat Bob has a red bow.
                ~~~
                

              - 记住，要使用 inner classes，我们必须 *create an* outer class 的 instance*。*在我们的例子中，我们创建了一个 `Cat`。

            - inner class 的 Scope

              - 现在让我们讨论从 inner class 中能看到什么，以及谁可以从外部访问 inner class。

              - 这是我们的 class `Cat`，带有一个新的 method `sayMeow`，以及一个 inner class `Bow`，带有一个新的 method `putOnABow`。

              - 
                ~~~
                public class Cat {
                
                    private String name;
                
                    public Cat(String name) {
                        this.name = name;
                    }
                
                    private void sayMeow() {
                        System.out.println(this.name + " says: \"Meow\".");
                    }
                
                    public class Bow {
                        String color;
                
                        public Bow(String color) {
                            this.color = color;
                        }
                
                        public void putOnABow() {            
                            Cat.this.sayMeow();
                            System.out.println("Bow is on!");
                        }
                
                        public void printColor() {
                            System.out.println("Cat " + Cat.this.name + " has a " + this.color + " bow.\n");
                        }
                    }
                }
                ~~~
                

              - 注意，在 class `Bow` 的 method `putOnABow` 内部，我们可以访问 class `Cat` 的 private method `sayMeow`。而且，如你所见，在 method `sayMeow` 中，我们打印 class `Cat` 的 [private field](https://hyperskill.org/learn/step/11505) `name`，一切正常。
                另外，在 method `printColor` 中，我们可以直接访问 class `Cat` 的 private field `name`。

              - 创建一个带金色 bow 的 cat Princess 来证明我们的 code 能工作，怎么样？

              - 
                ~~~
                Cat cat = new Cat("Princess");
                Cat.Bow bow = cat.new Bow("golden");
                
                bow.printColor();
                bow.putOnABow();
                ~~~
                

              - 而且，是的，bow 戴上了！

              - 
                ~~~
                Cat Princess has a golden bow.
                
                Princess says: "Meow".
                Bow is on!
                ~~~
                

              - 至于从 outside world 的 access，记住当你已经 instantiated 一个 inner class 后，你可以根据 [access modifiers](https://hyperskill.org/learn/step/11505) 做任何你想做的事。
                现在让我们把所有规则收集起来，并把它们放到一个 "hard disk" 上！

            - Inner classes 的规则

              - 从 inner class 内部，我们可以看到 outer class 的所有 methods 和 fields，即使它们是 `private`。并且别忘了，我们也可以根据 access modifiers 使用其他一切。

              - 一个 inner class 与它的 enclosing class 的一个 instance 相关联。所以为了 [instantiate](https://hyperskill.org/learn/step/11505) 一个 inner class 并 access 它，你需要先 instantiate 这个 outer class：

              - 
                ~~~
                Outer outer = new Outer();
                Outer.InnerClass inner = outer.new InnerClass();
                ~~~
                

              - 记住 access modifiers**：**如果你把一个 inner class 设为 `private`，那么它只能从 outer class 内部被 accessed。fields 和 methods 也是如此。

              - 并且要小心——有一些 restrictions！

              - **Prior to Java 16**，在 inner class 内部，你**不能** define：

                - 任何 [static members](https://hyperskill.org/learn/step/11505)；

                - enums；

                - 一个 Interface。

            - 使用 Inner Classes 的理由

              - 你有没有注意到我们的两个例子——用 magic items 的 `Superhero` 和用 bow 的 `Cat`——有什么共同点？你肯定注意到了——我们把 inner classes 从 outside world 隐藏起来，这样只有 Superhero 可以使用 magic cloak，只有 cat 可以 put on 一个 bow。现在，在 classes 之间 navigate 以及理解你代码的结构会更容易。

              - 最后，是 inner class 好处的正式（只是一点点）列表：

                - 它们增加 **encapsulation。**我们的 `Bow` 只供 `Cat` 使用。你可以把一个 field（method）设为 `private` 并把它从其他 classes 隐藏起来，只在 inner class 内部使用它。

                - Inner classes 会 **organize** 你的代码，并让你的 packages 更有逻辑：`Superhero` 的所有 magic equipment 都会在一个地方。

            - Summary

              - 你可以在另一个 class 中创建一个 class，这样的 classes 被称为 nested。一个 non-static nested class 被称为 inner class。我们希望你已经准备好使用它了。只是别忘了先 instantiate 这个 outer class！

              - Inner classes 的主要思想是把一些代码从其他 classes 隐藏起来，并增加 [encapsulation](https://hyperskill.org/learn/step/11505)。
