# ArrayDeque

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### ArrayDeque

            - 在 Java 中，`Deque` interface 由诸如 **`ArrayDeque`** 和 **`LinkedList`** 这样的 classes 实现。本节简要介绍 `Deque` interface 的两个主要 Java implementations：

              - `ArrayDeque`：`Deque` interface 的一个 resizable-array implementation。当用作 queue 时，它通常比 `LinkedList` 更快；当用作 stack 时，它优于 `Stack`。`ArrayDeque` 不允许 null elements。如果你需要一个支持 null elements 的 resizable `Deque`，请考虑 `LinkedList`。

              - `LinkedList`：`Deque` interface 的一个 doubly-linked list implementation。它支持所有 optional list operations，并允许所有 elements，包括 null。除了 deque operations 之外，`LinkedList` class 还提供各种用于在两端操作 elements 的 methods。

            - API

              - Java 的 `ArrayDeque` 有两个 constructors：

                - `ArrayDeque()`：这个 no-argument constructor 初始化一个空的 array deque，其 initial capacity 足以容纳 16 elements。当你创建一个没有预定大小的空 `ArrayDeque` 时，它很有用。 

                - 
                  ~~~
                  Deque<String> deque = new ArrayDeque<String>();
                  ~~~
                  

                - `ArrayDeque(int numElements)`：这个 constructor 初始化一个空的 array deque，其 initial capacity 由 elements 的数量指定。当你已经知道 `ArrayDeque` 将包含多少个 elements 时，这很有用。 

                - 
                  ~~~
                  Deque<String> deque = new ArrayDeque<String>(100);
                  ~~~
                  

              - 在第二个示例中，`ArrayDeque` 以一个足以容纳 100 elements 的 capacity 初始化。如果你预计会向 deque 添加大量 items，这可能更高效。

              - 请记住，Java 中的 `ArrayDeque` objects 是 dynamic 的，这意味着它们可以在 runtime 增长和收缩。因此，即使你以一个特定的 capacity 初始化一个 `ArrayDeque`，它在必要时仍可以扩展到该 capacity 之外。设置 initial capacity 主要是为了 performance optimization；它通过减少频繁 resizing 的需要，使 `ArrayDeque` 更高效地运行。

              - 添加 elements：

                - **`addFirst(E e)`**：在 deque 的开头添加指定的 element。

                - **`addLast(E e)`**：将指定的 element 添加到 deque 的末尾。 

                - 
                  ~~~
                  deque.addFirst("Element 1");
                  deque.addLast("Element 2");
                  ~~~
                  

              - 移除 elements**：**

                - **`removeFirst()`**：从 deque 中移除并返回第一个 element。如果 deque 为空，这个 method 会抛出 **`NoSuchElementException`**

                - **`removeLast()`**：从 deque 中移除并返回最后一个 element。如果 deque 为空，这个 method 会抛出一个 `NoSuchElementException`。 

                - 
                  ~~~
                  String firstElement = deque.removeFirst();
                  String lastElement = deque.removeLast();
                  ~~~
                  

              - Deque 大小**：**

                - **`size()`**：返回 deque 中 elements 的数量。

                - **`isEmpty()`**：如果 deque 不包含任何 elements，则返回 `true`。 

                - 
                  ~~~
                  int size = deque.size();
                  boolean isEmpty = deque.isEmpty();
                  ~~~
                  

              - 清空 deque：

                - **`clear()`**：从 deque 中移除所有 elements。 

                - 
                  ~~~
                  deque.clear();
                  ~~~
                  

              - 对 deque 进行 Iterating：

                - 你可以使用 foreach loop 来 iterate through deque 中的 elements。注意，`ArrayDeque` 的 iterator 以 queue-like order 返回 elements，从 first（head）到 last（tail）。 

                - 
                  ~~~
                  for (String element : deque) {
                      System.out.println(element);
                  }
                  ~~~
                  

              - 记住，`ArrayDeque` 不允许 null elements。尝试使用 `addFirst(null)`、`addLast(null)`、` offerFirst(null)` 或 `offerLast(null)`，将导致一个 `NullPointerException`。

            - 示例：检查 palindrome

              - 可以用一个 `Deque` 来检查一个 string 是否为 palindrome，即它正着读和反着读都相同。为此，将 string 的每个 character 添加到 `Deque` 中。然后，反复 compare 并 remove 第一个和最后一个 characters，以判断该 string 是否为 palindrome。

              - 
                ~~~
                import java.util.ArrayDeque;
                import java.util.Deque;
                
                public class Main {
                    public static boolean isPalindrome(String str) {
                        Deque<Character> deque = new ArrayDeque<Character>();
                
                        for (int i = 0; i < str.length(); i++) {
                            deque.addLast(str.charAt(i));
                        }
                
                        while (deque.size() > 1) {
                            char first = deque.removeFirst();
                            char last = deque.removeLast();
                            if (first != last) {
                                return false;
                            }
                        }
                        return true;
                    }
                
                    public static void main(String[] args) {
                        String str = "radar";
                        if (isPalindrome(str)) {
                            System.out.println(str + " is a palindrome.");
                        } else {
                            System.out.println(str + " is not a palindrome.");
                        }
                    }
                }
                
                ~~~
                

            - 结论

              - `ArrayDeque` 是 Java 中一种多用途的 data structure，它 implements `Deque` interface。它为 double-ended queue 和 stack 都提供了 functionality。值得注意的是，它从任一端 add 或 remove elements 都具有 constant time complexity，这使得它在特定任务中比其他 data structure 实现更高效。至关重要的是要理解，`ArrayDeque` 不允许 null elements，并且不是 thread-safe；如果在 multi-threaded environment 中使用，它需要 external synchronization。总体而言，`ArrayDeque` 是开发者在需要动态、可调整大小的 data structures 且要求高效 operations 时的强大工具。
