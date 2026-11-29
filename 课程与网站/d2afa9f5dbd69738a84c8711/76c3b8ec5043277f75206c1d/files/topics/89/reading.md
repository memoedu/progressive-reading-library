# For loop

## Computer science

### Programming languages

#### Java

##### Basics

###### Control flow statements

###### For loop

        - 有时我们需要将一段 code 重复特定次数。为此，Java 提供了 `for` loop。这个 loop 常用于 iterate over 一个 values 的 range 或遍历一个 array。如果 iterations 的数量或 range borders 是已知的，建议使用 `for` loop。如果它们是未知的，`while` loop 可能是更可取的选择。

        - 基本的 syntax

          - `for` loop 具有以下基本的 [syntax](https://hyperskill.org/learn/step/3505)：

          - 
            ~~~
            for (initialization; condition; modification) {
                // do something
            } 
            ~~~
            

          - loop 的组成部分：

            - [**initialization statement**](https://hyperskill.org/learn/step/3505) 在 loop 开始前执行一次；通常，loop variables 在这里被初始化；

            - **condition** 是一个 Boolean expression，它决定是否需要进行下一次 iteration；如果它是 `false`，则 loop terminates；

            - **modification** 是一个 statement，它改变 loop [variables](https://hyperskill.org/learn/step/3505) 的值；它在 loop 的每次 iteration 之后被调用；通常，它使用 **increment or decrement** 来修改 loop 的 variable。

          - 在 loop 的 body 内部，程序可以执行任何正确的 Java statements。它甚至可以包含其他 loops。

          - 任何 `for` loop 的执行顺序总是相同的：

            - initialization statement；

            - 如果 condition 是 `false`，则 terminate 这个 loop；

            - 如果 condition 是 `true`，则执行 loop 的 body；

            - 执行 modification；

            - 转到 stage 2（condition）。

          - 让我们写一个 loop，在同一行上打印从 0 到 9 的 integer numbers。

          - 
            ~~~
            int n = 9;
            for (int i = 0; i <= n; i++) {
                System.out.print(i + " "); // here, a space is used to separate numbers
            }
            ~~~
            

          - 这段 code 显示：

          - 
            ~~~
            0 1 2 3 4 5 6 7 8 9 
            ~~~
            

          - 在 initialization statement 中 [declared](https://hyperskill.org/learn/step/3505) 的 variables 仅在包含 loop 所有部分的 scope 内可见：condition、body 和 modification。这意味着它们只能在该 scope 内使用。integer loop variables 通常命名为 `i`、`j`、`k` 或 `index`。

          - 这是另一个例子。让我们使用 `for` loop 计算从 1 到 10（含）的 integer numbers 的 sum。

          - 
            ~~~
            int startIncl = 1, endExcl = 11;
            
            int sum = 0;
            for (int i = startIncl; i < endExcl; i++) {
                sum += i;
            }
            
            System.out.println(sum); // it prints "55"
            ~~~
            

        - 跳过部分

          - initialization statement、condition 和 modification 部分是可选的，`for` loop 可能并不拥有全部这些部分。

          - 可以在 loop 之外 declare 一个 variable：

          - 
            ~~~
            int i = 10;
            for (; i > 0; i--) {
                System.out.print(i + " ");
            }
            ~~~
            

          - 此外，也完全可以不使用这些部分来 write 一个 infinite loop：

          - 
            ~~~
            for (;;) {
                // do something
            }
            ~~~
            

        - Nested loops

          - 可以将一个 `for` loop nest 在另一个 `for` loop 中。这种方法用于处理多维结构，例如 tables（matrices）、data cubes 等。

          - 例如，下面的代码 prints 从 1 到 9（含）的数字的 multiplication table。

          - 
            ~~~
            for (int i = 1; i < 10; i++) {
                for (int j = 1; j < 10; j++) {
                    System.out.print(i * j + "\t");
                }
                System.out.println();
            }
            ~~~
            

          - 它 outputs：

          - 
            ~~~
            1   2   3   4   5   6   7   8   9  
            2   4   6   8   10  12  14  16  18  
            3   6   9   12  15  18  21  24  27  
            4   8   12  16  20  24  28  32  36  
            5   10  15  20  25  30  35  40  45  
            6   12  18  24  30  36  42  48  54  
            7   14  21  28  35  42  49  56  63  
            8   16  24  32  40  48  56  64  72  
            9   18  27  36  45  54  63  72  81 
            ~~~
            
