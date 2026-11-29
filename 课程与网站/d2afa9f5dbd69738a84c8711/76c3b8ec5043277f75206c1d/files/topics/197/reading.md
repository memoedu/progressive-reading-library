# What are collections

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### What are collections

        - 当 arrays 不够用时

          - Java 语言支持 arrays 来将多个相同类型的值或对象一起存储。一个 array 在创建时以预定义的 size 进行 initialized。这个 size 之后无法被 changed，这对其用于解决业务问题施加了一些限制。如果我们想存储更多数据，就需要创建一个新的更大的 array，然后手动将数据 copy 到这个 array 中。对于处理大量数据的程序来说，这可能效率低下。

        - 不同的 collections

          - 幸运的是，有一组称为 **collections** 的容器，用于将元素 [grouping](https://hyperskill.org/learn/step/3770) 到单个单元中。它们用于存储、检索、操作和传递聚合数据。

          - **Collections** 比 arrays 更复杂、更灵活。首先，它们是 **resizable** 的：你可以向一个 collection 添加任意数量的元素。一个 collection 会自动处理从任意位置删除元素。第二点是 collections 提供了一组丰富的、已经为你实现好的 **methods**。

          - 有几种具有不同内部存储结构的 collection 类型。你可以选择最匹配你的问题的 collection 类型，以便你最频繁的操作既方便又高效。

          - 实际上，collections 是计算机科学中不同 [data structures](https://hyperskill.org/learn/step/3770) 和 abstract data types 的表示。理解它们与 Java 中 collections 之间的关系是很有益的。这将在编程面试中以及在工作中选择合适的 collection 时帮助你。

        - collections 的特性

          - Java 中 collections 有几个具体的特性：

            - 它们由 Java Standard Library 中的不同 classes 表示。

            - 所有现代的 collections 都是 **[generic types](https://hyperskill.org/learn/step/3770)**，而旧的 collections 是 **non-generic** 的。我们将只关注新的 collections。与常规的 generics 一样，它们可以存储任何 [reference types](https://hyperskill.org/learn/step/3770)，包括由你定义的 classes（如 `Person` 或其他）。

            - Collections 可以是 **mutable** 的（可以添加和删除元素）和 **immutable** 的（无法这样做）。

          - 除了标准 collections 之外，还有许多带有 collections 的外部 libraries。其中一个这样的 library 是由 Google 开发的 Guava Collections。如果标准 collections 不足以解决你的问题，就可以使用它。

        - 最简单的 collection 示例

          - 有一个名为 `ArrayList` 的简单 collection 的示例。要使用它，请进行以下 import：

          - 
            ~~~
            java.util.ArrayList;
            ~~~
            

          - 它的工作方式与常规 array 类似，但你不必手动 resize 它来添加和删除元素。

          - 
            ~~~
            ArrayList<String> list = new ArrayList<>();
            
            list.add("first");
            list.add("second");
            list.add("third");
            
            System.out.println(list); // [first, second, third]
            
            System.out.println(list.get(0)); // first
            System.out.println(list.get(1)); // second
            System.out.println(list.get(2)); // third
            
            list.remove("first");
            
            System.out.println(list); // [second, third]
            
            System.out.println(list.size()); // 2
            ~~~
            

          - 注意，在这个示例中，我们使用了 `get` method 来通过其 index 访问一个元素。与 arrays 不同，collections 没有 `[]` operator。

          - 我们希望这足以让你初步认识 collections。在后续主题中，你将更详细地了解不同种类的 collections。现在要理解的主要一点是，使用 collections 并不比使用常规 array 更难。

          - 所有现代的 collections 都是 generic 的，因此你可以指定任何 reference type 作为 generic parameter 并将其存储在 collection 中。但有一个限制，collections 完全不能存储 primitive values（`int`、`long`、`char`、`double` 等等）。你必须改用其中一个 wrapper classes（`Integer`、`Long`、`Character`、`Double` 或另一个）。

        - 结论

          - 有时 arrays 不够灵活，无法 store 和 manipulate 你的 data。为此，Java 提供了 collections——大多是来自 Java Standard Library 或外部 libraries 的 [generic classes](https://hyperskill.org/learn/step/3770)，无论是 mutable 还是 immutable，它们都更 adjusted 于为特定的 complicated purposes 来 store objects。即使只是学习代表不同 data structures 并服务于不同 purposes 的基本 types of collections，也需要不止一个 topic。Stay tuned!
