# Lambda expressions

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functions

###### Lambda expressions

          - 正如你已经知道的，Java 主要是一种 [object-oriented](https://hyperskill.org/learn/step/11635) programming language。它支持 classes、methods、fields 以及这个 paradigm 中的其他概念。Methods 是表示 objects、classes 以及整个程序的行为的主要方式。你可以在它们的 bodies 内编写绝对任何代码，然后使用这些 methods 的名称从程序的其他部分 invoke 这段代码。这种方法让开发者能够创建非常有结构且易读的程序，但有时这还不够，我们应该使用其他方式来表示行为，而不是 methods。

          - Java 中的 Functional programming

            - 本主题开始解释另一种称为 **functional programming (FP)** 的 programming paradigm，它使用 **functions** 作为主要概念，为许多编程挑战提供另一种解决方式。与 methods 一样，functions 用于将代码分解成小块。然而，与 methods 不同，functions 也可以像常规 Java objects 一样行为（例如，被 passed to/returned from 一个 method）。

            - 当然，不可能一次性解释整个 paradigm，所以会有很多引人入胜的主题。我们将学习的第一个概念是 **[lambda expressions](https://hyperskill.org/learn/step/11635)**，它是最接近标准 Java methods 的一个。让我们看看它们是什么以及我们为什么使用它们。

          - Lambda expressions

            - 所谓 **a** **lambda expression**（或简称 "a lambda"），我们指的是一个不绑定到其名称的 **function**（一个 [anonymous function](https://hyperskill.org/learn/step/11635)），但可以被 assigned 到一个 variable。

            - lambda expression 最一般的形式看起来像这样：`(parameters) -> { body };`。这里，`->` 之前的部分是 parameters 列表（就像在 methods 中那样），而之后的部分是 body，它可以 return 一个值。括号 `{ }` 仅对多行 lambda expressions 是必需的。

            - 有时，lambdas 没有 parameters 或 return values，甚至两者都没有。即使一个 lambda 没有要 return 的值，它也有一个 body，会执行一些有用的动作（例如打印或保存某些东西）。你将在后续主题中遇到带有此类 lambdas 的实际示例。

            - 另一件重要的事——像常规 Java object 一样，lambda expression 总是有一个特殊 type。Java Standard Library 中提供了很多 types。在本主题中，我们只提及其中两个：`Function` 和 `BiFunction`。这两个 classes 都位于 `java.util.function` package 中，与其他一些一起。

            - 你不需要一次性找到并记住所有可能的 lambda expressions types。你会在学习过程中逐渐做到这一点。

            - 让我们考虑一个单行 lambda expression，它只是检查第一个数字是否能被第二个整除。

            - 
              ~~~
              BiFunction<Integer, Integer, Boolean> isDivisible = (x, y) -> x % y == 0;
              ~~~
              

            - 这个 expression 的 type 是 `BiFunction<Integer, Integer, Boolean>`，这意味着它接受两个 `Integer` 值并 return 一个 `Boolean` 值。

            - 有很多方式可以编写 lambda expressions。让我们考虑更多示例。

            - 
              ~~~
              // if it has only one argument "()" are optional
              Function<Integer, Integer> adder1 = x -> x + 1;
              
              // with type inference
              Function<Integer, Integer> mult2 = (Integer x) -> x * 2;
              
              // with multiple statements
              Function<Integer, Integer> adder5 = (x) -> {
                  x += 2;
                  x += 3;
                  return x;
              };
              ~~~
              

            - 尽管 Java 提供了很多方式来编写 lambda expressions，但你总是需要选择最短且最易读的方式来做这件事。

          - Invoking lambda expressions

            - 一旦一个 lambda expression 被创建，它就可以像常规 Java object 一样在你的程序的其他地方使用。你可以使用像 `apply` 这样的特殊 methods 来 invoke 一个 expression 的 body，次数随你需要。这个 method 的名称取决于 lambda expression 的 type。

            - 
              ~~~
              boolean result4Div2 = isDivisible.apply(4, 2); // true
              boolean result3Div5 = isDivisible.apply(3, 5); // false
              ~~~
              

            - 所以，我们可以像常规 method 一样 invoke 一个 lambda expression，传递 arguments 并获得 results！

          - Passing lambda expressions to methods

            - 最常见的情况之一是将一个 lambda expression pass 给一个 method，然后在那里 call 它。

            - 看看下面的 method。它接受一个标准泛型 `Function` type 的 object。

            - 
              ~~~
              private static void printResultOfLambda(Function<String, Integer> function) {
                  System.out.println(function.apply("HAPPY NEW YEAR 3000!"));
              }
              ~~~
              

            - 这个 function 可以接收一个 `String` argument 并返回一个 `Integer` result。为了 test 这个方法，让我们创建一个 object 并将它传入这个方法：

            - 
              ~~~
              // it returns the length of a string
              Function<String, Integer> f = s -> s.length();
              printResultOfLambda(f); // it prints 20
              
              ~~~
              

            - 你也可以直接将一个 lambda expression 传给这个方法，而不需要中间 reference：

            - 
              ~~~
              // passing without a reference
              printResultOfLambda(s -> s.length()); // the result is the same: 20
              ~~~
              

            - 如你所见，如果这个方法接收该类型的 object，我们可以将我们的 function 作为一个 object 呈现，并把它作为它的 argument 传给一个方法。然后，在这个方法内部，给定的 function 将被 invoked。

            - 但为什么我们需要它？首先，让我们看另一个 example，它使用一个更复杂的 lambda expression 并计算 string 中 digits 的数量。

            - 
              ~~~
              // It prints the number of digits: 4
              printResultOfLambda(s -> {
                  int count = 0;
                  for (char c : s.toCharArray()) {
                      if (Character.isDigit(c)) {
                          count++;
                      }
                  }
                  return count;
              });
              ~~~
              

            - 这里重要的是什么？我们不是将 data 传给 `printResultOfLambda`，而是将某段 code 作为 data 传入。因此，我们可以在 runtime 用不同的 behavior 参数化同一个 method。这就是 lambda expressions 的典型用法。许多 standard methods 可以接收 lambda expressions。这将在后续 topics 中更详细地讨论。

            - 让我们根据这些 examples 引入一个重要的 term。在 functional programming theory 中，一个接收或返回另一个 function 的 function 被称为 **[higher-order function](https://hyperskill.org/learn/step/11635)**。就 Java 而言，我们说的是接收 / 返回 `Function<T, R>`、`BiFunction<T, U, R>` 或我们很快会考虑的其他 types 的 methods 或 functions。

          - Closures

            - lambda expressions 的另一个重要技巧是能够从定义 lambda 的 context 中 capture values，并在 body 内使用这些 values。这种 technique 被称为 **closure**。

            - 只有当 [context variable](https://hyperskill.org/learn/step/11635) 具有 `final` keyword 或者它是 **[effectively final](https://hyperskill.org/learn/step/11635)** 时，capturing 才是可能的，也就是说，该 variable 在后续 code 中不会被改变。否则，就会发生 error。

            - 让我们看一个 example。

            - 
              ~~~
              final String hello = "Hello, ";
              Function<String, String> helloFunction = (name) -> hello + name;
              
              System.out.println(helloFunction.apply("John"));
              System.out.println(helloFunction.apply("Anastasia"));
              
              ~~~
              

            - 这个 lambda expression captured 了 final variable `hello`。

            - 这段 code 的 result 是：

            - 
              ~~~
              Hello, John
              Hello, Anastasia
              
              ~~~
              

            - 让我们考虑一个带有 effective [final variable](https://hyperskill.org/learn/step/11635) 的 example。

            - 
              ~~~
              int constant = 100;
              Function<Integer, Integer> adder100 = x -> x + constant;
              
              System.out.println(adder100.apply(200)); // 300
              System.out.println(adder100.apply(300)); // 400
              
              ~~~
              

            - 这个 variable `constant` 是 effectively final，并且被这个 lambda expression captured。

          - Conclusion

            - 在这个 topic 中，你开始学习一种新的 programming paradigm。你已经看到了 lambda expressions 的 [syntax](https://hyperskill.org/learn/step/11635)，以及如何将它们传给 methods 以在 runtime 改变它们的 behavior。你还学习了 lambda expressions 如何在 body 内使用 context variables。虽然你仍处于 functional programming 世界旅程的开端，但你很快就会看到这种 paradigm 为解决复杂 practical problems 带来了多少新的 possibilities。
