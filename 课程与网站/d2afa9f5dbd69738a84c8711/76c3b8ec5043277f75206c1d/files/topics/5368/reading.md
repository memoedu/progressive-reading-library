# The SequencedCollection interface

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### Sequenced collections

###### The SequencedCollection interface

            - `SequencedCollection<E>` interface 用将 elements 视为具有两个 accessible ends 的 ordered sequence 的能力来 extends `Collection<E>`。它并非只关注 containment（正如 standard collections 所做的那样），而是引入了一种一致的方式来处理 collection 的 front 和 back。

            - 它将 collection 的 general-purpose nature 与通常与 `List` 或 `Deque` 相关联的 bidirectional capabilities 结合起来。通过一组小而一致的 methods，它允许你从任一端 access、insert 和 remove elements，以及在不复制的情况下获得同一数据的 reversed view。

            - 这种 abstraction 使得能够编写在不同 collection types 之间统一运作、同时保留其自然 encounter order semantics 的 algorithms。

            - SequencedCollection interface

              - `SequencedCollection<E>` extends 标准的 `Collection<E>` interface。它是 sequenced collections 的 root interface，并由 `List` 和 `Deque` 直接 extends。

              - 以下是这个 interface 的样子：

              - 
                ~~~
                interface SequencedCollection<E> extends Collection<E> {
                    // Returns a reverse-ordered view of this collection
                    SequencedCollection<E> reversed();
                
                    // Methods promoted from Deque
                    void addFirst(E e);
                    void addLast(E e);
                    E getFirst();
                    E getLast();
                    E removeFirst();
                    E removeLast();
                }
                ~~~
                

              - 注意，除了 `reversed()` 之外，这些 methods 几乎全部都是从 `Deque` interface 中 promoted 而来的。它们还获得了 default implementations。这意味着像 `ArrayList` 和 `LinkedList` 这样的现有 classes 自动 inherited 了这些 capabilities，而无需完全重写。

            - 关键 API methods

              - 这个 interface 引入了若干用于 double-ended access 的 methods。下面详细分解它们的工作方式。

                - `addFirst(E e)`：这个 method 在 collection 的 front 处 inserts 一个新 element：

              - 
                ~~~
                SequencedCollection<String> items = new LinkedHashSet<>();
                items.add("B");
                items.add("C");
                
                items.addFirst("A");
                
                // Output: [A, B, C]
                System.out.println(items);
                ~~~
                

              - **Implementation requirements\:** 默认情况下，这个 method 会 throws 一个 `UnsupportedOperationException`。自动确定 elements 位置的 implementations（例如基于 natural order 的 `TreeSet`）无法支持这一点。然而，允许 positional insertion 的 collections，例如 `ArrayList`、`LinkedList` 和 `LinkedHashSet`，会 override 这个 method 以支持它。

                - `addLast(E e)`：这个 method 在 collection 的 end 处 inserts 一个新 element：

              - 
                ~~~
                SequencedCollection<String> items = new LinkedHashSet<>();
                items.addFirst("A");
                items.addLast("Z");
                
                // Output: [A, Z]
                System.out.println(items);
                ~~~
                

              - **Implementation requirements\:** 正如 `addFirst()` 一样，除非特定 class 显式支持 positional insertion，否则 default implementation 会 throws 一个 `UnsupportedOperationException`。

                - `getFirst()`：这个 method 按照 encounter order returns collection 中的第一个 element：

              - 
                ~~~
                SequencedCollection<String> tasks = new ArrayList<>();
                tasks.add("Design");
                tasks.add("Code");
                
                // Output: First task: Design
                System.out.println("First task: " + tasks.getFirst());
                ~~~
                

              - **Implementation requirements\:** default implementation 从 collection 中获取一个 iterator，并 returns 它产生的第一个 element。如果 collection 为空，它会 throws 一个 `NoSuchElementException`。

              - **Returns\:** collection 中的第一个 element。

                - `getLast()`：这个 method returns collection 中的最后一个 element：

              - 
                ~~~
                SequencedCollection<String> tasks = new ArrayList<>();
                tasks.add("Design");
                tasks.add("Code");
                
                // Output: Last task: Code
                System.out.println("Last task: " + tasks.getLast());
                ~~~
                

              - **Implementation requirements\:** default implementation 从 collection 的 reversed view 中获取一个 iterator，并 returns 它找到的第一个 element。如果 collection 为空，它会 throws 一个 `NoSuchElementException`。

              - **Returns\:** collection 中的最后一个 element。

                - `removeFirst()`：这个 method removes 并 returns collection 中的第一个 element。与只检查 element 的 `getFirst()` 不同，这个 method 会修改 collection：

              - 
                ~~~
                SequencedCollection<String> queue = new LinkedList<>();
                queue.add("Task 1");
                queue.add("Task 2");
                
                String removed = queue.removeFirst();
                
                // Output: Removed: Task 1
                System.out.println("Removed: " + removed);
                
                // Output: Remaining: [Task 2]
                System.out.println("Remaining: " + queue);
                ~~~
                

              - **Implementation requirements\:** 这个 default implementation 会 retrieves 一个 iterator，调用它的 `next()` method 来 get 第一个 element，使用这个 iterator 的 `remove()` method 将其 removes，并 returns 这个 element。如果这个 collection 是 empty，它会 throws 一个 `NoSuchElementException`。

              - **Returns\:** 被 removed 的第一个 element。

                - `removeLast()`: 这个 method removes 并 returns 这个 collection 中的最后一个 element：

              - 
                ~~~
                SequencedCollection<String> queue = new LinkedList<>();
                queue.add("Task 1");
                queue.add("Task 2");
                
                String removed = queue.removeLast();
                
                // Output: Removed: Task 2
                System.out.println("Removed: " + removed);
                
                // Output: Remaining: [Task 1]
                System.out.println("Remaining: " + queue);
                ~~~
                

              - **Implementation requirements\:** 这个 default implementation 从 `reversed()` view 中 retrieves 一个 iterator，removes 它 yields 的第一个 element，并 returns 它。如果这个 collection 是 empty，它会 throws 一个 `NoSuchElementException`。

              - **Returns\:** 被 removed 的最后一个 element。

                - `Collections.unmodifiableSequencedCollection(SequencedCollection<E> c)`: 这个 utility method returns 一个特定 `SequencedCollection` 的 unmodifiable view：

              - 
                ~~~
                SequencedCollection<String> items = new ArrayList<>();
                items.addLast("A");
                items.addLast("B");
                
                SequencedCollection<String> readOnlyItems = Collections.unmodifiableSequencedCollection(items);
                
                // Reading works perfectly
                // Output: A
                System.out.println(readOnlyItems.getFirst());
                
                // This will throw an UnsupportedOperationException
                readOnlyItems.addFirst("C");
                ~~~
                

              - **Implementation requirements\:** 它把提供的 collection 包装在一个 view 中，该 view blocks 任何 structural modifications。如果你调用像 `addFirst()`、`removeLast()` 或 `clear()` 这样的 mutating methods，程序会 throws 一个 `UnsupportedOperationException`。

              - **Returns\:** 一个 read-only sequenced collection view。

            - 这个 reversed() view

              - 这个 interface 最有用的 features 之一是 `reversed()` method。在这个 method 出现之前，向后 iterating 一个 collection 很不方便。它通常需要传统的 `for` loops，配合递减的 indexes 或特殊的 iterators。

              - 这个 `reversed()` method 通过 returns 原始 collection 的一个 reverse-ordered view 来解决这个问题。

              - 注意它并不会 creates 一个新的 collection，也不会 copies 数据。它只是 provides 一个 window，从后向前 looks at 现有的 elements。由于它是一个 view，对原始 collection 所做的任何 modifications 都会立即 reflects 在 reversed view 中，反之亦然。

              - 
                ~~~
                import java.util.ArrayList;
                import java.util.SequencedCollection;
                
                public class ReversedViewDemo {
                    public static void main(String[] args) {
                        SequencedCollection<Integer> numbers = new ArrayList<>();
                        numbers.add(1);
                        numbers.add(2);
                        numbers.add(3);
                
                        SequencedCollection<Integer> reversedNumbers = numbers.reversed();
                
                        System.out.println("Original: " + numbers);         // Output: [1, 2, 3]
                        System.out.println("Reversed: " + reversedNumbers); // Output: [3, 2, 1]
                
                        // Modifying the original collection
                        numbers.add(4);
                        
                        System.out.println("Original after adding 4: " + numbers);         // Output: [1, 2, 3, 4]
                        System.out.println("Reversed after adding 4: " + reversedNumbers); // Output: [4, 3, 2, 1]
                
                        // Modifying the reversed view
                        reversedNumbers.removeFirst(); // Removes "4" (the first element in the reversed view)
                        
                        System.out.println("Original after removing from view: " + numbers); // Output: [1, 2, 3]
                    }
                }
                ~~~
                

              - 如你所见，`reversedNumbers.removeFirst()` 实际上对底层的原始 collection performs 一个类似于 `removeLast()` 的 operation。

            - Performance characteristics

              - 虽然 `SequencedCollection` 让你的代码更简洁、更统一，但这个 interface 并不会 changes 底层 data structure 的 performance characteristics。你仍然需要仔细选择你的 implementations。

              - 在实践中，大多数标准 JDK implementations 对第一个和最后一个 element 都 provides $O(1)$ constant-time access，但这并不是这个 interface 本身所 guarantees 的。Performance 最终取决于具体的 implementation：

                - `ArrayList`: 一个 `ArrayList` 由内存中一块 contiguous array 作为 backed。用 `addLast()` 或 `removeLast()` 在末尾 adding 或 removing elements 通常非常快。这些是 $O(1)$ operations。然而，调用 `addFirst()` 或 `removeFirst()` 会迫使 JVM 将 array 中后续的每一个 element 都 shifts 一个位置。这使得 front-end operations 很慢，导致 $O(n)$ time complexity。对 `ArrayList` 使用 front operations 要谨慎。

                - `LinkedHashSet`: 这个 structure 使用一个 hash table，并配合一条贯穿其 entries 的 doubly-linked list。由于这条 linked list，在 front 或 back 处 accessing、adding 或 removing elements 都是快速的 $O(1)$ operation。

                - `LinkedList` 或 `ArrayDeque`: 这些 structures 是专门为在两端进行高效 modifications 而设计的。对 `Deque` 或 `LinkedList` 调用 `addFirst()` 或 `removeFirst()` 仍然是快速的 $O(1)$ operation。

              - 在实践中，由于 `LinkedList` 的内存使用特性，`ArrayDeque` 在大多数场景下 delivers 更好的 performance。它应当是默认选择，只有在除了 deque operations 之外还特别需要与 `List` interface 打交道时，才考虑 `LinkedList`。

            - 结论

              - 这个 `SequencedCollection<E>` interface 在 JDK 21 中引入，为 Java 中的 ordered collections 带来了 clarity 和 consistency。

              - 下面是它的 key characteristics 的概述：

                - **Uniform end-access\:** 它提供了标准方法来 add、retrieve 和 remove collection 两端的 elements。

                - **Backward iteration\:** `reversed()` method 提供了 collection 的一个 live、reverse-ordered view。这使得 backward iteration 就像标准的 `for-each` loop 一样简单。

                - **Seamless integration\:** 它自然地融入现有的 Java hierarchy，这意味着 `List` 和 `Deque` 自动 implement 它。

                - **Performance depends on implementation\:** 这个 interface 提供了这些 methods，但 underlying class 决定了这些 operations 是快还是慢。

                - **Exception handling\:** 当从空的 collection 中 retrieve 时，它 throws `NoSuchElementException`；当 modify 一个 unmodifiable collection 时，它 throws `UnsupportedOperationException`。

              - 通过面向 `SequencedCollection` interface 编程，你可以写出富有表现力、order-aware 的代码，轻松适应不同的 collection implementations。
