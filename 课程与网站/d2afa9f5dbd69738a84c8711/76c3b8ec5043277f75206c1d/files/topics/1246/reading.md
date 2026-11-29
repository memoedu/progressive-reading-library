# LinkedList vs. ArrayList

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### LinkedList vs. ArrayList

            - 在之前的主题中，你已经见过两个相当相似的 class：`ArrayList` 和 `LinkedList`。它们都 implement 了 `List` interface，并为 storing 和 accessing elements 提供了有用的 features。该用哪一个？生活的真相是，不同的问题需要不同的方法。要做出正确的选择，你需要理解在哪种情况下谁是赢家。而今天你终于会为做出这个选择做好准备：我们将踏上一段激动人心的旅程，详细比较 `ArrayList` 和 `LinkedList`。

            - 里面是什么？

              - 让我们先快速而直观地概览一下我们的 lists 内部是什么样子。
                 在内部，一个 `ArrayList` 是一个 resizable array of objects，其中每个 element 都有一个 index。

              - ![](../../media/425b699ebb7cb8c0143126d57e4a63286bdeed8ff19c4a3169526ac8f6d99ccd.png)

              - 一个 `LinkedList` 是一个基于 connected nodes 的 doubly-linked list。`LinkedList` 存储它的 *head* 和 *tail*。

              - ![](../../media/b999f8930d17e7bc66de40a656586cb6e14401631103b9f761a7a49de20fac37.png)

              - 一个 node 是一个有三个 fields 的 class：element 本身、previous 和 next node。

              - ![](../../media/001f2e2bdc6d10bdfbe1e755acceff7d26855047224f8479edd64d6060e0ab33.png)

              - 现在，带着这些图景，是时候思考标准操作对两者来说会有多快，以及为什么。

            - 第一轮：ArrayList

              - 一个 `ArrayList` 的逻辑很简单：因为它在内部是一个 array，所以 `get(int index)` 和 `set(int index, E element)` 操作会很快。换句话说，access by an index 的时间复杂度是 *O(1)*。
                 
                 如果你使用 `add(E e)` 操作，一个新的 element 会被添加到 `ArrayList` 的末尾。这也会很快，花费 constant time 来完成，所以复杂度会相同：*O(1)*。

              - 但如果你想通过 `add(int index, E element)` 操作向 `ArrayList` 中 insert 一个 element，情况就会不同。要把新的 element 放到特定的 index，`ArrayList` 需要移动所有后续的 elements。

              - ![](../../media/8afc27f0b667c1ce41e95a18595d8c941987b3defeac010f99b9569e6774ef85.png)

              - 在我们的例子中，insertion 之后，element `"Array"` 的 index 会是 4，element `"List!"` 的 index 会是 5。如果有很多后续的 elements，这个操作会相当长，时间复杂度为 *O(n)*。

              - 让我们看看 Java 内部实际发生了什么。

              - 当你想要向 *full* 的 `ArrayList` 添加一个新的 element 时，首先会创建一个更大的新 array。然后所有现有的 elements 会被复制到那个新 array。只有在那之后，你的新 element 才会被添加。所以，最坏时间复杂度会是 *O(n)*。

              - 一个 `ArrayList` 是一个 resizable array，所以当你填满它的 initial size 时，它会变得更大，而且这会一次又一次地发生。

              - 最后一个操作是 `remove(int index)`。当你想 remove 一个 element 时，所有后续的 elements 都必须被移动。

              - ![](../../media/97cb9a2027baeb5b3a5855e9a998b9c9f27e447d5e28c96621f3e23c043e5a08.png)

              - 由于要移动所有后续的 elements，这个操作对于长 list 来说不会很高效，时间复杂度为 *O(n)*。

              - 现在你知道 `ArrayList` 发生了什么，是时候关注一下它的对手 `LinkedList` 了。

            - 最后一轮：LinkedList

              - 一个 `LinkedList` 不是 array，所以它不支持 fast access by index。但它*可以*通过 index 到达一个 element。为了做到这一点，`LinkedList` 会决定 head 或 tail 哪个离那个 index 更近。然后从 head 或 tail 出发，`LinkedList` 会遍历所有 elements，直到它到达所需的那个。

              - `firstElement.next.next.next.next.next.next...`

              - 让我们从 `get(int index)` 和 `set(int index, E element` 操作开始。

              - ![](../../media/629df1433c1e51207db525859a885d546e72f368ed3a0826305ff9a23aa2ed45.png)

              - 要获取一个 index 为 1 的 element `"am"`，`LinkedList` 会从 head 开始。在我们的例子中，`LinkedList` 只需要经过一条 link：在 element `"I"` 和 element `"am"` 之间。但如果你有一个很长的 `LinkedList`，而所需的 index 在中间，这些操作 `get(int index)` 和 `set(int index, E element` 会花费大量时间。所以，在糟糕的情况下，时间复杂度会是 *O(n)*。

              - 向 `LinkedList` 的末尾添加一个 element 是一个 fast operation。`LinkedList` 会将新的 element `"Hello!"` 与最后一个 element `"List"` 连接起来，并使 element `"Hello"` 成为新的 tail。

              - ![](../../media/24eb9b61fdd879884b0965aaa80d0b0045962ee7e675767bef5c75a612cd68e0.png)

              - 所以它总是花费 constant time，而 `add(E e)` 的 complexity 是 *O(1)*。

              - 除了方法 `add(E e)` 之外，还有另外两个方法：`addFirst(E e)` 和 `addLast(E e)`。正如你可以从它们的名字中理解的那样，它们分别将 element 添加到 `LinkedList` 的 head 和 tail 中。它们的内部机制与方法 `add(E e)` 完全相同。而且它们的 complexity 也是 *O(1)*。方法 `addLast(E e)` 等价于方法 `add(E e)`。区别在于方法 `add(E e)` 返回 `boolean`，而方法 `addLast(E e)` 返回 `void`。

              - 那么用操作 `add(int index, E element)` 在特定 index 插入一个 element 呢？

              - 要添加一个 element，`LinkedList` 需要到达所需的位置，然后只改变新 element 邻居的 links。

              - ![](../../media/522c650fb3d9f0043e8d20c379feba484e753daebc6a815594f170baf254e33e.png)

              - 就是这样：将新的 element 与前一个和后一个 element 连接起来，insertion 就完成了。不需要像在 `ArrayList` 中那样移动 elements。

              - 如果你在 head 或 tail 附近添加新的 elements，它的 time complexity 会是 *O(1)*。在大多数情况下，它是一个 fast operation。但如果你的 list 非常长，那么到达中间的 element 就不会那么快。所以，在糟糕的情况下，time complexity 会是 *O(n)*。

              - 最后一个是 `remove(int index)` operation。机制相同，`LinkedList` 需要到达该 element 并改变 links。

              - ![](../../media/8a3dbc246cba0522af5128ab44c0a3fd4ff2d205a85dd29610cab5807357d567.png)

              - 通过改变邻居的 links，不需要的 element 会被删除。同样，在大多数情况下，它是一个 fast operation*。*但对于从非常长的 `LinkedList` 中间移除 element，time complexity 会是 *O(n)*。

              - `LinkedList` 还有另外两个有用的方法：`removeFirst()` 和 `removeLast()`。对于它们，LinkedList 不需要 traverse 这些 elements。它只是移除第一个或最后一个 element，并分别改变 head 或 tail。这两个操作的 time complexity 都是 *O(1)*。

            - 而赢家是……

              - 让我们用一个表格来说明要点：

              - ![](../../media/b23a139bcbc9970a2d4e4c1121c94b6c3296ada8aa2fa88c2e5a717a3b6278e5.png)

              - 所以，在我们的竞争中并没有绝对的赢家。是的，`ArrayList` 更受欢迎，但事实上，一切都取决于你正在处理的任务。对于所有操作，无法预先判断它们是快的还是花费很长时间。这取决于你的 list 的大小以及你正在处理它的哪一部分。对你来说最重要的是理解这些操作是如何工作的。有时可能很难做出正确的选择，但有了这种理解，你一定会避免愚蠢的错误。

              - 还有一个理由让你特别关注这个话题：你很有可能在 job interview 中被问到 `ArrayList` 和 `LinkedList` 之间的差异。
