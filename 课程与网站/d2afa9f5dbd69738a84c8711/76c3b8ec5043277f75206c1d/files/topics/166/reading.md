# ArrayList

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### ArrayList

            - 可调整大小的 arrays

              - Java Class Library 中使用最广泛的 classes 之一是一个名为 `ArrayList` 的 class，它表示一个由指定类型的 objects 组成的 [resizable array](https://hyperskill.org/learn/step/3567)。与表示为 `[]` 的 standard array 不同，它可以在 addition 之后动态 grow，并在其 elements 的 removal 之后 shrink。如果你事先不知道 array 的 size，或者需要一个能在 program 的 lifetime 内改变 size 的 array，这种行为非常有用。

              - 事实上，这个 class 构建在一个 standard Java array 之上，用一组便捷的 operations 对其进行了扩展。像 standard array 一样，它允许获取当前的 elements 数量（它的 size），也允许通过它们的 indexes 访问其 elements。

              - 对 `ArrayList` 只有一个限制：作为一个 [generic class](https://hyperskill.org/learn/step/3567)，它不能存储 [primitive types](https://hyperskill.org/learn/step/3567)。然而，它可以存储任何 [reference type](https://hyperskill.org/learn/step/3567)，包括 `String`s、[wrapper classes](https://hyperskill.org/learn/step/3567)（如 `Integer`s）、其他 `ArrayList`s 以及 custom classes。

            - 创建 ArrayList 的一个 instance

              - 要开始通过它的 short name 使用这个 class，请进行以下 import：

              - 
                ~~~
                import java.util.ArrayList;
                ~~~
                

              - 让我们考虑创建这个 class 的 instances 的几种方式。

              - 1）最简单的方式是使用一个 no-argument constructor：

              - 
                ~~~
                ArrayList<String> list = new ArrayList<>();
                ~~~
                

              - 创建的 list 是空的，但它的 initial capacity 是 10（默认情况下）。

              - 2）我们也可以指定它的 initial capacity：

              - 
                ~~~
                ArrayList<String> list = new ArrayList<>(50);
                ~~~
                

              - 这个 list 是空的，但它的 initial capacity 被设置为 50。

              - 3）或者你可以构造一个由另一个 list 的 elements 组成的 `ArrayList`：

              - 
                ~~~
                ArrayList<String> list = new ArrayList<>(anotherList);
                ~~~
                

              - 无论你如何创建 `ArrayList` 的一个 instance，它的 size 都会动态改变。在本课中，我们将像第一个示例那样创建一个具有 default capacity 的 list。

              - 如果你是高级用户，你知道最好通过它的 `List` interface 来创建和使用一个 `ArrayList`。我们将在学习了 **inheritance** 之后的后续课程中这样做。我们认为目前的方法已经足够，因为开始使用 dynamic collections 所需的知识更少。

            - 基本 methods

              - 这个 collection 有一组便捷的 methods，它们模拟并扩展了 standard arrays 的功能。让我们讨论它们是什么。首先，让我们初始化一些 collections：

              - 
                ~~~
                ArrayList<String> names = new ArrayList<>(); // empty collection of strings
                ~~~
                

              - 首先，有一个用于确定 collection 的 size 的 method `size`，它返回 list 的 elements 数量。让我们试着了解我们的 size：

              - 
                ~~~
                System.out.println(names.size()); // 0
                ~~~
                

              - 正如预期的那样，它是空的，结果是零。我们可能还想了解一个 object 的指定位置的 value。为此，collections 有一个 `get(int index)` method，它返回 list 中存在于指定 index 处的 object。

              - 接下来，有一堆用于添加 elements 和设置 collection 的 values 的 methods：

                - `add(Object o)` 将一个传入的 element 添加到 collection 的最后一个位置；

                - `add(int index, Object o)` 将传入的 element 添加到 collection 的指定 position；

                - `set(int index, Object o)` 用这个 object 替换指定 index 处存在的 element；

              - 让我们向 collection 中添加一些 names：

              - 
                ~~~
                names.add("Justin");      // [Justin]
                names.add("Helen");       // [Justin, Helen]
                names.add(1, "Joshua");   // [Justin, Joshua, Helen]
                names.add(0, "Laura");    // [Laura, Justin, Joshua, Helen]
                ~~~
                

              - 并用另一个 name 替换一个 name：

              - 
                ~~~
                names.set(3, "Marie"); // now: [Laura, Justin, Joshua, Marie]
                ~~~
                

              - 我们可以检查一切是否都符合预期：

              - 
                ~~~
                System.out.println(names);        // [Laura, Justin, Joshua, Marie]
                System.out.println(names.size()); // 4
                System.out.println(names.get(0)); // the first element is "Laura"
                System.out.println(names.get(3)); // the last element is "Marie"
                ~~~
                

              - 最后，还有一些用于从 collection 中 removing elements 的 methods：

                - `remove(Object o)` 从 this list 中 removes 指定 element 的 **the first occurrence**，如果它存在的话；

                - `remove(int index)` removes this list 中指定 position 处的 element；

                - `clear()` 从 collection 中 removes 所有 elements。

              - 让我们尝试按 value 和 index removing elements：

              - 
                ~~~
                names.remove("Justin"); // [Laura, Joshua, Marie]
                names.remove(1);        // [Laura, Marie]
                names.clear();          // []
                ~~~
                

              - 重要：elements 的 indexes 从 0 开始，就像 standard arrays 一样

              - 试着自己玩一玩这段代码，享受 `ArrayList` 的 power。

            - 更多 ArrayList methods

              - 我们已经展示了 Java 中用于 collections 的 basic methods 应用于一个 `ArrayList` object 的可能性。但这个 class 还有一些它自己的 methods。首先，让我们创建另一个 `ArrayList`：

              - 
                ~~~
                /* an ArrayList of Integers, not ints */
                ArrayList<Integer> numbers = new ArrayList<>();
                
                numbers.add(1);
                numbers.add(2);
                numbers.add(3);
                numbers.add(1);
                ~~~
                

              - 还有一个 `addAll(Collection c)` method 用于将一个完整的 collection 添加到一个 `ArrayList`。它把所提供 collection 的 elements 追加到 list 的末尾：

              - 
                ~~~
                ArrayList<Integer> numbers2 = new ArrayList<>();    // creating another list of Integers
                numbers2.add(100);
                numbers2.addAll(numbers); // [100, 1, 2, 3, 1]
                ~~~
                

              - 这个 class 还有一个名为 `contains` 的 method，它检查一个 list 是否 contains 某个 value，以及两个 methods `indexOf `和`lastIndexOf`，它们分别 find 一个 element 的 first 和 last occurrences 的 index。如果没有这样的 element，它们返回 `-1`。

              - 让我们看看：

              - 
                ~~~
                System.out.println(numbers2.contains(2));    // true
                System.out.println(numbers2.contains(4));    // false
                System.out.println(numbers2.indexOf(1));     // 1
                System.out.println(numbers2.lastIndexOf(1)); // 4
                System.out.println(numbers2.lastIndexOf(4)); // -1
                ~~~
                

              - 如你所见，这个 class 提供了一套丰富的 methods 来处理 elements。你不必像对 standard arrays 那样自己编写它们。

            - Iterating over ArrayList

              - 可以 iterate over 这个 class 的一个 instance 的 elements。其方式与 iterating over 一个 array 相同。在下面的例子中，我们使用 *for* 和 *for-each* loops 将十的前五个 powers 添加到一个 list 中，然后将这些 numbers 打印到 standard output。

              - 
                ~~~
                ArrayList<Long> powersOfTen = new ArrayList<>();
                
                int count = 5;
                for (int i = 0; i < count; i++) {
                    long power = (long) Math.pow(10, i);
                    powersOfTen.add(power);
                }
                
                for (Long value : powersOfTen) {
                    System.out.print(value + " ");
                }
                ~~~
                

              - 这段 code prints 以下内容：

              - 
                ~~~
                1 10 100 1000 10000 
                
                ~~~
                

              - 它并不比使用一个 standard array 更难。

            - Conclusion

              - 我们已经考虑了来自 `java.util` package 的 `ArrayList` class。这个 class 与 standard Java arrays 类似，但具有动态改变其 size 的可能性。它有用于获取 size、add、remove 以及按 indexes 访问 elements 的 methods。此外，`ArrayList` 提供了一组有用的 methods，用于检查某个 element 是否存在于这个 array 中并找到它。一个 regular array 没有内置这样的 methods。
