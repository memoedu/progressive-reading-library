# The utility class Collections

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collections framework

###### The utility class Collections

          - 这个***Java Collections Framework*** 包含用于创建和处理 collections 的 [utility class](https://hyperskill.org/learn/step/3573) `Collections`，它包含许多 [static methods](https://hyperskill.org/learn/step/3573)。其中一些 methods 代表 generic algorithms，这意味着它们可以处理不同类型的 collections。

          - 程序员常常会忘记这个 class，并从零开始重新发明它的 methods。显然，更好的做法是记住这个 class，并检查它是否包含你需要对 collection 执行的 operations。

          - 让我们考虑所提供 methods 的几组。完整的 method 列表可在[the official documentation](https://docs.oracle.com/en/java/javase/13/docs/api/java.base/java/util/Collections.html)中找到。

          - 请不要混淆 `Collections` class 和 `Collection` interface。它们都属于 `java.util` package，但代表完全不同的东西。

          - 创建 immutable collections

            - 第一组是用于创建空的和单元素的 **immutable** collections 的一组 [set](https://hyperskill.org/learn/step/3573) methods。

            - 
              ~~~
              List<String> emptyList = Collections.emptyList();
              Set<Integer> emptySet = Collections.emptySet();
              
              List<Integer> singletonList = Collections.singletonList(100);
              Set<String> singletonSet = Collections.singleton("Hello");
              ~~~
              

            - 使用这些 methods 看起来相当直接。但为什么我们需要空的和单元素的 collections？例如，空 collections 常被用作 methods 的返回值，而不是 `null`，以避免 NPE。

            - 
              ~~~
              public static Collection<Integer> algorithm(Collection<Integer> numbers) {
                  // lots of lines of code
                  if (some_condition) {
                      return Collections.emptyList(); // instead of null
                  }
                  // lots of lines of code
              }
              ~~~
              

            - Singleton collections 经过极度优化以处理单个值。例如，class `SingletonList<E>` 看起来像这样：

            - 
              ~~~
              class SingletonList<E> extends .. implements ... {
              
                  private final E element;  // storing a single element
              
                  SingletonList(E obj) {
                      element = obj;
                  }
              
                  // some fields and methods
              }
              ~~~
              

            - 除此之外，这个 class 还提供从其他 collections 创建 immutable collections 的 methods：

            - 
              ~~~
              List<Integer> numbers = new ArrayList<>();
              numbers.add(10);
              numbers.add(12);
              List<Integer> immutableList = Collections.unmodifiableList(numbers);
              ~~~
              

            - 有类似的 methods：`unmodifiableSet(set)` 等等。

            - 记住，不可能更改 immutable collections 中的 elements。更改 elements 的 methods（`add`、`clear` 等等）在被调用时会抛出 `UnsupportedOperationException`。

            - 
              ~~~
              List<Integer> singletonList = Collections.singletonList(10);
              singletonList.add(20); // throws UnsupportedOperationException
              ~~~
              

            - 从 Java 9 开始，有一种创建 immutable collections 的替代方式：`List.of()`、`List.of(1, 2)`、`Set.of("Hello")`。但了解之前的做法仍然有用，因为它经常出现在现有代码中。

            - 我们跳过了创建 maps 的 methods，但它们看起来非常相似。如果你需要它们，只需查看[documentation](https://docs.oracle.com/en/java/javase/13/docs/api/java.base/java/util/Map.html)。

          - 处理 lists

            - 还有一些用于执行 list 特定 operations 的 methods：**sorting**、**reversing**、**rotating,** 和 **shuffling** lists。

            - 在下面的示例中查看它们：

            - 
              ~~~
              var numbers = new ArrayList<>(List.of(1, 2, 3, 2, 3, 4)); // getting a mutable list
              
              Collections.sort(numbers);    // [1, 2, 2, 3, 3, 4]
              Collections.reverse(numbers); // [4, 3, 3, 2, 2, 1]
              Collections.shuffle(numbers); // randomly permutes the list
              
              System.out.println(numbers);  // a result can be any: [4, 2, 3, 2, 3, 1]
              ~~~
              

            - `rotate` method 将指定 list 中的 elements 按给定 distance 移动。

            - 
              ~~~
              List<Integer> numbers = new ArrayList<>(List.of(1, 2, 3, 2, 3, 4));
              
              Collections.rotate(numbers, 1); // [4, 1, 2, 3, 2, 3]
              Collections.rotate(numbers, 2); // [2, 3, 4, 1, 2, 3]
              ~~~
              

            - 这些 methods 在许多应用中非常有用。所列出的 methods 也有重载版本。

          - 对 collections 的 calculations

            - 有一些 methods 可以应用于任何 collections，因为这些 methods 接受 `Collection` interface 作为参数。

              - `frequency` counts 等于一个 specified object 的 elements 的 number；

              - `min` 和 `max` 根据 elements 的 [natural order](https://hyperskill.org/learn/step/3573) finds 最小和最大的 elements；

              - `disjoint` checks 这两个 collections 不包含 common elements。

            - 这里是一个应用所列 methods 的 example。

            - 
              ~~~
              List<Integer> numbers = List.of(1, 2, 3, 2, 3, 4);
              
              System.out.println(Collections.frequency(numbers, 3)); // 2
              System.out.println(Collections.min(numbers)); // 1
              System.out.println(Collections.max(numbers)); // 4
              
              System.out.println(Collections.disjoint(numbers, List.of(1, 2))); // false
              System.out.println(Collections.disjoint(numbers, List.of(5, 6))); // true
              ~~~
              

            - 如果这个 collection 是 empty，那么 finding **min** 和 **max** 的 methods 将 throw `NoSuchElementException`。但 `frequency` 只会 return 0。

            - `Collections` class 还包含一些其他用于 working with collections 的 methods。

          - 一个 tricky example

            - 我们想用一个 tricky 且 interesting 的 example 来演示对 **immutable** collections 的一些 modifying operations。只需看看下面的 code：

            - 
              ~~~
              List<Integer> singletonList = Collections.singletonList(1);
              
              Collections.sort(singletonList);    // it doesn't throw an exception
              Collections.shuffle(singletonList); // it doesn't throw an exception
              
              List<Integer> numbers = Collections.unmodifiableList(List.of(2, 1, 3));
              Collections.shuffle(numbers); // it throws UnsupportedOperationException
              ~~~
              

            - 第一个和第二个 operations 在不 throw exception 的情况下 work，因为一个只包含单个 element 的 list 不需要任何 modifications 就能被 sorted 或 shuffled，而不像有三个 elements 的 list。但如果你把 `Collections.singletonList(1)` 替换为 `List.of(1)`，第一个和第二个 operations 也会 fail。即使是 immutable collections 也有 behavioral peculiarities。

            - 为了不混淆其他 programmers，最好在你的 solutions 中不要依赖 Java 这些有点 counterintuitive 的 features，即使它们足够 fun。过一段时间，你也会忘记这样的 code 为什么能 work。

          - Conclusion

            - 我们已经考虑了 `Collections` class，它为 collections 提供了一组 useful methods。当你在处理与 processing collections 相关的问题时，在开始写 code 之前，最好检查这个 class 中合适的 methods。这将让你不必 reinvent a wheel，并使用 standard methods 达到 good performance。
