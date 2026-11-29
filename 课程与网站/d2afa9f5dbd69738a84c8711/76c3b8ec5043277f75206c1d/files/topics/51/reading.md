# Standard functional interfaces

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functions

###### Standard functional interfaces

          - 你已经学习了如何创建和使用 [functional interfaces](https://hyperskill.org/learn/step/3623)。然而，当你需要它用于常见用例时，你不必每次都创建自己的 functional interface。相反，你可以使用 Java 8 中提供的、可在 `java.util.function` package 中找到的 built-in functional interfaces。在本主题中，你将了解 built-in functional interfaces、它们的类型和 naming conventions，以及如何使用它们。

          - functional interfaces 的分组

            - `java.util.function` package 中提供的所有 functional interfaces 可以分为五组：

              - **functions**，它们接受 arguments 并产生 results；

              - **operators**，它们产生与其 arguments 相同类型的 results（function 的一种特殊情况）；

              - **predicates**，它们接受 arguments 并返回 boolean values（boolean-valued function）；

              - **suppliers**，它们不接受任何内容并返回值；

              - **consumers**，它们接受 arguments 且不返回 result。

            - ![](../../media/68d0fcaa80dd2955848938aff6e5c162b5c219b38e63b9d52cad57970bab02ed.png)

            - 同一组中的 functional interfaces 可能在 arguments 的数量上有所不同，并且既可以是 generic 的，也可以是非 generic 的。

          - Naming convention

            - 得益于 `java.util.function` package 中 functional interfaces 的 naming conventions，你只需查看接口的名称前缀就能轻松理解其特性，这些前缀可能表示以下内容：

              - operation 所接受的 parameters 数量。前缀 *Bi* 表示 function、predicate 或 consumer 接受两个 parameters。与 *Bi* 前缀类似，*Unary* 和 *Binary* 前缀分别表示 operator 接受一个或两个 parameters。

              - input parameters 的类型。*Double*、*Long*、*Int* 和 *Obj* 前缀表示 input value 的类型。例如，`IntPredicate` interface 表示一个接受 `int` 类型值的 predicate。

              - output parameter 的类型。*ToDouble*、*ToLong* 和 *ToInt* 前缀表示 output value 的类型。例如，`ToIntFunction<T>` interface 表示一个返回 `int` 类型值的 function。

            - 注意，一些 functional interfaces 具有组合前缀。这仅仅意味着你需要考虑每个前缀来应用所列出的规则。例如，查看 `DoubleToIntFunction` interface 的前缀，我们可以看到它接受 `double` 类型的值并返回 `int` 类型的值。

          - 带示例的 Standard functional interfaces

            - 让我们看看五组 standard functional interfaces 中每一组的示例。

            - **1) Functions**

            - 每个 function 接受一个值作为 parameter 并返回单个值。例如，`Function<T, R>` 是一个 generic interface，它表示一个接受 `T` 类型值并产生 `R` 类型 result 的 function。

            - 
              ~~~
              // String to Integer function
              Function<String, Integer> converter = Integer::parseInt;
              converter.apply("1000"); // the result is 1000 (Integer)
              
              // String to int function
              ToIntFunction<String> anotherConverter = Integer::parseInt;
              anotherConverter.applyAsInt("2000"); // the result is 2000 (int)
              
              // (Integer, Integer) to Integer function
              BiFunction<Integer, Integer, Integer> sumFunction = (a, b) -> a + b;
              sumFunction.apply(2, 3); // it returns 5 (Integer)
              ~~~
              

            - **2) Operators**

            - 每个 operator 都 takes 并 returns 相同 type 的 values。例如，`UnaryOperator<T>` 表示一个 operator，它 accepts 一个 type 为 `T` 的 value，并 produces 一个相同 type `T` 的 result。

            - 
              ~~~
              // Long to Long multiplier
              UnaryOperator<Long> longMultiplier = val -> 100_000 * val;
              longMultiplier.apply(2L); // the result is 200_000L (Long)
              
              // int to int operator
              IntUnaryOperator intMultiplier = val -> 100 * val;
              intMultiplier.applyAsInt(10); // the result is 1000 (int)
              
              // (String, String) to String operator
              BinaryOperator<String> appender = (str1, str2) -> str1 + str2;
              appender.apply("str1", "str2"); // the result is "str1str2"
              ~~~
              

            - **3) Predicates**

            - 每个 predicate 都 accepts 一个 value 作为 parameter，并 returns `true` 或 `false`。例如，`Predicate<T>` 是一个 generic interface，它表示一个 predicate，该 predicate accepts 一个 type 为 `T` 的 value，并 produces 一个 boolean-valued result。

            - 
              ~~~
              // Character to boolean predicate
              Predicate<Character> isDigit = Character::isDigit;
              isDigit.test('h'); // the result is false (boolean)
              
              // int to boolean predicate
              IntPredicate isEven = val -> val % 2 == 0;
              isEven.test(10); // the result is true (boolean)
              ~~~
              

            - **4) Suppliers**

            - 每个 supplier 都 accepts 无 parameters，并 returns 单个 value。例如，`Supplier<T>` 表示一个 supplier，它 accepts 无 arguments，并 returns 一个 type 为 `T` 的 value。

            - 
              ~~~
              Supplier<String> stringSupplier = () -> "Hello";
              stringSupplier.get(); // the result is "Hello" (String)
              
              BooleanSupplier booleanSupplier = () -> true;
              booleanSupplier.getAsBoolean(); // the result is true (boolean)
              
              IntSupplier intSupplier = () -> 33;
              intSupplier.getAsInt(); // the result is 33 (int)
              ~~~
              

            - **5) Consumers**

            - 每个 consumer 都 accepts 一个 value 作为 parameter，并 returns 无 output。例如，`Consumer<T>` 是一个 interface，它表示一个 consumer，该 consumer accepts 一个 type 为 `T` 的 value，并 returns 无 result。

            - 
              ~~~
              // it prints a given string
              Consumer<String> printer = System.out::println;
              printer.accept("!!!"); // It prints "!!!"
              ~~~
              

          - Conclusion

            - 在本主题中，我们观察了一组 built-in functional interfaces，它们可以分为五组。其中每一个都可以用作 [lambda expression](https://hyperskill.org/learn/step/3623) 或 [method reference](https://hyperskill.org/learn/step/3623)。重要的是，lambda expression（或 method reference）的 input parameters 和 [return value](https://hyperskill.org/learn/step/3623) 要与 functional interface 中呈现的单个 [abstract method](https://hyperskill.org/learn/step/3623) 的 input parameters 和 return value 相对应。此外，我们还观察了 interface naming conventions，并弄清了 name prefixes 如何指示 input parameters 的数量以及 input 和 output values 的 type。之后，我们将观察如何一起使用 generic 和 primitive-specialized standard functional interfaces。
