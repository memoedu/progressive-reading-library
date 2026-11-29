# Custom threads

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Basics of threads

###### Custom threads

          - **main** thread 是一个起点，你可以从它 spawn 新的 threads 来 perform 你的 tasks。要做到这一点，你必须编写要在 separated thread 中执行的代码，然后 start 它。

          - 创建 custom threads

            - Java 有两种主要方式来 create 一个执行你所需 task 的新 thread。

              - 通过 extending `Thread` class 并 [overriding](https://hyperskill.org/learn/step/4876) 它的 `run` method；

            - 
              ~~~
              class HelloThread extends Thread {
              
                  @Override
                  public void run() {
                      String helloMsg = String.format("Hello, I'm %s", getName());
                      System.out.println(helloMsg);
                  }
              }
              
              ~~~
              

              - 通过 implementing `Runnable` interface 并将该 implementation 传递给 `Thread` class 的 constructor。

            - 
              ~~~
              class HelloRunnable implements Runnable {
              
                  @Override
                  public void run() {
                      String threadName = Thread.currentThread().getName();
                      String helloMsg = String.format("Hello, I'm %s", threadName);
                      System.out.println(helloMsg);
                  }
              }
              
              ~~~
              

            - 在这两种情况下，你都应该 override `run` method，它是一个常规的 Java method，包含用于 perform 一个 task 的代码。选择哪种方式取决于该 task 以及你的偏好。如果你 extend `Thread` class，你可以接受 base class 的 fields 和 methods，但你不能 extend 其他 classes，因为 Java 没有 classes 的 multiple-inheritance。

            - 以下分别是按上述方式得到的两个 objects：

            - 
              ~~~
              Thread t1 = new HelloThread(); // a subclass of Thread
              
              Thread t2 = new Thread(new HelloRunnable()); // passing runnable
              ~~~
              

            - 还有另一种指定你的 thread 的 name 的方式，即把它传递给 constructor：

            - 
              ~~~
              Thread myThread = new Thread(new HelloRunnable(), "my-thread");
              ~~~
              

            - 如果你已经熟悉 [lambda expressions](https://hyperskill.org/learn/step/4876)，你可以像这样完成整件事：

            - 
              ~~~
              Thread t3 = new Thread(() -> {
                  System.out.println(String.format("Hello, I'm %s", Thread.currentThread().getName()));
              });
              ~~~
              

            - 现在你已经为 threads 创建了 objects，但还没有完成。要 perform 你需要的 tasks，你必须 start 它们。

          - Starting threads

            - `Thread` class 有一个名为 `start()` 的 method，用于 start 一个 thread。在你 invoke 这个 method 之后的某个时刻，`run` method 会被自动 invoke，但它不会立即发生。

            - 假设在 **main** method 内部，你创建一个名为 `t` 的 `HelloThread` object 并 start 它。

            - 
              ~~~
              Thread t = new HelloThread(); // an object representing a thread
              t.start();
              ~~~
              

            - 最终，它会打印类似这样的内容：

            - 
              ~~~
              Hello, I'm Thread-0
              ~~~
              

            - 下面这张图解释了 thread 实际上是如何 start 的，以及为什么它不会立即发生。

            - ![](../../media/79a6aeed77f77ad7674c8a67c6b1a04e117253e385e19ac6585677f76e339d2d.png)

            - 如你所见，在 start 一个 thread 与它真正开始工作（running）的时刻之间存在一些延迟。

            - 默认情况下，一个新的 thread 以 **non-daemon** mode 运行。提醒：**daemon** 与 **non-daemon** mode 的区别在于，当还有 **non-daemon** threads 剩余时，JVM 不会 terminate 正在运行的程序，而 **daemon** threads 不会阻止 JVM terminate。

            - 不要混淆 `run` 和 `start` 这两个 methods。如果你想在单独的 thread 中 execute `run` 内的代码，你必须 invoke `start`。如果你直接 invoke `run`，代码将在你调用 `run` 的那个 thread 中执行。

            - 如果你尝试 start 一个 thread 超过一次，`start` method 会抛出 `IllegalThreadStateException`。

            - 尽管在单个 thread 内所有 statements 都是按顺序执行的，但如果没有额外的措施，就无法确定多个 threads 之间 statements 的相对顺序，我们不会在本课中考虑这些措施。

            - 考虑以下 code：

            - 
              ~~~
              public class StartingMultipleThreads {
              
                  public static void main(String[] args) {
                      Thread t1 = new HelloThread();
                      Thread t2 = new HelloThread();
              
                      t1.start();
                      t2.start();
              
                      System.out.println("Finished");
                  }
              }
              ~~~
              

            - 显示 messages 的 order 可能不同。以下是其中一种：

            - 
              ~~~
              Hello, I'm Thread-1
              Finished
              Hello, I'm Thread-0
              
              ~~~
              

            - 甚至可能所有 threads 都在 **main** thread 打印 **"Finished"：**之后才打印它们的 text

            - 
              ~~~
              Finished
              Hello, I'm Thread-0
              Hello, I'm Thread-1
              ~~~
              

            - 这意味着，即使我们为每个 thread 依次 call `start` method，我们也不知道 `run` method 何时会被实际 call。

            - 不要依赖不同 threads 之间 statements 的 execution 的 order，除非你采取了特殊措施。

          - 一个简单的 multithreaded program

            - 让我们考虑一个带有两个 threads 的简单 multithreaded program。第一个 thread 从 standard input 读取 numbers 并打印它们的 squares。与此同时，**main** thread 偶尔向 standard output 打印 messages。两个 threads 同时工作。

            - 这里有一个在 loop 中读取 numbers 并对它们求平方的 thread。它有一个 break statement，如果给定的 number 是 0，就停止这个 loop。

            - 
              ~~~
              class SquareWorkerThread extends Thread {
                  private final Scanner scanner = new Scanner(System.in);
              
                  public SquareWorkerThread(String name) {
                      super(name);
                  }
              
                  @Override
                  public void run() {
                      while (true) {
                          int number = scanner.nextInt();
                          if (number == 0) {
                              break;
                          }
                          System.out.println(number * number);
                      }
                      System.out.println(String.format("%s finished", getName()));
                  }
              }
              ~~~
              

            - 在 `main` method 内部，程序开始执行一个 `SquareWorkerThread` class 的 object，并向 [standard output](https://hyperskill.org/learn/step/4876) 写入 messages。

            - 
              ~~~
              public class SimpleMultithreadedProgram {
              
                  public static void main(String[] args) {
                      Thread worker = new SquareWorkerThread("square-worker");
                      worker.start(); // start a worker (not run!)
              
                      for (long i = 0; i < 5_555_555_543L; i++) {
                          if (i % 1_000_000_000 == 0) {
                              System.out.println("Hello from the main thread!");
                          }
                      }
                  }
              }
              ~~~
              

            - 以下是一个带有 comments 的 inputs 和 outputs 的示例：

            - 
              ~~~
              Hello from the main thread!    // the program outputs it
              2                              // the program reads it
              4                              // the program outputs it
              Hello from the main thread!    // outputs it
              3                              // reads it
              9                              // outputs it
              5                              // reads it
              Hello from the main thread!    // outputs it
              25                             // outputs it
              0                              // reads it
              square-worker finished         // outputs it
              Hello from the main thread!    // outputs it
              Hello from the main thread!    // outputs it
              
              Process finished with exit code 0
              ~~~
              

            - 如你所见，这个 program 执行两个 tasks **"at the same time"**： 一个在 **main** thread 中，另一个在 **worker** thread 中。它可能不是物理意义上的 **"the same time"**，然而，两个 tasks 都被给予了一些时间来执行。

          - 结论

            - 在本主题中，我们了解了在 Java 中创建 threads 的基本步骤——要么通过 extending `Threads`，要么通过 implementing `Runnable`，以及在 Java 中处理 threads。最后，我们创建了一个简单的 multi-threaded application 来展示 java 中的 multithreading。现在让我们做一些 practice problems 来实践我们的知识。
