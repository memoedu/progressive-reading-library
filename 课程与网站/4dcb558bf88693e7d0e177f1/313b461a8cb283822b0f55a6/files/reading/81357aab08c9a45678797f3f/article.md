# React 是什么

最受欢迎的 build interactive web apps 的方式。

## 简要概述（TL;DR）

React 是一种 philosophy 和 framework，用于 building 使用 client side rendering 的 web applications。

-   Web apps 越来越多地使用 **client side rendering 而不是 server side**（这些词真吓人！）
-   Web developers 使用 React 来 build 像 Twitter 这样的 **dynamic web applications**
-   React 的 philosophy 强调 **components**，这样你就不必 rewrite code
-   React ecosystem 中**必须了解的 basics**：props、JSX、state 和 React Native

除非你一直与世隔绝，住在石头底下（考虑到旧金山的房租，这正在成为一种正经的住房选择），否则你大概已经听说过 React。它眼下正处于_许多_热门话题的中心，比如“frontend engineers 真的是 engineers 吗”（提示：是的，他们当然是），还有我个人最喜欢的：“我究竟能用多么 complicated 的方式来 build 这个 one page website。”那么，React 是什么，你又为什么应该关心它？

## Client side rendering 与 server side rendering 的对比

#### 🔮 前置知识（Dependencies）

要从这篇文章中获得最大收获，你需要理解 [web app 如何 works，以及 dynamic content 是什么样的](https://technically.substack.com/p/whats-a-web-app)。

希望你在空闲时读过一些 Technically 的文章，而且已经熟悉 client-server model。整个 web 就是这样 works 的：公司将自己的 websites 和 apps host 在精良而 powerful 的 servers 上，而你从那些 servers download files，在自己的 browser 中查看。当这些 files 是 _dynamic_ 时，它们的 content 会根据谁 logged in、正在发生什么、你正处于哪个 screen 等情况 changes。本节要讲的，就是这一切究竟是_如何_发生的。

当一个 app 或 website 需要向你 send dynamic content 时，它们可以在两个地方（惊喜！）_create_ 这些 content：在 server side，或者在 client side。server side 意味着它们在向你 send page _之前_就 populate 和 configure 这个 page；client side 意味着它们向你 send basic HTML，而 dynamic logic 则_在你的 browser 中_发生。

![client server rendering](<media/0e00a46abbdee19693cc5b4091551f78a9330a4c-1668x1548.jpg>)

实际而言，区别在于 backend logic 在哪里发生：全部在 server 上，或者主要在 browser 中，通过 calling server 上的 APIs 来完成。

**在 server side 做这些事情的好处**——在许多情况下，它会更 faster。这是因为 files 只需要走一趟——从 server 到你这里——而不必由你的 browser 中的 Javascript 在一段时间里 hitting server 上的 multiple APIs，才能 load 一个 page。

**在 client side 做这些事情的好处**——你不必每次 load 一个 page 时都 reload 相同的 HTML 和其他 boilerplate 内容；需要 change 的只是你正在 loading 的内容中的 dynamic parts。

过去，server side rendering 是 building web applications 的主流形式。但随着 Javascript 变得更好、web apps 变得更加 complicated，client side rendering 也越来越受欢迎，以至于如今，对于大多数从头 building 自己产品的 tech startups 来说，它基本上已经成了 default。React 就是这场潮流的代表。

_（如今，事情并非非黑即白：一类新的 applications 正在[**将 server side 和 client side rendering combining 为 hybrid models**](https://www.toptal.com/front-end/client-side-vs-server-side-pre-rendering)，以利用两者的好处。）_

## React 的 philosophy：components

React 是一种用于 building 这类 client side rendering apps 的 _framework_。Facebook 的几位 engineers 在将近 10 年前 built 了它——[它在 2011 年的 News Feed 中就已出现](https://en.wikipedia.org/wiki/React_\(web_framework\)#History)——后来它逐渐受到更多人的欢迎。framework 不过是一批帮助你 write 其他 code 的 code，因此，让我们来看看 React 究竟是怎么回事，以及它能帮助你做什么。

React 的核心 philosophy **完全围绕 components 展开**。看看你使用的那些受欢迎的 web apps——Twitter、Google Drive，甚至 Wikipedia——你会发现其中存在大量 _repetition_。你在 web app 中看到的每条 tweet 看起来都差不多；它是一个具有特定 width 和 color 的 box，里面有一些 text，并带有 border。当你 load 自己的 homepage 时，所有 Google Drive files 看起来也都十分相似。在 React 中，这些就是 components，它们被 built 出来，就是为了大量 repeat。

Google engineering team 不必为你的 Google Drive 中的每一个 file icon 都 writing 相同的 HTML，而可以 build 一个叫作 file 的 \_React Component \_。这个 file 有 basic HTML structure（box、border、shadow 等），但其余部分是 dynamic 的：如果它是 spreadsheet，就会 show green icon；如果它是 doc，就会 show blue icon。file 的 name 以及它上次 updated 的时间也是 dynamic 的（它们会随着 component 的不同而 changes）。

![react components tweet](<media/8c0e7db24df819637d341b47275378f1da67cce3-1408x1118.jpg>)

在你常见的 web app 中，可能有几个到几百个 components。这里需要理解的重要一点是，这是一种 _fundamental pattern shift_——人们过去 build 自己的 sites 的方式与此非常不同。React 之所以受欢迎，部分原因与这种 paradigm shift 有关，而不仅仅是它作为 framework 有多么有用。

## 面向 non-coders 的 React 101

让我们过一遍 React ecosystem 中的几个关键部分，让你更清楚 developers 在做什么。如果其中某些内容你第一次没弄明白，完全没关系；更重要的是理解背后更广泛的想法。

_Props（属性）_

每个 component 都是不 change 的东西（有时是 color、size 等）与会 change 的东西（text、images 等）的 combination。当你 write React components 时，你通过 _props_，向 component pass 那些会 change 的东西——也就是 dynamic elements。这个词可能是 properties 的简称。我也不知道。

_JSX（语法扩展）_

HTML 和 Javascript 是 separate languages，各自有不同的目标。但 React 的一项创新，是在某种程度上 combine 它们：[JSX](https://reactjs.org/docs/introducing-jsx.html) 是一种 React syntax extension，让你可以在 Javascript _之内_ write HTML，从而在同一个地方 define 你的 components 应该是什么样子。

_State（状态）_

有时，你的 React components 需要 remember 一些东西。如果你正在 building 一个小 timer，你会每隔一 second 就 add 并 display 一 second；因此，你需要 remember 当前到了哪一 second。React 有专门用于 storing 这类 data 的 [built in functionality](https://reactjs.org/docs/state-and-lifecycle.html)，甚至还有一套[用于 managing React state 的完整 framework](https://react-redux.js.org/)。

#### ☕️ Dev Culture（开发者文化）

React 或许很受欢迎，但它并不完美。在 developer 圈子里，它多少以难以上手而闻名，而且对于较简单的 projects 来说，有点“overkill”。

_React Native（原生应用开发框架）_

React 的主要“部分”是一个用于 building _web_ applications 的 Javascript framework。不过，React 也有一个 version，你可以用它来 write _native apps_——也就是在你的 laptop 或 mobile phone 上 run、而不是在 web 上 run 的 applications。[React Native](https://facebook.github.io/react-native/) 也由 Facebook 团队 built 和 maintained。

## 对话中的“React”

_“直接从我们的 component library 里取就行。”_

我们有一批已经 built、并在整个 app 中 use 的 components：不必从头 creating 什么，use 其中一个 component 就行。

_“如果你愿意，可以把它变成一个 component，不过我不确定它会有多 reusable。”_

只有当你打算在整个 site 中 reuse 它时，才值得把一堆 HTML 做成一个 component；如果只是一次性的东西，就不必费这个劲了。

_“我们把 mobile app moved 到了 React Native，因为我们的 developers 更熟悉它。”_

我们原本在用 Swift building 我们的 iOS app，但最后还是把它 moving 到了 React native，因为我们的 developers 已经熟悉 React.js。

## 文中涉及的 Terms 和 concepts

```
Client side rendering
```

```
Server side rendering
```

```
React
```

```
Components
```

```
Props
```

```
JSX
```

```
State
```

## 延伸阅读

-   React is the most popular client side rendering framework, but it’s not the only one; Google pioneered the idea with [Angular in 2010](https://en.wikipedia.org/wiki/AngularJS), and [Vue.js](https://vuejs.org/) is getting some traction too
-   [Redux](https://redux.js.org/) is a popular library for managing application state, and there’s a special React version called [React Redux](https://react-redux.js.org/)