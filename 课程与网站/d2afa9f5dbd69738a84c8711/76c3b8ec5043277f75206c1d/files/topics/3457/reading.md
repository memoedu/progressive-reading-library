# CountDownLatch

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### CountDownLatch

          - 在 multi-threaded programming 中，一个常见的挑战是管理 threads 之间的 dependencies，明确确保某个特定的 thread 在特定的其他 threads 完成它们的 tasks 之前不会 proceed。固有的复杂性来自 thread execution 的独立性质，其中每个 thread 通常以自己的节奏并按不可预测的顺序完成它的 tasks。Java 提供了一套 synchronization mechanisms 来有效管理这些 inter-thread dependencies，包括 [synchronized blocks](https://hyperskill.org/learn/step/36167)、locks 和 semaphores。这些工具提供了多种方式来协调 threads 的 execution，从而实现更可控、更可预测的 multi-threaded behavior。

          - Mechanism

            - 在 multi-threaded programming 中，我们经常遇到特定 threads 的 execution 依赖于其他 threads 完成 tasks 的场景。以下是一些典型情况：

              - **Single thread dependency.** 想象一个负责从文件加载数据的 "DataLoader" thread。多个 "DataProcessor" threads 正在等待 data load completion 以启动它们的 processing。

              - **Multiple thread dependency.** 考虑这样一个场景：我们在一个大型数字数组中搜索最大值。该 task 被划分给一组 worker threads，每个都搜索数组的一个 segment。另一个 thread 等待所有 worker threads 完成，以聚合和处理结果。

              - **Operation Count Dependency.** 想象一个能够同时处理固定数量请求的 server。这个 server thread 需要等待的不是一组 threads，而是一个 operation 被完成特定次数。

            - 处理这些情况需要一个健壮的 synchronization mechanism，而这正是 `CountDownLatch` 发挥作用的地方。`CountDownLatch` 的核心概念是提供一个 synchronization aid，允许一个或多个 threads 等待，直到在其他 threads 中执行的一组 operations 完成。这个 mechanism 确保特定 tasks 在其他 tasks proceed 之前完成，从而有效协调多个 threads 的 execution。

            - `CountDownLatch` 的运行原理依赖于基于计数的 mechanism。这个 latch 用一个特定的 count 初始化，表示要完成的 tasks 数量或要完成的 threads 数量。当每个 task 结束时，相应的 thread 在这个 latch 上调用 `countDown()` method，使 count 递减。依赖于这些 tasks 完成的 threads 调用 `await()` method。这个调用会阻塞 dependent threads 的 execution，直到 count 达到零。

            - `CountDownLatch` 的一个关键方面是它的不可逆性：一旦 count 达到零，它就不能被 reset。这一特性使它特别适用于 "one-off" synchronization 场景，在这些场景中 count 在程序的 execution 期间不会发生变化。通过使用 `CountDownLatch`，开发者可以有效地编排 threads 的 execution，确保关键代码段按特定顺序执行，或者在 proceed 之前满足某些前置条件。

          - API

            - Java 中的 `CountDownLatch` class 是一个 synchronization utility，它使用 countdown mechanism 使 threads 能够等待特定 operations 完成。`CountDownLatch` 的关键组成部分是它的 constructor 和若干 methods：

            - 这里是 **constructor**：

              - `CountDownLatch(int count)`：这个 constructor 用一个指定的 count 初始化一个新的 `CountDownLatch` instance。 

              - 
                ~~~
                import java.util.concurrent.CountDownLatch;
                ...
                CountDownLatch latch = new CountDownLatch(1);
                ~~~
                

            - 以下是 **methods**：

              - `void await() throws InterruptedException`：使调用它的 thread 等待，直到这个 latch 的 count 达到零。需要注意的是，这是一个 blocking call，会使这个 thread 无限期等待，直到 count 达到零。

              - `boolean await(long timeout, TimeUnit unit) throws InterruptedException`：同样使调用它的 thread 等待，直到这个 latch 的 count 达到零，但只等待到指定的 waiting time 为止。 

              - 
                ~~~
                import java.util.concurrent.TimeUnit;
                ...
                latch.await();  // blocking call
                latch.await(600, TimeUnit.SECONDS);
                ~~~
                

              - `void countDown()`：使这个 latch 的 count 递减，如果 count 达到零，则释放所有 waiting threads。

              - `long getCount()`：返回当前的 count。

              - `String toString()`：返回一个标识这个 latch 及其状态的 string。这个 state 包含字符串 "Count =" 后跟当前的 count。 

              - 
                ~~~
                latch.countDown(); // count down from 1 to 0
                latch.getCount(); // 0
                latch.toString(); // java.util.concurrent.CountDownLatch@65ab7765[Count = 0]
                ~~~
                

            - 务必记住，`CountDownLatch` 是一个一次性的 synchronization aid：一旦 count 达到零，它就不能被 reset。如果你需要一个可复用的 synchronization aid，可以考虑使用 `CyclicBarrier` 或 `Semaphore`。

          - Use cases

            - 让我们来完善一下 `CountDownLatch` 的 use cases 的 recap。

              - **Coordinating thread startup**：在一个系统中，多个 threads 需要在 main processing 之前执行 initialization tasks，此时可以使用 `CountDownLatch` 来确保所有 threads 在系统继续之前完成它们的 initialization。

              - **Managing parallel tasks**：当一组 tasks 要由多个 threads 并发执行，并且有必要等待所有 tasks 完成后再继续时，`CountDownLatch` 作为 synchronization tool 来管理这些 threads。

              - **Testing multi-threaded code**：`CountDownLatch` 在涉及 multi-threaded code 的 testing 场景中是一个有价值的工具。它能够模拟 [critical sections](https://hyperskill.org/learn/step/36167)，并确保被测代码在这些条件下按预期运行。

              - **Synchronization in producer-consumer scenarios**：在涉及多个 producer threads 生成数据、多个 consumer threads 处理数据的场景中，`CountDownLatch` 可以确保所有 producers 在 consumers 开始处理之前完成它们的 tasks。

              - **Parallel computation and aggregation**：对于可以划分为可并行执行的 subtasks 的 tasks，可以使用 `CountDownLatch` 来确保在 results 被 aggregated 之前所有 subtasks 都已完成。在最终 result 取决于所有 subtasks 完成的场景中，这种 synchronization 至关重要。

            - 在接下来的章节中，我们将通过代表 multi-threaded programming 中常见场景的 code examples 来说明 `CountDownLatch` 的实际使用。

          - Single thread dependency example

            - 考虑这样一种情况：一个 "DataLoader" thread 负责从文件加载数据。与此同时，若干 "DataProcessor" threads 准备处理这些数据。然而，它们必须等到 `DataLoader` 完全加载数据之后才能开始它们的操作。

            - 你有一个 `Data` class：

            - 
              ~~~
              class SharedData {
                  private String data;
              
                  void load(String data) {
                      this.data = data;
                  }
              
                  String get() {
                      return data;
                  }
              }
              ~~~
              

            - 在这个场景中，我们有两种类型的 threads。第一种类型由 `dataLoaderThread` 表示，执行加载数据的 task：

            - 
              ~~~
              class WorkerDataLoader implements Runnable {
                  private final SharedData data;
                  private final CountDownLatch latch;
                  
                  WorkerDataLoader(SharedData data, CountDownLatch latch) {
                      this.data = data;
                      this.latch = latch;
                  }
              
                  @Override
                  public void run() {
                      System.out.println("DataLoader is loading data...");
                      try {
                          Thread.sleep(3000); // Simulating time taken to load data
                          data.load("Loaded Data");
                      } catch (InterruptedException e) {
                          e.printStackTrace();
                      }
                      System.out.println("DataLoader has completed loading data.");
                      latch.countDown();
                  }
              }
              ~~~
              

            - 这个场景中的第二种 thread 是 `dataProcessorThread`。这些 threads 负责处理 `DataLoader` thread 加载的数据：

            - 
              ~~~
              class WorkerDataProcessor implements Runnable {
                  private final SharedData data;
                  private final CountDownLatch latch;
              
                  public WorkerDataProcessor(SharedData data, CountDownLatch latch) {
                      this.data = data;
                      this.latch = latch;
                  }
              
                  @Override
                  public void run() {
                      try {
                          System.out.println("DataProcessor is waiting for data to be loaded...");
                          latch.await();
                          System.out.println("DataProcessor has received data: " + data.get());
                      } catch (InterruptedException e) {
                          e.printStackTrace();
                      }
                  }
              }
              ~~~
              

            - main class `DataLoaderProcessorExample` 编排 `DataLoader` 和 `DataProcessor` threads 的执行：

            - 
              ~~~
              public class DataLoaderProcessorExample {
                  public static void main(String[] args) throws InterruptedException {
                      CountDownLatch latch = new CountDownLatch(1);
                      SharedData data = new SharedData();
                      Thread[] dataProcessorThreads = new Thread[3];
                      for (int i = 0; i < dataProcessorThreads.length; i++) {
                          dataProcessorThreads[i] = new Thread(new WorkerDataProcessor(data, latch));
                          dataProcessorThreads[i].start();
                      }
                      Thread dataLoaderThread = new Thread(new WorkerDataLoader(data, latch));
                      dataLoaderThread.start();
                      dataLoaderThread.join();
                      for (Thread thread : dataProcessorThreads) {
                          thread.join();
                      }
                  }
              }
              ~~~
              

            - 在这段代码中，`DataLoader` thread 通过 sleeping 3 秒来模拟数据加载的 task。数据加载完成后，它在 `CountDownLatch` 上调用 `countDown()`，将 counter 递减。

            - 同时，`DataProcessor` threads 在 `CountDownLatch` 上调用 `await()`，使它们暂停执行，直到 counter 达到零。一旦 `DataLoader` thread 完成数据加载（由 counter 达到零来发出信号），`DataProcessor` threads 就被解除阻塞并继续数据处理。

          - Multiple thread dependency example

            - 假设我们要在一个大型数字 array 中搜索 maximum value，并且我们希望通过让每个 worker thread 搜索 array 的一部分来并行完成这件事。

            - 这是我们的 worker thread：

            - 
              ~~~
              class Worker implements Runnable {
                  private final CountDownLatch latch;
                  private final int[] numbers;
                  private final int start;
                  private final int end;
                  private final AtomicInteger globalMax;
              
                  public Worker(CountDownLatch latch, int[] numbers, int start, int end, AtomicInteger globalMax) {
                      this.latch = latch;
                      this.numbers = numbers;
                      this.start = start;
                      this.end = end;
                      this.globalMax = globalMax;
                  }
              
                  @Override
                  public void run() {
                      int localMax = Integer.MIN_VALUE;
                      for (int j = start; j < end; j++) {
                          localMax = Math.max(localMax, numbers[j]);
                      }
              
                      // update global max
                      int currentGlobalMax;
                      do {
                          currentGlobalMax = globalMax.get();
                          if (localMax <= currentGlobalMax) {
                              break;
                          }
                      } while (!globalMax.compareAndSet(currentGlobalMax, localMax));
              
                      latch.countDown();
                  }
              }
              ~~~
              

            - main class `ParallelSearchExample` 编排 worker threads 的执行：

            - 
              ~~~
              public class ParallelSearchExample {
              
                  private static final int[] numbers = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20};
                  private static final int NUM_THREADS = 4;
              
                  public static void main(String[] args) throws InterruptedException {
                      CountDownLatch latch = new CountDownLatch(NUM_THREADS);
                      AtomicInteger globalMax = new AtomicInteger(Integer.MIN_VALUE);
              
                      int segmentSize = numbers.length / NUM_THREADS;
              
                      for (int i = 0; i < NUM_THREADS; i++) {
                          int start = i * segmentSize;
                          int end = (i + 1) * segmentSize;
                          if (i == NUM_THREADS - 1) { // last segment should go to the end of the array
                              end = numbers.length;
                          }
                          Thread worker = new Thread(new Worker(latch, numbers, start, end, globalMax));
                          worker.start();
                      }
              
                      latch.await(); // wait for all workers to finish
              
                      System.out.println("Maximum number is " + globalMax.get());
                  }
              }
              
              ~~~
              

            - 在这个例子中，我们将这个 array 划分成若干 segments，并把每个 segment 分配给一个 worker thread。每个 worker 找到其 segment 中的 maximum，然后如果它的 local maximum 更大，就更新一个 global maximum。我们使用一个 `AtomicInteger` 来表示这个 global maximum，以确保这个 update 是 [thread-safe](https://hyperskill.org/learn/step/36167)。master thread（在这个例子中是 main thread）通过在 `CountDownLatch` 上调用 `await()` 来等待所有 workers 完成。一旦所有 workers 完成并且 latch count 达到 zero，master thread 就打印出这个 global maximum。

          - Operation count dependency 示例

            - 在这个例子中，一个 server thread 等待所有 requests 完成后再继续。一个单独的 thread 处理每个 request，一旦某个 request 完成，它就在 `CountDownLatch` 上调用 `countDown()`，使 count 递减。server thread 在 `CountDownLatch` 上调用 `await()`，导致它 block 直到 count 达到 zero：

            - 
              ~~~
              class WorkerServerThread implements Runnable {
                  private final CountDownLatch latch;
              
                  public WorkerServerThread(CountDownLatch latch) {
                      this.latch = latch;
                  }
              
                  @Override
                  public void run() {
                      try {
                          System.out.println("Server is waiting for all requests to be completed...");
                          latch.await();
                          System.out.println("All requests are completed. Server can now proceed to the next batch.");
                      } catch (InterruptedException e) {
                          e.printStackTrace();
                      }
                  }
              }
              ~~~
              

            - 一旦所有 requests 完成并且 count 达到 zero，server thread 就从其 blocking state 中被释放，并可以继续处理下一批 requests。

            - 
              ~~~
              class WorkerRequestThread implements Runnable {
                  private final CountDownLatch latch;
              
                  public WorkerRequestThread(CountDownLatch latch) {
                      this.latch = latch;
                  }
              
                  @Override
                  public void run() {
                      try {
                          System.out.println("Request " + Thread.currentThread().getName() + " is being processed.");
                          Thread.sleep(2000); // Simulating time taken to process the request
                          System.out.println("Request " + Thread.currentThread().getName() + " is completed.");
                          latch.countDown();
                      } catch (InterruptedException e) {
                          e.printStackTrace();
                      }
                  }
              }
              ~~~
              

            - main class，`ServerExample`，编排 server 和 request threads 的执行：

            - 
              ~~~
              public class ServerExample {
                  private static final int MAX_REQUESTS = 5;
              
                  public static void main(String[] args) throws InterruptedException {
                      CountDownLatch latch = new CountDownLatch(MAX_REQUESTS);
                      Thread[] requestThreads = new Thread[MAX_REQUESTS];
                      for (int i = 0; i < requestThreads.length; i++) {
                          requestThreads[i] = new Thread(new WorkerRequestThread(latch));
                          requestThreads[i].start();
                      }
                      Thread serverThread = new Thread(new WorkerServerThread(latch));
                      serverThread.start();
                      serverThread.join();
                      for (Thread thread : requestThreads) {
                          thread.join();
                      }
                  }
              }
              
              ~~~
              

          - Code testing 示例

            - `CountDownLatch` 也经常用于 testing multi-threaded code。它允许你模拟 critical sections，并确保被测试的 code 成功克服它们。例如，你可能有一个 test，它 spawn 多个 threads，而你希望确保所有这些 threads 在 test 继续之前完成某个特定 task。 

            - 
              ~~~
              class Counter {
                  private int value = 0;
              
                  synchronized void increment() {
                      value++;
                  }
              
                  synchronized int getValue() {
                      return value;
                  }
              }
              ~~~
              

            - 这是我们的 task：

            - 
              ~~~
              class CountingTask implements Runnable {
                  private final Counter counter;
                  private final CountDownLatch doneSignal;
              
                  CountingTask(Counter counter, CountDownLatch doneSignal) {
                      this.counter = counter;
                      this.doneSignal = doneSignal;
                  }
              
                  public void run() {
                      counter.increment();
                      doneSignal.countDown();
                  }
              }
              ~~~
              

            - 通过使用 `CountDownLatch`，你可以让这个 test 等待直到所有 threads 都完成这个 task，从而确保你的 test 只有在你的 code 的 multi-threaded 部分完成其工作后才继续。

            - 
              ~~~
              public class TestingExample {
                  @Test
                  public void testMultiThreadedCode() throws InterruptedException {
                      int numberOfThreads = 3;
                      CountDownLatch doneSignal = new CountDownLatch(numberOfThreads);
                      Counter counter = new Counter();
              
                      for (int i = 0; i < numberOfThreads; ++i) {
                          new Thread(new CountingTask(counter, doneSignal)).start();
                      }
              
                      doneSignal.await();
                      assertEquals(numberOfThreads, counter.getValue());
                  }
              }
              
              ~~~
              

          - CountDownLatch vs. Semaphore

            - `CountDownLatch` 和 `Semaphore` 都是 Java 中的 synchronization aids，可用于控制和管理的 thread execution，但它们用于不同的目的。

              - **CountDownLatch**

            - 当一个 thread（或一组 threads）需要等待一个或多个其他 threads 完成它们的 tasks 后才能继续时，使用 `CountDownLatch`。这个 latch 用一个 count 初始化，而 `await()` method 会 block 直到 count 达到 zero。其他 threads 可以通过调用 `countDown()` method 来减少 count。一旦 count 达到 zero，所有对 `await()` 的调用都立即返回。注意 count 不能被 reset。一旦它达到 zero，`CountDownLatch` 就不能再被使用了。

              - **Semaphore**

            - 另一方面，`Semaphore` 用于控制对 shared resource 的访问。它维护一组 permits，threads 可以 acquire permits（如果有可用的）来访问这个 shared resource。当一个 thread 用完这个 resource 后，它 release 这个 permit。如果没有可用的 permits，`acquire()` method 会 block 直到有一个 permit 变为可用。与 `CountDownLatch` 不同，`Semaphore` 可以被重复使用。当一个 permit 被 release 后，它会回到 pool 中，并可以被另一个 thread acquire。

              - **CyclicBarrier**

            - `CyclicBarrier` 与 `CountDownLatch` 类似，但它用于当一组 threads 必须到达一个共同的 barrier point 后才能继续的情况。当一个 thread 到达这个 barrier point（通过调用 `await()`）时，它会 block 直到所有其他 threads 都到达这个 barrier point。一旦所有 threads 都到达了这个 barrier point，它们就都可以继续。与 `CountDownLatch` 不同，`CyclicBarrier` 在所有 threads 都通过这个 barrier 后可以被重用。

            - 那么，何时使用哪一个？

              - 当你必须确保一个或多个 threads 等待其他 threads 完成它们的 tasks 时，使用 `CountDownLatch`。它是一种 synchronization aid，允许一个或多个 threads 等待直到在其他 threads 中执行的一组 operations 完成。

              - 当你需要控制对 shared resource 的访问时，使用 `Semaphore`，尤其是当这个 resource 对可以同时访问它的 threads 数量有限制时。它主要通过限制可以并发访问它的 threads 数量来保护一个 expensive 或 critical resource。

              - 当你有一组 threads 必须全部 wait for each other 到达一个 common barrier point 时，使用 `CyclicBarrier`。这常用于涉及 divide-and-conquer strategies 的 parallel algorithms，其中 algorithm 被分解为并行求解的 sub-parts。只有当所有 parts 都已被 solved 时，这些 solutions 才会被 combined。

            - 记住，在 `CountDownLatch` 和 `Semaphore` 之间的选择取决于你问题的具体细节。始终彻底分析你的情况，并在决定使用哪一个之前理解这些 classes 的 semantics。

          - Conclusion

            - 以下是对你在本主题中学到的内容的快速回顾：

              - Java 中的 `CountDownLatch` class 是一个强大的 concurrency utility，它 enables 多个 threads 之间的 synchronization。它允许一个或多个 threads wait，直到其他 threads 中的一组 operations completes，从而为管理 inter-thread dependencies 提供了一种简单而有效的 mechanism。

              - `CountDownLatch` constructor 使用指定的 count 初始化一个新 instance。它使用 `countDown()` 和 `await()` methods 来控制 threads。

              - 在 `CountDownLatch`、`CyclicBarrier` 和 `Semaphore` 之间的选择取决于你试图解决的具体问题。始终确保你充分理解你的 scenario，并为该任务选择合适的 tool。
