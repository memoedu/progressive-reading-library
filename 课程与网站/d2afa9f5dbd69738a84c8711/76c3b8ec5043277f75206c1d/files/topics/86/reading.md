# Thread synchronization

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### Thread synchronization

          - 并发地使用来自多个 threads 的 [shared data](https://hyperskill.org/learn/step/3557) 可能导致 unexpected 或 erroneous 的 behavior。幸运的是，Java 提供了一种 mechanism 来控制多个 threads 对任意类型的 shared resource 的 access。这个 mechanism 被称为 [**thread synchronization**](https://hyperskill.org/learn/step/3557)。

          - 重要的 terms 和 concepts

            - 在我们开始在代码中使用 synchronization 之前，让我们介绍一下我们将要使用的 terms 和 concepts。

            - 1）一个 [**critical section**](https://hyperskill.org/learn/step/3557) 是一段访问 shared resources 的代码区域，并且不应由多个 threads 在同一时间执行。一个 shared resource 可以是 variable、file、input/output port、database 或其他东西。

            - 让我们考虑一个例子。一个 class 有一个名为 `counter` 的 [static field](https://hyperskill.org/learn/step/3557)：

            - 
              ~~~
              public static long counter = 0;
              ~~~
              

            - 两个 threads 并发地 increment 这个 field（increase by 1）10 000 000 次。最终的 value 应该是 20 000 000。但是，正如我们在之前的 topics 中讨论过的，结果常常可能是错的，例如 10 999 843。

            - 发生这种情况是因为有时一个 thread 看不到另一个 thread 对 shared data 所做的 changes，并且有时一个 thread 可能看到 [non-atomic operation](https://hyperskill.org/learn/step/3557) 的一个 intermediate value。这些就是我们在处理 shared data 时应对的 visibility 和 atomicity 问题。

            - 这就是为什么由多个 threads 进行 increasing value 是一个 **critical section**。当然，这个例子非常简单，一个 critical section 可能复杂得多。

            - 2） 这个 **monitor** 是一种特殊的 mechanism，用于控制对一个 object 的 [concurrent access](https://hyperskill.org/learn/step/3557)。在 Java 中，每个 object 都有一个关联的 implicit monitor。一个 thread 可以 acquire 一个 monitor，然后其他 threads 不能在同一时间 acquire 这个 monitor。它们会等待，直到 owner（acquire 了这个 monitor 的 thread）release 它。

            - 因此，一个 thread 可以被一个 object 的 **monitor** locked，并等待它的 release。这个 mechanism 让 programmers 能够保护 **critical sections** 不被多个 threads concurrently accessed 。

          - synchronized keyword

            - 保护代码不被多个 threads 并发访问的“经典”且最简单的方式是使用 keyword **synchronized**。

            - 它以两种不同的形式使用：

              - [synchronized method](https://hyperskill.org/learn/step/3557)（一个 static 或一个 instance method）

              - [synchronized blocks](https://hyperskill.org/learn/step/3557) 或 statements（在一个 static 或一个 instance method 内部）

            - 一个 synchronized method 或 block 需要一个 object 来锁定 threads。与这个 object 关联的 monitor 控制对指定 critical section 的 concurrent access。在同一时间，只有一个 thread 可以执行一个 synchronized block 或 method 中的代码。其他 threads 会被阻塞，直到 synchronized block 或 method 内的 thread 退出它。

          - Static synchronized methods

            - 当我们使用 **synchronized** keyword 来 synchronize static methods 时，monitor 就是这个 class 本身。在同一时间，只有一个 thread 可以执行一个 synchronized static method 的 body。这可以概括为 *"one thread per class"*。

            - 这里是一个 class 的 example，它有一个单独的 synchronized [static method](https://hyperskill.org/learn/step/3557)，名为 `doSomething`。

            - 
              ~~~
              class SomeClass {
                  public static synchronized void doSomething() {
                      String threadName = Thread.currentThread().getName();
                      System.out.println(String.format("%s entered the method", threadName));
                      System.out.println(String.format("%s leaves the method", threadName));
                  }
              }
              ~~~
              

            - 这个 method `doSomething` 被声明为 synchronized，所以同一时间只有一个 thread 能 execute 它。这个 method 是在 `SomeClass` class 的 object 上 synchronized 的，这个 static method 属于该 class。Java 为每个 class 创建一个单独的特殊 object。要获取它，使用 class name 加上 `.class` prefix。在我们的情况下它是 `SomeClass.class`。

            - 让我们从两个 threads 并发地 call 这个 method。结果将总是类似于：

            - 
              ~~~
              Thread-0 entered the method
              Thread-0 leaves the method
              Thread-1 entered the method
              Thread-1 leaves the method
              ~~~
              

            - 不可能有多个 thread 同时 execute 这个 method 内部的 code。

          - Instance synchronized methods

            - Instance methods 是在 instance（object）上 synchronized 的。这个 monitor 是拥有该 method 的当前 `this` object。如果我们有一个 class 的两个 instances，每个 instance 都有自己的 monitor 用于 synchronization。

            - 只有一个 thread 能在特定 instance 的 synchronized [instance method](https://hyperskill.org/learn/step/3557) 中 execute code。但不同的 threads 可以同时 execute 不同 objects 的 methods。这可以总结为 *"one thread per instance"*。

            - 这里是一个 class 的 example，它有一个单独的 synchronized instance method，名为 `doSomething`。这个 class 还有一个 constructor 用于区分 instances。

            - 
              ~~~
              class SomeClass {
                  private String name;
              
                  public SomeClass(String name) {
                      this.name = name;
                  }
              
                  public synchronized void doSomething() {
                      String threadName = Thread.currentThread().getName();
                      System.out.println(String.format("%s entered the method of %s", threadName, name));
                      System.out.println(String.format("%s leaves the method of %s", threadName, name));
                  }
              }
              ~~~
              

            - 这里是一个用于创建 threads 的 class，它接收一个 `SomeClass` 的 instance：

            - 
              ~~~
              class MyThread extends Thread {
                  private SomeClass someClass;
              
                  public MyThread(SomeClass someClass) {
                      this.someClass = someClass;
                  }
              
                  @Override
                  public void run() {
                      someClass.doSomething();
                  }
              }
              ~~~
              

            - 让我们创建这个 class 的两个 instances 以及三个 threads 来 invoke `doSomething`。第一个和第二个 threads 接收这个 class 的同一个 instance，而第三个 thread 接收另一个。

            - 
              ~~~
              SomeClass instance1 = new SomeClass("instance-1");
              SomeClass instance2 = new SomeClass("instance-2");
              
              MyThread first = new MyThread(instance1);
              MyThread second = new MyThread(instance1);
              MyThread third = new MyThread(instance2);
              
              first.start();
              second.start();
              third.start();
              ~~~
              

            - 结果将看起来像这样：

            - 
              ~~~
              Thread-0 entered the method of instance-1
              Thread-2 entered the method of instance-2
              Thread-0 leaves the method of instance-1
              Thread-1 entered the method of instance-1
              Thread-2 leaves the method of instance-2
              Thread-1 leaves the method of instance-1
              ~~~
              

            - 如你所见，没有 threads 同时 execute `instance-1` 的 `doSomething` 中的 code。试着运行它很多次。

          - Synchronized blocks (statements)

            - 有时你只需要 synchronize 一个 method 的一部分。这可以通过使用 synchronized blocks (statements) 来实现。它们必须指定一个 object 用于 locking threads。

            - 这里是一个 class，它有一个 static 和一个 instance method。两个 methods 都是 unsynchronized 的，但内部有 synchronized 的部分。

            - 
              ~~~
              class SomeClass {
                  public static void staticMethod() {
                      // unsynchronized code
                      ...
                      synchronized (SomeClass.class) { // synchronization on object of SomeClass class
                          // synchronized code
                          ...
                      }
                  }
              
                  public void instanceMethod() {
                      // unsynchronized code
                      ...
                      synchronized (this) { // synchronization on this instance
                          // synchronized code
                          ...
                      }
                  }
              }
              ~~~
              

            - `staticMethod` 内部的 block 是在 `SomeClass.class` object 上 synchronized 的，这意味着只有一个 thread 能在这个 block 中 execute code。

            - `instanceMethod` 内部的 block 是在 `this` instance 上 synchronized 的，这意味着只有一个 thread 能 execute 这个 instance 的 block。但其他某个 thread 能够同时 execute 不同 instances 的 block。

            - Synchronized blocks 可能类似于 synchronized methods，但它们允许 programmers 只 synchronize methods 中必要的部分。

          - Conclusion

            - 我们已经涵盖了 **synchronized** keyword——基本的 thread synchronization mechanism。使用它，你可以 control 对 critical sections 的 access，并确保只有一个 thread 处理受保护的 code 片段。这个 keyword 既可以应用于 static 和 instance methods，也可以应用于 [code blocks](https://hyperskill.org/learn/step/3557)。static 和 instance methods 之间的主要区别是 synchronization monitor。将 synchronized keyword 应用于 static method 会使用 class object 作为 monitor。Instance method synchronization 使用 instance 本身作为 monitor。将 synchronization 应用于 block 是最灵活的方式。它允许配置 critical section 的边界以及指定 synchronization monitor。
