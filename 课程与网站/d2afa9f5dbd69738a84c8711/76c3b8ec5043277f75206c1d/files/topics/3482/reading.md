# Thread synchronization. Synchronized in action

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### Thread synchronization. Synchronized in action

          - 我们已经覆盖了 synchronized keyword 的基础。主要思想很简单，但正如经常发生的那样，devil is in the details。还有一些更复杂的情况需要理解。让我们通过例子来看它们。

          - 一个 synchronized counter

            - 这里有一个例子。它是一个 synchronized counter，带有两个 synchronized instance methods：`increment` 和 `getValue`。

            - 
              ~~~
              class SynchronizedCounter {
                  
                  private int count = 0;
              
                  public synchronized void increment() {
                      count++;
                  }
              
                  public synchronized int getValue() {
                      return count;
                  }
              }
              ~~~
              

            - 当多个 threads 在同一个 instance 上 invoke `increment` 时，不会出现问题，因为 **synchronized** keyword 保护着 shared field。一次只有一个 thread 能 change 这个 field。其他 threads 会等待，直到当前 thread releases 这个 monitor。对变量 `count` 的所有 changes 都是 visible 的。

            - *Java Language Specification* 保证，如果一个 thread 所做的 changes 对其他 threads 是 visible 的，前提是它们 synchronize 在同一个 monitor 上。具体来说，如果一个 thread 在一个 [shared data](https://hyperskill.org/learn/step/36501)（例如一个 variable）中 change 了内容，并且在一个 [synchronized block](https://hyperskill.org/learn/step/36501) 或 method 中 releases 这个 monitor，那么其他 threads 在 acquiring 同一个 monitor 之后就能看到所有 changes。

            - 方法 `getValue` 不 modify 这个 field；它只 reads 当前值。我们 synchronize 这个方法，以便 reading thread 总是 gets 实际值。没有 synchronization，就无法保证 reading thread 会 see `count` 的更新值。

            - 这里有一个名为 `Worker` 的 class，它 extends `Thread`。这个 class 接收一个 `SynchronizedCounter` 的 instance，并 calls 方法 `increment` 10,000,000 次。

            - 
              ~~~
              class Worker extends Thread {
              
                  private final SynchronizedCounter counter;
              
                  public Worker(SynchronizedCounter counter) {
                      this.counter = counter;
                  }
              
                  @Override
                  public void run() {
                      for (int i = 0; i < 10_000_000; i++) {
                          counter.increment();
                      }
                  }
              }
              ~~~
              

            - 以下代码创建一个 `SynchronizedCounter` 的 instance，starts threads，并 prints 结果。

            - 
              ~~~
              SynchronizedCounter counter = new SynchronizedCounter();
              
              Worker worker1 = new Worker(counter);
              Worker worker2 = new Worker(counter);
              
              worker1.start();
              worker2.start();
              
              worker1.join();
              worker2.join();
              
              System.out.println(counter.getValue()); // the result is 20_000_000
              ~~~
              

            - 有时，在以下这些情况下，你不需要 synchronize 那些只 read shared data 的 methods（包括 getters）：

              - 当你确定 reading thread 在读取一个 field 之前，在所有 writing threads 上都成功 returns from `join`。这适用于上面的代码，所以我们可以从 `getValue` 中移除 synchronized keyword。

              - 当一个 shared field 使用 `volatile` keyword 时。 在这种情况下，你总是会 see 这个 field 的实际值。

            - 在决定不 synchronize read methods 时要小心。

          - 一个 monitor 与多个 synchronized methods 和 blocks

            - **重要：**一个 object 或一个 class 只有一个 monitor，并且只有一个 thread 能在同一个 monitor 上 execute synchronized code。

            - 这意味着，如果一个 class 有多个 synchronized [instance methods](https://hyperskill.org/learn/step/36501)，并且一个 thread invokes 其中一个，那么其他 threads 在第一个 thread releases 这个 instance 的 monitor 之前，不能在同一个 instance 上 execute 这些 methods 中的任何一个。

            - 这里有一个例子：一个带有三个 instance methods 的 class。两个 methods 是 synchronized 的，第三个有一个内部的 synchronized block。两个 methods 和这个 block 都 synchronize 在 `this` instance 的 monitor 上。

            - 
              ~~~
              class SomeClass {
                  public synchronized void method1() {
                      // do something useful
                  }
              
                  public synchronized void method2() {
                      // do something useful
                  }
              
                  public void method3() {
                      synchronized (this) {
                          // do something useful
                      }
                  }
              }
              ~~~
              

            - 如果一个 thread invokes `method1` 并 executes 方法内部的 statements，那么其他 thread 不能 execute `method2` 内部的 statements，也不能 execute `method3` 中 synchronized block 内的 statements，因为 `this` monitor 已经被 acquired。这些 threads 会等待 monitor 的 release。

            - 当使用一个 class monitor 时，同样的行为也是正确的。

          - Reentrant synchronization

            - 一个 thread 不能 acquire 另一个 thread 拥有的 lock。但一个 thread 可以 acquire 它已经拥有的 lock。这种行为被称为 [**reentrant synchronization**](https://hyperskill.org/learn/step/36501)。

            - 看一下下面的 example：

            - 
              ~~~
              class SomeClass {
              
                  public static synchronized void method1() {
                      method2(); // legal invocation because a thread has acquired monitor of SomeClass
                  }
              
                  public static synchronized void method2() {
                      // do something useful
                  }
              }
              ~~~
              

            - 上面的 code 是正确的。当一个 thread 位于 `method1` 内部时，它可以 invoke `method2`，因为这两个 methods 都在同一个 object（`SomeClass.class`）上 synchronized。

          - Fine-grained synchronization

            - 有时一个 class 有几个从不一起使用的 fields。可以用同一个 monitor 来保护这些 fields，但在这种情况下，尽管它们相互独立，也只有一个 thread 能访问其中一个 field。为了提高 concurrency rate，可以使用一种以额外 objects 作为 monitors 的 idiom。

            - 下面是一个 example：一个带有两个 methods 的 class。这个 class 在一个特殊 field 中存储对每个 method 的 calls 次数。

            - 
              ~~~
              class SomeClass {
                  private int numberOfCallingMethod1 = 0;
                  private int numberOfCallingMethod2 = 0;
              
                  private final Object lock1 = new Object(); // an object for locking
                  private final Object lock2 = new Object(); // another object for locking
              
                  public void method1() {
                      System.out.println("method1...");
              
                      synchronized (lock1) {
                          numberOfCallingMethod1++;
                      }
                  }
              
                  public void method2() {
                      System.out.println("method2...");
                      
                      synchronized (lock2) {
                          numberOfCallingMethod2++;
                      }
                  }
              }
              ~~~
              

            - 如你所见，这个 class 有两个额外的 fields，它们是用于为每个 [critical section](https://hyperskill.org/learn/step/36501) 分离 monitors 的 locks。

            - 如果我们有一个该 class 的 instance，一个 thread 可以在第一个 method 的 synchronized block 内工作，同时另一个 thread 可以在第二个 method 的 synchronized block 内工作。

          - Synchronization 与程序的 performance

            - 记住，由 synchronization mechanism 保护的 code 在同一时间只能由一个 thread 执行。这会降低程序的 parallelism 和 responsiveness。

            - 不要 synchronize 你所有的 code。尽量只在确实必要时使用 synchronization。确定要 synchronized 的 code 的小部分。有时，与其 synchronizing 整个 method（如果该 method 很复杂），不如使用一个 synchronization block。
