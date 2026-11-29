# Infinite streams

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Infinite streams

          - Java 中的 Collections 总是有有限数量的 elements，因为计算机的内存是有限的。然而，Stream API 允许我们对 elements 的 [infinite streams](https://hyperskill.org/learn/step/10180) 进行操作。这之所以可能，是因为 streams 的 lazy nature：创建一个 infinite stream 是一个 intermediate operation，所以它实际上不会创建 elements，直到一个 terminal operation 被执行。此时假定这个 stream 已经变成 finite。

          - 在本主题中，我们将学习如何通过使用 `generate` 和 `iterate` 方法来创建 infinite streams，以及它们可以如何被使用。

          - 生成一个 objects 的 stream

            - 我们考虑的第一个方法是 `generate`。它接受一个 **supplier function**，该函数产生一个将成为这个 stream 一部分的 object。

            - 
              ~~~
              Stream<T> generate(Supplier<T> supplier)
              ~~~
              

            - 在下面的例子中，我们通过使用对 `Math` 类的 `random` 方法的引用来创建一个 random numbers 的 infinite stream。

            - 
              ~~~
              Stream<Double> randomNumbers = Stream.generate(Math::random);
              ~~~
              

            - 这个 supplier function 也可以是一个类的 constructor：

            - 
              ~~~
              Stream<User> userStream = Stream.generate(User::new);
              ~~~
              

            - 它使用其 no-argument constructor 生成一个 `User` objects 的 stream。

            - 取决于这个 **supplier function** 如何工作，这样一个 stream 的所有 elements 可能不同，也可能相同。

            - 但为什么我们不尝试通过使用 `forEach` 方法来打印一个 infinite stream 的 elements 呢？嗯，这不是个好主意。你的计算机根本没有足够的内存来做这件事。

            - No matter how you've created an infinite stream you have to make it finite by using `limit` before invoking a [terminal operation](https://hyperskill.org/learn/step/10180) or to invoke only special kinds of terminal operations like `findFirst` / `findAny` that does not try to generate all the elements in the infinite stream.

            - 在下面的例子中，我们创建一个 infinite stream，并只从中取前五个 elements：

            - 
              ~~~
              Stream.generate(Math::random)
                      .limit(5) // don't miss it
                      .forEach(System.out::println);
              
              ~~~
              

            - 它生成并打印五个 random numbers。你的输出可能如下所示：

            - 
              ~~~
              0.9700910364529439
              0.04347176223398197
              0.2887419669771004
              0.32376617731162183
              0.22532773260604255
              ~~~
              

            - 当然，我们也可以使用一个变量来产生任意数量的 elements，而不是一个特定的常量。

            - 让我们看另一个应用 `findAny` 方法的例子。这个方法只是从一个 stream 中返回一个单一的 element。

            - 
              ~~~
              double randomNumber = Stream.generate(Math::random).findAny().get();
              ~~~
              

            - 这段代码完美运行，因为 `findAny` 方法只导致一个 element 被生成。它不会尝试创建整个 infinite stream。

          - 迭代

            - 我们考虑的第二个方法是 `iterate`。它是标准 loops 的一个完整替代方案。

            - 它接受一个起始值（一个 **seed**）和一个 **operator function**，以基于前一个值生成下一个值。

            - 
              ~~~
              Stream<T> iterate(T seed, UnaryOperator<T> next)
              ~~~
              

            - 作为一个例子，这里是一个 odd numbers 的 infinite stream：

            - 
              ~~~
              Stream<Integer> oddNumbersStream = Stream.iterate(1, x -> x + 2); // 1, 3, 5, ...
              ~~~
              

            - 这里起始值是 `1`，而用于产生后续值的函数是 `x -> x + 2`。

            - 与 `generate` 方法类似，这个 stream 是 infinite 的。如果我们想要获得这些值，我们应该让这个 stream 变成 finite。

            - 在下面的例子中，我们使用 `iterate` method 打印前五个 odd numbers。

            - 
              ~~~
              Stream.iterate(1, x -> x + 2)
                      .limit(5)
                      .forEach(System.out::println); // 1 3 5 7 9
              ~~~
              

            - 如果我们使用 `findFirst` method 作为 terminal operation 而不是 `forEach`，我们可以 skip `limit` operation，因为很明显第一个 element 是 1（the seed）。

            - 有趣的是，下面的代码会导致一个 error。试着猜猜为什么！

            - 
              ~~~
              int min = Stream.iterate(1, x -> x + 1).min(Comparator.naturalOrder()).get();
              ~~~
              

            - 对我们来说，很明显这里最小的 element 是 1。但计算机不知道用于产生 next values 的 function 的 properties，也无法理解这个 function 不会创建另一个 minimum value。如果我们尝试执行任何形式上需要处理 infinite stream 的所有 elements 的 operation，也会发生同样的 mistake。

            - 此外，`iterate` method 有一个重载版本，可以生成 finite stream。它接受一个 **predicate** 来确定这个 stream 是否还有另一个 element。

            - 
              ~~~
              Stream<T> iterate(T seed, Predicate<T> hasNext, UnaryOperator<T> next)
              ~~~
              

            - 在下面的例子中，我们使用这个 method 打印小于 10 的 odd numbers：

            - 
              ~~~
              Stream.iterate(1, x -> x < 10, x -> x + 2)
                      .forEach(System.out::println); // 1 3 5 7 9
              ~~~
              

            - 看！它是经典 `for` loop 的一个完整替代方案。

            - 
              ~~~
              for (int i = 1; i < 10; i += 2) {
                  System.out.println(i);
              }
              ~~~
              

            - 通过这个例子，我们完成了对 infinite streams 以及产生它们的方法的讨论。

          - 结论

            - 我们考虑了两种产生 infinite streams 的方法：`generate` 和 `iterate`。第一个生成一个 objects 的 stream，而第二个通过使用一个 counter 创建 iterations，并且可以用作 loops 的替代方案。在处理 infinite streams 时，不要忘记对它们进行 limit，或者只使用不处理 stream 的所有 elements 的合适的 terminal operations。
