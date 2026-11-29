# While and do-while loops

## Computer science

### Programming languages

#### Java

##### Basics

###### Control flow statements

###### While and do-while loops

        - 有若干种方法可以在某个 condition 为 `true` 时重复一段 code。在本课中，我们将学习如何通过使用两种 loops 来实现它。它们在重复片段的执行顺序和 condition 求值顺序上有所不同。

        - while loop

          - **while** loop 由一个 code block 和一个 condition 组成（一个 [Boolean expression](https://hyperskill.org/learn/step/3498)）。如果这个 condition 为 `true`，则执行 block 内的 code。这段 code 会重复，直到这个 condition 变为 `false`。由于这个 loop 在执行 block 之前检查 condition，这种 control structure 也被称为 **pre-test loop**。你可以把这个 **while** loop 看作一个重复的 [conditional statement](https://hyperskill.org/learn/step/3498)。

          - **while** loop 的基本 syntax 如下：

          - 
            ~~~
            while (condition) {
                // body: do something repetitive
            }
            ~~~
            

          - 一个 loop 的 body 可以包含任何正确的 Java statements，包括 conditional statements，甚至其他 loops，后者被称为 nested loops。

          - 如果 condition 始终为 `true`，也可以编写一个 **infinite loop**：

          - 
            ~~~
            while (true) {
                // body: do something indefinitely
            }
            ~~~
            

          - infinite loops 的应用将在后续主题中讨论。

          - **Example 1.** 下面的 loop 在一个 variable 小于 5 时打印 integer numbers。

          - 
            ~~~
            int i = 0;
            while (i < 5) {
                System.out.println(i);
                i++;
            }
            // next statement
            ~~~
            

          - 让我们解释这个 loop 如何工作。首先，值 0 被赋给 variable `i`。在 loop 的 body 第一次执行之前，程序检查 condition `i < 5` 是否为 true。在我们的例子中，`i` 是 0，所以这个 condition 为 true，loop 的 body 开始执行。这个 body 有两条 statements：显示 `i` 的当前值并将其递增 1。完成之后，再次对 expression `i < 5` 求值。现在 `i` 等于 1，所以这个 condition 仍然为 `true`，loop 的 body 再次重复。这一过程重复进行，直到 `i` 取值为 5，之后 expression `i < 5` 不再为 `true`，这个 loop 的执行终止。程序继续执行 loop 之后的下一条 statement。

          - **The output:**

          - 
            ~~~
            0
            1
            2
            3
            4
            ~~~
            

          - 注意，`i` 的最后一个值，即 5，没有被打印。

          - **Example 2.** 下面的程序在一行中显示 English letters。

          - 
            ~~~
            public class WhileDemo {
            
                public static void main(String[] args) {
                    char letter = 'A';
                    while (letter <= 'Z') {
                        System.out.print(letter);
                        letter++;
                    }
                }
            }
            ~~~
            

          - 这个程序取第一个 letter `'A'`，然后这样继续：

            - 如果 `letter` 小于或等于 `'Z'`，程序进入 loop 的 body；

            - 在 body 内部，它打印当前 character，并且 `letter` 取下一个 alphabet letter。

          - 这个程序打印：

          - 
            ~~~
            ABCDEFGHIJKLMNOPQRSTUVWXYZ
            ~~~
            

          - 记住，通过使用 increment operator，可以根据 Unicode table 获取下一个 character。code 执行后，`letter` [variable](https://hyperskill.org/learn/step/3498) 将等于 `[`。

        - do-while loop

          - 在 **do-while** loop 中，body 先被执行，然后才测试 condition。如果这个 condition 为 `true`，则 block 内的 statements 再次被执行。这一过程重复进行，直到这个 condition 变为 `false`。由于 **do-while** loops 在 block 执行之后检查 condition，这种 control structure 也常被称为 **[post-test loop](https://hyperskill.org/learn/step/3498)**。与在 block 内 code 执行之前测试 condition 的 **while** loop 相反，**do-while** loop 是一个 exit-condition loop。因此，block 内的 code 总是至少执行一次。

          - 这个 loop 包含三个部分：`do` keyword、一个 body 和 `while(condition)`：

          - 
            ~~~
            do {
                // body: do something
            } while (condition);
            ~~~
            

          - 使用它的一个 good example 是一个 program，它从 standard input 读取 data，直到用户输入某个 number 或 string。下面的 program 从 standard input 读取 integer numbers 并显示它们。如果输入了 number 0，program 会打印它然后停止。下面的 example 演示了 **do-while** loop：

          - 
            ~~~
            public class DoWhileDemo {
            
                public static void main(String[] args) {
                    Scanner scanner = new Scanner(System.in);
            
                    int value;
                    do {
                        value = scanner.nextInt();
                        System.out.println(value);
                    } while (value != 0);
                }
            }
            ~~~
            

          - 下面的 numbers 作为 input 提供。

          - 
            ~~~
            1 2 4 0 3
            ~~~
            

          - `nextInt()` method 只在你按下 *Enter* 之后接收你在 console 中输入的 input。这里，numbers 由 *space* character 分隔，digits 只在按下 *Enter* 之后才被 evaluated。这意味着你可以在 single line 中输入许多 numbers，而它们中的每一个都只在你按下 *Enter* 之后才被 processed。

          - 因此，program 打印：

          - 
            ~~~
            1
            2
            4
            0
            ~~~
            

          - 注意，像 **while** loop 一样，**do-while** loop 可以是 infinite 的。

          - 在实践中，**do-while** loop 的使用少于 **while** loop。它用于 loop 内部的 code 必须至少执行一次的情况。

        - 读取一个长度未知的 sequence

          - `while` loop 也可以用来读取任意长度的 character sequence。为此，我们可以在 condition 内部调用 `Scanner` 的 `hasNextInt()` method。`hasNextInt()` method 等待来自用户的潜在 integer input，如果下一个 element 是 integer number 则返回 `true`；否则返回 `false`。

          - 下面是一段计算所提供 sequence 中所有 elements 之和的 code：

          - 
            ~~~
            Scanner scanner = new Scanner(System.in);
            
            int sum = 0;
            while (scanner.hasNextInt()) {
                int elem = scanner.nextInt();
                sum += elem;
            }
            
            System.out.println(sum);
            ~~~
            

          - 如果 input sequence 是 `1 2 3`，code 打印 `6`；如果是 `5 18 9 23 4`，code 打印 `59`。

          - `hasNext()` method 和其他类似 methods 会等待检查是否有 token 可用于 input。如果你在 program 中实现这一点，你会看到你的 program 无限期地等待来自 console 的 input。只有当没有 token 可用于 input 时，该 method 才会返回 `false`。要退出这样的 program，你可以向 console 发送 **[EOF](https://hyperskill.org/learn/step/3498)** (End-Of-File) signal，它表示没有进一步的 input。要发送 EOF signal，在 Windows 上按 `Ctrl + Z` 然后按 *Enter*。对于 Linux，按 `Ctrl + D`；对于 macOS，按 `cmd + D`。有些 applications 如 IDEA 即使在 Windows 上也把 `Ctrl + D` 视为 EOF，所以试一试，看看什么对你有用。

          - 然而，EOF signal 并没有被广泛使用，因为像 `break` 和 `continue` 这样的 statements 允许我们在必要时操纵 loop。我们将在未来的 topic 中详细讨论这两个。

          - 如你所见，**while** loop 可以用来解决你 programs 中各种有趣的任务。同样，我们的 platform 提供 hands-on projects，你可以在 real-world scenarios 中应用这些 concepts。你可以广泛地练习使用 loops，因为 real programs 常常涉及 repetitive tasks。从某个 project 的 first stage 开始，并考虑 [upgrading](https://hyperskill.org/pricing) 以解锁所有 stages，并获得构建 portfolio 以展示给你未来 employer 的机会。

        - 结论

          - 有多种方式可以多次执行你 code 的某些 fragments。在本 topic 中，我们讨论了两种基于 conditional statement evaluation 使用 loops 的替代方式。如果你想先检查 condition，并根据结果执行 operations 或完全忽略它们，那么 **while** loop 是你的选择。如果你想无论如何都执行一次 loop iteration，然后再评估 condition 以决定是否重复，那么选择 **do-while**。两种 loops 都可以用来从 standard input 读取 sequence：对于 **do-while**，你可以使用某个 stop value 来终止 loop；对于 **while**，使用 `hasNext()` method 来检查 input 是否结束。
