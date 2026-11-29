# Choosing the right collection

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### Choosing the right collection

          - 正如你已经知道的，**the Java Collections Framework** 包含许多 collections 的 implementations，例如 `ArrayList`、`LinkedList`、`HashSet`、`TreeSet`、`HashMap` 以及其他。取决于所选的 implementation，你的程序会有不同的 time 和 memory efficiency。在这方面，为你要解决的特定问题选择正确的 collection 是至关重要的。

          - 在本主题中，你不会再学习这些 collections。相反，现在是你理解如何选择正确的一个的时候了。

          - 选择 collection 时要考虑的事项

            - 你必须考虑不同 collections 的 properties，以选择能做得最好的那个。让我们简要回顾一下它们：

              - **Type of elements\:** `List`、`Queue` 和 `Set` interface 的各种 implementations 存储 singular elements，而 `Map` interface 的 implementations 总是存储 [key-value pairs](https://hyperskill.org/learn/step/12854)。

              - **Duplicates or uniqueness of elements\:** `Set` interface 的 implementations 只存储 unique elements，而 `List` 的可以存储 duplicates。

              - **Access type\:** `ArrayList` 通过 index 提供对其 elements 的 access，但 `ArrayDeque` 提供对第一个和最后一个 element 的 restricted access。

              - **Performance\:** 通常，你使用的 collection 功能越多，你的 performance 就越差。例如，`LinkedHashSet` 的 performance 比普通的 `HashSet` 有更差的 performance。

          - 决策图

            - 这里有一张图，展示了如何为 `Set`、`List`、`Queue` 或 `Map` interfaces 选择合适的 implementation。尽管这张图并没有为 100% 的情况提供答案，但它对大多数真实情况仍然有效。我们建议你仔细研究它，一段时间后，你将能够自己选择一个正确的 collection。

            - 为了更方便地查看下面的图片，请将其保存到本地或通过直接链接打开。

            - ![](../../media/8f728d867a486284418869fb73bd63a7227df4648d5613babf863accdc9d8f12.png)

            - 请注意，这些 implementations 仅适用于在 single-threaded environment 中工作。如果你需要 multi-threaded access，这张图对你不起作用。

          - 额外建议

            - 在参考这张图时，还有一些要点需要记住。

              - 如果在特定情况下你无法使用这张图选择一个 implementation，我们建议使用 general-purpose implementations：`ArrayList`、`HashSet` 和 `HashMap`。它们的整体 performance 更好，在大多数情况下应该足够。除非你需要另一个 implementation 提供的特殊 feature（例如 ordering 或 sorting），否则请使用它们。

              - 使用最符合你情况的 most abstract interface，以便将来更容易更改 collection type。例如，如果你需要一个特定的 list operation，请在所有 methods、fields 和 local variables 中使用 `List` interface 而不是 `ArrayList`。如果你只需要使用像 `add`、`remove`、`clear` 这样的 methods，并且关于 ordering 和 duplicates 的信息不重要，那么优先使用 `Collection` interface。

              - 如果没有任何 implementation 提供你需要的 feature，那么你可能需要同时使用多个 collections，或者使用外部 collection library 而不是标准的那个，或者创建一个新的。

              - 由于 `LinkedList` 同时 implements `List` 和 `Queue` interfaces，有时在 `ArrayList` 和 `LinkedList` 之间或 `LinkedList` 和 `ArrayDeque` 之间选择什么并不完全明显。在现代版本的 Java 中，array-based collections 被认为更具 performance，并且应在大多数标准情况下使用。当你拥有数量庞大的 elements，并且有大量 addition/deletion operations，尤其是对 list 的开头和结尾时，可以选择 `LinkedList`。然而，仍然不能保证 `LinkedList` 会比其他表现更好。

          - 结论

            - 要选择合适的 collection，请思考你需要存储什么、你想如何 access elements，以及在 performance 方面什么是最优的。一开始，坚持我们讨论过的 algorithm 是个好主意。如果该 algorithm 在特定情况下对你没有帮助，还有一些通用建议需要记住。经过一些练习后，你将能够快速而准确地选择一个 collection。
