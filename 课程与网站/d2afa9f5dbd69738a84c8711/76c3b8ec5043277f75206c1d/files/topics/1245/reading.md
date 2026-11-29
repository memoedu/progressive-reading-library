# HashMap

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Map hierarchy implementations

###### HashMap

            - 正如你已经知道的，创建 filled with [key-value pairs](https://hyperskill.org/learn/step/12379) 的 map 有不同的方式。今天该好好看看 `HashMap` 了：一个 effective instrument，它大概是 `Map` interface 最流行的 implementation。它提供非常快的 access to its elements，并且位列 Java 面试十大问题之中。

            - 它是如何工作的？

              - `HashMap` class 表示一个 backed by 一个 **[hash table](https://hyperskill.org/learn/step/12379)** 的 map。要理解它是什么，让我们从 `HashMap` 的内部组织开始。

              - 如果你查看 `HashMap` 内部，你会看到它是一个以 **buckets** 作为其 elements 的 array。这样一个 array 的 default size 是 16。

              - ![](../../media/7e34e0f5234aca5e1c928cc14f9d17532a4a560d3affd68e4bd0ed642f57f2b5.png)

              - 在编程语言中，"bucket" 可能是什么呢？实际上，每个 bucket 是一个 [linked list](https://hyperskill.org/learn/step/12379)，这意味着有 16 个 linked lists 用于 storing key-value pairs。而每个 key-value pair 是一个 linked list 的 element。

              - ![](../../media/5f75317665d348fe9a1b3b9e04b588f0211757f599507146a8e622e1e3c35dd5.png)

              - 现在我们需要一个特殊的 structure 来同样存储 key-value pairs。这个 structure 是一个名为 `Node` 的 class。它有四个 fields：第一个是 hash，然后是我们的 key 和 value，最后一个包含一个指向 next pair 的 link。

              - ![](../../media/786737fde976d4377576aadb49ff53475682038721dae6fcf26cffa59d026783.png)

              - 现在你知道 `HashMap` 内部长什么样了，并且准备好了解当你 put 一个 element 到其中时会发生什么。对于 `HashMap` 如何决定把你的 key-value pair 放在哪里，你有什么想法吗？

              - 事情是这样的：首先，它生成你的 key 的 hash code。接着，它生成 bucket 的 index，这取决于计算出的 hash。
                在下面的 formula 中，`n` 是 buckets 的数量：

              - 
                ~~~
                index = hash & (n - 1)
                ~~~
                

              - 或者，你可以按如下方式计算 index：

              - 
                ~~~
                index = hash % n
                ~~~
                

              - 它会给出相同的结果，但比 bitwise operation 运行得更慢。另外，你应该知道 `n` 总是 2 的 power。这由 `HashMap` class 内部的 `tableSizeFor` method 保证。

              - 如果你在问自己为什么这两个 formulas 是等价的，这里有一个简短的解释

                - 首先，让我们想一想当 `n` 是 2 的 power 且 `hash` 是一个 positive whole number 时，`%` operation 是如何工作的。为清晰起见，我们将 `n` 设为 4：

                - $$\begin{array}{|l|l|}\hline
                  \text{hash} & \text{hash \% n} \\ \hline
                  \text{00000001} & \text{00000001} \\ \hline
                  \text{00000010} & \text{00000010} \\ \hline
                  \text{00000011} & \text{00000011} \\ \hline
                  \text{00000100} & \text{00000000} \\ \hline
                  \text{00000101} & \text{00000001} \\ \hline
                  \text{00000110} & \text{00000010} \\ \hline
                  \text{00000111} & \text{00000011} \\ \hline
                  \text{00001000} & \text{00000000} \\ \hline
                  \end{array}$$

                - 如你所见，这个 mod operation 移除了所有 more significant or equal than `n` 的 bits（这里 `n = 00000100`）。

                - 另一方面，当你执行 `hash & (n - 1)` 时，在 bit world 中会发生什么？同样，你移除了 more significant bits，因为
                  `n - 1` 总是看起来像 `00000011`（zeros followed by ones）。

                - 现在 `HashMap` 已经决定了哪个 linked list 将存储你的 pair，它会检查这个 linked list 是否为空。如果为空，你的 pair 将成为那个 linked list 的 start-element。否则，你的 pair 将成为一个新的 tail。

              - 得益于 hash function，这个 implementation 为 `get` 和 `put` methods 提供 **constant-time** performance！Constant-time 意味着 O(1) complexity。

              - 现在你已经掌握了 `HashMap` organization 的理论，是时候考虑一些 examples 了。

            - 该玩一玩了！

              - ![](../../media/fae96d65e04843cc5a0bac2e1a96ed097c6fecc3ff15c823cb22f76929e8ef0d.png)

              - 要获得类似的 debugging view：right click 这个 map 并选择 "View as" —> "Object"。然后 right click 这个 element 并选择 "View as" —> "Object"。这些 clicks 不相互依赖。

              - 
                ~~~
                Map<Integer, String> characters = new HashMap<>();
                
                characters.put(1000, "Cinderella");
                ~~~
                

              - 这里我们创建了一个名为 `characters` 的 `HashMap`，并在其中添加了 `"Cinderella"`。恰好有 16 个 buckets。这个 class 已经计算出新 bucket 的 index 会是 8。

              - 在图中，你可以看到 `"Cinderella"` 是第 8 个 linked list 的第一个 `Node`。正如我们之前所说，`Node` 有四个 fields。在我们的例子中，[hash code](https://hyperskill.org/learn/step/12379) 和 key 是相同的。对于 `Integer` class，hash code 与其 value 相同。注意每个 class 计算 hash code 的逻辑都不同。你也可以 override 方法 `hashCode`。另外，了解这一点也很有用：可以创建一个 key 为 `null` 的 pair。null-key 的 hash code 始终为零。现在让我们添加更多 characters，看看会发生什么：

              - ![](../../media/75bd034823d759c5469ab427fc8fd76fb72e00c32f93eb50645b1c790c48d9eb.png)

              - 
                ~~~
                characters.put(2000, "Prince");
                characters.put(3000, "Evil stepmother");
                
                // {2000=Prince, 1000=Cinderella, 3000=Evil stepmother}
                System.out.println(characters); 
                ~~~
                

              - Character `"Prince"` 决定待在 index 为 0 的 bucket 中。他也是他的 linked list 中的第一个 `Node`。但 stepmother 不可能离可怜的 Cinderella 太远！`"Evil stepmother"` 也待在编号为 8 的 bucket 中。如你所见，Cinderella 的 `Node` 中的 field `next` 已经改变。现在这个 field 有一个指向下一个 character `"Evil stepmother"` 的 link。因为这个 `"Evil stepmother"` 成为了这个 linked list 中的最后一个，她的 field `next` 的值为 `null`。

              - 让我们尝试从 `HashMap` `characters` 中 remove 一个 element：

              - ![](../../media/1c9e5e81cc190f82dea7646eb312f582f88c2e64686690db79a3c35f6320d8ba.png)

              - 
                ~~~
                characters.remove(3000); // get rid of Evil stepmother
                
                System.out.println(characters.get(3000)); // null
                ~~~
                

              - 一个 element `"Evil stepmother"` 被 deleted。`"Cinderella"` 再次成为第八个 linked list 的第一个也是最后一个 element。要以与图片中相同的方式查看你的 `HashMap ` 的结构，你可以使用 IntelliJ IDEA 中的 Debug mode。class `HashMap` 中有很多不同的 methods。我们只会看其中一些。通过 key 获取 element：

              - 
                ~~~
                System.out.println(characters.get(1000)); // Cinderella
                ~~~
                

              - Method `putIfAbsent`：

              - 
                ~~~
                characters.putIfAbsent(2000,"Another Prince"); // nothing happens, because there is already a Prince
                
                System.out.println(characters.get(2000)); // Prince
                ~~~
                

              - 检查 `HashMap` 中是否存在具体的 key 或 value：

              - 
                ~~~
                System.out.println(characters.containsKey(1000)); // true
                System.out.println(characters.containsValue("Fairy Godmother")); // false
                ~~~
                

            - For the interview

              - 让我们考虑一些有趣的时刻。首先，作为 software engineer，你可以选择 `HashMap` 中会有多少个 buckets。记住 initial capacity 始终是 two 的 power，即使你输入类似 "5" 的内容。

              - 
                ~~~
                Map<String, String> map = new HashMap<>(32);
                ~~~
                

              - 另一个重要点是 collisions。总是存在一种情况的可能性：两个不同的 keys 会生成相同的 hash code。这种情况被称为 **collision**。

              - 
                ~~~
                map.put("AaAaAa","First");
                map.put("BBBBBB","Second");
                ~~~
                

              - 如果两个 keys 有相同的 hash code 但 keys 不同，第二个 element 会被放在第一个之后。在这个例子中，keys `"AaAaAa"` 和 `"BBBBBB"` 有相同的 hash code，而值为 `"First"` 的 `Node` 会有一个指向值为 `"Second"` 的 `Node` 的 link。

              - ![](../../media/f14508a7ed24886ad46419dfcaf1e145f675be19d9ab87c814b7b0baae93225b.png)

              - Method `equals` 用于检查两个 keys 是否不同。如果它们相同，第二个 pair 会替换第一个。如果一个 `HashMap` 中有很多 collisions，`get` 和 `put` methods 的 complexity 会变成 **O(n)**。因此，class `HashMap` 被升级了。从 Java 8 起，它提供了 *collision resolution mechanism*。如果 linked lists 太长，那么 `HashMap` 会改变它们的结构：所有 linked lists 变成 balanced trees。新的 complexity 是 **O(log(n))**。

              - 最后，重要的是要注意 `HashMap` 可以改变 buckets 的数量。如果你的 buckets 中有太多 pairs，`HashMap` 会将其 size 改为更大的一个。它会将你之前的所有 elements 转移到它自身的新版本中。不幸的是，这会花费一些时间。而且 elements 越多，transferring 花费的时间就越长。`HashMap` resizes 的时刻取决于它的 load factor。默认的 load factor 是 `0.75`，你可以在 constructor 中定义不同的一个：`HashMap(int initialCapacity, float loadFactor)`。当 `HashMap` 中的 entries 数量超过按 **current capacity \* load factor** 计算的某个 threshold 时，`HashMap` 会增加其 capacity。

            - More about comparisons

              - 当你向 `HashMap` 添加一个 object 时，`Node` 结构中的 hash code 只计算一次，之后不能改变。让我们考虑一个简单的例子：你想通过 key 找到一个 object（换句话说，执行一个 `get` operation）：

                - 首先，你的 key 的 own hash code 会与 `Node` 结构中的 hash code 进行比较。

                - 只有当 hash codes 匹配时，才会对 keys 执行 `equals` method 以做出最终决定。

              - 这里有一个棘手的时刻。你创建了一个 `HashMap` 并填充了它：

              - 
                ~~~
                Map<BigComplexClass, Integer> map = new HashMap<>();
                map.put(bigKey, 123); // bigKey is an instance of BigComplexClass
                ~~~
                

              - 然后，你更新 `bigKey` 的状态（例如，其中的一个 field）。如果你尝试 `map.get(bigKey)` 会发生什么？你 won't find it in a `map`。原因有两个：要么你 miss it，因为 `bigKey` 更新后的 hash code 与 `Node` 中的 hash code 不匹配；要么，如果 hash code 没有改变，使用 `equals` method 的第二步会给出 "false"。

            - 何时使用它？

              - 对标题中问题的简短回答是：如果你需要存储 key-value pairs，并且想要 `Map` interface 的 mutable implementation。`HashMap` class 在实践中经常被使用，因为它为 accessing elements 做了高度优化。此外，对 `HashMap` 的 iteration 非常高效。

              - 那缺点呢？嗯，人无完人。没有办法避免 collisions。`HashMap` 的 size 可能会增加，因此 transfer 所有 elements 会花费一些时间。

              - 最后，请记住，`HashMap` class 对 map 的 order 不做任何保证。它也不保证 order 会随时间保持不变。
