# Map and flatMap

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Map and flatMap

          - 编程中最常见的任务之一，是通过对 collection 中的每个 element 应用同一个 function，把 objects 的 collections 转换成新的 collections。这个任务可以用 functional approach 解决。既然你已经了解 Java Stream API，我们就准备好进一步看看 `map` 和 `flatMap` [intermediate operations](https://hyperskill.org/learn/step/3568)。

          - map operation

            - `map` 是 `Stream` class 的一个 method，它接收一个 one-argument function 作为 parameter。`map` operation 的主要目的是把这个 function 应用到 stream 的每个 element，并返回一个具有相同 element 数量的 resulting stream。

            - ![](../../media/9b37d33ad78267a8ff9ff492e050988ca2bdf6aa2fd6c5bc7fdf99f6f45baea1.png)

            - 注意，`map` 是一个 intermediate operation，这意味着它返回一个新的 stream。

            - 让我们看几个可以使用 `map` operation 的 examples：

            - 1) `map` operation 的常见用途之一，是把给定的 function 应用到 values stream 的每个 element。考虑下面这个 numbers list：

            - 
              ~~~
              List<Double> numbers = List.of(6.28, 5.42, 84.0, 26.0);
              ~~~
              

            - 让我们把每个 number 除以 2。为此，我们可以把 stream 的每个 element *map* 到除以 2 后的 element，并把它 *collect* 到新的 list 中：

            - 
              ~~~
              List<Double> famousNumbers = numbers.stream()
                      .map(number -> number / 2) // divide each number in the stream by 2
                      .collect(Collectors.toList()); // collect transformed numbers in a new list
              ~~~
              

            - 得到的 list 是：

            - 
              ~~~
              [3.14, 2.71, 42.0, 13.0]
              ~~~
              

            - 注意，`map` method 不做任何 evaluations。每个除以 2 的 number 只有在调用 `collect(Collectors.toList())` 之后才会被 collect 到新的 `famousNumbers` list 中。

            - 2) `map` 常被用来从 objects 的 stream 中获取 properties 的 stream。例如，给定一个 class `Job`：

            - 
              ~~~
              public class Job {
                  private String title;
                  private String description;
                  private double salary;
              
                  // getters and setters
              }
              ~~~
              

            - 我们可以通过使用 `map` method，从给定的 jobs list 中获取 job titles 的 list：

            - 
              ~~~
              List<String> titles = jobs.stream()
                      .map(Job::getTitle) // get title of each job
                      .collect(Collectors.toList()); // collect titles in a new list
              
              ~~~
              

            - 上面的 code 会调用每个 `Job` object 的 `getTitle` method，并把得到的 list collect 到新的 list 中。

            - 3) 另一个常见 use case 是从其他 objects 的 list 中获取某些 objects 的 list。假设我们有下面这些 classes：

            - 
              ~~~
              class User {
                  private long id;
                  private String firstName;
                  private String lastName;
              }
              
              class Account {
                  private long id;
                  private boolean isLocked;
                  private User owner;
              }
              
              class AccountInfo {
                  private long id;
                  private String ownerFullName;
              }
              ~~~
              

            - 而我们想从 `Account` objects 的 list 中获取 `AccountInfo` objects 的 list。我们可以通过使用 `map` method 做到这一点：

            - 
              ~~~
              List<AccountInfo> infoList = accounts.stream()
                      .map(acc -> {
                              AccountInfo info = new AccountInfo();
                              info.setId(acc.getId());
                              String ownerFirstName = acc.getOwner().getFirstName();
                              String ownerLastName = acc.getOwner().getLastName();
                              info.setOwnerFullName(ownerFirstName + " " + ownerLastName);
                              return info;
                      }).collect(Collectors.toList());
              ~~~
              

            - 上面的 code 会把每个 `Account` object *map* 到新的 `AccountInfo` object，并把它 *collect* 到新的 `AccountInfo` objects list 中。

          - map operation 的 Primitive-specialized types

            - Primitive-specialized streams，例如 `IntStream`、`LongStream` 或 `DoubleStream`，也有 `map` method，它把 primitive value map 到同一类型的另一个 primitive。然而，有一种把 primitive value map 到 object 的方式是很有用的。为此，primitive-specialized streams 有 `mapToObj` method。

            - 让我们考虑一个给定 class `Planet` 的 example：

            - 
              ~~~
              class Planet {
                  private String name;
                  private int orderFromSun;
              
                  public Planet(int orderFromSun) {
                      this.orderFromSun = orderFromSun;
                  }
              }
              ~~~
              

            - 现在我们可以使用 `mapToObj` method 把 `IntStream` 的 `int` elements map 到 objects 的 stream，并把得到的 stream collect 到 `Planet` objects 的 list 中：

            - 
              ~~~
              List<Planet> planets = IntStream.of(1, 2, 3, 4, 5, 6, 7, 8)
                      .mapToObj(Planet::new)
                      .collect(Collectors.toList());
              ~~~
              

          - flatMap operation

            - 这个 map operation 对 primitives 和 objects 的 streams 来说 works great，但 input 也可以是一个 collections 的 stream。例如，一个 `List<List<String>>` 的 `stream()` method 返回一个 `Stream<List<String>>`。在这种情况下，我们经常需要将一个 collections 的 stream *flatten* 成来自这些 collections 的 elements 的 stream。

            - Flattening 指的是将一个 list of lists 的 elements 合并成一个 single list。例如，如果我们 flatten 一个 list of lists <code>&#91;&#91;&#34;&#97;&#34;&#44;&#32;&#34;&#98;&#34;&#93;&#44;&#32;&#91;&#34;&#99;&#34;&#93;&#44;&#32;&#91;&#34;&#100;&#34;&#44;&#32;&#34;&#101;&#34;&#93;&#93;</code>，我们会得到 list `["a", "b", "c", "d", "e"]`。

            - 在这种情况下，`flatMap` method 会很有用。它 takes 并 applies 一个 one-argument function，以便将每个 stream element transform 成一个 new stream，并将这些 streams concatenates 在一起。

            - ![](../../media/8bbcc21ec285b417645712c3e7942b29bea5c1ef74d1dc7e32d57e41fdf5297e.png)

            - 让我们考虑一个关于 Java books 的例子。每本 book 都有一个 title、一个 publishing year 和一个 authors 的 list：

            - 
              ~~~
              List<Book> javaBooks = List.of(
                      new Book("Java EE 7 Essentials", 2013, List.of("Arun Gupta")),
                      new Book("Algorithms", 2011, List.of("Robert Sedgewick", "Kevin Wayne")),
                      new Book("Clean code", 2014, List.of("Robert Martin"))
              );
              
              ~~~
              

            - 现在我们可以通过使用 `flatMap` method，从 Java books 的 list 中获得所有 authors 的 list：

            - 
              ~~~
              List<String> authors = javaBooks.stream()
                      .flatMap(book -> book.getAuthors().stream())
                      .collect(Collectors.toList());
              ~~~
              

            - resulting list 是：

            - 
              ~~~
              ["Arun Gupta", "Robert Sedgewick", "Kevin Wayne", "Robert Martin"]
              ~~~
              

          - Conclusion

            - `map` 是一个 intermediate operation，它允许我们将一个给定的 one-argument function apply 到 stream 的每个 element，并产生一个具有相同数量 elements 的 new stream。Primitive-specialized streams 也有一个 `map` method，它将一个 primitive value 的 stream maps 成相同类型的另一个 primitive value。除了 `map` 之外，primitive-specialized streams 还提供一个 `mapToObj` method，它产生一个 object-valued stream。Java Stream API 还提供一个 `flatMap` method，它 applies 一个给定的 function，该 function 将一个 stream element converts 成 new streams，并将所有获得的 streams concatenates 成一个 single one。
