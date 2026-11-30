# API 是什么？

APIs 会 take inputs，并给你 predictable outputs。

## 简而言之

Application Programming Interfaces（[APIs](https://technically.dev/universe/api)）就像免下车服务窗口，只不过是在 code 中：它们会 **take inputs，并给你 predictable outputs**。

-   从根本上说，一个 API 就是一**堆 code**，它 takes 一个 **input**，并给你一个 **output**
-   大多数 **modern applications**（比如 Excel）都是一组 **APIs working together**
-   有时，公司会让其 APIs 的一部分 **publicly available**，比如 [Twitter](https://developer.twitter.com/en/docs) 或 [Google Maps](https://developers.google.com/maps/documentation)
-   APIs 是 software 中**比较令人困惑的 concepts**之一，因为它们可以指很多不同的东西

APIs 为大多数 modern software development 提供 power，也是能够有见地地谈论 code 的关键部分。所以，读读这篇文章吧！

## API 是什么（从 theoretically 来说）？

如果你想理解 APIs，就需要做一个重要的 separation：一方面是 API 的 **technical definition**，另一方面是人们实际上如何**在交谈中**使用这个 concept。两者_非常_不同，这就是这些东西会如此令人困惑的原因。我们先来看看 technical definition。

![api black box](<media/528d1fb1bd3c395ecd1e3b96bc0908f3bffbfee2-1476x942.jpg>)

一个 API 是一组 logic，它 takes 一个 specific input，并给你一个 specific output。举几个 examples：

-   如果你给 **Google Maps API** 一个 address 作为 _input_，它就会把那个 address 的 lat / long coordinates 返回给你，作为 _output_
-   如果你给 [**Javascript Array.Sort API**](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort) 一组 numbers 作为 _input_，它就会 sorts 那些 numbers，作为 _output_
-   如果你给 **Lyft Driver API** 一个 start and finish address 作为 _input_，它就会 finds 最佳 driver，作为 _output_（我是猜的）

当 engineers 为完成特定事情而 build code 的 modules 时，他们会明确 define 那些 modules 会 take 哪些 inputs，以及会 produce 哪些 outputs：这其实就是 API 的全部含义。当你给一个 API 一组 inputs，以获得你想要的 outputs 时，这就叫作 **calling the API**。就像给奶奶打电话一样。

### Inputs（输入）

一个 API 通常会_准确地_告诉你它 takes 哪种 input。如果你试着把自己的名字作为 input 放进 Google Maps API，效果就不会很好；它是为完成一个非常 specific task（translate address to coordinates）而 designed 的，_因此_它只会 works with 非常 specific types of data。有些 APIs 会在 inputs 上讲究得_特别_细，可能会要求你以一种 specific 方式来 format 那个 address。

### Outputs（输出）

和 inputs 一样，APIs 给你的也是非常 specific outputs。假设你给 Google Maps API 正确的 input（一个 address），它就会_始终_以 exact same format 把 coordinates 返回给你。此外，还有非常 specific error handling：如果 API 无法为你放进去的 address 执行 find coordinates，它会准确地告诉你原因。

以上就是全部 _technical、theoretical_ 的内容。

#### ⛓️ 相关 Concepts

任何关于 APIs 的讨论，都很难与实际上_如何_ call 那些 APIs 分开：我们会在其他文章中介绍 **APIs 的 architecture**（REST、gRPC、HTTP requests）。

## 你最喜欢的 apps 只是 APIs 的 collections

关于 modern software，理解之后最能让你感到自己掌握了主动权的一点是：你最喜欢的 apps _只是一堆 APIs_，上面再加上一张漂亮的脸，叫作 **[frontend](https://technically.dev/universe/frontend)**。你使用的大多数 apps 都是基于[这个 frontend / backend paradigm](https://technically.dev/posts/the-details-frontends-and-backends) 来 built 的。

### 这个 backend

公司首先会为 users 将要在其 app 中完成的所有重要事情 building APIs。以 Gmail 为例，Google 最初建立了用来 receive、show、send 和 forward emails 的 APIs；但这些都是通过 code 来 called 的。这些 APIs，以及关于它们何时、如何被 used 的 logic，就是 application 的 [backend](https://technically.dev/universe/backend)。这就像汽车引擎盖下面正在发生的事情。如果你听说过 _backend engineer_，那就是主要在这些 internals 上工作的 developer。

### 这个 frontend

所有这些 backend APIs 都只能通过 code 来 usable，而你在 iPhone 上 check email 时，其实并不想处理这些东西。这就是公司为其 apps build _[frontends](https://technically.dev/universe/frontend)_ 的原因：graphical user interfaces 让 apps 既漂亮又 usable，而不必 write code。在 Gmail 中，这是这样运作的：

-   你的 inbox 会 shows 一行行 emails 和 subject lines：frontend 正在 taking 那些 backend email data，并把它 formatting 得美观整齐
-   你可以 click 那个 star icon 来 flag 一封 email：在 backend 上，这就是在 triggering 一个“mark email as flagged” API

frontend 上的大多数 interactions 都会被 _translated_ 为 backend 上的一个 API call，这就是 application software 的入门知识。当我开始理解这个 model 后，就更容易理解 developers 在交谈中实际上如何_使用_“API”了。

![app frontend backend](<media/4a22717dff2c5ad907e45ca9bc709087510f0bde-1668x1405.jpg>)

## API 是什么（从 practically 来说）？

在实践中，我发现人们会在三种不同 contexts 中使用“API”，而它们的意思各不相同。不过，从理论上说，它们都是一样的，都 fit 我们刚才梳理的 definition。_它们都一样，但又不同。_

### 1) Internal company APIs（公司内部 API）

公司在 build 自己的 applications 时，会把它们 design 为一组 interacting APIs。最容易理解的 example 是 Lyft（或者 Uber，如果你是个坏人的话。开个玩笑，别紧张）。你可能想在 Lyft app 中做几件事，而它们都会在幕后 trigger 不同的 APIs。

![lyft internal api endpoints](<media/87bfaaf1c29058638d26fef2dde4f38ee33f0038-1390x823.png>)

这个 pattern 几乎适用于你使用的任何 app：你在 app 中采取的 actions 会 trigger internal company APIs，由它们真正完成工作，让你的 request 得到 fulfilled。Internal company APIs 也是 _layered_ 的：尽管可能有一个涵盖范围较广的“book a ride” API，但在_那个_引擎盖下面，还有一堆更小的 APIs 来完成这件事：find a driver、book the driver、verify credit card、communicate with users，等等。

### 2) Public APIs（公开 API）

那些 Lyft APIs 都不是 publicly available 的：它们只是 Lyft 在 backend 上实际向你提供 service 的方式。不过，有时公司会让其一部分 APIs available，并告诉你如何使用它们。一个很好的 example 就是 [Twitter API](https://developer.twitter.com/en/docs/basics/getting-started)。

通常，你会使用 Twitter app，而它会向 internal Twitter APIs 发起一系列 [API calls](https://technically.dev/universe/api-calls)，比如 show feed、send reply 和 search（这就是我们刚才谈到的：frontend 和 backend）。但你也可以自己用 code，在 Twitter app _之外_ call 那些 APIs。例如，有一个 [get user timeline API](https://developer.twitter.com/en/docs/tweets/timelines/api-reference/get-statuses-user_timeline)，你可以用它查看某个 user 的 timeline（他们的 tweets）——那个 API 会以 JSON 来 returns 那些 tweets，JSON 是一种特殊的 text format。

如果你现在心想，_这到底关谁什么事_，原因在于这类 [public APIs](https://technically.dev/universe/public-api) 让人们能够在 Twitter 之上 build apps。其中有些东西非常 basic，比如[我做的这个学校项目](https://gage-justin.shinyapps.io/master_app/)，它 gets 关于 NYU 的 tweets，并 analyzes 它们的 sentiment；但也有一些相当 advanced 的东西，比如 [Flock](https://medium.com/aaronn/flock-twitter-insights-e2d2e983b01)，它能让你 search 你的 followers。

### 3) Code interfaces（代码接口）

我们刚才看过的前两种 APIs 是 _functional_ 的——它们通常会完成一些实用且容易理解的事情，例如给你 coordinates 或 booking a ride。但 developers 也用“API”来指代 _lower level_ 得多的 inputs 和 outputs，例如 code 中的 functions。_（这是我花了最长时间才理解的一种 API）_

一个很好的例子是 ****[Javascript](https://technically.dev/universe/javascript)** 的 array.sort() method**。它是一个 API，会 takes 一个由 numbers 或 letters 组成的 list 作为 input，然后 sorts 它们，并将它们作为 output 返回给你。还有其他与 arrays 相关的 APIs，例如用于 adding (array.push) 和 removing (array.pop) 内容、filtering (array.filter)，以及 getting 一个 array 的 size (array.length) 的 APIs。你在用 Javascript 编写时会用到这些。

![api types](<media/36da8e72e4f56833b29898de6e631c3c739cf6e6-1505x969.jpg>)

#### 🚨 困惑提醒

当人们谈起 APIs 时，他们究竟在说什么并不总是清楚，尤其是因为 developers 会用这个词指代_大量_不同的东西。如果你感到困惑，直接问就好！答案很可能会属于这三个 categories 中的某一个。

## 延伸阅读

-   Over the past 5 years or so, the idea of building your application _purely_ as a series of interacting APIs has gotten much more popular, and [it’s called microservices](https://martinfowler.com/articles/microservices.html)
-   There are a bunch of different ways to work with public APIs in practice, and some even work [through your browser](https://stackoverflow.com/questions/29105007/how-to-make-basic-rest-api-calls-using-a-browser)
-   How engineers decide which APIs to build, how they should interact, and when they get called is exactly what [software architecture](https://en.wikipedia.org/wiki/Software_architect) is