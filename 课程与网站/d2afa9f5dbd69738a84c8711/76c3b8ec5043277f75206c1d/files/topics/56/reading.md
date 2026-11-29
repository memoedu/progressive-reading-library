# Reduction methods

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Reduction methods

          - 在处理 Java 中的 collections 时，你常常会面临这样的挑战：将所有 collection elements 归约为一个单一结果。这类问题的例子包括：在 accounts 的 collection 中找出 money 金额最大的 bank account，或者将 account transaction values 归约为 transferred money 的 total amount。Java Stream API 提供了若干 *terminal* operations，使我们能够以函数式方式解决这个问题。这些 operations 组合 stream elements 并返回一个单一值。

          - reduce operation

            - `reduce` 是 `Stream` class 的一个 method，它将 stream 的 elements 组合成一个 *single value*。结果可以是 [primitive type](https://hyperskill.org/learn/step/3569) 的值，也可以是一个 complex object。

            - ![](../../media/f022acc98aca718359e0eaf24dfd92a980cf26b1954dda600881bd94695be405.png)

            - 注意，`reduce` 是一个 terminal operation，这意味着它从 stream 开始所有 evaluations 并产生一个最终结果。

            - 让我们考虑 Java Stream API `reduce` operation 的两种最常见用法：

            - 1) 在最简单的情况下，`reduce` method 接受一个双参数的 **accumulator** function。accumulator 的第一个 argument 是 reduction 的 partial result，而第二个是 stream 的下一个 element。accumulator 应返回一个 reduction value，该值将被赋给 partial result。让我们考虑以下 transactional values 列表：

            - 
              ~~~
              List<Integer> transactions = List.of(20, 40, -60, 5);
              ~~~
              

            - 现在我们使用 `reduce` operation 将所有 transaction values 求和，以得到 transferred money 的 total amount：

            - 
              ~~~
              transactions.stream().reduce((sum, transaction) -> sum + transaction);
              ~~~
              

            - 在 reduction 的第一次 iteration 中，`sum` argument 等于 stream 的第一个 element，其值为 20。`transaction` argument 表示 stream 的下一个 element，其值为 40。第一次 iteration 之后，`sum` 累积 `transaction` argument 的当前值，它将等于 20 + 40 = 60。在下表中你可以看到每次 iteration 时 `sum` 和 `transaction` arguments 的值：

            - ![](../../media/c6174794c6392c52f16cb97ff0e7b596b698c375a7501de9274c1adac5bed9b8.png)

            - 接受 accumulator function 的 `reduce` operation 返回 `Optional` type。在上面的例子中，`reduce` method 返回一个 container `Optional<Integer>`，其中包含一个 `Integer` value，值为 5。

            - 2) 另一种 `reduce` implementation 有一个额外参数：identity value 或 seed。**identity** value 表示 [reduction operation](https://hyperskill.org/learn/step/3569) 的初始值。让我们使用 `identity` argument 重写之前的例子：

            - 
              ~~~
              transactions.stream().reduce(0, (sum, transaction) -> sum + transaction);
              ~~~
              

            - 现在，partial result `sum` 的初始值是 0，`transaction` element 的初始值是 20。

            - 注意，如果 `reduce` method 同时接受 identity value 和 accumulator function，它将返回一个 primitive type 或一个 object，而不是一个 `Optional` container。如果 stream 为空，`reduce` operation 将返回 identity value。

          - 其他 reduction operations

            - 虽然 `reduce` 是一个 general-purpose operation，但 Stream API 提供了许多特定的 reduction operations，例如 `sum`、`min`、`max` 等。与 `reduce` operation 类似，它们是产生单一值的 [terminal operations](https://hyperskill.org/learn/step/3569)。让我们考虑一个 generic stream 的例子，假设我们需要从给定的 balances 列表中找出 maximum value。我们可以通过使用 reduce operation 来实现：

            - 
              ~~~
              transactions.stream().reduce((t1, t2) -> t2 > t1 ? t2 : t1)
              ~~~
              

            - 上面的代码将 partial result `t1` 与 stream 的下一个 element `t2` 进行比较，如果 `t2` 在数值上大于 `t1`，则将 `t2` 的值赋给 `t1`。我们可以使用 `max` method 以更优雅的方式得到相同的结果：

            - 
              ~~~
              transactions.stream().max(Integer::compareTo);
              ~~~
              

            - 你可能注意到，`Stream<T>` class 的 method `max` 接受一个 comparison function，以便在 stream elements 中找出 maximum element，因为我们需要指定如何精确地比较 generic types。与 generic streams 不同，primitive-specialized streams（例如 `IntStream` 或 `LongStream`）已经“知道”其 elements 的 type。这就是为什么它们的 `max` 和 `min` functions 不需要任何 comparison function：

            - 
              ~~~
              IntStream.of(20, 40, -60, 5).max();
              ~~~
              

            - 由于 type awareness，primitive-specialized streams 具有数值特化的 functions，例如 `average` 和 `sum`，这些是 generic streams 无法提供的。

          - 结论

            - `reduce` 是一个 terminal operation，它通过组合 stream elements 产生一个单一值结果。它可以只接受一个 accumulator function，也可以与 identity value 结合使用。accumulator function 接受两个 arguments：一个 partial result 和 stream 的下一个 element。如果提供了 identity value，则 partial result 的初始值将等于该值。否则，partial result 的初始值将等于 stream 的第一个 element。除了 `reduce` 之外，primitive-specialized streams 还提供更多依赖于 numeric type 的 reduction operations。
