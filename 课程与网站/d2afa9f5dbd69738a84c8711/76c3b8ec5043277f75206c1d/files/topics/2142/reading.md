# Sealed classes and interfaces

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Sealed classes and interfaces

            - 在本主题中，我们将讨论**sealed** **classes and interfaces**。这个 feature 允许我们决定哪些 classes 或 interfaces 可以从 base one 派生。

            - 主要思想

              - **Inheritance** 是 OOP programming languages 的支柱之一。它使一个 class 或 interface 能够从另一个 class 或 interface 派生。在此次更新之前，限制仅由 access modifier 设定。任何对 base one 有访问权限的 class 或 interface，只要它没有被设为 **final**（在 classes 的情况下），就可以从它继承。得益于这次更新，现在我们可以确定哪些特定的 classes 或 interfaces 可以这样做。它是通过 `permits` keyword 来设定的。

              - 并不总是必须显式提及 permitted classes 或 interfaces。如果所有 derived classes 和 interfaces 都与 sealed class 或 interface 位于同一个 source file 中，你可以跳过这一步。但如果你这样做，你必须声明 permitted list 中的所有 classes 和 interfaces，否则你将面临 compilation issue。

              - 
                让我们分别看看它在 classes 和 interfaces 中如何工作。这里是一个 sealed class 的示例：

              - 
                ~~~
                public sealed class Shape
                        permits Triangle, Square { }
                
                
                final class Triangle extends Shape { }
                
                final class Square extends Shape { }
                
                ~~~
                

              - 我们将这个 class 标记为 sealed，并提及允许 extend 它的那个/那些 class/classes。

              - 在 named modules 的情况下，如果 derived classes 和 interfaces 位于不同的 packages 中，你应该在 `permits` clause 中显式显示 package path。

              - 
                同样的方法也适用于 interfaces：

              - 
                ~~~
                sealed interface ShapeInterface
                        permits Triangle, TriangleInterface { }
                
                sealed class Shape
                        permits Triangle { }
                
                
                final class Triangle extends Shape implements ShapeInterface { }
                
                non-sealed interface TriangleInterface extends ShapeInterface { }
                ~~~
                

              - 如你所见，这个 mechanism 不仅在 class implements 一个 interface 时有效，在 interface extends 这个 sealed interface 时也有效。

              - 如果一个 class 或 interface 被标记为 `sealed`，它应该至少有一个 subtype，否则应用程序将无法 compile。我们将在下一节中探讨 `non-sealed` modifier。

            - 限制

              - 这个 feature 为 permitted classes 或 interfaces 支持三种 [access modifiers](https://hyperskill.org/learn/step/19707)。它们全部都应该只被标记为这些 modifiers 中的一个。

                - **Final**，它只能与 classes 一起使用。

                - **Sealed**：一个被标记为 sealed 的 permitted class 或 interface 也应该有它的 subtype。

                - **Non-sealed**：带有这个 modifier 的 class 可以被另一个 class extend。同样的规则也适用于 interfaces：它们可以成为其他 classes 和 interfaces 的 base。这个 modifier 的目的是在 sealed hierarchy 中为 extension 开放特殊点，而其他部分则受到限制。

              - 这些 modifiers 不能组合：`final sealed`、`final non-sealed,` 或 `sealed non-sealed` 将导致 compilation issue。
                注意，如果你 extend 这个 permitted class，你仍然会留在最高 base class 的 hierarchy 中。针对它的 type checking 将返回 true。

              - 
                ~~~
                public class SealedDemo {
                    public static void main(String[] args) {
                        RightTriangle triangle = new RightTriangle();
                        boolean isInstance = triangle instanceof Shape;
                
                        System.out.println(isInstance); // true
                    }
                }
                
                sealed class Shape permits Triangle { }
                
                sealed class Triangle extends Shape permits RightTriangle { }
                
                non-sealed class RightTriangle extends Triangle { }
                ~~~
                

              - 同样的逻辑也适用于 interfaces。

            - Sealed 与 records

              - Records 也可以与 `sealed` modifier 一起使用。然而，它们不能从一个 class inherit，因为所有 records 已经隐式 extend `java.lang.Record`，而且 Java 不支持 [multiple inheritance](https://hyperskill.org/learn/step/19707)。因此，records 只能 implement 一个 sealed interface。

              - 
                ~~~
                sealed interface ShapeInterface permits Circle { }
                
                record Circle (double radius) implements ShapeInterface { }
                ~~~
                

              - 由于 records 默认是 final，你在这里不能使用 `sealed` 或 `non-sealed` modifiers。

            - Exhaustive compile-time checking

              - 这个 sealed feature 也给我们带来了 exhaustive compile-time checking。考虑下面的代码：

              - 
                ~~~
                public class SealedDemo {
                    public static void main(String[] args) {
                        Triangle triangle = new Triangle();
                        System.out.println(printType(triangle));
                    }
                
                    public static String printType(Shape shape) {
                        if (shape instanceof Triangle) return "The shape is a triangle";
                        else if (shape instanceof Square) return "The shape is a square";
                        else throw new IncompatibleClassChangeError();
                    }
                }
                
                sealed class Shape
                        permits Triangle, Square { }
                
                final class Square extends Shape { }
                final class Triangle extends Shape { }
                ~~~
                

              - 这个 compiler 不知道如何检查是否所有 subtypes 都包含在 `if` block 中，但 switch 的新 pattern matching feature 更聪明，并且如果执行了对所有 subtypes 的检查，就不需要 `default` case label。此外，如果你没有覆盖任何 subtype，它可以 warn [type checking](https://hyperskill.org/learn/step/19707)。

              - Sealed 和 non-sealed classes 可以是 abstract，并且 permit abstract subclasses。

              - 
                ~~~
                public abstract sealed class Shape permits Triangle, Square {
                    public static void main(String[] args) {
                        Triangle triangle = new Triangle();
                
                        System.out.println(printShapeType(triangle)); // The shape is a triangle
                    }
                
                    public static String printShapeType(Shape shape) {
                        return switch (shape) {
                            case Triangle t -> "The shape is a triangle";
                            case Square s -> "The shape is a square";
                        };
                    }
                }
                
                final class Triangle extends Shape { }
                
                final class Square extends Shape { }
                ~~~
                

              - 上面的代码将 compile 并 print `The shape is a triangle`，没有任何问题。

            - Conclusion

              - 这个 topic 向你介绍了一个 Java feature，它帮助我们设计更精确的 code hierarchy。多亏了它，你将对你的 code 有更多 control，并提高它的 security level。起初使用这个 feature 构建 applications 可能看起来不寻常，但随着时间的推移和一些适当的练习，你一定会学会如何利用它为你所用。
