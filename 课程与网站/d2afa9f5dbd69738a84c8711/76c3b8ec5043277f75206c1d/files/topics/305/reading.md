# Concurrent queues

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Thread-safe collections

###### Concurrent queues

          - 最流行的 [concurrent collections](https://hyperskill.org/learn/step/4987) 之一是 **[concurrent queue](https://hyperskill.org/learn/step/4987)**。Concurrent queues 经常被用来通过交换数据（messages、tasks、units of work 或其他东西）来组织一个应用内多个 threads 之间的 communication。为了实现这种 communication，若干 threads 应当持有对同一个 queue 的 reference 并调用它的 methods。

          - 你已经知道，一个 queue 是按照 **first-in-first-out principle**（FIFO）工作的 collection：第一个被添加到 queue 的 element 将是第一个被 removed 的。

          - ConcurrentLinkedQueue 的 Thread-safety

            - 最简单的 concurrent queue 类型是 `ConcurrentLinkedQueue`。`ConcurrentLinkedQueue` 与一个标准 queue 非常相似，但是是 **[thread-safe](https://hyperskill.org/learn/step/4987)** 的。它有两个名为 `add` 和 `offer` 的 methods，用于将一个 element 添加到 queue 的 tail。

            - 下面的例子演示了这个 concurrent queue 的 thread safety。该程序使用两个 threads 向这个 queue 添加新的 elements，然后打印 elements 的总数：

            - 
              ~~~
              import java.util.Queue;
              import java.util.concurrent.ConcurrentLinkedQueue;
              
              public class ConcurrentQueueDemo {
              
                  public static void main(String[] args) throws InterruptedException {
                      // assign a thread-safe implementation
                      Queue<Integer> numbers = new ConcurrentLinkedQueue<>();
              
                      Thread writer = new Thread(() -> addNumbers(numbers));
                      writer.start();
              
                      addNumbers(numbers); // add numbers from the main thread
              
                      writer.join(); // wait for the writer thread
              
                      System.out.println(numbers.size()); // prints 200_000
                  }
              
                  private static void addNumbers(Queue<Integer> target) {
                      for (int i = 0; i < 100_000; i++) {
                          target.add(i);
                      }
                  }
              }
              ~~~
              

            - 这个程序总是打印 200000，这并不令人意外。正如预期的那样，没有 element 丢失。你可以按需多次启动这个程序。所以，`ConcurrentLinkedQueue` 是 thread-safe 的。如果我们想要 iterate over 这个 queue 的 elements，也不存在 `ConcurrentModificationException`。

            - 注意，这个 queue 提供的任何单个 operation 都是 thread-safe 的。然而，如果我们把这样的 operations 组合进一个 method 或一串 statements 中，这组 operations 将不是 thread-safe 的。

            - 此外，`ConcurrentLinkedQueue` 的 bulk operations（添加、移除或检查多个 elements），例如 `addAll`、`removeIf` 和 `forEach`，*不*保证以 atomically 的方式执行。

          - Threads 之间的 Communication

            - 下图演示了如何使用一个 queue 组织 threads 之间的 communication。一个 thread 将 elements 添加到 queue 的 tail，而另一个 thread 从它的 head 取出 elements。

            - ![](../../media/eb604f0c73d1966b929263b9a4e7edd7433eac64ea3d10a80e49a7d22d29f831.png)

            - 在这里，`Queue` 必须是 thread-safe 的。否则，它将无法正确工作。

            - 当多于两个 threads 通过一个 queue 交互时，thread-safe 的 communication 也是可能的。

            - ![](../../media/8d3d253c6ca5288669494874f0818af3f7aca5bca7dd125ae6462a1b069afb55.png)

            - threads 的数量可以与此图中不同。

            - 假设我们想使用一个 concurrent queue 在两个 threads 之间交换数据。一个 thread 将生成三个 numbers，而另一个 thread 将接受这些 numbers 并打印它们。`poll` method 可以获取一个 concurrent queue 当前的第一个 element。它返回这个 element，或者如果 queue 为空则返回 `null`。

            - 下面是一段带有 `sleep` 次调用的代码片段，以使输出更可预测。`generator` 和 `poller` threads 使用一个 concurrent queue 进行交互，并且没有数据丢失，因为该 queue 是完全 thread-safe 的。

            - 
              ~~~
              import java.util.Queue;
              import java.util.concurrent.ConcurrentLinkedQueue;
              import java.util.concurrent.TimeUnit;
              
              public class GeneratorDemo {
              
                  public static void main(String[] args) {
                      Queue<Integer> queue = new ConcurrentLinkedQueue<>();
              
                      Thread generator = new Thread(() -> {
                          try {
                              queue.add(10);
                              TimeUnit.MILLISECONDS.sleep(10);
                              queue.add(20);
                              TimeUnit.MILLISECONDS.sleep(10);
                              queue.add(30);
                          } catch (Exception e) {
                              e.printStackTrace();
                          }
                      });
              
                      Thread poller = new Thread(() -> {
                          int countRead = 0;
                          while (countRead != 3) {
                              Integer next = queue.poll();
                              if (next != null) {
                                  countRead++;
                              }
                              System.out.println(next);
                              try {
                                  TimeUnit.MILLISECONDS.sleep(10);
                              } catch (Exception e) {
                                  e.printStackTrace();
                              }
                          }
                      });
              
                      generator.start();
                      poller.start();
                  }
              }
              ~~~
              

            - 下面是一个可能输出的例子：

            - 
              ~~~
              null
              10
              20
              null
              30
              ~~~
              

            - 在实践中，输出可能不同，但所有 numbers 都应当被打印。

          - Composite operations

            - concurrent queue 的每个标准 method 都提供 thread safety。然而，如果你想组合若干个 methods，则没有这样的保证。

            - 假设你想向一个 concurrent queue 添加两个 elements，使它们彼此相邻：

            - 
              ~~~
              public static void addTwoElements(ConcurrentLinkedQueue<Integer> queue, int e1, int e2) {
                  queue.add(e1); // (1)
                  queue.add(e2); // (2)
              }
              ~~~
              

            - 这个方法只会在我们有一个 writing thread 的情况下按指定的 order add 两个 elements。如果有更多 writing threads，一个 thread 可能 perform (1)，而另一个可能 intervene 并做同样的事。之后，第一个 thread 可能 perform (2)。因此，在某些情况下 order 可能被 broken。这个问题出现是因为这个方法不是 **atomic**。

            - 如上所述，像 `addAll` 这样的 bulk methods 不是 atomic，并且无助于避免这个问题：

            - 
              ~~~
              queue.addAll(List.of(e1, e2));
              ~~~
              

            - 这个问题只能通过 external synchronization 解决，例如：

            - 
              ~~~
              public static synchronized void addTwoElements(ConcurrentLinkedQueue<Integer> queue, int e1, int e2) {
                  queue.add(e1); // (1)
                  queue.add(e2); // (2)
              }
              ~~~
              

            - 在这种情况下，你需要确保所有 update 这个 queue 的 operations 都是 synchronized，而不仅仅是方法 `addTwoElements`。
