# Generic methods

## Computer science

### Programming languages

#### Java

##### Code organization

###### Generic programming

###### Generics essentials

###### Generic methods

          - 在之前的话题中，我们讨论了 [generic classes](https://hyperskill.org/learn/step/3606) 以及如何使用它们。但 Java 也有非常有用的 [generic methods](https://hyperskill.org/learn/step/3606)。Generic methods 允许将 [type parameters](https://hyperskill.org/learn/step/3606) 传递给一个 method 并在其逻辑中使用。它们也允许一个 type parameter 作为 return type。

          - 所有 methods 都可以声明它们自己的 type parameters，无论它们属于哪个 class。这意味着一个 non-generic class 可以包含 generic methods。

          - [Static methods](https://hyperskill.org/learn/step/3606) 不能使用它们所属 class 的 type parameters！这些 methods 所属 class 的 type parameters 只能用在 [instance methods](https://hyperskill.org/learn/step/3606) 中。如果你想在一个 static method 中使用 type parameters，就声明这个 method 自己的 type parameters。

          - 让我们看一些 generic static 和 instance methods 的例子，并了解它们是如何被使用的。

          - Generic static methods

            - 下面的 static method 被声明为 generic。用尖括号包围的 generic type `T` 的 declaration 允许我们在该 method 中使用这个 type。我们提醒你，它可以属于一个 generic 或 non-generic class，因为这对 generic methods 来说无关紧要。

            - 
              ~~~
              public static <T> T doSomething(T t) {
                  return t;
              }
              ~~~
              

            - type parameter `T` 可以用来声明 return type 以及该 method 的 arguments 的 type。一个 generic method 也可以接受或 [return values](https://hyperskill.org/learn/step/3606) 非 generic types。例如，下面的 method 接受一个 generic array 并返回其 size 作为一个 `int`。

            - 
              ~~~
              public static <E> int length(E[] array) {
                  return array.length;
              }
              ~~~
              

            - 一个 generic method 的 body 的声明方式与任何其他 method 一样。

            - 我们可以将一个 integers 的 array 传递给之前定义的 method，并求出它的 length：

            - 
              ~~~
              Integer[] array = { 1, 2, 3, 4 };
              int len = length(array); // pass an array of Integers
              ~~~
              

            - 我们可以用这同一个 method 来求一个 Strings 的 array（或任何其他 [reference type](https://hyperskill.org/learn/step/3606)）的 length。

            - 
              ~~~
              String[] stringArray = { "a", "b", "c", "d" };
              len = length(stringArray); 
              ~~~
              

            - 回想一下，type parameters 只能表示 reference types，而不能表示 [primitive types](https://hyperskill.org/learn/step/3606)。

            - 作为 generic method 的另一个例子，看看一个打印 generic array 的 elements 的 method。

            - 
              ~~~
              public static <E> void print(E[] array) {
                  for (int i = 0; i < array.length; i++) {
                      System.out.print(array[i] + " ");
                  }
                  System.out.println();
              }
              ~~~
              

            - 让我们创建一个 array 并用这个 method 打印它。

            - 
              ~~~
              Character[] characters = { 'a', 'b', 'c' };
              print(characters);
              ~~~
              

            - 输出将会是：

            - 
              ~~~
              a b c 
              ~~~
              

            - 在这个例子中，我们在该 method 的 [declaration](https://hyperskill.org/learn/step/3606) 中使用了 `void` keyword，因为该 method 不返回任何东西。

            - 就像在 generic classes 中一样，type parameter section 可以包含多个用逗号分隔的 type parameters。

            - 例如，下面的 method 声明了两个 type parameters。

            - 
              ~~~
              public static <T, U> void method(T t, U u) {
                  // do something
              }
              ~~~
              

            - Static generic methods 常被用来编写不依赖于它们所操作的 type 的 generic algorithms。当该 method 必须独立于它所属的 class 使用时，这会很方便。我们经常使用 generic static methods 对 arrays 和 collections 进行不同的 operations：sorting 一个 array、在 collection 中 searching 一个 value、reversing 一个 array，等等。

          - Generic instance methods

            - 就像 static methods 一样，instance methods 也可以拥有它们自己的 type parameters。与 static methods 相比，它们的 declaration 没有区别，只是缺少 `static` keyword。

            - 
              ~~~
              class SimpleClass {
               
                  public <T> T getParameterizedObject(T t) {
                      return t;
                  }
              }
              ~~~
              

            - 上面的 class 不提供 type parameter，所以我们必须在这个 method declaration 中指定 type parameter，以 make 这个 method `getParameterizedObject` generic。

            - 注意，在这个 example 中，我们不能把 `T` 用作这个 class 中某个 field 的 type，因为它属于这个 method 而不是这个 class 本身。

            - 现在我们可以 create 这个 class 的一个 instance 并 invoke 这个 method。它将 return 一个与传入的 value 具有相同 type 的 value。

            - 
              ~~~
              SimpleClass instance = new SimpleClass();
              Integer value = instance.getParameterizedObject(601); // this will return 601
              ~~~
              

            - 尽管 generic methods 可以属于 non-generic classes，但更常见的是 generic method 属于一个也是 generic 的 class。下面是一个包含 generic instance method 的 generic class 的 example。

            - 
              ~~~
              class SimpleClass<T> {
               
                  public <U> T getParameterizedObject(T t, U u) {
                      return t;
                  }
              }
              ~~~
              

            - 这个 method 接收这个 class 的 type（`T`）和这个 method 自己的 type（`U`）的 arguments。因为 `T` 已经在 class header 中 declared，这个 method 只需 declare generic type `U`。这个 method returns 类型为 `T` 的 variable。

          - Conclusion

            - Generic methods 对 programmers 来说是 must-have，因为它们允许我们把 type parameters 的 scope 限制到单个 function。generic methods 中的 type parameters 可以用作 return types，也可以用作传递给这个 function 的 arguments 的 types。static 和 instance methods 都可以是 generic。
