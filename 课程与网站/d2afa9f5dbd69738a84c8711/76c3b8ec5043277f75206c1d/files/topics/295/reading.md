# Threads as objects

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Basics of threads

###### Threads as objects

          - Java 中的 Threads

            - Java 最初设计时就带有 built-in multithreading support。Threads 在 JVM 的层面、在语言的层面通过 special keywords、以及在 standard library 的层面得到支持。每个 Java program 至少有一个 thread，它被称为 **main,**，由 JVM process 自动创建以执行 `main` method 内的 [statements](https://hyperskill.org/learn/step/4875)。所有 Java programs 也有一些其他 default threads（例如，为 garbage collector 单独的一个 thread）。

            - 在 Java 语言发展的各个阶段中，multithreading 的方法已从使用 low-level threads 转变为使用一些 high-level abstractions。然而，理解 fundamental base 对一位优秀的 developer 来说仍然非常重要。

          - 用于 threads 的一个 class

            - 每个 thread 由一个 object 表示，该 object 是 `java.lang.Thread` class（或其 subclass）的一个 instance。这个 class 有一个名为 `currentThread` 的 [static method](https://hyperskill.org/learn/step/4875)，用于获取对当前正在执行的 thread object 的一个 reference：

            - 
              ~~~
              Thread thread = Thread.currentThread(); // the current thread
              ~~~
              

            - 任何 thread 都有一个 name、一个 identifier（`long`）、一个 priority，以及一些其他 characteristics，这些都可以通过它的 methods 获得。

          - 关于 main thread 的信息

            - 下面的示例演示了如何通过一个 `Thread`class 的 object 获取对 **main** thread 的一个 reference，从而获得它的 characteristics。

            - 
              ~~~
              public class MainThreadDemo {
                  public static void main(String[] args) {
                      Thread t = Thread.currentThread(); // main thread
              
                      System.out.println("Name: " + t.getName());
                      System.out.println("ID: " + t.getId());
                      System.out.println("Alive: " + t.isAlive());
                      System.out.println("Priority: " + t.getPriority());
                      System.out.println("Daemon: " + t.isDaemon());
              
                      t.setName("my-thread");
                      System.out.println("New name: " + t.getName());
                  }
              }
              ~~~
              

            - 这个 program 中的所有 statements 都由 **main** thread 执行。

            - 
              调用 `t.isAlive()` 返回该 thread 是否已经 started 且尚未 died。每个 thread 都有一个 **priority**，而 `getPriority()` method 返回给定 thread 的 priority。具有较高 priority 的 threads 优先于具有较低 priorities 的 threads 执行。调用 `t.isDaemon()` 检查该 thread 是否为一个 **daemon**。一个 daemon thread（源自 UNIX 术语）是一个 low-priority thread，它在后台运行以执行诸如 garbage collection 等任务。JVM 在退出前不会等待 daemon threads，而会等待 non-daemon threads。

            - 这个 program 的输出将如下所示：

            - 
              ~~~
              Name: main
              ID: 1
              Alive: true
              Priority: 5
              Daemon: false
              New name: my-thread
              ~~~
              

            - 同样的 code 可以应用于任何当前 thread，而不仅仅是 **main**。
