# Parallel streams

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Parallel streams

          - **the Stream API** 和 functional programming 最大的 features 之一，就是能够轻松地为 parallel [data processing](https://hyperskill.org/learn/step/8419) 编写清晰的代码。无需手动创建 threads、检查代码是否 well-synchronized，也无需 invoke `wait`/`notify` methods。所有这些事情都在 [parallel streams](https://hyperskill.org/learn/step/8419) 内部自动执行。

          - 在底层，parallel streams 使用一个在 Java 7 中引入的 `ForkJoinPool` 来 manage parallel executions。

          - 在本主题中，你将学习如何 create 和 use parallel streams，并了解它们的 performance 以及一些相关的 caveats。

          - Creating parallel streams

            - 有几种简单的方法可以 create parallel streams：

              - invoke 一个 collection 的 `parallelStream()` method，而不是 `stream()`：

            - 
              ~~~
              List<String> languages = List.of("java", "scala", "kotlin", "C#");
              
              List<String> jvmLanguages = languages.parallelStream()
                      .filter(lang -> !Objects.equals(lang, "C#"))
                      .collect(Collectors.toList());
              
              System.out.print(jvmLanguages); // [java, scala, kotlin]
              ~~~
              

              - 使用 `parallel()` method 将一个已有的 stream transform 为 parallel stream：

            - 
              ~~~
              long sum = LongStream
                      .rangeClosed(1, 1_000_000)
                      .parallel()
                      .sum();
              
              System.out.println(sum); // 500000500000
              ~~~
              

            - 这个例子展示的并不是计算这个 sequence 之和的最佳方式，但这只是 parallel streams 的一个示例。最好使用 arithmetic progression 中 n terms 之和的 formula。

            - 如你所见，尽管我们使用了 parallel streams，但所有用于处理它们的代码都与之前相同。

            - 还有两个用于处理 parallel streams 的额外 methods：

              - 如果这个 stream 是 parallel，`isParallel()` 返回 `true`，否则返回 `false`；

              - `sequential()` 返回一个等价的 [sequential](https://hyperskill.org/learn/step/8419) stream。

            - 重要的是，任何 stream 要么是 **parallel**，要么是 **sequential**。mixed mode 是不可能的。如果一个 [stream pipeline](https://hyperskill.org/learn/step/8419) 同时 calls `parallel()` 和 `sequential()` methods，则最后一次 call 生效。

          - Performance of parallel streams

            - 让一个 stream 变为 parallel 真的很容易。但我们是否应该总是这样做呢？并非如此。

            - **parallel stream** 并不总是比等价的 sequential stream 更快。

            - 有许多因素会显著影响 parallel stream 的 performance。

              - **Size of data.** data 的 size 越大 → speedup 越大。

              - **Boxing/Unboxing.** Primitive values 比 boxed values 处理得更快。

              - **The number of cores available at runtime.** 可用的 cores 越多 → speedup 越大。

              - **Cost per element processing。** 每个 element 被处理的时间越长 → parallelization 就越 efficient。但不建议用 parallel stream 来执行过长的 operations（例如 network connections）。所以这是一种 trade-off。

              - **数据源的类型。** 通常，初始数据源是一个 collection。把 collection 拆分成 parts 越容易 → speedup 就越大。例如，regular arrays、`ArrayList` 和 `IntStream.range` 是适合 data splitting 的好来源，因为它们支持 random access。其他的，比如 `LinkedList` 和 `Stream.iterate`，则是 data splitting 的糟糕来源。

              - **操作的类型：stateless 还是 stateful**。Stateless operations（例如 `filter` 和 `map`）比 stateful operations（例如 `distinct`、`sorted`、`limit`）更适合 parallel processing。基于元素顺序的 operations 尤其难以 parallelizing。但并不总是能够避免它们。

            - 当然，所列出的因素只给我们一个近似的估计，也就是一些参考点。在开发真实应用时，你需要进行一些 measurements，来决定是否使用 parallel streams。另一个重要的问题是“***你准备好为这些 streams 花费额外的 server threads 了吗？”***。

          - parallel streams 的一些注意事项

            - 除了 parallel streams 并不总能提升 performance（有时还会降低它）之外，parallel 和 sequential streams 的行为还有一些差异，你在使用它们之前需要理解这些差异。

            - 如果你知道 parallel streams 的其他注意事项，请把它们写进 comments。

          - reduce method 及其初始值

            - 假设你想计算数字之和，并把 100 加到结果上。使用 sequential stream 时，你只需把 100 设为 `reduce()` method 的初始值（seed）：

            - 
              ~~~
              int result = numbers.stream().reduce(100, Integer::sum);
              ~~~
              

            - 这段代码产生的结果与下面相同：

            - 
              ~~~
              int result = numbers.stream().reduce(0, Integer::sum) + 100;
              ~~~
              

            - 但使用 parallel stream 时，第一段代码会产生一个*奇怪的结果*。原因是你的 dataset 会被拆分成若干部分，而值 100 会被加到每一部分上。

            - 使用 parallel stream 时，在 `reduce` method 中只使用 neutral element（求和用 0，乘法用 1，等等）作为初始值。对 sequential streams 也最好这样做。

          - forEach method 与元素顺序

            - 给定一个有序的数字列表 `1, 2, ..., 10`。我们想用 streams 处理并打印列表中的每个数字。

            - 这是一个 sequential stream：

            - 
              ~~~
              sortedNumbers.stream()
                      .map(Function.identity()) // some processing
                      .forEach(n -> System.out.print(n + " "));
              ~~~
              

            - 输出是：

            - 
              ~~~
              1 2 3 4 5 6 7 8 9 10 
              ~~~
              

            - 这是一个 parallel stream：

            - 
              ~~~
              sortedNumbers.parallelStream()
                      .map(Function.identity()) // some processing
                      .forEach(n -> System.out.print(n + " "));
              ~~~
              

            - 输出：

            - 
              ~~~
              6 7 9 10 8 3 4 1 5 2 
              ~~~
              

            - 哎呀..！`forEach` method 与 parallel streams 一起使用时破坏了顺序。

            - 如果我们用 `forEachOrdered` method 重写这段代码，代码就会按我们预期的方式工作：

            - 
              ~~~
              sortedNumbers.parallelStream()
                      .map(Function.identity()) // some processing
                      .forEachOrdered(n -> System.out.print(n + " "));
              ~~~
              

            - 这个 output：

            - 
              ~~~
              1 2 3 4 5 6 7 8 9 10 
              ~~~
              

            - 这没问题。

            - 当使用一个 parallel stream 时，如果 elements 的 order 对你很重要，就使用 `forEachOrdered` 而不是 `forEach`。但同时，这会减少来自 parallelization 的 speedup。

          - Empty lists 与 elements 的 order

            - 你可能以为关于 elements 的 order 已经没有更多问题了。但事实并非如此：order 和 parallelization 不是朋友。

            - 让我们假设，我们想从一个由两个 concatenated streams 组成的 parallel stream 中 extract 前三个 even numbers。

            - 
              ~~~
              // create a filled list of integers
              List<Integer> numbers = List.of(1, 2, 3, 4, 5, 6, 7, 8, 9, 10);
              
              // create an empty list
              List<Integer> emptyList = List.of();
              ~~~
              

            - 这里是对两个 lists 的 concatenation 和 processing。

            - 
              ~~~
              Stream.concat(numbers.stream(), emptyList.stream())
                      .parallel()
                      .filter(x -> x % 2 == 0)
                      .limit(3)
                      .forEachOrdered((n) -> System.out.print(n + " "));
              ~~~
              

            - 这个 output：

            - 
              ~~~
              2 4 6
              
              ~~~
              

            - 这没问题。

            - 但如果我们使用 `Collections.emptyList()` 创建一个 empty list，那么我们总会得到不同的 output。
              
              这个 output：

            - 
              ~~~
              2 4 10
              ~~~
              

            - 哎呀..！

            - 原因是 `Collections.emptyList()` 不会报告它的 ordering，并且这个 stream 无法正确地使用 `forEachOrdered` method。

            - 只是一条一般但重要的建议：要小心 parallel streams 中 elements 的 order。你可能会在最不可预测的地方遇到麻烦。

          - 我应该使用 parallel streams 吗？

            - **The Stream API** 让开始使用 parallel streams 变得非常容易。但它们并不总是比等价的 sequential streams 更快，因为它们的 performance 取决于许多因素，包括 data 的 volume、hardware 以及所使用的 operations。同时，不在现实中执行 measurements 就很难预测 speedup。此外，使用 parallel stream 时还有一些可能的 caveats，尤其是与其 elements 的 order 相关的。

            - 因此，你必须绝对确定在你的情况下为什么需要 parallel streams。如果有足够的 resources，或者所执行的 operations 很简单，那么使用 sequential streams 可能更好。但如果你已经获得了可测量的稳定 speedup，你可以尝试使用 parallel streams。
