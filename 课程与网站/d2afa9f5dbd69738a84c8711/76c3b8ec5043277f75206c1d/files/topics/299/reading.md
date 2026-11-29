# Executors

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Task processing

###### Executors

          - 我们已经学习了如何通过扩展 `Thread` class 或实现 `Runnable` interface 来创建 threads。这两种方式都允许你创建一个表示 thread 的对象，并 start 它，以便在一个分离的 thread 中 perform 一段代码。虽然创建几个 threads 并 start 它们很容易，但当你的 application 有数百甚至数千个 threads 并发运行时，这就成了一个问题。

          - 此外，`Thread` 是一个相当 low-level 的 class，将它与你 application 的 high-level 代码混合，将来可能导致不可读的代码和糟糕的架构。它还可能产生一些众所周知的错误，例如 invoking `run()` 而不是 `start()`。

          - Tasks 与 executors

            - 为了简化 multi-threaded applications 的开发，Java 提供了一个称为 `ExecutorService`（或简称为 **executor**）的 abstraction。它将一个或多个 threads 封装到一个单一的 pool 中，并将 submitted tasks 放入一个内部 queue，通过使用这些 threads 来 execute 它们。

            - ![](../../media/c03b4a868bc0bbbc2f8408b3e91d088238e448681eb460e9583fbad0ed29263c.png)

            - 这种方法清楚地将 tasks 与 threads 隔离开来，并让你能够专注于 tasks。你不需要担心创建和管理 threads，因为 executor 会为你做这件事。

          - 创建 executors

            - 所有类型的 executors 都位于 `java.util.concurrent` package 中。你需要先 import 它。这个 package 还包含一个方便的 utility class `Executors`，用于创建不同类型的 `ExecutorService`s。

            - 首先，让我们创建一个 pool 中恰好有四个 threads 的 executor：

            - 
              ~~~
              ExecutorService executor = Executors.newFixedThreadPool(4);
              ~~~
              

            - 它可以并发地 execute 多个 tasks，并通过执行某种程度的 parallel computations 来加速你的程序。如果其中一个 threads dies，executor 会创建一个新的。我们稍后会考虑如何确定所需的 threads 数量。

          - Submitting tasks

            - 一个 executor 有 `submit` method，它接受一个要 execute 的 `Runnable` task。由于 `Runnable` 是一个 functional interface，因此可以使用 [lambda expression](https://hyperskill.org/learn/step/4895) 作为一个 task。

            - 作为一个例子，这里我们 submit 一个 task，它向 [standard output](https://hyperskill.org/learn/step/4895) 打印 **"Hello!"**。

            - 
              ~~~
              executor.submit(() -> System.out.println("Hello!"));
              ~~~
              

            - 当然，我们可以声明一个为我们的 task 实现 `Runnable` 的 class，然后 submit 这个 class 的一个对象。但对于短小的 tasks，将 lambda expressions 与 **executors** 一起使用非常方便。

            - 在 invoking `submit` 之后，当前 thread 不会等待 task 完成。它只是将 task 添加到 executor 的内部 queue 中，以便由其中一个 threads 异步地 execute。

            - 这个 method 还有几个 overloads，我们将在接下来的主题中考虑。

          - Stopping executors

            - 一个 executor 在 task 完成后会继续工作，因为 pool 中的 threads 正在等待新到来的 tasks。只要至少有一个 executor 仍在工作，你的程序就永远不会停止。

            - 有两种用于 stopping executors 的 methods：

              - `void shutdown()` 会等待所有 running tasks 完成，并禁止 submitting 新的 tasks；

              - `List<Runnable> shutdownNow()` 会立即停止所有 running tasks，并返回一个等待执行的 tasks 的 list。

            - **Note** 一下，`shutdown()` 不会 block 当前 thread，这一点与 `Thread` 的 `join()` 不同。如果你需要 wait 直到 execution 完成，你可以用指定的 waiting time 来 invoke `awaitTermination(...)`。

            - 
              ~~~
              ExecutorService executor = Executors.newFixedThreadPool(4);
              
              // submitting tasks
              
              executor.shutdown();
              
              boolean terminated = executor.awaitTermination(60, TimeUnit.MILLISECONDS);
              
              if (terminated) {
                  System.out.println("The executor was successfully stopped");
              } else {
                  System.out.println("Timeout elapsed before termination");
              }
              ~~~
              

          - 一个例子：threads 和 tasks 的 names

            - 在下面的例子中，我们创建一个 executor，它的 pool 由四个 threads 组成。我们向它 submit 十个 tasks，然后分析 results。每个 task 会打印执行它的 thread 的 name，以及这个 task 的 name。

            - 
              ~~~
              import java.util.concurrent.ExecutorService;
              import java.util.concurrent.Executors;
              
              public class ExecutorDemo {
                  private final static int POOL_SIZE = 4;
                  private final static int NUMBER_OF_TASKS = 10;
                  
                  public static void main(String[] args) {
                      ExecutorService executor = Executors.newFixedThreadPool(POOL_SIZE);
              
                      for (int i = 0; i < NUMBER_OF_TASKS; i++) {
                          int taskNumber = i;
                          executor.submit(() -> {
                              String taskName = "task-" + taskNumber;
                              String threadName = Thread.currentThread().getName();
                              System.out.printf("%s executes %s\n", threadName, taskName);
                          });
                      }
              
                      executor.shutdown();
                  }
              }
              ~~~
              

            - 如果你多次 launch 这个 program，你会得到不同的 output。下面是可能的 outputs 之一：

            - 
              ~~~
              pool-1-thread-1 executes task-0
              pool-1-thread-2 executes task-1
              pool-1-thread-4 executes task-3
              pool-1-thread-3 executes task-2
              pool-1-thread-3 executes task-7
              pool-1-thread-3 executes task-8
              pool-1-thread-3 executes task-9
              pool-1-thread-1 executes task-6
              pool-1-thread-4 executes task-5
              pool-1-thread-2 executes task-4
              ~~~
              

            - 它清楚地表明这个 executor 使用全部四个 threads 来 solve 这些 tasks。每个 thread 所 solved 的 tasks 数量可能不同。我们无法保证会得到什么。

            - 如果你不知道你的 pool 中需要多少个 threads，你可以把 available processors 的数量作为 pool size。

            - 
              ~~~
              int poolSize = Runtime.getRuntime().availableProcessors();
              ExecutorService executor = Executors.newFixedThreadPool(poolSize);
              
              ~~~
              

          - executors 的类型

            - 我们已经考虑了最常用的、pool 大小固定的 executor。这里还有几种类型：

              - **一个只有单个 thread 的 executor**

            - 最简单的 executor 在 pool 中只有一个 thread。对于很少提交的小 tasks 的 async execution 来说，它可能就足够了。

            - 
              ~~~
              ExecutorService executor = Executors.newSingleThreadExecutor();
              ~~~
              

            - **Important\:** 一个 thread 可能来不及 process 所有 incoming tasks，于是 queue 会显著增长，消耗掉所有 memory。

              - **一个 pool 会增长的 executor**

            - 还有一种 executor，它会按需自动增加 threads 的数量，并 reuse 之前构造的 threads。

            - 
              ~~~
              ExecutorService executor = Executors.newCachedThreadPool();
              ~~~
              

            - 它通常可以 improve 那些执行许多 short-lived asynchronous tasks 的 programs 的 performance。但当 threads 数量增长过多时，它也可能导致问题。只要有可能，最好选择 fixed thread-pool executor。

              - **一个会 schedule task 的 executor**

            - 如果你需要周期性地 perform 同一个 task，或者只在给定的 delay 之后 perform 一次，就使用下面的 executor：

            - 
              ~~~
              ScheduledExecutorService executor = Executors.newSingleThreadScheduledExecutor();
              
              ~~~
              

            - 方法 `scheduleAtFixedRate` submits 一个 periodic `Runnable` task，它首先在给定的 `initDelay` 之后变为 enabled，随后以给定的 `period` 进行。

            - 这里有一个关于 scheduling 的快速例子：

            - 
              ~~~
              ScheduledExecutorService executor = Executors.newSingleThreadScheduledExecutor();
              executor.scheduleAtFixedRate(() -> 
                      System.out.println(LocalTime.now() + ": Hello!"), 1000, 1000, TimeUnit.MILLISECONDS);
              ~~~
              

            - 下面是 output 的一个片段：

            - 
              ~~~
              02:30:06.375392: Hello!
              02:30:07.375356: Hello!
              02:30:08.375376: Hello!
              ...and even more...
              ~~~
              

            - 它可以像我们之前那样被 stopped。

            - 这种 executor 还有一个名为 `schedule` 的 method，它只在给定的 delay 之后启动一次 task，以及另一个 method `scheduleWithFixedDelay`，它在 previous one 完成后以固定的 wait 启动 task。

          - Exception handling

            - 在我们的 examples 中，我们经常忽略 error handling 以简化 code。这里我们演示一个与 executors 中 exceptions 的 handling 相关的 feature（即 [unchecked](https://hyperskill.org/learn/step/4895)）。

            - 你认为下面的 code 会 print 什么？

            - 
              ~~~
              ExecutorService executor = Executors.newSingleThreadExecutor();
              executor.submit(() -> System.out.println(2 / 0));
              ~~~
              

            - 它完全不 print 任何东西，包括 exception！这就是为什么常见做法是将 task 包裹在 `try-catch` block 中，以免丢失 exception。

            - 
              ~~~
              ExecutorService executor = Executors.newSingleThreadExecutor();
              executor.submit(() -> {
                  try {
                      System.out.println(2 / 0);
                  } catch (Exception e) {
                      e.printStackTrace();
                  }
              });
              
              ~~~
              

            - 现在你会看到 exception。在真实的 applications 中，最好使用某种 logging 来输出它。注意，executor 在 exception 之后仍会工作，因为它会动态创建一个新的 thread。
