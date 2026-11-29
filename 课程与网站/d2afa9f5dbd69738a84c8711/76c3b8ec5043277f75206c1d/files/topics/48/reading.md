# Functional interfaces

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functions

###### Functional interfaces

          - 在这个 topic 中，你将学习一个称为 **[functional interfaces](https://hyperskill.org/learn/step/11636)** 的新概念。这是至关重要的知识，因为这类 interfaces 允许 developers 在 OOP 的概念之上使用 functional programming，并且在某种意义上把这两个世界连接起来。正是 functional interfaces 使得使用 [lambda expressions](https://hyperskill.org/learn/step/11636)、[method references](https://hyperskill.org/learn/step/11636) 以及其他 functional 内容成为可能。我们假设你已经熟悉 interfaces、lambda expressions 和 [anonymous classes](https://hyperskill.org/learn/step/11636)。现在我们将向你展示它们彼此之间是如何全部联系起来的。

          - Functions 与 interfaces

            - 如果一个 interface 只包含**一个** **[abstract method](https://hyperskill.org/learn/step/11636)**（这样的 interface 有时称为 **SAM type**），那么它可以被视为一个 function。除了通过 inheritance 或 anonymous classes 实现 interfaces 的标准方式之外，这些 interfaces 还可以通过使用 lambda expression 或 method reference 来实现。

            - 下面是标准 `Function<T, R>` interface 的一个 clone，它演示了基本思想：

            - 
              ~~~
              @FunctionalInterface 
              interface Func<T, R> { 
                  R apply(T val); // single abstract method
              }
              ~~~
              

            - annotation `@FunctionalInterface` 用于标记 functional interfaces，并在某个 interface 不满足 functional interface 的要求时引发 compile-time error。使用这个 annotation 不是强制性的，但推荐使用。

            - `Func<T, R>` interface 满足成为 functional interface 的要求，因为它有一个 `apply` method，该 method 接受一个 `T` 类型的值并返回一个 `R` 类型的结果。

            - 下面是一个实现这个 custom interface 的 lambda expression 示例：

            - 
              ~~~
              Func<Integer, Integer> multiplier10 = n -> n * 10;
              System.out.println(multiplier10.apply(5)); // 50
              ~~~
              

            - 以类似的方式，所有 standard functions 都可以表示为 functional interfaces，包括 `BiFunction<T, U, R>`。functional interfaces 的概念是代替使用 regular methods 来对 functions 建模的另一种方式。

            - 值得注意的是，`static` 和 `default` methods 在 functional interfaces 中是允许的，因为这些 methods 不是 abstract：

            - 
              ~~~
              @FunctionalInterface 
              interface Func<T, R> { 
                  R apply(T val);
              
                  static void doNothingStatic() { }
              
                  default void doNothingByDefault() { } 
              }
              ~~~
              

            - 这个 interface 同样是一个有效的 functional interface。

          - 实现 functional interfaces

            - 有几种方式可以实现一个 functional interface。正如你从之前的 OOP 理论中所知，不可能直接创建一个 interface 的 instance。那么我们应该怎么做呢？

            - 首先，我们应该实现这个 interface 以创建一个 [concrete class](https://hyperskill.org/learn/step/11636)。然后，创建这个 concrete class 的一个 instance。主要要求是实现 `apply` method 以获得具体的行为。

            - 让我们考虑三种实现方式。

            - **1) Anonymous classes。** 

            - 当然，像任何其他 interface 一样，functional interface 可以通过使用 anonymous class 或 regular inheritance 来实现。

            - 为了实现一个 functional interface，让我们创建一个 anonymous class 并 override `apply` method。被 override 的 method 计算给定值的平方：

            - 
              ~~~
              Func<Long, Long> square = new Func<Long, Long>() {
                  @Override
                  public Long apply(Long val) {
                      return val * val;
                  }
              };
              
              long val = square.apply(10L); // the result is 100L
              
              ~~~
              

            - 在这个例子中，我们对一个 math function 建模，它计算给定值的平方。这段代码完全可行，但有点不清晰，因为它包含大量额外字符却只执行一行有用的代码。

            - 我们不会给你 regular class 的示例，因为它有相同（甚至更多）的缺点。

            - **2) Lambda expressions。** 

            - 一个 functional interface 也可以被 implemented 和 instantiated，通过使用一个 lambda expression。

            - 这里有一个 lambda expression，它与上面的 anonymous class 具有相同的 behavior：

            - 
              ~~~
              Func<Long, Long> square = val -> val * val; // the lambda expression
              
              long val = square.apply(10L); // the result is 100L
              
              ~~~
              

            - 这个 functional interface 的 type（左侧）和这个 lambda 的 type（右侧）从语义角度看是相同的。一个 lambda expression 的 parameters 和 result 对应于这个 functional interface 的 **a single abstract method** 的 parameters 和 result。

            - 创建 lambda expression 的代码可能看起来像是创建了一个 interface type 的 object。如你所知，这是不可能的。实际上，Java compiler 会自动创建一个特殊的 intermediate class，它 implements 这个 functional interface，然后创建这个 class 的一个 object，而不是一个 interface type 的 object。这样一个 class 的 name 可能看起来像 `Functions$$Lambda$14/0x0000000100066840` 或类似的东西。

            - **3) Method references。**

            - 实现 functional interface 的另一种方式是使用 method references。在这种情况下，一个 method 的 arguments 的 number 和 type 以及 return type 应当与一个 functional interface 的 single abstract method 的 arguments 的 number 和 types 以及 return type 相匹配。

            - 假设有一个 method `square`，它接收并返回一个 `long` value：

            - 
              ~~~
              class Functions {
              
                  public static long square(long val) {
                      return val * val;
                  }
              }
              ~~~
              

            - 这个 method 的 argument 和 return type 符合 `Func<Long, Long>` functional interface。这意味着我们可以创建一个 method reference 并将其赋值给 `Func<Long, Long>` type 的一个 object：

            - 
              ~~~
              Func<Long, Long> square = Functions::square;
              ~~~
              

            - 请记住，compiler 会创建一个 intermediate hidden class，它以类似于 lambda expressions 情况的方式 implements `Func<Long, Long>` interface。

            - 通常，method references 比相应的 lambda expressions 更具可读性。在可能的情况下，尽量优先采用这种实现和实例化 functional interfaces 的方式。

          - 结论

            - 以下是本主题的要点：

              - 一个 functional interface 是一种特殊的 interface，它包含一个 single abstract method，尽管它也可以包含 `static` 和 `default` methods；

              - 一个 functional interface 可以通过一个 lambda expression 或一个 method reference 被 implemented 和 instantiated；

              - Java [compiler](https://hyperskill.org/learn/step/11636) 会为 lambda expressions 和 method references 自动创建特殊的 hidden classes；

              - 可以使用 `@FunctionalInterface` annotation 来强制检查一个 interface 是否满足 functional interfaces 的要求；

              - 在 Java 中，functional programming 是建立在 OOP 之上的，尤其是 interfaces 和 polymorphism。
