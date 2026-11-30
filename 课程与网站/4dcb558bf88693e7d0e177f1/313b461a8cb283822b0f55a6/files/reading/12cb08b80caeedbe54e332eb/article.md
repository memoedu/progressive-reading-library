# 什么是 documentation？

像 Stripe 这样的公司如何通过 writing 更好的 product docs 取胜，以及像 GitBook 这样的 platforms 能在哪些方面提供帮助。

## 简要概述（TL;DR）

Documentation explains 如何 use 你的 product，以及它能（和不能）do 的所有事情。

-   Documentation 就像**你的 product 的 manual**，explaining 如何 do 你需要 do 的任何事情
-   为 developers 而 built 的 Products 往往比一般产品 **less visual**，也 **more complex**；users 期望有 high quality documentation
-   实际 writing 和 maintaining docs 往往让 engineering teams **头疼**
-   像 [GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 这样的 Products 通过精致的 **publishing experience** 帮助减轻这种头疼

Documentation 如今不再只是面向 developers，也不再只是 product 的事。随着 products 变得越来越 complex，各类 teams 都在 building 出色的 documentation programs，展示他们 built 的成果。

## 我们为什么首先需要 documentation

有一句据说出自史蒂夫·乔布斯的老话 _\[1\]_ 还是孙子说的？我记不清了，大意是：

> _“如果 product 需要 manual，那 design 就已经 failed 了。”_

其意思是，你的 product 应该是 intuitive 的；如果你需要 explain 如何 use 它，你就已经输了。

我并不是 product design expert，但我可以肯定地告诉你，世界上几乎每一种 software product 都没有听从这条建议。Products _从未_像今天这样 feature rich 和 complicated……因此，我们需要一点指引来 navigate 它们。想想 Gmail 中有多少 settings，Excel 中有多少 functions，Discord 中又有多少 keyboard shortcuts。显然，这些都需要在_某个地方_写下来。

而这一点在 developer tools 和 [infrastructure](https://technically.dev/universe/infrastructure) 上体现得最为明显。因为大多数为 developers 而 built 的 products **并不是 visual 的**——它们使用 code editors 和 [Terminal](https://technically.dev/universe/terminal)。它们是 APIs 和 SDKs、libraries 和 [frameworks](https://technically.dev/universe/framework)。你怎么知道自己可以向哪些 [API](https://technically.dev/universe/api) endpoints 发起 make requests 呢？你的 request 需要 include 哪些 data？你又可以期望哪些 data 被 returned？当你收到某个 specific error code 时，它意味着什么？

答案就是 documentation，几乎每一种 developer-focused product 都有它。Documentation 会 walks through 你的 product 的所有 functionality，以及如何 use 它。它 covers 哪些 API endpoints 是 available 的，以及如何与它们 talk。它会给你一些 examples，与那些你可能想 accomplish 的 common tasks 相 match。它甚至可能 walk through 这个 product 背后的 _conceptual_ logic（稍后会详细讨论）。总而言之，它为你提供了所需的 manual，帮助你 navigate 一个几乎没有或完全没有 visual counterpart 的 product。

![WorkOS API reference page showing Organization details with example code snippet and schema.](<media/d397e5657a26041e1eb201ca06ce1cb71e66bfd6-2048x1073.png>)

*WorkOS API 文档逐个介绍端点及其使用方法。*

而且，需要 docs 的并不只是“non visual”的 products。回想一下 2000s，想象自己被困在某个笨拙的 Microsoft program 里，拼命想 discern 两个 different dropdowns，而它们看起来似乎在做同一件事。当 products 达到某种 complexity 水平时，就需要 manual——无论它们是 visual 还是其他形式。

过去，documentation 只是“你不得不做的事情”，是一种不得已的麻烦。但随着时间推移——developer tools 和 infrastructure market [变得更加拥挤](https://www.readamplified.com/there-are-a-lot-of-developer-tools-out-there)——docs 已成为 **differentiate your product** 的机会。得益于 Stripe 这样的先行者，我们开始看到，写得极好、美观且 interactive 的 docs 不仅仅是 manual；它们还是出色的 _marketing_。实际上，许多 developers 在 evaluating 你的 product 时会直奔 docs，完全绕过那个你花了 $100K 请某家机构 design 的惊艳 marketing site。

![Stripe API docs showing authentication, connected accounts, and error codes with code examples.](<media/764ec990b83dd716c7e3f94dc574812300ae690f-2048x1071.png>)

*Stripe 的 API 参考文档。如今许多公司都会投入资源，把文档做得像这样好看。过去可不是这样。*

## 好的 documentation 的 anatomy 是什么

Documentation _exists_ 这一事实，并不意味着它就是好的。实际上，完全可以说，现有的大多数 documentation 其实都很糟糕。那么，好的 docs 究竟是什么样的？

区分好的 docs 的最重要因素是：

1.  **Accuracy**：你的 docs 是 correct 的吗？你 explain 的所有内容，是否都 accurately describe 了 product 所做的事情？它们是否及时反映了最新的 functionality 和 changes？
2.  **Coverage**：你是否 cover 了 product 的全部 functionality？针对 users 可能想做的 common tasks，你是否有 sufficient tutorials？你是否遗漏了什么？

这些看起来可能很简单，实际上远非如此。在 engineering team 不知疲倦地 _update_ 和 _expand_ 那个 product 的同时，确保所有 docs 都保持最新，并 cover 整个 product surface area，从某种意义上说，就像西西弗斯推石上山。你的 product 总在 changing，你的 docs 也需要如此（稍后会详细讨论）。

那 organization 呢？好的 docs 是如何被 **structured** 的？

[Diátaxis](https://diataxis.fr/) 是一个用于组织好的 documentation 的 conceptual framework。它将好的 documentation 分为 4 个 quadrants 或 groups：

![Diagram showing four documentation types in a matrix](<media/ba052c92589c532dc9c9791cd5d0a11f1a165907-1920x1080.png>)

-   **Tutorials**——教人如何在你的 product 中 do 某件事，目的是 learning 新东西。
-   **How-to-guides**——教人如何 accomplish 自己的某个 particular goal（例如，与某个 systems 进行 integrating）。
-   **Explanation**——简单来说，就是 explaining 事物如何 work。
-   **Reference**——只是 listing 出 machinery 的 technical descriptions，以及如何 operate 它。

好的 documentation 会 covers 所有这些 areas，而且会 covers 得很好。

归根结底，你的 docs 是否“好”，只取决于你的 goals。有些 teams 专注于通过 docs 让 onboarding 更容易，而另一些 teams 主要希望 reduce support ticket volume。以下是 [GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 的 [State of Docs 2025 survey](https://www.stateofdocs.com/2025/documentation-metrics-and-measurement) 中的一些 data：

![Radar chart showing survey results on how user-facing documentation impacts business areas](<media/0eb9e178778ec14d6dd309abdcfd5055c86d0cbb-1312x1062.png>)

本质上，你如何 build 自己的 docs——以及在某种程度上，什么使它们变好或变坏——全都取决于你希望用它们 accomplish 什么。

关于好的 docs，我最后想提的一点是，它们应该有_灵魂_。你的 documentation 需要体现你是一家什么样的公司，以及你的独特之处，而不只是你在 web 上找到的某个 template。做到这一点的方法有无数种；并不是每个 docs site 都需要看起来像 Stripe。[Django 的 docs](https://docs.djangoproject.com/en/5.2/)——Django 是一个面向 Python 的流行 web framework——要 barebones 得多，但依然让人感觉恰到好处。

![Django 5.2 documentation homepage with navigation links and support section](<media/2c037b16d4a97616142fc4c44bc17d17b1fe134b-2048x1038.png>)

## 好的 documentation 说起来容易，~写起来~做起来难

如果 building 好的 documentation 很容易，人人都会去做——但它并不容易，大家也没有这么做。事实上，这非常困难：

-   **这需要时间和精力**，而这些时间和精力本可以用于 building 你实际的 product。尤其是在公司最早期的阶段，这种 tradeoff 很难拿捏。
-   **你的 product 在不断 changing**，你的 docs 也需要随之 change。你能否足够自律，确保每一次 product change 都有相应的 docs change？
-   **Writing 并不是每个人的强项**，尤其是 software engineers。
-   **developer tools 有成千上万种可以设想的 use cases**；你应该在 docs 中 cover 哪些？

接下来还有 **logistics** 的问题。Docs 本质上是一个完整的 application。你要在哪里 host 它们？怎样才能让 create 和 edit 新的 docs 变得容易？怎样才能确保它是 reliable 的，不至于因为新 users 涌入就[使它 crash](https://technically.dev/posts/what-happens-when-an-app-goes-down)？

这就是为什么在实际中，许多（大多数？）docs 都很糟糕。它们已经 outdated，视觉上破败不堪，文字也写得很差。它们偏偏缺少对你最需要的那个 feature 的 coverage。它们太努力地迎合所有人，结果变得 bloated，根本无法 browse。它们有错别字。或者最糟糕的是：它们没有灵魂。

## 使用像 GitBook 这样的 managed docs platform

好消息是，你不必在 docs 上重新发明轮子。与 5-10 年前不同，如今有出色的 software，让 build 和 maintain high-quality documentation 变得容易得多。

[GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 就是其中之一，也是本文慷慨的赞助商。你可以把 [GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 看作所有 docs 的 engine，无论它们是否与 API 相关——从 building 和 publishing docs，到 customization 和 [analytics](https://technically.dev/universe/analytics)，它们全都负责。想了解你的 [GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch)\-hosted docs 会是什么样子，可以看看 [Snyk 的 docs](https://docs.snyk.io/)；Snyk 是我前段时间写过的一家 [application security company](https://technically.dev/posts/what-does-snyk-do)。

[GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 注重 docs 的 collaborative nature——它并不只是给 developers 用的。因此，你可以使用它们流畅的 UI 来 author documentation，_或者_在 code 中使用 Git-based workflow，让你的 developers 满意。对于参与 contributing 你的 docs 的 PMs、support agents 或 technical writers 来说，拥有良好的 visual editing experience 会带来很大的不同。

![GitBook editor page titled "Welcome to Technically" with overview and AI writing block options](<media/7cfeea22401d2aecfa35d5868d6792dec1ccd6d9-2048x1299.png>)

在 writing 或 editing 你的 docs 之后，你只需点击“merge” + publish，[GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 就会替你把它们放到 web 上。这些 docs 是 hosted 在_它们的_ [servers](https://technically.dev/universe/server) 上的，所以你完全不必担心 infrastructure 或 reliability。

像 [GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 这样的 platforms 还有一个优点，就是你不必操心 styling——而且我向你保证，大多数 developers _并不_想操心 styling。从你的 logo 和 colors，到 fonts、icons，甚至 link styles，你都可以 customize。

![GitBook documentation page titled "Welcome to A Product" with overview and quick links](<media/91a0fa8c5de37b5e6a260f4a467915e327ca779d-2048x1002.png>)

敏锐的读者（或者把追逐热潮做到极致的读者）会问——那 AI 呢？[GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 有一个 native 的 [“Ask AI” feature](https://gitbook.com/docs/creating-content/searching-your-content/gitbook-ai)，可以把你的 docs turns 成一个 interactive chatbot，你直接与它交谈就行。它们还在开发一个 MCP server，让 chatbot 能够引入 custom data sources，甚至从 docs 中 take actions。

![Text excerpt highlighting GitBook’s workflow integration and benefits for maintaining technical documentation](<media/c7ba1ff717bd5a2cd83e4cf0b4e58af9c93be7ff-706x1392.png>)

最后值得一提的是 **customization**。你的 users 各不相同，却都得阅读同样的 docs……真的必须如此吗？[GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) 刚刚 released 了新的 [adaptive content](https://www.gitbook.com/blog/coming-soon-adaptive-content?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch) features，让你恰好能做到这一点：针对你的 users 来 customize 你的 docs。你可以对特定 types 的 users gate docs（例如，为 enterprise users 提供 enterprise docs），为新 users 和 prospective customers 分别设置 landing pages，甚至根据 feature flags 来 turn 一个 page 的 sections on and off。

如果你正在考虑如何提升你的 documentation——甚至只是开始 covering 基础内容——你都可以免费开始使用 [GitBook](https://gitbook.com/?utm_source=technically.dev&utm_medium=blog&utm_campaign=adaptive_content_launch)。