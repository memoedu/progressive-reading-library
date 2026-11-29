# Taking elements

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Taking elements

          - 如果你只想从 stream 中 take 一定数量的 elements 或 skip 其中一些，你可以 invoke `limit(n)` 或 `skip(m)` methods。但如果你需要 take 或 skip 一些 elements 直到某个 condition 为 true 呢？从 Java 9 开始，streams 有两个方便的方法来做到这一点。它们可以基于给定的 predicate，从 stream 中 *take* 或 *drop* 一个连续的 elements 子序列。

          - takeWhile method

            - `takeWhile` method 从 stream 中 takes elements，直到遇到第一个不合适的 element。这个 element 以及其余所有都被 discarded。哪个 element 不合适由传递给这个 method 的 predicate 决定。如果所有 elements 都 match 这个 predicate，结果将包含与初始 stream 相同的 elements。

            - 在下面的例子中，我们创建一个 numbers 的 stream，并在它们大于零时 take elements。

            - 
              ~~~
              List<Integer> numbers =
                      Stream.of(3, 5, 1, 2, 0, 4, 5)
                              .takeWhile(n -> n > 0)
                              .collect(Collectors.toList());
              
              System.out.println(numbers); // [3, 5, 1, 2]
              ~~~
              

            - `takeWhile` method 在 take 了 element `0` 之后 stops，因为 condition 变为 `false`。

            - 我们相信这个 method 足够清晰，不必在它上面停留太久。

          - dropWhile method

            - 还有一个相反的方法叫做 `dropWhile`。它 drops 那些 match 给定 predicate 的 elements，直到第一个不 match 它的 element。这个 element 以及所有剩余的 elements 都包含在结果中。如果所有 elements 都 match 这个 predicate，结果将是一个空的 stream。

            - 这里是和之前相同的例子，但用 `dropWhile` 代替 `takeWhile`。

            - 
              ~~~
              List<Integer> numbers =
                      Stream.of(3, 5, 1, 2, 0, 4, 5)
                              .dropWhile(n -> n > 0)
                              .collect(Collectors.toList());
              
              System.out.println(numbers); // [0, 4, 5]
              ~~~
              

            - `dropWhile` method 在 take 了 element 0 之后立即 stops dropping，因为 condition 变为 `false`。elements `0`、`4` 和 `5` 保留在 stream 中。

          - unordered streams 的情况

            - 两个 methods `takeWhile` 和 `dropWhile` 在 ordered streams 的情况下都工作良好。这样的 streams 由 ordered collections（例如 lists）创建，或在 operations（如 sorting）期间获得。但如果我们处理的是像 [set](https://hyperskill.org/learn/step/8413) 这样的 unordered collection 呢？事实证明，在这种情况下，两个 operations 的行为都是 nondeterministic 的。

            - 举个例子，假设我们有一个 Java conferences 的 set，其中有一个 Kotlin conference。我们可以尝试一直 take conferences names，只要它们以 `"J"` 开头，并在第一个不合适的 conference 处 stop。

            - 
              ~~~
              Set<String> conferences = Set.of(
                      "JokerConf", "JavaZone",
                      "KotlinConf", "JFokus"
              );
              
              conferences.stream()
                      .takeWhile(word -> word.startsWith("J"))
                      .forEach(System.out::println);
              ~~~
              

            - 由于我们不知道 set 中 names 的顺序，这段代码的结果可能总是不同，包含从 0 到 3 个 conference names。这绝对不是我们这里想要的。

            - 将 `takeWhile` 和 `dropWhile` 与 [unordered streams](https://hyperskill.org/learn/step/8413) 一起使用会导致 nondeterministic 行为，并因此导致 bugs。

            - 在这种情况下如何实现可重复的结果？

              - 使用 `List` 代替 `Set`；

              - 在 `takeWhile()` 之前 add `sorted()` method，以始终 keep stream 内相同的 elements 顺序。

            - 这就是我们对从 stream 中 taking / dropping elements 的讨论的结论。
