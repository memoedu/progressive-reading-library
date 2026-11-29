# Access modifiers

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Access control

###### Access modifiers

            - 你大概见过下面这段代码：

            - 
              ~~~
              public static void main(String[] args) { 
                  // some code goes here
              }
              ~~~
              

            - 有没有想过为什么用了 "public" 这个词？它表示这个 `main(...)` method 对所有人可用。`public` 这个词是一个 **[access modifier](https://hyperskill.org/learn/step/3589)**，一个特殊 keyword，它指定谁被允许使用你的 code 或它的一部分。它可以放在任何 field、method 或 class 前面。

            - 所以，你已经至少知道其中一个 access modifier 了！其他的有：`package-private`、`protected` 和 `private`。为什么我们需要它们？让我们来弄清楚。

            - 好，那我为什么要用它们呢？

              - 把 access 控制起来有两个主要原因：code 的 clarity 和 safety。

              - **Code clarity。**想象你的 code 是一台洗衣机的 engine，带有诸如选择 washing program 或启动 washing process 这样的 functions。我们怎样才能帮助用户弄明白如何洗他们的衣服？我们可以用机身把 engine 盖住，并加上用于选择 washing mode 和启动 process 的 buttons。用户不需要知道机器机身内部发生了什么；用来得到结果的 buttons 已经足够了。

              - 这就是 access control 在 code 中起作用的方式——你可以通过限制 access 并简单地给用户提供 public 的“buttons”，来**把 engine 对用户“hide”起来**。

              - **Code safety。**现在想象你开发了一个相当有用的 library，它被其他 developers 使用。有一天 Jane Doe 想在她的 project 中使用你的 code 的 functionality，但问题是她需要修改你其中一个 class 里的一个 variable。如果它是 public，那么在她的 code 中、在使用 library 的 method A 之前，没有什么能阻止她这么做。

              - 如果这个 [variable](https://hyperskill.org/learn/step/3589) 在 method B 的某处被使用，会发生什么？B method 大概会开始表现得不可预测。所以，保护你 code 的重要部分，是一种保证：它会被**作为一个 unmodifiable part 来使用**，并且它的 behavior 会正是你开发它时所期望的那个。

            - Public 和 package-private classes

              - 当你在 code 中管理 access 时，你会把 program 的 objects 分成两组：top-level 和 low-level items。在 class 外部被显式使用的 fields 和 methods 被称为 top-level fields 和 methods。如果 fields 和 methods 在 class 内部被使用，它们就被称为 low-level 的。这种 low-level 和 top-level 的逻辑同样适用于 classes。
                
                通常，使用 low-level items 有助于给 top-level classes、methods 或 fields 减负，以便对 code 进行 structure 和 decompose。如果这些 items 没有被显式使用，那么限制对它们的 access 会是高效的。

              - 现在让我们看看如何对 code 的不同部分设置 restrictions：一个 top-level class 可以有以下两个 modifiers 之一：

                - **package-private（default，没有显式 modifier）：**只对来自同一个 package 的 classes 可见；

                - **public：**对所有地方的所有 classes 可见。

              - 这里是 package `org.hyperskill.java.packages.theory.p1` 中的一个 class，带有默认的 package-private access：

              - 
                ~~~
                package org.hyperskill.java.packages.theory.p1;
                
                class PackagePrivateClass{
                
                }
                ~~~
                

              - 这个 class 只能被来自同一个 package 的其他 classes 使用。它甚至对来自任何其他 package 的 classes 都不可见：

              - 
                ~~~
                org.hyperskill
                
                org.hyperskill.java.packages.theory
                
                default package
                ~~~
                

              - 注意前两个例子——如果这个 class 在 package `a.b` 中是 package-private，那么它从 package `a.c` 以及 package `a` 本身仍然不可用。

              - 这里是 package `org.hyperskill.java.packages.theory.p2` 中的一个 public class

              - 
                ~~~
                package org.hyperskill.java.packages.theory.p2;
                
                public class PublicClass {
                
                }
                ~~~
                

              - 这个 class 没有 access restrictions，它对所有 classes 可见，并且可以在任何地方使用：

              - 
                ~~~
                org.hyperskill
                
                org.hyperskill.java.packages.theory
                
                org.hyperskill.java.packages.theory.p1
                
                default package
                ~~~
                

              - 使用 top-level class modifiers 的常见方式是：

                - 让包含供 users 使用的方法的 classes（即“buttons”）成为 **public**；

                - 让所有其他带有被 public ones 使用的 low-level logic methods 的 classes 成为 **package-private**（用 body 覆盖 engine）。

              - 记住：任何不打算被来自其他 packages 的 classes 使用/更改的东西都不应该是 public。

            - Private members

              - 一个 class member（一个 field 或一个 method，例如 class constructor）有更多可选项：**private**、**package-private**、**protected** 和 **public**。让我们更详细地考虑 member modifiers。

              - Fields 经常被声明为 **private** ，以控制从任何其他 class 对它们的 access。在某些情况下，这些 fields 只在 class 内部使用，并且无法从任何其他 class 更改甚至 access 它们。在其他情况下，可以通过 **[accessor methods](https://hyperskill.org/learn/step/3589)** （例如 [getters](https://hyperskill.org/learn/step/3589) 和 setters）来实现。**Getter** 和 **setter** methods 用于在创建 classes 时保护和隐藏你的 data。一个 getter method 返回一个 field 的值，而一个 setter method 设置或更新该值。我们将在后续主题中讨论 getter 和 setter methods 的主要特性。

              - Private methods 用于对代码的其余部分隐藏内部的 low-level logic implementation，并使 public methods 更简洁、更可读。

              - 这里是带有 [private field](https://hyperskill.org/learn/step/3589) `current` 的 class `Counter`。这个 field 可以用 method `getCurrent()`（一个 getter method）读取，并用 `inc()` method 更改。最后一个并不完全是 setter method，因为它不会手动向一个 `current` variable 设置值，而只是对它进行 increments。

              - 
                ~~~
                public class Counter {
                   private long current = 0;
                
                   public long getCurrent() {
                       return this.current;
                   }
                
                
                   public void inc() {
                       inc(1L);
                   }
                
                
                   private void inc(long val) {
                       this.current += val;
                   }
                }
                ~~~
                

              - 有时需要一个 private class constructor。这种 constructor 只能在 class 内部使用，例如从另一个 constructor（可以是 public 或 private）中使用，或从 class methods 中使用。

            - Package-private members

              - 一个 **package-private** access modifier 不需要任何 keyword。如果一个 field、一个 method 或一个 constructor 具有这个 modifier，那么它可以从同一个 package 内的任何 class 读取或更改。

              - 让我们看一个例子：这里是同一个 package 中的两个 classes：`Salary` 和 `Promotion`。

              - class `Salary` 有一个 package-private field 和一个 constructor。`Salary` class 的一个 instance 可以在一个 `Promotion` class 内部创建，并且这个 field 也可以被 `Promotion` 及其 members 访问，因为它们属于同一个 package。

              - 
                ~~~
                public class Salary {
                    long income;
                
                    Salary(long income) {
                        this.income = income;
                    }
                }
                
                public class Promotion {
                    Salary salary;
                
                    Promotion(Salary salary) {
                        this.salary = salary;
                    }
                
                    public void promote() {
                        salary.income += 1500;
                    }
                }
                ~~~
                

            - Protected and public members

              - 免责声明：你稍后会学习使用这两个 modifiers！

              - 一个 **protected** access modifier 意味着一个 class member 可以从同一个 package 内的 classes 以及这个 class 的所有 subclasses 访问。目前，重要的是要记住 protected 选项的限制比 package-private 更少。

              - 一个 **public** access modifier 意味着对使用一个 field、method 或 class 没有限制。它常用于 constructors 和表示 class API 的 methods，但不常与 fields 一起使用。

              - 以下是理解该选择哪个 access modifier 的常见方法。它不是终极 algorithm，但它可以帮助你理解这些 modifiers 的主要 use cases。

              - ![](../../media/9f89fb9be3a871380ac971105b030d044204aacf484e928978c684cd15025fe7.png)

              - 让我们回顾 access modifiers 的名称（从限制最多到最少）：

                - **private** — 仅在一个 class 内部可用；

                - **package-private**（也称为 **default**，implicit）—— 对同一个 package 中的所有 classes 可用；

                - **protected** —— 对同一个 package 中的 classes 以及 subclasses 可用（稍后会讲到）；

                - **public** —— 对所有地方的 all classes 可用。

              - ![](../../media/08b5bd0b2a29d1d5154c5b86d8c9040382e97f6cdf2750535e3b83301cf7946a.png)

              - 这个 table 说明了 access modifiers 所提供的 access 级别：class 总是对其 members 有 access，以此类推。注意，这里的 subclass 仅指在另一个 package 中使用的这个 class 的 subclass。

              - 记住，在声明 non-nested classes 时，只能使用 **public** 或 default（无 keywords）modifiers。这四种都可以应用于 class members：fields、methods 等。

            - 结论

              - 在本 topic 中，你学习了 access modifiers，它们让你能够决定谁可以使用这些 code。使用它们会让你的 code 更安全、更清晰。总之，这里有一条建议：对特定的 member 使用最严格的 access level。不要把所有 members 都设为 public。
