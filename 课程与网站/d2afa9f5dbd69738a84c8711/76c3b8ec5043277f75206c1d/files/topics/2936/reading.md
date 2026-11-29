# Atomics

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### Atomics

          - 你是否厌倦了处理 multi-threaded applications 中的 race conditions 和 synchronization problems？不用再找了，看看 **[atomic variables](https://hyperskill.org/learn/step/29304)** 吧。无需 explicit synchronization，atomic variables 就提供了一种快速而有效的方式来执行 [thread-safe](https://hyperskill.org/learn/step/29304) operations。
             在本主题中，我们将了解 Java 中的 atomic variables、它们如何工作，以及它们为何对 concurrent programming 如此重要。到本章结束时，你将牢固掌握如何使用 atomic variables 来创建更可靠、更高效的多线程程序。让我们开始吧！

          - non-atomic operations 的问题

            - 在多线程系统中，多个线程可能同时访问并修改相同的 variables，从而导致 race conditions 和其他 synchronization problems。像 increment 和 decrement operations 这样的常规 [non-atomic operations](https://hyperskill.org/learn/step/29304) 并不是 **thread-safe**，这意味着如果多个线程试图同时访问同一个 variable，它们可能导致存储错误的值。
               考虑一个 counter 程序示例，其中多个线程试图增加一个共享的 counter variable。

            - 一个不是 thread-safe 的糟糕 counter class 可能看起来像这样：

            - 
              ~~~
              public class BadCounter {
                  private int count = 0;
              
                  public void increment() {
                      count++;
                  }
              
                  public int getCount() {
                      return count;
                  }
              }
              
              ~~~
              

            - 这个实现的问题在于 `increment()` method 不是 atomic。为了更新一个 variable 的值，我们必须先从 memory 中读取当前值，更新读取到的值，然后再把更新后的值写回 memory。如果这不是以 atomic 方式完成的，两个线程可能并发执行 `increment()`，最终互相覆盖对方的修改。取决于线程的时序，如果初始 count 是 0 且两个线程同时使用 `increment()`，那么 count 最终可能是 1 而不是 2。

          - atomic operations 来救场

            - 使用 atomic variables，你可以在没有 explicit synchronization 的情况下执行 thread-safe operations。一个 **atomic operation** 是作为一个单一的、不可分割的工作单元执行的操作。换句话说，一个 atomic operation 要么完全执行，要么完全不执行。对 atomic variables 的所有操作都保证是 thread-safe 的。当一个线程执行操作时，它会获得 atomic variable 上的一个 **lock** ，以防止其他线程的 concurrent modification。这确保了 atomic variable 的值始终准确且一致。

            - 让我们考虑前面那个基本 counter 的例子。为了使这个 counter thread-safe，我们可以使用 atomic variable 而不是普通的 integer。下面是一个使用 `AtomicInteger` 的 thread-safe counter 示例：

            - 
              ~~~
              import java.util.concurrent.atomic.AtomicInteger;
              
              public class GoodCounter {
                  private AtomicInteger count = new AtomicInteger(0);
              
                  public void increment() {
                      count.incrementAndGet();
                  }
              
                  public int getCount() {
                      return count.get();
                  }
              }
              
              ~~~
              

            - 在这种情况下，`AtomicInteger` class 的 `incrementAndGet()` method 是一个 atomic operation。当一个线程调用这个 method 时，它会获取 `count` variable 上的一个 lock，以确保没有其他线程能同时修改它。这保证了 `count` variable 始终被正确 increment，即使多个线程同时访问它也是如此。

          - Atomics API

            - Java `java.util.concurrent.atomic` package 提供了一组 classes，它们对各种类型的 variables 实现 atomic operations。这些 classes 是：

              - `AtomicBoolean`：对一个 `boolean` value 提供 atomic operations。

              - `AtomicInteger`：对一个 `int` value 提供 atomic operations。

              - `AtomicLong`：对一个 `long` value 提供 atomic operations。

              - `AtomicReference`：对一个 object reference 提供 atomic operations。

            - 这些 classes 中的每一个都提供了一组 methods，用于对其对应类型执行 atomic operations。让我们聚焦于 `AtomicInteger` class 并探索它的 methods：

              - `get()` 返回 `AtomicInteger` 的当前值。

            - 
              ~~~
              // create an AtomicInteger with an initial value of 0
              AtomicInteger atomicInt = new AtomicInteger(0);
              
              // get the current value of the AtomicInteger
              int currentValue = atomicInt.get();
              
              System.out.println(currentValue); // = 0
              ~~~
              

              - `getAndAdd(int delta)` 将 `delta` 加到 `AtomicInteger` 的当前值上，并返回旧值。

            - 
              ~~~
              int oldValue = atomicInt.getAndAdd(10);
              
              System.out.println(atomicInt); // = 10
              System.out.println(oldValue); // = 0
              
              ~~~
              

              - `getAndDecrement()` 将 `AtomicInteger` 的当前值 decrement 1，并返回旧值。

            - 
              ~~~
              oldValue = atomicInt.getAndDecrement();
              
              System.out.println(atomicInt); // = 9
              System.out.println(oldValue); // = 10
              
              ~~~
              

              - `getAndIncrement()` 将 `AtomicInteger` 的当前值 increment 1，并返回旧值。

            - 
              ~~~
              oldValue = atomicInt.getAndIncrement();
              
              System.out.println(atomicInt); // = 10
              System.out.println(oldValue); // = 9
              
              ~~~
              

              - `getAndSet(int newValue)` 将 `AtomicInteger` sets 为 `newValue` 并返回 old value。

            - 
              ~~~
              oldValue = atomicInt.getAndSet(42);
              
              System.out.println(atomicInt); // = 42
              System.out.println(oldValue); // = 10
              ~~~
              

              - `addAndGet(int delta)` 将 `delta` adds 到 `AtomicInteger` 的 current value，并返回 new value。

            - 
              ~~~
              int newValue = atomicInt.addAndGet(5);
              
              System.out.println(atomicInt); // = 47
              System.out.println(newValue); // = 47
              ~~~
              

              - `decrementAndGet()` 将 `AtomicInteger` 的 current value decrements 了 1，并返回 new value。

            - 
              ~~~
              newValue = atomicInt.decrementAndGet();
              
              System.out.println(newValue); // = 46
              ~~~
              

              - `incrementAndGet()` 将 `AtomicInteger` 的 current value increments 了 1，并返回 new value

            - 
              ~~~
              newValue = atomicInt.incrementAndGet();
              
              System.out.println(newValue); // = 47
              ~~~
              

              - 如果 current value 等于 `expect`，`compareAndSet(int expect, int update)` 会 atomically sets 该 value 为 `update`。

            - 
              ~~~
              boolean success = atomicInt.compareAndSet(10, 20);
              
              System.out.println(atomicInt); // = 47
              System.out.println(success); // = false
              ~~~
              

              - `weakCompareAndSet(int expect, int update)` atomically sets 该 value 为 `update` 如果 current value 等于 `expect`. 

              - `compareAndSet()` 与 `weakCompareAndSet()` 之间的 main difference 在于它们的 memory semantics。`compareAndSet()` 方法提供了 strong memory consistency guarantee，这意味着一个 thread 在调用它之前所做的任何 changes，对之后其他 threads 对它的任何调用都是 visible 的。

              - 另一方面，`weakCompareAndSet()` 提供的 memory consistency 较少。它只确保一个 thread 在调用 `weakCompareAndSet()` 之前所做的 modifications，对同一 thread 后续对 `weakCompareAndSet()` 的调用是 visible 的。这种方法对其他 threads 所做的 modifications 的 visibility 不作任何承诺。

              - `set(int newValue)` 将该 value sets 为 `newValue`。

            - 
              ~~~
              atomicInt.set(50);
              
              System.out.println(atomicInt); // = 50
              ~~~
              

              - `lazySet(int newValue)`：该 value 最终会被 updated 为 `newValue`，但这并不保证任何执行 `get()` 的 thread 会看到 new value。操作的 order 也可能被改变。这种 ordering guarantees 的缺失可能带来某些 performance advantages。由于无需与其他 threads 进行 synchronize，该 operation 可以比其他提供 ordering guarantees 的 atomic operations 更 **rapidly** 且以更少的 overhead 完成。

            -  The names of the methods listed above were chosen with care, and the order of the words in the names reflects the functionality of the methods. When creating your own method, try to give it a meaningful name that gives the user a clear idea of what the method does without constantly looking up its documentation. 

          - Optimistic vs. pessimistic locking

            - 上面提到的 `compareAndSet(expectedValue, newValue)` 方法可用于一种称为 **[optimistic locking](https://hyperskill.org/learn/step/29304)** 的 pattern。在这种 pattern 中，多个 threads 可以并发地访问和修改一个 shared resource，而无需 full lock 或阻塞其他 threads。

            - optimistic locking 的基本思想是读取该 resource 的 current value，对该 value 执行一些 computations 或 modifications，然后尝试使用 `compareAndSet()` 将 modified value atomically set 回该 resource。如果 `compareAndSet()` operation 成功，则 alteration 完成，该 thread 可以继续。如果失败，则另一个 thread 已经修改了该 resource，该 thread 必须以某种方式处理该 failure。

            - 下面是一个如何实现这种 pattern 的示例：

            - 
              ~~~
              AtomicInteger sharedResource = new AtomicInteger(0);
              
              while (true) {
                  int currentValue = sharedResource.get();
                  int modifiedValue = computeNewValue(currentValue); //do some work on the obtained value
                  
                  if (sharedResource.compareAndSet(currentValue, modifiedValue)) {
                      // The modification was successful, we can continue
                      break;
                  } else {
                      // Another thread modified the shared resource in the meantime,
                      // we must start over from the beginning
                      continue;
                  }
              }
              
              ~~~
              

            - 在这个示例中，该 loop 会一直继续，直到 `compareAndSet` operation 成功，这意味着 modification 已成功，该 thread 可以继续。 

            - `compareAndSet()` 函数利用了 CPU 的低层 **Compare-And-Swap**（CAS）operation。该 operation 允许将一个 value 写入一个 memory address，但仅当该位置的 current value 与一个 expected value 匹配时才行。CAS operation 在 concurrent programming 中经常被用于执行 atomic operations，例如 `compareAndSet()`。

            - 相比之下，**[pessimistic locking](https://hyperskill.org/learn/step/29304)** 是指一个 thread 在访问或修改一个 shared resource 之前先获得其 **full lock**。pessimistic locking 成本更高，并可能导致 contention 和其他 threads 的 blocking，但它提供更好的 consistency guarantees，在某些情况下可能更合适。

            - 在 performance 方面，optimistic locking 通常比 pessimistic locking 更快且更具 scalable，因为它避免了 acquiring 和 releasing locks 的 overhead。然而，optimistic locking 可能引起 conflicts 和 retries，如果 conflict rate 显著，则会拖慢系统的整体 throughput。

            - 最后，optimistic locking 与 pessimistic locking 之间的选择应取决于该 application 的独特需求以及所期望的 performance 与 consistency 之间的平衡。理解这两种方法之间的 trade-offs 使你能够选择最适合你的 application 的 locking strategy。

          - Conclusion

            - 让我们总结一下你在这个 topic 中学到的内容：

              - 你了解了 atomic 与 non-atomic operations 之间的区别，以及为什么 atomic operations 对 concurrent programming 是 essential 的。

              - 我们涵盖了 Java 中 atomic variables 的概念，以及如何使用它们对 shared resources 进行 safe、concurrent 的 modification。

              - 我们介绍了 `Atomics` API，它提供了一组用于处理 atomic variables 的 classes 和 methods，并探讨了这些 classes 和 methods 的一些关键 features 和 use cases。

              - 在 optimistic locking 与 pessimistic locking 之间的选择取决于 application 的具体 requirements，以及 performance 与 consistency 之间可接受的 trade-offs。

            - 总体而言，Atomics API 是任何从事 concurrent 或 multi-threaded programming 的 Java developer 的 essential tool。通过使用 atomic variables 以及该 API 提供的 atomic classes 和 methods，developers 可以确保他们的 code 在面对 concurrent modification 时是 safe 且 correct 的，同时还能获得更好的 performance 和 scalability。
