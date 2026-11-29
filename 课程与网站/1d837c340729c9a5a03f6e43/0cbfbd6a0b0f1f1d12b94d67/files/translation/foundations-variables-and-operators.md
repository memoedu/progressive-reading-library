# Variables and Operators

[原课页](https://www.theodinproject.com/lessons/foundations-variables-and-operators)

### [Introduction](https://www.theodinproject.com/lessons/foundations-variables-and-operators#introduction)

在前面的章节中，你学会了如何用 HTML 来 structure webpages，并用 CSS 来 style 它们。下一步是让这个 webpage 变得 _interactive_，这正是 JavaScript 的用途。

在本节中，我们将重点学习 JavaScript 的 fundamentals，以及你可以如何 use 它来 manipulate 这个 web page 与 user 之间所有各类 interactions。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-variables-and-operators#lesson-overview)

本节包含你将在本课中学习的 topics 的总体 overview。

*   通过一个 HTML file 进行 Running JavaScript code。
*   用 `let` 和 `const` 来 Declaring variables。
*   Performing number operations。
*   Performing string operations。
*   Using logical 和 mathematical operators。

### [如何 run JavaScript code](https://www.theodinproject.com/lessons/foundations-variables-and-operators#how-to-run-javascript-code)

在 Foundations 课程的大部分内容中，我们将要 writing 的所有 JavaScript 都会通过 browser 来 run。Foundations 和 NodeJS path 中后续的课程会向你展示如何在 browser environment 之外 run JavaScript。这意味着我们会让 browser execute 我们的 code，即使它来自我们 created 的一个 file。

在这些课程之外，目前你应该始终 default to 在 browser 中 running 你的 JavaScript，除非另有说明，否则你可能会遇到 unexpected errors。

最简单的入门方式是 create 一个内含 JavaScript code 的 HTML file。Use 这个 VS Code snippet `!` + `TAB`，来在你的 computer 上某处的一个 file 中 create 基本的 HTML skeleton。务必 include 这个 `<script>` tag：

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Document</title>
</head>
<body>

  <script>
    // Your JavaScript goes here!
    console.log("Hello, World!")
  </script>

</body>
</html>
```

Save 并在一个 web browser 中 open 这个 file up，然后 open up 这个 browser 的 console：

1.  在 blank webpage 上 Right-click。
2.  在“Inspect”或“Inspect Element”上 Click，以 open 这个 Developer Tools。
3.  Find 并 select 这个“Console” tab，你应该能在那里看到我们的 `console.log` statement 的 output。

#### [Live preview](https://www.theodinproject.com/lessons/foundations-variables-and-operators#live-preview)

你可以 use [Visual Studio Code 中的 Live Preview extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.live-server)，在你 save 自己的 file 时 automatically update 这个 browser，这样你在 edit 自己的 code 时就不必为了看到任何 changes 而 manually refresh 这个 page。试着 editing 这个 text，让它表达些不同的内容！

`console.log()` 是在你的 browser 中 print 一些内容到 developer console 的 command。你可以用它来 print 以下任何文章和练习中的结果到 console。我们鼓励你跟着本课及后续课程中的所有示例一起 code。

在一个 webpage 中 include JavaScript 的另一种方式是通过一个 external script。这与 linking external CSS docs 到你的 website 非常 similar。

```html
<script src="javascript.js"></script>
```

JavaScript files 的 extension 是 `.js`，类似于 stylesheets 的 `.css`。External JavaScript files 用于更 complex 的 scripts。

我们 named 我们的 file 为 `javascript.js`，但也可以选择任何 name，比如 `my-script.js` 或 `i-love-the-odin-project.js`。

### [Variables](https://www.theodinproject.com/lessons/foundations-variables-and-operators#variables)

这些是任何 program 的 building blocks。你可以把 variables 想象成你的 code 中用于 data 的“storage containers”。

[![Variable Box Illustration](../raw/media/8987986371bd5faac7f94e8dd24f64432760df27e34dc7485e1c9fcd8ced7186.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/d39eaf2ca95e80705f703bb218216c10508f5047/foundations/javascript_basics/fundamentals-1/imgs/00.png)

你可以使用 `let` keyword 来 declare variables。来试试吧！（没有双关的意思）。

```javascript
let firstName = "John";
let lastName = "Doe";

console.log(firstName);
console.log(lastName);
```

`console.log` 会 output 什么？试试吧！

你还可以 re-assign variables：

```javascript
let age = 11;
console.log(age); // outputs 11 to the console

age = 54;

console.log(age); // what will be output now?
```

注意 line 4 上没有 `let` - 我们不需要它，因为这个 variable 之前已经被 _declared_，而我们在这里仅仅是在 re-assigning 它！

Re-assigning 确实很酷，但如果我们_不_希望它发生呢？例如，我们可能有一个永远不需要被 re-assigned 的 _constant_ `pi`。使用 `const` keyword 就能做到这一点。

```javascript
const pi = 3.14;
pi = 10;

console.log(pi); // What will be output?
```

你的直觉可能会告诉你，`3.14` 会被 output。试试吧！

一个 error 被 thrown。它甚至不会 reach `console.log`！你可能会想，为什么我们会_想要_在自己的 code 中出现一个 error。说实话，errors 对于告诉我们 code 哪里出了问题，以及 issue 的确切位置，非常有帮助。没有它们，我们的 code 仍然无法做到我们想让它做到的事，但要找出哪里出了问题就会非常麻烦！

所以，总结一下，declare 一个 variable 有两种方式：

*   `let`，我们可以 re-assign 它。
*   `const`，我们**不能** re-assign 它，如果尝试，它就会 throw 一个 error。

还有第三种方式，`var`，这是最初在 JavaScript 中让 variables 被 declared 的方式。`var` 与 `let` 是 similar 的，因为这样 assigned 的 variables 可以被 reassigned，但它还有其他 quirks，在这个 language introduced `let` 和 `const` 时已被 cleared up。总的来说，它如今已经不用了。不过，你很可能会在某个时候遇到使用 `var` 的 code，所以知道它的存在是有用的。

### [Numbers](https://www.theodinproject.com/lessons/foundations-variables-and-operators#numbers)

Numbers 是 programming logic 的 building blocks！事实上，很难想到任何不涉及至少一点 basic math 的有用 programming task，所以了解 numbers 如何 work 显然非常重要。幸运的是，在 JavaScript 中，numbers behave 的方式是相当熟悉的。

例如，JavaScript follows standard mathematical **Order of Operations**（通常通过 **PEMDAS** 或 **BODMAS** 这样的 acronyms 来记忆）。这意味着：

1.  **Parentheses** (或 Brackets) 最先被 evaluated。
2.  **Exponentiation** 接下来按 from right to left 的顺序进行。
3.  **Multiplication** 和 **Division** 接下来按 from left to right 的顺序进行。
4.  **Addition** 和 **Subtraction** 最后按 from left to right 的顺序进行。

例如，这个 mathematical expression `(3 + 2) - 76 * (1 + 1)` 是 perfectly valid JavaScript；如果你在一个 `console.log` 中 put 那个 expression，它就会 evaluate exactly，正如你所预期的那样。

### [Assignment](https://www.theodinproject.com/lessons/foundations-variables-and-operators#assignment)

通过在你的 HTML file 中的一个 script tag 内 adding code，尝试以下 exercises:

1.  Add 2 个 numbers together! 在你的 script 中，type in `console.log(23 + 97)`。Running 这个应该会 log `120`。
2.  做同样的事，但要 add 6 个 different numbers together。
3.  现在 log 以下 expression 的 value: `(4 + 6 + 9) / 77`。这个 console 应该会 log approximately `0.24675`。
4.  让我们使用一些 variables!
    1.  在这个 script tag 中 Add 这个 statement: `let a = 10`。
    2.  在它下方，add `console.log(a)`。当你 run 这个时，这个 browser console 应该会 log `10`。
    3.  之后，用一个 different number value 来 re-assign `a`。之后再次 Log `a`，它应该会 show 这个 updated value (之前的 log 应该仍会 show `10` 的旧 value，因为那是在 `a` 被 re-assigned 之前)。
    4.  现在在这个 script 的底部 add `let b = 7 * a`。
    5.  Log `b` 是什么。它应该会 log 7 multiplied by 你 re-assigned `a` 时所用内容的 result。
5.  试试这个 sequence:
    1.  Declare 一个 const variable `max`，其 value 为 `57`。
    2.  Declare 另一个 const variable `actual`，并 assign 它 `max - 13`。
    3.  Declare 另一个 const variable `percentage`，并 assign 它 `actual / max`。
    4.  现在，如果你 log `percentage`，你应该会在 console 中看到一个类似 `0.7719` 的 value。
6.  花几分钟继续尝试你的 script tag 中的各种东西。之后，我们会学习如何真正让这些东西 show up 在 webpage 上，但所有这些 logic 都会保持不变。继续之前，请确保你已经熟悉这些内容。

阅读以下文章，加深你的理解。

1.  看看 [MDN 的“JavaScript 是什么？”](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/What_is_JavaScript)，了解 JavaScript 在 webpage 上的作用。
2.  阅读 JavaScript.info 上关于 [JavaScript 中的 variables](https://javascript.info/variables) 的介绍。
3.  这篇关于 [JavaScript math](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/Math) 的 MDN 文章从稍有不同的角度介绍了相同的信息，同时还教你如何在 JavaScript 中 apply 一些 basic math。你还能用 numbers 做更多事情，但这些就是你目前需要了解的全部内容。
4.  通读这篇关于 [JavaScript operators](http://javascript.info/operators) 的文章 (并 code along with!)。别忘了完成页面底部的“Tasks”！它会让你对自己在 JavaScript 中能用 numbers (以及其他东西！) 做些什么有相当清楚的认识。
