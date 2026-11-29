# Function Basics

[原课页](https://www.theodinproject.com/lessons/foundations-function-basics)

### [Introduction](https://www.theodinproject.com/lessons/foundations-function-basics#introduction)

接下来就要变得_非常_有趣了。到目前为止，你一直在 writing 相当多的 code 来 solve 各种 problems，但这些 code 还没有发挥出本可以发挥的用处。

想象一下，拿出你的一份 scripts，对它进行 bundling，形成一个小 package，你可以反复 use 它，而无需 rewrite 或 change 其中的 code。这就是 functions 的威力，而且它们在 JavaScript 中_不断_被 used。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-function-basics#lesson-overview)

本节包含你将在本课学习的主题的总体概述。

*   如何 define 和 invoke 不同种类的 functions。
*   如何 use 这个 return value。
*   function scope 是什么。

### [Functions](https://www.theodinproject.com/lessons/foundations-function-basics#functions)

让我们结合下面的 example function 来讨论 parameters 和 arguments：

```javascript
function favoriteAnimal(animal) {
    return animal + " is my favorite animal!"
}

const message = favoriteAnimal('Goat')
console.log(message)
```

在 JavaScript 中，parameters 是 function declaration 中 listed 在 parentheses `()` 之间的 items。Function arguments 是我们决定 pass 给 function 的 actual values。

在上面的 example 中，function definition 是在第一个 line 上 written 的：`function favoriteAnimal(animal)`。在 parentheses 内可以找到这个 parameter，即 `animal`。我们也可以同样轻松地 replace `animal`，用 `pet`、`x` 或 `blah` 代替。不过，在这种情况下，naming 这个 parameter 为 `animal` 能给 reading 我们的 code 的人提供一点上下文，让他们不必猜测 `animal` 最终可能 contain 什么。

通过在 `favoriteAnimal` function declaration 的 parentheses 内 putting `animal`，我们是在告诉 JavaScript，我们会 send _某个_ value 给我们的 `favoriteAnimal` function。这意味着 `animal` 只是某个未来 value 的一个 **placeholder**。但我们正在 sending 什么 value 呢？

在第五个 line 中，`favoriteAnimal('Goat')` 就是我们 calling 我们的 `favoriteAnimal` function，并在那个 function call 内 passing 这个 value `'Goat'` 的地方。这里，`'Goat'` 是我们的 argument。我们是在告诉这个 `favoriteAnimal` function：“请 send `'Goat'` 给这个 `favoriteAnimal` function，并在这个 `animal` placeholder 所在的每个位置 use `'Goat'`。”由于 using 一个 parameter 所提供的 flexibility，我们可以 declare 任意一种动物为我们最喜欢的动物。

这里有一张 diagram，帮助你 visualize parameters 如何被 passed 给一个 function，以及 values 如何从它那里被 returned。

[![how parameters are passed to a function and how values are returned from it](../raw/media/82f0d261007c6eef8f79319fc4d6febceb211bcaddc6a8734866a62417e8932c.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/c53dd9a12f0c9afde0d9229f82a176170f12e120/foundations/javascript_basics/function_basics/imgs/00.png)

请注意，虽然我们正在 `message` variable 内 storing `favoriteAnimal('Goat')` 的 outcome，之后又 passing `message` 作为 `log()` 的一个 argument，但也可以在另一个 function call 中 pass in 一个 function call 作为一个 argument。

```javascript
function favoriteAnimal(animal) {
    return animal + " is my favorite animal!"
}

console.log(favoriteAnimal('Goat'))
```

在上面的 example 中，我们在 `log()` 中 pass in `favoriteAnimal('Goat')` 作为一个 argument。这样做时，`favoriteAnimal('Goat')` function call 的 return value（即 string `"Goat is my favorite animal!"`）被 used 作为 `log()` 的 argument，而无需先在一个单独的 variable 中 storing 它。

请记住这种可能性，因为你会相当频繁地 passing in function calls 作为 arguments。如果我们只是单独 called `favoriteAnimal('Goat')`，而没有 passing 它作为 `console.log` 的一个 argument 来 print 它的 return value，它仍然会 return 那个 string…却没有去处。console 中不会有任何内容 appear，这个 string 也不会被 stored 在一个 variable 中。

你可以自行对这段 code 进行 experiment，并 replace `'Goat'`，用你最喜欢的动物代替。注意到我们如何能 change 这个 argument 为任何喜欢的东西了吗？也试试在 function declaration 和 function body 中 changing `animal`。这样做时会发生什么？

### [Assignment](https://www.theodinproject.com/lessons/foundations-function-basics#assignment)

#### [MDN exercises](https://www.theodinproject.com/lessons/foundations-function-basics#mdn-exercises)

注意，指定的 MDN 文章也附有各自的 exercises，你**不**应该做这些 exercises，因为它们涉及我们尚未接触的知识。

1.  阅读 JavaScript.info 上的 [function basics](http://javascript.info/function-basics) 文章。我们之前提过，多年来 JavaScript 发生了一些变化，而 functions 最近也有了一些创新。这篇文章介绍了其中一项比较实用的新能力：‘default parameters’。（注意：“Functions == Comments” 章节以及本课末尾的最后一个“task”都 uses loops，你将在下一课学习 loops。 不必担心这些内容。）
2.  阅读这篇 [MDN 关于 functions 的文章](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/Functions)。其中有些 functions 可能超出了本课的范围，不必担心，但请特别留意有关 ‘Function Scope’ 的章节。Scope 经常让 beginner 和 intermediate coders 感到困惑，因此值得提前花些时间学习。
3.  阅读这篇关于 [return values](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/Return_values) 的文章。
4.  现在，阅读这篇介绍 JavaScript 中 functions 的 [function expressions](http://javascript.info/function-expressions) 文章，进一步了解相关背景，再阅读关于 [arrow functions](http://javascript.info/arrow-functions-basics) 的文章，初步了解 arrow functions。Arrow functions 很有用，但并非至关重要，所以暂时不必太担心。我们在这里介绍它们，是因为你在后续学习中很可能遇到它们；每当它们出现时，最好至少对自己看到的内容有_一些_了解。
5.  最后，了解一下 [JavaScript Call Stack](https://www.javascripttutorial.net/javascript-call-stack/)。这篇文章深入介绍了 call stacks，以及 `return` 在 chained function calls 的情境中如何 works。如果你暂时还不能完全理解，不必担心，但要记住你的 `return`ed values 正在 going 到哪里，这很重要。这也算是提前接触一点 computer science。

我们来 write 一些 functions 吧！ 在一个 skeleton HTML file 的 `script` tag 中 Write 这些内容。如果你忘了如何 set 它 up，请回顾我们关于[如何 run JavaScript code](https://www.theodinproject.com/lessons/foundations-fundamentals-part-1#how-to-run-javascript-code) 的说明。

暂时只需 write 每个 function，并用 `console.log` test 其 output。

1.  Write 一个 function，called `add7` 它 takes 一个 number 并 returns 那个 number + 7。
    *   `add7(10)` 应该 return `17`
2.  Write 一个 function，called `multiply` 它 takes 2 个 numbers 并 returns 它们的 product。
    *   `multiply(3, 2)` 应该 return `6`
3.  Write 一个 function，called `capitalize` 它 takes 一个 string 并 returns 那个 string，其中 _仅_ first letter 是 capitalized 的。 请确保它能够 take strings，这些 strings 可以是 lowercase、UPPERCASE 或 BoTh。
    *   `capitalize("abcd")` 应该 return `"Abcd"`
    *   `capitalize("ABCD")` 应该 return `"Abcd"`
    *   `capitalize("aBcD")` 应该 return `"Abcd"`
4.  Write 一个 function，called `lastLetter` 它 takes 一个 string 并 returns 那个 string 的 very last letter:
    *   `lastLetter("abcd")` 应该 return `"d"`
