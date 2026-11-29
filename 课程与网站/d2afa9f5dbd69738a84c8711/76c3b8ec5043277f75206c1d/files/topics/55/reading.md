# Currying

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functions

###### Currying

          - 既然 functions 可以被视为 objects，它们就可以作为 results 从其他 functions 中 returned。这让我们可以使用一种特殊的 programming 风格，在这种风格中我们逐个向一个 function 传递 arguments，并获得 functions 作为 intermediate results。这是一项相当 advanced 的 technique，所以你不必在每次可以的时候都使用它，但了解这样一个 option 是有用的。

          - Returning functions

            - 当我们将一个 function 视为一个 object 时，我们可以接受它作为一个 argument，并将它作为一个 value 返回。

            - 这里有一个 example：

            - 
              ~~~
              public static IntBinaryOperator sumF(IntUnaryOperator f) {
                  return (a, b) -> f.applyAsInt(a) + f.applyAsInt(b);
              } 
              ~~~
              

            - `sumF` method 接受一个带 integer argument 的 operator `f`，并返回另一个带两个 integer arguments 的 operator。在 method body 中，构造并返回一个接受两个 arguments 的 [anonymous function](https://hyperskill.org/learn/step/3579)。这个 function 将 `f` 应用于它的每个 arguments，并对 results 进行汇总。

            - 现在我们可以做什么？我们只需从 method 中返回这个 function，将它保存到 `sumOfSquares` variable，并向它应用一些 values：

            - 
              ~~~
              // build a new sumOfSquares operator
              IntBinaryOperator sumOfSquares = sumF(x -> x * x);
              
              // the sum is equal to 125 (5 * 5 + 10 * 10)
              long sum = sumOfSquares.applyAsInt(5, 10);
              ~~~
              

            - 这里还有一些 examples：

            - 
              ~~~
              // sum of two identities: 0 + 10 = 10
              long sumOfIdentities = sumF(x -> x).applyAsInt(0, 10);
              
              // sum with coefficients: 10 * 2 + 11 * 2 = 42
              long sumWithCoefficient = sumF(x -> x * 2).applyAsInt(10, 11);
              
              // sum of two cubes: 3 * 3 * 3 + 8 * 8 * 8 = 539
              long sumOfCubes = sumF(x -> x * x * x).applyAsInt(3, 8);
              ~~~
              

            - 如你所见，返回 functions 的可能性提供了一种构建复杂且通用 functions 的简便方式。

          - Currying functions

            - **Currying** 是一种 technique，用于将一个接受多个 parameters 的 function 的 evaluation 转换为对一系列 functions 的 evaluating，每个 function 只有一个 argument。这项 technique 以最初开发它的数学家 [Haskell Curry](https://en.wikipedia.org/wiki/Haskell_Curry) 命名。让我们看看如何在 Java 中使用它。

            - 首先，让我们比较一个 regular function 和一个 curried function：

            - 
              ~~~
              IntBinaryOperator notCurriedFun = (x, y) -> x + y; // not a curried function
              
              IntFunction<IntUnaryOperator> curriedFun = x -> y -> x + y; // a curried function
              
              ~~~
              

            - 我们可以定义一个带三个 arguments 的 curried function，然后逐个应用 arguments：

            - 
              ~~~
              // curried function
              IntFunction<IntFunction<IntFunction<Integer>>> fff = x -> y -> z -> x * y + z;
              
              // fff returns a curried function y -> z -> 2 * y + z
              IntFunction<IntFunction<Integer>> ff = fff.apply(2);
              
              // ff returns a curried function z -> 2 * 3 + z
              IntFunction<Integer> f = ff.apply(3);
              
              // f returns 7
              int result = f.apply(1);
              
              ~~~
              

            - 一个更短的 example：

            - 
              ~~~
              // here the result is equal to 153
              int anotherResult = fff.apply(10).apply(15).apply(3);
              ~~~
              

            - 让我们重写前面 example 中的 `sumF` method。与其从中返回一个 function，我们可以编写一个 curried function，然后以同样的方式使用它：

            - 
              ~~~
              Function<IntUnaryOperator, IntBinaryOperator> sumF = 
                      (f) -> (a, b) -> f.applyAsInt(a) + f.applyAsInt(b);
              
              // build a new sumOfSquares operator in terms of sumF
              IntBinaryOperator sumOfSquares = sumF.apply(x -> x * x);
              
              // the sum is equal to 125 again
              long sum = sumOfSquares.applyAsInt(5, 10);
              
              ~~~
              

            - 如你所见，**returning functions** 和 **currying** 是非常接近的概念，两者都基于 **closures**。

          - 一个 currying 的 example

            - 假设我们想对我们的朋友们说 `"Hi"`，对我们的 business partners 说 `"Hello"`。我们可以创建一个带两个 arguments 的 function：`what` 和 `who`。这个 function 将根据 context 应用 `what`。

            - 
              ~~~
              Function<String, Consumer<String>> say = what -> who -> System.out.println(what + ", " + who);
              ~~~
              

            - 朋友们这一 context：

            - 
              ~~~
              List<String> friends = Arrays.asList("John", "Neal", "Natasha");
              Consumer<String> sayHi = say.apply("Hi");
              
              // many lines of code...
              
              friends.forEach(sayHi);
              
              ~~~
              

            - partners 这一 context：

            - 
              ~~~
              List<String> partners = Arrays.asList("Randolph Singleton", "Jessie James");
              Consumer<String> sayHello = say.apply("Hello");
              
              // many lines of code...
              
              partners.forEach(sayHello);
              ~~~
              

            - result：

            - 
              ~~~
              Hi, John
              Hi, Neal
              Hi, Natasha
              Hello, Randolph Singleton
              Hello, Jessie James
              ~~~
              

            - 在真实情况下，我们可以从 database 中获取 persons 的 list，并从我们程序的另一部分将 consumer 作为 argument 传入。

          - Conclusion

            - 我们学习了如何从其他 functions 中 return functions，以及什么是 currying。你可以运用这些知识来创建 general functions，并根据你的需求对它们进行 detail。
