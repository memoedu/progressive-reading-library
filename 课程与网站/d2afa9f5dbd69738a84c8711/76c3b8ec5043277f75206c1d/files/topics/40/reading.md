# The Set interface

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Set interface

          - 当你需要在一个 collection 中只保留 unique elements、去除一个 sequence 中的 duplicates，或者打算执行一些 mathematical operations 时，你可以使用一个 **set**。

          - 一个 **set** 是<u>a collection of unique elements</u>，就像 mathematical set 一样。set 与 array 或 list 有显著不同，因为不可能通过 index 获取 element。

          - 在本主题中，我们将考虑 **mutable** 和 **immutable** sets 及其差异。我们所有的示例都将使用 strings 和 numbers，因为将 custom classes 的 objects 作为 elements 存储有一些 significant points。这将在其他主题中考虑。

          - Set interface

            - *The Collections framework* 提供 `Set<E>` interface 来将 **set** 表示为 abstract data type。它继承 `Collection<E>` interface 的所有 methods，但不添加任何新的 methods。最广泛使用的 methods 包括 `contains`、`add`、`addAll`、`remove`、`removeAll`、`size`，以及我们在前面关于 Collections framework 的主题中考虑过的其他 methods。

            - `add` 和 `addAll` methods 仅当那些 elements 尚未在 set 中时才将 elements 添加到 set。一个 set 始终只包含 unique elements。

            - 在谈论 `Set<E>` interface 时，有一个 method 值得特别注意，因为它经常与 sets 一起使用：`retainAll(Collection<E> coll)`。它仅保留那些包含在 specified collection 中的 set elements。

            - 要开始使用一个 set，你需要实例化它的一个 implementations：`HashSet`、`TreeSet` 和 `LinkedHashSet`。这些是 mutable sets，它们使用不同的 rules 来 ordering elements，并有一些 additional methods。它们还针对不同类型的 operations 进行了优化。还有 **immutable** sets，它们的 names 对 programmers 来说并不重要。它们也实现 `Set<E>` interface。

            - 此外，还有一种针对 `enum` types 的高性能 implementation `EnumSet` 。我们不会在本主题中考虑它。

          - Immutable sets

            - 创建一个 **set** 的最简单方式是调用 `Set` interface 的 `of` method。

            - 
              ~~~
              Set<String> emptySet = Set.of();
              Set<String> people = Set.of("Larry", "Kenny", "Sabrina");
              Set<Integer> numbers = Set.of(100, 200, 300, 400);
              ~~~
              

            - 它返回一个 **immutable** set，包含所有传入的 elements 或一个 empty set。在创建 set constants 或测试一些 code 时，使用 `of` method 很方便。

            - **immutable** sets 的 elements 的 order 不是固定的：

            - 
              ~~~
              System.out.println(emptySet); // []
              System.out.println(people);  // [Kenny, Larry, Sabrina] or another order
              System.out.println(numbers);  // [400, 200, 300, 100] or another order
              ~~~
              

            - 最广泛使用的 [set operations](https://hyperskill.org/learn/step/3575) 之一是检查一个 set 是否包含一个 element。这里有一个示例：

            - 
              ~~~
              System.out.println(emptySet.contains("hello")); // false
              System.out.println(people.contains("Sabrina")); // true
              System.out.println(people.contains("John")); // false
              System.out.println(numbers.contains(300)); // true
              ~~~
              

            - 对于 **immutable** sets，只能调用 `contains`、`size` 和 `isEmpty` methods。所有其他 methods 将抛出 `UnsupportedOperationException`，因为它们试图更改 set。如果你想添加/删除 elements，请使用 `HashSet`、`TreeSet` 或 `LinkedHashSet` 之一。

            - 接下来，我们将考虑 `Set` interface 的三个主要 **mutable** implementations。

          - HashSet

            - `HashSet` class 表示一个由 **[hash table](https://hyperskill.org/learn/step/3575)** 支持的 set。它使用 elements 的 [hash codes](https://hyperskill.org/learn/step/3575) 来有效地存储它们。它不保证 set 的 iteration order；特别是，它不保证 order 随时间保持不变。

            - 以下示例演示了创建一个 `HashSet` 并向其中添加 countries（带有一个 duplicate）。输出结果不包含 duplicates。

            - 
              ~~~
              Set<String> countries = new HashSet<>();
              
              countries.add("India");
              countries.add("Japan");
              countries.add("Switzerland");
              countries.add("Japan");
              countries.add("Brazil");
              
              System.out.println(countries); // [Japan, Brazil, Switzerland, India]
              System.out.println(countries.contains("Switzerland")); // true
              ~~~
              

            - 尽管从技术上讲，`HashSet` 的 order 在某种程度上由 `hashCode` 决定，但依赖这样的 features 是一种 bad practice，因为这种 dependency 相当复杂。`HashSet` 应被视为一个 unordered set。

            - 你不得依赖这个 set 中 elements 的 order，即使使用 **for-each** loop 也是如此。

            - `HashSet` class 为 basic operations（`add`、`remove` 和 `contains`）提供 constant time 的 `O(1)` performance，前提是 [hash function](https://hyperskill.org/learn/step/3575) 将 elements 正确地分散到 buckets 中。

            - 在实践中，sets 常被用来检查某些 elements 是否属于它们。对于这类情况，特别推荐 `HashSet` class，因为它的 `contains` operation 经过了高度优化。

          - TreeSet

            - `TreeSet` class 表示一个对 elements 的 order 提供保证的 set。它对应于由 elements 的 [natural order](https://hyperskill.org/learn/step/3575)（如果它们实现 `Comparable` interface）或由特定的 `Comparator` implementation 所确定的 sorting order。

            - elements 被 sorted 的 order 与你对包含这些 elements 的 array 或 list 使用 sort algorithm 时相同。

            - `TreeSet` class 实现 `SortedSet` interface，后者扩展了基础 `Set` interface。`SortedSet` interface 提供了一些与 elements 的 comparisons 相关的新 methods：

              - `Comparator<? super E> comparator()` 返回用于对 set 中 elements 进行 order 的 **comparator**，如果该 set 使用其 elements 的 natural ordering，则返回 `null`；

              - `SortedSet<E> headSet(E toElement)` 返回一个 subset，其中包含严格小于 `toElement` 的 elements；

              - `SortedSet<E> tailSet(E fromElement)` 返回一个 subset，其中包含大于或等于 `fromElement` 的 elements；

              - `SortedSet<E> subSet(E fromElement, E toElement)` 返回一个 subset，其中包含范围 `fromElement`（inclusive）到 `toElement`（exclusive）内的 elements；

              - `E first()` 返回 set 中的第一个（最低的）element；

              - `E last()` 返回 set 中的最后一个（最高的）element。

            - 下面的示例演示了所列出的部分 methods：

            - 
              ~~~
              SortedSet<Integer> sortedSet = new TreeSet<>();
              
              sortedSet.add(10);
              sortedSet.add(15);
              sortedSet.add(13);
              sortedSet.add(21);
              sortedSet.add(17);
              
              System.out.println(sortedSet); // [10, 13, 15, 17, 21]
              
              System.out.println(sortedSet.headSet(15)); // [10, 13]
              System.out.println(sortedSet.tailSet(15)); // [15, 17, 21]
               
              System.out.println(sortedSet.subSet(13,17)); // [13, 15] 
              
              System.out.println(sortedSet.first()); // minimum is 10
              System.out.println(sortedSet.last());  // maximum is 21
              ~~~
              

            - 注意，虽然 `HashSet` 比 `TreeSet` 快得多：大多数 operations 是 constant-time 对 log-time，但它不提供任何 ordering guarantees。如果你需要使用 `SortedSet` interface 中的 operations，或者需要 value-ordered iteration，请使用 `TreeSet`；否则，`HashSet` 会是更好的选择。

          - LinkedHashSet

            - `LinkedHashSet` class 表示一个带有 linked elements 的 set。它与 `HashSet` 的不同之处在于，它保证 elements 的 order 与它们被插入 set 的 order 相同。重新插入一个已经在 `LinkedHashSet` 中的 element 不会改变这个 order。

            - 在某种意义上，`LinkedHashSet` 介于 `HashSet` 和 `TreeSet` 之间。它实现为一个带有贯穿其中的 [linked list](https://hyperskill.org/learn/step/3575) 的 hash table，这个 set 提供 *insertion-ordered* iteration，并且运行速度几乎与 `HashSet` 一样快。

            - 下面的示例演示了这一点。

            - 
              ~~~
              Set<Character> characters = new LinkedHashSet<>();
              
              for (char c = 'a'; c <= 'k'; c++) {
                  characters.add(c);
              }
                      
              System.out.println(characters); // [a, b, c, d, e, f, g, h, i, j, k]
              ~~~
              

            - 在这段代码中，characters 的 order 始终相同，并且与它们被插入 set 的 order 一致。

            - `LinkedHashSet` implementation 使它的 clients 免受 `HashSet` 提供的 chaotic ordering 影响，而不会 incur 与 `TreeSet` 相关的 operations 的 increased time cost。但 `LinkedHashSet` 需要更多 memory 来 storing elements。

          - Set operations

            - 你已经见过一些 sets 上的 operations。现在让我们看看通常被称为 **set theoretic operations** 的、来自 math 的 operations。有趣的是，在 Java 中它们对所有 collections 都是常见的，而不仅是对 sets。

            - 这里有一个此类 operations 的例子。首先，我们创建一个 mutable set。然后，我们对它 apply operations，改变 elements。

            - 
              ~~~
              // getting a mutable set from an immutable one
              Set<String> countries = new HashSet<>(List.of("India", "Japan", "Switzerland"));
              
              countries.addAll(List.of("India", "Germany", "Algeria"));
              System.out.println(countries); // [Japan, Algeria, Switzerland, Germany, India]
              
              countries.retainAll(List.of("Italy", "Japan", "India", "Germany"));
              System.out.println(countries); // [Japan, Germany, India]
              
              countries.removeAll(List.of("Japan", "Germany", "USA"));
              System.out.println(countries); // [India]
              ~~~
              

            - 在执行 `addAll` 之后，set `countries` 不包含 duplicate countries。`retainAll` 和 `removeAll` operations 只影响那些在传入的 sets 中指定的 elements。对这些 methods 也可以使用任何实现 `Collection` interface 的 class（例如 `ArrayList`）。

            - 在 math 和其他 programming languages 中，所演示的 set operations 被称为 **union**（`addAll`）、**intersection**（`retainAll`）和 **difference**（`removeAll`）。

            - 还有一个 method 允许我们检查一个 set 是否是另一个 set 的 subset（即 contained in）。

            - 
              ~~~
              Set<String> countries = new HashSet<>(List.of("India", "Japan", "Algeria"));
              
              System.out.println(countries.containsAll(Set.of())); // true
              System.out.println(countries.containsAll(Set.of("India", "Japan")));   // true
              System.out.println(countries.containsAll(Set.of("India", "Germany"))); // false
              System.out.println(countries.containsAll(Set.of("Algeria", "India", "Japan"))); // true
              ~~~
              

            - 如你所见，即使对于一个 empty set 和一个与初始 set 完全相等的 set，这个 method 也返回 `true`。

          - Set equality

            - 最后但同样重要的是 sets 如何被比较。两个 sets 在包含相同 elements 时是 equal 的。Equality 不取决于 sets 本身的 types。

            - 
              ~~~
              Objects.equals(Set.of(1, 2, 3), Set.of(1, 3));    // false
              Objects.equals(Set.of(1, 2, 3), Set.of(1, 2, 3)); // true
              Objects.equals(Set.of(1, 2, 3), Set.of(1, 3, 2)); // true
              
              Set<Integer> numbers = new HashSet<>();
              
              numbers.add(1);
              numbers.add(2);
              numbers.add(3);
              
              Objects.equals(numbers, Set.of(1, 2, 3)); // true
              ~~~
              

            - 我们假设给定的 examples 不需要任何 comments。

          - Summary

            - 我们完成了对 `Set` interface 以及所有 sets 的 common features 的考察。记住，有 immutable 和 mutable sets。它们既可以是无序的也可以是有序的，并且从不包含 duplicates。`HashSet` 通过有效地 storing elements 对某些 operations 进行了高度优化，但它不保证它们的 order。`TreeSet` 基于 elements 的 value 保证它们的 order，但 operations 的 time cost 更高。`LinkedHashSet` 保持 elements 被插入时的 order，并且需要更多 memory 来 storing。每种 set 类型最适合于特定的目的。我们希望你对如何有效地使用它们有了基本的理解。

            - 在 Hyperskill Blog 上的 [A Hands-on Guide to Building Your First Decentralized Application](https://hyperskill.org/blog/post/a-hands-on-guide-to-building-your-first-decentralized-application) 中阅读更多关于此主题的内容。
