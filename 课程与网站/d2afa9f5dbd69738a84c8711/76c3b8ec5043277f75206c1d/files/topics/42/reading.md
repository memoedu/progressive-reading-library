# The List interface

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The List interface

          - 一个 list 是一个 *ordered* 的 elements collection：每个 element 在 list 中都有一个由 integer index 指定的 position，就像在 regular arrays 中一样。然而，与 arrays 的 size 不同，lists 的 size 可以动态地改变。此外，lists 提供比 arrays 更 advanced 的 behavior。在本主题中，你将加深对 lists 及其与 Collections Framework 关系的了解。

          - 这个 List interface

            - 这个 `List<E>` interface 将一个 list 表示为一个 abstract data type。它 extends 这个 `Collection<E>` interface，获得其 methods 并添加一些新的 methods：

              - `E set(int index, E element)` 用指定的 element 替换这个 list 中指定 position 处的 element，并返回被替换的 element；

              - `E get(int index)` 返回这个 list 中指定 position 处的 element；

              - `int indexOf(Object obj)` 返回这个 element 在 list 中第一次出现的 index，如果没有这样的 element 则返回 `-1`；

              - `int lastIndexOf(Object obj)` 返回这个 element 在 list 中最后一次出现的 index，如果没有这样的 element 则返回 `-1`；

              - `List<E> subList(int fromIndex, int toIndex)` 返回这个 list 的一个 sublist，从 `fromIndex` included 到 `toIndex` excluded。

            - 这些 methods 假定一个 list 是一个 ordered collection。

            - 你无法创建 `List` interface 的 instance，但你可以创建其某个 implementation 的 instance：`ArrayList` 或 `LinkedList` 或一个 *immutable* list，然后通过共同的 `List` interface 使用它。你将可以访问 `List<E>` 和 `Collection<E>` interfaces 中声明的所有 methods。

            - 通过 `List` interface 来操作 lists 在编程中被认为是 good practice，因为你的代码将不依赖于某个特定 implementation 的内部 mechanisms。

          - Immutable lists

            - 创建一个 list 最简单的方式是调用 `List` interface 的 `of` method。

            - 
              ~~~
              List<String> emptyList = List.of(); // 0 elements
              List<String> names = List.of("Larry", "Kenny", "Sabrina"); // 3 elements
              List<Integer> numbers = List.of(0, 1, 1, 2, 3, 5, 8, 13);  // 8 elements
              ~~~
              

            - 它返回一个包含所有传入的 elements 或一个空 list 的 **immutable** list。在创建一个 constants 的 list 或测试某些代码时，使用这个 method 很方便。

            - 让我们执行一些 operations：

            - 
              ~~~
              List<String> daysOfWeek = List.of(
                      "Monday",
                      "Tuesday",
                      "Wednesday",
                      "Thursday",
                      "Friday",
                      "Saturday",
                      "Sunday"
              );
              
              System.out.println(daysOfWeek.size()); // 7
              System.out.println(daysOfWeek.get(1)); // Tuesday
              System.out.println(daysOfWeek.indexOf("Sunday")); // 6
              
              List<String> weekDays = daysOfWeek.subList(0, 5);
              System.out.println(weekDays); // [Monday, Tuesday, Wednesday, Thursday, Friday]
              ~~~
              

            - 由于它是 **immutable，**只有不改变 list 中 elements 的 methods 才会起作用，其他的将 throw 一个 exception。

            - 
              ~~~
              daysOfWeek.set(0, "Funday"); // throws UnsupportedOperationException
              daysOfWeek.add("Holiday");   // throws UnsupportedOperationException
              ~~~
              

            - 这种情况说明了何时需要 [immutable lists](https://hyperskill.org/learn/step/3581)。很难想象有人会重命名一天或再添加一天！

            - 在操作 immutable lists 时要小心：有时即使是经验丰富的 developers 也会得到一个 `UnsupportedOperationException`。

            - 另一种创建 unmodifiable lists 的方式在 Java 9 之前就被引入了，如下所示：

            - 
              ~~~
              List<Integer> numbers = Arrays.asList(1, 2, 3, 4, 5); // fixed-size list
              numbers = Collections.unmodifiableList(numbers); // unmodifiable list
              ~~~
              

            - 要使用它，必须 import `java.util.Arrays` 和 `java.util.Collections` 这两个 classes。

          - Mutable lists

            - 当你需要使用一个 mutable list 时，你可以采用 `List` interface 的两种常用 mutable implementations 之一。

            - 其中之一对你来说很熟悉：`ArrayList<E>` class。它表示一个 [resizable array](https://hyperskill.org/learn/step/3581)。除了 implementing `List` interface 之外，它还提供 methods 来 manipulate 内部所使用的 array 的 size。这些 methods 在程序中并不经常需要，所以最好通过 `List` interface 来使用这个 class 的一个 object。

            - 
              ~~~
              List<Integer> numbers = new ArrayList<>();
              
              numbers.add(15);
              numbers.add(10);
              numbers.add(20);
              
              System.out.println(numbers); // [15, 10, 20]
              
              numbers.set(0, 30); // no exceptions here
              
              System.out.println(numbers); // [30, 10, 20]
              ~~~
              

            - 如果你有一个 immutable list，你可以使用以下代码从中取得 mutable version：

            - 
              ~~~
              List<String> immutableList = List.of("one", "two", "three");
              List<String> mutableList = new ArrayList<>(immutableList); 
              ~~~
              

            - `List` interface 的另一种 mutable implementation 是 `LinkedList` class。它表示一个基于相连 nodes 的 **doubly-****[linked list](https://hyperskill.org/learn/step/3581)**。所有对 list 进行 index 的 operations 都会从开头或结尾 traverse 这个 list，取决于哪一端更接近指定的 index。

            - 
              ~~~
              List<Integer> numbers = new LinkedList<>();
                      
              numbers.add(10);
              numbers.add(20);
              numbers.add(30);
              
              System.out.println(numbers); // [10, 20, 30]
              ~~~
              

            - 对 list 的第一个和最后一个 element 的 access 总是在 constant time `O(1)` 内完成，因为到第一个和最后一个 element 的 links 被存储了。所以，向 list 的末尾添加一个 item 并不意味着你必须 iterate 整个 list 来寻找最后一个 element。然而，对 linked list 来说，按 index 来 accessing/setting 一个 element 需要 `O(n)` time。

            - 在一般情况下，`LinkedList` 在内存消耗和操作速度上不如 `ArrayList`，但这取决于你试图解决的问题。

          - Iterating over 一个 list

            - iterate 一个 list 的 elements 没有任何问题。

            - 
              ~~~
              List<String> names = List.of("Larry", "Kenny", "Sabrina");
              ~~~
              

            - 1) 使用 "for-each" loop：

            - 
              ~~~
              // print every name
              for (String name : names) {
                  System.out.println(name);
              }
              ~~~
              

            - 2) 使用 indexes 和 `size()` method：

            - 
              ~~~
              // print every second name
              for (int i = 0; i < names.size(); i += 2) {
                  System.out.println(names.get(i));
              }
              ~~~
              

            - 当你需要 go through 一个 list 的所有 elements 时，我们建议选择第一种 iterate 的方式。第二种方式在你需要根据 elements 在 list 中的 positions 跳过某些 elements 时很好用。

          - List equality

            - 最后一个问题是 lists 如何被比较。当两个 lists 以相同的顺序包含相同的 elements 时，它们是 equal 的。equality 并不取决于 lists 本身的 types（`ArrayList`、`LinkedList` 或其他）。

            - 
              ~~~
              Objects.equals(List.of(1, 2, 3), List.of(1, 2, 3));    // true
              Objects.equals(List.of(1, 2, 3), List.of(1, 3, 2));    // false
              Objects.equals(List.of(1, 2, 3), List.of(1, 2, 3, 1)); // false
              
              List<Integer> numbers = new ArrayList<>();
                      
              numbers.add(1);
              numbers.add(2);
              numbers.add(3);
              
              Objects.equals(numbers, List.of(1, 2, 3)); // true
              
              ~~~
              

            - 我们已经完成了对 `List` interface 以及所有 lists 的 common features 的讨论。如果还有你尚未理解的地方，试着练习，并在产生疑问时回到理论。
