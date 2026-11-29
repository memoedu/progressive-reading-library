# One-line condition with ternary operator

## Computer science

### Programming languages

#### Java

##### Basics

###### Control flow statements

###### One-line condition with ternary operator

        - 很多时候，你可能需要根据某个 condition 给一个 variable 赋不同的值。借助 **[ternary operator](https://hyperskill.org/learn/step/3506)**，你可以很方便地做到这一点。它提供了一种紧凑的方式来表达简单的 [conditional statements](https://hyperskill.org/learn/step/3506)。对于基本 conditions，不必编写冗长的 `if-else` 结构，你可以使用 ternary operator 以更简洁的方式达到相同的结果。

        - 什么是 ternary operator？

          - ternary operator 是一个 operator，它 [evaluates](https://hyperskill.org/learn/step/3506) 一个 condition，并选择两种情况之一来执行。它也被称为 **[conditional operator](https://hyperskill.org/learn/step/3506)**。这个 operator 可以被视为 `if`-then-`else` statement 的一种形式。尽管 ternary operator 与 conditional statement 相似，但不应该把它们混淆。这个 operator 可以用在需要 expression 的地方。

          - 有时 **the ternary operator** 比对应的 **[if statement](https://hyperskill.org/learn/step/3506)** 更易读、更简洁。

          - 让我们通过一个例子开始学习这个 operator。假设我们需要找出两个 int variables `a` 和 `b` 的最大值。用 conditional statement 很容易写出来：

          - 
            ~~~
            int a = ...;
            int b = ...;
            int max = ...;
            
            if (a > b) {
                max = a;
            } else {
                max = b;
            }
            ~~~
            

          - 等价的 ternary operator 如下所示：

          - 
            ~~~
            int max = a > b ? a : b;
            ~~~
            

          - 这段代码比上面的代码更简洁，不是吗？

          - ternary operator 的一般 syntax 如下：

          - 
            ~~~
            result = condition ? trueCase : elseCase;
            ~~~
            

          - 它包含两个特殊符号 `?` 和 `:`。

          - 这里，`condition` 是一个 [Boolean expression](https://hyperskill.org/learn/step/3506)，它 evaluates 为 `true` 或 `false`。如果这个 expression 是 `true`，ternary operator 就 evaluates `trueCase`，否则就 evaluates `elseCase`。重要的是，`trueCase` 和 `elseCase` 是能够 reduced 为 common type 的 expressions。这个 type 决定了 `result` 的 type。

        - 用法示例

          - 让我们考虑另一个例子，它打印一个数字是偶数还是奇数。

          - 
            ~~~
            int num = ...;  // it's initialized by a value
            System.out.println(num % 2 == 0 ? "even" : "odd");
            ~~~
            

          - 这个 ternary operator 由三个 operands 组成：expression `num % 2 == 0` 的值，以及两个 string literals `"even"` 和 `"odd"`。它的 result type 是 `String`。

          - 注意：Java 允许我们把一个 ternary operator 嵌套到另一个中，但它可能不如对应的 conditional statement 易读。如果你这样做，请小心。

          - 设想你需要比较两个 integer numbers，并在它们相等时打印 `equal`，如果第一个的值比第二个大则打印 `more`，否则打印 `less`。这个任务可以用 2 个 ternary operators 的组合来解决：

          - 
            ~~~
            int a = ...; // it's initialized by a value
            int b = ...; // it's initialized by a value
            String result = a == b ? "equal" :
                            a > b ? "more" : "less";
            ~~~
            

          - 首先，外层的 ternary operator 检查 `a` 和 `b` 这两个 numbers 的 equality。如果为 true，就打印 `equal`，否则计算嵌套的 ternary operator `a > b ? "more" : "less"`。为了提高可读性，整个 expression 被分成两行。

          - 我们平台的项目旨在帮助你在真实场景中练习和应用诸如 ternary operator 这样的概念。参与这些项目可以让你理解 conditional statements 在实际编码任务中是如何使用的，从而提升你的问题解决能力。从某个项目的第一阶段开始，并 [升级](https://hyperskill.org/pricing) 以解锁所有阶段，打造一份能打动潜在雇主的作品集。

        - 结论

          - Java 中的 ternary operator 是一种简洁的方式，用来 evaluate 一个 condition，并根据该 condition 给一个 variable 赋值。它类似于 `if-else` statement，但在某些情况下可以更易读、更简洁。其 [syntax](https://hyperskill.org/learn/step/3506) 是 `result = condition ? trueCase : elseCase`，它对于在代码中做出快速决策很有用。然而，嵌套 ternary operators 应谨慎进行，因为它可能降低可读性。
