# Singleton

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Creational patterns

###### Singleton

          - 有时我们需要让一个 class 只有一个 instance 在整个 application 中共享。有一种特殊的设计模式叫做 **Singleton**，它把 class 的 [instantiation](https://hyperskill.org/learn/step/3555) 限制为一个 object。这个 pattern 确保这个 class 只有一个 instance，并为外部世界提供对它的 global access。

          - ![](../../media/a6794a504543f30fd5d7695c2eec13afd28a454b92f9b921b7b59dc629748472.png)

          - 同一个 instance 被不同的 clients（classes、methods）使用

          - Singletons 常常控制对 resources 的 access，例如 database connections 或 sockets。

          - 例如，一个保持与 database 的 connection 的 class 可以写成 singleton：一次又一次地创建 connection object 在 memory 方面会相当 bulky。如果它是 singleton，那么你的 application 会运行得更好、更快。

          - 另一个例子是一个为 application 提供 universal logger 的 class。它把共享的 log-file 作为 resource 保持。

          - 在本 topic 中，我们只考虑基本的 singleton implementation。

          - Java 中的 basic singleton

            - 按照 singleton pattern 编写一个 class 的标准方式包括：

              - 一个 private constructor，用来阻止使用关键字 `new` 创建 instances；

              - 这个 class 的一个 private static variable，它是这个 class 唯一的 instance；

              - 一个 public [static method](https://hyperskill.org/learn/step/3555)，用来返回这个 class 的同一个 instance；这是一个对 instance 的 global access point。

            - 下面的 code 实现了这些 concepts：

            - 
              ~~~
              class Singleton {
              
                  private static final Singleton INSTANCE = new Singleton();
              
                  private Singleton() { }
              
                  public static Singleton getInstance() {
                      return INSTANCE;
                  }
              }
              ~~~
              

            - 那个 class 相当简单，但让我们更仔细地看看它。

            - class `Singleton` 是所考虑 pattern 的一个 basic implementation。field `INSTANCE` 只存储这个 class 的一个 instance。constructor 被声明为 `private` 以阻止 instantiation。static method `getInstance` 返回这个 class 的同一个 instance。

            - 让我们创建三个 variables，给它们各自 assign 一个 instance，然后按 references 比较这些 variables：

            - 
              ~~~
              Singleton s1 = Singleton.getInstance();
              Singleton s2 = Singleton.getInstance();
              Singleton s3 = Singleton.getInstance();
                      
              System.out.println(s1 == s2); // true because s1 and s2 refer the same object
              System.out.println(s2 == s3); // true because s2 and s3 refer the same object
              ~~~
              

            - 如你所见，variables `s1``s2` 和 `s3` refer 存储在 `Singleton` 的 [static field](https://hyperskill.org/learn/step/3555) 中的同一个 object。

            - 通常，singletons 有额外的 [instance fields](https://hyperskill.org/learn/step/3555) 来存储 values（[global variables](https://hyperskill.org/learn/step/3555)），以便在你的 application 中共享它们，以及 methods 来具有 behavior。

          - Lazy initialization

            - 上面的 singleton 在 class 被加载时就加载 instance。但有时 singleton 的 initialization 可能花费很多时间：例如，从 file 或 database 加载 fields 的 values。

            - 下面的 implementation 只在 client（调用 `getInstance` 的那个）需要时才加载 instance：

            - 
              ~~~
              class Singleton {
                  
                  private static Singleton instance;
                  
                  private Singleton () { }
              
                  public static Singleton getInstance() {
                      if (instance == null) {
                          instance = new Singleton();
                      }
                      return instance;
                  }
              }
              ~~~
              

            - 尽管 singleton pattern 的 implementation 只包含几行代码，但它有一个重要的 feature：[lazy initialization](https://hyperskill.org/learn/step/3555)。它意味着 singleton instance 直到 `getInstance` method 第一次被调用时才被创建。这种 technique 确保 singleton instances 只在需要时才被创建。

            -  Note that you should use the provided singleton class only in one-thread environments because it is prone to multithreading issues. In other topics, we will consider techniques to write thread-safe singletons. 

          - Java libraries 中的 Singleton pattern

            - Java Class Library 中有很多 Singleton examples：

              - [`java.lang.Runtime.getRuntime()`](http://docs.oracle.com/javase/8/docs/api/java/lang/Runtime.html#getRuntime--)

              - [`java.awt.Desktop.getDesktop()`](http://docs.oracle.com/javase/8/docs/api/java/awt/Desktop.html#getDesktop--)

              - `java.lang.System.getSecurityManager()`

            - 要判断一个 singleton，请看一个 static creational method，它总是返回同一个 class 的 instance。

            - 用于开发 enterprise applications 的流行 frameworks（例如 Spring、Java EE）也使用 singletons。

          - Criticism

            - 有些人批评 singleton pattern，并认为它是一种 anti-pattern：它经常被用在没有益处的地方，在某些情况下强加不必要的 restrictions，并向 application 引入 global state。因此有这样的智慧：当你真正需要一个 singleton 时，要明智地使用这个 pattern。
