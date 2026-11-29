# TreeSet

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### TreeSet

            - 本主题介绍 `TreeSet`，它是 Java 中 `NavigableSet` interface 的一个 popular implementation。像其他 `Set` implementations 一样，`TreeSet` 只 stores unique elements，但它还 maintains elements in a sorted order。在本主题中，我们将探讨 `TreeSet` 如何 works、它的 key features、constructors、methods 和 limitations。

            - TreeSet behavior

              - `TreeSet` 是一个 **sorted collection**，它不允许 duplicates，并按 **natural order**（或使用指定的 comparator）organizes 其 elements。在内部，它由 `TreeMap` backed，而后者又使用 **red-black tree** 实现——这是一种 self-balancing binary search tree。

              - 这种结构为 `add`、`remove` 和 `contains` 等 basic operations 带来高效的 $O(\log n)$ time complexity。

              - **Note\:** `TreeSet` 依赖 comparison logic 来 maintain sorted order。如果你修改一个已经在 `TreeSet` 中的对象，并且该对象的 comparison result 发生变化，那么这个 set 的 behavior 会变得不可预测，并可能 break 它的 invariants。

              - 我们来看一个简单的例子：

              - 
                ~~~
                public class TreeSetDemo {
                    public static void main(String[] args) {
                        Set<String> set = new TreeSet<>();
                        set.add("J. Bloch");
                        set.add("J. Gosling");
                        set.add("B. Eckel");
                        set.add("J. Bloch"); // duplicate
                
                        System.out.println(set); // [B. Eckel, J. Bloch, J. Gosling]
                    }
                }
                ~~~
                

              - 如上所示，TreeSet 会自动按 ascending order arranges elements，并且不包含 duplicates。

              - 以下是 `TreeSet` 的 key characteristics：

                - `TreeSet` 只 contains unique elements——不允许 duplicates。

                - Elements 按 natural order（或按 comparator）sorted。

                - `null` values 通常不被允许，尤其是在使用 natural ordering 时。

                - 为 basic operations（add、remove、contains）提供 $O(\log n)$ time complexity。

                - `TreeSet` 是 **not synchronized**，这意味着在多线程环境中直接使用它并不安全。要使其 thread-safe，你可以使用 `Collections.synchronizedNavigableSet()` 对它进行 wrap：

                - 
                  ~~~
                  NavigableSet<String> syncNavSet = Collections.synchronizedNavigableSet(new TreeSet<>());
                  ~~~
                  

                - 这个 wrapper 确保对该 set 的所有 access 都是 synchronized 的，并且还保留了 `NavigableSet` 的完整 API。

                - 不 maintain insertion order——它 maintain sorted order。

            - Constructors

              - `TreeSet` 提供了几个 constructors，包括：

              - 
                ~~~
                public TreeSet()
                public TreeSet(Collection<? extends E> c)
                public TreeSet(Comparator<? super E> comparator)
                public TreeSet(SortedSet<E> s)
                ~~~
                

              - 以下是一些如何使用它们的例子：

              - **1. Default constructor**
                创建一个空的 `TreeSet`，它按 natural order sorts elements：

              - 
                ~~~
                Set<String> set = new TreeSet<>();
                set.add("C");
                set.add("A");
                set.add("B");
                System.out.println(set); // [A, B, C]
                ~~~
                

              - **2. Constructor with a collection**
                创建一个 `TreeSet`，其 elements 来自另一个 collection：

              - 
                ~~~
                List<String> list = List.of("Mercury", "Venus", "Earth", "Earth");
                Set<String> set = new TreeSet<>(list);
                System.out.println(set); // [Earth, Mercury, Venus]
                ~~~
                

              - **3. Constructor with comparator**
                你可以使用一个 `Comparator` 来定义自己的 custom sorting：

              - 
                ~~~
                Set<String> set = new TreeSet<>(Comparator.reverseOrder());
                set.add("Apple");
                set.add("Banana");
                set.add("Cherry");
                System.out.println(set); // [Cherry, Banana, Apple]
                ~~~
                

            - Methods

              - `TreeSet` 同时 implements `SortedSet` 和 `NavigableSet` 这两个 interfaces。以下是每个中最常用的 methods：

              - `SortedSet` methods：

                - `add(E e)`：如果该 element 尚未存在，则 Adds 它。

                - `contains(Object o)`：如果该 element 在 set 中，则 Returns true。

                - `remove(Object o)`：如果指定的 element 存在，则 Removes 它。

                - `isEmpty()`：如果该 set 为空，则 Returns true。

                - `size()`：Returns elements 的数量。

                - `clear()`：从该 set 中 Removes 所有 elements。

                - `toArray()`：将该 set Converts 为一个 array。

                - `iterator()`：按照该 set 的 ordering，Returns 一个按 ascending order 遍历 elements 的 iterator。

              - `NavigableSet` methods：

                - `first()`：按照该 set 的 ordering（natural 或 comparator-based），Returns 最低的 element。

                - `last()`：按照该 set 的 ordering（natural 或 comparator-based），Returns 最高的 element。

                - `higher(E e)`：Returns 严格大于给定 element 的最小 element。

                - `lower(E e)`：Returns 严格小于给定 element 的最大 element。

                - `ceiling(E e)`：Returns 大于或等于给定 element 的最小 element。

                - `floor(E e)`：Returns 小于或等于给定 element 的最大 element。

              - 让我们看几个实际运行的例子：

              - 
                ~~~
                Set<Integer> set = new TreeSet<>();
                set.add(10);
                set.add(5);
                set.add(20);
                
                System.out.println(set.contains(10)); // true
                System.out.println(set.size()); // 3
                System.out.println(set); // [5, 10, 20]
                ~~~
                

              - **Accessing specific elements**

              - `TreeSet` 提供了有用的 methods 来查找相对于其他 elements 的 elements：

              - 
                ~~~
                TreeSet<Integer> numbers = new TreeSet<>();
                numbers.addAll(List.of(10, 20, 30, 40));
                
                System.out.println(numbers.higher(20));  // 30
                System.out.println(numbers.lower(20));   // 10
                System.out.println(numbers.ceiling(20)); // 20
                System.out.println(numbers.floor(25));   // 20
                System.out.println(numbers.first());     // 10
                System.out.println(numbers.last());      // 40
                ~~~
                

              - **Iteration**

              - 你可以使用标准的 `for-each` loop 或 `Iterator` 来 iterate over 一个 `TreeSet`。

              - 
                ~~~
                TreeSet<String> planets = new TreeSet<>();
                planets.add("Earth");
                planets.add("Mars");
                planets.add("Venus");
                
                for (String planet : planets) {
                    System.out.println(planet);
                }
                ~~~
                

              - 这将输出：

              - 
                ~~~
                Earth
                Mars
                Venus
                ~~~
                

              - 记住，这个 order 是 sorted，而不是 insertion-based。

            - 处理 null values

              - 与 `HashSet` 不同，`TreeSet` 在使用 natural ordering 时不允许 `null` elements。这是因为 `null` 无法使用 `compareTo()` method 与其他 elements 进行比较，尝试 insert 它会导致一个 `NullPointerException`。

              - 然而，如果提供了一个 **comparator** 来显式定义在 comparisons 期间如何处理它们，`TreeSet` 就可以存储 `null` elements。Java 提供了内置的 comparators，例如 `Comparator.nullsFirst()` 和 `Comparator.nullsLast()`，来帮助实现这一点：

                - `Comparator.nullsFirst()`：将 `null` 视为小于任何 non-null element，把它放在这个 set 的开头。

                - `Comparator.nullsLast()`：将 `null` 视为大于任何 non-null element，把它放在这个 set 的末尾。

              - 以下是如何在一个 `TreeSet` 中使用这些 comparators：

              - 
                ~~~
                Set<String> set1 = new TreeSet<>(Comparator.nullsFirst(Comparator.naturalOrder()));
                set1.add(null);
                set1.add("Apple");
                set1.add("Banana");
                System.out.println(set1); // [null, Apple, Banana]
                
                Set<String> set2 = new TreeSet<>(Comparator.nullsLast(Comparator.naturalOrder()));
                set2.add(null);
                set2.add("Apple");
                set2.add("Banana");
                System.out.println(set2); // [Apple, Banana, null]
                ~~~
                

              - 你也可以定义一个 **custom comparator**，以更定制化的方式处理 `null`。例如，下面的 comparator 按长度对 strings 进行排序，如果长度相等则按字母顺序排序，并且总是把 `null` values 放在最后：

              - 
                ~~~
                public class Main {
                    public static void main(String[] args) {
                        Set<String> names = new TreeSet<>(new LengthThenAlphabeticComparator());
                        names.add("Bob");
                        names.add(null);
                        names.add("Alice");
                        names.add("Eve");
                        names.add("Dave");
                        names.add("Dan");
                        names.add(null);
                        names.add("John");
                
                        System.out.println(names); // [Bob, Dan, Eve, Dave, John, Alice, null]
                    }
                }
                
                class LengthThenAlphabeticComparator implements Comparator<String> {
                    @Override
                    public int compare(String a, String b) {
                        if (a == null && b == null) { return 0; }
                        if (a == null) { return 1; }
                        if (b == null) { return -1; }
                
                        int lenCompare = Integer.compare(a.length(), b.length());
                        return (lenCompare != 0) ? lenCompare : a.compareTo(b);
                    }
                }
                ~~~
                

              - custom comparator 让你完全控制 `null` elements 在你的 set 中应该如何表现，比 `Comparator.nullsFirst()` 或 `Comparator.nullsLast()` 这样的内置 comparators 提供更大的灵活性。

            - TreeSet alternatives

              - 虽然 `TreeSet` 提供 sorted、unique 且 searchable 的存储，但在某些情况下其他 collections 可能更合适：

                - 如果你需要基本操作有更快的性能而不关心 order，可以考虑使用 `HashSet`。

                - 如果你需要 elements 按 insertion order 排列，`LinkedHashSet` 是更好的选择。

                - 如果你需要按 index 进行 random access，请使用像 `ArrayList` 这样的 list。

                - 对于 thread-safe sorted sets，可以考虑使用 `Collections.synchronizedNavigableSet()` 或像 `ConcurrentSkipListSet` 这样的第三方 concurrent collections。

              - `TreeSet` 对 sorted sets 来说 is excellent，但并非对每个 scenario 都总是 the best。所以，你应该始终根据你特定的 use case 来选择。

            - Conclusion

              - Java 中的 `TreeSet` class 是 `java.util` package 的一部分，并且是 `Set` interface 的一个 popular implementation。当你需要以 sorted order 存储一组 unique elements，并具备 efficient search capabilities 时，它尤其有用。

              - 以下是它的 key characteristics 的 overview：

                - 只存储 unique elements —— duplicates 是不允许的。

                - 以 sorted order 维护 elements（natural 或由 custom comparator 定义）。

                - 在 natural ordering 下不允许 `null` elements。

                - 得益于它的 red-black tree structure，为基础 operations 提供 $O(\log n)$ time complexity。

                - Not synchronized —— 如果在 multithreaded contexts 中使用，则需要 external synchronization。

                - 不支持按 index 的 random access（与 lists 不同）。

              - 由于这些 properties，当你需要一个 searchable、sorted 且 duplicate-free 的 collection 时，`TreeSet` 是一个 excellent choice。然而，如果你需要不同的 ordering、对 nulls 的支持，或更快的 performance，那么像 `HashSet`、`LinkedHashSet` 或 `ArrayList` 这样的 alternatives 可能更合适。
