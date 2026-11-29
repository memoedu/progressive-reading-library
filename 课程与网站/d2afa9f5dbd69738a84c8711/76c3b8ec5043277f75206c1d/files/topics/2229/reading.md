# CopyOnWriteArrayList

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Thread-safe collections

###### CopyOnWriteArrayList

          - 你正在成为一个更有经验的 developer，并征服 multithreading 的高峰。而今天，我们的 guest 是 `CopyOnWriteArrayList` class，它是 `java.util.concurrent` package 的一员。仔细看这个名字：`ArrayList` 加上 copy-on-write technique。它们一起为你提供了 `ArrayList` class 的一个 [thread-safe](https://hyperskill.org/learn/step/20768) representation。

          - CopyOnWriteArrayList

            - 注意，`CopyOnWriteArrayList` 是一个 "old class" —— 它自 Java 5 起就存在了。

            - 一个 `CopyOnWriteArrayList` 的 creation 看起来就像一个 `ArrayList` 的 creation：

            - 
              ~~~
              List<String> onWriteArrayList = new CopyOnWriteArrayList<>();
              ~~~
              

            - 现在让我们看看它的 methods 如何实现 thread safety。想象一下，我们的 `CopyOnWriteArrayList` 看起来像这样：

            - ![](../../media/5b658d5ab5cb045aba95f1a4e001a469497c08562a7e9a3115c93171c881b476.png)

            - 我们想向这个 list 的末尾 add 一个新 element：

            - 
              ~~~
              onWriteArrayList.add("List!"); 
              ~~~
              

            - 这些就是 `add` method 所经历的步骤：

            - ![](../../media/3570352667a3cd9547fc5e1d6fb85ad9534ef97dfa3ae2a0db747e2da60ccbea.png)

            - 首先，设置一个 lock。其次，将创建我们 list 的一个 copy。第三，这个 copy 被 update 上一个新 element。然后，我们的 list 被 set 为更新后的 copy。最后一步是 unlock。这种 technique 被称为 **Copy-On-Write** ，它确保了 thread safety。

            - 所有 mutative operations（`add`、`set`、`remove` 等）都使用 copy-on-write technique：它们创建原始 list 的一个 cloned copy。因此，执行许多 update operations 可能非常 costly。

            - 如果你对 `CopyOnWriteArrayList`s 的细节感到好奇，你应该知道它们的 underlying structure 是一个 `Object`s 的 array。

            - 而现在，女士们先生们，我们节目的 highlight —— 两个 threads 但只有一个 list。

          - 两个 threads，一个 list

            - 这里是一个有两个 threads 的 example：`main` 和 `writer`。它们两个都向同一个 `CopyOnWriteArrayList` add numbers。

            - 
              ~~~
              public static void main(String[] args) throws InterruptedException {
                  CopyOnWriteArrayList<Integer> onWriteArrayList = new CopyOnWriteArrayList<>();
              
                  Thread writer = new Thread(() -> addNumbers(onWriteArrayList));
                  writer.start();
              
                  addNumbers(onWriteArrayList); // add numbers from the main thread
              
                  writer.join(); // wait for the writer thread to finish
              
                  System.out.println(onWriteArrayList.size()); // the result is always the same
              }
              
              private static void addNumbers(CopyOnWriteArrayList<Integer> list) {
                  for (int i = 0; i < 100_000; i++) {
                      list.add(i);
                  }
              }
              ~~~
              

            - 如果你尝试运行这段 code，结果将始终是 200_000。

            - 但如果一个 thread add numbers，而第二个 thread remove 它们呢？

            - 
              ~~~
              public static void main(String[] args) throws InterruptedException {
                  CopyOnWriteArrayList<Integer> onWriteArrayList = new CopyOnWriteArrayList<>();
              
              
                  Thread writer = new Thread(() -> addNumbers(onWriteArrayList));
                  writer.start();
              
                  removeNumbers(onWriteArrayList); // remove numbers from the main thread
              
                  writer.join(); // wait for the writer thread to finish
              
                  System.out.println(onWriteArrayList.size()); // the result is always the same
              }
              
              private static void addNumbers(CopyOnWriteArrayList<Integer> list) {
                  for (int i = 0; i < 100_000; i++) {
                      list.add(i);
                  }
              }
              
              private static void removeNumbers(CopyOnWriteArrayList<Integer> list) {
                  int index = 0;
                  while (index < 100_000) {
                      if (!list.isEmpty()) {
                          list.remove(0);
                          index++;
                      }
                  }
              }
              ~~~
              

            - 在这个 example 中，我们想向同一个 list add 100_000 numbers 并 remove 100_000 numbers。一切运行正常，多亏了 copy-on-write  technique。当一个 element 被 add 时，removal 被暂停，反之亦然。但你永远无法保证所选的 index 在任何时刻都存在。这就是为什么我们只 remove 零 index 的 elements。

            - 如果你在 update list 的同时执行任何 `read` operations，你将始终得到 list 的 "old" version，也就是你的 list 在 update 开始之前的样子。

          - 那 iterators 呢？

            - 让我们考虑一个简单的 example：

            - 
              ~~~
              CopyOnWriteArrayList<Integer> onWriteArrayList = new CopyOnWriteArrayList<>();
              onWriteArrayList.add(1);
              onWriteArrayList.add(2);
              onWriteArrayList.add(3);
              
              Iterator<Integer> iterator = onWriteArrayList.iterator();
              
              onWriteArrayList.add(4);
              
              while(iterator.hasNext()) {
                  System.out.print(iterator.next() + " "); // we will see only "1 2 3"
              }
              ~~~
              

            - 你认为我们会看到三个还是四个 elements？答案只有三个。这个 iterator 使用 `CopyOnWriteArrayList` 的一个 **immutable snapshot**，它是在请求 iterator 时创建的。

            - 另外，由于 immutability，你不能使用 `iterator.remove()`。

            - 一个 `CopyOnWriteArrayList` 允许在其 elements 上进行 thread-safe iterating，同时 underlying list 被其他 threads 修改。

          - 结论

            - 当你想在 multithreading environment 中使用 `ArrayList`s 时，`CopyOnWriteArrayList`s 来救场。

            - 要记住的：

              - 一个 `CopyOnWriteArrayList` 为每个 update operation 创建新的 internal copy（使用 copy-on-write technique）。

              - 当 update operation 正在进行时，`Read` operations 返回 list 的 "old" version。

              - `CopyOnWriteArrayList` iterators 使用 list 的 immutable snapshot。

              - 频繁 update `CopyOnWriteArrayList` 的代价非常高。
