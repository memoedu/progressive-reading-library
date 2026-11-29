# Comparator

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collections framework

###### Comparator

          - 每次我们需要 sort 一个 data 的 collection 时，都需要将其 elements 相互 compare，以确定其中哪些应该排在前面、哪些应该排在后面。如果只是 compare numbers 或 dates，这不算什么大问题，但对于许多其他 real-world 例子，比如 school students、social media posts 或 bank accounts，就会变得稍微复杂一些。这正是 `Comparator` 发挥作用的地方，我们将在本主题中详细讨论如何使用它。

          - Custom data types

            - 让我们创建一个 class，对一个 general message 进行建模。为简单起见，我们假设这样一条 message 的 content 可以用一个 `String` 表示：

            - 
              ~~~
              class Message {
              
                  private final String content;
              
                  public Message(String content) {
                      this.content = content;
                  }
              
                  public String getContent() {
                      return content;
                  }
              
                  @Override
                  public String toString() {
                      return content;
                 }
              }
              ~~~
              

            - 现在我们需要把几条这样的 messages 放入一个 collection 中以便操作：

            - 
              ~~~
              List<Message> messages = new ArrayList<>();
              
              messages.add(new Message("Hello"));
              messages.add(new Message("humans!"));
              messages.add(new Message("We"));
              messages.add(new Message("came"));
              messages.add(new Message("in"));
              messages.add(new Message("peace!"));
              ~~~
              

            - 如果我们尝试 sort 这些 `Message` objects 组成的 list，就会得到一个 compilation error，因为我们的 `Message` class 不支持任何允许 compare 其 instances 的 methods。为了解决这个问题，让我们创建一个 `Comparator`，它将为 `Message` class 的 objects 定义一个 sorting order。

          - Comparator

            - `Comparator<T>` 是一个 generic interface，它有一个 [abstract method](https://hyperskill.org/learn/step/12966) `compare` 以及相当多的 non-abstract methods，我们稍后会看看它们。要创建一个 `Comparator`，我们需要定义一个 class，它 implements `Comparator` interface 并 overrides 其唯一的 abstract method：

            - 
              ~~~
              class MessageContentComparator implements Comparator<Message> {
              
                  @Override
                  public int compare(Message message1, Message message2) {
                      // here we should define how these two arguments will be compared
                      return 0;
                  }
              }
              ~~~
              

            - 我们需要按照以下规则 implement 这个方法：

              - 如果两个 arguments 相等，它应该 return 0；

              - 如果第一个 argument 大于第二个，它应该 return 一个正数；

              - 如果第一个 argument 小于第二个，它应该 return 一个负数。

            - 这样我们甚至可以 override 任何 implements `Comparable` interface 的类型的 [natural ordering](https://hyperskill.org/learn/step/12966)。

            - 在 Java 的语境中，natural order 是由 `Comparable` interface 的 `compareTo` method 定义的 order。

            - 在这个例子中，我们想根据 messages 的 content 的 length 来 sort 它们：

            - 
              ~~~
              class MessageContentComparator implements Comparator<Message> {
              
                  @Override
                  public int compare(Message message1, Message message2) {
                      int firstLength = message1.getContent().length();
                      int secondLength = message2.getContent().length();
                      return Integer.compare(firstLength, secondLength);
                  }
              }
              ~~~
              

            - 这里我们使用了 `Integer` class 的 `compare` static method 来安全地 compare 两个 `int` numbers。让我们使用 `MessageContentComparator` 来 sort 这个 message list：

            - 
              ~~~
              messages.sort(new MessageContentComparator());
              messages.forEach(System.out::println);
              ~~~
              

            - 以下是输出：

            - 
              ~~~
              We
              in
              came
              Hello
              peace!
              humans!
              ~~~
              

            - 这些 messages 是按照其 content 的 length 的顺序打印的，而不是按照它们被添加到 list 的顺序。此外，我们可以为我们的 class 拥有多个 `Comparator` classes，并根据需要按照不同的 orderings 来 sort 其 instances。

          - Multiple fields

            - 首先，让我们 extend `Message` class，然后看看如何 implement sorting：

            - 
              ~~~
              class Message {
              
                  private final String from;
                  private final String content;
                  private final LocalDate created;
                  private int likes;
              
                  public Message(String from, String content, int likes, String created) {
                      this.from = from;
                      this.content = content;
                      this.likes = likes;
                      this.created = LocalDate.parse(created);
                  }
              
                  // getters
              
                  @Override
                  public String toString() {
                      return created.toString() + " " + from + " wrote: " + 
                              content + " (" + likes + ")";
                  }
              }
              ~~~
              

            - 之后，我们需要创建一个新的 messages list，以尝试不同的 sorting criteria。

            - 
              ~~~
              List<Message> messages = new ArrayList<>();
              
              messages.add(new Message("Alien", "Hello humans!", 
                      32, "2034-03-25"));
              messages.add(new Message("Pirate", "All hands on deck!", 
                      -2, "2034-01-05"));
              messages.add(new Message("User765214", "Bump!", 
                      1, "2033-02-17"));
              messages.add(new Message("Unregistered", "This message was marked as spam", 
                      -18, "2033-01-14"));
              ~~~
              

            - 除了我们已经有的 comparator 之外，我们还会再创建一些：

            - 
              ~~~
              class MessageDateComparator implements Comparator<Message> {
              
                  @Override
                  public int compare(Message message1, Message message2) {
                      return message1.getCreated().compareTo(message2.getCreated());
                  }
              }
              
              class MessageAuthorComparator implements Comparator<Message> {
              
                  @Override
                  public int compare(Message message1, Message message2) {
                      return message1.getFrom().compareTo(message2.getFrom());
                  }
              }
              ~~~
              

            - 现在我们可以用这些 classes 按不同的 criteria 来 sort `Message` instances 的 list，例如：

            - 按 date：

            - 
              ~~~
              messages.sort(new MessageDateComparator());
              ~~~
              

            - Output：

            - 
              ~~~
              2033-01-14 Unregistered wrote: This message was marked as spam (-18)
              2033-02-17 User765214 wrote: Bump! (1)
              2034-01-05 Pirate wrote: All hands on deck! (-2)
              2034-03-25 Alien wrote: Hello humans! (32)
              ~~~
              

            - 按 author's name：

            - 
              ~~~
              messages.sort(new MessageAuthorComparator());
              ~~~
              

            - Output：

            - 
              ~~~
              2034-03-25 Alien wrote: Hello humans! (32)
              2034-01-05 Pirate wrote: All hands on deck! (-2)
              2033-01-14 Unregistered wrote: This message was marked as spam (-18)
              2033-02-17 User765214 wrote: Bump! (1)
              ~~~
              

            - 如你所见，借助一个合适的 `Comparator`，我们可以对任何 class 应用任何 sorting logic。

          - Java 8 features

            - 由于 `Comparator` 只有一个 abstract method（SAM），因此是一个 [functional interface](https://hyperskill.org/learn/step/12966)，我们可以用 lambda functions 来创建 `Comparator` instances。例如，不用完整的 class [declaration](https://hyperskill.org/learn/step/12966)，我们可以把 `MessageDateComparator` 重写如下：

            - 
              ~~~
              Comparator<Message> dateComparator = (m1, m2) -> 
                      m1.getCreated().compareTo(m2.getCreated());
              messages.sort(dateComparator);
              ~~~
              

            - 我们甚至可以避免使用具名的 declaration，而把 lambda 直接作为 argument 传给 sort method：

            - 
              ~~~
              messages.sort((m1, m2) -> m1.getCreated().compareTo(m2.getCreated()));
              ~~~
              

            - 如果你不打算复用某个 `Comparator` object，把它声明为独立的 class 就没有必要，所以你只需把它定义为一个 lambda function 并立即使用。

          - Utility methods

            - `Comparator` 还有几个 non-abstract methods，可用于组合 comparators 以创建用于比较 objects 的复杂 conditions。我们来看其中一些。

            - `Comparator.naturalOrder` 返回一个适用类型的 `Comparator`，它按 natural order 比较 `Comparable` objects。这意味着，如果你想用这个 method 比较的 class 没有实现 `Comparable` interface，你就会得到一个 compilation error。

            - `Comparator.reverseOrder` 与上面类似，但使用 natural ordering 的 reverse 来比较 `Comparable` objects。

            - `reversed` 在一个 `Comparator` 上被调用，并返回一个新的 `Comparator`，它施加受影响的 `Comparator` 的 reverse ordering。

            - `Comparator.comparing` 接受一个提取 `Comparable` sort key 的 function，并返回一个按该 key 比较 objects 的 `Comparator`。

            - `thenComparing` 返回一个带有提取 `Comparable` sort key 的 function 的 lexicographic-order comparator。

            - 使用 `reversed()` method 时要小心：它会 reverse 前面整个 comparators 链。如有需要，用 parentheses 来限制它的 scope。

            - 以下是一些示例，说明我们如何用这些 methods 按自己的需要来 sort 一个 collection：

            - 按 date，new first，使用一个 method reference 来 pass 这个 sort key extractor function：

            - 
              ~~~
              messages.sort(Comparator.comparing(Message::getCreated).reversed());
              ~~~
              

            - Output：

            - 
              ~~~
              2034-03-25 Alien wrote: Hello humans! (32)
              2034-01-05 Pirate wrote: All hands on deck! (-2)
              2033-02-17 User765214 wrote: Bump! (1)
              2033-01-14 Unregistered wrote: This message was marked as spam (-18)
              ~~~
              

            - 按 number of likes，以 descending order，然后，对于 likes 数量相等的 messages，按 author's name，以 ascending order：

            - 
              ~~~
              messages.sort(Comparator.comparing(Message::getLikes)
                      .reversed()
                      .thenComparing(Message::getFrom));
              ~~~
              

            - 以此类推。在一个更大的 collection 上试试，看看它如何工作。这样你就可以在 message board 上实现任何 messages 的 sorting。

          - Comparator vs Comparable

            - 这两个 interfaces 提供相似的功能：它们允许 comparing 同一个 class 的 objects。你应该选择哪一个？这取决于许多因素。

            - `Comparable` 为 implementing 它的 class 的 objects 定义 natural ordering。因此，它非常适合我们 compare 那些本身具有某种 natural order 的 objects 的情况，例如 numbers 或 dates。如果你的 class 有一个明显的 natural ordering，那么使用 `Comparable` 就是正确做法。

            - 在其他情况下，当你的 class 有多个 properties 时，例如 `name` 和 `age` 或 `price` 和 `userRating`，你可能无法为这样的 objects 定义 natural order。此外，可能存在这样的情况：其 instances 要被 compared 的 class 没有 implement `Comparable` interface，而你无法修改那个 class 的 source code。在所有这些情况下，`Comparator` interface 就是你的选择。

            - 此外，`Comparator` 充当一种 extension，并允许 customizing 这个 sorting process。借助它，你可以轻松地 redefine natural ordering 或为 sorting objects 添加新规则。进一步说，它使得可以 combine sorting orderings，以基于 objects 的不同 properties 创建复杂的 sorting logic。

          - Conclusion

            - `Comparator` 是一个 generic interface，类似于 `Comparable`，它可以定义 comparing Java objects 的规则。它有一个单一的 abstract method，因此是一个 functional interface，允许你利用 lambda functions 来 override 它的 `compare` method。

            - 与 `Comparable` interface 相对，`Comparator` 可用于 compare 一个没有 implement 任何 default ordering 的 class 的 objects。此外，`Comparator` 提供了几个 non-abstract methods，你可以用它们来 combine 不同的 `Comparator` objects 或 extract `Comparable` sort keys。
