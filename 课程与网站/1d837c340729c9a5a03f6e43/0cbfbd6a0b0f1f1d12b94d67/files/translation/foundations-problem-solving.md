# Problem Solving

[原课页](https://www.theodinproject.com/lessons/foundations-problem-solving)

### [Introduction](https://www.theodinproject.com/lessons/foundations-problem-solving#introduction)

在开始深入了解一些很棒的 JavaScript 之前，我们需要先谈谈 _problem solving_：这是 developer 需要的最重要的 skill。

Problem solving 是 software developers 所做的核心事情。他们 use 的 programming languages 和 tools 相较于这项基本 skill 都是次要的。

在他的书 _“Think Like a Programmer”_ 中，V. Anton Spraul 这样 defines programming 中的 problem solving：

> Problem solving 就是 writing 一个 original program，它 performs 某个 set of tasks，并 meets 所有 stated constraints。

这个 set of tasks 的范围可以从 solving small coding exercises，一直到 building 像 Facebook 这样的 social network site 或像 Google 这样的 search engine。每个 problem 都有它自己的 set of constraints，例如，high performance 和 scalability 对 coding exercise 来说可能不太重要，但对于像 Google 这样每天需要 service 数十亿次 search queries 的 apps 来说，它们至关重要。

新手 programmers 往往觉得 problem solving 是最难培养的 skill。初出茅庐的 programmers 在学习 syntax 和 programming concepts 时一路顺利的情况并不少见，然而，当他们尝试独自 code 一些东西时，却发现自己呆呆地盯着 text editor，不知道从哪里开始。

提高你的 problem solving ability 的最佳方法，就是通过 making 大量 programs 来积累经验。你练习得越多，就越能为 solve real world problems 做好准备。

在本课中，我们将逐一介绍一些可用来帮助 problem solving process 的 techniques。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-problem-solving#lesson-overview)

本节概述了你将在本课中学习的主题。

*   Explain 这个 problem solving process 中的三个 steps。
*   Explain pseudocode 是什么，并能够 use 它来 solve problems。
*   能够 break 一个 problem down into subproblems。

### [Understand 这个 problem](https://www.theodinproject.com/lessons/foundations-problem-solving#understand-the-problem)

solving 一个 problem 的第一个 step，是 understanding exactly 这个 problem 是什么。如果你没有 understand 这个 problem，你就不会知道自己何时已经 successfully solved 它，还可能在某个 wrong solution 上浪费很多时间。

为了 gain 对这个 problem 的 clarity 和 understanding，请在纸上 write 它 down，用 plain English reword 它，直到你能理解它的意思，并在有帮助时 draw diagrams。当你能够用 plain English 向别人 explain 这个 problem 时，你就 understand 它了。

### [Plan](https://www.theodinproject.com/lessons/foundations-problem-solving#plan)

既然你已经知道自己打算 solve 什么，就先别急着 coding。现在该先 plan out 你将如何 solve 它了。

在这个 process 的这一阶段，你应该回答的一些问题：

*   你的 program 有 user interface 吗？它会是什么样子？这个 interface 会有哪些 functionality？在纸上 Sketch 出它的样子。
*   你的 program 会有哪些 inputs？是 user enter data，还是你会从别处 get input？
*   desired output 是什么？
*   Given 你的 inputs，要 return desired output，需要哪些 steps？

上一个问题就是你需要 write out 一个 algorithm 来 solve 这个 problem 的地方。你可以把 algorithm 想象成用于 solving 某个 problem 的一份食谱。它用 pseudocode defines 为 solve 一个 problem 而需要由 computer taken 的 steps。

### [Pseudocode](https://www.theodinproject.com/lessons/foundations-problem-solving#pseudocode)

Pseudocode 就是用 natural language 而非 code 来 writing out 你的 program 的 logic。它帮助你放慢节奏，仔细思考你的 program 为 solve 这个 problem 而必须经历的 steps。

下面是一个 example，展示一个 prints 所有 numbers up to 某个 inputted number 的 program，其 pseudocode 可能是什么样：

```text
When the user inputs a number
Initialize a counter variable and set its value to zero
While counter is smaller than user inputted number increment the counter by one
Print the value of the counter variable
```

这是一个 basic program，用来展示 pseudocode 的样子。在 assignments 中还会有更多 pseudocode 的 examples。

### [Divide and conquer](https://www.theodinproject.com/lessons/foundations-problem-solving#divide-and-conquer)

通过你的 planning，你应该已经 identified 你正在 solving 的 big problem 中的一些 subproblems。我们在上一节 wrote out 的 algorithm 中，每个 steps 都是 subproblems。选出 smallest 或 simplest 的那个，然后从那里开始 coding。

要记住，你可能一开始并不知道自己可能需要的所有 steps，因此你的 algorithm 可能是 incomplete——这没关系。开始着手并 solving 你在 planning stage 已经 identified 的某个 subproblems，往往就能发现下一个可以处理的 subproblem。或者，如果你已经知道下一个 subproblem，那么在第一个 subproblem solved 之后，它通常就会 simpler。

许多初学者试图一次就 solve 整个 big problem。**不要这样做**。如果这个 problem sufficiently complex，你就会把自己绕进去，让事情变得难办得多。Decomposing problems into smaller 且 easier to solve 的 subproblems 是一种好得多的方法。Decomposition 是处理 complexity 的主要方式，让 problems 变得 easier 且更 approachable，便于 solve 和 understand。

简而言之，break 这个 big problem down，并 solve 其中每一个 smaller problems，直到你已经 solved 这个 big problem。

### [Solving Fizz Buzz](https://www.theodinproject.com/lessons/foundations-problem-solving#solving-fizz-buzz)

为了演示这个 workflow 的实际应用，我们来 solve [Fizz Buzz](https://en.wikipedia.org/wiki/Fizz_buzz)

#### [Understanding 这个 problem](https://www.theodinproject.com/lessons/foundations-problem-solving#understanding-the-problem)

> Write 一个 program，它能 takes 某个 user 的 input，并 prints 从 one 到这个 user entered 的 number 为止的 numbers。不过，对于 multiples of three，要 print `Fizz` 而不是这个 number；对于 multiples of five，要 print `Buzz`。对于属于 multiples of both three and five 的 numbers，要 print `FizzBuzz`。

这就是我们将要 solving 的整体 problem。不过，我们总可以通过换一种说法来让它更清楚。

Write 一个 program，它 allows 这个 user enter 一个 number，并 print 从 one 到这个 user entered 的 number 之间的每个 number，但对于满足 divide by 3 without a remainder 的 numbers，要改为 print `Fizz`。对于满足 divide by 5 without a remainder 的 numbers，要 print `Buzz`；最后，对于满足 divide by both 3 and 5 without a remainder 的 numbers，要 print `FizzBuzz`。

#### [Planning](https://www.theodinproject.com/lessons/foundations-problem-solving#planning)

你的 program 有 interface 吗？它会是什么样子？ 我们的 FizzBuzz solution 将是一个 browser console program，所以我们不需要 interface。唯一的 user interaction 将是让 users enter 一个 number。

你的 program 会有哪些 inputs？user 会 enter data，还是你会从其他地方 get input？ user 会通过一个 prompt (popup box) enter 一个 number。

desired output 是什么？ desired output 是一个 numbers 的 list，从 1 到 user entered 的那个 number。但是，每个 divisible by 3 的 number 都会 output `Fizz`，每个 divisible by 5 的 number 都会 output `Buzz`，而每个 divisible by both 3 and 5 的 number 都会 output `FizzBuzz`。

#### [Writing 这个 pseudocode](https://www.theodinproject.com/lessons/foundations-problem-solving#writing-the-pseudocode)

要 return 这个 desired output，需要哪些 steps？ 以下是针对这个 problem、用 pseudocode 写出的一个 algorithm：

```text
When a user inputs a number
Loop from 1 to the entered number
If the current number is divisible by 3 then print "Fizz"
If the current number is divisible by 5 then print "Buzz"
If the current number is divisible by 3 and 5 then print "FizzBuzz"
Otherwise print the current number
```

#### [Dividing and conquering](https://www.theodinproject.com/lessons/foundations-problem-solving#dividing-and-conquering)

从我们 developed 的 algorithm 可以看出，我们能 solve 的第一个 subproblem 是从 user 那里 getting input。所以让我们从这里开始，并通过 printing 那个 entered number 来 verify 它是否 works。

在 JavaScript 中，我们会 use 这个“prompt” method。

```javascript
let answer = parseInt(prompt("Please enter the number you would like to FizzBuzz up to: "));
```

上面的 code 应该会 create 一个小 popup box，向 user 索要一个 number。我们 get back 的 input 会被 stored 在我们的 variable `answer` 中。

#### [Using 这个 parseInt function](https://www.theodinproject.com/lessons/foundations-problem-solving#using-the-parseint-function)

我们在一个 `parseInt` function 中 wrapped 这个 prompt call，从而使一个 number 从 user 的 input 中被 returned。

完成这一步后，让我们继续下一个 subproblem：“Loop from 1 to 这个 entered number”。在 JavaScript 中有很多方法可以做到这一点。一种常见的方法 - 你实际上也会在 Java、C++ 和 Ruby 等许多其他 languages 中看到 - 是使用 [for loop](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for)：

```javascript
let answer = parseInt(prompt("Please enter the number you would like to FizzBuzz up to: "));

for (let i = 1; i <= answer; i++) {
  console.log(i);
}
```

如果你之前没见过这个，觉得它看起来很奇怪，其实它很简单。我们 declare 一个 variable `i`，并 assign 它 1：这是我们的 loop 中 variable `i` 的 initial value。第二个 clause，`i <= answer`，是我们的 condition。我们希望 loop，直到 `i` greater than `answer`。第三个 clause，`i++`，告诉我们的 loop 在每次 iteration 中 increment `i` by 1。因此，如果 user inputs 10，这个 loop 就会向 console print numbers 1 - 10。

#### [Starting 这个 loop from 1](https://www.theodinproject.com/lessons/foundations-problem-solving#starting-the-loop-from-1)

大多数时候，programmers 会发现自己在 looping from 0。由于我们的 program 的需要，我们正在 starting from 1。

在它 working 后，让我们继续下一个 problem：如果当前的 number 是 divisible by 3，那么 print `Fizz`。

```javascript
let answer = parseInt(prompt("Please enter the number you would like to FizzBuzz up to: "));

for (let i = 1; i <= answer; i++) {
  if (i % 3 === 0) {
    console.log("Fizz");
  } else {
    console.log(i);
  }
}
```

我们在这里正 using 这个 modulus operator (`%`) 来 divide 当前的 number by three。如果你还记得之前的一课，modulus operator returns 一个 division 的 remainder。因此，如果这个 division 中有一个 0 的 remainder 被 returned，就意味着这个 `current` number 是 divisible by 3。

这次更改后，当你 run 这个 program 且 user inputs 10 时，这个 program 现在会 output 以下内容：

```bash
1
2
Fizz
4
5
Fizz
7
8
Fizz
10
```

这个 program 正在逐渐成形。最后几个 subproblems 应该很容易 solve，因为 basic structure 已经就位，而且它们只是我们已经设好的 condition 的不同 variations。让我们处理下一个：如果当前的 number 是 divisible by 5，那么 print `Buzz`。

```javascript
let answer = parseInt(prompt("Please enter the number you would like to FizzBuzz up to: "));

for (let i = 1; i <= answer; i++) {
  if (i % 3 === 0) {
    console.log("Fizz");
  } else if (i % 5 === 0) {
    console.log("Buzz");
  } else {
    console.log(i);
  }
}
```

当你现在 run 这个 program 时，如果 user inputs 10，你应该会看到这个 output：

```bash
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
```

我们还需要 solve 一个 subproblem，才能 complete 这个 program：如果当前的 number 是 divisible by 3 和 5 的，那么 print `FizzBuzz`。

```javascript
let answer = parseInt(prompt("Please enter the number you would like to FizzBuzz up to: "));

for (let i = 1; i <= answer; i++) {
  if (i % 3 === 0 && i % 5 === 0) {
    console.log("FizzBuzz");
  } else if (i % 3 === 0) {
    console.log("Fizz");
  } else if (i % 5 === 0) {
    console.log("Buzz");
  } else {
    console.log(i);
  }
}
```

我们不得不稍微 move 这些 conditionals around，才能让它正常 work。第一个 condition 现在 checks `i` 是否 divisible by 3 和 5，而不是 checking `i` 是否仅仅 divisible by 3。我们不得不这样做，因为如果保持原样，它就会 run 第一个 condition `if (i % 3 === 0)`，因此如果 `i` 是 divisible by 3 的，它就会 print `Fizz`，然后 move on 到 iteration 中的下一个 number，即使 `i` 也同样是 divisible by 5 的。

由于 condition `if (i % 3 === 0 && i % 5 === 0)` 排在最前面，我们会先 check `i` 是否同时 divisible by 3 和 5，然后再 moving on，在 `else if` conditions 中 check 它是否 divisible by 3 或 5 individually。

这个 program 现在已经 complete 了！如果你现在 run 它，那么当 user inputs 20 时，你应该会得到这个 output：

```bash
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
16
17
Fizz
19
Buzz
```

### [Assignment](https://www.theodinproject.com/lessons/foundations-problem-solving#assignment)

1.  阅读 Richard Reis 撰写的 [如何像 Programmer 一样 Think - Problem Solving 中的 Lessons](https://www.freecodecamp.org/news/how-to-think-like-a-programmer-lessons-in-problem-solving-d1d8bf1de7d2/)。
2.  观看 Coding Tech 制作的 [如何开始像 Programmer 一样 Thinking](https://www.youtube.com/watch?v=azcrPFhaY9k)。它长达一小时，但信息量很大，绝对值得你花时间观看。
3.  阅读这篇来自 Built In 的 [Pseudocode: 它是什么以及如何 Write 它](https://www.builtin.com/data-science/pseudocode) 文章。
