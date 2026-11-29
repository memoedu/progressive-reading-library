# Enumset

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### Enumset

            - **EnumSet** 是 `Set` interface 的一个 specialized implementation，它 extends **AbstractSet**，并且在 Java 中与 enum types 一起使用。如果你打算使用 enums，那么 EnumSet 就是正确的选择。你可以在下图中看到这个 class 的 hierarchy：

            - ![](../../media/6f85782a3624e1c965a21e57e8d966089b6338132bd1c3cf92814b138322efbb.png)

            - 创建 EnumSet

              - `EnumSet` 是一个 [abstract class](https://hyperskill.org/learn/step/19793)，所以我们不能直接创建它的 object。这意味着为了使用 EnumSet，implementation 提供了各种派得上用场的 factory methods。要在程序中使用 EnumSet，我们需要写 `import java.util.EnumSet;`。

              - 考虑一个 enum class `BallsColor`，它包含一个 const enum，并描绘各种颜色的 balls。

              - 
                ~~~
                enum BallsColor {
                        RED, GREEN, BLUE, YELLOW, ORANGE
                }
                ~~~
                

              - 在视觉上，我们可以把它表示为一个 box，其中包含所有 enum constants 作为相应颜色的 balls。

              - ![](../../media/41697fc2ec962fc16c0b8f48844bf048784ed1c130cba29eb763ceca1e0fe9e6.png)

              - 要创建一个 EnumSet，我们可以使用 [static factory methods](https://hyperskill.org/learn/step/19793)。需要注意的是，所有 static factory methods 每次都会返回一个相同 type 的新 EnumSet。

              - 现在，让我们详细讨论一些 static factory methods。

            - Static factory methods

              - `of()`

              - 如果我们想要一个具有相同 dimensions 但不同 identity 的新 box（换句话说，一个相同 type 的 EnumSet），其中包含某些 color constants，我们应该使用 `of()` method，并把所需的 enums 作为 argument 传入。我们可以传入任意数量的 arguments。

              - 注意 `of()` method 如何创建一个相同 dimension（也就是相同 type）但不同 identity 的新 box（因为带有 blue lid 的 box 是一个 enum class，而带有 dark blue lid 的 box 是一个 EnumSet）。

              - ![](../../media/ec4e07b020d2b877c9b8a28659b9780e4b75b897ce06e4bdedf933248bd8b1bf.png)

              - 它在语法上看起来是这样的：

              - 
                ~~~
                EnumSet<BallsColor> colors2 = EnumSet.of(BallsColor.GREEN, BallsColor.BLUE);
                System.out.println(colors2); // [GREEN, BLUE]
                ~~~
                

              - 在本主题的其余部分，每个新的 "box" 都将表示一个新的 EnumSet。另外，把 "the same dimension" 视为与左侧指定的相同 type。

                - `allOf()` 

              - 如果我们需要一个包含 `BallsColor` class 中所有 enums 的新 box，我们可以使用 `allOf()` method 来创建它。这里我们把 enum class 作为 argument 传入。

              - ![](../../media/a57f937aae5084c12a0ebbd46fd17ac45535d7c4d1e1d79680eb0b516380841f.png)

              - 它在语法上看起来是这样的：

              - 
                ~~~
                EnumSet<BallsColor> colorsSet = EnumSet.allOf(BallsColor.class);
                System.out.println(colorsSet); // [RED, GREEN, BLUE, YELLOW, ORANGE]
                
                ~~~
                

                - `noneOf()` 

              - 如果我们想要一个相同 dimension 的空 box，我们可以使用 `noneOf()` method，它本质上会为我们创建一个新的空 box。这里我们把 enum class 作为 argument 传入。

              - ![](../../media/2811b4f98d3103d36a1c19c172340bb8bf072fa56147cd5d77cd57ee967fc9de.png)

              - 在语法上：

              - 
                ~~~
                EnumSet<BallsColor> colorsSet = EnumSet.noneOf(BallsColor.class);
                System.out.println(colorsSet); // []
                ~~~
                

                - `complementOf()` 

              - 假设我们已经有一个名为 `color2` 的 box，其中只有 blue 和 green。要得到一个包含除 `color2` 中颜色之外所有颜色的新 box，我们可以使用 `complementOf()` method。

              - ![](../../media/f2570b2d1bbc86f200cd6ddfecfc9502405a4a4d07d6520f2ad28755367ff67e.png)

              - 在语法上：

              - 
                ~~~
                EnumSet<BallsColor> newColorsSet = EnumSet.complementOf(colors2); // [GREEN, BLUE]
                System.out.println(newColorsSet); // [RED, YELLOW, ORANGE]
                
                ~~~
                

                - `range()` 

              - 这个 method 接受两个 parameters：第一个 enum 和最后一个 enum，并返回一个包含它们之间所有 enums 的 EnumSet，包括指定的这两个。

              - 
                ~~~
                EnumSet<BallsColor> ballsColors = EnumSet.range(BallsColor.RED, BallsColor.YELLOW);
                System.out.println(ballsColors); // [RED, GREEN, BLUE, YELLOW]
                ~~~
                

              - 需要注意的是，EnumSet 的 type 应该与在各种 static factory methods 中传入的 enum const 的 type 相同。EnumSet 实现了 `Set` interface，所以我们可以使用它的所有 operations/methods。

              - 这里有一个 example：

              - 
                ~~~
                enum Status {
                    RECEIVED, PROCESSING, CHECKING, DISPATCHED, PAYMENT_COLLECTION
                }
                
                EnumSet<Status> statuses = EnumSet.range(Status.RECEIVED, Status.DISPATCHED);
                statuses.remove(Status.CHECKING); // true
                statuses.remove(Status.DISPATCHED); // true
                
                statuses.add(Status.CHECKING); 
                
                // Notice how Checking Enum is placed at the correct position 
                // as in Status class in spite of adding it afterwards
                System.out.println(statuses); // [RECEIVED, PROCESSING, CHECKING]
                statuses.contains(Status.PROCESSING); // true
                
                ~~~
                

              - 在 Java 中还有许多其他 operations，你通常可以将它们与 `HashSet` 或 `Set` 一起使用。

              - 如果你留意的话，EnumSet 还教给你几个良好的 design practices，用来创建 flexible 且 maintainable 的 code！

            - RegularEnumSet 和 JumboEnumSet

              - 记住，EnumSet 只是一个 abstract class，这意味着实际的 logic 和 computation 由名为 `RegularEnumSet` 和 `JumboEnumSet` 的 subclasses 实现。

              - ![](../../media/e38e1af13b49b0f8b224a89ef0ff0debe6f6faa50231dff365049574638b34de.png)

              - 区别在于，当传入的 enum 的 size 大于 64 时，会选择 `JumboEnumSet`。`RegularEnumSet` 使用单个 `long` 来表示 bit vector。`long` 元素的每一位代表 enum 的一个值。enum 的第 i 个值将存储在 i-th bit 中，因此很容易知道某个值是否存在。由于 `long` 是 64-bit data type，这个 implementation 最多可以存储 64 个 elements，而 `JumboEnumSet` 使用一个 `long` 类型的 elements 的 array 用于存储。

            - EnumSet 的 Characteristics

              - EnumSet 在内部以 bit vector 表示。它将 bit field 的 end performance 与 enum types 的许多 advantages 结合在一起。

              - 由于上述 implementation，EnumSet 比 HashSet 更快（尽管这并不保证）。

              - EnumSet 不能用于存储除 enums 之外的任何其他 object。同时，你不能存储两个不同 enums 的 instances。

              - EnumSet 不允许 null elements。

              - 它是一个 mutable set。我们可以通过使用 [Collections.unmodifiableSet](https://docs.oracle.com/javase/8/docs/api/java/util/Collections.html#unmodifiableSet-java.util.Set-) 使其变为 immutable。记住 final keyword 不能用于创建 immutable data structure。你可以参考 [这个](https://stackoverflow.com/questions/2420096/what-does-collections-unmodifiableset-do-in-java) StackOverflow question。

            - Conclusion

              - 作为经验法则，如果你想使用一组 enums，除非另有说明，EnumSet 应该是你的首选。内部 implementation 使用 bit arithmetic，这对 enums 来说非常 compact 且 efficient。`EnumSet` class 根据传入的 enums 数量被分成两个 package-private classes。EnumSet 提供 static factory methods 来与它交互。我们可以通过用 Collections.unmodifiableSet 包装它来创建 immutable EnumSet，代价是 performance。一如既往，你可以在文档[这里](https://docs.oracle.com/javase/8/docs/api/java/util/EnumSet.html?msclkid=c9f10891bcdc11ec855e36530e3de813)找到更多关于 EnumSet 的信息。
