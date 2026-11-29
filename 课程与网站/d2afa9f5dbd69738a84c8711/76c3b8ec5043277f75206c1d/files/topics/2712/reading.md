# Thread-safe singleton

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Creational patterns

###### Thread-safe singleton

          - 这个 **singleton** [design pattern](https://hyperskill.org/learn/step/26422) 通常被认为是最容易理解的。有时要求 Java Virtual Machine 只持有某个 class 的一个 instance。在 [object-oriented design](https://hyperskill.org/learn/step/26422) 中，singleton design pattern 的实现方式是：在特定时间，每个 JVM 中只有一个所需 class 的 instance。

          - 之前，我们看过一些不是 **thread-safe** 的 singleton design patterns。然而，在现实世界中，我们会 multitask，并且 resources 会在同时处理它们的 individuals 之间共享。例如，一个 engineers 团队负责升级 database，另一个团队更新 records。这显然不能同时完成，如果团队之间沟通不畅，情况就会变成 developer 的噩梦！

          - 为了解决这个问题，我们可以使用 [thread-safe singleton](https://hyperskill.org/learn/step/26422) design pattern。使用 [synchronized block](https://hyperskill.org/learn/step/26422) 来实现 thread-safe pattern 似乎很直观，但这种方法可以用一位不知名的 Java programmer 的话来总结：

          - 我实现了 thread safety，但代价是 performance、平均等待时间的增加，以及令人不满意的 user experience。我既高兴又不高兴。

          - 换句话说，thread safety 和 performance 之间总是存在 trade-off。

          - Singleton class 的常见属性

            - 以下是关于 Singleton class 需要了解的主要内容：

              - 无法直接创建该 class 的 object，这可以通过将 class constructors 设为 private 来实现。

              - 我们使用 `getInstance()` [static factory method](https://hyperskill.org/learn/step/26422) 来返回使用 static variable 存储的 object reference（试着想一想为什么我们在这里使用 static variable）。

            - 让我们继续看看旨在实现 thread safety 的各种 approaches！

          - Static field initialization

            - 考虑一种假设但简单的启动 operating system 的方式。当用户给系统通电时，会有一个 booting process 将 OS 加载到 main memory 中。这个过程确保所有 system resources 对 OS 可用。现在考虑使用以下代码来确保我们的 OS 在 BootSystem 被加载时（或者我们可以说在机器通电时）就 booted，这样一旦我们的机器启动并运行，我们就能玩最喜欢的游戏！

            - 
              ~~~
              public class BootSystem {
              
                  // BootOS object is created as soon as the class is loaded.
                  private static BootSystem bootSystemObject = new BootSystem();
              
                  private BootSystem() {}
                  
                  // Other utility methods and variables
              }
              
              ~~~
              

            - 由于 BootSystem 只会由 [class loader](https://hyperskill.org/learn/step/26422) 初始化一次，上述实现保证是 thread-safe 的。使用 eager implementation 的一个优点是，它保证从初始化那一刻起，object creation 和在整个 application 中的 global availability。当 object creation 耗时且资源密集时，它还有助于节省 system resources，与将 object 保留在 heap memory 中相比，这会妨碍 user experience。

            - 现在让我们看看缺点。考虑加载并创建一个 singleton object，它需要 5-10 秒进行 pre-computation，而你的行业标准是 3 秒。这对你的业务来说是不是太慢了？更重要的是，如果在创建 object 时出现 error，我们将无法处理 exceptions，application 可能会 crash。

            - 实现任何 design pattern 都是在 readability、performance 和 codebase 中未来 ease of future enhancement 之间的 trade-off。开发者需要根据自己的智慧、经验和需求，提出最合适且最优化的解决方案。

          - Static block initialization

            - 这与 eager initialization 类似。此外，它通过 [static blocks](https://hyperskill.org/learn/step/3533) 支持 exception handling。[static block](https://hyperskill.org/learn/step/26422) 只在 class 本身被初始化时调用一次。

            - 
              ~~~
              public class Singleton{
              
                  private static Singleton singletonObject;
                  static {
                      try {
                          singletonObject = new Singleton();
                      } catch (IOException e) {
                          throw new RuntimeException("Bruh we have a problem!☹️", e);
                      }
                  }
                  private Singleton() {}
                  
                  // Other utility methods & variables
              }
              
              ~~~
              

            - 尽管我们防止了 app crash，但 slow loading 的问题仍然存在。为了解决这个问题，我们现在来看看所谓的 **[double-checked locking](https://hyperskill.org/learn/step/26422)**。

          - Double-checked locking

            - 它是一个 thread-safe 的 [lazy initialization](https://hyperskill.org/learn/step/26422) 实现。这个实现确保 object 只在需要时才被创建。考虑下面的代码，它带有 `volatile` 关键字，并且在 if-condition 内部嵌套了一个 **synchronized** **block**。

            - 
              ~~~
              public class Singleton {
                  private static volatile Singleton singletonObject;
              
                  public static Singleton getInstance() {
                      if (singletonObject == null) { // outer if condition
                          synchronized(Singleton.class) {
                              if (singletonObject == null) { // inner if condition
                                  singletonObject = new Singleton();
                              }
                          }
                      }
                      return singletonObject;
                  }
                  // Other utility methods & variables
              }
              ~~~
              

              - `volatile` 关键字意味着由一个 thread 做出的 changes 会立即对访问该变量的所有其他 threads [visible](https://hyperskill.org/learn/step/3610#visibility-between-threads)。在这里，它将确保所有 threads 都在使用更新后的 values 工作。

              - 通俗地说， **synchronized block** 意味着如果 thread A 正在访问 `singletonObject`，那么所有其他 [threads have to wait](https://hyperskill.org/learn/step/17871)，直到 thread A 完成对 `singletonObject` 的处理。

            - 你能猜到为什么我们把 synchronized blocks 嵌套在外层 if-condition 内部，而不是反过来吗（让你的大脑稍微锻炼一下）？首先，是为了防止额外的 overhead。如果我们反过来做，那么每次调用 `getInstance()` method 时，它都会被 synchronized 并阻塞所有其他 threads。这不正是我们想要的吗？是的，但这会贬低使用 `volatile` 关键字的目的，并对 application 产生负面影响。当 [instance method](https://hyperskill.org/learn/step/26422) 第一次被调用时，只有在 condition 为 true 时它才会被调用，而在此期间所有其他 threads 都必须等待。这将确保不会访问到 partial 或 null reference。在后续访问中，它的带有更新后 values 的 reference（由于 `volatile` 关键字）将作为 outer 返回，如果 condition 始终为 false。

            - 在讨论接下来的两种 approaches 之前，请在你好奇的头脑中记住，接下来的两种 approaches 默认支持 thread safety（很像 eager & static block initialization），因为 almighty Java Developers 实现它们的方式如此。

          - Enum-based

            - Enums 在 [object initialization](https://hyperskill.org/learn/step/26422) 期间由 JVM 保证具有 thread safety。此外，由于 enum types，创建 singleton class 所需的 code 量减少了。就像这样：

            - 
              ~~~
              public enum EnumSingletonClass {
                  singletonInstance
                   
                 // As opposed to 
                 // static final Singleton = new Singleton(); 
                 // + Much more benefits 
              }
              
              ~~~
              

          - On-demand holder

            - 考虑下面的 Java class：

            - 
              ~~~
              public class Singleton {
                  
                  public static Singleton getInstance() {
                      return NestedSingletonHelper.singletonObject;
                  }
                  
                  // Other utility methods & variables
                  
                  // Private Class
                  private static class NestedSingletonHelper{
                      public static Singleton singletonObject = new Singleton(); // 1
                  }
              }
              
              ~~~
              

            - 我们不会深入探讨 principles 以及下面的 code 被 JVM 处理的方式。不过，目前你需要记住以下几点：

              - 上面的 approach 结合了 eager 和 lazy initialization 的 principles。

              - `NestedSingletonHelper` 在被引用之前不会被 loaded，而这会在 `getInstance()` method 第一次被调用时发生。这个 principle 基于 lazy initialization 的理论。

              - 在第一次也是唯一一次调用时，带有 "1" 注释的那一行会被 executed，而在下一次调用时，它将返回对 `singletonObject` 的 reference。这个 principle 基于 classes 在 runtime 期间由 JVM loaded 的方式。

            - 通常，这个 approach 被认为是创建 singleton 最有效的方式。

          - Conclusion

            - 以上就是关于让 singleton class 成为 thread-safe 的全部内容。它一开始可能看起来令人不知所措，但它是 Java 社区中相当著名的、最简单且对初学者友好的 design patterns 之一。广义地说，实现该 pattern 的两种方式是 eager & lazy initialization，而所有其他方式都扩展了它们的优点并改善了它们的弱点。singleton pattern 有助于节省 system resources，因为 object 不会在每次 request 时都被创建，而是单个 instance 在 request 时被反复重用。该 pattern 最适用于 multi-threaded 和 database applications，以及 caching、logging 和 configuration modules。
