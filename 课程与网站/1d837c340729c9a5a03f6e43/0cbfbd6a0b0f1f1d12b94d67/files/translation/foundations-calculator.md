# Project: Calculator

[原课页](https://www.theodinproject.com/lessons/foundations-calculator)

### [Introduction](https://www.theodinproject.com/lessons/foundations-calculator#introduction)

你做到了！到现在，你应该已经_非常_牢固地掌握了 JavaScript 的 fundamentals。当然，还有很多东西要学，但此时你应该已经能够 create 相当多的东西了。我们的最后一个 project 将 combine 你到目前为止学到的一切：你将使用 JavaScript、HTML 和 CSS 来 make 一个 on-screen calculator。

和往常一样，这个 project 有些方面对你来说并不容易，但如果你一直跟着课程学到这里，你肯定已经具备完成它所需的一切。我们会带你了解可以采取的各个 steps，但还是那句话，具体如何 implement 它们，由你决定！

#### [关于 eval() 和 new Function() 的 Warning](https://www.theodinproject.com/lessons/foundations-calculator#warning-about-eval-and-new-function)

开始这个 project 之前，我们需要先提醒你一件事。当你研究如何在 JavaScript 中 evaluate complex mathematical statements 时，你很可能会遇到那个诱人的 [`eval()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/eval) function。不过，这个 function 可能非常 dangerous，而 MDN 很好地 documenting 了为什么你应该[永远不要 use eval](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/eval#never_use_direct_eval!)！作为这个 project 的一部分，你需要 build 自己的 functions 来 evaluate expressions。同样，在研究如何 calculate expressions 时，你可能会遇到一些 solutions，建议你 return 一个会 evaluates 一个 string 的 `new Function()`。与 `eval()` 类似，这也不应该被 used，[因为 evaluating insecure data 存在 potential pitfalls](https://stackoverflow.com/questions/4599857/are-eval-and-new-function-the-same-thing)。再说，如果 solutions 替你完成了所有工作，还有什么乐趣呢？我们开始吧！

### [Assignment](https://www.theodinproject.com/lessons/foundations-calculator#assignment)

别忘了尽早 & 经常 commit！你可以在这里参考 [Commit Messages 课程](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/commit-messages)！

以下是一些 use cases (对你的 project 的预期)：

1.  你的 calculator 将 contain functions，涵盖你通常在 calculators 上见到的所有 basic math operators，所以请先为以下各项进行 creating functions，并在你的 browser 的 console 中 testing 它们：
    *   add
    *   subtract
    *   multiply
    *   divide
2.  一个 calculator operation 将 consist of 一个 number、一个 operator 和另一个 number。例如，3 + 5。Create three variables，分别对应这个 operation 的每个部分。稍后你会用这些 variables 来 update 你的 display。
3.  Create 一个新的 function `operate`，它 takes 一个 operator 和 two numbers，然后针对这些 numbers calls 上述 functions 中的一个。
4.  Create 一个 basic HTML calculator，带有每个 digit 和 operator 对应的 buttons (包括 `=`).
    *   暂时不用担心 making 它们 functional。
    *   这个 calculator 还应该有一个 display。接着请用一些 dummy numbers 来 fill 它，让它看起来正确。
    *   Add 一个 “clear” button。
5.  Create 这些 functions，它们在 calculator 的 digit buttons 被 clicked 时 update 你的 number variables 中的一个。你的 calculator 的 display 也应该 update，以 reflect 那个 number variable 的 value。
6.  让这个 calculator work！你需要 store 由 user input 的 first 和 second numbers，然后 `operate()` 对它们，在 user presses 这个 `=` button 时，按照在 numbers 之间 selected 的 operator。
    *   你应该已经有能够 populate 这个 display 的 code，所以一旦 `operate` 已被 called，就用这个 operation 的 result 来 update 这个 display。
    *   这是这个 project 中最难的部分。你需要弄清楚如何 store 所有 values，并用它们 call 这个 `operate` function。如果你花了一些时间才弄清楚 logic，也不必难过。
7.  Gotchas：如果你的 code 中出现这些 bugs，请留意并 fix 它们：
    *   **你的 calculator 每次不应该 evaluate 超过一个 pair of numbers。** 例如，你的 calculator 应该这样 function：
        
        1.  Enter 一个 number (`12`)。
        2.  Enter 一个 operator (`+`)。
        3.  Enter 一个 second number (`7`)。
        4.  Enter 一个 second operator (`-`)。此时，它应该 evaluate 最初的 pair of numbers (`12 + 7`)，然后 display 这个 result (`19`)。
        5.  Enter 另一个 number (`1`)。
        6.  Enter 另一个 operator 或 equals sign (`=`)。此时，它应该 use 先前的 result (`19`) 作为 first number，以及这个 operator (`-`) 和新的 number (`1`)，来 calculate 新的 equation `19 - 1`。你应该在 display 上看到 result (`18`)。
        
        *   要看看实际效果，你可以 input 我们刚才解释的 equation `12 + 7 - 1 =` 到这个 [online calculator](https://www.calculatorsoup.com/calculators/math/basic.php)。
    *   你应该 round 带有 long decimals 的 answers，以免它们 overflow 这个 display。
    *   在 entering 所有 numbers 或一个 operator 之前，Pressing `=` 可能会导致问题！
    *   Pressing “clear” 应该 wipe out 任何现有的 data。请确保 user 在 pressing “clear” 后确实从头开始。
    *   如果 user 尝试 divide by 0，就 Display 一条挖苦人的 error message… 而且别让它 crash 你的 calculator！
    *   请确保你的 calculator 只有在 user 向它 supplied 了 two numbers 和一个 operator 时才 runs 一次 operation。Example：你 enter 一个 number (`2`)，接着是一个 operator button (`+`)。你 press 这个 operator button (`+`)，这次是 second consecutive time。你的 calculator 不应该 evaluate 这个为 (`2 + 2`)，也不应该 display 这个 result (`4`)。如果 consecutive operator buttons 被 pressed，你的 calculator 不应该 run 任何 evaluations，而应该只 take 最后 entered 的 operator，以便在下一次 operation 中被 used。
    *   当一个 result 被 displayed 时，pressing 一个新的 digit 应该 clear 这个 result 并 start 一个新的 calculation，而不是 appending 这个 digit 到已有的 result。Check 你的 calculator 是否如此！

#### [Extra credit](https://www.theodinproject.com/lessons/foundations-calculator#extra-credit)

*   Users 如果 do 了 get 一个所需的 math，就能 get floating point numbers，但他们还不能 type 它们 in。Add 一个 `.` button，并让 users input decimals！不过，确保别让他们 type 超过一个，比如：`12.3.56.5`。如果 display 里已经有一个 decimal separator，就 Disable 这个 `.` button。
*   Add 一个“backspace” button，这样，这个 user 如果 click 了错误的 number，就可以 undo 他们上一次的 input。
*   Add keyboard support!
