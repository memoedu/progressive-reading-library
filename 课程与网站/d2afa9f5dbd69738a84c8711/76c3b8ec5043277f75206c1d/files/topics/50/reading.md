# Functional data processing with streams

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Functional data processing with streams

          - 你已经知道如何使用 loops 和 collections 来处理 sequences of objects。然而，这种方法由于 mutable variables 和复杂的 looping logic 而相当 error-prone。它还可能使你的代码 less readable，从而导致其进一步开发的 complications。

          - Java 8 给了我们一个名为 **Stream API** 的新工具，它提供了一种 <u>functional approach</u> 来处理 collections of objects。通过使用 Stream API，程序员不需要编写 explicit loops，因为每个 stream 都有一个内部的 optimized loop。Streams 让我们能够专注于“**what should the code do?**”而不是“**how should the code do it?**”这个问题。此外，这种方法使 parallelizing 变得容易。

          - 在本主题中，你将学习这个新的 [data processing](https://hyperskill.org/learn/step/3582) concept 的基础知识，并了解如何创建 streams 以及可以对它们执行哪些 operations。

          - streams 的基本概念

            - 在某种意义上，一个 **stream** 可能会让我们联想到一个 collection。但它实际上并不存储 elements。相反，它从 **source**（例如一个 collection、一个 generator function、一个 file、一个 I/O channel、另一个 stream 或其他东西）传递 elements，然后通过使用组合成单个 pipeline 的一系列 predefined operations 来处理这些 elements。

            - ![](../../media/4f136ebc8d9a536e99977d88773aedc7a5bd11213275dbdcdfbece2e2818e539.png)

            - 使用一个 stream 有三个阶段：

              - 从 source 获取 stream。

              - 对 stream 执行 [intermediate operations](https://hyperskill.org/learn/step/3582) 以处理 data。

              - 执行一个 [terminal operation](https://hyperskill.org/learn/step/3582) 以产生一个 result。

            - It is important that a stream always has only a single terminal operation and an arbitrary number of intermediate operations. We will learn the main differences between them later in this topic.

            - 现在你已经了解了 streams 的基本概念，是时候看看一些代码了！

          - 一个 loop 与一个 stream 的示例

            - 所有与 streams 相关的 classes 都位于 `java.util.stream` package 中。有几个常见的 stream classes：`Stream<T>`、`IntStream`、`LongStream` 和 `DoubleStream`。generic stream 处理 [reference types](https://hyperskill.org/learn/step/3582)，其他的则处理相应的 [primitive types](https://hyperskill.org/learn/step/3582)。在本主题中，我们只考虑 generic stream。

            - 让我们考虑一个简单的例子。假设我们有一个 numbers 的 list，我们想 count 大于 `5` 的 numbers：

            - 
              ~~~
              List<Integer> numbers = List.of(1, 4, 7, 6, 2, 9, 7, 8);
              ~~~
              

            - 一种“传统”的做法是编写如下所示的 loop：

            - 
              ~~~
              long count = 0;
              for (int number : numbers) {
                  if (number > 5) {
                      count++;
                  }
              }
              System.out.println(count); // 5
              ~~~
              

            - 这段代码打印“5”，因为初始 list 只包含五个大于 5 的 numbers（7、6、9、7、8）。

            - 带有 filtering condition 的 loop 是编程中常用的构造。通过使用 stream 重写这段代码可以简化它：

            - 
              ~~~
              long count = numbers.stream()
                      .filter(number -> number > 5)
                      .count(); // 5
              ~~~
              

            - 这里我们从 `numbers` list 获取一个 stream，然后通过使用 predicate lambda expression 对其 elements 进行 filter，然后 count 满足条件的 numbers。尽管这段代码产生相同的结果，但它更易于阅读和修改。例如，我们可以轻松地将其改为跳过 list 中的前四个 numbers。

            - 
              ~~~
              long count = numbers.stream()
                      .skip(4)  // skip 1, 4, 7, 6
                      .filter(number -> number > 5)
                      .count();  // 3
              ~~~
              

            - 看看这有多简单！我们只需在 stream 上调用另一个 operation 就能让它工作。在使用 loop 时执行相同的修改会更困难。

            - The processing of a stream is performed as a chain of method calls separated by dots with a single terminal operation. To improve readability it is recommended to put each call on a new line if the stream contains more than one operation.

            - 现在你对 streams 在代码中的样子有了一个概念。让我们详细看看它们的方法。

          - 创建 streams

            - 有很多方式可以创建 stream，包括使用 list、set、string、array 等作为 source。

            - 1) 创建 stream 最常见的方式是从一个 collection 中获取它。任何 collection 都有 `stream()` 用于此目的的 method。

            - 
              ~~~
              List<Integer> famousNumbers = List.of(0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55);
              Stream<Integer> numbersStream = famousNumbers.stream();
              
              Set<String> usefulConcepts = Set.of("functions", "lazy", "immutability");
              Stream<String> conceptsStream = usefulConcepts.stream();
              ~~~
              

            - 2) 也可以从 array 获得 stream：

            - 
              ~~~
              Stream<Double> doubleStream = Arrays.stream(new Double[]{ 1.01, 1d, 0.99, 1.02, 1d, 0.99 });
              ~~~
              

            - 3) 或直接从一些 values 获得：

            - 
              ~~~
              Stream<String> persons = Stream.of("John", "Demetra", "Cleopatra");
              ~~~
              

            - 4) 或将其他 streams concatenate 在一起：

            - 
              ~~~
              Stream<String> stream1 = Stream.of(/* some values */);
              Stream<String> stream2 = Stream.of(/* some values */);
              Stream<String> resultStream = Stream.concat(stream1, stream2);
              ~~~
              

            - 5) 有一些方式可以创建 empty streams（可用作方法的 [return values](https://hyperskill.org/learn/step/3582)）：

            - 
              ~~~
              Stream<Integer> empty1 = Stream.of();
              Stream<Integer> empty2 = Stream.empty();
              ~~~
              

            - 还有其他方法可以从不同来源创建 streams：从 file、从 I/O stream 等。我们将在相关主题中考虑其中一些。本主题的目的是给你一个介绍，而不是列出所有现有的方法。

          - stream operations 的分组

            - 所有 [stream operations](https://hyperskill.org/learn/step/3582) 分为两组：**intermediate** 和 **terminal** operations。

              - **Intermediate operations** 在 invoking 时不会立即 evaluated。它们只是返回新的 streams，以便在其上调用下一个 operations。这类 operations 被称为 **lazy**，因为它们实际上不做任何有用的事。

              - **Terminal operations** 开始对 stream 进行所有 evaluations，以产生一个 result 或产生一个 side effect。正如我们之前提到的，一个 stream 始终只有一个 terminal operation。

            - Once a terminal operation has been evaluated, it is impossible to reuse the stream again. If you try doing that the program will throw `IllegalStateException`.

            - Streams 提供了大量要在 elements 上执行的 operations。学会它们的唯一方法是通过良好的练习。这就是为什么我们每组只给你一小部分 operations。其他 operations 将在后续主题中考虑。

            - **Intermediate operations**

              - `filter` 返回一个新的 stream，其中包含匹配 **predicate** 的 elements；

              - `limit` 返回一个新的 stream，它由这个 stream 的前 `n` 个 elements 组成；

              - `skip` 返回一个新的 stream，不包含这个 stream 的前 `n` 个 elements；

              - `distinct` 返回一个新的 stream，根据 `equals` 的结果仅由 unique elements 组成；

              - `sorted` 返回一个新的 stream，其中包含根据 natural order 或给定的 **comparator** sorted 的 elements；

              - `peek` 返回相同的 elements stream，但允许观察 stream 的当前 elements 以进行 debugging；

              - `map` 返回一个新的 stream，它由通过 applying 一个 function 获得的 elements 组成（即 transforming 每个 element）。

            - **Terminal operations**

              - `count` 将 stream 中的 elements 数量作为 `long` value 返回；

              - `max` / `min` 根据给定的 comparator 返回 stream 的 `Optional` maximum/minimum element；

              - `reduce` 将 stream 中的 values 合并为单个 value（an aggregate value）；

              - `findFirst` / `findAny` 将 stream 的 first / any element 作为 `Optional` 返回；

              - 如果至少有一个 element matches 一个 predicate，则 `anyMatch` 返回 `true`（另见：`allMatch`、`noneMatch`）；

              - `forEach` 接收一个 **consumer** 并将其 applies 到 stream 的每个 element（例如打印它）；

              - `collect` 返回 stream 中 values 的 collection；

              - `toArray` 返回 stream 中 values 的 array。

            - 诸如 `filter`、`map`、`reduce`、`forEach`、`anyMatch` 以及其他一些这样的 operations（methods）被称为 **[higher-order functions](https://hyperskill.org/learn/step/3582)**，因为它们将其他 functions 作为 arguments 接收。

            - Some terminal operations return an `Optional` because the stream can be empty and you need to specify a default value or an action if it is empty.

          - 一个示例

            - 作为示例，让我们使用 stream operations 以大写形式打印所有不重复的公司名称。

            - 
              ~~~
              List<String> companies = List.of(
                      "Google", "Amazon", "Samsung",
                      "GOOGLE", "amazon", "Oracle"
              );
              
              companies.stream()
                      .map(String::toUpperCase) // transform each name to the upper case
                      .distinct() // intermediate operation: keep only unique words
                      .forEach(System.out::println); // print every company
              ~~~
              

            - 这里我们使用两个 intermediate operations（`map` 和 `distinct`）以及一个 terminal operation `forEach`。

            - 正如我们所预期的，这段代码只打印唯一的公司名称：

            - 
              ~~~
              GOOGLE
              AMAZON
              SAMSUNG
              ORACLE
              ~~~
              

            - Using method references (like `String::toUpperCase` or `System.out::println`) makes your stream-based code even more readable than using lambda expressions. It is recommended to use this way or small single-line lambda expressions rather than complex long-body lambda expressions.

          - 结论

            - Stream API 通过将复杂逻辑分离为一系列定义良好的 operations（"stages"）来使数据处理更容易。这样的代码比使用经典 loops 和 mutable states 的代码更容易阅读和修改。

            - 在本主题末尾，有几点你应该记住：

              - 可以通过调用 `stream()` method 从任何 collection 创建一个 stream；

              - operations 有两种类型：intermediate 和 terminal；

              - 一个 intermediate operation 只是返回一个新的 stream；

              - 一个 terminal operation 会启动 evaluation process；

              - 不可能 reuse 一个已经被 evaluated 一次的 stream；

              - 有许多 methods 用于 processing streams，其中一些把 functions 作为 arguments。

            - 在解决问题时，总是可以在 documentation 或 IDE 中的 tips 里找到更多信息。
