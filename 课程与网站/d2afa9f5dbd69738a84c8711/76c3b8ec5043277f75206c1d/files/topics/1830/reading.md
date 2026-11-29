# Thread-safe maps

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Thread-safe collections

###### Thread-safe maps

          - 欢迎回来，traveler，在你深入 concurrency 的旅程中！还记得你的一位朋友叫 `HashMap` 吗？今天该了解如何在 multithreaded environment 中处理 key-value 概念了。[Thread-safe maps](https://hyperskill.org/learn/step/17081) 相当流行。想象你基于一个 map 实现了一个 cache。你有两个 writer threads 和一个 reader thread。如果你使用 `HashMap`，就无法保证 reader thread 会看到 writer thread 在这些更改发生后立即做出的 updates。另一个问题是，writer thread 的一些 updates 可能会丢失，或者更改后的数据会处于 inconsistent state。

          - 所以如果你的 map 要被多个 threads 使用，有两条路可选：`ConcurrentHashMap` 和 `Collections.synchronizedMap`。让我们从第一个诞生的开始！

          - Collections.synchronizedMap

            - `Collections.synchronizedMap` 首次出现在 Java 2 中，它是标准 `java.util.Collections` class 的一个 [static method](https://hyperskill.org/learn/step/17081)。

            - `synchronizedMap` method 输入一个 classic Java map 并返回一个 thread-safe map。返回的 map 由输入 map 支持，并包含相同的 elements：

            - 
              ~~~
              Map<String, String> map = new HashMap<>();
              map.put("a", "Apple");
              map.put("b", "Banana");
              
              Map<String, String> synchronizedMap = Collections.synchronizedMap(map); // contains the same as the input map
              
              ~~~
              

            - 只使用返回的 map，否则你将无法确保 thread safety。

            - 让我们考虑以下示例。这里我们有两个 threads：`writer`，它向 map 中添加 non-negative numbers；以及 `main` thread，它向 map 中添加 negative numbers。

            - 
              ~~~
              public static void main(String[] args) throws InterruptedException {
                  Map<Integer, String> synchronizedNumbers = Collections.synchronizedMap(new HashMap<>());
              
                  Thread writer = new Thread(() -> addPositiveNumbers(synchronizedNumbers));
                  writer.start();
              
                  addNegativeNumbers(synchronizedNumbers); // add negative numbers from the main thread
              
                  writer.join(); // wait for the writer thread
              
                  System.out.println(synchronizedNumbers.size()); // the size is always 200_000
              }
              
              private static void addPositiveNumbers(Map<Integer, String> target) {
                  for (int i = 0; i < 100_000; i++) {
                      target.put(i, "Number is " + i);
                  }
              }
              
              private static void addNegativeNumbers(Map<Integer, String> target) {
                  for (int i = -100_000; i < 0; i++) {
                      target.put(i, "Number is " + i);
                  }
              }
              ~~~
              

            - 一切按预期工作，map 的最终 size 始终相同。然而，如果你进行实验，使用一个 classic non-synchronized map 而不是 `synchronizedMap`，返回的 map 的 size 可能完全不可预测。

            - 以下是 `Collections.synchronizedMap` 需要记住的主要 features：

              - synchronization 由一个 object 执行。

              - `synchronizedMap` 的 methods（因此所有 operations）受一个 lock 保护，这提供了 thread-safe access。

              - 要 iterate over 一个 `synchronizedMap`，你需要使用一个 **synchronized block***：*

            - 
              ~~~
              synchronized (synchronizedMap) {
                  Iterator<String> iterator = synchronizedMap.keySet().iterator();
                  while (iterator.hasNext()) {
                      // do important things
                      iterator.next();
                  }
              }
              ~~~
              

            - 没有 [synchronized block](https://hyperskill.org/learn/step/17081)，iterator 可能会抛出 `ConcurrentModificationException`。如果一个 thread 正在 iterate over 一个 map，而另一个 thread 试图修改我们的 map，就会发生这种情况。

              -  一次只有一个 thread 可以访问该 map，其他 threads 被阻塞。

          - ConcurrentHashMap

            - `ConcurrentHashMap` class 的创建是为了允许多个 threads 访问同一个 map 而不会互相阻塞，从而提升它们的 performance。你可以在 `java.util.concurrent` package 中找到 `ConcurrentHashMap`。此时你可能会想：`ConcurrentHashMap` class 怎么会如此出色？秘密在于 **Lock Striping**。这种 technique 意味着 lock 机制只发生在单独的 stripes（或 buckets）上，而不是整个 data structure 上。

            - 当一个 thread 访问某个 stripe 时，它只锁定那个 stripe，让其他 stripes 保持可用。你可以在下图中看到它的样子。

            - ![](../../media/73cdbb2148d4b5a284221d65e543c17b2e023e11e623047da07ab7d2cab9c219.png)

            - Lock Striping technique

            - 在 Java 的历史中，`ConcurrentHashMap` class 的内部实现发生了很大变化。自 Java 8 以来，它一直是我们所熟知的样子。让我们快速看看直到 Java 7 之前它是什么样的，以及之后它如何变化。

          - 早期实现

            - 首先，这两个版本有一个共同点：**[retrieval operations](https://hyperskill.org/learn/step/17081)**（例如 `get`）不会 block，并且会给出最近一次 update operations 的结果。

            - 直到 Java 7，`ConcurrentHashMap` 由若干个 `Segments` 组成，其中一个 `Segment` 是一个 specialized 且 concurrently readable 的 hash table。`Segments` 的数量在 `ConcurrentHashMap` 的 constructor 中给出，称为 `concurrencyLevel`。默认情况下，`concurrencyLevel` 是 16。

            - 从名字可以猜到，`concurrencyLevel` 表示有多少个 threads 可以同时 update data。此外，`concurrencyLevel` 是固定的，因此建议选择它来容纳将同时 modify 这个 `ConcurrentHashMap` 的确切 threads 数量。

            - 下面是一张图来说明它如何工作：

            - ![](../../media/e6534e67add8853b1c125a85821d6072ee75a7b67ad43539e07bf89a364ef52a.png)

            - `concurrencyLevel` 和 `Segments` 仍然存在，但我们只用它们来与之前版本的 `ConcurrentHashMap` 组合。

          - 现代实现

            - 自 Java 8 起，`ConcurrentHashMap` 默认包含 16 个 buckets，数量与 `HashMap` 中相同。其中每个 bucket 是一个带有 key-value nodes 的 list。如你所见，结构看起来更紧凑：

            - ![](../../media/8b3b86ad9524682fc133f16af6d4c409fc81030ed7b0ebd7052f1c904c498ccb.png)

            - 以下是 `ConcurrentHashMap` 的主要特性：

              - synchronization 是在 bucket level 上执行的。

              - Retrieval operations 不需要 block。

              - 当一个 thread 正在 iterate 一个 map 而另一个 thread 试图 modify 它时，iterator 不会 throw `ConcurrentModificationException` 。然而，不能保证 iterator 会看到另一个 thread 所做的 changes。

              - 如果 `ConcurrentHashMap` 的 size 已经增加，那么同时与 `ConcurrentHashMap` 一起工作的 threads 数量可以增加。

            - 注意，`ConcurrentHashMap` 不允许使用 `null` 作为 key 或 value

          - ConcurrentHashMap 示例

            - 以下是 `ConcurrentHashMap` 用法的一个示例：

            - 
              ~~~
              public static void main(String[] args) throws InterruptedException {
              
                  Map<Integer, String> map = new ConcurrentHashMap<>();
              
                  Thread writer1 = new Thread(() -> addPositiveNumbers(map));
                  Thread writer2 = new Thread(() -> addNegativeNumbers(map));
              
                  writer1.start();
                  writer2.start();
              
                  // Here, in the main thread, we can use Iterator, retrieve values or update the map
              
                  writer1.join(); // wait for writer1 thread
                  writer2.join(); // wait for writer2 thread
              
                  System.out.println(map.size()); // the result is always the same
              }
              
              private static void addPositiveNumbers(Map<Integer, String> target) {
                  for (int i = 0; i < 100_000; i++) {
                      target.put(i, "Number is " + i);
                  }
              }
              
              private static void addNegativeNumbers(Map<Integer, String> target) {
                  for (int i = -100_000; i < 0; i++) {
                      target.put(i, "Number is " + i);
                  }
              }
              ~~~
              

          - 性能比较

            - 这一切听起来很棒，但事实胜于雄辩，对吧？让我们比较 `ConcurrentHashMap` 和 `synchronizedMap` 的 `put` 和 `get` 方法的 throughput！

            - 为了让它更有趣，我们将使用随机 keys 测试 JDK 11 的 throughput。两个 maps 将具有相同数量的 elements —— 1000。

            - 免责声明：所示图表的数值是近似的。它们只是比较这两种方法。不要关注数字，重要的是趋势！

            - 这里具有代表性的范围是 [1 - 8] 个 threads。之后，其他效应开始起作用。

            - 如你所见，`ConcurrentHashMap` 在两种场景下都有好得多的 performance。non-blocking 的 `get` operation 让 `ConcurrentHashMap` 即使对单个 thread 也更快。随后 throughput 逐渐 increases，而 `SynchronizedMap` 的 values 保持不变。

            - ![](../../media/0dd7a6ad590043b458323ed48d0871bf58b4df0ddbf3414236ab8cc513222751.png)

            - 在单个 thread 的情况下，`put` operation 显示出相同的 throughput，但之后情况看起来与 `get` operation 类似。

            - ![](../../media/090c8bde8c7ef47a1bed2044f5fc876d20c9c634e93c3ee9dc916e625edeb9bc.png)

          - Conclusion

            - 标准库中有两个 Map interface 的 thread-safe implementations：`ConcurrentHashMap` 和 `Collections.synchronizedMap`。它们使用完全不同的思路来达到相同的结果。`Collections.synchronizedMap` inputs 一个经典的 Java map，并用 synchronized blocks 包装它的 methods。`ConcurrentHashMap` 依赖 lock-striping approach。它允许多个 threads 访问同一个 map 的不同部分而不会互相 blocking。在实践中，`ConcurrentHashMap` 是更受青睐的选择，因为 performance 更好。它执行 `get` 和 `put` operations 都比 `Collections.synchronizedMap` 更快
