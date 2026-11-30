# Javascript 是什么？

从不起眼的起点，到世界上最受欢迎的 programming language。

## 简而言之

[JavaScript](https://technically.dev/universe/javascript) 是世界上最受欢迎的 programming language。

-   Programming languages 是你实际 **write code** 的方式，而这些 code 能被 computer 理解
-   存在**数百种 languages**，每种都有自己的 style、philosophy 和 quirks
-   JavaScript 最初是一种用于向 **websites** adding animations 和 interactivity 的 language…
-   …但最终扩展到能够做**多得多得多的事情**

JavaScript 在 90 年代起步时，只是用来制作古怪的 websites，如今却已成为全球[最具主导地位的 programming language](https://survey.stackoverflow.co/2024/technology#most-popular-technologies)。那么，我们是如何走到这一步的？

## web pages 的 basics：[HTML](https://technically.dev/universe/html)、[CSS](https://technically.dev/universe/css) 和 JavaScript

JavaScript 早在 1995 年就被 created，作为一种向 web browsers add interactivity 的 language。如果你在 2008 年之前问一位 developer，它是_用来做什么的_，他们大概会给你这样一番说辞。

### JavaScript 的 basics

你在 browser 中 load 的每个 URL 都由 3 样东西组成：**HTML**、**CSS** 和 **JavaScript**。

**HTML** 关注的是 order、shapes 和 text——也就是 webpage 的 _structural_ elements。HTML 不能选择你的 button 是什么 color（这需要 CSS），也不能让它在有人 hovers over 它时 slowly fade out（这需要 CSS 或 JS）。它就像 web page 的建筑蓝图。它是起点：你先想清楚希望自己的 page 如何被 structured，然后再考虑它看起来如何，以及 users 如何与它 interact。

![](<media/17adec6b749f5b4ff0a8e8a99af8e33610d75993-2048x1280.png>)

我喜欢把 HTML、CSS 和 JavaScript 之间的 relationship 想成盖房子；对于我们当中喜欢动手建造的人来说，这样的比喻或许很合适。

-   HTML 是房子的 **structural** elements。地基、楼板、墙壁。所有最先建起来的东西。
-   CSS 是房子的 **aesthetic** elements。墙上的油漆、装饰线条、外墙板和屋顶瓦片的种类。所有加在 structural elements 之上的东西。
-   JavaScript 是房子的 **interactive** elements。能打开的门、管道、电气设施、可以升降的窗帘。所有你会使用的东西。

那么，你究竟会用 JavaScript 在 web page 上_做_些什么？一个经典的 example 是 **handling form data**。如果你曾在 website 上填写过 form，那么幕后很可能有一些 JavaScript 正在 taking 你填写的 information，并确保它被 sent 到某处的一个 [database](https://technically.dev/universe/database)。

![](<media/930d96fd0e2e5759a8fc1ff709ce252f6276c443-2048x1694.png>)

但你也可能用 JS 做些更有趣的事情，例如 [animations](https://animejs.com/)、building [interactive charts](https://d3js.org/)，甚至只是当有人 hovers over 一个 button 时 changing 它的 color 这样简单的事情。

### JavaScript 的 [frontend](https://technically.dev/universe/frontend) libraries

JavaScript 中曾经有（现在也仍然有）专门用于与 browser 协同工作的 **libraries**。它们让一些事情变得更容易，例如即时 change styling、在 screen 上 move elements，以及从 external sources load scripts 和 data。其中最受欢迎的一个是 [JQuery](https://jquery.com/)，如今它已不那么常见，但仍然活跃。

![](<media/132e178354af2e11ff273bed0ad82a994f81d00d-2048x1090.png>)

*（看风格就知道它是什么时候流行的。）*

又过了一段时间，我们迎来了 [React](https://technically.dev/universe/react)。它把 JavaScript 推到了 web dev 的最前沿，主张你应该用 JS build _整个_ webpage，而不只是其中的 interactivity。他们甚至为 JavaScript built 了一个新的 extension（[JSX](https://react.dev/learn/writing-markup-with-jsx)），让你可以在它_内部_ write HTML。

总之，到了 2000 年代中期，JavaScript 已经相当受欢迎。但你看到的这一切都被 restricted 在 **frontend**。JavaScript 根本无法在 [server](https://technically.dev/universe/server) 上 run——这种 language 并不是为此 built 的。Server code 属于 Java、C++ 这些更“严肃”的 languages 的地盘；如果你的思想更开放一些，也可以包括 Python。然而，JS 只能被局限在 browser 的 4 面围墙之内。

#### 🤔 当心混淆

_Java_ language 与 _JavaScript_ language 彼此没有 relation。这两种 languages 本身及其 mechanics 几乎没有相似之处，但（很不幸）名字听起来却颇为相似，这一奇特的事实让初入行的 engineers 困惑了几十年。

## 通过 V8 在 [backend](https://technically.dev/universe/backend) 上使用 JavaScript

2008 年，Google 随着崭新的 Chrome browser 一同 released 了 [V8 project](https://v8.dev/)，一切由此改变。V8 是为 Chrome 提供动力的 engine，而且（据我所知）它是当时最快的 JS engine。虽然它不是最早出现的 JS engine，但它是最好的，人们很快意识到，除了在 _browser_ 中 run JS，还可以用它做更多事情。

其中一些人 created 了 [Node.js](http://node.js/)，你可能听说过它，如今你最喜欢的许许多多 websites 都由它提供动力。Node 采用 V8 engine，并在 _browser 之外_[使用它](https://nodejs.org/en/learn/getting-started/the-v8-javascript-engine)来 run 和 interpret JavaScript。它在 V8 released 一年后的 2009 年问世，当时这可是[一件大事](https://web.archive.org/web/20131114212619/https://www.ibm.com/developerworks/community/blogs/gcuomo/entry/javascript_everywhere_and_the_three_amigos?lang=en)。如今，从 frontend 到 backend 上的 server code，你的整个 app 都可以用 Javascript 来写。

你可能想知道，_engine_ 究竟是什么。最容易理解的方式，是把你（一位 developer）和你的 computer（或 server）想成**说着不同语言**的双方。你说西班牙语，而你的 computer 说英语。你们两个要怎么沟通呢？

很简单。你用_你_熟悉的语言，也就是西班牙语，写下你想让 computer 做的事情。然后，computer 有一本语言词典，把这些西班牙语文字的意思翻译成它的母语。

这正是 JavaScript engine 所做的事情。你使用 JS 这样的 higher level programming languages 来表达，但你的 computer 只会说 lower level、几乎没人看得懂的 machine code。V8 这样的 Engines 会将你的 code _translate_ 成 machine 能够理解的东西，然后指挥 machine 实际 run 这些 code。

### TypeScript（类型脚本）

到处都能用 JavaScript，实在很棒，但 JS language 并非没有 tradeoffs。和 Python 一样，JS 是一种 **interpreted language**，这意味着它与 machine 之间需要额外一层来进行 translation。Interpreted languages 通常更容易 write（它们看起来几乎像英语），而且不要求 developers 考虑 lower level 的事情，比如 code 正在 using 多少 memory。

但 tradeoff 是，interpreted languages 通常比 C++ 这样的 compiled languages 更 _slower_，而且更容易出现与 data moving around 有关的 bugs。过去，在 time 和 cost 至关重要的 server 上，developers 都用这些 compiled、lower level languages 来 wrote。如今 JavaScript 随处可见，codebases 变得 messy，apps 也变得越来越 slower。

[TypeScript](https://www.typescriptlang.org/) 于 2012 年 released，试图应对其中一些问题。它本质上以 JavaScript 为基础，再加上一些 compiled languages 所具有的、使它们 faster 且更 secure 的 features。它增加了一种能力，让你可以 specify 你期望 code 中的 variable 或 function 是什么 type 的 data：

```
// creating the concept of a user, with a name that's a word and a cell that's a number
```

```
interface User { 
```

```
  name: string; cell: number;
```

```
}
```

```
// writing a function that only accepts a User, and no other kind of objects
```

```
function callUser(user: User) {
```

```
  // ...
```

```
}
```

Using TypeScript 有助于 developers 避免一些 common bugs 和 performance issues；当你的 language 太容易被快速 write 时，就会出现这些问题。而自 2012 年以来，它已经变得[极其流行](https://visualstudiomagazine.com/Articles/2023/02/02/jetbrains-survey.aspx)（[可以说](https://www.reddit.com/r/typescript/comments/17polyv/typescript_is_now_the_second_most_popular/)与 JS 本身一样流行）。

如今，你可以（而且许多人确实如此）用 JavaScript 来 build _整个 apps_，从 users 看到的 frontend，到为其提供动力的 backend 和 data。虽然最近你较少听到它，但曾有一段时间，人们一直在谈论 [JAMStack](https://technically.dev/universe/jamstack)——这是一种用 JavaScript 来 building full web apps 的 philosophy，尽可能将 complexity 进行 offload，交给 Stripe 这样替你处理相关事务的 services。