# Debugging overview

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software quality

###### Debugging overview

        - 想象一下，你写了一个 program，但它由于某种原因不 work。为了理解它可能哪里出错并 fix errors，你可以使用一个单独的 development stage，叫做 'debugging'。Debugging 可以通过简单地在屏幕上打印 program 的 intermediate results 来手动完成。然而，这并不总是方便。更 technical 的方式是使用一个叫做 debugger 的特殊 tool。让我们弄清楚这个 tool 是什么以及它如何 works。

        - 什么是 debugger？

          - 一个 **debugger** 是一个用于 finding errors 或 bugs in the code 的 program，它 automates 这个 debugging process。它允许 programmer 观察 program 的 execution，以 detecting error 的 exact location。

          - 早期的 debuggers 有一个 command line interface，programmer 必须输入 special commands 才能开始工作。现代的 debuggers 已经有 graphical interface，这使得与它们一起工作容易得多。几乎所有现代 IDEs 现在都有 built-in debuggers。也就是说，你可以使用同一个 development environment 来既 writing code 又 debugging 它，而不是在不同 programs 之间不断切换。

          - basic functionality 对所有 debuggers 来说都是相同的。它们通常只在组织这个 functionality 及其 access 的方式上不同。此外，它们可能在 hotkeys 和 additional features 上不同。

          - 我们将分析使用 debuggers 的最简单、最基本的 principles 和 methods。

        - debuggers 如何 work

          - debugging 的主要 principle 是它可以 freeze program execution，即 suspend 它。这样人们就可以在这个 frozen state 中检查 program。

          - 在 debugging 时，有两种方式可以 suspend 正在运行的 code：

            - 在你想检查的 code 中 set breakpoints，并等待其中一个被 hit。

            - 通过按 hotkeys 或 stop button（如果你在 graphical interface 中工作）来 break program execution。debugger 将完成当前正在执行的 statement，然后 stop 这个 program。

          - 所以，使用 debugger 的主要想法是，人们可以分部分地 test 一个 program。为此，可以 interrupt execution 或使用 breakpoints。现在让我们更详细地讨论使用 breakpoints。

        - Breakpoints

          - 一个 **breakpoint** 表示对 program execution 的故意中断。它被 set 在 program 中你想检查其 operation 的那个 point。在 program 到达这个 point 之后，它将 pause。然后你将有机会检查 program 的 state，例如 logs、memory state、processor registers、stack 等等。

          - 与完全停止不同，借助 debugger 中的 break，program 可以被 terminated，或从 break 发生的同一位置 continued。

          - 还值得一提的是，对于带有 breakpoint 的那行 code，这行 operation 的 result 仍然是未知的。所以在 code 在 breakpoint 处 broken 之后，你只能看到 breakpoint 之前所有 previous lines 的 results。

          - 例如，考虑这样一个 pseudocode program，它接收两个 numbers，例如 15 和 10，计算这些 numbers 的 doubled sum，将这个 sum 乘以 2，并返回 result。预期的 result 是 100。假设这个 pseudocode 写的时候有一个 error，并且在实现时它的 result 将不是 100 而是 80。

          - 
            ~~~
            BEGIN
                NUMBER A, B
                result = 2 * A + B
                result = result * 2
                RETURN result
            END
            ~~~
            

          - 为了理解哪里出错了，你可以在第二个 result calculation 中 set 一个 breakpoint。program 将正好运行到这一刻，并且将有可能看到第一个 result 是 40，而不是预期的 50，所以被 doubled 的不是 numbers A 和 B 的 sum，而只是 number A。然后它被 added 到 B。因此，result 是不正确的，有必要用 `2 * (A + B)` 替换那一行。然后 code 将正确 work。

        - Conclusion

          - 总而言之，

            - 这个 debugger 用于 search 程序中的 errors，

            - debugger's operation 的 basic principle 是，人们可以使用 breakpoints 分部分地 test 这个 program，或者简单地 interrupting 这个 execution。
