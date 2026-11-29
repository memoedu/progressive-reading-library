# Iterator

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Behavioral patterns

###### Iterator

          - 当我们编写程序时，我们经常创建包含各种类型的 collections 的 classes，例如 arrays、lists、hashmaps 等等。我们经常需要从代码的其他部分访问这些 collections 并 iterate over 它们，例如，去 modify 它们、计算它们的 values 的 sum 或对它们 apply 一些其他 methods。如果我们能有一个 universal interface 来 access 任何包含在 Java class 中的 collection 的 elements，那岂不是很好？幸运的是，**Iterator** **[design pattern](https://hyperskill.org/learn/step/18021)** 提供了这样一个 interface，我们将在本主题中详细研究它。

          - 简单的问题

            - 首先，让我们想象一个表示日期范围的 class。

            - 
              ~~~
              import java.time.LocalDate;
              
              class DateRange {
                  private final LocalDate from;
                  private final LocalDate to;
              
                  DateRange(String from, String to) {
                      this.from = LocalDate.parse(from);
                      this.to = LocalDate.parse(to);
                  }
              }
              ~~~
              

            - 现在让我们思考如何 access 那个 range，例如，将它 print 到 console。例如，我们可以简单地创建一个包含该 range 内所有 dates 的 array 并 expose 它，以便我们可以从其他 classes access 它。所以我们只需向 `DateRange` 添加以下 method：

            - 
              ~~~
              import java.time.temporal.ChronoUnit;
              import java.time.LocalDate;
              
              class DateRange {
              
                  // fields, constructor
              
                  public LocalDate[] getRange() {
                      int length = (int) ChronoUnit.DAYS.between(from, to);
                      LocalDate[] range = new LocalDate[length];
                      
                      LocalDate start = from;
                      for (int i = 0; i < length; i++) {
                          range[i] = start;
                          start = start.plusDays(1);
                      }
              
                      return range;
                  }
              }
              ~~~
              

            - 完成后，让我们创建一个特殊的 class，它负责 print 以 array 形式 expose 的日期 range：

            - 
              ~~~
              class DatePrinter {
              
                  public static void print(LocalDate[] array) {
                      for (int i = 0; i < array.length; i++) {
                          System.out.println(array[i]);
                      }
                  }
              }
              ~~~
              

            - 如果我们测试这个 implementation，我们会看到它按预期工作：

            - 
              ~~~
              DateRange range = new DateRange("2022-01-01", "2022-01-05");
              DatePrinter.print(range.getRange());
              ~~~
              

            - 以下是它将 print 的内容：

            - 
              ~~~
              2022-01-01
              2022-01-02
              2022-01-03
              2022-01-04
              ~~~
              

            - 看起来不错，也不预示任何麻烦，对吧？但是，如果过了一段时间，我们对 `DateRange` 的当前 implementation 不满意，并决定将 range 以 `List<LocalDate>` 形式 expose 更方便呢？如果我们改变 `getRange` method 的 implementation detail，它会破坏 client code：目前，它 consume 一个 array，但 range 将要以 `List` 形式 expose。在我们的例子中，我们只有一个 consume 该 range 的 method，但想象一下如果我们在程序的不同部分有多个 consumers 会发生什么！

            - 我们有更好的选择吗？幸运的是，有。

          - 巧妙的设计

            - 我们可以使用 Iterator，一个 behavioral design pattern，它被发明来克服我们上面讨论的所有困难。这个 pattern 的想法非常简单。我们可以定义一个称为 Iterator 的 universal interface，来描述我们从 concrete iterators 需要的 capabilities。我们可以在不同的 classes 中 implement 这个 interface，在那里我们可以放置所有与 iteration 相关的 logic。在此基础上，我们可以向任何我们想要 iterate 其数据的 classes 添加一个新的 method，该 method 将具有 `Iterator` return type，但会返回 Iterator interface 的 concrete implementations 的 instances。

            - 你可以在这个 diagram 中看到所有 components 如何组合在一起：

            - ![](../../media/a078c9f3367d753f56c2121c50e4c1e622c09ed5b39cb759e9e8f728570a4e8f.png)

            - 这里，**Iterator** 是 iterator interface，**ConcreteIterator** 是表示其 concrete implementation 的 class。**Aggregate** 是一个 interface，它给我们一个提示：任何 implement 它的 class 都可以 produce 一个 iterator。**ConcreteAggregate** 是一个 class，它 implement Aggregate interface 的 `createIterator` method 以返回某个 ConcreteIterator。最后，**Client** 是调用 Aggregate 和 Iterator 的代码。

            - 让我们尝试在实践中重现这个 diagram。

          - 实用的解决方案

            - 让我们回到我们的 `DateRange` class。首先，我们并不真的需要创建一个包含该 range 内所有 dates 的 collection。相反，我们可以只保留该 range 的 `start` 和 `end` values，并将所有与 iterate over 该 range 相关的 logic 移到一个单独的 class 中，该 class implement `DateIterator` interface。

            - 
              ~~~
              interface DateIterator {
              
                  boolean hasNext();
              
                  LocalDate next();
              }
              ~~~
              

            - 现在，让我们创建一个 implement `DateIterator` 的 class，并使其成为 `DateRange` 的 [inner class](https://hyperskill.org/learn/step/18021)。此外，我们将向 `DataRange` 添加一个新的 method，它将返回 `DateIterator` 的一个 instance：

            - 
              ~~~
              class DateRange {
                  // fields, constructor, getters and setters
              
                  public DateIterator iterator() {
                      return new DateIteratorImpl();
                  }
              
                  private class DateIteratorImpl implements DateIterator {
                      private LocalDate current;
              
                      private DateIteratorImpl() {
                          current = from;
                      }
              
                      @Override
                      public boolean hasNext() {
                          return current.isBefore(to);
                      }
              
                      @Override
                      public LocalDate next() {
                          LocalDate prev = current;
                          current = current.plusDays(1);
                          return prev;
                      }
                  }
              }
              ~~~
              

            - 这并不意味着整个 iteration logic 现在驻留在一个专用 class 中。这样我们将遵守 single responsibility principle，并且 `DateRange` class 的 implementation 中的任何 breaking changes 将只影响关联的 iterator class 的 implementation，而不会影响 client code。事实上，`DateRange` class 的用户在窥探 source code 之前不会注意到任何变化。

            - 我们将不得不 modify `print` method 以 accept `DateIterator`：

            - 
              ~~~
              public static void print(DateIterator iterator) {
                  while (iterator.hasNext()) {
                      System.out.println(iterator.next());
                  }
              }
              ~~~
              

            - 注意，我们可以在 `DateRange` class 中有多个 `DateIterator` 的 implementations。例如，我们可以有一个 specialized iterator，它只 expose weekends，以及一个 specialized iterator，它只 expose 该 range 内的 national holidays。从 client 的角度来看，它们将以相同的方式表现，而识别特定 days 的复杂 logic 将隐藏在这些 iterator implementations 内部。

            - In Java, we have `Iterator<E>`, a generic interface in the `java.util` package, which is commonly used for working with collections. If you are going to implement the Iterator pattern, we recommend using the available Java interface because it will allow for easy integration with other Java libraries and frameworks. 

          - Conclusion

            - 在这个 topic 中，你学习了如何 implement 和 use Java 中最流行的 design patterns 之一。当然，如果你有一个简单的 collection，没有任何复杂的 iteration logic，你可以轻松地不使用 Iterator pattern。然而，如果你需要 implement 复杂的 iteration logic 或特殊的 data structure，你可能想使用这个 pattern，使你的 code 的工作变得简单且可预测。

            - 如果你发现 Iterator pattern 很熟悉，不要感到惊讶——它被广泛使用，例如在 Collections framework 中，而且很可能你已经多次遇到过它。
