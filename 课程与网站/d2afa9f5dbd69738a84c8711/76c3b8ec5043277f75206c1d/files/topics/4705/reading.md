# Introduction to Sequenced Collections

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### Sequenced collections

###### Introduction to Sequenced Collections

            - Java 的 Collections Framework 长期以来为分组和管理数据提供了强大的 abstractions。然而，在 JDK 21 之前，并没有单一的 interface 来统一表示所有 ordered collections。`List`、`Deque` 和 `LinkedHashSet` 各自提供了用于 front- 和 back-end operations 的机制。尽管如此，缺乏统一的 interface 使得编写能够无缝地在所有 ordered collection types 上运行的 generic algorithms 变得困难。例如，`List` 使用 `get(0)` 来 retrieve 第一个 element，`Deque` 使用 `getFirst()`，而 `LinkedHashSet` 没有直接的方法来 access 第一个或最后一个 element。这种不一致使得编写可复用、order-aware 的代码变得繁琐，而这些代码本可以通用地适用于任何 ordered collection。

            - [JEP 431](https://openjdk.org/jeps/431) 引入了 Sequenced Collections，通过为 ordered collections 提供清晰的 contract 以及用于 bidirectional access 的专用方法来解决这些不一致。这些 interfaces 被 retrofitted 到现有的 hierarchy 中。因此，像 `LinkedList`、`ArrayDeque`、`LinkedHashSet` 和 `LinkedHashMap ` 这样的流行 classes 无需任何代码更改就自动获得了新的 sequencing capabilities。

            - 关键概念与特性

              - sequenced collection 是任何保证 encounter order 的 collection，意味着每个 element 都有已定义的 predecessor 和 successor（两端除外）。引入了三个新的 interfaces 来标准化 lists、sets 和 maps 上的 ordered behavior。借助这些，开发者受益于一致的 access patterns、改进的 API cohesion 以及更好的 reusability。借助这些新的 interfaces，你可以：

                - 保证任何 ordered collection 中清晰的第一个和最后一个 element。

                - 调用一致的方法来在两端 add、access 或 remove elements。

                - 使用保留 insertion order 的 lists，尽管它们以前缺乏高效的方法来修改两端。

                - 使用支持 front 和 end operations 的 deques，即使它们主要设计用于 queue-like behavior。

                - 更可预测地处理 sets：虽然 `HashSet` 不保留 order，但 `LinkedHashSet` 保留，只是现在有了像 `SequencedSet` 这样的标准化 interface 来一致地强制该 order。

            - Sequenced collection

              - `SequencedCollection<E>` 扩展了 `Collection<E>`，并添加了一组标准化的方法，用于 access 和 manipulate collection 开头和末尾的 elements。这些包括 `addFirst()`、`addLast()`、`getFirst()`、`getLast()`、`removeFirst()`、`removeLast()` 和 `reversed()`。这为处理任何维护已定义 encounters order 的 collection 提供了统一的 mechanism。以下 UML diagram 展示了 `SequencedCollection<E>` interface 的结构和方法。

              - ![](../../media/450301335185be151a901ec26b3ff99cf50683cba74065e4b1263b044cb98ce3.png)

            - Sequenced set

              - `SequencedSet<E>` 同时扩展了 `Set<E>` 和 `SequencedCollection<E>`。它保留了典型 set 的 uniqueness constraints，同时也保留了 insertion order。一个关键的增强是对 `reversed()` 方法的 covariant override，这确保 reversed view 也是一个 `SequencedSet<E>` collection 而不是 generic collection。这允许开发人员在使用 ordered sets 时同时保持 type safety 和 ordering semantics。下图说明了 `SequencedSet<E>` interface 中定义的方法。

              - ![](../../media/e14204f66b0d7ccbd42a723afdb472ff926fdd08e3806b4e17c7a00a6c4c5ae1.png)

            - Sequenced map

              - `SequencedMap<K, V>` 通过为 map 的 keys、values 和 entry sets 提供 ordered views 来扩展 `Map<K, V>`。这意味着你现在可以将 Map 不仅视为 key-value store，还可以视为具有可预测且可操纵 order 的 sequence。借助 `SequencedMap`，像从任一端 insert 或 remove entries，或按 reverse order iterate 这样的 operations 得到原生支持，使其非常适合 time-stamped logs、ordered caches 或 queue-backed maps 等用例。以下 UML diagram 展示了 `SequencedMap<K, V>` interface 提供的方法。

              - ![](../../media/b0984922194652217d0a3f1cee558feea9b59bb49e02f04cbf867d42cace924f.png)

            - Retrofitting

              - 这些新添加的 interfaces 自然地融入现有的 Java Collection hierarchy，扩展了熟悉 types 的 capabilities 而不改变其核心结构。下图说明了更新后的 hierarchy。

              - ![](../../media/c54d4019f5ebbaf669cc0d3abacf805241e0bb1d7c524df4cbaa3174a2b09df4.png)

              - 这些 interfaces 被无缝集成到现有的 collection types 中，使广泛使用的 classes 无需结构更改即可支持 sequencing behavior。具体来说：

                - `List` interface 现在直接扩展了 `SequencedCollection`，使所有 list implementations 与新的 sequencing contract 保持一致。

                - `Deque` interface 也扩展了 `SequencedCollection`，使 double-ended queues 成为 sequenced family 的一部分。

                - `LinkedHashSet`，它 preserves insertion order，现在 implements `SequencedSet`，赋予它 standardized access 到 first 和 last elements。

                - `SortedSet` 已被更新为 extend `SequencedSet`，确保所有 sorted set implementations 除了它们的 ordering 之外还 gain sequencing behavior。

                - `LinkedHashMap`，以在 entries 之间 maintaining insertion order 而闻名，现在 implements `SequencedMap`，使它能够 support sequencing operations。

                - `SortedMap` 同样被修改为 extend `SequencedMap`，将 sequencing capabilities 与 key-based sorting 一起整合。

              - 这些增强确保 sequencing 的好处，如 consistent end-based operations 和 predictable iteration，在 Java 中所有主要 ordered collection types 上普遍可用。

            - 为什么 sequenced interfaces 重要

              - Sequenced collections 在 Java Collections Framework 内提供若干实用和架构上的好处。通过为所有 ordered collections 带来一致的行为和操作，它们简化编程并提升代码清晰度。以下是 sequenced collections 具有重要作用的一些原因：

                - Sequenced interfaces 统一了我们与 ordered collections 交互的方式。开发者不再依赖像 `List` 和 `Deque` 这样的多个 interfaces——每个都有自己的 method set——而是现在拥有一个单一的、standardized contract，用于处理任何 ordered collection。这降低了认知负担，并简化了需要泛化地操作不同 ordered types 的代码。

                - 所有 sequencing methods，例如 `addFirst()`、`getLast()` 和 `reversed()`，都作为 default methods 提供在 interfaces 中。这意味着像 `LinkedList`、`ArrayDeque` 和 `LinkedHashSet` 这样的 classes 自动 inherit 并 support 这些特性，而无需对其源代码做任何更改，从而促进 backward compatibility 和更平滑的过渡。

                - Sequenced collections 提供一个内置的 `reversed()` method，它返回该 collection 以相反顺序的 view。这使得从 end 到 start 进行 iterate 变得轻而易举，无需手动 reversing 该 collection 或使用额外的 data structures。这种 traversal 在许多需要 backtracking 或 reverse processing 的 algorithms 中至关重要。

                - JEP 431 的优势之一在于其 retrofit-friendly approach。这些新 interfaces 经过精心设计以融入现有的 type hierarchy，这意味着开发者可以在对 legacy code 造成最小干扰的情况下利用这些新特性。你可以立即在已经在使用的 classes 上开始使用 sequenced methods，同时保持与代码库先前版本的完全兼容性。

            - 核心 sequencing methods

              - JEP 431 不是去学习跨 types 的不同 method names，而是给每个 sequenced interface 在两端相同的 operations 集合。这些以 default methods 形式提供，因此你的代码可以在任何 implementing class 上 call 它们。

              - $$\begin{array}{|l|l|}\hline
                \text{Operation} & \text{Purpose} \\ \hline
                \text{\texttt{addFirst(E e)}} & \text{在 collection 的 start 处 Insert 一个 element} \\ \hline
                \text{\texttt{addLast(E e)}} & \text{在 collection 的 end 处 Insert 一个 element} \\ \hline
                \text{\texttt{getFirst()}} & \text{Retrieve（但不 remove）first element} \\ \hline
                \text{\texttt{getLast()}} & \text{Retrieve（但不 remove）last element} \\ \hline
                \text{\texttt{removeFirst()}} & \text{Remove 并 return first element} \\ \hline
                \text{\texttt{removeLast()}} & \text{Remove 并 return 最后一个 element} \\ \hline
                \text{\texttt{reversed()}} & \text{Return 同一个 collection 的 reverse 视图} \\ \hline
                \end{array}$$

              - **Note\:** 这些 methods 在所有 sequenced types 上都可用，包括 lists、deques 和 sets（在适用的情况下）。

            - 用于 sequenced types 的 Collections utility methods

              - 为了配合 JEP 431 引入的新 interfaces，`java.util.Collections` class 已被扩展，加入了新的 utility methods。当你想要共享一个 collection 同时确保其 contents 保持 unmodifiable，但仍保留 sequenced interfaces 所保证的 encounter order 时，这些新增内容很重要。

              - 在较早版本的 Java 中，创建 unmodifiable collections 通常涉及 `Collections.unmodifiableList()` 或 `Collections.unmodifiableSet()` 之类的方法。这些方法虽然有用，但除非应用于恰好维护 insertion order 的类型（例如 `LinkedHashSet`），否则并不提供 sequencing guarantees。JDK 21 中的新 methods 确保 immutability 和 sequence order 都被明确地尊重并强制执行。

              - 以下新 methods 可用：

                - `Collections.unmodifiableSequencedCollection(SequencedCollection<E>):` 包装任意 `SequencedCollection` 以创建 read-only 版本，同时保持 first/last ordering。

                - `Collections.unmodifiableSequencedSet(SequencedSet<E>):` 对 ordered sets 应用同样的 immutability，保留 set semantics 和 encounter order。

                - `Collections.unmodifiableSequencedMap(SequencedMap<K, V>):` 返回一个 map view，其中 keys、values 和 entries 保持其 insertion order，且不允许任何修改。

              - 当从 APIs 返回消费者不得更改的 data structures 时，这些 methods 特别有用。例如，一个 ordered set of configuration keys 或一个 time-ordered map of events 可以以 unmodifiable form 暴露，从而确保 safety 和 predictability。

              - **Note\:** 这些 unmodifiable wrappers 在任何尝试修改返回视图的操作（例如 adding 或 removing elements）时都会 throw UnsupportedOperationException。

            - 处理 sequenced collections 中的 exceptions

              - 与 Java 中的许多 collection operations 一样，某些 edge cases 可能导致 runtime exceptions。理解这些 exceptions 何时可能出现，有助于确保你的代码既安全又可预测。在使用 sequenced collections 时，了解潜在的 exceptions 很重要：

                - `UnsupportedOperationException:` 当尝试修改使用 `Collections.unmodifiableSequencedCollection()` 之类方法创建的 unmodifiable sequenced collection 时，会 throw 此异常。对这些 wrappers 调用诸如 `addFirst()`、`addLast()`、`putFirst()` 或 `putLast()` 等 modifying methods 都会导致此 exception，因为底层结构明确是 read-only 的。这同样适用于 sorted collections，因为它们使用 natural ordering 或 comparator 来确定 element order，允许在特定位置 insertion 会违反其 ordering。

                - `NoSuchElementException:` 当尝试从空的 sequenced collection 中访问 elements（例如 `getFirst()` 或 `removeLast()`）时，会 throw 此异常。在执行此类操作之前，务必确保该 collection 不为空。

            - Conclusion

              - Sequenced interfaces 为在 Java 中处理 ordered collections 带来了清晰性和一致性。引入 `SequencedCollection`、`SequencedSet` 和 `SequencedMap`JEP 431 提供了处理 encounter-ordered collections 的统一方法，帮助开发者更直观、更灵活地处理 ordered collections。通过对现有 classes 的最小改动以及新增有用的 utility methods，这些更新通过减少 boilerplate code 并实现跨 collection types 的一致行为来简化开发。retrofit strategy 确保与现有 APIs 和 legacy systems 的平滑集成，使 adoption 既容易又有益。
