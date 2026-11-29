# Increment and decrement

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Increment and decrement

        - 在这个 topic 中，我们将讨论 programming 中最著名的 operations 之一：**increment**。它被用于许多 programming languages，包括 Java，用来将一个 [variable](https://hyperskill.org/learn/step/5008) increase 一。有趣的事实：C++ programming language 的名字正是对这个 operation 的引用，象征着从 C 演变而来的变化特性。

        - 在 Java 中使用 ++ 和 --

          - Java 有两个相反的 operations，称为 **increment**（`++`）和 **decrement**（`--`），它们将一个 variable 的 value increase 或 decrease 一。

          - 
            ~~~
            int n = 10;
            n++; // 11
            n--; // 10
            ~~~
            

          - 上面的 code 等价于下面的 code。

          - 
            ~~~
            int n = 10;
            n += 1; // 11
            n -= 1; // 10
            ~~~
            

        - Prefix 和 postfix 形式

          - increment 和 decrement operators 都有两种形式，当在当前 statement 中使用其结果时，这一点非常重要：

            - **prefix** 形式（`++n` 或 `--n`）在一个 variable 被使用之前 increase 或 decrease 它的 value；

            - **postfix** 形式（`n++` 或 `n--`）在一个 variable 被使用之后 increase 或 decrease 它的 value。

          - 下面的 examples 演示了 increment 的两种形式。

          - **Prefix increment：**

          - 
            ~~~
            int a = 4;
            int b = ++a;
            
            System.out.println(a); // 5
            System.out.println(b); // 5
            ~~~
            

          - 在这种情况下，`a` 的 value 已经被 incremented，然后 assigned 给 `b`。所以，`b` 是 5。

          - **Postfix increment：**

          - 
            ~~~
            int a = 4;
            int b = a++;
            
            System.out.println(a); // 5
            System.out.println(b); // 4
            
            ~~~
            

          - 在 Java 中，postfix operator 比 [precedence](https://hyperskill.org/learn/step/5008) 高于 [assignment operator](https://hyperskill.org/learn/step/5008)。然而，它返回的是 `a` 的原始 value，而不是 incremented 后的 value。这就是为什么当我们把 `a++` assigned 给 `b` 时，我们实际上 assigned 的是 4，然后 variable `a` 被 incremented。所以，`b` 是 4，而 `a` 是 5。

          - 如果这对你来说还不够清楚，看看这段 code：

          - 
            ~~~
            int a = 4;
            System.out.println(a++ + a); // this is 9
            ~~~
            

          - 我们希望现在你完全理解了 increment 和 decrement operations 以及它们的 prefix 和 postfix 形式。

        - 结论

          - 恭喜，你刚刚学习了 Java 中的基本 operations：increment（++）和 decrement（--）。这些 operations 可以以两种形式使用：prefix（++n 或 --n），它在 statement 中使用之前修改 value；以及 postfix（n++ 或 n--），它在使用之后修改 value。掌握这些 operations 至关重要，因为它们在 programming 的许多方面被广泛使用。
