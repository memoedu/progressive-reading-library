# Grouping classes with packages

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Grouping classes with packages

            - 大型 Java 项目有很多 classes，如果它们存储在同一个 directory 中，就很难管理。 **Packages** 提供了一种机制，用于将 classes 在同一个 [grouping](https://hyperskill.org/learn/step/3621) 到同一个 [module](https://hyperskill.org/learn/step/3621)（或 package）中。在本主题中，你将学习如何使用它们来更好地 systemize 你的 classes，并保持你的 app 整洁。

            - packages 的基础知识

              - packages 有很多优点，例如，它们允许我们：

                - 将相关的 classes group 在一起，这使得更容易找出某个 class 在哪里；

                - 避免 conflicting class names；

                - 用 [access modifiers](https://hyperskill.org/learn/step/3621) 控制对 classes 和 members 的访问。

              - 根据命名约定，package names 总是小写，例如：

              - 
                ~~~
                model
                collection
                utils
                ~~~
                

              - 一个 package 可以包含其他 packages，整个结构类似于文件系统中的 directories。这里有一个示例项目，包含一个简单的 packages 和 classes 树。

              - ![](../../media/5f579860a20adedfede7098376f30a51275457ff6bb8469dfefd350add92ac84.png)

              - 在树的顶部，有一个 directory `src`。这是 source root directory。在这棵树中，class `User` 的 full name 是 `org.company.webapp.data.User`。

              - 你可以使用以下代码输出 full name：

              - 
                ~~~
                System.out.println(User.class.getName()); // org.company.webapp.data.User
                ~~~
                

              - 在 package 内声明的 classes 在文件顶部有一个特殊 keyword `package`。

              - 
                ~~~
                package org.company.webapp.data;
                
                public class User {
                }
                ~~~
                

            - 避免 conflicting class names

              - 当你使用 external libraries 时，两个 classes 可能具有相同的 name。packages 允许我们避免 class names 的冲突，因为 full class name 包含 package name。因此，即使来自不同 packages 的两个 classes 具有相同的 name，它们的 full names 也会不同。当然，前提是 package names 之间没有冲突。

              - 为了避免创建与其他 public packages 同名的 packages，通常建议以你公司（或其他组织）的反向域名开始你的 package hierarchy，例如：

              - 
                ~~~
                org.company
                org.hyperskill
                net.labs
                ~~~
                

            - Importing classes

              - 如果两个 classes 位于同一个 package 中，在一个 class 内使用另一个 class 没有问题。如果不是这种情况，并且这些 classes 位于不同的 packages 中，你需要编写一个 import statement 才能在一个 class 内使用另一个 class。import statement 由 keyword `import` 定义。

              - 这里有一个示例：我们在不同的 packages 中有两个 public classes：

              - 
                ~~~
                org.hyperskill.java.packages.theory.p1.A
                org.hyperskill.java.packages.theory.p2.B
                ~~~
                

              - 要在 class `A` 内使用 class `B`，我们应该使用一个 import statement。

              - 
                ~~~
                package org.hyperskill.java.packages.theory.p1;  // current package
                
                import org.hyperskill.java.packages.theory.p2.B; // it's required to use the import
                
                public class A {
                
                    public static void method() {
                
                        B b = new B();
                    }
                }
                ~~~
                

              - 如果 package declaration 和 import statements 都存在，package 必须位于所有 imports 之前！否则，我们会得到一个 compilation error。

              - 可以从一个 package 中 import 所有 classes，要做到这一点，我们需要在 import statement 中写 `*` 而不是特定的 class name。

              - 
                ~~~
                import org.hyperskill.java.packages.theory.p3.*; // import all classes from the package
                ~~~
                

              - 不要过于频繁地这样做，在某些情况下这被视为一种 bad practice，并且可能破坏你的 program 与 Java 新版本的 compatibility。[这里有一个有趣的讨论](https://stackoverflow.com/questions/147454/why-using-a-wild-card-with-a-java-import-statement-bad)，关于这类 statements。

              - 如果两个 classes 属于同一个 package，你不需要将它们互相 import。

              - 有一种方法可以在不使用 import statement 的情况下使用另一个 package 中的 class。在这种情况下，你应该写 full class name（包括 full package path），而不是 class 本身的 name（short name）。这就是我们如何在不先显式 import 的情况下使用 `Scanner` class：

              - 
                ~~~
                java.util.Scanner scanner = new java.util.Scanner(System.in);
                java.util.Date now = new java.util.Date();
                ~~~
                

              - 让我们用下面的例子来完善关于 package 内部 classes 的 access 的信息：

              - ![](../../media/3888298f711db0ef686391d86ab637c1b9d0b0db8a4038abae3e102fa6a9901e.png)

              - classes `City` 和 `Area` 位于同一个 subpackage `state` 中，所以你可以在另一个 class 内部用 **short name** 使用其中一个 class。对于 subpackage `territory` 中的 classes `Urban` 和 `Rural` 也是如此。

              - 如果你想在 subpackage `state` 的 class 内部使用 subpackage `territory` 的任何 class，或者反过来，你需要写这个 class 的 **full name**、**import** **the class,** 或者 import 整个 subpackage。此外，如果你想在 package `country` 的 class `Republic` 内部使用 subpackages `state` 或 `territory` 中的 classes，或者反过来，你也需要写 **full name** 或 **import** **the class**。即使这些 packages 位于同一个 root package 中（这里是 package `country`），也应该这样做。

            - Importing standard classes

              - importing standard classes 和 custom classes 之间没有区别，例如，许多 Java developers 使用 `java.util.Scanner` 来处理 standard input/output。在他们的 programs 中，他们包含以下 import：

              - 
                ~~~
                import java.util.Scanner;
                ~~~
                

              - 在这之后，我们可以像上面的例子那样创建 `Scanner` class 的一个 instance，并在我们的 programs 中使用它。

              - 尽管我们必须 import 大多数 packages 才能使用它们的 classes，但有一个 Java package 总是被自动 import，即 `java.lang`。这个 package 包含许多广泛使用的 classes，例如 `String`、`System`、`Long`、`Integer`、`NullPointerException` 等。

            - Static imports

              - 我们也可以 import 一个 class 内部的 [static members](https://hyperskill.org/learn/step/3621)（methods 和 fields）。如果我们在 import statement 中写一个 asterisk `*`，那么在 invoking [static methods](https://hyperskill.org/learn/step/3621) 或 reading [static fields](https://hyperskill.org/learn/step/3621) 之前，我们不需要写被 import 的 class name。

              - 这里有一个关于 class `Arrays` 的 [static import](https://hyperskill.org/learn/step/3621) 的例子，这个 class 包含许多用于 processing arrays 的有用 methods。

              - 
                ~~~
                package org.hyperskill.java.packages.theory;
                
                import static java.util.Arrays.*; // instead of the statement "import java.util.Arrays;"
                
                public class Main {
                
                    public static void main(String[] args) {
                        int[] numbers = { 10, 4, 5, 47, 5, 12 }; // an array
                
                        sort(numbers); // instead of writing Arrays.sort(...)
                
                        int[] copy = copyOf(numbers, numbers.length); // instead of writing Arrays.copyOf(...)
                    }
                }
                ~~~
                

            - Default package

              - 如果我们在定义 class 之前不写 package statement，它将被放入 **default package** 中。这个 package 有一个很大的缺点——位于这里的 classes 不能被 import 到位于 named packages 内部的 classes 中。

              - 下面的 class 不能在位于 packages 内部的 class 中使用，因为没有 package declaration。

              - 
                ~~~
                // no package declaration
                
                public class Person {
                    String firstName;
                    String lastName;
                }
                ~~~
                

              - 不要将 **default package** 用于真实 applications。对于简单的教育性 applications（如 "Hello world"）来说这完全没问题，但更复杂的 projects 最好放在 named packages 中。

            - Conclusion

              - Packages 是 OOP projects 的一个非常有用的工具。它们让我们能更好地组织 source code，并使它更易于 maintainable。这对于可能由数千个 classes 组成的大型 projects 非常重要。Packages 对于避免 conflicting class names 也非常有帮助，因为 full class name 包含整个 package 的 path。如果我们对 package 本身的命名小心谨慎，就不应该有任何 conflicts！

              - 另一件事是，packages 会影响 classes 和 class members 彼此之间的 visibility。这意味着我们应该牢记 imports、static members 和 default package。

              - 即使对于小型应用程序，创建 packages 也是为你未来伟大项目进行的绝佳训练！
