# Collections and thread-safety

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Thread-safe collections

###### Collections and thread-safety

          - Classic collections 与 multithreading

            - 正如你已经知道的，多个 threads 可能 concurrently 访问同一份 data。如果我们不使用某种 synchronization，这常常会导致不同的问题。

            - 当多个 threads 访问一个 collection 时，会出现类似的问题：

              - 大多数 classic collections，如 `ArrayList`、`LinkedList`、`HashMap` 等，都是 non-synchronized，因此它们不提供 thread-safety；

              - 有一组旧的 collections，如 `Vector`、`Stack` 和 `Hashtable`，它们是完全 synchronized 的并且是 [thread-safe](https://hyperskill.org/learn/step/4984)，但它们的性能很低；

              - 当一个 thread 正在 iterate 一个 non-thread-safe collection，而另一个 thread 试图向其中 add 一个新 element 时，我们就会得到一个名为 `ConcurrentModificationException` 的 runtime exception；

              - 当多个 threads 向一个 non-thread-safe collection 写入和读取时，一个 thread 所做的某些写入可能对其他 threads 不可见。

            - 下面的程序演示了当两个 threads 向同一个 collection add elements 时出现的 race condition。

            - 
              ~~~
              import java.util.ArrayList;
              
              public class NeedOfConcurrentCollectionsDemo {
              
                  public static void main(String[] args) throws InterruptedException {
                      ArrayList<Integer> numbers = new ArrayList<>();
              
                      Thread writer = new Thread(() -> addNumbers(numbers));
                      writer.start();
              
                      addNumbers(numbers); // add number from the main thread
              
                      writer.join(); // wait for writer thread
              
                      System.out.println(numbers.size()); // the result can be any
                  }
              
                  private static void addNumbers(ArrayList<Integer> target) {
                      for (int i = 0; i < 100_000; i++) {
                          target.add(i);
                      }
                  }
              }
              ~~~
              

            - 预期结果是 200000（100000 + 100000），但实际上，每次运行这段代码时它都会变化。list 的某些 elements 丢失了。

            - 我们启动了程序三次，得到以下结果：

            - 
              ~~~
              196797
              154802
              181359
              ~~~
              

            - 你也可以自己试一试。

            - 所以，在多线程环境中使用 standard collections 而不进行显式 synchronization 是个坏主意。不过，同样地，这种 synchronization 可能导致较差的性能以及大型程序中难以发现的错误。

          - Concurrent collections

            - 为了避免与自定义 synchronization 相关的所有问题，Java Class Library 提供了适用于多线程应用程序的替代 collection implementations，它们是完全 thread-safe 的。你可以在 `java.util.concurrent` package 中找到它们，其中包含 lists、queues、maps 和其他 collections，这使得开发现代 Java 应用程序更加容易。

            - 这些 [concurrent collections](https://hyperskill.org/learn/step/4984) 让你在许多情况下可以避免自定义 synchronization，同时它们具有接近 classic collections 的高性能。Concurrent collections 不使用 `synchronized` keyword，而是依赖更复杂的 synchronization primitives 和 lock-free algorithm，这使它们既 thread-safe 又 high-performance。然而，如果你并不真正需要 multithreading，就使用 classic collections，因为它们仍然比 concurrent ones 更高效。

            - 你稍后会学习不同类型的 concurrent collections。
