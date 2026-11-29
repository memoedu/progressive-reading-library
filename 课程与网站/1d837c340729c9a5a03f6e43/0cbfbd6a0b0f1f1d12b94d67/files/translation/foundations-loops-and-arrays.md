# Loops and Arrays

[原课页](https://www.theodinproject.com/lessons/foundations-loops-and-arrays)

### [Introduction](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#introduction)

programming 的挑战之一是 repetition。虽然一些 manual repetition 完全没问题，但有时我们希望 streamline repeated instructions，让它们 more readable。另一个挑战是 dealing with 大量的 data。例如，如果你想 store 你班上所有学生的 names，你会怎么做？你可以为每个 name create 一个 variable，但那会很繁琐，而且 inefficient。它也会很难 manage 和 update。如果你之后想 change 或 access 这些 names 呢？

幸运的是，有办法处理这些问题。在本课中，你将学习 loops，它们是允许你 execute 一个 block of code repeatedly 的 control structures。你还将学习 arrays，它们是能在一个 single variable 中 store multiple values 的 data structures。Arrays 对 organizing 和 manipulating 大量的 data 非常有用。Loops 在对一个 array 的每个 element performing 相同的 operation 时，往往很方便。最后，你将接触 test-driven development (TDD)，这是在你 write 这个 code 本身之前，为你的 code writing tests 的做法。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#lesson-overview)

本节包含你将在本课中学习的主题的总体 overview。

*   Using loops.
*   Using arrays.
*   Using array methods，例如 `map`, `filter` 和 `reduce`。
*   动手练习 TDD exercises。

### [Loops](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#loops)

Computers 不会累，而且它们真的、_真的_很 fast！因此，它们很适合 solving 那些涉及多次 doing calculations 的 problems。在某些情况下，一个 computer 能在短短几 seconds 内 repeat 一个 task _thousands_ 甚至 _millions_ 次，而人类可能需要很多 hours（显然，这里的 speed depends on calculation 的 complexity 和 computer 本身的 speed）。

为了多次 repeat 一组 instructions，我们可以 use 一个 **loop**。请阅读以下关于 loops 的资料。其中一些会包含 use arrays 的示例，我们将在下一节更详细地介绍 arrays，不过目前只需知道 arrays 就是 items 的 lists。

1.  阅读 [MDN 的 Looping Code](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/Looping_code)。这篇比较长，但请务必完成页面底部附近的 exercises。
2.  再看一遍相同的信息，这次来自 [JavaScript.info 的“Loops: While 和 For”](http://javascript.info/while-for)，讲解的情境略有不同。请务必完成页面末尾的 exercises。通过动手实践，你能学得最好。

### [Arrays](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#arrays)

Strings 和 numbers 可能是我们的 building blocks，但随着你的 scripts 变得更 complex，你将需要一种方式来 deal with 数量庞大的这些内容。幸运的是，JavaScript 有几种专门 used 于此的 data types。一个 Array 是一个由 items 组成的 ordered collection (strings, numbers, 或其他东西)。你可能会发现，下面一些资料中演示的某些 array methods 所做的事情与 loops 相似。有时你可能需要通过一个实际的 loop 获得更多 control，但有时合适的 array method 就能很好地完成任务，而且你更喜欢它 reads 的方式。

1.  这门 [JavaScript Arrays crash course](https://www.youtube.com/watch?v=7W4pQQ20nJg) 用大约 6 minutes 介绍了 JavaScript 中 arrays 的 overview。
2.  通读这篇来自 JavaScript.info 的 [关于 arrays 的 intro](https://javascript.info/array)。你不需要完成页面末尾的 exercises。
3.  通读 JavaScript.info 的 [array method 指南](https://javascript.info/array-methods)，以更深入地了解 JavaScript 中更多的 array methods。再次提醒，你不需要完成页面末尾的 exercises；我们之后会再来学习这些内容。
4.  Bookmark [MDN 的 Array documentation](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)。你不需要记住这里的任何内容。在这里，你能找到所有 built-in array properties 和 methods，以及它们的 documentation。在你 code 和 solve problems 时，你很可能会经常回来查阅它。

### [一些 array magic 的 examples](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#some-examples-of-array-magic)

arrays 除了是 store data 的一种快捷方便的方式之外，还有一个由 functions 组成的 set，可以用非常强大的方式 manipulating 那些 data。等你对这些 functions 更有经验后，你就会开始发现，到处都有使用它们的机会！这样的 functions 其实只有几个，但你很快就会看到，用它们能做的事情几乎无穷无尽。

作为我们所说内容的一个 example，让我们考虑一个 `sumOfTripledEvens` function。它会：

1.  Take in 一个 array。
2.  对于每个 even number，它会 triple 它。
3.  然后它会 sum 所有那些 even numbers。

你能想到如何使用 pseudocode 来 implement 一个这样的 function 吗？

1.  我们需要仅对这些 even numbers perform 一个 operation。
2.  我们需要 transform _那些_ numbers，方法是 multiplying 它们 by 3。
3.  最后，我们需要 add 上一步 transformation 得到的 result up。

所以，使用这个 logic，你最后可能会 implementing 类似这样的内容：

```javascript
function sumOfTripledEvens(array) {
  let sum = 0;
  for (let i = 0; i < array.length; i++) {
    // Step 1: If the element is an even number
    if (array[i] % 2 === 0) {
      // Step 2: Multiply this number by three
      const tripleEvenNumber = array[i] * 3;

      // Step 3: Add the new number to the total
      sum += tripleEvenNumber;
    }
  }
  return sum;
}
```

在上面的 code 中，有 3 个重要的 snippets 需要考虑：

*   `if (array[i] % 2 === 0)`: checks 一个 given number 是否是 even。
*   `const tripleEvenNumber = array[i] * 3`: gets triple 那个 number。
*   `sum += tripleEvenNumber`: increments 这个 sum by 那个 number。

每一个 piece 都 solves 我们的 code 中的一个关键 problem。不过，我们可以用一些 array methods 做同样的事，而且有时候，result 会稍微更容易 read 和 understand。让我们花点时间，看看可以如何使用其中的一些。

#### [这个 map method](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#the-map-method)

`map` 就是这样的一个 function。它 expects 一个 `callback` 作为 argument，这只是一种听起来很高级的说法，意思是“我希望你 pass 另一个 function 作为我的 function 的 argument”。

假设我们有一个 function `addOne`，它 takes in `num` 作为 argument，并 outputs 那个 `num` increased by 1，以及一个由 numbers 组成的 array `[1, 2, 3, 4, 5]`。假设我们想使用我们的 `addOne` function 来 increment 所有这些 numbers by 1。

与其 making 一个 `for` loop 并 iterating over 上面的 array，我们可以改用我们的 `map` array method，它会为我们 **automatically** iterates over 一个 array。除了简单地 passing 我们想使用的 function in，我们不需要做任何额外的工作：

```javascript
function addOne(num) {
  return num + 1;
}
const arr = [1, 2, 3, 4, 5];
const mappedArr = arr.map(addOne);
console.log(mappedArr); // Outputs [2, 3, 4, 5, 6]
```

`map` returns 一个 new array，并且不会 change 原来的 array。

```javascript
// The original array has not been changed!
console.log(arr); // Outputs [1, 2, 3, 4, 5]
```

以这种方式 Using `map`，可能比 writing 一个 `for` loop 并 iterating over 这个 array 更 elegant。不过，我们还能做得更好。由于我们没有在其他地方 using `addOne`，而且它是一个 simple function，我们可以使用 arrow function，在 `map` 内部直接 define 它为 inline，如下所示：

```javascript
const arr = [1, 2, 3, 4, 5];
const mappedArr = arr.map((num) => num + 1);
console.log(mappedArr); // Outputs [2, 3, 4, 5, 6]
```

#### [filter method](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#the-filter-method)

`filter` 与 `map` 有些 similar。它仍然 iterates over 这个 array，并对每个 item 执行 applies 这个 callback function。不过，它不会 transforming 这个 array 中的 values，而是 returns 一个 new array，其中每个 item 仅在 callback function 针对它 returns `true` _时_才会被 included。

假设我们有一个 function `isOdd`，它在一个 number 是 odd 时 returns `true`，否则 returns `false`。

这个 `filter` method expects `callback` return `true` 或 `false`。如果它 returns `true`，这个 value 就会被 included 在 output 中。否则，它就不会被 included。请看上一个例子中的 array `[1, 2, 3, 4, 5]`。如果我们想从这个 array 中 remove 所有 even numbers，就可以这样使用 `.filter()`：

```javascript
function isOdd(num) {
  return num % 2 !== 0;
}
const arr = [1, 2, 3, 4, 5];
const oddNums = arr.filter(isOdd);
console.log(oddNums); // Outputs [1, 3, 5];
console.log(arr); // Outputs [1, 2, 3, 4, 5], original array is not affected
```

*   `filter` 会 iterate through `arr`，并逐一 pass **每个 value** 给这个 `isOdd` callback function。
*   当这个 value 是 odd 时，`isOdd` 会 return `true`，这意味着这个 value 会被 included 在 output 中。
*   如果它是一个 even number，`isOdd` 就会 return `false`，并且不会在最终的 output 中 include 它。

#### [reduce method](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#the-reduce-method)

最后，假设我们想这样将 `arr` 中的所有 numbers 一起 multiply：`1 * 2 * 3 * 4 * 5`。首先，我们需要 declare 一个 variable `total`，并 initialize 它为 1。然后，我们会使用一个 `for` loop 来 iterate through 这个 array，并 multiply 这个 `total` by 当前的 number。

不过，我们其实不必做所有这些事情；我们有 `reduce` method 来帮我们完成。和 `.map()`、`.filter()` 一样，它也 expects 一个 callback function。不过，这个 array method 有两个主要区别：

*   这个 callback function takes 两个 arguments，而非一个。第一个 argument 是 `accumulator`，也就是 result _在 loop 中那个时刻_的 current value。第一次经过时，这个 value 要么会被 set 为 `initialValue`（在下一个要点中说明），要么在没有提供 `initialValue` 时成为 array 中的第一个 element。callback 的第二个 argument 是 `current` value，也就是当前正在被 iterated on 的 item。
*   `reduce` 本身还 takes in 一个 `initialValue`，作为 optional 的第二个 argument（在 callback 之后），这在我们不想让 initial value 是 array 中的第一个 element 时很有帮助。例如，如果我们想 sum 一个 array 中的所有 numbers，可以在不提供 `initialValue` 的情况下 call reduce；但如果我们想 sum 一个 array 中的所有 numbers 并 add 10，就可以使用 10 作为 `initialValue`。

```javascript
const arr = [1, 2, 3, 4, 5];
const productOfAllNums = arr.reduce((total, currentItem) => {
  return total * currentItem;
}, 1);
console.log(productOfAllNums); // Outputs 120;
console.log(arr); // Outputs [1, 2, 3, 4, 5]
```

在上面的 function 中，我们：

*   Pass in 一个 callback function，也就是 `(total, currentItem) => total * currentItem`。
*   在第二个 argument 中 Initialize `total` to `1`。

因此，`.reduce()` 会 go through `arr` 中的每个 element，并对它 apply 这个 `callback` function。它会 updates `total`，而不会实际 changing 这个 array 本身。完成后，它会 returns `total`。

#### [Summary](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#summary)

你已经了解了三个强大的 array methods，分别是 `map`、`filter` 和 `reduce`。它们可以让我们 write 可能更 readable 的 code，进而可能更不 prone to bugs。

为了对这些 array methods 做个简要 recap，看看这张图片，它应该能用三明治来直观地解释它们：

[![example of filter, map and reduce methods being used to visually represent making a sandwich](../raw/media/aca4d36c0e390cda396ced3d38bcbed9f4024cb02020848e373c5b4f3942623f.jpg)](https://cdn.statically.io/gh/TheOdinProject/curriculum/335ab97a10d66d0f07e81d01fc6b1c63d31dc5ae/foundations/javascript_basics/loops_and_arrays/imgs/00.jpg)

在进入下一个 section 之前，看看我们如何 using 这三个 methods 来 rewrite 这个 `sumOfTripledEvens(array)` function：

```javascript
function sumOfTripledEvens(array) {
  return array
    .filter((num) => num % 2 === 0) // filter the array to only contain even numbers
    .map((num) => num * 3) // multiply each number in the array by 3
    .reduce((acc, curr) => acc + curr); // calculate the sum of all numbers in the array
}
```

### [Test-driven development](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#test-driven-development)

Test-driven development (TDD) 是你在 dev 圈里经常听到的一个说法。它指的是这样一种做法：在你实际 write 这些 code 之前，先 writing automated tests，来 describe 你的 code 应该如何 work。例如，如果你想 write 一个 adds 两个 numbers 的 function，你会先 write 一个 test，这个 test uses 这个 function 并 supplies 这个 expected output。在你 write 你的 code 之前，这个 test 会 fail；当这个 test passes 时，你应该就能知道你的 code works correctly。

在很多方面，TDD 比在没有 tests 的情况下 writing code 要 productive 得多。如果我们没有上面那个 adding function 的 test，我们就得自己反复 run 这些 code，plugging in different numbers，直到确信它在 working… 对一个 basic `add(2, 2)` 来说，这没什么大不了的，但想象一下，面对更 complicated 的 functions 时也得这样做，比如 checking 某人是否赢了一局 tic tac toe：(`game_win(["o", null,"x",null,"x",null,"x", "o", "o"])`)。如果你没有 do TDD，那你可能真的得自己跟自己玩好几局，才能 test 这个 function 是否在 working correctly！

我们会在之后的 course 中教你实际 writing 这些 tests 的技巧。目前，你会继续做之前的 JavaScript exercises。

### [Assignment](https://www.theodinproject.com/lessons/foundations-loops-and-arrays#assignment)

1.  前往这个 [array methods exercises](https://javascript.info/array-methods#tasks)，它位于 JavaScript.info 的 array methods article 末尾，并且只做以下 exercises：
    *   `Translate border-left-width to borderLeftWidth`
    *   `Filter range`
    *   `Filter range "in place"`
    *   `Sort in decreasing order`
    *   `Copy and sort array`
    *   `Shuffle an array`
    *   `Filter unique array members`
2.  前往这个 [JavaScript exercises repository’s `foundations/loops_and_arrays` directory](https://github.com/TheOdinProject/javascript-exercises/tree/main/foundations/loops_and_arrays). 在按顺序 completing 以下 exercises 之前，先 Review 每个 README file (可能已经有一阵子没看了，所以花点时间回顾一下这个 [repo 本身的 README](https://github.com/TheOdinProject/javascript-exercises#how-to-use-these-exercises "JavaScript exercises repo README")，以了解通用 instructions):
    
    *   `01_repeatString`
    *   `02_reverseString`
    *   `03_removeFromArray`
    *   `04_sumAll`
    *   `05_leapYears`
    *   `06_tempConversion`
    
    Note: 这些 exercises 的 Solutions 可以在每个 exercise 的 `solution` folder 中找到。
