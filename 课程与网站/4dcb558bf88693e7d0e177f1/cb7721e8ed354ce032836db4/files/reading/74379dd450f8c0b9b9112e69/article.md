# UIPath 是做什么的？

UIPath 帮助人们 automate rote manual tasks，比如 updating spreadsheets 和 creating documents。

## 简要概述（TL;DR）

UIPath 帮助人们 **automate rote, repetitive manual tasks**，比如 updating spreadsheets、creating documents 和 sending emails。

-   我们所做的工作往往是 **repetitive 和 manual** 的——几乎任何带有 _process_ 的事情都是如此，比如 forms、compliance 等。
-   automation 的 Traditional approaches 使用**来自 software 的 exposed APIs** 来 hack together scripts——但许多 apps 并没有可用的这些 [APIs](https://technically.dev/universe/api)
-   UIPath 确实会 **records 你所做的 work**（在这里 click，在那里 scroll），然后让你随时 automatically replay 它
-   你还可以 build basic **forms**、基于 conditions 的 **workflows**，以及 make **HTTP requests**——几乎什么都能做

UIPath _绝对_是 enterprise-first 的（看看他们的 [website](https://www.uipath.com/) 就知道了），而且这条路行得通——他们在 2021 年 4 月 [went public](https://www.marketwatch.com/story/uipath-stock-surges-in-trading-debut-pushing-value-past-35-billion-11619024351)。为了让你了解他们有多么 enterprise-focused：截至 2025 年 1 月，仅 317 家每年 paying $1 million+ 的 customers 就 generated 了其 total revenue 的 51% \[1\] 以下来自 UIPath 最近的 10-K filing：截至 2025 年 1 月 31 日，我们有 2,292 家 ARR 为 $100 thousand 或更多的 customers，以及 317 家 ARR 为 $1 million 或更多的 customers，在截至当日的期间内，它们分别 accounted for 我们 revenue 的约 87% 和 51%。。

## automation 通常如何 works

Automation 是流行语中最热门的一个，所以值得深入了解它究竟是什么意思，更重要的是，人们（developers？）通常如何让它成为现实。

Software（嗯，大多数 software）都是 [built on top of APIs](https://technically.dev/posts/whats-an-api) 的。它有一个漂亮的 user interface，里面有 buttons、fields 和 text，但每当你实际做些什么（load a page、submit a form、移动东西）时，很可能都会涉及一个 [server](https://technically.dev/universe/server)，而你的 app 正在通过 APIs 与它 interacting。

![app backend frontend](<media/31e18013d6aba448d28cf10aceaab5b7be93d6da-1456x1227.png>)

_（从原来的那篇[什么是 API 的文章](https://technically.dev/posts/whats-an-api)中偷来的）_

Companies 会围绕他们认为自己正在解决的问题，以及他们认为 users 想做的事情，来 design 自己的 user interfaces。当 Google designed Gmail 时，他们认为人们通常会想要 send emails、adjust 自己的 settings，以及 search 自己的 inbox——所以 Gmail app 就让你做这些事情。

但为 Gmail app 提供 _power_ 的 APIs 远比这 robust——developers 往往会非常 granularly design 它们，而且它们可能比 Gmail [UI](https://technically.dev/universe/ui) 所允许你借助它们完成的事情更 powerful。例如，Gmail UI 并不能真正让你进行 **mail merge**（向多个人 send 同一封 email，并 templatize content）——但 power Gmail 的 APIs 可以非常轻松地做到这一点。问题只在于，你只能通过 Gmail user interface 来 _interacting 与那些 APIs_。

理解了这一区别，automation 通常就只是 **interacting with APIs directly**。如果有一个 Gmail API 会向 intended recipient sends an email，你就可以 write 一个 simple Python [script](https://technically.dev/universe/script)，让它在 loop 中 hits 那个 API，直到 list 中的所有 email addresses 都有一封 email sent 给它们。关键只在于你得能够 write code（笑），因为 APIs 是 programmatic interfaces，因此它们需要 programming。

API-first automation 的 **problem** 在于，并不是每个 app 都会让你 access 你需要的 APIs！这可能表现为两种不同的情况：

1.  **这个 app 不让你 access 它的 APIs**——这种情况反而更常见，而且有许多合理的原因（例如，它们不够 secure）。 
2.  **这个 app 并不真正通过 APIs 来 work**——像 Excel 这样的 apps 会把大部分 application logic build 到 [frontend](https://technically.dev/universe/frontend) 本身之中，所以几乎没有，甚至完全没有什么 APIs 可言。

那么，如果你正在 Excel 中工作、在 Mac 上 moving files，或 filling out a document，你要如何 automate 这些事情呢？

#### 🔍 深入看看

虽然 companies 可能不会_正式地_ expose 自己的 APIs 供普遍使用，但你通常可以对它们 **reverse engineer**，并且[照样使用它们](https://medium.com/better-practices/reverse-engineering-an-api-403fae885303)。你不会很清楚它们会如何 behave，也没有 documentation 可读，但值得一提的是，有些 developers 依然会这样做。

## RPA 与“robot”这个 concept

automation 的另一条路线完全不使用 APIs——而是基本上会 **mimics exactly 你会做的事情**，在 app 或 [operating system](https://technically.dev/universe/operating-system) 内完成这些操作。如果你曾经 recorded 一个 Excel macro，听起来就会很熟悉；基本上有以下几个步骤：

1.  Open up 你的 recording app（比如 UIPath）
2.  进行 Click，选择“record”
3.  执行这个 manual task
4.  停止 recording
5.  随时对这个 task 进行“Play”

这有点像录制一段“操作教程”视频，不过是给你的 computer 看的——而且它与使用 APIs 很不一样，因为_任何人都可以这样做_。如今，这种方式最热门的 acronym 是 **Robotic Process Automation**，或 **RPA**。

[在 YouTube 观看视频](https://www.youtube.com/watch?v=uyj_OljPlcU)

_（正在 Recording 一个 Excel macro）_

如果你以前上过班（抱歉），你大概能想到一两件自己做过的事情，它们真的，_很可能_，早就应该被 automated 了——以及你可以如何用 robots 来完成。在我第一份 startup 工作中，我负责我们的**每月 **[metrics](https://technically.dev/universe/metric)** report**——我需要 run 一个 basic [SQL](https://technically.dev/universe/sql) [query](https://technically.dev/universe/query)，copy results，把它们 paste 到一个 Excel spreadsheet 中，update 一堆 column names，再把这个 sheet 通过 email 发给 leadership team 的几个人。这本来会是一个非常适合 RPA 的 candidate。可惜啊，那时我年轻又愚蠢——现在我只剩愚蠢了。

简而言之，这就是 UIPath 所做的大部分事情——它是一款 product（抱歉，是一个 _platform_），帮助 teams robotically automate 他们的 tasks。

## UIPath 的 product

UIPath 的 _main_ value proposition——也是他们的 core product——就是让你能够 record 你的 manual tasks，将它们 save 为一个 **process**，并在任何你想要的时候立即 replay 它们。这就是他们用来 recording tasks 的 app（[UIPath Studio](https://www.uipath.com/blog/introducing-uipath-studiox)）：

![value proposition uipath](<media/a96785892a368cbb2e82331a24d8f60d820c7b72-1018x604.gif>)

你可以在[这里阅读关于如何进行 recordings 的 basic tutorial](https://www.guru99.com/uipath-tutorial.html#:~:text=UiPath%20is%20a%20robotic%20process,automation%20process%20using%20multiple%20tools.)。除了 recording，你还可以通过 choosing 可用的 apps 和 options，并在某些 conditions 下将它们 _chaining them together_，来 build workflows visually。

但 UIPath 真正有意思的地方，在于你能够向 automations **加些别的玩意儿**（这就是专业术语）。其中比较重要的有以下几项：

### 1) Forms（表单）

你可以在 UIPath 中 create basic web forms，然后在一个 process 中 work with 这些 data。他们的网站上有一个[不错的例子](https://www.uipath.com/solutions/industry/banking-automation)，讲述 banks 如何使用它来 automate KYC (know your customer) processes——他们会让 customers fill out 一个 form，然后 automatically create templated documents，让 customers fill out 并 sign。

### 2) Business logic（业务逻辑）

UIPath 让你能够 [loop through lists of things](https://forum.uipath.com/t/uipath-loop-an-sequence/103827)、[根据 current date](https://docs.uipath.com/studio/docs/date-and-time-variables) 来 set conditions，以及 set processes 使其 [run on a schedule](https://docs.uipath.com/orchestrator/v2018.2/docs/about-schedules)。所以，一旦完成了 automation 的基础部分，你就能轻松 fine tune 具体细节。

### 3) Working with external data（处理外部数据）

你可以在 UIPath 中 read 和 write 来自 external sources 的 data：你可以[从 inbox 中 get emails](https://docs.uipath.com/activities/docs/office365-get-mail)、[从 database 中 read data](https://www.uipath.com/kb-articles/how-to-query-data-from-sql-database)，甚至 [make an HTTP request](https://docs.uipath.com/activities/docs/http-client)。当你将这些与 form 之类的东西 combine 时，你就能够在 data 之上 create UIs（诚然，是 rudimentary 的）——这使 UIPath 开始看起来越来越像一个 app builder。

#### 🚨 易混淆提醒

UIPath 让你能够以两种方式 build workflows——通过 recording 你的 actions，_以及_通过他们的 UI workflow builder 来 visually 完成。对于 logic、loops 和 working with data 这类更 custom 的工作，recording 就不太够用了。

如今，我认为可以说，UIPath 最终 combining 了 **automation 的两种 types**——既包括 working with data 和 APIs，也包括 RPA，以及老办法：recording 你正在做的事。而这基本上就是他们的营销说辞——automate 一切，无论以何种方式、出于什么原因。而且，和每一个 generic “builder” 一样，他们都面临一个核心问题：像我这样的人来到 website 后，会疑惑“我到底能拿它来_做_什么”——这就是他们花这么多时间来[深入介绍 use cases](https://www.uipath.com/solutions/industry) 的原因。

## UIPath 还是 AIPath？

UIPath 正在 AI 上下很大的赌注。上次更新时，他们的[整个 homepage](https://www.uipath.com/) 都在讲 AI：

![agentic hero fold on website](<media/648521345b8c82cb79360eeec9f24586c7eebd92-2048x928.png>)

有一个叫作“[Agentic AI Summit](https://www.uipath.com/events/agentic-ai-summit)”的活动，我猜这是他们关于 UIPath 和 AI 的会议。撇开这些铺天盖地的喧嚣，这里有两个重要的 products 值得关注。

第一个是 [AgentPath](https://www.uipath.com/agentpath)，这是 UIPath 对 AI agents 的实现。它是一个用于 building agents 的 graphical interface，这些 agents 可以替你做 clerical work，例如 processing invoices、researching a topic，或在 hiring process 中 matching HR codes。可以这样理解：UIPath 的 core product 让你能够 record 你平时做的事，然后 automate it exactly；agents 不过是它的一个 sophisticated 得多的 version，能够从其他 sources 中 pull in data，并 make semi-independent decisions。

第二个叫作“Agentic Orchestration”，对我来说，它更有意思。这个 product 帮助将 agents _integrate_ 到某些超大型 enterprises 已有的常规 automation workflows 中。例如，UIPath agents 如今可以兼容一种名为 [DMN](https://www.omg.org/dmn/) 的 industry standard “language”，供（技术宅）用于 modeling business decisions 和 rules。它还让你能够决定何时将事情 escalate 给 humans（例如，当一个 agent 难以作出 decision 时）。

另外，还有一些顶级尬活，感兴趣的人可以看看。

![cringe call to action](<media/8ab229cee57a610afa40ac5899ca818f3106b22d-1652x610.png>)

想更深入地了解 UIPath 的 financials 和 comps，可以看看 [John 的 newsletter](https://blog.publiccomps.com/ui-path-s-1-ipo-teardown/)。