# The SequencedMap interface

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### Sequenced collections

###### The SequencedMap interface

            - 一个 `SequencedMap<K, V>` 是一个 map，它记住其 entries 的 exact order。与不保证任何 specific order 的 `Map` interface 不同，一个 sequenced map 将 standard key-value storage 与 double-ended queue 的特性结合起来。我们可以用它从 sequence 的 beginning 或 end 插入、访问或删除 entries。

            - **Note\:** `SequencedMap` 是在 Java 21 中引入的，作为 [JEP 431](https://openjdk.org/jeps/431) 的一部分。

            - Motivation & use cases

              - 在 Java 21 之前，map ordering 仅限于用于 insertion order 的 `LinkedHashMap` 和用于 sorted order 的 `TreeMap`。两者都没有提供用于 front-or-back operations 的 built-in methods。开发者常常不得不编写复杂的 workarounds 来创建诸如 Least Recently Used (LRU) caches、event logs 或 history buffers 之类的东西。

              - `SequencedMap` 解决了这个问题。它引入了 sequence-sensitive operations，因此你获得 predictable iteration 和 double-ended access，而不会破坏 Java maps 的 standard rules。

            - SequencedMap<K,V> interface

              - 在 Java collection hierarchy 中，`SequencedMap<K, V>` 是 standard `Map<K, V>` interface 的直接 subinterface。

              - 它充当更具体的 map types 的 parent interface，包括 `SortedMap`、`NavigableMap` 和 `ConcurrentNavigableMap`。你会遇到的一些常见 implementations 是 `LinkedHashMap`、`TreeMap` 和 `ConcurrentSkipListMap`。

              - 因为它 extends `Map`，一个 `SequencedMap` 遵循 standard `Map` contract。例如，它确保每个 key 都是 unique，并且像 `equals()` 和 `hashCode()` 这样的 methods 行为一致。`SequencedMap` 为这些规则增加了一个主要特性：predictable iteration sequence。像 `forEach()` 或 `replaceAll()` 这样的 inherited methods 以严格的、明确定义的 order 处理 entries。

            - Key API methods

              - `SequencedMap` interface 在 standard `Map` API 之上增加了 double-ended capabilities。这些包括：

              - 
                ~~~
                interface SequencedMap<K, V> extends Map<K, V> {
                    // new methods
                    // Positional insertion
                    V putFirst(K k, V v);
                    V putLast(K k, V v);
                    // Sequenced views
                    SequencedMap<K, V> reversed();
                    SequencedSet<K> sequencedKeySet();
                    SequencedCollection<V> sequencedValues();
                    SequencedSet<Map.Entry<K, V>> sequencedEntrySet();
                
                    // methods promoted from NavigableMap
                    // Positional access and removal
                    Map.Entry<K, V> firstEntry();
                    Map.Entry<K, V> lastEntry();
                    Map.Entry<K, V> pollFirstEntry();
                    Map.Entry<K, V> pollLastEntry();
                }
                ~~~
                

              - 以下是关于如何使用这些新 methods 中每一个的详细分解：

                - `putFirst(K key, V value)`：这个 method 在 map 的 front 插入一个新的 key-value mapping。如果 key 已经存在，map 会更新 value 并将整个 entry 移动到 sequence 的 front：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.put("a", 1);
                map.put("b", 2);
                
                // Output: {a=1, b=2}
                System.out.println(map);
                
                map.putFirst("b", 3);
                
                // Output: {b=3, a=1}
                System.out.println(map);
                ~~~
                

              - **Implementation requirements\:** 默认情况下，这个 method 抛出一个 `UnsupportedOperationException`。这是因为并非所有 map implementations 都支持 positional insertion。例如，`TreeMap` 根据 keys 自动 sorts entries，使得无法强制一个 entry 成为 "first"。然而，`LinkedHashMap` 显式 overrides 这个 method 以支持它。

              - **Returns\:** 与该 key 关联的 previous value，如果没有则为 `null`。

                - `putLast(K key, V value)`：这个 method 在 map 的 end 插入一个新的 key-value mapping。如果 key 已经存在，map 会更新 value 并将 entry 移动到 sequence 的 end：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putFirst("first", 1);
                map.putLast("last", 2);
                
                // Output: {first=1, last=2}
                System.out.println(map);
                
                map.putLast("first", 10);
                
                // Output: {last=2, first=10}
                System.out.println(map);
                ~~~
                

              - **Implementation requirements\:** 与 `putFirst()` 一样，default implementation 抛出一个 `UnsupportedOperationException`，除非某个 class 显式支持 positional insertion。

              - **Returns\:** 与该 key 关联的 previous value，或 `null`。

                - `firstEntry()`：这个 method 根据其 encounter order 返回 map 中的第一个 key-value pair：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putLast("first", 1);
                map.putLast("second", 2);
                
                Map.Entry<String, Integer> first = map.firstEntry();
                
                // Output: first: 1
                System.out.println(first.getKey() + ": " + first.getValue());
                ~~~
                

              - **Implementation requirements\:** default implementation 从 map 的 `entrySet()` 获取一个 iterator。它返回该 entry 的一个 unmodifiable snapshot。这确保你不能通过返回的对象意外地直接改变 map 的 state。

              - **Returns\:** 第一个 mapping，或者如果这个 map 是 empty，则为 `null`。

                - `lastEntry()`: 这个方法 returns 这个 map 中的最后一个 key-value pair：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putLast("first", 1);
                map.putLast("second", 2);
                
                Map.Entry<String, Integer> last = map.lastEntry();
                
                // Output: second: 2
                System.out.println(last.getKey() + ": " + last.getValue());
                ~~~
                

              - **Implementation requirements\:** 它从这个 map 的 `entrySet()` 的 reversed view 中 obtains 一个 iterator，并 returns 它所找到的第一个 element 的 unmodifiable snapshot。

              - **Returns\:** 最后一个 mapping，或者如果 empty，则为 `null`。

                - `pollFirstEntry()`: 这个方法 removes 并 returns 这个 map 中的第一个 key-value pair。与 `firstEntry()` 不同，后者只 inspects 这个 element，而这个方法实际上 modifies 这个 map：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putLast("first", 1);
                map.putLast("second", 2);
                
                Map.Entry<String, Integer> removedFirst = map.pollFirstEntry();
                
                // Output: Removed: first=1
                System.out.println("Removed: " + removedFirst);
                
                // Output: Remaining: {second=2}
                System.out.println("Remaining: " + map);
                ~~~
                

              - **Implementation requirements\:** 它从这个 map 的 `entrySet()` 中 retrieves 一个 iterator，从 underlying map 中 removes 第一个 element，并 returns 它的 unmodifiable snapshot。

              - **Returns\:** 被 removed 的第一个 entry，或者如果 empty，则为 `null`。

                - `pollLastEntry()`: 这个方法 removes 并 returns 这个 map 中的最后一个 key-value pair：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putLast("first", 1);
                map.putLast("last", 2);
                
                Map.Entry<String, Integer> removedLast = map.pollLastEntry();
                
                // Output: Removed: last=2
                System.out.println("Removed: " + removedLast);
                
                // Output: Remaining: {first=1}
                System.out.println("Remaining: " + map);
                ~~~
                

              - **Implementation requirements\:** 它从这个 map 的 `entrySet()` 的 reversed view 中 retrieves 一个 iterator，removes 这个 element，并 returns 一个 unmodifiable snapshot。

              - **Returns\:** 被 removed 的最后一个 entry，或者如果 empty，则为 `null`。

                - `sequencedKeySet(), sequencedValues(), sequencedEntrySet()`: 这三个方法 returns 这个 map 的 keys（`SequencedSet<K>`）、values（`SequencedCollection<V>`）和 entries（`SequencedSet<Map.Entry<K,V>>`）的 sequenced views：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putLast("first", 1);
                map.putLast("second", 2);
                
                // Output: Keys: first, second
                System.out.print("Keys: ");
                for (String key : map.sequencedKeySet()) {
                    System.out.print(key + ", ");
                }
                
                // Output: Values: 1, 2
                System.out.print("\nValues: ");
                for (Integer val : map.sequencedValues()) {
                    System.out.print(val + ", ");
                }
                
                // Output: Entries: first=1, second=2
                System.out.print("\nEntries: ");
                for (var entry : map.sequencedEntrySet()) {
                    System.out.print(entry.getKey() + "=" + entry.getValue() + ", ");
                }
                ~~~
                

              - **Implementation requirements\:** 这些 views 是 partially immutable 的。如果你在它们上面 call `add()` 或 `addAll()`，它们会 throw 一个 `UnsupportedOperationException`。这阻止你直接通过这个 view 添加 elements。但是，你可以 remove elements，而这些 changes 会直接 reflect 在 underlying map 上。

              - **Returns\:** 一个与这个 map 的 encounter order 一致的 sequenced view。

                - `reversed()`: 这个方法 returns 这个 map 的一个 reverse-ordered view。encounter order 与原始 map 完全相反：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putLast("first", 1);
                map.putLast("second", 2);
                
                SequencedMap<String, Integer> reverseMap = map.reversed();
                
                // Output: second=2, first=1
                for (var entry : reverseMap.sequencedEntrySet()) {
                    System.out.print(entry.getKey() + "=" + entry.getValue() + ", ");
                }
                ~~~
                

              - **Implementation requirements\:** 这个方法 returns 一个 live view，而不是一个 copy。如果 implementation 允许通过 reversed view 进行 modifications，那些 changes 会直接 apply 到 underlying map。同样，对原始 map 的 updates 会立即在 reversed view 中 visible。

              - **Returns\:** 这个 map 的一个 reverse-ordered view。

                - `Collections.unmodifiableSequencedMap(SequencedMap<K,V> map)`: 这个 utility method returns 一个特定 `SequencedMap` 的 unmodifiable view：

              - 
                ~~~
                SequencedMap<String, Integer> map = new LinkedHashMap<>();
                map.putLast("A", 1);
                map.putLast("B", 2);
                
                SequencedMap<String, Integer> readOnlyMap = Collections.unmodifiableSequencedMap(map);
                
                // Reading works perfectly
                // Output: A=1
                System.out.println(readOnlyMap.firstEntry());
                
                // This will throw an UnsupportedOperationException
                readOnlyMap.putLast("C", 3);
                ~~~
                

              - **Implementation requirements\:** 它把提供的 map 包装在一个 view 中，该 view blocks 任何 structural modifications。如果你 call 像 `put()`、`remove()` 或 `pollFirstEntry()` 这样的 mutating methods，程序会 throw 一个 `UnsupportedOperationException`。

              - **Returns\:** 一个 read-only sequenced map view。

            - Iteration 与 traversal

              - 按 forward 和 reverse 顺序遍历 elements 是 straightforward 的。你不需要使用 backwards loops 或把 map 转换成 array。

              - 通过利用 `sequencedEntrySet()`、`sequencedKeySet()` 以及 `reversed()` view，你可以使用标准的 `for-each` loops 来 iterate over 你的数据：

              - 
                ~~~
                import java.util.SequencedMap;
                import java.util.LinkedHashMap;
                
                public class IterationDemo {
                    public static void main(String[] args) {
                        SequencedMap<String, Integer> map = new LinkedHashMap<>();
                        map.putLast("A", 1);
                        map.putLast("B", 2);
                        map.putLast("C", 3);
                
                        // Output: Forward order: A=1 B=2 C=3 
                        System.out.print("Forward order: ");
                        for (var entry : map.sequencedEntrySet()) {
                            System.out.print(entry.getKey() + "=" + entry.getValue() + " ");
                        }
                
                        // Output: Reverse order: C=3 B=2 A=1 
                        System.out.print("\nReverse order: ");
                        for (var entry : map.reversed().sequencedEntrySet()) {
                            System.out.print(entry.getKey() + "=" + entry.getValue() + " ");
                        }
                
                        // Output: Keys in reverse: C B A 
                        System.out.print("\nKeys in reverse: ");
                        for (var key : map.reversed().sequencedKeySet()) {
                            System.out.print(key + " ");
                        }
                    }
                }
                ~~~
                

            - Practical code example

              - 让我们看看如何用 `SequencedMap` 来管理一个动态任务列表。我们希望根据 urgency 来处理 items。这个 workflow 的运行方式如下：

                - 使用 `putLast()` 把新的 standard tasks 添加到 map 的 back。

                - 使用 `putFirst()` 把 highly urgent tasks 直接添加到 map 的 front。

                - 使用 `firstEntry()` 检查当前 highest-priority task。

                - 使用 `pollFirstEntry()` 从 front 完成并移除该 task。

              - 
                ~~~
                import java.util.SequencedMap;
                import java.util.LinkedHashMap;
                
                public class TaskPriorityExample {
                    public static void main(String[] args) {
                        SequencedMap<String, String> tasks = new LinkedHashMap<>();
                
                        // 1. Add standard tasks to the back
                        tasks.putLast("TASK-1", "Write documentation");
                        tasks.putLast("TASK-2", "Implement new feature");
                        
                        // 2. Add an urgent task to the front
                        tasks.putFirst("BUG-99", "Fix critical production issue");
                
                        System.out.println("Current tasks:");
                        for (var entry : tasks.sequencedEntrySet()) {
                            System.out.println("- " + entry.getKey() + ": " + entry.getValue());
                        }
                
                        // 3. Inspect the highest priority task
                        var currentTask = tasks.firstEntry();
                        System.out.println("\nNext to process: " + currentTask.getKey());
                
                        // 4. Complete and remove the task
                        tasks.pollFirstEntry();
                        System.out.println("Completed: " + currentTask.getKey());
                
                        System.out.println("\nRemaining tasks:");
                        for (var key : tasks.sequencedKeySet()) {
                            System.out.println("- " + key);
                        }
                    }
                }
                ~~~
                

            - Performance characteristics

              - 由于 `SequencedMap` 是一个 interface，它的 performance 完全取决于 backing implementation。它继承其 underlying class 的 time 和 space complexity。

              - **Time complexity**

              - 当使用像 `LinkedHashMap` 这样的 linked-entry implementation 时，像 `putFirst()`、`putLast()`、`firstEntry()` 和 `pollFirstEntry()` 这样的 methods 通常以 constant time $O(1)$ 运行。这些 entries 在内部按顺序链接，从而可以立即访问 head 或 tail。

              - 然而，在像 `TreeMap` 这样的 tree-based implementations 中，positional operations 需要遍历 tree structure。由于 search 和 re-balancing operations，这导致 logarithmic time complexity $O(\log n)$。创建 `reversed()` view 在所有 implementations 中都是 $O(1)$ operation，不过遍历该 view 仍然需要 $O(n)$ time。

              - **Space overhead**

              - 像 `LinkedHashMap` 这样的 classes 中的 space overhead 来自内部维护的额外 pointers，用于跟踪 forward 和 backward encounter order。这通常为每个 entry 增加 $O(1)$ memory overhead。这种设计与 `LinkedHashMap` 在 Java 21 之前的工作方式相同，因此使用 `SequencedMap` interface 不会引入意外的 memory overhead。

            - Conclusion

              - `SequencedMap` 为 Java maps 带来了实用的、order-sensitive 的 features。通过提供用于 double-ended insertion、retrieval 和 reverse traversal 的 standard methods，它简化了 ordered collections。无论你使用 `LinkedHashMap` 进行快速的 positional updates，还是使用 `TreeMap` 进行 sorted navigation，`SequencedMap` 都能帮助你编写更简洁、更可读的代码，而无需依赖复杂的 workarounds。
