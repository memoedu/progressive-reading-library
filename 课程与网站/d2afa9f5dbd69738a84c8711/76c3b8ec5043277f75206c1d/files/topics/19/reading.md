# Break and continue. Branching

## Computer science

### Programming languages

#### Java

##### Basics

###### Control flow statements

###### Break and continue. Branching

        - 在某些情况下，你可能想改变一个 loop 的 standard behavior。Java programming language 为此提供了 **[branching statements](https://hyperskill.org/learn/step/3507)**，它们可以 terminate 一个 loop 或 skip 它的某些 iterations。正确使用这些 statements 对于编写清晰、有条理且高效的 code 是必不可少的。

        - break statement

          - **break** statement 有两种用途：

            - 它 terminates 任何类型的当前 loop（**for**、**while**、**do-while**）；

            - 它 terminates **switch** statement 中的一个 case；

          - 在本主题中，我们将学习如何使用它来 terminate loops。

          - 下面的示例演示了一个包含一个 `break` 的 loop。

          - 
            ~~~
            int i = 10;
            while (true) { // the condition to continue the loop
                if (i == 0) { // the condition to perform the break that stops this loop 
                    break;
                }
                i--;
            }
            ~~~
            

          - 在上面的 code 中，continue 这个 loop 的条件始终是 `true`，但当变量 `i` 通过条件 statement 内部使用 `break` 而变成 `0` 时，它将被成功 stopped。

          - **break** statement 只 terminates 它当前所在的 loop。如果这个 loop 在另一个 loop 内部执行，outer loop 不会被 stopped。

          - 下面的 code 打印一个数字阶梯。

          - 
            ~~~
            for (int i = 0; i < 10; i++) {
                for (int j = 0; j < 10; j++) {
                    System.out.print(j + " ");
                    if (i == j) {
                        break;
                    }
                }
                System.out.println();
            }
            ~~~
            

          - break statement 无法 stop outer loop（变量为 `i`），并且 code 打印：

          - 
            ~~~
            0 
            0 1 
            0 1 2 
            0 1 2 3 
            0 1 2 3 4 
            0 1 2 3 4 5 
            0 1 2 3 4 5 6 
            0 1 2 3 4 5 6 7 
            0 1 2 3 4 5 6 7 8 
            0 1 2 3 4 5 6 7 8 9 
            ~~~
            

          - 要 stop outer loop，我们可以声明一个 Boolean 变量 `stopped` 并将其用作特殊的 Boolean flag。

          - 
            ~~~
            boolean stopped = false;
            for (int i = 0; i < 10 && !stopped; i++) {
                for (int j = 0; j < 10; j++) {
                    System.out.print(j + " ");
                    if (i == j) {
                        stopped = true;
                        break;
                    }
                 }
                System.out.println();
            }
            ~~~
            

          - 现在，程序的 output 不一样了：

          - 
            ~~~
            0
            ~~~
            

          - 还有另一种 stop outer loop 的方法：labeled break operator。然而，使用它并不是好做法。如果你真的感兴趣，可以 Google 一下。

          -  下面是一个演示将 `break` 与 label 一起使用的示例：

          - 
            ~~~
            outerLoop:
            for (int i = 0; i < 10; i++) {
                for (int j = 0; j < 10; j++) {
                    System.out.print(j + " ");
                    if (i == j) {
                        break outerLoop; // Break out of both loops.
                    }
                }
                System.out.println();
            }
            ~~~
            

        - continue statement

          - 它使一个 loop skip 当前 iteration 并转到下一个。

          - 这个 statement 可以在任何类型的 loop 内部使用。

            - 在 **for-loop** 内部，continue statement 使 control 立即移动到 increment/decrement statement；

            - 在 **while** 或**[do-while loop](https://hyperskill.org/learn/step/3507)** 内部，control 立即移动到 condition。

          - 在下面的 example 中，会 output 一串 numbers。Odd numbers 会被 skipped。

          - 
            ~~~
            int n = 10;
            for (int i = 0; i < n; i++) {
                if (i % 2 != 0) {
                    continue;
                }
                System.out.print(i + " ");
            }
            ~~~
            

          - 这个 output：

          - 
            ~~~
            0 2 4 6 8
            ~~~
            

          - **continue** statement 和 **break** statement 只影响它们所在的 loop。这个 **continue** statement 不能 skip 外层 loop 的当前 iteration。

          - 通常，我们可以不使用 continue statement 来 rewrite 我们的 loop。这里有一个 example：

          - 
            ~~~
            int n = 10;
            for (int i = 0; i < n; i++) { 
                if (i % 2 == 0) {
                    System.out.print(i + " ");
                } 
            }
            ~~~
            

          - 结果与上面相同，但代码变得更短、更 readable。

          - 重要的是要注意，branching statements 的广泛使用会导致 poorly-structured code，因为你的 loops 中的 conditions 实际上并不是你需要做的事情。所以，要明智地使用它们——只有当它有助于让代码更短、更容易让人类理解时。

        - Conclusion

          - 这个 **break** statement 允许基于某些 conditions 来 termination loops 或 switch cases。当你需要提前 exit loops 时，它可以成为控制程序 flow 的有价值工具。另一方面，continue statement 用于 skip 一个 loop 的当前 iteration 并 proceed 到下一个。它适用于你希望基于某些 conditions 来 skip 特定 iterations 的情况。然而，在使用这些 statements 时务必谨慎。过度使用 branching statements 会导致代码难以阅读和维护。因此，建议少量使用它们，主要是在它能增强代码清晰度和简洁性时。
