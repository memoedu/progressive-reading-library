# Map implementations

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Map hierarchy implementations

###### Map implementations

            - 我们已经覆盖了什么是 `Map` interface，并查看了它的 methods。也有许多 `Map` interface 的 implementations。现在是时候研究它们了！

            - LinkedHashMap

              - `LinkedHashMap` 存储 elements 被 inserted 的顺序。

              - 让我们再次看看之前 example 的一部分：

              - 
                ~~~
                Map<Integer, String> products = new LinkedHashMap<>(); // ordered map of products
                
                products.put(1000, "Notebook");
                products.put(2000, "Phone");
                products.put(3000, "Keyboard");
                
                System.out.println(products); // it's always ordered {1000=Notebook, 2000=Phone, 3000=Keyboard}
                ~~~
                

              - 在这段 code 中，pairs 的顺序始终相同，并且与它们被 inserted 到 map 中的顺序一致。

            - TreeMap

              - `TreeMap` class 表示一个 map，它为我们提供关于 elements 顺序的保证。它对应于 keys 的 sorting order，该顺序由它们的 natural order 决定（如果它们 implement `Comparable` interface），或由特定的 `Comparator` implementation 决定。

              - 这个 class implements `SortedMap` interface，它 extends 基础的 `Map` interface。它提供了一些与 keys 的 comparisons 相关的新 methods：

                - `Comparator<? super K> comparator()` returns 用于对 map 中 elements 进行 order 的 comparator，或者如果 map 使用其 keys 的 [natural ordering](https://hyperskill.org/learn/step/36545)，则 returns `null`；

                - `E firstKey()` returns map 中的第一个（最低的）key；

                - `E lastKey()` returns map 中的最后一个（最高的）key；

                - `SortedMap<K, V> headMap(K toKey)` returns 一个 submap，其中包含 keys strictly less than `toKey` 的 elements；

                - `SortedMap<K, V> tailMap(K fromKey)` returns 一个 submap，其中包含 keys greater than or equal to `fromKey` 的 elements；

                - `SortedMap<K, V> subMap(K fromKey, K toKey)` returns 一个 submap，其中包含 keys 在范围 `fromKey`（inclusive）`toKey`（exclusive）内的 elements；

              - 下面的 example 演示了如何创建和使用 `TreeMap` 的 object。这个 map 填充了 events，每个 event 都有一个 date（key）和 title（value）。

              - `LocalDate` 是一个表示 date 的 class。调用 `LocalDate.of(year, month, day)` method 会使用给定的 year、month 和 day 创建指定的 date object。

              - 
                ~~~
                SortedMap<LocalDate, String> events = new TreeMap<>();
                
                events.put(LocalDate.of(2017, 6, 6), "The Java Conference");
                events.put(LocalDate.of(2017, 6, 7), "Another Java Conference");
                events.put(LocalDate.of(2017, 6, 8), "Discussion: career or education?");
                events.put(LocalDate.of(2017, 6, 9), "The modern art");
                events.put(LocalDate.of(2017, 6, 10), "Coffee master class");
                
                LocalDate fromInclusive = LocalDate.of(2017, 6, 8);
                LocalDate toExclusive = LocalDate.of(2017, 6, 10);
                
                System.out.println(events.subMap(fromInclusive, toExclusive));
                ~~~
                

              - 这段 code 输出得到的 submap：

              - 
                ~~~
                {2017-06-08=Discussion: career or education?, 2017-06-09=The modern art}
                ~~~
                

              - 只有当你确实需要 elements 的 sorting order 时才使用 `TreeMap`，因为这个 implementation 比 `HashMap` 效率更低。

            - 对 maps 进行 Iterating

              - 无法直接对 map 进行 iterate，因为它没有 implement `Iterable` interface。幸运的是，maps 的一些 methods 会返回其他可 iterable 的 collections。iterating 时 elements 的顺序取决于 `Map` interface 的具体 implementation。

              - 下面的 code 展示了如何在 for-each loop 中 get keys 和 values：

              - 
                ~~~
                Map<String, String> friendPhones = Map.of(
                        "Bob", "+1-202-555-0118",
                        "James", "+1-202-555-0220",
                        "Katy", "+1-202-555-0175"
                );
                
                // printing names
                for (String name : friendPhones.keySet()) {
                    System.out.println(name);
                }
                
                // printing phones
                for (String phone : friendPhones.values()) {
                    System.out.println(phone);
                }
                ~~~
                

              - 如果你想在同一个 iteration 中 print 一个 key 及其关联的 value，你可以 get `entrySet()` 并 iterate over 它。

              - 
                ~~~
                for (var entry : friendPhones.entrySet()) {
                    System.out.println(entry.getKey() + ": " + entry.getValue());
                }
                ~~~
                

              - 这段 code 如我们所预期的那样 print 所有 pairs：

              - 
                ~~~
                Bob: +1-202-555-0118
                James: +1-202-555-0220
                Katy: +1-202-555-0175
                ~~~
                

              - 我们使用 Java 10 中发布的 `var` 来 declare 这个 loop 的 variable `entry`，但这不是必需的。如果你有较旧版本的 Java，或者只是不想使用 `var`，你可以像 `Map.Entry<String, String>` 那样显式地写出 data type。

              - 如果你更喜欢这种方式，可以通过使用带两个 arguments 的 lambda expression 来实现相同的 behavior：

              - 
                ~~~
                friendPhones.forEach((name, phone) -> System.out.println(name + ": " + phone));
                
                ~~~
                

            - 其他 collections 作为 values

              - 由于 collections 也是 objects，因此可以将其他 collections 作为 values 存储在 maps 中。

              - 下面是一个带有 synonyms 的 map 的示例：

              - 
                ~~~
                Map<String, Set<String>> synonyms = new HashMap<>();
                
                synonyms.put("Do", Set.of("Execute"));
                synonyms.put("Make", Set.of("Set", "Attach", "Assign"));
                synonyms.put("Keep", Set.of("Hold", "Retain"));
                
                // {Keep=[Hold, Retain], Make=[Attach, Assign, Set], Do=[Execute]}
                System.out.println(synonyms);
                ~~~
                

              - 另一方面，将 collections 作为 map 的 keys 存储并不常见，而且它有一些 restrictions。这样的 keys 应该由 **immutable** collections 表示。我们在这里不考虑这种情况。

            - Map equality

              - 如果两个 maps 包含相同的 keys 和 values，则认为它们 equal。maps 的 types 并不重要。

              - 因此，下面的 maps 完全 equal：

              - 
                ~~~
                Map<String, Integer> namesToAges1 = Map.of("John", 30, "Alice", 28);
                Map<String, Integer> namesToAges2 = new HashMap<>();
                
                namesToAges2.put("Alice", 28);
                namesToAges2.put("John", 30);
                
                System.out.println(Objects.equals(namesToAges1, namesToAges2)); // true
                ~~~
                

              - 但下面两个 maps 是不同的，因为第二个 map 不包含 "Alice"：

              - 
                ~~~
                Map<String, Integer> namesToAges1 = Map.of("John", 30, "Alice", 28);
                Map<String, Integer> namesToAges2 = Map.of("John", 30);
                
                System.out.println(Objects.equals(namesToAges1, namesToAges2)); // false
                ~~~
                

              - 至此，我们结束了对 maps 的讨论。这里有很多 theory。如果有你不理解的地方，无论如何先试着 practice，等有疑问时再回到 theory。

            - Conclusion

              - Java 中有许多 `Map` inteface 的 implementations，它们由不同的 principles 支撑。`LinkedHashMap` 通过提供 ordering 扩展了 `HashMap` 的 functionality。`TreeMap` 使用 tree 作为 backed data structure。`Map` 非常 agile，可以将每个 class 存储为 key 或 value。
