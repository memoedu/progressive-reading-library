# Stream pipelines

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Stream pipelines

          - 此时，你已经学习了不同类型的[stream operations](https://hyperskill.org/learn/step/3612)，例如 `filter`、`map` 和 `reduce`。现在是时候开始一起使用这些 operations，并深入了解真正的[stream pipelines](https://hyperskill.org/learn/step/3612)了。从某种意义上说，这个主题的目的是巩固你关于 streams 的知识，并引导你完成更复杂的练习。

          - 关于 stream pipelines 中 operations 的更多内容

            - 通常，production-ready streams 会同时包含多个 operations。可以区分以下几种 operations：

              - filtering：使用 `filter` 或其他 methods 来跳过一些 elements，例如 `skip`、`limit`、`takeWhile` 等等；

              - mapping 或 modifying stream elements：例如，sorting 或 removing duplicates；

              - reducing 或 combining：`reduce`、`max`、`min`、`collect`、`count`、`findAny` 等等。

            - 这并非巧合。这些 operations 组成了许多 information systems 中的标准 data pipeline，而 streams 非常适合模拟它们。

            - 让我们考虑一个包含多个 operations 的 stream 示例。假设有一个名为 `words` 的 strings 列表。我们想统计以 `"JA"` 开头的 words 总数。大小写不重要：`"ja"`、`"jA"` 和 `"Ja"` 也可以。

            - 这是我们的解决方案，使用了 `map`、`filter` 和 `count` operations。

            - 
              ~~~
              List<String> words = List.of("JAR", "Java", "Kotlin", "JDK", "jakarta");
              
              long numberOfWords = words.stream()
                      .map(String::toUpperCase)         // convert all words to upper case
                      .filter(s -> s.startsWith("JA"))  // filter words using a prefix
                      .count();                         // count the suitable words
              
              System.out.println(numberOfWords); // 3
              ~~~
              

            - 下面这张图解释了这个 stream 是如何工作的：

            - ![](../../media/403489e051beb5a8d21562c0a8d911dc3f9d79d6709f22e15dce780b6346a8f8.png)

            - 如果你使用 **IntelliJ IDEA** 作为主要 IDE，并且想要可视化 stream pipelines，你可以[阅读这篇文章](https://www.jetbrains.com/help/idea/analyze-java-stream-operations.html)。

            - 很明显，结果是 3，因为列表中只包含三个合适的 words（`"JAR"`、`"Java"`、`"jakarta"`）。

          - 执行顺序

            - 但在上一个示例中还有一个不太明显的地方：这个 stream 中 operations 的顺序。看起来 `filter` operation 只有在 `map` operation 将所有 elements 转换为大写之后才会被调用。但这并不总是成立。我们可以通过添加 `peek` operation 来打印 stream 的中间 elements，亲自验证这一点。

            - [正如 Javadoc 所说](https://docs.oracle.com/javase/8/docs/api/java/util/stream/Stream.html#peek-java.util.function.Consumer-)，`peek` method 的存在主要是为了支持 debugging，在 debugging 中你想看到 elements 流经 pipeline 中某个特定点时的样子。debugging 完成后不要忘记移除它。

            - 在 `filter` 之前和之后添加 `peek` operation 后，stream 将如下所示：

            - 
              ~~~
              long numberOfWords = words.stream()
                      .map(String::toUpperCase)
                      .peek(System.out::println)
                      .filter(s -> s.startsWith("JA"))
                      .peek(System.out::println)
                      .count();
              ~~~
              

            - 下面是它的输出：

            - 
              ~~~
              JAR
              JAR
              JAVA
              JAVA
              KOTLIN
              JDK
              JAKARTA
              JAKARTA
              ~~~
              

            - 这个输出实际上意味着，`filter` operation 是在 element 被 mapped 之后立即应用于该 element 的。

            - 不要试图预测复杂 stream 中 operations 的顺序。取决于这些 operations，由于内部 stream optimization，实际执行顺序可能与预期略有不同。关键在于，无论执行顺序如何，stream 都会产生结果。

          - 带有 custom classes 的 Streams

            - 在真实情况下，streams 经常处理专门为程序设计的 custom classes。

            - 让我们假设我们有一个 `Event` class，它表示一个 public event，例如一个 conference、一个 film premiere 或一个 concert。它有两个 fields：

              - `beginning`（`LocalDate`）是 event 发生时的 date；

              - `name`（`String`）是 event 的 name（例如，`"JavaOne – 2017"`）。

            - 此外，这个 class 为每个 field 都有名称对应的 getters 和 setters。

            - 我们还有一个名为 `events` 的 instances 的 list。

            - 让我们找出从 **December 30** 到 **December 31, 2017**（含端点）之间发生的所有 events 的 names。

            - 
              ~~~
              LocalDate after = LocalDate.of(2017, 12, 29);
              LocalDate before = LocalDate.of(2018, 1, 1);
                      
              List<String> suitableEvents = events.stream()
                      .filter(e -> e.getBeginning().isAfter(after) && e.getBeginning().isBefore(before))
                      .map(Event::getName)
                      .collect(Collectors.toList());
              ~~~
              

            - 上面的代码找出所有合适 events 的 names，并将它们收集到一个新的 strings 的 list 中。map methods 允许我们从 `Event` objects 过渡到 `String` objects。

          - Mapping 和 reducing functions

            - 由于 functions 被表示为某些 classes 的 objects，我们可以像处理常规 stream elements 一样对它们进行 `map` 和 `reduce`。

            - 例如，我们有一个 integer predicates 的 collection。让我们使用一个 map operator 对每个 predicate 进行 negate，然后使用一个 reduce operator 将所有 predicates conjunct 成一个。

            - 
              ~~~
              public static IntPredicate negateEachAndConjunctAll(Collection<IntPredicate> predicates) {
                  return predicates.stream()
                          .map(IntPredicate::negate)
                          .reduce(n -> true, IntPredicate::and);
              }
              ~~~
              

            - 在这个例子中，`map` 对 stream 中的每个 predicate 进行 negate，然后 `reduce` 将所有 predicates conjunct 成一个。reducing 的 **initial value**（seed）是一个始终为 `true` 的 predicate，因为它是 conjunction 的 neutral value。

            - 因此，输入的 predicates `P1(x), P2(x), ..., Pn(x)` 将被 reduce 成一个 predicate `Q(x) = not P1(x) and not P2(x) and ... and not Pn(x)`。当然，这不是应用 streams 最常见的方式，但值得知道这种用法也是可能的。

          - 结论

            - 正如你所见，stream pipelines 允许编写简短且可读的代码来执行各种 evaluations。可以在单个强大的 stream 中组合许多不同的 operations。请记住，执行 operation 的顺序由 stream 本身决定。不要试图以任何方式影响它。
