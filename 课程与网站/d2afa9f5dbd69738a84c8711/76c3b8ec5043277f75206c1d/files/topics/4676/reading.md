# LinkedList

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### LinkedList

            - 当你需要一个允许频繁 insertions 和 deletions 而无需在 memory 中 shifting elements 的 flexible collection 时，linked list 是一个很好的选择。与 arrays 不同，linked list 将 data 存储在彼此 linked 的 nodes 中，从而为 dynamic changes 提供高效的 memory usage。当你不知道需要管理多少 elements，或者当你频繁地从 collection 的开头或结尾 add/remove data 时，这尤其有帮助。

            - 你可以把 linked list 看作一条 elements（nodes）的链，其中每个 node 都连接到它的 previous 和 next neighbor。所有 elements 并不是顺序地存储在 memory 中，但它们在逻辑上是连接的。在 Java 中，linked list class 被实现为 *doubly linked list*，并且属于 `java.util` package。它也是 Java Collections Framework 的一部分。

            - linked list 中的所有 elements 都是具有三个 fields 的 objects：element 本身、previous 和 next node。linked list 的 size 可以根据需要动态地 grow 或 shrink，这使得在涉及频繁 additions 或 removals 的场景中它比 arrays 更灵活。

            - Characteristics

              - 在 Java 中，linked list 具有以下重要的 characteristics：

                - 它 implements List、Deque 和 Queue interfaces，允许它被用作 list、stack 或 queue。

                - 它 maintains elements 被 inserted 的顺序，确保可预测的 iteration。这意味着当你 iterate 一个 linked list 时，你会按照它们被添加的相同 sequence 遇到这些 elements。

                - 它允许 duplicate elements，意味着同一个 value 可以出现多次。

                - 它支持 null values，因此 `null` 可以像任何其他有效 data type 一样被存储为有效的 element。

                - 它不是 thread-safe 的；它并非被设计为可由多个 threads 同时访问和修改而不导致 data corruption 或意外行为。

                - 要在 multi-threaded contexts 中使用 linked list，需要 synchronisation（例如通过 `Collections.synchronizedList()`）：

              - 
                ~~~
                  List<String> synchronizedList = Collections.synchronizedList(new LinkedList<>());
                ~~~
                

                - 它的 elements 并不是连续地存储在 memory 中；相反，每个 element 都包含在一个通过 links 连接的单独 node 中。

                - Non-contiguous memory allocation 意味着每个 element 占据单独的 blocks 而不是一个单一的 sequence，允许 nodes 驻留在 RAM 中的任何位置，而无需一个大的 free block。

                - 每个 node 都维护对 next 和 previous nodes 的 references，支持 bidirectional traversal 以及两端的高效 insertions/removals。

                - 它没有针对 index-based access 进行优化，因为按 index 访问一个 element 需要从 head 或 tail 进行 linear traversal。

            - Node structure

              - 在内部，linked list 由称为 nodes 的小 objects 组成，每个 node 持有一份 data（称为 item）和两个 references：一个指向 next node，一个指向 list 中的 previous node。这些 nodes 使用 `LinkedList` class 内部的 private static inner class 定义。下图展示了一个 doubly linked list，其中每个 node 存储 data 以及对 next 和 previous nodes 的 reference，允许 bidirectional traversal。

              - ![](../../media/b999f8930d17e7bc66de40a656586cb6e14401631103b9f761a7a49de20fac37.png)

              - 其结构看起来像这样：

              - 
                ~~~
                private static class Node<E> {
                    E item;
                    Node<E> next;
                    Node<E> prev;
                }
                ~~~
                

              - 这里，`E item` 是存储在 node 中的实际 value。它可以是任何 object 或 data type，取决于为你的 list 指定的 type。`Node<E> next` 指代当前 node 之后的 node，`Node<E> prev` 指代当前 node 之前的 node。这种设置使它成为 doubly linked list，这意味着你可以沿两个方向遍历 list——从第一个 node 到最后一个（forward），以及从最后一个到第一个（backwards）。

            - Declaring a LinkedList

              - 在 Java 中，`LinkedList` 是一个 generic class，这意味着你使用 angle brackets（`<>`）来指定它将存储的 elements 的 type。这确保了 type safety，只允许指定 type 的 elements。下面是一个声明 integers 的 linked list 的简单示例：

              - 
                ~~~
                LinkedList<Integer> numbers = new LinkedList<>();
                ~~~
                

            - 从现有 collection 创建 LinkedList

              - 除了创建空的 linked list，你还可以通过将任何实现了 `Collection<E>` interface 的 collection 传递给 `LinkedList` constructor，用其中的 elements 来 initialise 一个 linked list。当你已经有数据存储在 `ArrayList`、来自 `List.of()` 的 fixed-size list 或任何其他 type 中时，这种方法尤其有用。新创建的 LinkedList 将自动按 insertion order 包含所提供 collection 中的所有 elements。

              - 
                ~~~
                import java.util.LinkedList;
                import java.util.ArrayList;
                import java.util.List;
                
                public class Main {
                    public static void main(String[] args) {
                        // Example 1: Copying from an ArrayList
                        ArrayList<String> arrayList = new ArrayList<>(List.of("X", "Y", "Z"));
                        LinkedList<String> linkedFromArray = new LinkedList<>(arrayList);
                        System.out.print(linkedFromArray);  // Output: [X, Y, Z]
                
                        // Example 2: Using List.of() directly
                        LinkedList<String> linkedFromListOf = new LinkedList<>(List.of("A", "B", "C"));
                        System.out.print(linkedFromListOf);  // Output: [A, B, C]
                    }
                }
                ~~~
                

              - 这种技术让你能够在 collection types 之间无缝转换，或在单一步骤中用已知 values bootstrap 一个 linked list，从而避免多次 `add()` calls。

            - Operations

              - `LinkedList` 支持多种 core operations——adding、accessing、modifying、removing 和 searching elements。以下是每个类别中最常见的 methods。

            - 向 LinkedList 添加 elements

              - 我们可以使用 `LinkedList` class 提供的多个 methods 将 elements insert 到 list 中：

                - `add(E element)`：将 element 添加到 list 的末尾。

                - `addFirst(E element)`：将 element 添加到 list 的开头。

                - `addLast(E element)`：将 element 添加到末尾（与 add() 相同）。

                - `add(int index, E element)`：将 element insert 到 list 中的指定 position。

              - 下面是一个使用我们之前声明的 `names` linked list 的示例：

              - 
                ~~~
                import java.util.LinkedList;
                
                public class Main {
                    public static void main(String[] args) {
                        LinkedList<String> names = new LinkedList<>();
                        names.add("Alice");  // [Alice]
                        names.addFirst("Bob");  // [Bob, Alice]
                        names.addLast("Charlie");  // [Bob, Alice, Charlie]
                        names.add(1, "David");  // [Bob, David, Alice, Charlie]
                        System.out.print("After adds: " + names);
                    }
                }
                ~~~
                

              - 每个 method 都会根据新 element 被 insert 的位置改变 list 中 elements 的 position。

            - 访问 LinkedList 中的 elements

              - 与向 list 添加 elements 类似，我们可以使用多个 methods 来获取 elements。

                - `get(int index)`：返回指定 index 处的 element。

                - `getFirst()`：检索 list 中的第一个 element。

                - `getLast()`：检索 list 中的最后一个 element。

              - 下面是一个使用 `names` linked list 的示例（假设我们的 list 包含之前添加的 names）：

              - 
                ~~~
                import java.util.LinkedList;
                
                public class Main {
                    public static void main(String[] args) {
                        LinkedList<String> names = new LinkedList<>();
                        names.add("Bob");
                        names.add("David");
                        names.add("Alice");
                        names.add("Charlie");
                        System.out.print(names.get(2));  // Alice
                        System.out.print(names.getFirst());  // Bob
                        System.out.print(names.getLast());  // Charlie
                    }
                }
                ~~~
                

            - 在 LinkedList 中修改 elements

              - 要修改 linked list 中的一个 element，我们可以使用 `set(int index, E element)`。它用一个新的 value 替换指定 index 处的 element。下面是一个使用 `names` linked list 的示例：

              - 
                ~~~
                import java.util.LinkedList;
                
                public class Main {
                    public static void main(String[] args) {
                        LinkedList<String> names = new LinkedList<>();
                        names.add("Bob");
                        names.add("David");
                        names.add("Alice");
                        names.add("Charlie");
                        names.set(1, "Max");
                        System.out.print(names);  // [Bob, Max, Alice, Charlie]
                    }
                }
                ~~~
                

              - 当你使用 `names.set(1, "Max");` 时，它用 `"Max"` 替换 index 1 处的 element。

            - 在 LinkedList 中移除 elements

              - 以下是我们可用来从 linked list 中 remove 一个 element 的几个 methods：

                - `remove()`：Removes 这个 list 的第一个 element。

                - `removeFirst()`：Removes 并 returns 第一个 element。

                - `removeLast()`：Removes 并 returns 最后一个 element。

              - 下面是一个 remove methods 实际运用的示例：

              - 
                ~~~
                import java.util.LinkedList;
                
                public class Main {
                    public static void main(String[] args) {
                        LinkedList<String> names = new LinkedList<>();
                        names.add("Bob");
                        names.add("Max");
                        names.add("Alice");
                        names.add("Charlie");
                        names.remove();  // removes first
                        names.removeLast();  // removes last
                        System.out.print(names);  // [Max, Alice]
                    }
                }
                ~~~
                

            - 在 LinkedList 中搜索 elements

              - 要 search elements，请使用：

                - `contains(Object o)`：使用 `equals(o)` checks 每个 node 的 item，并在找到匹配时立即 returns `true`，如果扫描完整个 list 仍未找到匹配则 returns `false`。

                - `indexOf(Object o)`：checks 每个 node 的 item，通过 `equals(o)` 将每个 node 的 `item` 与 `o` 进行比较。Returns 第一个匹配 element 的 zero-based index，如果不存在则 returns `-1`。

              - 
                ~~~
                import java.util.LinkedList;
                
                public class Main {
                    public static void main(String[] args) {
                        LinkedList<String> names = new LinkedList<>();
                        names.add("Alice");
                        names.add("Bob");
                        names.add("Charlie");
                
                        System.out.print(names.contains("Bob"));  // true
                        System.out.print(names.contains("David"));  // false
                
                        System.out.print(names.indexOf("Alice"));  // 0
                        System.out.print(names.indexOf("David"));  // -1
                    }
                }
                ~~~
                

            - 在 LinkedList 中遍历

              - 你可以使用简单的 loops、enhanced for-loops，或更强大的工具如 `Iterator` 和 `ListIterator` 来 traverse 一个 `LinkedList`。Forward traversal 通常使用 `Iterator` 完成，它允许从第一个 element 移动到最后一个。在下面的示例中，我们创建一个新的 list，并使用一个 Iterator 遍历它的 elements。

              - 
                ~~~
                import java.util.LinkedList;
                import java.util.Iterator;
                
                public class Main {
                    public static void main(String[] args) {
                        LinkedList<String> list = new LinkedList<>();
                        list.add("One");
                        list.add("Two");
                        list.add("Three");
                
                        Iterator<String> it = list.iterator();
                        while (it.hasNext()) {
                            // Output: One Two Three
                            System.out.print(it.next() + " ");
                        }
                    }
                }
                ~~~
                

              - 类似地，forward 和 backwards traversal 可以使用 `ListIterator` 完成，它支持双向移动。使用上一个示例中声明的 list：

              - 
                ~~~
                import java.util.LinkedList;
                import java.util.ListIterator;
                
                public class Main {
                    public static void main(String[] args) {
                        LinkedList<String> list = new LinkedList<>();
                        // Add elements to the list
                        list.add("One");
                        list.add("Two");
                        list.add("Three");
                
                        // Create a ListIterator
                        ListIterator<String> it = list.listIterator();
                
                        // Forward traversal
                        System.out.println("Forward traversal:");
                        while (it.hasNext()) {
                            System.out.print(it.next());
                        }
                
                        // Backward traversal
                        System.out.println("Backward traversal:");
                        while (it.hasPrevious()) {
                            System.out.print(it.previous());
                        }
                    }
                }
                ~~~
                

            - 实用总结

              - 既然我们已经介绍了各个 linked list operations，下面是一个完整的示例，演示如何在一个小型 task manager app 中一起使用它们：

              - 
                ~~~
                import java.util.LinkedList;
                
                public class LinkedListDemo {
                    public static void main(String[] args) {
                        // Create a LinkedList of Strings
                        LinkedList<String> tasks = new LinkedList<>();
                
                        // Check if the list is empty initially
                        if (tasks.isEmpty()) {
                            System.out.println("Task list is empty.\n");
                        }
                
                        // Add elements to the LinkedList
                        tasks.add("Buy groceries");
                        tasks.add("Pay bills");
                        tasks.addFirst("Check email");  // Add to the beginning
                        tasks.addLast("Read book");  // Add to the end
                
                        // Print all tasks
                        System.out.println("Task List:");
                        for (String task : tasks) {
                            System.out.println("- " + task);
                        }
                
                        // Access first and last elements
                        System.out.println("\nFirst task: " + tasks.getFirst());
                        System.out.println("Last task: " + tasks.getLast());
                
                        // Modify a task
                        tasks.set(1, "Respond to emails");
                        System.out.println("\nAfter modifying task at index 1: " + tasks);
                
                        // Check if a task exists
                        if (tasks.contains("Pay bills")) {
                            System.out.println("\nFound task: Pay bills");
                        } else {
                            System.out.println("\nTask 'Pay bills' not found");
                        }
                
                        // Remove tasks
                        tasks.remove("Pay bills");  // Remove by value
                        tasks.removeFirst();  // Remove first task (head)
                        System.out.println("\nAfter removing tasks: " + tasks);
                
                        // Clear all tasks
                        tasks.clear();
                
                        // Confirm the list is now empty
                        System.out.println("\nList cleared.");
                        if (tasks.isEmpty()) {
                            System.out.println("Task list is now empty.");
                        }
                    }
                }
                ~~~
                

              - 这个示例演示如何使用各种 Linked list methods 来管理一个 tasks 的 list，包括 adding、modifying、accessing 和 removing tasks。你可以轻松地为其他需要 dynamic data handling 和 sequential operations 的 applications 调整这个结构。

            - 何时使用 LinkedList

              - 当你的 application 频繁从 beginning 或 end 添加或移除 elements 时，`LinkedList` 是理想的，因为这些 operations 具有 constant-time complexity O(1)，因为它们不需要 shifting elements，不像 arrays 或 `ArrayList`。

              - `LinkedList` 支持两端的 operations，使其自然适合使用 `addFirst()`、`addLast()`、`removeFirst()` 和 `removeLast()` 实现 abstract data types，例如 queues (FIFO)、stacks (LIFO) 和 deques (double-ended queues)。

              - 与 `ArrayList` 相比，在 `LinkedList` 中 simple traversal 并不更快。然而，当你需要在用 iterator 遍历 list 时 insert 或 remove elements 时，`LinkedList` 更高效。

            - 限制与注意事项

              - 按 index 访问 element 需要从 list 的 beginning 或 end 开始 traversal，直到到达该 index，这使得它对于 random access 频繁的大型 lists 而言效率低下。

              - `LinkedList` 中的每个 node 存储两个额外的 references（指向 previous node 和 next node），与只存储 values 的 arrays 相比，这增加了 memory footprint。

              - 因为 elements 在 memory 中是分散的，而不是彼此相邻放置，所以与受益于 CPU caching 的 arrays 相比，顺序访问它们更慢。

              - 与 arrays 或 ArrayList 不同——在后者中可以通过 index 即时访问 elements——`LinkedList` 需要遍历 list 来找到所需的 element，这使得它不适合需要 fast lookups 的 use cases。

            - 结论

              - linked list 是一种 dynamic data structure，在需要频繁、快速 insertions 和 deletions 的场景中表现出色。虽然它可能并不适合所有 use cases——尤其是那些需要基于 index 的 fast access 的场景——但它为 sequential operations 和复杂的数据处理模式提供了极大的灵活性和效率。凭借其对 List、Deque 和 Queue 的实现，它是 Java 的 collection toolbox 中一个强大的 utility。
