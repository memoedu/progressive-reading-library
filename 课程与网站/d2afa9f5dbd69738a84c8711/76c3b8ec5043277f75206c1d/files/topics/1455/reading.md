# Reducing boilerplate code with Lombok

## Computer science

### Programming languages

#### Java

##### Code organization

###### Code style

###### Reducing boilerplate code with Lombok

        - [Project Lombok](https://projectlombok.org/) library 提供了额外的 Java annotations，它们让你的 code 更少 verbose。对 Java 语言的批评之一一直是它需要如此多的 boilerplate code——也就是说，许多重复的 code 片段，变化极小。这个批评并非完全不公平。然而，Project Lombok 通过减少一些最常见的、堵塞我们 codebases 的 boilerplate code，提供了一个方便的解决方案。

        - 结果是：一个简洁的 codebase 写起来花更少时间，读起来容易得多，也更不容易出现 bugs。借助现代 IDEs，我们写 code 的速度已显著加快（如果你还没试过，看看 IntelliJ 中的 [*Generate Code*](https://www.jetbrains.com/help/idea/generating-code.html)）。但 code generation 快捷方式做不到的一件事，是让我们的 code 大幅变短。于是 Project Lombok 登场。

        - 安装 Project Lombok

          - 安装 Project Lombok 就像把它添加为 [Maven](https://projectlombok.org/setup/maven) 或 [Gradle ](https://projectlombok.org/setup/gradle)dependency 一样简单。

          - 对于 Maven，你只需打开你的 *pom.xml* 文件，并把 dependency 粘贴到 `<dependencies>` tags 之间。得到的部分应该看起来像这样：

          - 
            ~~~
            <dependencies>
                <dependency>
                    <groupId>org.projectlombok</groupId>
                    <artifactId>lombok</artifactId>
                    <version>1.18.20</version>
                    <scope>provided</scope>
                </dependency>
            </dependencies>
            ~~~
            

          - 如果你使用 Gradle 作为 build tool，你只需把 Lombok dependency 添加到你的 *build.gradle* 文件。添加 dependency 时你有两个选项，取决于你使用 Groovy 还是 Kotlin 来写 build scripts。你不必理解其中的区别就能使用 Lombok，只需注意语法上有一个微小的变化。

          - 使用 Groovy，它应该看起来像这样：

          - 
            ~~~
            dependencies {
                compileOnly 'org.projectlombok:lombok:1.18.20'
                annotationProcessor 'org.projectlombok:lombok:1.18.20'
            
                testCompileOnly 'org.projectlombok:lombok:1.18.20'
                testAnnotationProcessor 'org.projectlombok:lombok:1.18.20'
            }
            
            ~~~
            

          - 或者直接使用一个做同样事情的 gradle plugin：

          - 
            ~~~
            plugins {
                id "io.freefair.lombok" version "6.0.0-m2"
            }
            ~~~
            

          - 使用 Kotlin，几乎一样：

          - 
            ~~~
            dependencies {
                compileOnly("org.projectlombok:lombok:1.18.20")
                annotationProcessor("org.projectlombok:lombok:1.18.20")
            
                testCompileOnly("org.projectlombok:lombok:1.18.20")
                testAnnotationProcessor("org.projectlombok:lombok:1.18.20")
            }
            
            ~~~
            

          - 另外，看看另一种方式：

          - 
            ~~~
            plugins {
                id("io.freefair.lombok") version "6.0.0-m2"
            }
            ~~~
            

          - 下一步是把 Lombok 与 IDE 集成。IntelliJ IDEA 在 Project Lombok 的 [setup](https://projectlombok.org/setup/intellij) 网页上有简短说明。最新版本的 IntelliJ 不再需要 plugin 就能使用 Lombok。

        - @Data——统御一切的 annotation

          - 在深入 Lombok 背后的理论之前，让我们直接对比一个用标准 Java 方式写的 class，以及随后用 Lombok annotations 写的同一个 class。我们有一个 `Dog` class，它有四个 fields：name、breed、age 和 color。我们将创建 default 和 all-arguments constructors、每个 field 的 getters 和 setters、一个可读的 `toString()` method，以及自定义的 `hashCode()` 和 `equals()` methods。

          -  All of this boilerplate can be auto-generated from the fields using the *alt-insert* shortcut in IntelliJ 

          - 
            ~~~
            public class Dog {
                String name;
                String breed;
                int age;
                String color;
            
                public Dog(String name, String breed, int age, String color) {
                    this.name = name;
                    this.breed = breed;
                    this.age = age;
                    this.color = color;
                }
            
                public Dog() {}
            
                public String getName() {
                    return name;
                }
            
                public void setName(String name) {
                    this.name = name;
                }
            
                public String getBreed() {
                    return breed;
                }
            
                public void setBreed(String breed) {
                    this.breed = breed;
                }
            
                public int getAge() {
                    return age;
                }
            
                public void setAge(int age) {
                    this.age = age;
                }
            
                public String getColor() {
                    return color;
                }
            
                public void setColor(String color) {
                    this.color = color;
                }
            
                @Override
                public String toString() {
                    return "Dog{" +
                            "name='" + name + '\'' +
                            ", breed='" + breed + '\'' +
                            ", age=" + age +
                            ", color='" + color + '\'' +
                            '}';
                }
            
                @Override
                public boolean equals(Object o) {
                    if (this == o) return true;
                    if (o == null || getClass() != o.getClass()) return false;
            
                    Dog dog = (Dog) o;
            
                    if (age != dog.age) return false;
                    if (!name.equals(dog.name)) return false;
                    if (!breed.equals(dog.breed)) return false;
                    if (!color.equals(dog.color)) return false;
            
                    return true;
                }
            
                @Override
                public int hashCode() {
                    int result = name.hashCode();
                    result = 31 * result + breed.hashCode();
                    result = 31 * result + age;
                    result = 31 * result + color.hashCode();
                    return result;
                }
            }
            ~~~
            

          - 无论你怎么看，那一大堵 code 都是一团乱麻。让我们只用 Project Lombok 的 3 annotations 重写它。

          - `@Data` annotation 完成了大部分工作，但我们可以加入 `@NoArgsConstructor` 和 `@AllArgsConstructor`，给我们多几个 constructors 备用，以防我们需要它们：

          - 
            ~~~
            @Data
            @AllArgsConstructor
            @NoArgsConstructor
            class Dog {
                String name;
                String breed;
                int age;
                String color;
            }
            ~~~
            

          - 好多了，对吧？

        - 底层原理

          - 那么 Lombok 是如何实现这种近乎奇迹般的 code 体积缩减的？嗯，它比你想的要简单。

          - 我们（希望）已经知道 IDEs 可以为我们生成所有这些 boilerplate code，只要我们提供 class declaration 及其 fields。但不是立即写出 boilerplate code，而是仿佛这些 annotations 向 IDE 发出信号，等到 compile time 再生成它们。这样，我们在需要时就有了所有的 getters、setters、hashCode、equals 和 toString methods，但我们不必事先写它们，甚至不必看它们。这就是 Lombok annotations 的力量。

          - 再深入一点，Lombok annotation processor 实际上读取这些 annotations 并为它们 precompiles bytecode。Java 对 annotations 有三种不同的 [retention policies](https://hyperskill.org/learn/step/13983)，它们决定这些 annotations 在被丢弃之前会在 code 中保留多久。Lombok annotations 的 retention policy 是 `RetentionPolicy.Source`，这意味着这些 annotations 只需存在于 source code 中。一旦 [source code](https://hyperskill.org/learn/step/13983) 被 compiled，`.class` files 就已经包含 Lombok 为我们生成的所有信息，因此这些 annotations 现在就是多余的。

          - 我们已经讲过，boilerplate 是在 compilation process 期间生成的，并且只出现在 `.class` files 中，而不是 `.java` 中。这意味着当你写代码时，所有 boilerplate constructors/methods 对你来说都是不可用的。

          - 
            ~~~
            @Data
            class Product {
                private String name;
                private int price;
            }
            
            class Main {
                public static void main(String[] args) {
                    Product p = new Product();
                    p.setName("bread"); // IDE highlihts setName, because it knows nothing about it
                }
            }
            ~~~
            

          - IDE 会用一条消息高亮上面的代码：*Cannot resolve method 'setName' in 'Product'.* 发生这种情况是因为 IDE 处理的是 `.java` code。不存在 `setName` method，它会在 compilation 时稍后生成。所描述的问题并不是关键问题。你仍然可以直接使用 Maven 或 Gradle 来 compile 并 run 这段代码。然而，这个问题带来了不便，并拖慢了开发。这就是我们添加一个特殊 IDE plugin 的原因，它会以交互方式为 IDE 生成 Lombok boilerplate，而无需等待 compilation。

          - 我们已经使用过 3 Lombok notations，但让我们深入并明确地探索它们。`@Data` annotation 威力相当大，因为它是另外五个 annotations 的简写。它们包括 `@ToString`、`@EqualsAndHashCode`、`@Getter` 作用于所有 fields、`@Setter` 作用于所有 non-final fields，以及 `@RequiredArgsConstructor`。让我们简要探索每一个。

          - `@ToString` annotation 为我们提供了一个 `toString()` method，它返回一个格式良好的 String，其中包含所有 fields。假设你想创建一个 `Dog`，于是你创建了一只四岁的黑色 Border Collie，名叫 Ralph，那么 `toString()` method 会返回一个像这样的 String：

          - 
            ~~~
            Dog { name = 'Ralph', breed = 'Border Collie', age = 4, color = 'black' }
            ~~~
            

          - `@EqualsAndHashCode` annotation 不言自明，前提是你理解 `Object` class 的 `hashCode()` 和 `equals()` methods。简而言之，它们允许你根据对象的 fields 的值来比较你 class 的对象，而不是只检查它们是否具有相同的 object reference。`@Getter` annotation 为每个 field 提供 getters，而 `@Setter` annotation 为所有未声明为 final 的 fields 提供 setters。记住，如果一个 field 被声明为 final，它的值在赋值后就不能更改，所以 Lombok 会跳过这些是合理的。

        - Constructors：为什么这么多？

          - Lombok 中有三种不同的 constructor annotations。你问为什么这么多？嗯，事实证明，根据你的情况，在工具箱中拥有几个不同的 constructors 可能相当有帮助。`@RequiredArgsConstructor` 提供一个 constructor，它只处理用于初始化那些 **required** 的 fields 的 parameters。一个 field 如果被声明为 final 但未被初始化，就被视为 required。或者如果它被标注为 [@NonNull](https://projectlombok.org/features/NonNull)，这是另一个 Lombok annotation，它会将 null check 注入 constructor。简而言之，任何允许初始值等于 null 的 field 都被排除在这个 constructor 之外。

          - 通常，你会发现自己需要一个没有 parameters 的 constructor；例如，如果你正在使用像 Hibernate 这样的 database framework，情况尤其如此。`@NoArgsConstructor` 会为你完成这项工作。然而，值得指出的是，如果某些 fields 是 required（如前所定义），`@NoArgsConstructor` 可能会潜在地导致问题。你可以通过使用 `@NoArgsConstructor(force = true)` 来绕过这一点。这会根据其类型自动用 0、false 或 null 初始化 final fields，并且它会绕过 `@NonNull` 中的 null check。

          - 最后，我们有 `@AllArgsConstructor`，顾名思义，它为 class 中的每个 field 提供一个 parameter。如果你想一次性创建你 class 的对象，这很有用。与使用 basic constructor 并通过 setters 填充空 fields 相比，这会减少代码量。

        - 结论

          - 希望你现在能明白为什么 Project Lombok 对 Java developers 来说是一件大事。Lombok 的 annotations 可以显著减少大量的 boilerplate code。通常，单个 `@Data` annotation 就足以理清杂乱并提供你所需的一切。然而，当你需要更多功能时，诸如 `@AllArgsConstructor`、`@NoArgsConstructor`、`@NonNull` 这样的 annotations 可以在不使你的 codebase 膨胀的情况下提供额外功能。如果这个 Lombok 介绍让你意犹未尽，请随意深入了解 Lombok 的 [features](https://projectlombok.org/features/all)，看看它还能如何帮助你编写更简洁的 Java code。
