# Declaring functionality with interfaces

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Interfaces and abstract classes

###### Declaring functionality with interfaces

            - 在 Java 中，一个 **interface** 是一种 [reference type](https://hyperskill.org/learn/step/3615)，很像一个 class，然而，它有独特的特征。一个 interface 包含 [method declarations](https://hyperskill.org/learn/step/3615)，并且字面上充当一个继承该 interface 的 class 与其他 classes 之间的 interface。与一个 **class** 不同，一个 interface 可以 extend 多个 interfaces，而一个 class 可以 implement 多个 interfaces。在本主题中，你将发现 interfaces 在 Java 中的重要性以及它们如何提供帮助。

            - 为什么使用 interfaces

              - OOP 的原则之一是 abstraction：现实世界的对象可以由它们的抽象模型来表示。当我们创建这些模型时，我们关注对象的 essential features。例如，考虑一支铅笔。我们可以用一支铅笔来 draw。其他属性，比如它的材质或长度，有时可能很重要，但它们并不定义一支铅笔是什么这一概念。

              - 想象你需要设计一个图形编辑程序。Drawing 是该程序的基本功能。这个工具会提示用户在选择任何要 draw 的东西之前先选择一个 drawing tool。他们可能选择 pen、pencil、brush、highlighter、marker、spray 等等。集合中的每个工具都有特定的属性——一支 pencil 和一支 spray 留下的 marks 并不相同，而这很重要。然而，所有这些工具都共享一个共同的关键特征：draw 的能力。

              - 接下来，考虑 `Pencil` class，它是一支铅笔的抽象。如前所述，至少，这个 class 应该有一个 `draw` method，它接受一个 curve 的 model。这个 method 是我们程序的基础。假设 `Curve` 是一个表示某条 curve 的 class：

              - 
                ~~~
                class Pencil {
                    ...
                    public void draw(Curve curve) {...}
                }
                ~~~
                

              - 让我们为其他工具定义 classes，例如，一个 brush：

              - 
                ~~~
                class Brush {
                    ...
                    public void draw(Curve curve) {...}
                }
                ~~~
                

              - 所有这些工具都有 `draw` method，尽管它们各自以不同方式使用该 method。Draw 的能力是所有这些工具共享的东西。让我们把这个 feature 称为 `DrawingTool`。那么我们可以说，如果一个 class 具有 `DrawingTool` feature，那么它应该能够 draw，这意味着该 class 应该具有 `void draw(Curve curve) {...}` method。

              - Java 允许通过引入 interfaces 来 declare 这个 feature。这就是我们的 interface 的样子：

              - 
                ~~~
                interface DrawingTool {
                    void draw(Curve curve);
                }
                ~~~
                

              - 它 [declares](https://hyperskill.org/learn/step/3615) `draw` method，而没有 implementation。

              - 现在，让我们通过在 class declaration 中添加 `implements DrawingTool` 来标记能够 draw 的 classes。如果一个 class implements 一个 interface，它必须 implement 所有 declared methods：

              - 
                ~~~
                class Pencil implements DrawingTool {
                    ...
                    public void draw(Curve curve) {...}
                }
                
                class Brush implements DrawingTool {
                    ...
                    public void draw(Curve curve) {...}
                }
                ~~~
                

              - 现在，只需看一眼 class declaration，就很清楚这个 class 能够 draw。本质上，interfaces 全都关乎 declaring functionality。

              - 引入 interfaces 的另一个重要优势是你可以将它们用作一个 type：

              - 
                ~~~
                DrawingTool pencil = new Pencil();
                DrawingTool brush = new Brush();
                ~~~
                

              - 现在，一个 pencil 和一个 brush 对象都具有相同的 type。这意味着两个 classes 都可以被类似地当作一个 `DrawingTool` 来处理。这是支持 **polymorphism** 的另一种方式，它有助于设计图形编辑程序的可复用的 drawing function。

              - 
                ~~~
                void drawCurve(DrawingTool tool, Curve curve) {
                    System.out.println("Drawing a curve " + curve + " using a " + tool);
                    tool.draw(curve);
                }
                ~~~
                

              - 在许多情况下，知道一个对象能做什么比知道它如何做更重要。这就是为什么 interfaces 被广泛用于 declare 一个 [variable](https://hyperskill.org/learn/step/3615) type。

            - Declaring interfaces

              - 一个 interface 可以被视为一种特殊的 class，它不能被 [instantiated](https://hyperskill.org/learn/step/3615)。要 declare 一个 interface，你应该在 interface 的名称之前写关键字 `interface` 而不是 `class`：

              - 
                ~~~
                interface Interface { }
                ~~~
                

              - 一个 interface 可以包含：

                - public constants;

                - [abstract methods](https://hyperskill.org/learn/step/3615)，而没有 implementation（这里不需要关键字 `abstract`）；

                - [default methods](https://hyperskill.org/learn/step/3615)，带有 implementation（需要关键字 `default`）；

                - [static methods](https://hyperskill.org/learn/step/3615) 带 implementation（需要 keyword `static`）；

                - 带 implementation 的 private methods。

              - 如果 method 声明后没有指定 modifiers，那么它的 parameters 默认是 **public abstract**。

              - 一个 interface 不能包含 constructors、non-public abstract methods，也不能包含除 `public static final`（**constants**）之外的任何 fields。

              - 我们来声明一个包含一些 methods 和一个 constant 的 interface：

              - 
                ~~~
                interface Interface {
                        
                    int INT_CONSTANT = 0; // it's a constant, the same as public static final int INT_CONSTANT = 0
                        
                    void instanceMethod1();
                        
                    void instanceMethod2();
                        
                    static void staticMethod() {
                        System.out.println("Interface: static method");
                    }
                        
                    default void defaultMethod() {
                        System.out.println("Interface: default method");
                    }
                
                    private void privateMethod() {
                        System.out.println("Interface: private method");
                    }
                }
                ~~~
                

              - 稍后我们会深入探讨这些 methods 之间的差异，但现在只需记住它们有不同的 types。

            - Implementing interfaces

              - 一个 class 可以使用 keyword `implements` implement 一个 interface。我们必须为这个 interface 的所有 abstract methods 提供 implementations。

              - 我们来 implement 之前考虑过的那个 interface：

              - 
                ~~~
                class Class implements Interface {
                
                    @Override
                    public void instanceMethod1() {
                        System.out.println("Class: instance method1");
                    }
                
                    @Override
                    public void instanceMethod2() {
                        System.out.println("Class: instance method2");
                    }
                }
                ~~~
                

              - 现在我们可以创建这个 class 的一个 instance 并 call 它的 methods：

              - 
                ~~~
                Interface instance = new Class();
                
                instance.instanceMethod1(); // it prints "Class: instance method1"
                instance.instanceMethod2(); // it prints "Class: instance method2"
                instance.defaultMethod();   // it prints "Interface: default method." It can be overridden
                ~~~
                

              - 注意，我们使用一个 *Interface* 作为新创建 object 的 type。将来，你可以利用 polymorphism，把这个特定 Interface 的 implementation 换成其他某个。

              - 这里 `instance` variable 具有 `Interface` type，不过用 `Class` 来表示它的 type 也是可以的。

              - 
                ~~~
                Class instance = new Class();
                ~~~
                

            - Conclusion

              - 一个 interface 是一种特殊的 class，它不能被 instantiated。interface 的主要思想是 declaring functionality。Interfaces 有助于从具体的 classes 中抽象出来并强调 functionality。它使 software design 更加 reusable 和 clean。应用所谓的 interface-oriented design 是一种 good practice，这意味着你应该依赖 interfaces 而不是 concrete implementations。要 implement 一个 interface，需要使用 keyword `implements`。
