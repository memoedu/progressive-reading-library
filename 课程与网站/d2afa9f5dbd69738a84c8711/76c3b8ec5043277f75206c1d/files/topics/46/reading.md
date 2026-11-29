# The Map interface

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Map interface

          - 在某些情况下，你需要存储成对的关联对象。例如，在统计文本中单词的数量时，第一个是单词，第二个是它在文本中出现的次数。有一种特殊类型的集合叫做 **map**，用于有效地存储这样的成对对象。

          - 一个 **map** 是一个 <u>[key-value pairs](https://hyperskill.org/learn/step/3558)</u> 的 collection。Keys 总是 unique，而 values 可以重复。

          - 现实世界中 map 的一个好例子是电话簿，其中 keys 是你朋友的名字，values 是与它们关联的电话号码。

          - 
            ~~~
            Keys  : Values
            -----------------------
            Bob   : +1-202-555-0118
            James : +1-202-555-0220
            Katy  : +1-202-555-0175
            
            ~~~
            

          - Maps 与 [sets](https://hyperskill.org/learn/step/3558) 和 arrays 有一些相似之处；

            - 一个 map 的 **keys** 构成一个 **set**，但每个 key 都有一个关联的 value；

            - 一个 map 的 **keys** 类似于 **indexes of an array**，但 keys 可以是任何类型，包括整数、字符串等等。

          - 由于这些原因，在学习 maps 时你可能会遇到某种 *deja vu* 效应。

          - 接下来，我们所有的示例都将使用字符串和数字作为 keys，因为使用自定义类作为 keys 的类型有一些与 sets 相同的重要要点。这将在其他主题中考虑。

          - Map interface

            - ***The Collections Framework*** 提供 `Map<K,V>` interface 来将 **map** 表示为 abstract data type。这里，`K` 是 keys 的类型，`V` 是关联 values 的类型。`Map` interface 不是 `Collection` interface 的 subtype，但 maps 通常被视为 collections，因为它们是 framework 的一部分。

            - 该 interface 声明了许多用于处理 maps 的 methods。其中一些 methods 类似于 `Collection` 的 methods，而另一些则是 maps 独有的。

            - **1) Collection-like methods\:**

              - `int size()` 返回 map 中 elements 的数量；

              - 如果 map 不包含 elements，`boolean isEmpty()` 返回 `true`，否则返回 `false`；

              - `void clear()` 从 map 中移除所有 elements。

            - 我们希望这些 methods 不需要任何注释。

            - **2) Keys and values processing\:**

              - `V put(K key, V value)` 将指定的 `value` 与指定的 `key` 关联，并返回此前与该 `key` 关联的 value 或 `null`；

              - `V get(Object key)` 返回与该 key 关联的 value，否则返回 `null`；

              - `V remove(Object key)` 从 map 中移除某个 `key` 的 mapping；

              - `boolean containsKey(Object key)` returns `true`，如果这个 map contains 指定的 `key`；

              - `boolean containsValue(Object value)` returns `true`，如果这个 map contains 指定的 `value`。

            - 这些 methods 与 collections 的 methods 类似，只是它们 process key-value pairs。

            - **3) Advanced methods：**

              - `V putIfAbsent(K key, V value)` puts 一个 pair，如果指定的 key 尚未 associated with 一个 value（或 is mapped to `null`）并 return `null`，否则，returns 当前的 value；

              - `V getOrDefault(Object key, V defaultValue)` returns 指定的 key is mapped to 的 value，或者 `defaultValue`，如果这个 map contains no mapping for 这个 key。

            - 这些 methods 连同其他一些，经常用于实际项目中。

            - **4) 返回其他 collections 的 methods：**

              - `Set<K> keySet()` Returns 一个 `Set` view，of 这个 map 中包含的 keys；

              - `Collection<V> values() `returns 一个 `Collection` view，of 这个 map 中包含的 values；

              - `Set<Map.Entry<K, V>> entrySet()` returns 一个 `Set` view，of 这个 map 中包含的 entries（associations）。

            - 这甚至不是 methods 的完整列表，因为 `Map` 是一个真正巨大的 interface。使用 maps 时 documentation 确实有帮助。

            - 要开始使用 map，你需要 instantiate 它的一个 implementations：`HashMap`、`TreeMap` 和 `LinkedHashMap`。它们使用不同的规则来 ordering elements，并有一些额外的 methods。还有 **immutable** maps。

          - Immutable maps

            - 创建 a **map** 的最简单方式是 invoke `Map` interface 的 `of` method。这个 method 接受零个或任意偶数个 arguments，格式为 `key1, value1, key2, value2, ...`，并 returns 一个 **immutable** map。

            - 
              ~~~
              Map<String, String> emptyMap = Map.of();
              
              Map<String, String> friendPhones = Map.of(
                      "Bob", "+1-202-555-0118",
                      "James", "+1-202-555-0220",
                      "Katy", "+1-202-555-0175"
              );
              ~~~
              

            - 现在让我们考虑一些可以 applied to **immutable** maps 的 operations，使用我们关于 `friendPhones` 的示例。

            - 一个 map 的 size 等于其中包含的 pairs 的数量。

            - 
              ~~~
              System.out.println(emptyMap.size());     // 0
              System.out.println(friendPhones.size()); // 3
              ~~~
              

            - 可以通过 key 从 map 中 get 一个 value：

            - 
              ~~~
              String bobPhone = friendPhones.get("Bob"); // +1-202-555-0118
              String alicePhone = friendPhones.get("Alice"); // null
              String phone = friendPhones.getOrDefault("Alex", "Unknown phone"); // Unknown phone
              ~~~
              

            - 注意，`getOrDefault` method 提供了一种简单方式来 prevent **NullPointerException**，因为它 avoids `null`'s。

            - 还可以通过使用 `containsKey` 和 `containsValue` methods 来 check 一个 map 是否 contains 特定的 key 或 value。

            - 我们可以直接从 map 中访问 keys 的 set 和 values 的 collection：

            - 
              ~~~
              System.out.println(friendPhones.keySet()); // [James, Bob, Katy]
              System.out.println(friendPhones.values()); // [+1-202-555-0220, +1-202-555-0118, +1-202-555-0175]
              ~~~
              

            - 由于它是 **immutable，** 只有不改变这个 map 的 elements 的 methods 才会 work。其他的会 throw 一个 exception `UnsupportedOperationException`。如果你想 put 或 remove elements，请使用 `HashMap`、`TreeMap` 或 `LinkedHashMap` 中的一个。我们将在下一个 topic 中考虑它们。

          - HashMap

            - `HashMap` class 表示一个由 **[hash table](https://hyperskill.org/learn/step/3558)** 支持的 map。这个 implementation 为 `get` 和 `put` methods 提供 constant-time performance，假设 hash function 在 buckets 之间均匀地 distributes 这些 elements。

            - 下面的 example 演示了一个 products 的 map，其中 key 是 product code，而 value 是 name。

            - 
              ~~~
              Map<Integer, String> products = new HashMap<>();
              
              products.put(1000, "Notebook");
              products.put(2000, "Phone");
              products.put(3000, "Keyboard");
              
              System.out.println(products); // {2000=Phone, 1000=Notebook, 3000=Keyboard}
              System.out.println(products.get(1000)); // Notebook
              
              products.remove(1000);
              System.out.println(products.get(1000)); // null
              
              products.putIfAbsent(3000, "Mouse"); // it does not change the current element
              System.out.println(products.get(3000)); // Keyboard
              ~~~
              

            - 这个 implementation 在实践中经常被使用，因为它针对 putting 和 getting pairs 进行了高度优化。

          - Conclusion

            - `Map` interface 是 Java 中最有用和最流行的 features 之一。它实现了 associative array 的思想。现实世界中有许多类似物，例如 phone books、dictionaries 等。`Map` 通常被视为 collection 的一部分，尽管它不继承 `Collection` interface。创建 map 的最简单方式是使用 Map.of(..) construct，它创建一个 [immutable map](https://hyperskill.org/learn/step/3558)，其中 entries 在 initialization 之后不能被 changed。mutable map 最流行的 implementations 之一是 `HashMap`。
