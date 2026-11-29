# Conditional statement

## Computer science

### Programming languages

#### Java

##### Basics

###### Control flow statements

###### Conditional statement

        - 这个 **[conditional statement](https://hyperskill.org/learn/step/3503)** 是一种 construction，它允许 program 根据一个 [Boolean expression](https://hyperskill.org/learn/step/3503) 的值来执行不同的 computations。如果它是 `true`，program 执行一个 computation；否则，如果它是 `false`，program 执行另一个 computation。以下是一些 Boolean expressions 的例子：`a > b`、`i - j == 1` 等等。

        - 这个 conditional statement 有不同的 forms。我们将使用它们全部。

        - 单个 if-case

          - 这个 conditional statement 的最简 form 由关键字 `if`、一个括在括号中的 Boolean expression 以及一个括在 [curly braces](https://hyperskill.org/learn/step/3503) 中的 body 组成。

          - 
            ~~~
            if (expression) {
                // body: do something
            }
            ~~~
            

          - 如果这个 expression 是 `true`，那么 [code block](https://hyperskill.org/learn/step/3503) 内的 statements 会被 executed；否则，program 会跳过它们。

          - 参见以下示例。

          - 
            ~~~
            int age = ...; // it has a value
            if (age > 100) {
                System.out.println("Very experienced person");
            }
            ~~~
            

          - 在这个示例中，如果 `age` 大于 100，代码会打印 **"Very experienced person"**，否则它什么也不做。

          - 有时你会看到这样的情况：condition 中的 expression 是一个单独的 `boolean` 类型 variable。与其写 `b == true` 或 `b == false`，不如把这个 variable（或它带 `!` 的 negation）用作 Boolean expression：

          - 
            ~~~
            boolean b = ...; // it is true or false
            if (b) { // or !b
                // do something
            }
            ~~~
            

          - 一个 conditional statement 可以用在 program 中任何期望出现 statement 的地方。它甚至可以嵌套在另一个 conditional statement 内部，以执行 multistage checks。

        - if-else-cases

          - 上面的 if-case 可以用关键字 `else` 和另一个 body 来扩展，以便在 expression 为 `false` 时执行 alternative actions。

          - 
            ~~~
            if (expression) {    
                // do something
            } else {
                // do something else
            } 
            ~~~
            

          - 在这种情况下，如果 expression 是 `true`，那么第一个 code block 会被 executed；否则，第二个 code block 会被 executed，但两者不会同时执行。

          - 在下面的示例中，program 根据 `num` 的值（even 或 odd）输出不同的文本。

          - 注意：一个 number 如果能被 2 整除，它就是 even；否则它就是 odd。

          - 
            ~~~
            int num = ...; // the num is initialized by some value
            
            if (num % 2 == 0) {
                System.out.println("It's an even number");
            } else {    
                System.out.println("It's an odd number");
            }
            ~~~
            

          - 由于一个 number 只能是 even 或 odd，所以只会显示一条 message。如果 `num` 是 10，program 输出 `"It's an even number"`。如果这个值是 11，它输出 `"It's an odd number"`。

        - if-else-if-cases

          - 这个 conditional statement 最一般的形式由若干 conditions 和 `else-if`-branches 组成。

          - 
            ~~~
            if (expression0) {
                // do something
            } else if (expression1) {
                // do something else 1
            // ...
            } else if (expressionN) {
                // do something else N
            }
            ~~~
            

          - 以下代码根据你的 budget 输出关于你需要购买什么 computer 的建议。

          - 
            ~~~
            long dollars = ...; // your budget
            
            if (dollars < 1000) {
                System.out.println("Buy a laptop");
            } else if (dollars < 2000) {
                System.out.println("Buy a personal computer");
            } else if (dollars < 100_000) {
                System.out.println("Buy a server");
            } else {
                System.out.println("Buy a data center or a quantum computer");
            }
            ~~~
            

          - 这个 conditional statement 有四个 branches：`dollars < 1000`、`dollars < 2000`、`dollars < 100_000` 和 `dollars >= 100_000`。例如，如果 `dollars` 的值是 `10_000`，它会打印 `"Buy a server"`，因为 `10_000` 大于 `2000`，这意味着第一个和第二个 conditions 为 false，并且小于 `100_000`，这意味着第三个 condition 为 true。

          - 一个带多个 branches 的 conditional statement 会创建一棵 **[decision tree](https://hyperskill.org/learn/step/3503)**，它的 nodes 由 boolean expressions 组成，每个 [branch](https://hyperskill.org/learn/step/3503) 都标记为 *true* 或 *false*。*true*-branch 通向一个要执行的 statements block，而一个 `false`-branch 通向要检查的下一个 condition。最后一个 false-branch 意味着 **"***in all other cases***"**。

          - 当谈论 conditions 时，programmers 经常使用术语 "[control flow](https://hyperskill.org/learn/step/3503) statements"。**Control flow** 是 various parts of a program are executed 的顺序。你可能会在我们的 topics 和其他 external resources 中遇到这个术语。

          - 下面的图片展示了针对 computers 示例的这样一棵 tree。

          - ![](../../media/5d1acf5b3d83f86bbd8562c6a3d3348dd881a6ff69e25a0a64bd2b9f0a28fa47.png)

          - **Decision tree for buying a computer**

          - 
            
             这个示例完成了我们对 conditional statements 的 examination。
