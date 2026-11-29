# ThreadLocal

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### ThreadLocal

          - 你学得越多，就越明白每一个 new step 都会打开更多 discovery 的空间。而 multithreading 也不例外。创建多个 threads 的可能性伴随着需要为每个 thread 提供 individual data 的问题。`ThreadLocal` class 就是我们将在这个 topic 中考虑的、针对这个问题的 solution。

          - 开始使用 ThreadLocal

            - 你需要记住的第一件事是，`ThreadLocal` 允许创建只会被某个 specific thread 访问的 variables。因此，每个 thread 都会拥有它自己的、独立初始化的 [variable](https://hyperskill.org/learn/step/23984) 的 copy。

            - 
              ~~~
              ThreadLocal<Integer> threadLocalValue = new ThreadLocal<>();
              ~~~
              

            - 是的，如你所见，它是 generic 的。

            - 有两个主要 methods 定义了 `ThreadLocal` 的 logic：`get` 和 `set`。

            - 
              ~~~
              threadLocalValue.set(123); // every thread sets its value, isolated from other threads
              int result = threadLocalValue.get(); // every thread gets its value, isolated from other threads
              ~~~
              

            - 在你 set 这个 value 之前，它等于 `null`。

            - 如果你想知道这个 thread-association 是如何工作的，先想一想你会如何实现它。这个问题的答案并不太复杂：在 `ThreadLocal` class 内部，有一个以 `threadLocalHashCode` 为 key、以你 set 的 value 为 value 的 `ThreadLocalMap`。

          - ThreadLocal 实战

            - 现在是时候看看 `ThreadLocal` 能做什么了！

            - 
              ~~~
              class MyRunnable implements Runnable {
                  private static final ThreadLocal<Integer> threadLocalCounter = new ThreadLocal<>();
              
                  public void run() {
              
                      if (threadLocalCounter.get() != null) {
                          threadLocalCounter.set(threadLocalCounter.get() + 1);
                      } else {
                          threadLocalCounter.set(0);
                      }
              
                      System.out.println("threadLocalCounter of " + Thread.currentThread().getName() + ": " + threadLocalCounter.get());
                  }
              }
              ~~~
              

            - `ThreadLocal` instances are typically private static fields because it allows classes to associate their states with a thread.

            - 让我们启动我们的 threads：

            - 
              ~~~
              MyRunnable commonRunnable = new MyRunnable();
              
              Thread t1 = new Thread(commonRunnable, "first thread");
              Thread t2 = new Thread(commonRunnable, "second thread");
              Thread t3 = new Thread(commonRunnable, "third thread");
              
              // start all threads
              t1.start();
              t2.start();
              t3.start();
              
              // wait for threads to end
              t1.join();
              t2.join();
              t3.join();
              ~~~
              

            - 输出将会是这样的：

            - 
              ~~~
              threadLocalCounter of second thread: 0
              threadLocalCounter of third thread: 0
              threadLocalCounter of first thread: 0
              ~~~
              

            - 在每个 thread 中，`threadLocalCounter` 都等于 zero，因为 `ThreadLocal` 的 value 只能被某个 specific thread 访问，所以 incrementing by one 永远不会发生。

            -  As you already know we can't predict the order of the output. 

          - 更多细节

            - 你可以把 `ThreadLocal` class 想象成一位 grandpa——它是在 Java 2 中创建的。但是，由于时间会留下痕迹，Java 8 中 functional programming 的出现给我们的 class 带来了些许变化：新增了 new method `withInitial`。

            - 它创建一个新的 `ThreadLocal` instance，并通过把 `Supplier` 作为 parameter 来 set 它的 initial value：

            - 
              ~~~
              ThreadLocal<Integer> threadLocalA = ThreadLocal.withInitial(() -> 1);
              ThreadLocal<List<String>> threadLocalB = ThreadLocal.withInitial(ArrayList::new);
              
              ~~~
              

            - 另一个常用的 method 是一个简单的 `remove`：

            - 
              ~~~
              threadLocalValue.remove(); // removes value of ThreadLocal for the current thread
              
              ~~~
              

          - 用……还是不用？

            - 还有最后一件事我们需要讨论：你什么时候使用这个 class？有两个主要情况：

              - 存储 thread-specific data（类似 `UserInfo`、`TransactionInfo`）

            - 想象你有一个 web server，它接收 requests 并且有许多 threads。每个 thread 都会向 database 发起 transactions（听起来像是一个常见的情况，你不觉得吗？）。把 transaction data 存储在 `ThreadLocal` 中会很方便。每个 thread 都会拥有它自己的 `ThreadLocal` copy，其中包含从 request 接收到的 transaction data。在处理 request 的过程中，thread 会获取 transaction data，或者在必要时修改它。Transaction data 会被存储，直到你的 thread 接收到一个新的 request 并更新它。

              - 使用 non-thread-safe classes（为每个 thread 创建该类的一个 instance）

            - 让我们考虑第二个 clause 的一个 example。`SimpleDateFormat` 是一个用于 formatting 和 parsing dates 的 class：

            - 
              ~~~
              public class MyRunnable implements Runnable {
              
                  // SimpleDateFormat is not thread-safe, so we have separate format instance for each thread
                  ThreadLocal<SimpleDateFormat> threadLocal = ThreadLocal.withInitial(() -> new SimpleDateFormat("yyyy/MM/dd HH:mm"));
              
                  @Override
                  public void run() {
                      System.out.println(Thread.currentThread().getName() + " default format = " + threadLocal.get().toPattern());
              
                      // change for specific thread
                      threadLocal.set(new SimpleDateFormat());
              
                      System.out.println(Thread.currentThread().getName() + " format = " + threadLocal.get().toPattern());
                  }
              }
              ~~~
              

            - 现在，让我们运行它：

            - 
              ~~~
              MyRunnable commonRunnable = new MyRunnable();
              
              Thread t1 = new Thread(commonRunnable, "first thread");
              Thread t2 = new Thread(commonRunnable, "second thread");
              Thread t3 = new Thread(commonRunnable, "third thread");
              
              // start all threads
              
              // wait for threads to end
              ~~~
              

            - 我们的 output 将会是：

            - 
              ~~~
              second thread default format = yyyy/MM/dd HH:mm
              third thread default format = yyyy/MM/dd HH:mm
              first thread default format = yyyy/MM/dd HH:mm
              first thread format = M/d/yy, h:mm a
              third thread format = M/d/yy, h:mm a
              second thread format = M/d/yy, h:mm a
              ~~~
              

            - 如你所见，每个 thread 的 format 都将其 value 从 default 改成了 standard 的那个。

          - 结论

            - 有传言说，`ThreadLocal` 是 interviews 中关于 multithreading 的热门讨论话题。那么，让我们为此做好准备：

              - `ThreadLocal` value 只能由特定的 thread 访问。

              - 通常，`ThreadLocal` instances 是 private static fields（该 class 将其 state 与一个 thread 关联）。

              - 用它来存储 thread-specific data，并处理 non-thread-safe classes。
