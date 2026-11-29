# The Queue interface

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Queue interface

          - 一个 **queue** 是一个对 elements 访问受限的 collection：elements 被插入到它的末尾，并从开头被移除。这个 collection 遵循 **first-in-first-out (FIFO)** 原则。Queues 被设计用于在处理之前持有 elements：tasks、events 或其他东西。

          - 一个极好的现实生活中的 queue 例子是 food court 里的一队学生。新加入队伍的人被安排到 queue 的末尾，而移除（或服务）发生在前面。

          - Queue 的 Implementations

            - 在 Java 中，所有 queues 都由 `Queue<E>` interface 表示。然而，queues 的 hierarchy 比乍看之下更复杂。`Queue<E>` 的主要 implementations 是 `LinkedList<E>` 和 `ArrayDeque<E>`。还有一个 `PriorityQueue`，我们将在单独的主题中考虑。

            - ![](../../media/778a8aa7fd13b26779a569a8d9c3aeeb55bbad76dc86d67d89ae09b6d7bfa86b.png)

            - 两个主要 implementations 都继承 `Deque<E>` interface，它 extends `Queue<E>` 并代表一个支持 **FIFO** 和 **LIFO** 访问原则的 **double-ended queue**。同时，`LinkedList<E>` class 也 implements `List<E>` interface，因此根据任务它可以被用作 queue 和 list。

            - If you are writing a program that processes a small number of elements, there is not much difference as to which implementation to use. But for processing a huge number of elements, `ArrayDeque` is more memory efficient than `LinkedList` since it does not need to create internal nodes for every element. [Here](https://stackoverflow.com/questions/6163166/why-is-arraydeque-better-than-linkedlist) you can find a more detailed discussion.

          - Queue interface

            - `Queue<E>` interface extends `Collection<E>` 并添加了一些新 methods：

              - `boolean offer(E e)` 在可以立即这样做而不违反 capacity restrictions 的情况下将指定的 element 插入 queue；它根据此操作的结果返回 `true` / `false`；

              - `E remove()` 检索并移除这个 queue 的 head；如果它是空的，该方法抛出 `NoSuchElementException`；

              - `E poll()` 检索并移除这个 queue 的 head，或者如果这个 queue 是空的则返回 `null`；

              - `E element()` 检索但不移除 queue 的 head；如果它是空的，该方法抛出 `NoSuchElementException`；

              - `E peek()` 检索但不移除这个 queue 的 head，或者如果这个 queue 是空的则返回 `null`。

            - 其中一些 methods 与从 `Collection` 继承的 methods 之间的差异可能不那么明显。让我们看看：

              - `add(E e)` method 做与 `offer(E e)` 相同的事，但如果当前没有可用空间则抛出 `IllegalStateException`；

              - `remove()` 和 `element()` 在 queue 为空时抛出 `NoSuchElementException`，但 `poll()` 和 `peek()` 在这种情况下只返回 `null`。

            - In practice, you will use `offer`, `peek` and `poll` more often than others.

          - Deque

            - 正如我们之前提到的，`Deque<E>` extends `Queue<E>` 并代表一个可以从两端插入和移除 elements 的 queue。它将 queue（FIFO）和 stack（LIFO）提供的访问规则结合在一起。

            - **Deque** interface 提供了处理 queue 的第一个和最后一个 element 的 methods。一些 methods 抛出 exception，而另一些只返回一个特殊值（`null`）。查看表格：

            - ![](../../media/7bb8ec768027af62170ed23bcdb9a91f9ae2b7414a779bffb233ed042dff5423.png)

            - 由于 `ArrayDeque` 和 `LinkedList` implements 这个 interface，它们都可以作为 queue（FIFO）、stack（LIFO）或 deque 工作。

            - 我们将在后面考虑一个如何使用它的例子。

          - 将 ArrayDeque 用作 queue

            - 让我们考虑一个关于如何将 `ArrayDeque` 用作 queue（**FIFO**）的 example。

            - 
              ~~~
              Queue<String> q = new ArrayDeque<>();
              
              q.offer("first");
              q.offer("second");
              q.offer("third");
              
              System.out.println(q.peek()); // first
              System.out.println(q.peek()); // first
              System.out.println(q.poll()); // first,
              
              System.out.println(q.peek()); // second
              System.out.println(q.poll()); // second
              System.out.println(q.poll()); // third
              
              System.out.println(q.isEmpty()); // true
              ~~~
              

            - 只需记住，`peek()` returns 当前的 head element，但不会将其从 queue 中 remove，而 `poll()` 则会这样做。将 `LinkedList` 用作 `Queue` 的用法是相似的。

          - 结论

            - 我们已经考虑了 `Queue` interface、它的 subtype `Deque` interfaces 以及它的两个 implementations。

            - 如果你需要处理一个 queue **(**FIFO**)**，请尝试通过标准的 `Queue` interface 使用 `ArrayDeque`。这个 implementation 相当高效，并且该 interface 提供了所有所需的 operations。如果你需要处理一个 stack（LIFO）或 deque（FIFO+LIFO），请尝试通过 `Deque` interface 使用 `ArrayDeque`，该 interface 提供了针对 queue 两端的 operations。`LinkedList` 也可以用作一个 implementation，但在处理大量 elements 时，它被认为 memory efficient 程度较低。
