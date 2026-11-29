# Multiple conditions: switch

## Computer science

### Programming languages

#### Java

##### Basics

###### Control flow statements

###### Multiple conditions: switch

        - 你已经知道如何使用 [control flow](https://hyperskill.org/learn/step/3504) 来塑造一个 program，使用 [if-else statements](https://hyperskill.org/learn/step/3504)。也许，你曾遇到过不得不堆叠和嵌套多个 if-else statements 才能得到期望结果的情况。在本主题中，你将学习一种处理 multiple choices 的替代方式：**the** [**switch statement**](https://hyperskill.org/learn/step/3504)。与冗长的 `if-else` chains 相比，它增强了 code readability、efficiency 和 organization，使其在处理 multiple conditions 时很有价值。

        - 当 conditional statement 不那么好时

          - 假设你需要编写一个 program，根据一个 variable 的 value 执行不同的 actions。例如，从游戏的 menu 中选择一个 action。要做到这一点，你可以使用带有多个 [branches](https://hyperskill.org/learn/step/3504) 的 conditional statement，如下所示。

          - 
            ~~~
            int action = ...; // a certain value from 1 to 4
                    
            if (action == 1) {
                System.out.println("Starting a new game...");
            } else if (action == 2) {
                System.out.println("Loading a saved game");
            } else if (action == 3) {
                System.out.println("Displaying help...");
            } else if (action == 4) {
                System.out.println("Exiting...");
            } else {
                System.out.println("Unsuitable action, please, try again");
            }
            ~~~
            

          - 当然，这段代码完成了任务。但如果你的 conditional statement 有很多 branches，它可能难以让人理解。

        - 三个 keywords：switch、case 和 default

          - **The switch statement** 提供了一种方式，根据单个 variable 的 value 在多个 cases 之间进行选择（而不是一个 [expression](https://hyperskill.org/learn/step/3504)！）。这个 [variable](https://hyperskill.org/learn/step/3504) 可以是一个 integer number、character、string 或 enumeration。最后两种类型将在后续主题中进一步探讨。

          - 使用 switch statement，之前的代码将如下所示：

          - 
            ~~~
            switch (action) {
                case 1:
                    System.out.println("Starting a new game...");
                    break;
                case 2:
                    System.out.println("Loading a saved game");
                    break;
                case 3:
                    System.out.println("Displaying help...");
                    break;
                case 4:
                    System.out.println("Exiting...");
                    break;
                default:
                    System.out.println("Unsuitable action, please, try again");
            }
            ~~~
            

          - 如你所见，这段代码结构良好，比等价的 [conditional statement](https://hyperskill.org/learn/step/3504) 更易读。我们还没有解释 keywords `switch`、`case`、`default` 和 `break`，但你已经可以猜到它们的意思。

        - switch statement 的一般形式

          - switch statement 最一般的形式如下

          - 
            ~~~
            switch (variable) {
                case value1:
                    // do something here
                    break;
                case value2:
                    // do something here
                    break;
                
                //... other cases
                
                case valueN:
                    // do something here
                    break;
                default:
                    // do something by default
                    break; // it can be omitted
            }
            ~~~
            

          - 这里 `switch` 和 `case` keywords 总是必需的。`break` 和 `default` keywords 是可选的。`break` keyword 会停止整个 switch statement 的执行，而不仅仅是一个 case。

          - 如果一个 `case` 没有 `break` keyword，那么后面的 `case` 也会被执行，包括 `default` case。如果没有其他 `case` 匹配 variable value，`default` case 也会被执行。`default` branch 中的 `break` keyword 是可选的，可以省略。

          - 一个 `case` section 可以包含任何 code block，甚至一个嵌套的 `switch` statement，不过，建议尽可能避免深度嵌套的代码结构。

        - 一个带有 "zero"、"one" 和 "two" 的示例

          - 让我们考虑另一个示例。以下代码输出 integer numbers 的名称或一个 default text。这个 switch statement 有三个 base cases 和一个 default case。

          - 
            ~~~
            int val = ...;
            switch (val) {
                 case 0:
                     System.out.println("zero");
                     break;
                 case 1:
                     System.out.println("one");
                     break;
                 case 2:
                     System.out.println("two");
                     break;
                 default:
                     System.out.println("The value is less than zero or greater than two");
            } 
            ~~~
            

          - 如果 `val` 是 0，代码打印：

          - 
            ~~~
            zero
            ~~~
            

          - 如果 `val` 是 1，代码打印：

          - 
            ~~~
            one
            ~~~
            

          - 如果 `val` 是 10，代码打印：

          - 
            ~~~
            The value is less than zero or greater than two
            ~~~
            

          - 如果你在一个 case 中忘记 `break` keyword，编译器不会认为这是错误。让我们从第二个 case（case 1）中移除它，并将 1 赋给 `val`。程序打印：

          - 
            ~~~
            one
            two
            ~~~
            

          - 省略 `break` keyword 不是好做法。尽量避免这样做。

          - Java 12 引入了一些新特性，允许将 **switch** 用作 [expression](https://hyperskill.org/learn/step/16036)。

        - Conclusion

          - 当你有有限数量的 cases 可供选择时，switch statements 可以帮助你避免大量的 if-else constructions。为此，你需要 `switch` keyword 来引入要 [evaluate](https://hyperskill.org/learn/step/3504) 的值，并为每个可能的值使用 `case`。不要忘记还要使用 `break` keyword 以避免执行额外的 cases，并使用 `default` branch 来指示 default behavior。
