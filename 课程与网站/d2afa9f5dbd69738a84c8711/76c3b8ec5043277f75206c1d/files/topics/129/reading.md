# Runtime type checking

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Building class hierarchies

###### Runtime type checking

            - Runtime type checking

              - 一个 base class 的 variable 总是可以 refer to 一个 subclass 的 object。我们可以在 runtime 确定被 refer 的 object 的 actual type。

              - Java 提供了几种方式来做这件事：

                - `instanceof` operator，它可以用于 testing 一个 object 是否为 specified type；

                - **[java reflection](https://hyperskill.org/learn/step/3571)**，它可以用于 obtain 一个 representing 该 class 的 object。

              - 让我们考虑这些在 runtime check objects 的 types 的方式。

              - 这里有一个 class hierarchy，我们将在 examples 中使用它：

              - 
                ~~~
                class Shape {...}
                
                class Circle extends Shape {...}
                
                class Rectangle extends Shape {...}
                
                ~~~
                

              - 这个 hierarchy 非常简单，classes 的 fields 和 methods 为了清晰而被隐藏。然而，这个 hierarchy 很好地展示了 **"IS-A"** relation。

            - instanceof 这个 keyword

              - [binary operator](https://hyperskill.org/learn/step/3571) `instanceof` 会在一个 object 是某个 particular class 或其 subclass 的 instance 时 returns `true`。

              - base syntax 如下：

              - 
                ~~~
                obj instanceof Class
                ~~~
                

              - 我们创建了下面这些 classes 的几个 instances：

              - 
                ~~~
                Shape circle = new Circle();  // the reference is Shape, the object is Circle
                Shape rect = new Rectangle(); // the reference is Shape, the object is Rectangle
                ~~~
                

              - 让我们确定它们的 types：

              - 
                ~~~
                boolean circleIsCircle = circle instanceof Circle; // true
                boolean circleIsRectangle = circle instanceof Rectangle; // false
                boolean circleIsShape = circle instanceof Shape; // true
                
                boolean rectIsRectangle = rect instanceof Rectangle; // true
                boolean rectIsCircle = rect instanceof Circle; // false
                boolean rectIsShape = rect instanceof Shape; // true
                ~~~
                

              - 所以，`instanceof` operator 允许你确定一个 object 的 actual type，即使它被其 superclass 所 refer。

              - 如你所见，这个 operator 把一个 subclass object 视为 superclass 的 instance：

              - 
                ~~~
                boolean circleIsShape = circle instanceof Shape; // true
                
                ~~~
                

              - **Pay attention,** 所讨论的 object 的 type 应当是 specified class 的 subtype（或该 type）。否则，这个 [statement](https://hyperskill.org/learn/step/3571) 无法被 compiled。

              - 这里有一个 non-compiled example：

              - 
                ~~~
                Circle c = new Circle();
                boolean circleIsRect = c instanceof Rectangle; // Inconvertible types
                ~~~
                

              - 第二行包含 [compile-time error](https://hyperskill.org/learn/step/3571)：**[Inconvertible types](https://hyperskill.org/learn/step/3571)**。

            - instanceof 的 Pattern matching

              - 自 Java 14 起，我们有了针对 `instanceof` operator 的语言增强，作为 preview feature，随后在 Java 16 中被 finalized 并正式 released。在这个 feature 发布之前，它只能 operate with 一个 type——现在它也能 operate with 一个 type pattern。这为我们提供了更精确的 syntax，用于 [type checking](https://hyperskill.org/learn/step/3571)，随后进行 casting 并执行某些 operations。为了弄清它对我们有何用处，让我们先看看没有 [pattern matching](https://hyperskill.org/learn/step/3571) 时的代码：

              - 
                ~~~
                public class PatternMatchingDemo {
                    public static void main(String[] args) {
                        Object obj = " ";
                
                        if (obj instanceof String) {
                            String str = (String) obj;
                
                            if (str.isBlank()) {
                                System.out.println("The variable is empty or contains only a whitespace");
                            }
                        }
                    }
                }
                ~~~
                

              - 这里我们有一个非常简单的 application。如果 `obj` variable 是 `String` class 的一个 instance，我们把它 cast 为 `String` 并执行某个 operation。现在看看使用新 pattern 的 code：

              - 
                ~~~
                public class PatternMatchingDemo {
                    public static void main(String[] args) {
                        Object obj = "";
                
                        if (obj instanceof String str) {
                            if (str.isBlank()) {
                                System.out.println("The variable is empty or contains only a whitespace");
                            }
                        }
                    }
                }
                
                ~~~
                

              - 如果 statement 为 true，`obj` 会被自动 cast 为 `String`，并且它的 value 会被赋给 `str` variable。此外，我们可以把这个 code 与 logical `&&` operator 结合使用：

              - 
                ~~~
                public class PatternMatchingDemo {
                    public static void main(String[] args) {
                        Object obj = " ";
                
                        if (obj instanceof String str && str.length() > 0) {
                            if (str.isBlank()) {
                                System.out.println("The variable contains only a whitespace");
                            }
                        }
                    }
                }
                ~~~
                

              - [logical operator](https://hyperskill.org/learn/step/3571) 右侧的 code 只有在 type checking 返回 true 且 `obj` value 被赋给 `str` pattern variable 时才会被执行。这就是为什么使用 `||` logical operator 的相同 code 无法 compile，因为它不要求 type checking 返回 `true`。

            - 使用 reflection

              - 每个 object 都有一个 method `getClass`，可用于获取一个表示该 class 的 object。我们可以在 runtime 使用 **java reflection** 直接比较由 objects 表示的 classes。

              - 让我们考虑一个 example。这里是一个 `Circle` 的 instance：

              - 
                ~~~
                Shape circle = new Circle();
                ~~~
                

              - 让我们使用 reflection 测试它：

              - 
                ~~~
                boolean equalsCircle = circle.getClass() == Circle.class; // true
                boolean equalsShape = circle.getClass() == Shape.class;   // false
                boolean rectangle = circle.getClass() == Rectangle.class; // false
                ~~~
                

              - 与 `instanceof` operator 不同，这种方法执行严格的 type testing，并且不会把 subclass objects 视为 superclass 的 instances。

              - 还有另一种检查 types 的方法。表示该 class 的 object 有一个 method `isInstance`，它类似于 `instanceof` keyword。

              - 让我们再次测试 object `circle`。

              - 
                ~~~
                boolean isInstanceOfCircle = Circle.class.isInstance(circle); // true
                boolean isInstanceOfShape = Shape.class.isInstance(circle); // true
                boolean isInstanceOfRectangle = Rectangle.class.isInstance(circle); // false 
                ~~~
                

              - 与 `instanceof` operator 类似，这个 method 会把一个 subclass object 视为其 superclass 的 instance。然而，与该 operator 不同，下面的 example 可以成功 compile：

              - 
                ~~~
                Circle c = new Circle();
                boolean circleIsRect = Rectangle.class.isInstance(c); // false
                ~~~
                

              - 你可以使用所描述的任何一种方法来判定所引用 object 的实际 type。

            - 何时使用它

              - 如果你把一个 superclass object cast 为其 subclass，那么如果该 object 具有另一种 type，你可能会得到一个 `ClassCastException`。在 casting 之前，你可以使用本 topic 中我们考虑过的其中一种方法来检查实际 type。

              - 下面的 example 演示了这一点。

              - 
                ~~~
                Shape shape = new Circle();
                
                if (shape.getClass() == Circle.class) {
                    Circle circle = (Circle) shape;
                
                    // now we can process it as a circle
                }
                
                ~~~
                

              - 请记住，程序中大量的 runtime checks 可能表明设计不佳。使用 runtime **polymorphism** 来减少它们。
