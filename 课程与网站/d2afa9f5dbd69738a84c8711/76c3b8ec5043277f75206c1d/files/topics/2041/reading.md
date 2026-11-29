# Passing arguments to method

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Passing arguments to method

        - 在这个 topic 中，我们将讨论 programming languages 的一个重要 feature，它对每个 programmer 来说都是必须的：你将了解 JVM 如何 passes arguments 给一个 method。这个 topic 将基于 practical examples，我们强烈建议你自己编写并执行所有 code。

        - 简要概述

          - 在使用 Java 时，你应当了解两种 passing an argument 给一个 method 的 mechanisms。它们是：

            - **Pass-by-value。** 这种 approach 用于 passing primitive data types。在这种情况下，我们 pass 一个 variable value 的 copy，无论这个 copy 发生什么，都不会影响原来的 [variable](https://hyperskill.org/learn/step/18747) value。

            - **Pass-by-reference**。这个稍微复杂一些。事实上，Java 并不以纯粹的形式实现这种 approach。我们不是 passing 一个 reference 给一个 object，而是 pass 一个 reference 的 copy。也就是说，我们**pass a reference by value**。它用于 reference types。在这种 approach 中，一个 method 获得对 object 的访问权，并且可以改变它的 state。

          - 如果这些 approaches 背后的想法对你来说仍然有些模糊，不要担心。我们将在接下来的部分中探讨它们两者。

        - Passing primitive types

          - 正如我们在上一节中提到的，Java 中的 [primitive types](https://hyperskill.org/learn/step/18747) 是 passed by value。现在是时候看看它在实践中如何工作了：

          - 
            ~~~
            public class PassArgumentsDemo {
                public static void main(String[] args) {
                    int javaReleaseYear = 1995;
            
                    // num = copy of javaReleaseYear value
                    increment(javaReleaseYear);
            
                    System.out.println(javaReleaseYear); // 1995
                }
            
                public static void increment(int num) {
                    num++;
                }
            }
            ~~~
            

          - 在这个简单的 example 中，你可以理解 pass-by-value mechanism 如何工作。`javaReleaseYear` variable value 的一个 copy 被创建并 assigned 给 `num` variable。因此，无论 `num` value 在 `increment(int num)` method 内部如何变化，它都不会影响 `javaReleaseYear` value。

        - Passing reference types

          - 要理解这种 approach，我们必须更深入地挖掘。首先，让我们理解什么是 reference。当我们创建一个 object 时，它被存储在 heap 中，并在 memory 中有它的 physical address。在某些 languages 中，例如在 C++ 中，可以将这个 address 存储在一个 variable 中。让我们想象这样一个 object：`Object obj = new Object()`。在这种情况下，`obj` variable 将存储所创建 object 的 physical address。在 C++ 中，这样的 variables 被称为 **pointers**。

          - 在 Java 中，我们不会将 object 的 physical address 存储在 variable 中——reference 为我们做这件事。Variables 被 assigned 存储 object addresses 的 references。因此，reference type variables 存储的是 reference 而不是 value，value 被复制并 passed 给 method。这就是为什么当 passing 一个 reference type 时，我们可以访问 object 并可以改变它的 state：我们拥有一个存储 object 的 physical address 的 reference 的 copy。
             让我们进入实践。首先，我们将创建一个带有单个 field 和必要 class members 的 class。
             

          - Further in the theory section and in practical tasks, we will use the `ProgrammingLanguage` class from the code below.

          - 
            ~~~
            class ProgrammingLanguage {
                private int releaseYear;
            
                public ProgrammingLanguage(int releaseYear) {
                    this.releaseYear= releaseYear;
                }
            
                public int getReleaseYear() {
                    return releaseYear;
                }
            
                public void setReleaseYear(int releaseYear) {
                    this.releaseYear = releaseYear;
                }
            }
            ~~~
            

          - 我们将为 `releaseYear` field 设置初始值，并在之后改变它：

          - 
            ~~~
            public class PassArgumentsDemo {
                public static void main(String[] args) {
                    ProgrammingLanguage java = new ProgrammingLanguage(1995);
                    System.out.println(java.getReleaseYear()); // 1995
            
                    // language = copy of java reference to the object
                    updateReleaseYear(java, 2011);
            
                    System.out.println(java.getReleaseYear()); // 2011
                }
            
                public static void updateReleaseYear(ProgrammingLanguage language, int year) {
                    language.setReleaseYear(year);
                }
            }
            ~~~
            

          - 在这个 example 中，我们可以看到上面描述的行为：我们将一个 `ProgrammingLanguage` type variable passed 给 method，`language` variable 收到了 `java` variable object reference 的一个 copy，并能够改变 instance variable `releaseYear` value。
             
             

          - `String` and all wrapper classes are reference types but passing them as an argument will not change the original value since they are all immutable classes.

          - 在这样的 examples 中，重要的是要考虑一个细节。当我们 passed 一个 `ProgrammingLanguage` type object 时，我们能够改变它的 field 的 value。但是，如果我们把这个 field 单独 passed 给 method 呢？

          - 
            ~~~
            public class PassArgumentsDemo {
                public static void main(String[] args) {
                    ProgrammingLanguage java = new ProgrammingLanguage(1995);
                    System.out.println(java.getReleaseYear()); // 1995
            
                    updateReleaseYear(java.getReleaseYear(), 2011);
            
                    System.out.println(java.getReleaseYear()); // 1995
                }
            
                public static void updateReleaseYear(int actualReleaseYear, int year) {
                    System.out.println(actualReleaseYear); // 1995
            
                    actualReleaseYear = year;
            
                    System.out.println(actualReleaseYear); // 2011
                }
            }
            ~~~
            

          - 当然，`releaseYear` 是一个 instance variable，但我们不是通过它所在的 object 来 pass 它。相反，我们直接将它作为一个 primitive type variable 来 pass，所以它是使用 **pass-by-value** mechanism 像 primitive type 一样被 passed 的。
             请记住，你不能改变或移除 reference 所存储的 physical address。看看这个 code sample：

          - 
            ~~~
            public class PassArgumentsDemo {
                public static void main(String[] args) {
                    ProgrammingLanguage java = new ProgrammingLanguage(1995);
                    System.out.println(java.getReleaseYear()); // 1995
            
                    referenceDemo(java, 2011);
            
                    System.out.println(java.getReleaseYear()); // 1995
                }
            
                public static void referenceDemo(ProgrammingLanguage language, int year) {
                    System.out.println(language.getReleaseYear()); // 1995
            
                    language = new ProgrammingLanguage(year);
            
                    System.out.println(language.getReleaseYear()); // 2011
                }
            }
            ~~~
            

          - 在 method main 内部，我们创建了一个 object，它的 physical address 存储在一个 reference 中（我们称它为 `ref#1`），并将它 assigned 给 `java` variable。在 method `referenceDemo` 内部，我们创建了一个新的 object，它的 physical address 由另一个相应命名为 `ref#2` 的 reference 存储。我们没有改变 `ref#1` 所存储的 address：这是不可能的。因此，在创建新的 object 之后，在该 method 内部，`language` variable 与 `java` variable 没有任何共同之处。

        - 结论

          - 在这个 topic 中，我们讨论了一个每个 developer 都应该知道的非常重要的 mechanism。请注意，在 Java 中我们只使用 **pass-by-value**，尽管我们有一个为 reference types 提供 **pass-by-reference** 效果的 mechanism。使用我们提供的 samples 进行练习，做一些改变并运行你的 code——它将帮助你掌握这个 topic。
             如果你对 pointers 感到好奇，我们鼓励你做一些研究。我们建议你搜索关于 C++ 中 **pointers** 和 **references** 之间区别以及 **pass-by-pointer** approach 的信息。
