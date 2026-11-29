# Data Types and Conditionals

[原课页](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals)

### [Introduction](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals#introduction)

在 JavaScript 中，你会遇到几种极其常见的 types of data，而这些关于 fundamentals 的课程将帮助你在所有这些方面打下非常扎实的基础。不过，在我们开始深入探讨之前，请先阅读这篇[关于 JavaScript 中最常见的 data types 的 overview](http://javascript.info/types)。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals#lesson-overview)

本节包含你将在本课中学习的主题的总体 overview。

*   说出 JavaScript 中的八种 data types。
*   理解 single、double 和 backtick quotes 之间的 difference。
*   在一个 string 中 Embed 一个 variable/expression。
*   理解什么是 method。
*   说出那三种 logical operators。
*   理解什么是 comparison operators。
*   理解什么是 conditionals。
*   理解什么是 nesting。
*   理解什么是 truthy 和 falsy values。

### [Strings](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals#strings)

根据你所做工作的种类，你最终可能会更多地处理一段段 text，而非 numbers。一个 **string** 就是一段 text……也是这门 language 的一个 fundamental building block。

1.  阅读这篇[关于 JavaScript 中的 strings 的 MDN tutorial](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/Strings)，并跟着 code along。跳过 `Concatenation in context` 这一节，因为其中涉及的 concepts 会在后面关于 DOM Manipulation 的课程中讲到。
2.  学习[这篇关于 string methods 的 W3Schools 课程](https://www.w3schools.com/js/js_string_methods.asp)，进一步了解你能用 strings 做些什么。一个 **method** 是 built into 这门 language 或特定 data types 的一些 functionality。
3.  built-in string methods 还有很多，远比前一个资源展示的多。你不必通读这份资料，更不用说记住其中的内容，但你应该知道这份[关于 strings 的 MDN documentation](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String)。你会在这里找到更多关于 strings 的信息，以及一份关于 built-in methods 的 exhaustive reference，所以请 bookmark 它！

### [Conditionals](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals#conditionals)

现在该讲有趣的内容了…… 到目前为止，我们通过 programming 所做的事情，大多用 basic math skills 也能做到。当然，我们已经告诉了 computer 如何 do the math，这让它变得 quicker，但 programming 的本质是教会 computer 如何 make decisions，从而做更复杂的事情。Conditionals 就是我们实现这一点的方式。请阅读以下资源：

1.  学习 conditionals 的第一步，是确保你充分掌握了 [comparisons](http://javascript.info/comparison)。
2.  这篇 [MDN 关于 conditionals 的 article](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/conditionals) 是一份很好的 introduction，介绍了 write conditional code 的各种方式。
3.  [JavaScript.info’s lesson on `if/else`](http://javascript.info/ifelse) 涵盖了相同的 basic concept（通读一遍，作为 review！），而且——更重要的是——在页面底部提供了惯常的 tasks！
4.  通读 [JavaScript.info 关于 logical operators 的 lesson](http://javascript.info/logical-operators)。关于这次阅读中的 tasks，先提醒一下：有些问题中，你会看到 `alert()`，其 parenthesis 内有一个 number 或 string。这里发生的情况会在后面的 curriculum 中讨论。有些答案现在可能让你觉得不太合理，但它们是准确的，随着你在 curriculum 中不断学习，你会理解它们。现在不用太担心！
5.  [Learn about the `switch` statement](https://javascript.info/switch)，在你有 multiple conditions 时很方便。

### [Assignment](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals#assignment)

为了让你充分练习，我们准备了一些 JavaScript exercises 供你尝试。其中包含 tests，用来确保你的 code 按预期 works。无论在哪里看到 `return`，它都只是表示：当这个 function finishes running 时，它会 spit back 任何 comes after `return` 的内容。在以后的 lessons 中，我们会更详细地介绍这些 concepts，所以现在先坚持一下！

务必遵循这里列出的顺序。阅读所有说明，watch 这个 terminal，并 read 所有 errors。

1.  按照 [instructions in the README of our `javascript-exercises` repository](https://github.com/TheOdinProject/javascript-exercises#how-to-use-these-exercises) 来 set up 你的 local environment。
2.  在你 forked 这个 repository、cloned 它并 installed Jest 后，navigate 到这个 [JavaScript exercises repository’s `foundations/data_types_and_conditionals`](https://github.com/TheOdinProject/javascript-exercises/tree/main/foundations/data_types_and_conditionals) directory。在按顺序完成以下 exercises 之前，先 Review 每个 README file：
    *   `01_helloWorld`（这个 exercise 特意设计得非常 beginner-friendly，以确保你的一切都已 set up properly！）
    *   `02_addNumbers`
    *   `03_numberChecker`
    *   `04_mathEquations`
    *   `05_joinStrings`

Note：这些 exercises 的 Solutions 可以在每个 exercise 的 `solution` folder 中找到。
