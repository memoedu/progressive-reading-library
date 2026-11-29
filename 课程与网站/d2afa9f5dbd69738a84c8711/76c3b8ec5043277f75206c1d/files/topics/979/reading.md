# Grouping collectors

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Grouping collectors

          - 我们已经学习了如何通过使用 `collect` operation 和 `Collectors` class 将 stream elements 累积到一个 collection 或一个 single value 中。然而，除此之外，`collect` 还可以提供其他有用的 operations，例如将 stream elements 划分为两个或更多 [groups](https://hyperskill.org/learn/step/10512)，或者将一个 collector 应用于另一个 collector 的结果。在本主题中，我们将看到如何使用 `Collectors.partitioningBy` 和 `Collectors.groupingBy` methods 对 stream 的 elements 进行 sort。我们还将学习什么是 downstream collector 以及如何使用它。

          - Partitioning

            - 设想我们想将一个 accounts 的 collection 划分为两个 groups：balance 大于或等于 10000 的 accounts，以及 balance 低于 10000 的 accounts。换句话说，我们需要基于一个指定的 condition 将 accounts 划分为两个 groups。通过使用 *a partitioning* operation，这成为可能。

            - partitioning operation 由接受一个 predicate 的 `Collectors.partitioningBy` method 呈现。它将 input elements 拆分为一个包含两个 lists 的 `Map`：一个 list 包含 predicate 为 true 的 elements，另一个包含 predicate 为 false 的 elements。这个 `Map` 的 keys 具有 `Boolean` type。

            - 为了说明这个想法，让我们创建以下 accounts 的 list：

            - 
              ~~~
              List<Account> accounts = List.of(
                      new Account(3333, "530012"),
                      new Account(15000, "771843"),
                      new Account(0, "681891")
              );
              ~~~
              

            - 并通过一个 `balance >= 10000` predicate 将它们 partition 到两个 lists 中：

            - 
              ~~~
              Map<Boolean, List<Account>> accountsByBalance = accounts.stream()
                      .collect(Collectors.partitioningBy(account -> account.getBalance() >= 10000));
              ~~~
              

            - 这个 `accountsByBalance` map 包含以下 entries：

            - 
              ~~~
              {
                  false=[Account{balance=3333, number='530012'}, Account{balance=0, number='681891'}], 
                  true=[Account{balance=15000, number='771843'}]
              }
              ~~~
              

            - partitioning operation 可以产生一个带有 empty lists 的 `Map`，但它们将始终存在。

          - Grouping

            - grouping operation 与 partitioning 类似。然而，grouping operation 不是基于一个 predicate 将 data 拆分为两个 groups，而是可以基于一个将 elements 映射到某个 key 的 *classification function* 产生任意数量的 groups。

            - grouping operation 由接受一个 classification function 的 `Collectors.groupingBy` method 呈现。collector `groupingBy` 也产生一个 `Map`。这个 `Map` 的 keys 是将 classification function 应用于 input elements 所产生的 values。这个 `Map` 的对应 values 是包含由 classification function 映射的 elements 的 lists。

            - 让我们创建 `Status` enum 并向 `Account` class 添加 field `status`：

            - 
              ~~~
              enum Status {
                  ACTIVE,
                  BLOCKED,
                  REMOVED
              }
              
              public class Account {
                  private long balance;
                  private String number;
                  private Status status;
                  
                  // constructors
                  // getters and setters
              }
              ~~~
              

            - 另外，让我们更新 accounts 的 list：

            - 
              ~~~
              List<Account> accounts = List.of(
                      new Account(3333L, "530012", Status.REMOVED),
                      new Account(15000L, "771843", Status.ACTIVE),
                      new Account(0L, "681891", Status.BLOCKED)
              );
              ~~~
              

            - 现在，我们可以按它们的 `status` 将所有 accounts 划分为 groups：

            - 
              ~~~
              Map<Status, List<Account>> accountsByStatus = accounts.stream()
                      .collect(Collectors.groupingBy(Account::getStatus));
              ~~~
              

            - 这个 `accountsByStatus` map 包含以下 entries：

            - 
              ~~~
              {
                  BLOCKED=[Account{balance=0, number='681891'}], 
                  REMOVED=[Account{balance=3333, number='530012'}], 
                  ACTIVE=[Account{balance=15000, number='771843'}]
              }
              ~~~
              

            - grouping operation 在需要时产生 entries，这意味着结果 `Map` 可能包含任意数量的 entries。例如，如果 input 是一个 empty stream，结果 `Map` 将不包含任何 entries。

          - Downstream collectors

            - 除了一个 predicate 或一个 classification function 之外，`partitioningBy` 和 `groupingBy` collectors 还可以接受一个 **downstream** collector。这样的 collector 被应用于另一个 collector 的结果。例如，`groupingBy` collector 接受一个 classification function 和一个 downstream collector，根据一个 classification function 对 elements 进行 group，然后将一个指定的 downstream collector 应用于与给定 key 关联的 values。

            - 为了说明它如何工作，让我们创建以下 accounts 的 list：

            - 
              ~~~
              List<Account> accounts = List.of(
                      new Account(3333L, "530012", Status.ACTIVE),
                      new Account(15000L, "771843", Status.BLOCKED),
                      new Account(15000L, "234465", Status.ACTIVE),
                      new Account(8800L, "110011", Status.ACTIVE),
                      new Account(45000L, "462181", Status.BLOCKED),
                      new Account(0L, "681891", Status.REMOVED)
              );
              ~~~
              

            - 并使用一个 downstream collector 计算 `blocked`、`active` 和 `removed` accounts 的 total balances：

            - 
              ~~~
              Map<Status, Long> sumByStatuses = accounts.stream()
                      .collect(Collectors.groupingBy(
                              Account::getStatus, 
                              Collectors.summingLong(Account::getBalance))
                       );
              ~~~
              

            - 上面的 code 按 `status` field 对 accounts 进行 groups，并对由 `groupingBy` operator 创建的 `List` values 应用一个下游的 `summingLong` collector。得到的 map 包含以下 entries：

            - 
              ~~~
              { REMOVED=0, ACTIVE=27133, BLOCKED=60000 }
              ~~~
              

            - groupingBy method 还可以接受一个 supplier，用来提供一个空 map，结果将被插入其中。如果你想指定 Map interface 的确切 implementation，它很有用，例如：

            - 
              ~~~
              Map<Status, Long> sumByStatuses = accounts.stream()
                      .collect(Collectors.groupingBy(
                              Account::getStatus,
                              LinkedHashMap::new,
                              Collectors.summingLong(Account::getBalance))
                       );
              ~~~
              

          - Teeing collector

            - Java 12 引入了 `teeing` collector，它接受两个 downstream collectors 和一个 merger function 作为 arguments，并使用提供的 merger function 将 downstream collectors 的结果合并为最终结果。让我们看一个例子，它使用与上一段相同的 accounts list。

            - 假设我们想从 accounts 的 collection 中提取以下信息：blocked accounts 的数量以及 blocked accounts 的 balances 总额。

            - 这就是我们如何使用 [teeing collector](https://hyperskill.org/learn/step/10512) 来解决我们的任务：

            - 
              ~~~
              long[] countAndSum = accounts
                      .stream()
                      .filter(account -> account.getStatus() == Status.BLOCKED)
                      .collect(Collectors.teeing(
                              Collectors.counting(),
                              Collectors.summingLong(Account::getBalance),
                              (count, sum) -> new long[]{count, sum})
                      );
              ~~~
              

            - 首先，我们对 stream 进行 filter，以得到具有 `BLOCKED` status 的 accounts。然后我们使用 `teeing` collector，并将 `counting` collector 和 `summingLong` collector 传给它，以得到 filtered items 的 count 及其 balances 的 sum。之后，我们将 downstream collectors 的结果放入一个 array，在 stream 被处理后，该 array 将包含以下 values：`[2, 60000].`

            - 以类似的方式，我们可以使用 teeing collector 从单个 stream 返回任意两个 values。

          - Conclusion

            - 要根据指定 condition 将 stream elements 恰好分成两个 groups，我们可以使用 `Collectors.partitioningBy` collector。它接受一个 predicate 并产生一个 `Map`，其 keys 为 `Boolean`，values 为 `List`。如果我们需要将 stream elements 分成多于两个 groups，我们可以使用 `Collectors.groupingBy` collector。它接受一个 classification function 并根据它来 groups elements。`groupingBy` 也产生一个 `Map`，其 values 为 `Lists`，keys 的类型是 classification function 的返回类型。两个 collectors 都可以相应地接受一个 predicate 或一个 classification function，以及一个应用于 partitioning 或 grouping 结果的 downstream collector。
