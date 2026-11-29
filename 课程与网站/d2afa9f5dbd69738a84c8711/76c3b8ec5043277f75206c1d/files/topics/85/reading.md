# Wildcards

## Computer science

### Programming languages

#### Java

##### Code organization

###### Generic programming

###### Generics essentials

###### Wildcards

          - 之前，当我们在讨论 type bounds 时，我们提到了 *Wildcards* 作为一种服务于类似目的并且有广泛应用的 feature。

          - Wildcards 是一种特定的 Java 工具，它允许实现不同 generic objects 之间的某种 compatibility。本质上，wildcard 就是 "**?"** 符号，用于表示一个 class、method 或 field 与不同的 [type parameters](https://hyperskill.org/learn/step/9455) 兼容。

          - 为什么是 Wildcards？

            - 作为一种 [object-oriented](https://hyperskill.org/learn/step/9455) 语言，Java 依赖于 inheritance 的概念。但由于 generics 是 type-safe structures，不可能为 generic objects 引入 inheritance。

            - 为了说明这个问题，让我们考虑两个 classes：

            - 
              ~~~
              class Book {}
              class Album extends Book {}
              ~~~
              

            - 我们可能会假设一个 albums 的 list 可以被当作一个 books 的 list，因为 `Album` 是 `Book` 的 subclass。但 compiler 的想法不同：

            - 
              ~~~
              List<Album> albums = new ArrayList<>();
              List<Book> books = albums; // compile-time error
              ~~~
              

            - 问题的根源在于 `List<Album>` 不是 `List<Book>` 的 subclass：inheritance 不适用于 [generic classes](https://hyperskill.org/learn/step/9455)。这种行为被称为 invariance。`Album` extends `Book` 并不重要，因为像 `List<T>`、`Set<T>` 等 containers 被当作独立的 classes 对待。

            - 上面的例子正是 wildcards 可以帮上忙的地方。用 wildcards 声明的 generic class 或 method 可以避免 inheritance 问题。要实现 wildcards，在 angle brackets 内使用 "?"（`<?>`）。让我们用它来解决 compiler error：

            - 
              ~~~
              List<Album> albums = new ArrayList<>();
              List<? extends Book> albumsAndBooks = albums; // it is ok
              ~~~
              

            - 或者

            - 
              ~~~
              List<Album> albums = new ArrayList<>();
              List<? super Album> albumsAndBooks = albums; // it is ok as well
              ~~~
              

            - Wildcards 通常与 type bounds 一起使用。在 type bounds 文章中，我们学习了如何使用 `extends` keyword；现在我们还要看一看 `super` keyword。由于 wildcards 与 type bounding 一起使用，它们可以分为三组：*unbounded* wildcards、*upper bounded* wildcards 和 *lower bounded* 的 wildcards。

          - Upper Bounded Wildcards

            - Upper Bounded Wildcards 用于我们想要设置 upper bound 的时候。它用 `extends` keyword 设置：

            - 
              ~~~
              ? extends ReferenceType
              ~~~
              

            - 这段代码可以读作“任何是 `ReferenceType` 的 subtype 的 type”。换句话说，如果 `S` 是 `T` 的 subtype，那么 type `List<S>` 就被认为是 `List<? extends T>` 的 subtype。这种特性被称为 covariance。

            - 假设我们的程序表示一个 library，我们只想存储不同类型的 books：normal books、booklets、photo albums 等等。我们如何避免存储其他 media types，比如 audio recordings？假设我们还有两个 classes：

            - 
              ~~~
              public class Booklet extends Book {}
              public class AudioFile {}
              ~~~
              

            - 我们可以使用 wildcards 创建一个只存储不同类型的 books 的 list：

            - 
              ~~~
              List<? extends Book> storage = new ArrayList<>();
              
              List<Album> albums = new ArrayList<>();
              storage = albums; // it works, Album is a subtype of Book
              
              List<Booklet> booklets = new ArrayList<>();
              storage = booklets; // it works, Booklet is a subtype of Book
              
              List<AudioFile> recordings = new ArrayList<>();
              storage = recordings; // compile-time error, AudioFile is not a subtype of Book
              ~~~
              

            - 通过使用 upper-bounded wildcard，我们确保了 storage variable 只能被设置为 `Book` 的 subtypes。

            - 现在让我们考虑 upper bounding 的另一个限制。

            - 
              ~~~
              /**
              * Hierarchy: Book -> Album
              *                 -> Booklet
              * Allowed types: List<Book>, List<Album>, List<Booklet>
              */
              public void upperBoundedMethod(List<? extends Book> books) {
                  Book book = books.get(0); // It is fine
              
                  books.add(new Album()); // compile-time error
                  books.add(new Book());  // compile-time error
                  books.add(null); // also fine, because null is a special type-independent value
              }
              ~~~
              

            - 令人惊讶的是，`upperBoundedMethod` 的一些行不会 compile。Upper bounded wildcards 能够以 `Book` type 读取内容，但它们不能写入任何内容，除了 null value。

            - 让我们解释这些 read 和 write permissions 背后的逻辑。因为该 method 接受由 `Book` 或其任何 subtypes（`List<Book>`、`List<Album>` 或 `List<Booklet>`）参数化的 lists，任何 argument 都可以作为 type `Book` 的 object 被读取。然而，写入 wildcard argument 是被禁止的，以避免 runtime errors。要明白为什么，假设传入了一个 `List<Album>`，但随后我们尝试向这个 list 添加一个 `Book` 的 instance。这个 `Book` object 将来会被当作一个 `Album` object 对待，这很可能导致 runtime error。

          - Lower Bounded Wildcards

            - Lower bounded Wildcards 通过 `super` keyword 引入，后面跟着 lower bound：

            - 
              ~~~
              ? super ReferenceType
              
              ~~~
              

            - 这意味着“任何是 `ReferenceType` 的 supertype 的 type”。例如，如果 `S` 是 `T` 的 supertype，那么 `List<S>` 就被认为是 `List<? super T>` 的 supertype。这个特性叫做 contravariance。

            - 让我们再想想 books。现在我们想写代码，使一个 `Albums` 及其 superclasses 的 list 能够被添加到一个 general library 中。

            - 看看下面的代码：

            - 
              ~~~
              List<? super Album> storage = new ArrayList<>();
              
              List<Album> albums = new ArrayList<>();
              storage = albums; // it works
              
              List<Book> books = new ArrayList<>();
              storage = books; // it works, Book is a supertype for Album
              
              List<Booklet> booklets = new ArrayList<>();
              storage = booklets; // compile-time error, Booklet is not a supertype for Album
              ~~~
              

            - 这里我们确保只有 `Album` class 的 supertypes 才能被添加到 storage 中。

            - 现在让我们考虑 lower bounding 的一些 limitations。

            - 
              ~~~
              /**
              * Hierarchy: Album <- Book <- Object  
              * Allowed types: List<Album>, List<Book>, List<Object>
              */
              public void lowerBoundedMethod(List<? super Album> albums) {
                  Object object = albums.get(0); // it is ok. Object is upper bound of Album
                  Book book = albums.get(0);     // compile-time error
                  Album album = albums.get(0);   // compile-time error
              
                  albums.add(new Object()); // compile-time error
                  albums.add(new Book());   // compile-time error
                  albums.add(new Album());  // OK
                  albums.add(null);         // OK, null is type-independent
              }
              ~~~
              

            - 与 upper-bounded wildcards 类似，涉及 lower-bounded wildcards 的某些 actions 会导致 compile-time errors。由于 `List<Album>`、`List<Book>`、`List<Object>` 中的任何一个都可以被传递给 `lowerBoundedMethod`，我们无法断言被读取的 object 具有 `Album` 或 `Book` 的 type。我们只能确定它具有 `Object` 的 type，因为所有 classes 都继承自 `Object`。

            - 虽然 `Object` 是唯一能从 albums 中读取的 type，但 `Album` 是唯一能被添加的 type。原因是只有 `Album` 的 instance 才能同时被视为 `Book` 和 `Object` 的 instance。如果我们试图添加 `Book` 的 instance，这个 instance 将来会被当作 `Album` 处理。compiler 通过发出 compiler-time warning 来防止此类 errors。

          - Get and Put Principle

            - 要决定应该使用 extends 还是 super，值得记住 Get and Put principle：

              - 当你只从 structure 中 get values 时（即当你只使用 getters 或类似 methods 时），使用 upper bounded wildcards。

              - 当你只 put values 到 structure 中时（即当你只使用 setters 或类似 methods 时），使用 lower bounded wildcards。

              - 当你既 get 又 put values 时（即当你需要同时使用 getters 和 setters 时），使用 Unbounded Wildcards（简单地 <?>）。

            - Note that putting values may require an extra step to avoid errors — we discuss this in the following section.

            - 为了记住这个 principle，你也可以使用 PECS：Producer Extends, Consumer Super。这意味着如果你从 generic class、method 或任何其他产生你所需内容的 object 中 get 一个 value，你就使用 extends。如果你 put 或 set 一个 value 到 generic class、method 或任何其他消费你所放入内容的 object 中，你就使用 super。

            - 记住，除了 null value 之外，不可能 put 任何东西到用 `extends` wildcard 声明的 type 中，null value 可以表示任何 [reference type](https://hyperskill.org/learn/step/9455)。同样，除了 `Object` 的 instance（每个 reference type 的 parent）之外，也不可能从用 super wildcard 声明的 type 中 retrieve 任何东西。

            -  You cannot use both a lower and an upper bound in wildcards or type bounds.

            - 注意，与 `extends` 或 `super` keyword 一起使用的 class 或 interface 本身也包含在 inheritance 中。例如，`Box<T>` 与 `Box<? extends T>` 和 `Box<? super T>` 是 compatible 且 covariant 的。

            - 还要注意，unbounded wildcard `?` 等价于 `? extends Object`。

            -  Remember that the purpose of inheritance prohibition in generics is to prevent run-time errors; otherwise, generics would lose their type safety.

          - Wildcard capture

            - 让我们考虑这个 example：

            - 
              ~~~
              public static void reverse(List<?> list) {
                List<Object> tmp = new ArrayList<Object>(list);
                for (int i = 0; i < list.size(); i++) {
                  list.set(i, tmp.get(list.size() - i - 1)); // compile-time error
                }
              }
              ~~~
              

            - 是什么导致了 [compile-time error](https://hyperskill.org/learn/step/9455)？回想一下，`<?> `is equivalent to `<? extends Object>`。compiler 发出 error 信号，因为它不知道被写入 list 的 object 的 type。这个 scenario 被称为 [wildcard capture](https://hyperskill.org/learn/step/9455) problem，可以通过这个 trick 解决：

            - 
              ~~~
              public static void reverse(List<?> list) { 
                reverseCaptured(list); 
              }
              
              private static <T> void reverseCaptured(List<T> list) {
                List<T> tmp = new ArrayList<T>(list);
                for (int i = 0; i < list.size(); i++) {
                  list.set(i, tmp.get(list.size() - i - 1));
                }
              }
              ~~~
              

            - 这里我们引入了一个 helper method `reverseCaptured`，它有一个 certain type `T` 的 parameter，用于 a list 的所有 elements。这个 method 是 error-free 的，因为它只是一个 [generic method](https://hyperskill.org/learn/step/9455)；它不会因为 wildcards 而面临任何 restrictions。

          - Conclusion

            - Wildcards 是一种方便且安全的方式，用于实现 Generics 中 inheritance 的 equivalent。它们用 `<?>` symbol 声明，并被广泛与 upper or lower bounds 一起使用来 restrict type parameters。
