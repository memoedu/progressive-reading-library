# Shared data

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### Shared data

          - 在 threads 之间 Sharing data

            - 属于同一个 process 的 Threads share 这个 common memory（它被称为 **Heap**）。它们可以通过使用 [shared data](https://hyperskill.org/learn/step/3610) 在 memory 中进行 communicate。为了能够从多个 threads access 同一份 data，每个 thread 必须有一个指向这份 data 的 reference（通过一个 object）。下面的图片展示了这个想法。

            - ![](../../media/6c756ecf077a31371969ce07b0364d4abd84fce9e99e92396fd84224828e6ab0.png)

            - **单个 process 的 Multiple threads 拥有指向 Heap 中 objects 的 references**

            - 让我们考虑一个例子。这里有一个名为 `Counter` 的 class。

            - 
              ~~~
              class Counter {
              
                  private int value = 0;
              
                  public void increment() {
                      value++;
                  }
              
                  public int getValue() {
                      return value;
                  }
              }
              ~~~
              

            - 这个 class 有两个 methods：`increment` 和 `getValue`。每次调用 `increment` 都会向 field `value` 中 add 1，而调用 `getValue` 则 returns 这个 field 的当前 value。

            - 这里有一个 extends `Thread` 的 class：

            - 
              ~~~
              class MyThread extends Thread {
              
                  private final Counter counter;
              
                  public MyThread(Counter counter) {
                      this.counter = counter;
                  }
              
                  @Override
                  public void run() {
                      counter.increment();
                  }
              }
              ~~~
              

            - `MyThread` 的 constructor 接收一个 `Counter` 的 instance 并将其存储到这个 field 中。method `run` invokes 这个 `counter` object 的 method `increment`。

            - 现在让我们创建一个 `Counter` 的 instance 和两个 `MyThread` 的 instances。两个 `MyThread` 的 instances 都拥有对同一个 `counter` object 的相同 reference。

            - 
              ~~~
              Counter counter = new Counter();
              
              MyThread thread1 = new MyThread(counter);
              MyThread thread2 = new MyThread(counter);
              ~~~
              

            - 现在让我们看看当我们逐个启动两个 threads 并打印出 `counter.getValue().` 的 result 时会发生什么

            - 
              ~~~
              thread1.start(); // start the first thread
              thread1.join();  // wait for the first thread
              
              thread2.start(); // start the second thread
              thread2.join();  // wait for the second thread
              
              System.out.println(counter.getValue()); // it prints 2
              ~~~
              

            - 正如你自己尝试后所看到的，result 是 2，因为两个 threads 通过使用一个 reference 来 work with 同一份 data。

            - 在这个例子中，我们启动了第一个 thread 并等待它完成它的 work（到这时发生了一次 increment），然后我们启动了第二个 thread 并等待它也完成它的 work（increment 又发生了一次）。result 完全如我们所预期的那样。

            - 当你在不同的 threads 中编写 work with 同一份 data concurrently 的 code 时，理解以下几点很重要：

              - 有些 operations 是 non-atomic；

              - 由一个 thread 执行的 variable 的 changes 可能对其他 threads 是 invisible 的；

              - 如果 changes 是 visible 的，它们的 order 可能不是（reordering）。

            - 现在让我们进一步了解这些。

          - Thread interference

            - 一个 [non-atomic operation](https://hyperskill.org/learn/step/3610) 是一个由多个 steps 组成的 operation。一个 thread 可能 operate 在由另一个 thread 执行的 non-atomic operation 的 intermediate value 上。这导致了一个被称为 **[thread interference](https://hyperskill.org/learn/step/3610)****：**由多个 threads 执行的 non-atomic operations 的 steps 序列可能 overlap。

            - 让我们先解释为什么 **increment** 是一个 non-atomic operation 以及它究竟如何工作。作为一个例子，再次考虑 class `Counter` 。

            - 
              ~~~
              class Counter {
              
                  private int value = 0;
              
                  public void increment() {
                      value++; // the same thing as value = value + 1   
                  }
              
                  public int getValue() {
                      return value;
                  }
              }
              ~~~
              

            - 注意：在前面的例子中，两个 threads 并没有同时 work with 这份 data。在第二个 thread 启动之前，第一个已经 terminated。

            - 这个 operation `value++` 可以被 decomposed 成三个 steps：

              - read 当前的 value；

              - 将这个 value increment 1；

              - 将 incremented 的 value write back 到 field 中；

            - 由于这个 increment operation 是 non-atomic 的，并且需要 3 个 steps 才能 work，当两个 threads 调用同一个 `Counter` instance 的 method `increment` 时，可能会发生 **thread interference**。

            - 同样地，这个 operation `value--` 也可以被 decomposed 成三个 steps。

            - 假设我们有一个 `Counter` class 的 instance：

            - 
              ~~~
              Counter counter = new Counter();
              ~~~
              

            - 这个 field 的 initial value 是 0。

            - 现在，如果 `Thread A` invokes 这个 instance 的 method `increment`，并且 `Thread B` 也在同一时间 invokes 这个 method，那么会发生以下情况：

              - **Thread A\:** 从 variable 中 read value。

              - **Thread A\:** 将 read 的 value increment 1。

              - **Thread B\:** 从 variable 中 read value（它 read 到一个 intermediate value 0）。

              - **Thread A\:** 将 result write 到 variable 中（现在，这个 field 的 current value 是 1）。

              - **Thread B\:** 将 read 的 value increment 1。

              - **Thread B\:** 将 result write 到 variable 中（现在，这个 field 的 current value 是 1）。

            - 在这种情况下，从两个 threads 调用 method `increment` 之后，我们可能会得到 unexpected result（1 而不是 2）。这意味着 `Thread A` 的 result 丢失了，被 `Thread B` overwritten。尽管有时 result 可能是正确的，但这种特定的 interleaving 是可能的。

            - 我们刚刚看到了 increment 和 decrement 是如何成为 non-atomic operations 的。在本 topic 中，我们不会讨论这个问题可能如何被 solved，现在只需记住它。

            - 让我们考虑另一种情况：对 64-bit values 的 assignment。这可能令人惊讶，但即使在有些平台上，对 `double` 和 `long` types（64-bits）的 fields 的 reading 和 writing 也可能不是 atomic 的。

            - 
              ~~~
              class MyClass {
              
                  long longVal; // reading and writing may be not atomic
              
                  double doubleVal; // reading and writing may be not atomic
              }
              ~~~
              

            - 这意味着当一个 thread 向一个 [variable](https://hyperskill.org/learn/step/3610) write 一个 value 时，另一个 thread 可以 access 一个 intermediate result（例如，只 write 了 32 个 bits）。要使这些 operations 成为 atomic 的，fields 应该使用 `volatile` keyword 来 declared。

            - 
              ~~~
              class MyClass {
              
                  volatile long longVal; // reading and writing are atomic now
              
                  volatile double doubleVal; // reading and writing are atomic now
              }
              
              ~~~
              

            - 对其他 [primitive types](https://hyperskill.org/learn/step/3610)（boolean, byte, short, int, char, float）的 fields 的 reading 和 writing 被保证是 **atomic** 的。

            - 在大型 applications 中，**thread interference** bugs 可能难以 detect。

          - threads 之间的 Visibility

            - 有时，当一个 thread changes shared data 时，另一个 thread 可能不会 notice 这些 changes，或者以不同的顺序 obtain 它们。这意味着不同的 threads 可能对同一份 data 持有 inconsistent views。

            - 原因各不相同，包括为 threads caching values、compiler optimization 等等。幸运的是，大多数 programmers 不需要详细理解这些原因。所需要的只是一种从一开始就避免它们的策略。

            - **Example.** 这里有一个 `int` field，已定义并初始化：

            - 
              ~~~
              int number = 0;
              ~~~
              

            - 这个 field 在两个 threads 之间共享：`Thread A` 和 `Thread B`。

            - `Thread A` increments 这个 `number` by 5。

            - 
              ~~~
              number += 5;
              ~~~
              

            - 紧接着，`Thread B` 在 standard output 中 prints `number`：

            - 
              ~~~
              System.out.println(number);
              ~~~
              

            - 输出可能是 0 或 5，因为无法保证 `Thread A` 所做的 change 对 `Thread B` 是 visible**。**

            - 正如我们已经提到的，keyword `volatile` 用于 **visibility**。要使一个 thread 对某个 value 所做的 changes 对其他 threads 可见，我们应该用 keyword `volatile` 来 declare 这个 field。

            - 
              ~~~
              volatile int number = 0;
              ~~~
              

            - 当这个 field 被声明为 **volatile** 时，一个 thread 对这个 field 所做的所有 changes 都保证在另一个 thread 从该 field 读取 value 时对它 visible。

            - `volatile` keyword 可以写在 instance 和 [static fields](https://hyperskill.org/learn/step/3610) [declaration](https://hyperskill.org/learn/step/3610) 中。

          - visibility 的其他情况

            - 有时我们不需要写 `volatile` keyword。以下 procedures 也会保证 visibility：

              - 一个 thread 在 **before starting** 一个新 thread 之前所做的 variables 的 changes，总是对新 thread visible；

              - 一个 thread 内部的 variables 的 changes，在它成功从该 thread 上的一个 `join` 返回之后，总是对任何其他 threads visible（我们在本主题开头用过这一条）。

            - 我们现在不会考虑所有现有的保证 visibility 的方式。它们通过一种名为 **"Happens-before"** 的特殊 relationship 被 formalized。目前，请记住 `volatile` 的用法以及上面两种情况。

          - 关于 volatile keyword 的更多内容

            - 再次说明，`volatile` keyword 让我们能使一个 thread 对某个 field 所做的 changes 对其他 threads visible。这个 keyword 还使对 `double` 和 `long` fields 的 writing 成为 atomic。但这个 keyword 并不会使 increment/decrement 及类似 operations 成为 atomic。

            - 事实上，关于 `volatile` 还有更抽象、更复杂的内容，但我们暂时跳过这些信息。
