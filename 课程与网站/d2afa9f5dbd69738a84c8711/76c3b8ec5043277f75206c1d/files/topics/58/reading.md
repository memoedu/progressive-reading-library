# Collectors

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Collectors

          - 到目前为止，我们知道如何通过使用 `reduce` operation 从元素流中产生单个值。然而，将流元素收集到诸如 `List` 或 `Set` 这样的集合中，比将它们 reduce 为单个值要常见得多。为此，Java Stream API 提供了一个称为 `collect` 的 [terminal operation](https://hyperskill.org/learn/step/3613)。与一个包含许多有用的 [reduction operations](https://hyperskill.org/learn/step/3613) 的 utility `stream.Collectors` class 结合使用时，`collect` 让我们能够轻松地从流中产生集合，也能像 `reduce` operations 那样产生单个值。

          - 产生集合

            - `collect` 是一个 terminal reduction operation，它可以接受一个 `Collector` 类型的对象。但与其关注 `Collector`，不如更仔细地考察 `Collectors` class。重要的是，`Collectors` class 包含返回 `Collector` 的 [static methods](https://hyperskill.org/learn/step/3613)，并实现将流元素累积到集合中、对它们进行汇总、重新打包为单个字符串等功能。

            - ![](../../media/8266c4d51aaf005c1917b2c1561c4845cea2320d8431ea968d690d89bdcb259c.png)

            - 注意，`collect` 是一个 terminal operation，这意味着它开始对流的全部求值并产生最终结果。

            - 更具体地说，让我们考虑一个给出了 `Account` class 的例子：

            - 
              ~~~
              public class Account {
                  private long balance;
                  private String number;
              
                  // getters and setters
              }
              ~~~
              

            - 我们想从 accounts 流 `Stream<Account> accountStream` 中产生一个 accounts 列表。为此，我们可以使用 `Collectors.toList` method 将流元素累积到一个列表中：

            - 
              ~~~
              List<Account> accounts = accountStream.collect(Collectors.toList());
              ~~~
              

            - 如你所见，`Collectors.toList` method 为我们完成了所有工作。与从流中产生一个 `List` 类似，我们可以产生一个 `Set`。同样，我们可以把这一职责委托给 `Collectors` class 并使用 `Collectors.toSet` method：

            - 
              ~~~
              Set<Account> accounts = accountStream.collect(Collectors.toSet());
              ~~~
              

            - 如果你需要对产生集合有更多控制，并希望将流元素累积到不是 `List` 或 `Set` 的特定集合中，那么 `Collectors.toCollection` method 可能会派上用场：

            - 
              ~~~
              LinkedList<Account> accounts = accountStream.collect(Collectors.toCollection(LinkedList::new));
              ~~~
              

            - `Collectors.toCollection` method 接受一个生成指定类型的新集合的函数。在上面的例子中，我们通过提供对其默认构造函数的引用，将 account numbers 流累积到了 `LinkedList<Account>` 中。

          - 产生值

            - 与 `reduce` operation 类似，`collect` 能够将流元素累积为单个值。这里你可以看到一些产生单个值的 `Collectors` methods：

              - `summingInt`, `summingLong`, `summingDouble`;

              - `averagingInt`, `averagingLong`, `averagingDouble`;

              - `maxBy`, `minBy`;

              - `counting`.

            - 这些 method 的名称相当不言自明。我们将在下面的例子中使用其中一个。

            - 注意，你可以通过对必要的 collectors（如 `import static java.util.stream.Collectors.averagingLong;`）进行 static import 来使代码更短、更清晰

            - 现在让我们汇总 accounts 上的 balances。我们可以为此使用 `summingLong` method：

            - 
              ~~~
              long summary = accounts.stream()
                      .collect(summingLong(Account::getBalance));
              ~~~
              

            - 此外，我们可以计算 mean value：

            - 
              ~~~
              double average = accounts.stream()
                      .collect(averagingLong(Account::getBalance));
              ~~~
              

            - 注意，所有 averaging collectors（`averagingLong`、`averagingInt`、`averagingDouble`）都返回一个 `double` 值。

            - 如果你需要执行更具体的计算，可以使用 `Collectors.reducing` method。与 `reduce` operation 类似，`Collectors.reducing` method 的实现可以接受一个 accumulator 函数，或者接受 identity 值与一个 accumulator。然而，还有一个额外的实现接受 identity 值、*a* *mapper* 和一个 accumulation 函数。

            - 注意，mapper 是一个应用于流元素的 mapping 函数，而 reducing accumulator 函数则 reduce 流的 mapped values。

            - 让我们考虑一个例子：

            - 
              ~~~
              String megaNumber = accountStream.collect(Collectors.reducing("",
                      account -> account.getNumber(),
                      (numbers, number) -> numbers.concat(number)
              ));
              ~~~
              

            - 上面的代码将每个 account 映射到它的 number，并使用一个 reducing collector 将所有 account numbers 拼接成一个单个 number。

          - Conclusion

            - 这个 `collect` 是一个 terminal operation，它允许我们将 stream elements accumulate 到一个 collection 或一个 single value。`collect` method 接受 `Collector` type 的 object。与其实现 `Collector`，我们可以使用 `Collectors` class，它包含有用的 methods，这些 methods 返回一个带有已实现逻辑的 `Collector`。通过使用 `Collectors`，我们可以分别使用 `toList` 和 `toSet` methods 将 stream elements accumulate 到一个 `List` 或一个 `Set` 中。如果我们需要产生其他 collection，我们可以使用名为 `toCollection` 的 method。除了产生 collections 之外，`collect` operation 还可用于计算诸如 average、summarized、maximum、minimum 等值。
