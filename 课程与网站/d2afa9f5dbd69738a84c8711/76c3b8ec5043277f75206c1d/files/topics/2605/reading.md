# Semaphores

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### Semaphores

          - 在生活的许多方面，我们会发现自己处于这样的情境：对某样东西有极大的需求，但可用的只有那么多。以商场停车场为例。在 Black Friday 期间，停车场在你眨两下眼之前就停满了，而现在你四处游荡，却看不到一个停车位。使用 concurrent processes 与此并无不同，只不过我们面对的不是 cars，而是 threads。

          - 在本主题中，我们将了解 `Semaphore` class，它旨在帮助我们有效地 controlling shared resources。

          - Initializing

            - 一个 `Semaphore` object 最恰当的描述是带有 counter 的 lock。我们可以通过传入 **permits** 的数量作为参数来创建一个 `Semaphore`。每当一个 thread 想要访问由 `Semaphore` guarded 的 resource 时，都需要一个 permit 。因此，这个 counter 决定了可以同时 gain entry 的 threads 的最大数量。

            - 
              ~~~
              // Create a Semaphore with two permits to issue.
              Semaphore semaphore = new Semaphore(2);
              
              ~~~
              

            - Java API 还允许我们通过设置构造函数的 **fair flag** 来定义 semaphore 的 **fairness**。新初始化的 `Semaphore` 随后将基于 **FIFO** （first in, first out） 工作。接下来的 access 将被授予队列中已被 blocked 时间最长的那个 thread。

            - 
              ~~~
              Semaphore fairSemaphore = new Semaphore(2, true);
              
              ~~~
              

            - 注意：如果你没有在构造函数中显式设置 fair flag，它默认将是 `false`。

            - 在下一节中，我们将了解 waiting queue 的可能成因，这样你就会明白为什么 fairness 这一概念会变得重要。

          - Some important methods

            - 现在我们有了自定义的 `Semaphore`，但我们如何从中获取 permits 呢？

              - `public void acquire()` method 将 obtain 一个 permit，并将可用 permits 的数量 reduce 一。如果没有剩余的 permits，调用它的 thread 将被 blocked。

              - 如果有一个 permit 可用，`public boolean tryAcquire()` method 会 acquire 一个 permit 并 decrement counter，与 `acquire()` 类似。然后，它返回 `true`。否则，不会获得任何 permit，并返回 `false`。

            - 返回值并不是区分这两个 functions 的唯一之处。细心的读者可能已经注意到，我们还没有说明如果 `tryAcquire()` 返回 `false`，当前 thread 会发生什么。这是因为 `tryAcquire()` 会立即返回，无论调用的结果如何。因此，即使可以 acquire 一个 permit，调用它的 thread 也不会再次尝试访问该 resource。另一方面，如果一个 thread 被 blocked，它将保持 blocked，直到再次有 permit 可用。

            - 
              ~~~
              semaphore.acquire();
              System.out.println(semaphore.availablePermits()); // = 1
              semaphore.acquire();
              System.out.println(semaphore.availablePermits()); // = 0
              System.out.println(semaphore.tryAcquire()); // false
              semaphore.acquire(); //blocked
              ~~~
              

            - 你可能会问，一个 permit 如何才能再次变得可用呢？

            - `release()` method 会给我们答案。调用 `release()` function 的 thread 会主动放弃对 [shared resource](https://hyperskill.org/learn/step/25127) 的访问，同时将 `Semaphore` 的 counter increment 一。正如我们所说，如果在一个 permit 被 released 时恰好有一个 thread 正在 waiting，它将被 unblocked 并获得访问权。

            - 
              ~~~
              semaphore.release();
              // A blocked thread will get access after this point
              ~~~
              

            - 谁来决定接下来哪个 thread 获得访问权？是 `Semaphore`？还是程序员？真相介于两者之间。这正是我们的 **fair flag** 发挥作用的地方。默认情况下，如果有多个 threads 正在 waiting，很难预测接下来哪个 thread 获得访问权。但如果你设置了 fair flag，threads 将按照它们开始 waiting 的顺序 unblock。这是一种防止 **[thread starvation](https://hyperskill.org/learn/step/25127)** 的简单方法，在那种情况下，一个 thread 由于随机性而总是 waiting 其他 threads。

          - The parking lot

            - 让我们通过详细阐述之前的类比来结束对 `Semaphores` 的认识！想象一下，许多购物者正涌入商场的停车场（毕竟今天是 Black Friday）。他们都试图停车，但只剩下两个车位。这个小小的 demo program 使用 `Semaphore` class 说明了这一情况。

            - 
              ~~~
              public class ParkingLot {
                  public static void main(String[] args) {
                      Semaphore sem = new Semaphore(2);
                      for (int i = 0; i < 50; ++i) {
                          Car car = new Car("Car #" + i, sem, 3000L);
                          car.goShopping();
                      }
                  }
              }
              class Car extends Thread {
                  private final Semaphore semaphore;
                  private final long timeout; // ms
              
                  public Car(String name, Semaphore semaphore, long timeout) {
                      super(name);
                      this.semaphore = semaphore;
                      this.timeout = timeout;
                  }
              
                  public void goShopping() {
                      start();
                  }
              
                  @Override
                  public void run() {
                      try {
                          if (!semaphore.tryAcquire()) {
                              System.out.println(Thread.currentThread().getName() + " waits for parking");
                              semaphore.acquire();
                          }
                          System.out.println(Thread.currentThread().getName() + " parked");
                          Thread.sleep(timeout); // shopping
                      } catch (InterruptedException e) {
                          System.out.println(Thread.currentThread().getName() + ": shopping was interrupted");
                          e.printStackTrace();
                      } finally {
                          System.out.println(Thread.currentThread().getName() + " left");
                          semaphore.release();
                      }
                  }
              }
              ~~~
              

            - 从标准输出中你可以看到，所有正在运行的 threads 都试图从 `Semaphore` 中 acquire 一个 permit（parking space），但一次只允许两个。

            - 
              ~~~
              ...
              Car #1 parked
              Car #5 parked
              Car #2 waits for parking
              Car #4 waits for parking
              Car #3 waits for parking
              Car #6 waits for parking
              Car #1 left
              Car #5 left
              Car #2 parked
              Car #3 parked
              Car #3 left
              Car #2 left
              Car #4 parked
              Car #6 parked
              ...
              ~~~
              

            - `sleep()` method 并不是这段代码的必要部分——它唯一的目的是“slow down”这些 threads，以便我们更容易跟上正在发生的事情。你可以尝试在没有 `sleep()` 调用的情况下运行代码——程序的行为不会改变。

            - 如果这段代码一开始看起来有点令人困惑，那完全没关系。目前，你只需专注于 `run()` method 的内容，因为它包含了我们在本主题中讨论的代码。我们保留了周围程序的代码，以便你可以运行它并进行实验。如果你不理解它，也不用担心。我们将在其他主题中更详细地了解它！

          - Conclusion

            - 在这个 topic 中，我们已经对 semaphores 以及如何在 multithreading applications 中 take advantage of 它们做了一些说明。欢迎在你未来的 projects 中使用它们。以下是我们讨论的内容：

              - semaphores 是什么，以及如何 initialize 它们。

              - 一个 thread 如何从一个 semaphore 中 acquire 和 release permits。

            - 在 multithreading environment 中 programming 从来都不容易，但既然你现在已经掌握了 `Semaphore` class 的力量，你驯服自己的 threads 的机会就大多了！
