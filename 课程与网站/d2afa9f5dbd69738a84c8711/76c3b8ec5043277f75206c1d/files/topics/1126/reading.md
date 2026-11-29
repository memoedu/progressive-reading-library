# Nested classes

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Nested classes

###### Nested classes

            - 如你所知，有你在 [inner classes](https://hyperskill.org/learn/step/11845) 内部创建的 [outer classes](https://hyperskill.org/learn/step/11845)。但你是否想过，是否还有其他方式在另一个类内部创建新类？今天你将认识两种不同的 [nested classes](https://hyperskill.org/learn/step/11845)。我们可爱的英雄们被称为 **static nested class** 和 **local inner class。** 此外，完成本主题后，你将全面了解 nested classes 的 hierarchy。

            - nested classes 的类型

              - 如你所记得，当一个 class 在另一个 class 内部被声明时，它被称为 **nested**。让我们来看看 nested classes 的类型。nested classes 有四种类型。

              - 你可以在图中找到 hierarchy，其中蓝色的就是这些类型。

              - ![](../../media/3cfcb2a81efd594413a9c3c6aab7c4843fc7179690a234ccf98de4005d78f3b1.png)

              - 首先，所有 nested classes 被分为 static 和 non-static 两类。如你所见，只有一种类型带有 `static` keyword。

              - 在 Java documentation 中，你可能还会看到，non-static 组包括 local inner classes 和 anonymous inner classes，以及你所了解的 inner classes。

              - 现在让我们更仔细地看看 **static nested classes** 和 **local inner classes**。

            - Static nested class

              - 想象有一天你醒来，决定画画。显然，你会借助一些 Java code 来完成。你的最终目标是画一幅画。但如何创作一幅杰作呢？这需要先画一些草图。

              - 你会如何组织你的 code？在这里使用 nested class 是个好主意。但如果你选择使用 inner class，那么只有先前实例化了 `Painting`，`Sketch` 才会存在。所以，我们更倾向于不同的做法。而 **static nested class** 将帮助我们。

              - 它允许我们先创建一个 `Sketch`，然后，只有当你准备好成为杰作的作者时，你才可以创建一个 `Painting`。

              - 
                ~~~
                public class Painting {
                
                    private String name;
                
                    public static class Sketch {
                        
                        private int id; 
                
                        public Sketch(int id) {
                            this.id = id;
                        }
                
                        public void drawSketch() {
                            drawForest();
                            drawBear();
                        }
                
                        private void drawForest() {
                             System.out.println("Forest was drawn in a sketch!");
                            }
                        }
                
                        private void drawBear() {
                            System.out.println("Bear was drawn in a sketch!");
                        }
                    }
                }
                
                ~~~
                

              - 让我们试试：

              - 
                ~~~
                public class Main {
                    public static void main(String[] args) {
                
                        Painting.Sketch sketch = new Painting.Sketch(0);
                
                        sketch.drawSketch();
                    }
                }
                ~~~
                

              - 向我们在森林里的熊致敬！

              - 
                ~~~
                Forest was drawn in a sketch!
                Bear was drawn in a sketch!
                ~~~
                

            - static nested class 的 Scope

              - 让我们用 `Sketch` 和 `Painting` 稍微修改一下我们的例子，并谈谈它们的 scope。

              - 
                ~~~
                public class Painting {
                
                    private String name;
                
                    private static double length;
                    private static double width;
                
                    public static void setLength(double length) {
                        Painting.length = length;
                    }
                
                    public static void setWidth(double width) {
                        Painting.width = width;
                    }
                
                    public static class Sketch {
                
                        private int id;
                
                        public Sketch(int id) {
                            this.id = id;
                        }
                
                        public void drawSketch() {
                            drawForest();
                            drawBear();
                        }
                
                        private void drawForest() {
                            if (Painting.length > 5 && Painting.width > 3) {
                                System.out.println("Big forest was drawn in a sketch!");
                            } else {
                                System.out.println("Small forest was drawn in a sketch!");
                            }
                        }
                
                        private void drawBear() {
                            System.out.println("Bear was drawn in a sketch!");
                        }
                    }
                }
                
                ~~~
                

              - 我们向 `Painting` class 添加了两个 `static` fields，即 `length` 和 `width`。我们还向 class `Sketch` 的 method `drawForest` 添加了一个 condition。

              - 通过 setters，我们决定我们的 `Painting` 将是什么尺寸，然后在 method `drawForest` 内部使用该信息。

              - 
                ~~~
                public class Main {
                
                    public static void main(String[] args) {
                
                        Painting.setLength(10);
                        Painting.setWidth(7);
                
                        Painting.Sketch sketch = new Painting.Sketch(1);
                        sketch.drawSketch();
                    }
                }
                
                ~~~
                

              - 这里是一个有熊的大森林：

              - 
                ~~~
                Big forest was drawn in a sketch!
                Bear was drawn in a sketch!
                ~~~
                

              - 所以，我们可以从 static nested class 访问  `private static` fields！

              - 那么，有什么是我们 *can't* 看到的吗？是的，outer class 的 instance [variables](https://hyperskill.org/learn/step/11845) 和 methods，包括我们例子中的 field `name`。

              - 从外部来看，一切 都照常工作：我们创建一个 static nested class 的 instance，祝你好运！只需注意 syntax：

              - 
                ~~~
                OuterClass.NestedClass nested = new OuterClass.NestedClass();
                ~~~
                

              - 记住 *access modifiers***：**如果你把一个 static nested class 设为 `private`，那么它只能在 outer class 内部被访问。fields 和 methods 也是如此。

            - Local inner class

              - 在现实生活中，你不会经常遇到 local inner classes，但如果你想成为一名合格的 programmer，就值得了解如何使用它们。

              - 你可以在*任何 block 内部*定义一个 local inner class。但通常，local inner classes 是在 method body 内部定义的。
                 现在让我们看一个例子：

              - 
                ~~~
                public class Outer {
                
                    private int number = 10;
                
                    void someMethod() {
                
                        class LocalInner {
                
                            private void print() {
                                System.out.println("number = " + Outer.this.number);
                            }
                        }
                
                        LocalInner inner = new LocalInner();
                        inner.print();
                    }
                
                    public static void main(String[] args) {
                        Outer outer = new Outer();
                        outer.someMethod();
                    }
                }
                ~~~
                

              - 这里我们有一个 outer class `Outer`，其中有一个 method `someMethod`。我们在 `someMethod` 内部定义 local inner class，并且也在那里创建 `LocalInner` 的一个 instance。

              - 你注意到我们的 class `LocalInner` *没有* [access modifier](https://hyperskill.org/learn/step/11845) 吗？它确实不能有！

              - 还有其他 restrictions**。**在 local inner class 内部，你*不能* 定义任何 [static members](https://hyperskill.org/learn/step/11845)、enums 或 interfaces。

            - Local Inner class 的 Scope

              - local inner class 的 scope 被限制在包含它的 block 内，在我们的例子中就是 `someMethod`。

              - 
                ~~~
                public class Outer {
                
                    private int number = 10;
                
                    void someMethod() {
                        final int x = 5;
                
                        class Inner {
                            private void print() {
                                System.out.println("x = " + x);
                                System.out.println("number = " + Outer.this.number);
                            }
                        }
                
                        Inner inner = new Inner();
                        inner.print();
                    }
                
                    public static void main(String[] args) {
                        Outer outer = new Outer();
                        outer.someMethod();
                    }
                }
                ~~~
                

              - 在 local inner class 内部我们能 看到什么？outer class 的 members，包括 field `number`。以及 enclosing block 的 local variables，例如 void `someMethod`。local variables 必须声明为 `final` 或者是 effectively final，后者意味着它们的值在 initialization 之后从不改变，并且不需要关键字 `final`。
                 
                 记住，local inner class 只能在定义该 inner class 的*block 内部*被 instantiate。
                 所以代码的其他部分*不知道*它的存在。

            - Summary

              - 如果你想要接近 nested class 的东西，但又不想 instantiate 一个 outer class——static nested class 始终为你存在！
                 static nested classes 为 outer class 增加 functionality，并可用于不同目的：通常作为一个与 outer class 相连的特殊结构。

              - 你听说过 block 中的 class 吗？是的，你是个好学生，你知道它被称为 local inner class，并且它的 scope 被限制在一个 block 内。

              - 最后，nested classes **organize** code，帮助你的 package 更合理，增加 **encapsulation**，因为你可以把一些代码隐藏在 nested class 中，最后一点是小的 classes 可能提供更 **readable** 的 code。
