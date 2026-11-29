# The Collections framework overview

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### The Collections framework overview

        - Java 提供了 **collections framework**，它由用于 commonly reused data structures 的 classes 和 interfaces 组成，例如 lists、dynamic arrays、[sets](https://hyperskill.org/learn/step/3624) 等等。这个 framework 具有用于 representing 和 manipulating collections 的 unified architecture，使得 collections 可以通过它们的 interfaces 独立于 implementation details 使用。

        - 这个 framework 包括：

          - represent 不同类型 collections 的 interfaces；

          - 这些 interfaces 的 primary implementations；

          - 来自更早 releases 的 legacy implementations（称为 "old collections"）；

          - special-purpose implementations（例如 immutable collections）；

          - 由 [static methods](https://hyperskill.org/learn/step/3624) 表示的 algorithms，它们对 collections 执行有用的 operations。

        - 在本主题中，我们只考虑来自 collections framework 的 basic interfaces，它们位于 `java.util` package 中。

        - 常用的 interfaces

          - 有两个 root generic interfaces `Collection<E>` 和 `Map<K,V>`，以及一些更具体的 interfaces 用于 represent 不同类型的 collections。

          - ![](../../media/95873bbe19fdb52ddedae1759346b623b2dc41c49f6d7ff3ddd810b498f13d30.png)

          - interface `Collection<E>` represents 一个 abstract collection，它是用于同一类型 objects 的 container。它为所有其他类型的 collections 提供一些 common methods。

          - interfaces `List<E>`、`Set<E>`、`Queue<E>`、`SortedSet<E>` 和 `Deque<E>` represent 不同类型的 collections。你不能直接创建它们的 object，因为它们只是 interfaces。但它们每一个都有若干 implementations。例如，`ArrayList` class 表示一个 [resizable array](https://hyperskill.org/learn/step/3624)，它是 `List<E>` interface 的 primary representation。其他 interfaces 以及它们的 implementations 将在后续主题中考虑。

          - 另一个 root interface 是 `Map<K,V>`，它 represents 一个用于存储 *[key-value pairs](https://hyperskill.org/learn/step/3624)* 的 map（或 dictionary），其中 `K` 是 keys 的类型，`V` 是 stored values 的类型。在现实世界中，map 的一个好例子是电话簿，其中 keys 是你朋友的名字，values 是他们的电话。`Map<K,V>` interface **不是** `Collection` interface 的 subtype，但 maps 通常被视为 collections，因为它们是 collections framework 的一部分并且具有相似的方法。

          - 注意，`Collection` 和 `Map` interfaces 不互相 extend。

        - Collection interface

          - 以下是 `Collection` interface 提供的 common methods。

            - `int size()` 返回这个 collection 中 elements 的数量；

            - 如果这个 collection 不包含任何 elements，`boolean isEmpty()` 返回 `true`；

            - 如果这个 collection 包含指定的 element，`boolean contains(Object o)` 返回 `true`；

            - `boolean add(E e)` 向 collection 添加一个 element。如果该 element 被添加，则返回 `true`，否则返回 `false`；

            - `boolean remove(Object o)` removes 指定 element 的单个 instance；

            - `boolean removeAll(Collection<?> collection)` 从 this collection 中 removes 那些也包含在指定 collection 中的 elements；

            - `void clear()` 从 this collection 中 removes 所有 elements。

          - 通过这个 base interface 可以 refer to 任何特定的 collection，因为如你所知，superclass 可以用来 refer to 从该 superclass 派生出的任何 subclass object。

          - 让我们创建一个 collection `languages` 并向其中 add 三个 elements：

          - 
            ~~~
            Collection<String> languages = new ArrayList<>();
            
            languages.add("English");
            languages.add("Deutsch");
            languages.add("Français");
            
            System.out.println(languages.size()); // 3
            ~~~
            

          - 这种方法允许你在任何时候 replace 具体的 collection，而无需更改使用它的代码。它还通过为 collections 和用于 manipulate 它们的 algorithms 提供标准 interface 来促进 software reuse。现在听起来可能很复杂，但你越多地使用 collections，它就会变得越容易理解。

          - 通过 `Collection` interface 无法按 index get 一个 element，因为它非常抽象，不提供这样的 method。但如果你不关心使用哪个特定的 collection，你可以通过这个 interface 来工作。

          - 重要的是要理解，`ArrayList` 中 elements 的 order 仍然被 preserved。我们只是无法通过 `Collection` interface 调用 `get` method。

          - 每个 collection 都可以通过使用 `toString` 被 cast 为 string，并使用 `equals` method 与另一个 collection 进行比较。这些 methods 来自 `Object`，它们的行为取决于存储在 collection 中的 elements 以及 collection 本身的 type。

        - Mutable 和 Immutable collections

          - 所有 collections 可以分为两大类：mutable 和 immutable。它们都 implement `Collection<E>` interface，但 immutable collections 在你尝试 invoke 某些改变它们的 methods 时会 throw 一个 `UnsupportedOperationException`：例如，`add`、`remove`、`clear`。

          - 在接下来的主题中，我们将考虑如何创建 immutable collections 以及何时使用它们。现在只需记住它们存在。

        - Iterating over collections

          - 如果你想 iterate over *任何* collection 的所有 elements，你可以使用 *for-each* 风格的 loop。让我们回到我们的 `languages` collection：

          - 
            ~~~
            for (String lang : languages) {
                System.out.println(lang);
            }
            ~~~
            

          - 这段代码 prints 这个 collection 的所有 elements。

          - 
            ~~~
            English
            Deutsch
            Français
            ~~~
            

          - iterating 时 elements 的 order 取决于实际使用的 collection 的特定 type。

          - 如果你已经熟悉 [method references](https://hyperskill.org/learn/step/3624) 或 lambda expressions，你可以使用另一种风格的 iterations，使用 `forEach(Consumer<T> consumer)` method：

          - 
            ~~~
            languages.forEach(System.out::println); // with method reference
            languages.forEach(elem -> System.out.println(elem)); // with lambda expression
            ~~~
            

          - 这看起来非常易读，但是可选的用法。

        - Removing elements

          - 也可以从 mutable collection（如 `ArrayList`）中 remove elements。

          - 
            ~~~
            languages.remove("Deutsch");
            
            System.out.println(languages.size()); // 2
            ~~~
            

          - 注意，`remove` 以及 `contains` 这两个 methods 都依赖 elements 的 `equals` method。如果你在 collection 中存储 non-standard classes，那么 `equals` 和 `hashCode` 应该被 overridden。

          - 同样，如果你已经熟悉 lambda expressions，你可以 invoke `removeIf` method 来 remove 所有满足给定 predicate 的 elements：

          - 
            ~~~
            languages.removeIf(lang -> lang.startsWith("E")); // it removes English
            
            System.out.println(languages.size()); // 1
            ~~~
            

          - 用任何你喜欢的方式。

        - Conclusion

          - Java collections framework 提供了一组 interfaces，它们带有用于不同类型 collections 的 common methods。我们已经考虑过 `Collection<E>` interface，它是一个用于存储相同类型 values 的 abstract container。任何特定的 collection（不包括 maps）都可以在程序中使用，并通过 *for-each* loop 或 `forEach` method 进行 iterated。

          - 目前，我们只限于这么多。包括 `Map<K,V>` 在内的所有其他 interfaces 将在后续 topics 中考虑。
