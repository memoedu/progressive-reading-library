# Understanding Errors

[原课页](https://www.theodinproject.com/lessons/foundations-understanding-errors)

### [Introduction](https://www.theodinproject.com/lessons/foundations-understanding-errors#introduction)

作为 developer，Reading 和 understanding error messages 是一项要求。乍看之下，许多初学者会对 error messages 望而却步，因为它们看起来“可怕”且难以理解，其中包含自己可能不熟悉的 terms。

然而，error messages 为 developers 提供了丰富的知识，并告诉你 resolve 它们所需知道的一切！能够无所畏惧地 parse error messages 和 warnings，会让你能够 effectively debug 你的 applications、获得他人有意义的帮助，并在面对 error 时有勇气继续前进。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-understanding-errors#lesson-overview)

本节概述了你将在本课中学习的主题。

*   Name 至少三种 JavaScript errors。
*   Identify 一个 error message 中有助于你 find 这个 error 在何处 originates 的两个部分。
*   能够理解如何 research 和 resolve errors。

### [一个 error 的 anatomy](https://www.theodinproject.com/lessons/foundations-understanding-errors#the-anatomy-of-an-error)

一个 error 是 object 的一种 type，built into 这个 JS language，consisting of 一个 name/type 和一条 message。Errors contain 关键信息，这些信息可以帮助你 locating 导致这个 error 的 code、determining 你为什么会遇到这个 error，以及 resolving 这个 error。

假设我们在一个 linked to 一个 HTML page 的 `script.js` file 中已经 written 以下 code：

```javascript
const a = "Hello";
const b = "World";

console.log(c);
```

这段 code 会 run，但它会 generate 一个 error。用技术术语来说，这叫作“throwing”一个 error。一个 error 的第一部分 displays 这个 error 的 type。这提供了第一条线索，帮助你了解自己正在处理什么。我们将在本课稍后进一步学习不同的 error types。在这个例子中，我们有一个 `ReferenceError`。

[![Reference Error Example](../raw/media/289105f158be69f084ca4dc72b7d341a0b4973cea8762f1cb84cab518950728c.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/175b5ef2a1b4758a7b75f4ef43d7e27203e5707b/foundations/javascript_basics/understanding_errors/imgs/00.png)

当有人 refers to 一个在 current scope 内未 declared 和/或 initialized 的 variable 时，就会有一个 `ReferenceError` 被 thrown。在我们的例子中，error message 解释说，这个 error 之所以 occurred，是因为 `c is not defined`。

这个 type 的不同 errors 会有不同的 messages，具体取决于是什么 causing 这个 `ReferenceError`。例如，你可能遇到的另一条 message 是 `ReferenceError: can't access lexical declaration 'X' before initialization`。

正如我们所见，这指向的原因与上面最初的 `ReferenceError` 完全不同。Understanding 这个 error type 和这个 error message，对于 comprehending 你为什么会收到这个 error 至关重要。

一个 error 的下一部分会提供 file 的 name，你可以在这个 file 中 find 这个 error (在这个例子中，就是我们的 `script.js`)，还会提供 line number。

这让你能够轻松 navigate to 你的 code 中 problematic 的 line。这里，error originates from `script.js` 的 fourth line，它以 link 的形式 displayed 在 error message 下方，text 为 `at script.js:4`。如果你 click 这个 link，大多数 browsers 会 navigate to Developer Tools 的 Sources tab 中的 exact line of code 以及你的 script 的其余部分。

有时，你的 browser 的 console 还会 display 这个 error 正在 occurring 的 line 中的 column (或 character)。在我们的例子中，这就是 `at script.js:4:13`。

一个 error 的另一个重要部分是 **stack trace**。它帮助你理解这个 error 是何时在你的 application 中被 thrown 的，以及哪些 functions 被 called 并 led up to 这个 error。因此，例如，如果我们有以下 code：

```javascript
const a = 5;
const b = 10;

function add() {
  return c;
}

function print() {
  add();
}

print();
```

我们的 function `print()` 应该 call on `add()`，后者 returns 一个 named `c` 的 variable，而这个 variable 目前尚未被 declared。对应的 error 如下：

[![Reference Error Stack Trace](../raw/media/55bef27e82f050bb7bce04d9d81f6875cead6b39bc970136f5d60acbe3ee97f3.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/284f0cdc998be7e4751e29e8458323ad5d320303/foundations/javascript_basics/understanding_errors/imgs/01.png)

这个 stack trace 告诉我们：

1.  `c is not defined` in scope of `add()`，后者是在 line 5 上 declared 的。
2.  `add()` 是 called by `print()` 的，后者是在 line 9 上 declared 的。
3.  `print()` 本身是在 line 12 上 called 的。

因此，这个 stack trace 让你 trace 一个 error 的 evolution 到它的 origin，在这里就是 `add()` 的 declaration。

### [errors 的常见 types](https://www.theodinproject.com/lessons/foundations-understanding-errors#common-types-of-errors)

这些是你会遇到的一些最常见的 errors，因此理解它们很重要。

#### [Syntax error](https://www.theodinproject.com/lessons/foundations-understanding-errors#syntax-error)

当你尝试 run 的 code 没有 written correctly，也就是不符合 JavaScript 的 grammatical rules 时，一个 syntax error 就会 occurs。例如，下面这样：

```javascript
function helloWorld() {
  console.log "Hello World!"
}
```

将会 throw 以下 error，因为我们忘记了 `console.log()` 的 parentheses！

[![Syntax Error Example](../raw/media/29dfeb8ff18035b954c965246867e028143cf6b51c5c9c31140f1252d1136b6f.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/284f0cdc998be7e4751e29e8458323ad5d320303/foundations/javascript_basics/understanding_errors/imgs/02.png)

#### [Reference error](https://www.theodinproject.com/lessons/foundations-understanding-errors#reference-error)

我们在本课的第一个 example 中介绍过 reference errors，但务必记住，它们之所以 arise，是因为无论你尝试 reference 的是哪个 variable，它都不 exist（在 current scope 内） - 或者它被 spelled incorrectly 了！

#### [Type error](https://www.theodinproject.com/lessons/foundations-understanding-errors#type-error)

这些 errors 会由于几种不同的原因而被 thrown：

根据 MDN，一个 `TypeError` 可能在以下情况中被 thrown：

> *   一个 passed 给某个 function 的 operand 或 argument 是 incompatible with 那个 operator 或 function 所 expected 的 type 的；
> *   或者尝试 modify 一个无法被 changed 的 value 时；
> *   或者尝试以一种 inappropriate 的方式 use 一个 value 时。

假设我们有两个 strings，而你想 combine 它们来 create 一条 message，如下所示：

```javascript
const str1 = "Hello";
const str2 = "World!";
const message = str1.push(str2);
```

[![Type Error Example](../raw/media/6ae42cad183cd9e52b8b6f9909d22bc0cd72e9359412b06988d26cdf63c8216f.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/4ed59981b4ce2c60b5b83bf7415d3127b61821f5/foundations/javascript_basics/understanding_errors/imgs/03.png)

这里，我们 get 一个 `TypeError`，其 message 说明 `str1.push is not a function`。这是一个常见的 error message，会让学习者困惑，因为你可能知道 `.push()` 肯定是一个 function（例如，如果你以前曾用它来 add items 到 _arrays_ 中）。

但关键就在这里 - `.push()` 不是一个 String method，而是一个 Array method。因此，它是你无法作为 String method 找到的那个“not a function”。如果我们 change `.push()` to `.concat()`，也就是一个 proper String method，我们的 code 就会按预期 runs！

遇到 `TypeError` 时，值得记住的一点是，要考虑你正尝试针对其 run 一个 method 或 operation 的 data type。你很可能会发现，它并不是你以为的那样，或者这个 operation 或 method 与那个 type 并不 compatible。

### [关于 resolving errors 的技巧](https://www.theodinproject.com/lessons/foundations-understanding-errors#tips-for-resolving-errors)

到这里，你可能想知道我们如何才能 resolve 这些 errors。

1.  我们可以先认识到，error message 是你的朋友 - 而不是敌人。Error messages 会_确切地_告诉你，你的 code 哪里出了问题，以及要 examine 哪些 lines 才能找到 error 的 source。没有 error messages，debug 我们的 code 就会是一场_噩梦_ - 因为它仍然不会 work，我们却不知道原因！
2.  现在，该 Google 这个 error 了！你很可能在 StackOverflow 或 documentation 中找到一个 fix 或解释。即使没有，你也会更清楚自己为什么会 receiving 这个 error。
3.  Use 这个 debugger！如前所述，debugger 非常适合更复杂的 troubleshooting，也是 developer 的一个关键 tool。你可以 set breakpoints，在你的 application 的 execution 期间的任意时刻 view 任意给定 variable 的 value，step through code line by line，等等！它是一个极有价值的 tool，每个 programmer 都应该知道如何 use 它。
4.  Make use of 这个 console！`console.log()` 是进行 quick debugging 的常见选择。对于更复杂的 troubleshooting，using 这个 debugger 可能更合适，但 using `console.log()` 非常适合获得 immediate feedback，而无需 step through 你的 functions。还有其他有用的 methods，例如 `console.table()`、`console.trace()`，等等！

### [Errors vs. warnings](https://www.theodinproject.com/lessons/foundations-understanding-errors#errors-vs-warnings)

最后，许多人遇到 warnings 时，会把它们当成 errors。Errors 会 stop 你的 program 或你可能正在尝试 run 的任何 process 的 execution，并 prevent 后续 action。另一方面，Warnings 是一些 messages，能让你了解 potential problems；这些 problems 不一定会 crash 你的 program at runtime，甚至可能根本不会！

虽然你应该尽可能早地 address 这些 warnings，但 warnings 不如 errors 那么严重，而且更可能是 informational。Warnings 通常 shown 为 yellow，而 errors 通常 shown 为 red。虽然这些颜色并非规定，但无论你在哪个 platform 上遇到它们，两者之间通常都会有 visual differentiation。

### [Assignment](https://www.theodinproject.com/lessons/foundations-understanding-errors#assignment)

1.  现在，该阅读 documentation 了！通过 MDN Docs，进一步了解 [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError)、[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) 和 [TypeError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError)。不用担心现在就要完全理解所有 documentation；目标是让你熟悉这些 concepts。这些 examples use “try…catch” statements，它们会 execute “try” block 内的 code。如果一个 error occurs，它就会被 “catch” block automatically caught。这使你能够在 errors terminate 这个 script 之前 tackle 它们，从而在 “catch” block 内适当地 handle 它们。目前，只需记住 “try…catch” statements exist，而且随着你逐步学习 curriculum，它们会变得有用。
    
2.  完成 [“哪里出了问题？Troubleshooting JavaScript”](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/What_went_wrong)。务必 download 他们提供的、含有 intentional errors 的 starter code。
