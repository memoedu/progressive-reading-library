# Modules

## Computer science

### Programming languages

#### Java

##### Code organization

###### Source structure

###### Modules

        - Java 9 引入了 Java modules，以将大型应用程序分解为更小、更易管理的 chunks。不幸的是，当 codebase 在规模上增长时，一些事情必然会发生。首先，如果你尝试手动进行 [dependency management](https://hyperskill.org/learn/step/15647) 会变得非常困难。此外，你的应用程序的 size 开始 balloon。这些事情会使大型 codebase 不同部分之间的 interaction 复杂化。由于没有 foolproof 的方式来 enforce 对 classes 的 private access，在大型应用程序的遥远部分工作的 developer 可能对他们的 code 做一些 changes，并无意中在你的 code 中造成 breaking changes。**Java Platform Module System**（JPMS）是 Java 9 解决这些问题的尝试。

        - Packages VS modules

          - 由于 packages 和 modules 有很多共同之处，一开始可能很难看出它们之间的区别。可以这样想。**Packages** 将相关的 classes 分组。通常，它们只是你 source directory 中的 folders。引入它们是为了将相关的 classes 保持在一起，但它们还服务于区分同名 classes 的额外目的。将 package name 前置到 class 是消除任何 ambiguity 的简单方法。Packages 从最开始就存在于 Java 中。

          - 关于 Java packages 需要记住的另外两点（我们将在后续章节中看到它们如何相关）：

            - Packages 不能自行 deploy。它们包含应用程序的 source code，但应用程序仍然需要 JRE 来运行它。

            - package 中的 classes 可以通过 reflection 访问，即使这些 classes 被声明为 private。

          - 至于 Java **modules**，将它们视为你放入 packages 的大盒子是有帮助的。如果这些 packages 相似，或者如果它们因为贡献于一个 functionality 而在逻辑上属于一起，它们可以被捆绑到一个 Java module 中。事实上，从 Java 9 开始，Java Platform API 已被拆分为单独的 modules，而不是一个单一的 *.jar* 文件。

        - Application size

          - 因为 Java Platform API 现在被分解为 modules，你的应用程序只需要包含你使用的 API 的 modules 中的 class files。这有一个可爱的副作用，即缩小你编译后的 program file size，使得在资源有限的计算机（embedded systems、mobile devices、RaspberryPi 等）上使用 Java programs 变得容易得多。

          - 虽然这超出了本主题的范围，你甚至可以将 JRE 打包到你的 module 中，使其成为一个 [independent executable](https://docs.oracle.com/javase/9/deploy/self-contained-application-packaging.htm#JSDPG592) 文件，不需要用户安装 Java 即可运行它。

        - Encapsulation

          - Java modules 还引入了一些新方法，用于选择 module 的哪些部分让其他 developers 看到其 class files，以及哪些部分被完全 encapsulated，就像它们是一个 black box 一样。因此，module system 使得将 programs 构建为松散耦合的 modules 的集合成为可能。这样，大型程序中某一个特定 module 的 developers 别无选择，只能与其他 modules 的 developers 好好相处，管好自己的手，只在 API level 上与其他 modules 交互。

          - 当 developers 为他们的 program 提供 interface 但保持 internals 隐藏时，更新他们的 codebase 通常更容易。Users 和其他 developers 不需要知道它在内部是如何结构的，也就是说，它的 implementation。他们只需要理解对他们可见的外部 interface 如何工作。

          - 同样，当 developers 提供 interface 但限制对 implementation 的 access 时，这允许他们优化、更新甚至完全重写 implementation。只要 interface 仍然按预期工作，任何使用此 module 作为 dependency 的 program 仍将工作。

          - 此时，你可能在想：我们不是一直可以在 Java 中这样做吗？这怎么是一个新 feature？从技术上讲，是的，你可以设计一个以这种方式使用的应用程序，但问题在于 developers 无法 enforce implementation 的 encapsulation。其他 developers 总是可以使用 reflection 访问 internals，即使它们被声明为 private。所以 Java modules 改变了游戏规则，使得应用程序 developers 不需要信任其他 developers 使用他们的 interface 而不乱动 internals。相反，他们现在可以锁住他们选择的 implementation 的任何部分。

        - Dependency management

          - Java modules 必须包含一个 Module Descriptor 文件，其标题为 module-info.java。虽然它包含一些明显的数据，如 module 的 name、它提供的 services 以及它消费的 services，它还指定了一些更有针对性的信息。[Oracle ](https://www.oracle.com/corporate/features/understanding-java-9-modules.html)这样总结它们：

            - module 的 dependencies（也就是说，此 module 依赖的其他 modules）；

            - 它明确提供给其他 modules 的 packages（module 中的所有其他 packages 对其他 modules 隐式不可用）；

            - 它允许 reflection 到哪些其他 modules*。*

          - modules 可以 depend on 其他 modules，这是合理的，但现在 developers 必须明确说明他们的 module 中哪些 packages 可供其他 modules 使用。最好的一点是，developers 现在还可以选择哪些其他 modules 可以通过 reflection 访问它。

          - 正如我们在 introduction 中提到的，需要跟踪的 dependencies 越多，就越有可能有人意外遗漏其中一些，或者出现 dependency versions 之间的 conflicts。虽然 developers 确实经常使用 Maven 和 Gradle 这样的 build tools 来 manage dependencies，但在 Java modules 出现之前，Java 内部没有任何东西能在这方面提供帮助。例如，JVM 直到程序实际尝试使用某个 class file 时才会检测到它缺失。然而，从 Java 9 开始，JVM 会在 startup 时检查 dependency graph，并在任何 dependencies 缺失时 throw 一个 error。

        - Modules in action

          - 我们将创建一个名为 `myModuleName` 的基本 module。我们 module 的名称必须唯一。这就是为什么你经常看到 packages 和 modules 的名称前都加上公司 domain 作为前缀。例如，如果你的 module 名为 `JsonUtil`，那么世界上很可能已经有人使用过这个名称，或者将来会尝试使用它。但如果你改用 `com.myCompany.JsonUtil`，你很可能就是安全的。

          - 我们从一个名为 `module-info.java` 的 java file 开始，它被放在该 module 的根 source directory 中。在这个 file 中，`module` 这个词后面跟着我们 module 的名称和一对 curly braces。

          - ![](../../media/310251cdd17cd945ae73d22c5ff3185e9c25d1e850fa899fdf0a8b0394d2035e.png)

          - 一个带有通用公司 domain 的空 module declaration 会像这样：

          - 
            ~~~
            module com.myCompany.myModuleName {
            
            }
            
            ~~~
            

          - 我们可以在这个 declaration 内使用 `requires` 来 declare 我们 module 的 dependencies。如果我们的 module 使用 JavaFX 来实现其 GUI，它 `requires` 相应的 JavaFX modules。在这个例子中，我们把 `javafx.graphics` module 添加到我们的 `module-info.java` 中。当然，`javafx` 中还有其他 modules，但我们只取我们需要的那个。

          - 
            ~~~
            module com.myCompany.myModuleName {
                requires javafx.graphics;
            }
            ~~~
            

          - 如果我们想让我们 module 的某些部分可供其他 modules 使用，就必须使用 `exports` keyword 显式地这样做。

          - 
            ~~~
            module com.myCompany.myModuleName {
                exports com.myCompany.myModuleName;
            }
            ~~~
            

          - 只有被提到的特定 packages 才会被提供。要访问某个 package 的 child packages，你需要显式地 `export` 它们。例如，其他 modules 现在可以访问 base package `com.myCompany.myModuleName`，但它们无法访问 `com.myCompany.myModuleName.util`。

        - Example program

          - 假设你想构建一个由两个 modules 组成的 program。一个 module 将是 [main module](https://hyperskill.org/learn/step/15647)，另一个将作为 dependency 添加到它。你创建了一个 super utilities 的 module，它可能彻底改变世界，但你只希望其他 modules 能够使用它的 `baseUtilities` package。`baseUtilities` package 应该能够访问其他 classes 来完成它的工作，但其他任何人都无法访问它们。要做到这一点，我们只需要 export 我们想共享的那个 package。

          - 
            ~~~
            module com.myCompany.superUtilities {
                exports com.myCompany.superUtilities.baseUtilities;
            }
            ~~~
            

          - `baseUtilities` package 有一个名为 `SuperOptimizer` 的 class，我们想在 program 中使用它。

          - 
            ~~~
            package com.myCompany.superUtilities.baseUtilities;
            
            public class SuperOptimizer {
            
            }
            ~~~
            

          - 我们 program 的 main module 是 `com.myCompany.WorldChanger`。只有能够访问 `SuperUtilities` module，它才能改变世界，因此我们需要把它添加为 dependency。既然这样，我们也把我们的 module export 出去，这样其他人也能在他们的 programs 中使用它。

          - 
            ~~~
            module com.myCompany.worldChanger {
                requires com.myCompany.superUtilities;
                exports com.myCompany.worldChanger;
            }
             
            
            ~~~
            

          - 请注意，虽然从 module 中 export packages 时你必须尽可能具体，但你可以 import 整个 module 而不指定任何 packages。当然，你只能获得在该 module 的 `module-info.java file` 中的 `exports` statement 里被具体提到的那些 packages 的访问权限。

          - 现在我们可以编写我们的 Java program 了。

          - 
            ~~~
            package com.myCompany.worldChanger;
            
            import com.myCompany.superUtilities.baseUtilities.SuperOptimizer;
            
            public class WorldChangerImpl {
            
                public static void main(String[] args) {
            
                    SuperOptimizer so = new SuperOptimizer();
                    // rest of code
            }
            ~~~
            

        - Conclusion

          - 在本主题中，我们学习了 Java modules 如何通过在 startup 时检查所有 dependencies 来帮助我们进行 dependency management，而不是等到 runtime 中它们被使用时才检查。Java modules 还帮助 developers 更好地控制谁可以访问他们代码的不同部分。这有助于 privacy，但也允许 developers 在幕后做出更实质性的更改，而不必担心破坏他人的代码。由于 JDK 本身由 modules 组成，我们还可以只使用我们需要的那些 modules 来缩小 applications 的大小。现在，让我们通过一些练习来动手实践吧！
