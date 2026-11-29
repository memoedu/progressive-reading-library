# Iterator and Iterable

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collections framework

###### Iterator and Iterable

          - 如你所知，有一个 *for-each* loop 和 `forEach` method 来 iterate over 一个 collection 的 elements。它们两者都提供了一种简单且统一的方式来处理不同类型的 collections。在本主题中，你将进一步了解它们为什么 work 以及如何使用它们。

          - Being iterable

            - *Java Standard Library* 有一个特殊的 interface，叫做 `Iterable`。Implementing 这个 interface 允许一个 class 的 objects 成为 *for-each* loop 的 targets。如果你认为 `Collection` interface extends 它从而成为 **iterable**，你完全正确。

            - 
              ~~~
              public interface Collection<E> extends Iterable<E> { /* methods */ } 
              ~~~
              

            - `Collection` interface extends `Iterable`，但 `Map` 不是。

            - 由于这一点，任何 collection class（`List`、`Queue`、`Set`）都可以被视为 `Iterable`。

            - 
              ~~~
              Iterable<String> iterable = List.of("first", "second", "third");
              ~~~
              

            - iterating 时 elements 的 order 特定于所选的 collection。对于 lists，order 与其 elements 的 order 相同。

            - 
              ~~~
              List<String> strings = List.of("first", "second", "third");
              
              // the loop prints "first", "second", and then "third"
              for (String elem : strings) {
                  System.out.println(elem);
              }
              ~~~
              

            - 对于可以接受 method 的 reference 的 `forEach` method 也是如此：

            - 
              ~~~
              // the loop prints "first", "second", and then "third"
              strings.forEach(System.out::println);
              ~~~
              

            - 对于 [sets](https://hyperskill.org/learn/step/3574)，情况不同，因为 ordinary sets 不是 ordered。作为实验，你可以将 list 替换为以下 set：

            - 
              ~~~
              Set<String> strings = Set.of("first", "second", "third");
              ~~~
              

            - 每次程序启动时，result 可能不同。

            - `Iterable` interface 提供了三个 [generic methods](https://hyperskill.org/learn/step/3574)。在本主题中，我们将考虑其中两个：

              - `Iterator<T> iterator()` returns 一个特殊的 object，它可以 iterate over 这个 collection；

              - `void forEach(Consumer<T> action)` takes 一个 action 并在 collection 的每个 element 上 executes 它，它可以与 [lambda expressions](https://hyperskill.org/learn/step/3574) 和 [method references](https://hyperskill.org/learn/step/3574) 一起使用。

            - 所有 inherit `Collection` interface 的 collections 都有这些 methods。

          - Using iterators

            - `Iterator<T>` 是用于 iterating over collections 的通用机制，无论它们的结构如何。它按照 collection 提供的 order 来 takes elements。在某种意义上，它就像一个指向 collection 中某个 element 的可移动“pointer”。

            - **iterator** 允许你从底层 collection 中 remove elements，但你不能使用 *for-each* loop 来做到这一点。

            - `Iterator<E>` interface 的一些 methods：

              - 如果 iteration 还有更多 elements，`boolean hasNext()` returns `true`，否则 returns `false`；

              - `E next()` returns iteration 中的下一个 element；

              - `void remove()` 从 collection 中 removes 这个 iterator 返回的最后一个 element。

            - *for-each* loop 在底层使用了前两个 methods。

            - 也可以直接访问并使用一个 collection 的 iterator。典型用法包括三个步骤：

              - 检查这个 collection 是否有 next element。

              - 获取 next element。

              - 处理获取到的 element。

            - 例如，让我们从一个 sorted set 中 remove 所有小于 10 的 elements。

            - 
              ~~~
              Set<Long> set = new TreeSet<>(); // sorted set
              set.add(10L);
              set.add(5L);
              set.add(18L);
              set.add(14L);
              set.add(9L);
              
              System.out.println(set); // [5, 9, 10, 14, 18]
              
              Iterator<Long> iter = set.iterator();
              while (iter.hasNext()) {
                  Long current = iter.next();
                  if (current < 10L) {
                      iter.remove();
                  }
              }
              
              System.out.println(set); // [10, 14, 18]
              ~~~
              

            - 在这个例子中，**iterator** 按照 sorting order 获取 elements，并成功 remove 了其中一些。

          - ListIterator：用于 lists 的 iterator

            - 有一种用于 lists 的特殊 iterator 叫做 `ListIterator`，它 extends 了通用的 `Iterator` interface。它允许程序员沿任一方向 traverse 这个 list，在 iteration 期间 modify 这个 list，并获取这个 list 中的 current position。

            - 除了标准 `Iterator` 的 methods 之外，这个 iterator 还提供以下 methods：

              - `int nextIndex()` 返回通过调用 `next` 会返回的那个 element 的 index；

              - 如果这个 list 有更多 previous elements，`boolean hasPrevious()` 返回 `true`；

              - `E previous()` 返回这个 list 中的 previous element，并将 cursor position 向后移动；

              - `int previousIndex()` 返回通过调用 `previous` 会返回的那个 element 的 index；

              - `void set(E element)` 用指定的 element 替换由 `next` 或 `previous` 返回的 last element；

              - `void add(E element)` 将指定的 element 插入这个 list 中，紧接在通过 `next` 会返回的那个 element 之前，并在通过 `previous` 会返回的那个 element 之后。

            - 下面是一个它如何工作的例子：

            - 
              ~~~
              List<Integer> list = List.of(1, 2, 3, 4);
              ListIterator<Integer> iterator = list.listIterator(); // only for lists!
              
              // go to the last element
              while (iterator.hasNext()) { iterator.next(); }
              
              // print elements in the backward order with their indexes
              while (iterator.hasPrevious()) {
                  int previousIndex = iterator.previousIndex();
                  int element = iterator.previous();
                  System.out.println(element + " on " + previousIndex);
              }
              ~~~
              

            - 这段代码按 backward order 打印 numbers 及其 indexes。

            - 
              ~~~
              4 on 3
              3 on 2
              2 on 1
              1 on 0
              ~~~
              

            - 如果你在 `previousIndex` 之前调用 `previous`，结果会不同，因为 `previous` 会改变这个 iterator 的 state：current position。

            - 我们对 iterators 的讨论到此结束。

          - 总结

            - 实现 `Iterable` interface 使得一个 class 的 objects 能够成为 *for-each* loop 的 targets，而且不止于此。这个 interface 提供了 `iterator` 和 `forEach` methods，它们被 `Collection` interface 的所有 collections 继承。

            - `iterator` method 返回一个 `Iterator<T>` object，它实现了一个用于 iterating over collections 的 interface，无论它们的结构如何。它按照 collection 提供的顺序接收 elements，并具有 `hasNext`、`next` 和 `remove` methods。前两个实际上被 *for-each* loop 使用，而该 loop 不允许 removing elements。

            - `ListIterator` 是一个用于 lists 的特殊 iterator，它扩展了 `Iterator` interface。它具有额外的 methods，允许在任一方向上 traversing 这个 list、在 iteration 期间 modifying 这个 list，以及获取当前位置。
