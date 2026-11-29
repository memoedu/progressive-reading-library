# Stream filtering

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Stream filtering

          - Filtering 是一个重要的 operation，它允许我们只获取 collection 中那些满足指定 condition 的 elements。例如，要从你所有的 music libraries 中获取超过七分钟长的 songs，我们可以按 duration 来 filter songs。在本主题中，我们将弄清楚如何使用 Java Stream API 的 intermediate filter operation 来应对这类挑战。

          - filter method

            - 为了 filter elements，streams 提供了 `filter` method。它返回一个新的 stream，仅由那些匹配给定 predicate 的 elements 组成。

            - ![](../../media/4c91003b01705931121173250982d4c9c138b7443ea02c2f8647f0876e2ae171.png)

            - 作为一个例子，这里有一个 prime numbers 的 list（一个 prime number 是大于 1 的 whole number，其唯一的 factors 是 1 和它本身）：

            - 
              ~~~
              List<Integer> primeNumbers = Arrays.asList(2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31);
              ~~~
              

            - 我们想要创建一个新的 list，由属于从 11 到 23（含两端）范围的 prime numbers 组成。

            - 
              ~~~
              List<Integer> filteredPrimeNumbers = primeNumbers.stream() // create a stream from the list
                      .filter(n -> n >= 11 && n <= 23) // filter elements
                      .collect(Collectors.toList());   // collect elements in a new list
              ~~~
              

            - 因此，`filteredPrimeNumbers` list 是：

            - 
              ~~~
              [11, 13, 17, 19, 23]
              ~~~
              

            - 由于 `filter` method 接受一个 predicate，因此可以直接实例化一个 object 并将其传递给该 method。

            - 
              ~~~
              Predicate<Integer> between11and23 = n -> n >= 11 && n <= 23; // instantiate the predicate
              
              List<Integer> filteredPrimeNumbers = primeNumbers.stream() // create a stream from the list
                      .filter(between11and23)        // pass the predicate to the filter method
                      .collect(Collectors.toList()); // collect elements in a new list
              ~~~
              

            - 当然，结果与之前相同。

          - 使用多个 filters

            - 有时，两个或更多 filters 会一起使用。例如：

              - 将 complex logic 从单个 filter 中分离出来；

              - 先 filter 这个 stream，然后用其他 methods 处理它，然后再 filter 一次。

            - 让我们考虑一个例子。给定一个包含 empty strings 的 programming languages 的 list。

            - 
              ~~~
              List<String> programmingLanguages = Arrays.asList("Java", "", "scala", "Kotlin", "", "clojure");
              ~~~
              

            - 我们想要 count 有多少 programming languages 以 upper letter 开头，忽略所有 empty strings。

            - 
              ~~~
              long count = programmingLanguages.stream()
                      .filter(lang -> lang.length() > 0) // consider only non-empty strings
                      .filter(lang -> Character.isUpperCase(lang.charAt(0)))
                      .count(); // count suitable languages
              ~~~
              

            - 这个 count 是 2（`"Java"`，`"Kotlin"`）。

            - 这两个 filter operations 可以替换为单个接受 complex predicate 的 operation：

            - 
              ~~~
              filter(lang -> lang.length() > 0 && Character.isUpperCase(lang.charAt(0)))
              ~~~
              

            - 但这段代码的可读性稍差一些。
