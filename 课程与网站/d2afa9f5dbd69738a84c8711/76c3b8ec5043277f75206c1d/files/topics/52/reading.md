# Function composition

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functions

###### Function composition

          - 在这个 topic 中，你将学习一种用于处理 functions 的新 technique，称为 **[function composition](https://hyperskill.org/learn/step/3580)**。它是一种用于组合 functions 以获得更复杂的 functions 的 mechanism，最初来自 math。在某种意义上，它可以被视为 functional programming 中的一种 **[design pattern](https://hyperskill.org/learn/step/3580)**。你可以使用这个 pattern 来 compose 标准的 functions、operators、predicates 和 consumers（但不是 suppliers）。让我们来看一些 examples。

          - Composing functions

            - 这个 [functional interface](https://hyperskill.org/learn/step/3580) `Function<T, R>` 有两个 [default methods](https://hyperskill.org/learn/step/3580) `compose` 和 `andThen`，用于 composing 新的 functions。这些 methods 之间的主要区别在于 execution order。

            - 一般来说，`f.compose(g).apply(x)` 与 `f(g(x))` 相同**，**而 `f.andThen(g).apply(x)` 与 `g(f(x))` 相同。

            - 这里有一个包含两个 functions 的 example：`adder` 和 `multiplier`。

            - 
              ~~~
              Function<Integer, Integer> adder = x -> x + 10;
              Function<Integer, Integer> multiplier = x -> x * 5;
              
              // compose: adder(multiplier(5))
              System.out.println("result: " + adder.compose(multiplier).apply(5));
              
              // andThen: multiplier(adder(5))
              System.out.println("result: " + adder.andThen(multiplier).apply(5));
              ~~~
              

            - 在这种情况下，`compose` method 返回一个 composed function，它首先将 `multiplier` applies 到它的 input，然后将 `adder` applies 到结果。`andThen`  method 返回一个 composed function，它首先将 `adder` applies 到它的 input，然后将 `multiplier` applies 到结果。

            - 这里是 output：

            - 
              ~~~
              result: 35
              result: 75
              ~~~
              

            - Operators 可以以与 functions 相同的方式使用。

            - The methods `compose` and `andThen` do not modify the functions that are combined. Instead, they return new functions. This is true for all the next examples.

          - Composing predicates

            - 所有表示 predicates 的 functional interfaces（`Predicate<T>`、`IntPredicate` 及其他）都有三个 methods 用于 composing 新的 predicates：`and`、`or` 和 `negate`。

            - 下面的 example 中有两个 predicates： `isOdd` 和 `lessThan11`。

            - 
              ~~~
              IntPredicate isOdd = n -> n % 2 != 0; // it's true for 1, 3, 5, 7, 9, 11 and so on
              
              System.out.println(isOdd.test(10)); // prints "false"
              System.out.println(isOdd.test(11)); // prints "true"
                      
              IntPredicate lessThan11 = n -> n < 11; // it's true for all numbers < 11
              
              System.out.println(lessThan11.test(10)); // prints "true"
              System.out.println(lessThan11.test(11)); // prints "false"
              ~~~
              

            - 让我们 negate 第一个 predicate：

            - 
              ~~~
              IntPredicate isEven = isOdd.negate(); // it's true for 0, 2, 4, 6, 8, 10 and so on
              System.out.println(isEven.test(10)); // prints "true"
              System.out.println(isEven.test(11)); // prints "false"
              ~~~
              

            - 这里我们有一个新的 predicate，它 tests 该 value 是 even 而不是 odd。

            - 现在让我们通过使用 `or` 和 `and` methods 将 `isOdd` 和 `lessThan11` 两个 predicates 组合在一起：

            - 
              ~~~
              IntPredicate isOddOrLessThan11 = isOdd.or(lessThan11);
              
              System.out.println(isOddOrLessThan11.test(10)); // prints "true"
              System.out.println(isOddOrLessThan11.test(11)); // prints "true"
              System.out.println(isOddOrLessThan11.test(12)); // prints "false"
              System.out.println(isOddOrLessThan11.test(13)); // prints "true"
              
              IntPredicate isOddAndLessThan11 = isOdd.and(lessThan11);
              
              System.out.println(isOddAndLessThan11.test(8));  // prints "false"
              System.out.println(isOddAndLessThan11.test(9));  // prints "true"
              System.out.println(isOddAndLessThan11.test(10)); // prints "false"
              System.out.println(isOddAndLessThan11.test(11)); // prints "false"
              
              ~~~
              

            - 如你所见，这些 methods 等价于 [logical operators](https://hyperskill.org/learn/step/3580) `&&` 和 `||`，但它们作用于 functions 而不是它们的 values。

          - Composing consumers

            - 这可能有点令人惊讶，但也可以通过使用 `andThen` method 来组合 consumers。它只是返回一个新的 consumer，该 consumer 在一个 chain 中多次 consumes 给定的 value。

            - 在下面的 example 中，我们使用 `andThen` 将一个 value 打印两次，但也可以打印更多次。

            - 
              ~~~
              Consumer<String> consumer = System.out::println;
              Consumer<String> doubleConsumer = consumer.andThen(System.out::println);
              doubleConsumer.accept("Hi!");
              ~~~
              

            - 这里是 output：

            - 
              ~~~
              Hi!
              Hi!
              
              ~~~
              

            - 在真实情况下，你可以使用它将一个 value 输出到不同的 destinations，比如 database 或 logger。

            - Although it is possible to combine **consumers**, it is not possible to combine **suppliers**.

          - 结论

            - Function composition 让 developers 能够从现有的 functions 构建新的 functions，并在任何时候使用它们。所有种类的 predicates、functions、operators 和 consumers（suppliers 除外）都有用于该目的的方法。
