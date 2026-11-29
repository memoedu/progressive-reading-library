# Recursion

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Recursion

        - 如你所知，一个 method 可以 call 另一个 method。更有趣的是，一个 method 可以 call 它自己。这种可能性被称为 **recursion**，而 [method calling](https://hyperskill.org/learn/step/10973) 它自己被称为 [**recursive method**](https://hyperskill.org/learn/step/5135)。

        - 像任何普通 method 一样，一个 **recursive method** 可以包含 parameters 并 [return](https://hyperskill.org/learn/step/10982) 某个东西，或者它可以 take 或 return 什么都没有。

        - 但一个 method 应该 call 它自己多少次呢？它应该是有限的。这个 method 必须有一个特殊条件来停止 recursion，否则，call stack 会 overflow，execution 会以一个 error 停止。

        - 要编写 **recursive methods**，你应该把问题的 solution 看作同一个问题的更小版本。

        - factorial 示例

          - recursion 的经典示例是一个计算 **the** [**factorial**](https://hyperskill.org/learn/step/13511) 的数学函数。

          - 如果你已经忘了或不知道，一个非负整数 **n** 的 **factorial** 是从 **1** 到 **n**（含）的所有正整数的 product。例如，4 的 factorial 是 1 * 2 * 3 * 4 = 24。0 的 factorial 等于 1。

          - 这里有一个 recursive method，它使用 **the recursive call** 做同样的事：

          - 
            ~~~
            public static long factorial(long n) {
                if (n == 0 || n == 1) {
                    return 1; // the trivial case
                } else {
                    return n * factorial(n - 1); // the recursive call
                }
            }
            ~~~
            

          - 这个 method 有一个 long parameter 并返回一个 long result。实现包括：

            - 返回 **1** 这个值而没有任何 recursive calls 的 trivial case；

            - 带有 recursive call 以简化问题的 reduction step。

          - 我们假设 **passed argument \>= 0**。如果 passed value 是 **0** 或 **1**，result 是 **1**，否则，我们 invoke 同一个 method，将 argument 减一。

          - 让我们 invoke 这个 method，传入不同的 arguments：

          - 
            ~~~
            long fact0 = factorial(0); // 1 (by definition)
            long fact1 = factorial(1); // 1
            long fact2 = factorial(2); // 2 (1 * 2)
            long fact3 = factorial(3); // 6 (1 * 2 * 3)
            long fact4 = factorial(4); // 24 (1 * 2 * 3 * 4)
            ~~~
            

          - 如你所见，它返回预期的 results。

          - 但如果一个 recursive method 永远到达不了 base case 会怎样？stack 将永远不会停止增长。如果一个程序的 stack 超过 limit size，就会发生 `StackOverflowError`。它会使 execution 崩溃。

        - 用 loop 替换 recursion

          - 每个 recursive method 都可以使用一个 loop 以迭代方式编写。

          - 让我们以这种方式重写 factorial method：

          - 
            ~~~
            public static long factorial(long n) {
                int result = 1;
                for (int i = 1; i <= n; i++) {
                    result *= i;
                }
                return result;
            }
            ~~~
            

          - 你可以确定 result 会是一样的。

        - recursions 的类型

          - 有几种类型的 recursions。

          - **1) Direct recursion。** 一个 method invokes 它自身，就像所考虑的 factorial method 那样。

          - **2) Indirect recursion。** 一个 method invokes 另一个 method，而后者 invokes 原来的 method。

          - **3) Tail-recursion。** 一个 call 是 tail-recursive，如果在这个 call returns 之后不需要做任何事。也就是说，当这个 call returns 时，result 立即从 calling method 中 returned。

          - 换句话说，[**tail recursion**](https://hyperskill.org/learn/step/5135) 是指 recursive call 是 method 中的最后一条 statement。

          - 所考虑的用于 calculating factorial 的 recursive method 不是 tail-recursion，因为在 recursive call 之后它 multiplies 这个 result 乘以一个值。但它可以写成一个 tail recursive function。总体思路是使用一个额外的 argument 来 accumulate factorial value。当 **n** reaches **0** 时，这个 method 应当 return 所 accumulated 的值。

          - 
            ~~~
            public static long factorialTailRecursive(long n, long accum) {
                if (n == 0) {
                    return accum;
                }
                return factorialTailRecursive(n - 1, n * accum);
            }
            ~~~
            

          - 并编写一个特殊的 wrapper 以更方便的方式 invoke 它：

          - 
            ~~~
            public static long factorial(long n) {
                return factorialTailRecursive(n, 1);
            }
            ~~~
            

          - **4)** [**Multiple recursion**](https://hyperskill.org/learn/step/5135)**。** 一个 method 递归地 invokes 它自身多次。众所周知的例子是使用 recursion 计算 **N-th** Fibonacci number。

          - 这个 recurrent formula：

          - 
            ~~~
            Fib(n) = Fib(n - 1) + Fib(n - 2); Fib(0) = 0, Fib(1) = 1.
            ~~~
            

          - Fibonacci sequence 以如下开始：`0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...`

          - 
            ~~~
            public static int fib(int n) {
                if (n <= 1) {
                    return n;
                }
                return fib(n - 1) + fib(n - 2);
            }
            ~~~
            

          - 这个 solution 非常低效，它只是 **multiple recursion** 的一个例子。试着以 **45** 作为 argument 启动这个 method。它花费太多时间。如果你用 loop 替换 recursion，它会运行得快得多。
