# Project: Rock Paper Scissors

[原课页](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors)

### [Introduction](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#introduction)

在这个 project 中，你将 create 这个 game：[Rock Paper Scissors](https://www.wikihow.com/Play-Rock,-Paper,-Scissors)。这个 game 将完全在 console 中 played。

#### [暂时没有 GUI](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#no-gui-yet)

下面的一些学生 solutions contain buttons、text 和其他 elements。这些 elements 是所谓的 graphical user interface (GUI) 的一部分。你将在之后的一课中 create 这个 GUI。在此期间，记得向 GitHub commit 你的 code。

### [Problem solving approach](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#problem-solving-approach)

由于这是第一个从零 built 的 JavaScript project，记住 [Problem Solving 课程](https://www.theodinproject.com/lessons/foundations-problem-solving)中的明智之言很重要。对于这个 project 中的每个 step，请务必做到以下几点

1.  Plan 或 pseudocode 你的 solution。
2.  Write 这个 code。
3.  Test 你的 code，确保它 works。

### [Assignment](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#assignment)

#### [专注于眼前的任务](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#focus-on-the-task-at-hand)

在 making 像这样的 interactive projects 时，你可能会想 add 更多 features、improve 你的 website 的 interactivity、user experience、design 和 styling，等等。

我们建议不要这样做，而是将这番精力留给你的 portfolio projects。更多信息，请阅读[“Strategically building 你的 portfolio”，出自“成为 TOP 的成功故事”](https://dev.to/theodinproject/strategically-building-your-portfolio-1km4)。

记得尽早且经常 commit！要温习一下，请查看 [commit messages 课程](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/commit-messages)。

#### [Step 1: Setup 这个 project structure](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#step-1-setup-the-project-structure)

1.  为你的 project Create 一个新的 Git repository。
2.  Create 一个带有 script tag 的 blank HTML document。
3.  Check JavaScript 是否已 linked correctly:
    *   在 JavaScript 中 Write `console.log("Hello World")`。
    *   Check 在你 open 你的 webpage 后，“Hello World” 是否在 browser console 中 logged。

在这个 script tag 内 link to 一个 external JavaScript file 是 best practice。Using 一个 external JavaScript file keeps 你的 HTML file clean 且 organized。

你不必在这个 HTML file 中 write 额外的 code。这个 game 完全通过 console 来 played。

#### [Step 2: Write 这个 logic 来 get 这个 computer choice](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#step-2-write-the-logic-to-get-the-computer-choice)

你的 game 将会 played against 这个 computer。你将 write 一个会 randomly returns “rock”、“paper”或“scissors”的 function。

1.  Create 一个 named `getComputerChoice` 的新 function。
2.  Write 这段 code，使得 `getComputerChoice` 将会 randomly `return` 以下 string values 中的一个：“rock”、“paper”或“scissors”。
    *   **Hint**: 这个 [Math.random](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random) method returns 一个 greater than or equal to 0 且 less than 1 的 random number。想想你可以如何 use 它来 conditionally return 多个 choices 中的一个。
    *   **Note**: 有些学习者可能认为 arrays 对这个 problem 是必需的，但其实并不是。如果你不熟悉 arrays，不用担心 - 课程稍后会介绍它们。
3.  在进入下一步之前，通过 using `console.log` 或 [这些 browser developer tools](https://www.theodinproject.com/lessons/foundations-javascript-developer-tools) 来 Test 你的 function returns 的结果是否符合预期。

#### [Step 3: Write 这个 logic 来 get 这个 human choice](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#step-3-write-the-logic-to-get-the-human-choice)

你的 game 将由一个 human player 来 played。你将 write 一个 takes 这个 user choice 并 returns 它的 function。

1.  Create 一个 named `getHumanChoice` 的新 function。
2.  Write 这段 code，使得 `getHumanChoice` 将根据 user inputs 的内容来 return 一个 valid choices 中的选项。
    *   **Hint**: Use 这个 [prompt](https://developer.mozilla.org/en-US/docs/Web/API/Window/prompt) method 来 get 这个 user 的 input。
    *   如果 user enters 一个 invalid input，你不需要 handle reprompting，因为这会需要用到我们稍后才会讲解的内容。目前，只需 assume 这个 user 将 always enter 一个 valid choice。
3.  通过 using `console.log` 来 Test 你的 function returns 的结果。

#### [Step 4: Declare 这些 players score variables](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#step-4-declare-the-players-score-variables)

你的 game 将 keep track of 这些 players score。你将 write 用于 keep track of 这些 players score 的 variables。

1.  在 global scope 中 Create 两个 named `humanScore` 和 `computerScore` 的新 variables。
2.  用 `0` 的 value Initialize 那些 variables。

#### [Step 5: Write 用于 play 单个 round 的 logic](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#step-5-write-the-logic-to-play-a-single-round)

你的 game 将逐个 round 地 played。你将 write 一个 function，它 takes human 和 computer player choices 作为 arguments，plays 单个 round，increments 该 round winner 的 score，并 logs 一条 winner announcement。

1.  Create 一个 named `playRound` 的新 function。
2.  为 `playRound` Define 两个 parameters：`humanChoice` 和 `computerChoice`。Use 这两个 parameters 来 take human 和 computer choices 作为 arguments。
3.  Make 你的 function 的 `humanChoice` parameter case-insensitive，以便 players 能够 input “rock”、“ROCK”、“RocK”或其他 variations。
4.  为你的 `playRound` function Write 用于 `console.log` 一个 representing round winner 的 string value 的 code，例如：“You lose! Paper beats Rock”。
5.  根据 round winner，Increment `humanScore` 或 `computerScore` variable。

Example code:

```javascript
function playRound(humanChoice, computerChoice) {
  // your code here!
}

const humanSelection = getHumanChoice();
const computerSelection = getComputerChoice();

playRound(humanSelection, computerSelection);
```

#### [Step 6: Write 用于 play 整个 game 的 logic](https://www.theodinproject.com/lessons/foundations-rock-paper-scissors#step-6-write-the-logic-to-play-the-entire-game)

你的 game 将 play 5 个 rounds。你将 write 一个 named `playGame` 的 function，它 calls `playRound` 来 play 5 个 rounds，keeps track of 这些 scores，并在最后 declares 一个 winner。

1.  Create 一个 named `playGame` 的新 function。
2.  Move 你的 `playRound` function 和 score variables，使它们 declared 在新的 `playGame` function 内
3.  Play 5 个 rounds，方式是 calling `playRound` 5 次。
    *   **Hint**: 当你 assign 一个 function call 给一个 variable 时，那个 function 的 return value 会被 assigned 给那个 variable。随后 Accessing 这个 variable 时，只会 provide 那个 assigned value；它不会 recall 那个 function。你需要 recall 这些 choice functions，以 get 每个 round 的新 choices。
    *   如有必要，Re-work 你之前的 functions，或 create 更多 helper functions。具体来说，你可能希望 change 这些 return values，使它们更有用。
    *   如果你已经了解 loops，就可以 use 它们。如果还不了解，也不用担心！Loops 将在下一课中讲到。
