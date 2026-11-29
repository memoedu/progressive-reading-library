# ExecutorService

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Task processing

###### ExecutorService

          - 使用 multithreading 的主要目的是 concurrent execution 和 multi-user support。在 multi-core processors 的情况下，我们甚至有 tasks 的 parallel execution。multithreading 的另一个优点是 thread creation 比 process creation 消耗更少的资源。

          - 用于管理 threads 的 concurrent package 包含一个称为 [**executor services**](https://hyperskill.org/learn/step/24848) 的设施。Executor services 简化 tasks 的 asynchronous execution，并自动提供一个 pool of threads 以及一个用于将 tasks 分配给它们的 interface。它们通过确保我们不必处理 `Thread` class 来促进 task execution。Tasks 被表示为 `Runnable `或 `Callable` objects。你可以借助一个 `ExecutorService` 在单个 thread 或 thread pools 中执行这两种类型的 tasks。

          - ![](../../media/bf62a559e5821d03fedbafd796b886e523fedb0f71d589cffce18eecefaabf8b.png)

          - 首先，tasks 被提交给一个 `ExecutorService`。提交之后，它们被放入一个 queue。可用的 threads 从 queue 中取出这些 tasks 并执行它们。

          - 当你使用 `java.util.concurrent` package 的一个 `Executor` 启动 tasks 时，没有必要诉诸 `Thread` class 的低级 threading functionality。只需创建一个具有所需属性的 `ExecutorService` 类型的 object，并向它传递一个 `Callable` 类型的 task 以供执行即可。

          - 一个 ExecutorService 的 Initialization

            - 由于 `ExecutorService` 是一个 interface，可以使用它的任何 implementations。在 `java.util.concurrent` package 中有几个 implementations 可供选择，或者你可以创建自己的。主要任务是在多个 threads 中执行 tasks。

            - 一个具有固定 threads 数量的 thread pool 可以通过调用 `Executors` class 的 static `newFixedThreadPool()` method 获得：

            - 
              ~~~
              ExecutorService service = Executors.newFixedThreadPool(2);
              ~~~
              

            - 这里，只有两个 threads 会处于活动状态来处理 tasks。如果提交了超过两个 tasks，它们会被保存在一个 queue 中，直到 threads 变为可用。所有 threads 都存在，直到 pool 被关闭。

            - 一个 cached threads 的 pool 可以通过调用 `Executors` class 的 static `newCachedThreadPool()` method 获得：

            - 
              ~~~
              ExecutorService executor = Executors.newCachedThreadPool();
              ~~~
              

            - `newCachedThreadPool()` method 创建一个 caching thread pool，它按需创建 threads，但会重用 idle threads 并清理已经 idle 一段时间的 threads。一个 cached thread executor 适合运行许多 short tasks 的 applications。

            - `newCachedThreadPool()` method 自动创建 threads，并且对它们的数量没有限制。这可能导致无限的 thread growth。此外，创建和删除 threads 会消耗资源。因此，尽管看似方便，但必须谨慎使用它。

            - 有时你需要在一段时间之后执行代码。在这种情况下，`ScheduledExecutorService` class 就派上用场了。它允许你设置要在一个或多个 threads 中执行的代码，并配置执行的延迟。延迟可以是两次连续的 [runs](https://hyperskill.org/learn/step/24848) 之间的时间，或者一次 run 结束与另一次 run 开始之间的时间。`ScheduledExecutorService` 的 methods 返回一个 `ScheduledFuture` object，它还包含用于执行 `ScheduledFuture` 的 deferral value。

            - 
              ~~~
              ScheduledExecutorService service = Executors.newSingleThreadScheduledExecutor();
              service.schedule(() -> System.out.println("Executed"), 5, TimeUnit.SECONDS);
              ~~~
              

            - 如果你想以 **zero initial delay** 和 **every second** 执行 tasks，而不考虑之前 tasks 的完成时间，请这样做：

            - 
              ~~~
              ScheduledExecutorService service = Executors.newSingleThreadScheduledExecutor();
              service.scheduleAtFixedRate(() -> System.out.println(
                      "Executed every second"), 0, 1, TimeUnit.SECONDS);
              ~~~
              

            - 最后，如果你想以 **zero initial delays** 和每次执行之间 **one-second intervals** 来调度代码执行，请执行以下操作。每个 task 将在前一个 task 完成之后开始：

            - 
              ~~~
              ScheduledExecutorService service = Executors.newSingleThreadScheduledExecutor();
              service.scheduleWithFixedDelay(() -> System.out.println(
                      "Executed after a one-second interval"), 0, 1, TimeUnit.SECONDS);
              ~~~
              

            - 标准的 thread 命名方案是 **pool-N-thread-M**，其中 N 是 pool 的序列号（每次你创建一个新的 pool，全局计数器 N 都会递增），而 M 是 thread 在 pool 中的序列号。`ThreadFactory` class 可以帮助创建具有特定名称的 threads。

            - 
              ~~~
              public class ThreadFactorySimple {
                  public static void main(String[] args) {
                      ThreadFactory threadFactory = new ThreadFactory() {
                          private int counter = 0;
              
                          @Override
                          public Thread newThread(Runnable runnable) {
                              return new Thread(runnable, "thread-pool-name " + counter++);
                              // thread-pool-name 1
                              // thread-pool-name 2
                              // etc.
                          }
                      };
              
                      for (int i = 0; i < 3; i++) {
                          System.out.println(threadFactory.newThread(ThreadFactorySimple::run).getName());
                      }
                  }
              
                  private static void run() {
                      // Some logic
                  }
              }
              ~~~
              

            - 使用 Google package `com.google.common.util.concurrent.ThreadFactoryBuilder,`，你可以更简单地设置 thread name：

            - 
              ~~~
              public class ThreadFactorySimple {
                  public static void main(String[] args) {
                      ThreadFactory threadFactory = new ThreadFactory() {
                          private final AtomicInteger counter = new AtomicInteger(0);
              
                          @Override
                          public Thread newThread(Runnable runnable) {
                              // Create a new thread with a name, e.g., thread-pool-name-1
                              return new Thread(
                                  runnable, "thread-pool-name-" + counter.getAndIncrement());
                          }
                      };
              
                      ExecutorService service = Executors.newFixedThreadPool(3, threadFactory);
                      for (int i = 0; i < 3; i++) {
                          service.submit(
                                  () -> System.out.println(
                                       Thread.currentThread().getName() + " is running"));
                      }
                      service.shutdown();
                  }
              }
              ~~~
              

            - 要使用这个 library，你必须将它包含在你的项目中。这是一个用于 Gradle 的示例：

            - 
              ~~~
              // https://mvnrepository.com/artifact/com.google.guava/guava
              implementation group: 'com.google.guava', name: 'guava', version: '33.4.8-jre'
              ~~~
              

          - ExecutorService 的 submit 和 invoke methods 的 Variations

            - 我们可以使用几种 methods 将 tasks 分配给一个 `ExecutorService` ，包括从 `Executor` interface 继承的 `execute()`，以及 `submit()`、`invokeAny()` 和 `invokeAll()`。

            - `execute()` method 是 **void**，不允许获取 task 的 result 或检查 task 的 status（它是否正在运行）。它接收一个 `Runnable` object 并异步执行它。

            - 
              ~~~
              public class RunnableExecuteExample {
                  public static void main(String[] args) {
                      ExecutorService executorService = Executors.newSingleThreadExecutor();
                      executorService.execute(() -> {
                          System.out.println("Runnable asynchronous task"); // Runnable asynchronous task
                      });
              
                      executorService.shutdown();
                  }
              }
              ~~~
              

            - `submit()` 和 `invokeAll()` 方法返回一个 `Future` 类型的对象或对象集合。因此，我们可以获取一个 task 的 result 或检查它的 status（它是否正在 running）。

            - `submit()` 方法将一个 task 排队以进行 execution。它接受一个 `Callable` 或 `Runnable` 类型的对象作为输入参数，并返回一个 `Future` 类型的参数化对象。使用这个 `Future` 对象，你可以判断一个 task 是否 finished（使用 `isDone()` 方法），或者访问它的 result（使用 `get()` 方法），或者在 task execution 期间发生 error 时访问 exception。

            - 
              ~~~
              public class RunnableSubmitExample {
                  public static void main(String[] args) throws ExecutionException, InterruptedException {
                      ExecutorService executorService = Executors.newSingleThreadExecutor();
                      Future<?> future = executorService.submit(() -> {
                          System.out.println("Runnable task"); // Runnable task
                      });
              
                      System.out.println("Runnable result: " + future.get()); // Runnable result: null
                      // Returns null if the task is finished correctly
              
                      executorService.shutdown();
                  }
              }
              ~~~
              

            - `ExecutorService` 的 `submit(Callable)` 方法与 `submit(Runnable)` 类似，但接受一个 `Callable` 而不是一个 `Runnable`。

            - 
              ~~~
              public class SubmitCallableExample {
                  public static void main(String[] args) throws ExecutionException, InterruptedException {
                      ExecutorService executorService = Executors.newSingleThreadExecutor();
                      Future<String> future = executorService.submit(() -> {
                          System.out.println("Asynchronous callable");  // Asynchronous callable
                          return "Callable Result";
                      });
              
                      System.out.println("Future: " + future.get());  // Future: Callable Result
              
                      executorService.shutdown();
                  }
              }
              ~~~
              

            - `invokeAny()` 方法接受一个 callable objects 的集合。调用这个方法不会返回一个 `Future` 对象，而是返回其中一个被调用对象的结果（如果存在一次成功的 execution）：

            - 
              ~~~
              public class InvokeExample {
                  public static void main(String[] args) throws ExecutionException, InterruptedException {
                      ExecutorService executorService = Executors.newSingleThreadExecutor();
                      Set<Callable<String>> callables = new HashSet<>();
                      callables.add(() -> "First task");
                      callables.add(() -> "Second task");
              
                      String result = executorService.invokeAny(callables);
                      System.out.println("Result: " + result); // Result:  First task
              
                      executorService.shutdown();
                  }
              }
              ~~~
              

            - `invokeAll()` 方法调用所有作为参数传入的 `Callable` 对象。它将一个 tasks 集合分配给一个 `ExecutorService`，使每一个都 run。结果以 `Future` 对象的列表形式返回，这些对象可用于获取每个被调用对象的 execution 的结果。

            - 
              ~~~
              public class InvokeAllExample {
                  public static void main(String[] args) throws InterruptedException, ExecutionException {
                      ExecutorService executorService = Executors.newSingleThreadExecutor();
                      Set<Callable<String>> callables = new HashSet<>();
                      callables.add(() -> "First task");
                      callables.add(() -> "Second task");
              
                      List<Future<String>> futures = executorService.invokeAll(callables);
                      for (Future<String> future : futures) {
                          System.out.println("Future: " + future.get()); // Future: First task
                                                                         // Future: Second task
                      }
              
                      executorService.shutdown();
                  }
              }
              ~~~
              

          - 使用 shutdown 和 shutdownNow 方法进行 Termination

            - 现在让我们学习如何结束一个 `ExecutorService` process。

            - 在某些情况下，`ExecutorService`s 非常有用，例如当一个 app 需要处理不规则出现的 tasks，或者当 tasks 的数量在 compile time 未知时。另一方面，一个 app 可能到达它的终点却未被停止，因为一个等待中的 `ExecutorService` 会导致 JVM 继续 running。为了正确地 shut down 一个 `ExecutorService`，我们有 `shutdown()`和 `shutdownNow()` APIs。

            - 当没有 task 需要处理时，`ExecutorService` 不会被自动 destroyed。它会保持 alive 并等待新的 work 出现。你必须停止这个 `ExecutorService` 对象，因为一个 `ExecutorService` 对象中的 threads 不会自己停止。

            - `shutdown()` 方法不会导致 `ExecutorService` 的立即 destruction。它会使 `ExecutorService` 停止接受新的 tasks，并在所有 running threads 完成它们当前的工作后 shut down：

            - 
              ~~~
              executorService.shutdown();
              ~~~
              

            - `shutdownNow()` 方法尝试立即 destroy `ExecutorService`，并返回一个未被从 queue 中取出的 tasks 的列表。然而，这个方法并不保证所有 running threads 会在同一时间被停止：

            - 
              ~~~
              executorService.shutdownNow();
              ~~~
              

            - 最后，让我们讨论使用 `awaitTermination()` 方法进行 termination。这个方法会阻塞调用它的 thread，直到 `ExecutorService` 已经 shut down 或者一个给定的 time-out 发生。

            - 下面是一个调用 `ExecutorService` `awaitTermination()` 方法的示例：

            - 
              ~~~
              public class AwaitTerminationExample {
                  public static void main(String[] args) {
                      ExecutorService executor = Executors.newFixedThreadPool(3);
              
                      for (int i = 0; i < 3; i++) {
                          executor.execute(() ->
                                  System.out.println("Thread running in: " + Thread.currentThread()));
                          // Thread running in: Thread[pool-1-thread-3,5,main]
                          // Thread running in: Thread[pool-1-thread-2,5,main]
                          // Thread running in: Thread[pool-1-thread-1,5,main]
                      }
              
                      // Prevent new tasks from being submitted
                      executor.shutdown();
              
                      try {
                          // Wait 10 seconds for the tasks to terminate
                          if (!executor.awaitTermination(10, SECONDS)) {
                              // Cancel currently executing tasks
                              executor.shutdownNow();
                              
                              // Wait 60 seconds for tasks to respond
                              if (!executor.awaitTermination(60, SECONDS)) {
                                  System.err.println("Pool did not terminate");
                              }
                          }
                      } catch (InterruptedException ex) {
                          // Cancel if the current thread was interrupted
                          executor.shutdownNow();
                          // Preserve the interrupt status
                          Thread.currentThread().interrupt();
                      }
              
                  }
              }
              ~~~
              

            - `awaitTermination()` 方法通常在调用 `shutdown()` 或 `shutdownNow()` 之后被调用。

          - 结论

            - `ExecutorService`s 是 `Thread` 类在管理 threads 方面的一种替代方案，并有助于最小化复杂的代码。 借助 `ExecutorService` 类，我们可以通过内部利用一个 thread pool 来管理 resources。

            - 在完成任务以及不再需要的 services 之后，我们总是必须 shut down 一个 executor service。否则，JVM 将永远不会 terminate。

            - 在许多情况下，我们会遇到快速创建一个对象的困难。有时我们在 resources 方面有问题，必须固定 threads 的数量。Thread pool 会在这方面帮助我们。
