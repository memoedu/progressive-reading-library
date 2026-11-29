# Streams of primitives

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Streams of primitives

          - 这个 generic `Stream<T>` class 用于 process 总是由 [reference types](https://hyperskill.org/learn/step/8407) 表示的 objects。例如，要处理 integers，可以创建 `Stream<Integer>`，它把 primitive `int` 包装进 `Integer` class。但这不是处理 integers 的高效方式，因为它需要额外的 wrapper objects。幸运的是，有三种 primitive specialized types，称为 `IntStream`、`LongStream` 和 `DoubleStream`，它们可以有效地 process primitive values，而无需额外的 boxing。

          - 没有 `CharStream`、`ByteStream`、`ShortStream`、`FloatStream` 和 `BooleanStream`。

          - 创建 primitive-type streams

            - 有很多方式可以创建 [primitive-type streams](https://hyperskill.org/learn/step/8407)。其中一些方式适用于所有 streams，而另一些则不适用。

              - 在 `of` method 中传入 elements：

            - 
              ~~~
              IntStream ints = IntStream.of(1, 2, 3);
              LongStream longs = LongStream.of(1, 2, 3);
              DoubleStream doubles = DoubleStream.of(12.2, 18.1);
              ~~~
              

            - 这看起来与 collections 非常相似。也可以调用 `IntStream.of()` 或 `IntStream.empty()` 来创建 empty stream。

              - 从 primitives 的 array 创建：

            - 
              ~~~
              IntStream numbers = Arrays.stream(new int[]{1, 2, 3});
              ~~~
              

            - 这种方式适用于所有类型的 primitive specialized streams。也可以指定 `start`（inclusive）和 `end`（exclusive）位置，仅从 subarray 创建 stream。

              - 对于 `IntStream` 和 `LongStream`，可以调用 `range()` 和 `rangeClosed()` 从 ranges 创建 streams。

            - 
              ~~~
              IntStream numbers = IntStream.range(10, 15); // from 10 (incl) to 15 (excl)
              LongStream longs = LongStream.rangeClosed(1_000_000, 2_000_000); // it includes both borders
              ~~~
              

            - 区别在于 method `rangeClosed` 包含其 upper bound，而 `range` 不包含。

              - 从 string 获取 `IntStream`：

            - 
              ~~~
              IntStream stream = "aibohphobia".chars(); // It returns an IntStream!
              ~~~
              

            - 这只适用于 `IntStream`，因为 characters 可以表示为 `int`。

            - 创建 [primitive type](https://hyperskill.org/learn/step/8407) streams 的其他方式与 generic streams 相同：`generate`、`iterate`、`concat` 等等。下面是一个用十个随机数生成 `DoubleStream` 并打印它们的示例：

            - 
              ~~~
              DoubleStream.generate(Math::random)
                      .limit(10)
                      .forEach(System.out::println);
              ~~~
              

            - 现在让我们看看一些针对 primitive streams 的 operations。

          - Additional operations

            - primitive streams 拥有与 generic streams 完全相同的 methods，但它们的 methods 接受 primitive specialized functions 作为 arguments。例如，`IntStream` 的 `forEach` method 接受 `IntConsumer`，而不接受 `Consumer<Integer>`。幸运的是，这并不影响 streams 的可能性。

            - 还有一些额外的 aggregating operations，例如 `min`、`max`、`average` 和 `sum`。前三个返回一个 optional object，它表示一个结果或什么都没有，因为初始 stream 可能为空。

            - 注意，实际上 `Stream<T>` 也提供 `min` 和 `max`，但它的 methods 需要 comparator 作为 argument。

            - 以下代码演示了这些 methods：

            - 
              ~~~
              int[] numbers = { 10, 11, 25, 14, 22, 21, 18 };
              
              int max = IntStream.of(numbers).max().getAsInt();
              System.out.println(max); // 25
              
              int min = IntStream.of(numbers).min().getAsInt();
              System.out.println(min); // 10
              
              double avg = IntStream.of(numbers).average().orElse(0.0);
              System.out.println(avg); // 17.2857...
              
              int sum = IntStream.of(numbers).sum();
              System.out.println(sum); // 121
              ~~~
              

            - 也可以使用一次 `summaryStatistics` method 的调用同时计算这些 aggregates。

            - 
              ~~~
              IntSummaryStatistics stat = IntStream.rangeClosed(1, 55_555).summaryStatistics();
              
              System.out.println(String.format("Count: %d, Min: %d, Max: %d, Avg: %.1f",
                      stat.getCount(), stat.getMin(), stat.getMax(), stat.getAverage()));
              ~~~
              

            - 这里是结果：

            - 
              ~~~
              Count: 55555, Min: 1, Max: 55555, Avg: 27778.0
              ~~~
              

            - 哇！而且这里没有 loops。

          - Transforming streams

            - 你可以对 primitive-type streams 执行各种 transformations。

              - **将一个 primitive type stream 转换为另一个**，使用 `asDoubleStream()` 表示 `IntStream` 和 `LongStream`，或仅使用 `asLongStream()` 表示 `IntStream`。

            - 这里有一个示例，将一个 stream of integers 转换为一个 stream of doubles：

            - 
              ~~~
              IntStream.of(1, 2, 3, 4)
                      .asDoubleStream()
                      .forEach(System.out::println); // it prints doubles 1.0, 2.0, ...
              ~~~
              

              - **将一个 primitive-type stream 转换为一个 generalized stream**，使用 `boxed()` 方法（即 `IntStream` → `Stream<Integer>`）。所有 primitive-type streams 都有这个。

            - 
              ~~~
              Stream<Integer> streamOfNumbers = IntStream.range(1, 10).boxed();
              ~~~
              

              - **将一个 generalized stream 转换为一个 stream of primitives** 可以通过调用 `mapToInt()`、`mapToLong()` 或 `mapToDouble()` 方法之一来完成，以 `i -> i` [lambda expression](https://hyperskill.org/learn/step/8407) 作为参数：

            - 
              ~~~
              List<Integer> numbers = List.of(1, 5, 9);
              int sum = numbers.stream().mapToInt(i -> i).sum(); // 15
              ~~~
              

            - 当你想要调用其中一个 primitive stream methods 时，这可能特别有用。

          - Conclusion

            - 我们已经考虑了三个 primitive specialized streams，它们与 generalized stream 相似，但具有一些 features：

              - 它们的方法将 primitive specialized functions 作为参数；

              - 它们有额外的方法，例如 `range`、`sum`、`average`、`summaryStatistics` 以及其他一些；

              - 它们具有 performance benefits，因为不需要执行 boxing/unboxing operations；

              - 它们可以被转换为一个 generalized stream，反之亦然。
