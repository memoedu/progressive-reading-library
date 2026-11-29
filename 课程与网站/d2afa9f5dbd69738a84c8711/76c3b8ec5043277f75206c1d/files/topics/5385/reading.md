# TreeMap

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Map hierarchy implementations

###### TreeMap

            - 想象你正在建造一个巨大的仓库。如果你的唯一目标是把进来的物品扔进存储中，并用一个唯一的 barcode 立即取回它们，那么像 Java 的 `HashMap` 这样的 hash table 可能非常有用。它使用数学 hash codes 把物品扔进随机的 buckets，让你能在零点几毫秒内取回任何特定物品。但如果你走进那个仓库并问：*"给我所有价格在 $10 和 $20 之间的物品，"* 或者 *"给我看这个之后的下一个最贵的物品"*，会发生什么？使用 hash table 时，你唯一的选择是打开并检查整栋建筑里的每一个盒子，这可能是一个非常低效的过程。

            - 在 Java Collections Framework 中，maps 把唯一的 keys 与 values 关联起来。虽然 `HashMap` 是最常见的 implementation，为基础操作提供平均情况下的 constant-time complexity $O(1)$，但它不保证任何 iteration order。如果你的应用要求 entries 始终有序，Java 提供了 `TreeMap` 类。

            - Java TreeMap

              - 一个 `TreeMap` 是 `Map` interface 的一个 sorted、tree-based implementation。与 hash tables 不同，它不使用 hashing。相反，它把它的 keys 维护在一个严格的、sorted 的顺序中。这种 sorting 可以遵循 keys 的 natural ordering，或者遵循在 map construction 时提供的 `Comparator` 所定义的自定义 ordering。这种结构性保证伴随着一个轻微的性能权衡：诸如 insertion、retrieval 和 deletion 这样的操作以 $O(log n)$ 的 logarithmic time complexity 运行。

              - 为了理解 `TreeMap` 的能力，我们可以分析它在 Java hierarchy 中的位置：

              - ![](../../media/8a8886c5514a2734ae851b50cd5fef2bbbd18120d14f7de0619b91f52df2e94f.png)

              - `TreeMap` 实现了 `NavigableMap` interface，后者又 extends `SortedMap` interface。`SortedMap` 本身 extends `SequencedMap` interface，后者最终 extends `Map` interface。`TreeMap` 还 extends 抽象类 `AbstractMap`，后者又 implements `Map`。

                - **Map**：定义了 key-value pairs 的基本概念。

                - **SortedMap**：extends `Map` 以保证 keys 被维护在一个 total ordering 中。它引入了 range-view methods（`subMap()`、`headMap()`、`tailMap()`）和 endpoint queries——但请注意，在这个层级上，那些 endpoint queries 仅限于 `firstKey()` 和 `lastKey()`，它们只返回 key。

                - **NavigableMap**：extends `SortedMap` 以添加 navigation methods。这些方法帮助我们在相对于一个 search target 的情况下找到最接近匹配的 keys：`floorKey()`、`ceilingKey()`、`lowerKey()` 和 `higherKey()`，以及它们返回 entry 的对应方法 `floorEntry()`、`ceilingEntry()`、`lowerEntry()` 和 `higherEntry()`。`NavigableMap` 还引入了 `firstEntry()` 和 `lastEntry()`，它们返回完整的 `Map.Entry` 而不只是 key。这些方法一起把这个 map 从一个简单的 sorted container 转变为一个可搜索的 index。

              - 值得注意的是，`SequencedMap` 是这个 hierarchy 中相对较新的添加——它在 Java 21 中被引入，以给具有已定义 encounter order 的 collections（如 `TreeMap` 和 `LinkedHashMap`）提供一组用于处理该 order 的通用方法。

            - 内部工作机制

              - 在一个 binary search tree（BST）中，每个 node 遵循一个简单的 ordering 规则：left child 总是比它的 parent 小，而 right child 总是更大。这个 property 首先使 ordered traversal 和快速 lookups 成为可能。一个标准 BST 提供 $O(log n)$ 的平均情况 search complexity。然而，如果你按 sorted 顺序插入 elements（例如 1、2、3、4、5），一个标准 BST 会退化为一个类似 linked list 的线性结构。在这个 worst-case scenario 中，性能下降到 $O(n)$。

              - 为了保证无论 insertion order 如何都具有 logarithmic 性能，`TreeMap` 使用一个 **Red-Black Tree** 作为它的 backing structure。一个 Red-Black Tree 是一个 self-balancing binary search tree，它在 search 性能和维持 balance 的成本之间提供良好的平衡。树中的每个 node 存储一个 key-value pair，并包含一个内部 color bit，被指定为 red 或 black。该结构强制执行五条 invariant 规则以维持 balance：

                - 每个 node 被着色为 red 或 black。

                - 树的 root node 总是 black。

                - 所有终端 `NIL` leaves（空 leaf placeholders）被视为 black。

                - 没有 Red-Red conflicts：一个 red node 不能有 red children（任何 path 上都不能有两个 red nodes 相邻）。

                - Black-height consistency：从一个 node 到它的任何后代 `NIL` leaves 的每条 path 必须包含完全相同数量的 black nodes。

              - 这些 properties 保证从 root 到任何 leaf 的最长 path 至多是最短 path 的两倍长。

              - 在内部，该结构用一个私有静态 `Entry` 类表示每个 node，该类持有 key、value、对它的 left child、right child 和 parent 的 references，以及 color bit：

              - 
                ~~~
                static final class Entry<K,V> implements Map.Entry<K,V> {
                    K key;
                    V value;
                    Entry<K,V> left;
                    Entry<K,V> right;
                    Entry<K,V> parent;
                    boolean color = BLACK;
                }
                ~~~
                

              - 下面的图片直观地展示了 red-black tree 的样子——顶部的 black root，red nodes 从不彼此相邻，并且向下到 leaf 的每条 path 都经过相同数量的 black nodes。

              - ![](../../media/23fc17163e6d1d8c504603c796f07054fdfc7f5d9d24ef0ff4a17cc194450e51.png)

            - Structural rebalancing

              - 创建 `TreeMap` 时最重要的两个方法是 `put()` 和 `remove()` 方法。当你通过 `put()` 或 `remove()` 修改 `TreeMap` 时，这棵树可能违反这些 properties。这棵树会自动执行两种恢复机制：

                - **Recoloring**：翻转 nodes 的 color bit 以恢复 color balance rules。

                - **Rotations**：移动 parent-child pointer relationships 以在物理上 restructure 并 rebalance 这棵树。**Left Rotation** 提升一个 node 的 right child，而 **Right Rotation** 提升一个 node 的 left child。

              - 在 insertion 期间，这棵树最多需要两次 rotations 来 restore balance。在 deletion 期间，它最多需要三次。这为 search、insertion 和 deletion 维持了 $O(log n)$ 的 guaranteed performance limit。

            - Natural vs. custom ordering

              - 由于 `TreeMap` 依赖 comparisons 来放置 nodes，所有 keys 必须要么实现 `Comparable`，要么通过所提供的 `Comparator` 可比较。你可以用两种方式建立这种 ordering：

                - 如果你使用 default constructor 构造一个 `TreeMap`，这些 keys 会按照它们的 **natural ordering** 排序。为此，key class 必须实现 `Comparable` interface，并且 keys 必须相互可比较（例如，你不能将一个 `String` 与一个 `Integer` 比较）。否则，会抛出一个 `ClassCastException`：

                - 
                  ~~~
                  import java.util.TreeMap;
                  
                  public class NaturalOrderingDemo {
                      public static void main(String[] args) {
                          TreeMap<String, Integer> studentGrades = new TreeMap<>();
                          studentGrades.put("Charlie", 88);
                          studentGrades.put("Alice", 95);
                          studentGrades.put("Bob", 91);
                  
                          // Iteration follows alphabetical (natural) order
                          System.out.println(studentGrades);
                          // Output: {Alice=95, Bob=91, Charlie=88}
                      }
                  }
                  ~~~
                  

                - 如果你想以非标准顺序对 elements 排序，你可以向 `TreeMap` constructor 传入一个自定义的 `Comparator`：

                - 
                  ~~~
                  import java.util.Comparator;
                  import java.util.TreeMap;
                  
                  public class CustomOrderingDemo {
                      public static void main(String[] args) {
                          // Sort strings in reverse alphabetical order
                          TreeMap<String, Integer> reverseGrades = new TreeMap<>(Comparator.reverseOrder());
                          reverseGrades.put("Charlie", 88);
                          reverseGrades.put("Alice", 95);
                          reverseGrades.put("Bob", 91);
                  
                          System.out.println(reverseGrades);
                          // Output: {Charlie=88, Bob=91, Alice=95}
                      }
                  }
                  ~~~
                  

            - Navigational methods and range queries

              - `NavigableMap` 的实现为 relative key lookups 和 range operations 提供了功能强大的方法。`TreeMap` 让你即使 map 中不存在确切的目标 key，也能定位相邻的 keys 或 entries：

                - `floorKey(K key)`：返回小于或等于 target 的最大 key。

                - `ceilingKey(K key)`：返回大于或等于 target 的最小 key。

                - `lowerKey(K key)`：返回严格小于 target 的最大 key。

                - `higherKey(K key)`：返回严格大于 target 的最小 key。

                - `floorEntry(K key)`：返回 key 小于或等于 target 的最大 key 所对应的 entry（key 和 value）。

                - `ceilingEntry(K key)`：返回 key 大于或等于 target 的最小 key 所对应的 entry。

                - `lowerEntry(K key)`：返回 key 严格小于 target 的最大 key 所对应的 entry。

                - `higherEntry(K key)`：返回 key 严格大于 target 的最小 key 所对应的 entry。

              - 如果你在管理 scheduled times，你可以判断一个 requested slot 是否与 existing entries 冲突，或者找出最近的 open slots：

              - 
                ~~~
                import java.util.TreeMap;
                
                public class Scheduler {
                    public static void main(String[] args) {
                        TreeMap<Integer, String> appointments = new TreeMap<>();
                        appointments.put(900, "Breakfast Meeting");
                        appointments.put(1030, "Code Review");
                        appointments.put(1300, "Client Call");
                
                        int requestedTime = 1100;
                
                        // Find closest bookings around 11:00 AM
                        Integer previousBooking = appointments.floorKey(requestedTime); // 1030
                        Integer nextBooking = appointments.ceilingKey(requestedTime);   // 1300
                
                        System.out.println("Slot before 11:00: " + previousBooking);
                        System.out.println("Slot after 11:00: " + nextBooking);
                    }
                }
                ~~~
                

              - 除此之外，你可以使用 view methods 提取一个 map 的特定 regions：

                - `subMap(fromKey, toKey)`：位于 `fromKey`（inclusive）与 `toKey`（exclusive）之间的 Entries。

                - `headMap(toKey)`：keys strictly less than `toKey` 的 Entries。

                - `tailMap(fromKey)`：keys greater than or equal to `fromKey` 的 Entries。

              - 
                ~~~
                import java.util.SortedMap;
                import java.util.TreeMap;
                
                public class ViewMethodsDemo {
                    public static void main(String[] args) {
                        TreeMap<Integer, String> appointments = new TreeMap<>();
                        appointments.put(900, "Breakfast Meeting");
                        appointments.put(1030, "Code Review");
                        appointments.put(1300, "Client Call");
                        appointments.put(1500, "Team Sync");
                
                        // Entries between 09:00 (inclusive) and 13:00 (exclusive)
                        SortedMap<Integer, String> morningSlots = appointments.subMap(900, 1300);
                        System.out.println("Morning slots: " + morningSlots);
                        // Output: Morning slots: {900=Breakfast Meeting, 1030=Code Review}
                
                        // Entries strictly before 13:00
                        SortedMap<Integer, String> beforeLunch = appointments.headMap(1300);
                        System.out.println("Before lunch: " + beforeLunch);
                        // Output: Before lunch: {900=Breakfast Meeting, 1030=Code Review}
                
                        // Entries from 13:00 onward
                        SortedMap<Integer, String> fromLunch = appointments.tailMap(1300);
                        System.out.println("From lunch onward: " + fromLunch);
                        // Output: From lunch onward: {1300=Client Call, 1500=Team Sync}
                    }
                }
                ~~~
                

              - 这些 methods 返回的是 **backed views**，而不是 copies（它们不会 allocate 一个新的 map）。原始的 `TreeMap` 会立即反映 submap view 中的任何 structural changes，而在 submap view 内所做的 modifications 会 propagate back 到原始的 `TreeMap`。

              - 请记住，如果你试图向一个 submap view 中 insert 一个位于该 submap 创建时所定义的 range boundaries 之外的 key，这个 map 会 throw 一个 `IllegalArgumentException`。

            - Key constraints 与 pitfalls

              - 在使用一个 `TreeMap` 时，有几条关键的行为规则和结构约束需要记住。

                - **Null keys are prohibited**：与 `HashMap` 不同——它允许一个 `null` key——`TreeMap` 禁止 `null` keys。试图 insert `null` 会 throw 一个 `NullPointerException`，因为内部的 comparison methods（`compareTo()` 或 `compare()`）无法对现有的 keys 评估一个 `null` reference。

                - **Comparison overrides equality**：一个标准的 `HashMap` 使用 `equals()` 和 `hashCode()` methods 来确定 key identity。`TreeMap` 在 lookup 和 insertion 时完全忽略 `equals()`。它认为两个 keys 相同，当且仅当它们的 comparison 评估为 `0`。

                - 如果你的 key 的 `compareTo()` method 与其 `equals()` method 不一致，这个 class 会违反 `Map` interface 的标准 contract。

                - 
                  ~~~
                  import java.math.BigDecimal;
                  import java.util.HashMap;
                  import java.util.TreeMap;
                  
                  public class EqualityMismatchDemo {
                      public static void main(String[] args) {
                          BigDecimal val1 = new BigDecimal("1.0");
                          BigDecimal val2 = new BigDecimal("1.00");
                  
                          // BigDecimal equals() checks precision, so they are not equal
                          System.out.println("equals() result: " + val1.equals(val2)); // false
                  
                          // BigDecimal compareTo() evaluates numerical value, so they match
                          System.out.println("compareTo() result: " + val1.compareTo(val2)); // 0
                  
                          HashMap<BigDecimal, String> hash = new HashMap<>();
                          hash.put(val1, "One");
                          hash.put(val2, "Two");
                          System.out.println("HashMap size: " + hash.size()); // Size: 2
                  
                          TreeMap<BigDecimal, String> tree = new TreeMap<>();
                          tree.put(val1, "One");
                          tree.put(val2, "Two");
                          System.out.println("TreeMap size: " + tree.size()); // Size: 1 (val2 overwrote val1)
                      }
                  }
                  ~~~
                  

                - **Iteration efficiency**：许多开发者通过遍历 keys 并取出 values 来 iterate 一个 map：

                - 
                  ~~~
                  // Performance warning: O(n log n) operation
                  for (String key : sortedMap.keySet()) {
                      Integer value = sortedMap.get(key); 
                  }
                  ~~~
                  

                - 在一个 `HashMap` 中，这是可以接受的，因为 `.get(key)` 以 $O(1)$ time 运行。然而在一个 `TreeMap` 中，`.get(key)` 需要 traverse 这棵树，每次 lookup 花费 $O(log n)$ operations。这使整体的 iteration complexity 上升到 $O(nlog n)$。

                - 为了以 $O(n)$ time 高效地 iterate，请使用 `entrySet()` 同时取出 keys 和 values，而无需重复的 lookups：

                - 
                  ~~~
                  // Efficient iteration: O(n) operation
                  for (Map.Entry<String, Integer> entry : sortedMap.entrySet()) {
                      String key = entry.getKey();
                      Integer value = entry.getValue();
                  }
                  ~~~
                  

            - 结论

              - Java 的 `TreeMap` 是一个极其有用的工具。通过将 Red-Black tree 的复杂逻辑隐藏在一个简洁的 interface 之后，它为你提供了一种简单的方式来保持数据有序且可搜索。如果你知道如何使用它的 navigation methods、避开基本的 comparison pitfalls，并写出高效的 loops，那么你就扎实掌握了如何在 Java 中管理 data structures。

              - 当你需要最快的 key-based lookups 而不关心顺序时，选择 `HashMap`。当你需要 keys 保持有序、执行 range queries，或频繁搜索相邻的 keys 时，选择 `TreeMap`。
