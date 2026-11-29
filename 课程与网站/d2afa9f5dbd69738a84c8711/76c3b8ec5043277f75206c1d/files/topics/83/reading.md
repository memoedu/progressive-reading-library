# Type Bounds

## Computer science

### Programming languages

#### Java

##### Code organization

###### Generic programming

###### Generics essentials

###### Type Bounds

          - Introduction

            - 在之前的文章中，我们提到过 generics 可以接受任何类型的 parameter，并使复用一些代码成为可能。现在让我们考虑一个例子，它将揭示 generics 的另一个方面。设想我们有一个 generic `Storage<T>` class，它可以包含任何 class 的 objects。但在某些情况下，我们希望限制这些 objects。例如，我们可以说，这个 storage 必须只能包含 books。在这类情况下，我们应该使用 type bounds。

          - Usage

            - 让我们更仔细地看看 type bounds。考虑这段代码：

            - 
              ~~~
              class Storage<T> {
                  private T nameOfElements;
                  //other methods
              }
              ~~~
              

            - 我们可以把任何类型的 object 放进 `Storage<T>` 中。如前所述，我们希望限制这个 class 只能存储 books。假设我们有一个 `Books` class 来表示所有 books。那么我们可以通过添加 `<T extends Books>` 来实现我们的限制：

            - 
              ~~~
              class Storage<T extends Books> {
                  private T nameOfElements;
                  //other methods
              }
              ~~~
              

            - 让我们创建三个 classes：

            - 
              ~~~
              public class Books { }
              public class Brochures extends Books { }
              public class Computers { }
              ~~~
              

            - 现在创建三个 `Storage` objects 会导致不同的结果：

            - 
              ~~~
              Storage<Books> storage1 = new Storage<>(); //no problem
              Storage<Brochures> storage2 = new Storage<>(); //no problem
              Storage<Computers> storage3 = new Storage<>(); //a compile-time error
              ~~~
              

            - 前两行将毫无问题地 compile。然而，第三行将返回一个 error：`Type parameter 'Computers' is not within its bound; should extend Books.` 由于这是一个 [compile-time error](https://hyperskill.org/learn/step/8216)，我们在它出现在真实 application 中之前就 catch 了这个问题。因此，type bounds 是安全可用的。

            - 注意，`extends` 不仅可以表示某个 class 的 extension，还可以表示某个 interface 的 implementation。一般来说，这个词被用作 normal classes 的 extension 的替代，而不是 [generic classes](https://hyperskill.org/learn/step/8216)。试图 extend 一个 generic class（例如 `Storage<Brochures> extends Storage<Books>`）将导致一个 error。

          - Principles

            - Type bounding 涉及两个 keywords，"extends" 和 "super"，每个都有各自调节其使用的规则。然而，在本主题中，我们处理 type bounds 最常见的用法：用 "extends" keyword 设置一个 upper bound。我们将在 "Wildcards" 主题中进一步了解这些 keywords 背后的 principles。

            - 注意，在底层，每个声明为 [type variable](https://hyperskill.org/learn/step/8216) 的 [type parameter](https://hyperskill.org/learn/step/8216) 都有一个 bound。如果没有声明 bound，那么 `Object` 就是那个 bound。因此，

            - 
              ~~~
              class SomeClass<T> {...}
              ~~~
              

            - 等价于

            - 
              ~~~
              class SomeClass<T extends Object> {...}
              ~~~
              

          - Multiple bounds

            - 一个 type variable 可以有一个单一的 [type bound](https://hyperskill.org/learn/step/8216)：

            - 
              ~~~
              <T extends A>
              ~~~
              

            - 或者有多个 bounds：

            - 
              ~~~
              <T extends A & B & C & ...>
              ~~~
              

            - 第一个 type bound（"A"）可以是一个 class 或一个 interface。其余的 type bounds（从 "B" 起）必须是 interfaces。

            - 注意：如果 `T` 有一个是 class 的 bound，那么这个 class 必须被首先指定！否则，就会出现一个 compile-time error：

            - 
              ~~~
              <T extends B & C & A & ...> //an error if A is a class
              ~~~
              

          - Conclusion

            - Type bounds 被广泛用于限制 type parameters。type bounds 最常见的用法是用 `extends` keyword 设置 upper bounds。然而，某些情况需要使用 wildcards，这是一个与 type bounds 密切相关的主题。你将在下一篇文章中了解 wildcards。
