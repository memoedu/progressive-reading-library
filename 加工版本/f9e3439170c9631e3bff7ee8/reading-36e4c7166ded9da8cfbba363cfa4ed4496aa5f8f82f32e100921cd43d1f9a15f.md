# 面向 Vibe Coders 的 Software Eng：谈 Frontends + Backends

一个新系列，帮助 non-engineers build 能够应对爆红的 products。

_Vibe coding 很棒。但你真的理解自己 built 的东西，以便随着时间推移对它进行 maintain 和 improve 吗？_

_Technically 的这个 6 篇系列，**面向 Vibe Coders 的 Software Engineering**，会教你所有需要了解的知识：你正在 vibe coding 的 apps 在底层如何 work，以及（至关重要的是）随着你的 user base scales，它们可能如何 break。_

_感谢我们在 [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 的朋友赞助这个系列，他们帮助你安心地 deploy 那些 vibe coded apps。到 [railway.com/new](http://railway.com/new?utm_medium=sponsor&utm_campaign=technically)，为你的 vibe coded app 可能需要的任何东西进行 Spin up。_

## 简而言之（TL;DR）

你通过 vibe code 创造出来的每个 app 都有两个主要部分：[frontend](https://technically.dev/universe/frontend) 和 [backend](https://technically.dev/universe/backend)。AI 会为你 builds 这两个部分，但它们非常、非常不同：

-   **frontend** 是 user 看到并 interacts with 的一切：text、buttons、forms、shapes……所有 visual 和 interactive 的东西。
-   **backend** 是幕后让 app work 的工厂：[APIs](https://technically.dev/universe/api)、[databases](https://technically.dev/universe/database)，以及 business logic。
-   Web frontends 只能用 [HTML](https://technically.dev/universe/html)、[CSS](https://technically.dev/universe/css) 和 [JavaScript](https://technically.dev/universe/javascript) 来 written，而 backends 几乎可以使用任何能在 computer 上 runs 的 programming language（例如 [Rust](https://technically.dev/posts/whats-a-programming-language)）。
-   神奇之处在于 frontends 和 backends 如何 **talk to each other**，来回 sending data 和 logic，让你可以 log in 并实际 use 这个 app。

如果你想成为更好的 vibe coder，理解这种区别就绝对至关重要。那么，让我们深入了解一下。

## 用餐厅来类比 frontends 和 backends

Technically 的读者现在都知道，我是个“大吃货”。所以，我想到的关于 frontends 和 backends 的最佳类比就是**一家餐厅**。假设你正在进行一场火热的约会，信步走进你最喜欢的曼哈顿高档餐厅。当你大快朵颐地吃着米其林星级蟹肉炸云吞时，你可能会注意到，你的体验涉及与几样东西的接触：

-   漂亮的餐桌和舒适的椅子
-   送到你桌上的优质餐食和饮品
-   满足你各种要求的服务员

太棒了。不过在幕后，为了能够给你提供上述体验，还有大量后勤工作。尤其是，有一整支厨房团队在操心：

-   菜单上应该有什么（炸云吞）
-   如何始终如一、完美地烹制每道菜（把云吞油炸）
-   从哪里采购优质食材（用来做炸云吞的好螃蟹）
-   如何处理和储存这些食材
-   食材短缺或变质时该怎么办（买冷冻炸云吞）

作为顾客，你不必思考或处理这些事情——你与餐厅的“frontend”进行 interface，而“backend”负责确保送上你餐桌的食物让你想留下 5 星好评（除非你是 Pete Wells，那样的话，4 星就够了）。

这个类比并不完美，但我基本上就是这样理解 application frontends 和 backends 的：只不过这里不是食物，而是 data。

**frontend 的 job** 是与 user 进行 interface。每当任何一种 **data**（或者现在的 AI responses）需要参与这种 user experience 时，就该调用 backend 了。

**backend 的 job** 是处理幕后的所有 data 和 logistics。它由 database、用于与该 database 进行 interacting 的 API [endpoints](https://technically.dev/universe/endpoint)，以及如今越来越常见的对 AI models（还有 HarNeSSeS）的 calls，加上其他这类极其有趣又晦涩的 tasks 组成。

当然，backend 只能做你（或 Claude）通过 programs 让它做的事。backend 能为 frontend 做的事情有一份 discrete menu（无意双关）——这些就是 API endpoints——例如 sending 某个 user 的 profile information、creating 一个新的 user account，或 accepting credit card information。

## 开始做进出口生意

要更好地理解这些 concepts，最好的办法就是逐步看一个实际的 vibe coded example。

来认识一下 **Vandelay Industries**，这家公司进出口优质薯片，品质堪称全国之最（具体来自哪里，我们不能透露）。老板 Art Vandelay 决定把家族生意 digitize；他在一间没有窗户的单间办公室里经营着这门生意（够得上 Penske 的标准）。

得益于 vibe coding tools 的出现，他通过 prompted 做出了一个 website。但他完全不知道里面发生了什么，所以我们需要给他解释一下。

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/63bbbd0a604d77b8a9e031fb82222ee0b24ee16f-2048x1934.png>)

这是 website homepage。你在这里看到的一切——text、dividers、一个 navigation bar——都是 HTML、CSS 和 JavaScript 的某种组合……也就是我们的 frontend。事实上，大多数 marketing websites 都可以 created 成我们业内所谓的“static”。Static 意味着它们是**完全的 frontend**，根本没有 backend（data）component。

但是 Art 的供应商和经销商需要 access 各自的 accounts，并调配货物，所以很遗憾，单纯的 static website 还不够。比如，这里是他的 app 中的一个 page（没错，现在是 app，不是 website 了），他可以在这里 review 新的潜在供应商 submitted 的申请。嗯……这些申请来自哪里……难道是……**data？？？**

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/380bd29b2c8c9e047054bf17a3573292dcec98b7-2048x1179.png>)

没错，data。当 Art 的供应商 submit 各自的申请时，他们的 responses 会被 stored 在 database 之类的地方。而在我们 app 的 Supplier application page 上，我们第一次看到了 backend。这里 table 中的 **data**——一份来自 Kostanza Logistics LLC 这家看似涉嫌欺诈的供应商的申请——就是 **backend data**。更具体地说，当这个 page loaded 时，它通过 API 向 backend sent 了一个 request，要求 pull 所有 open applications，而 backend 也欣然将它们 sent back。

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/380bd29b2c8c9e047054bf17a3573292dcec98b7-2048x1179.png>)

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/b95ceacd536680d779397fa9f83f0f2fff102702-1276x114.png>)

同样的 logic 也适用于 Art 的 app 中任何带有 data component 的 pages。可以这样理解：如果 page 上的任何 information 有可能每天发生 **change**，那它大概就与 backend 有关。

这里令人困惑的是，当你向 Claude Code 或 v0 这样的工具发出 prompt 时，它会直接 builds 整个 app。它并不总是（但有时会）向你解释哪些部分是什么。它可能建议你 use Supabase（backend）和 [React](https://technically.dev/universe/react)（frontend），也许还有 Railway（[infrastructure](https://technically.dev/universe/infrastructure)，backend），或许还有 Tailwind（frontend）。如果你想开始理解这些 tools 中任何一个的作用，都得先理解 frontend / backend。

更实际一点，每当某个东西 breaks 时，都问问：“这是 frontend 还是 backend 的问题？”

例如，Art 很懊恼，因为 clicking“成为 Vandelay 的一员”这个 button 本该 open 用于 supplier application 的 form，结果却毫无反应。看起来很简单，但这里实际上有好几个地方可能出了问题：

-   这个 button 的底层 broken 了。用于 pulls 该 form 最新 version 的 **backend** logic 没有正常 working，需要 fixing。
-   这个 button 不是 clickable 的，因为某个 CSS property 告诉 browser，不允许 user 进行 clicking。这是一个 **frontend** 问题！

如果你能做到这一点，你就已经领先于大多数 vibe coders 了！

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/267e26a126877d9f6029c512426a91f52a369285-668x763.jpg>)

## Frontend 与 backend 的 concepts，201

如果你有兴趣进一步了解（看来你挺有空），关于用于 vibe coding 的 frontends / backends，还有一些事情值得知道。

### frontend 究竟是什么，又在哪里

根据它们在哪里被 built，frontends 有各种不同的 types。

如今人们 access 的许多（大多数？）apps 都是 web apps，也就是说，你在 web browser（Chrome、Safari 等）中使用它们。对于这些 apps，你只有 3 种 languages 可以使用，因为只有 3 种 languages 能在 browser 中 run：HTML、CSS 和 JavaScript。

在这些 languages 的基础上，Claude Code 很可能还会使用一些 **frameworks**，让 generate 更容易。用于 building UIs 的最流行的 frontend [framework](https://technically.dev/universe/framework) 是 React。React 帮助将你的 frontend 变成 reusable components，也会 handles 诸如 data flow 以及何时 update 这个 page 之类的复杂事情。

你以前很可能已经在实际使用中见过 React component。它只是一段 reusable 的 code，而在底层，它又是 _另一段_ code。

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/df2d3458afa3f6901e785cc1e99c83e136dc3649-981x1350.jpg>)

*一个 React 组件*

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/e6b4c3ad983e2d22d472661445ed4c255bad5a25-620x410.png>)

*如何使用 React 组件*

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/f8d4ccae849ff1779963bd1dc964a76f6f0161fd-890x484.png>)

*如何定义组件*

除了 React，你的 AI model 很可能还会选择使用一个 **web framework**。这是一种处于 frontend 与 backend _之间_ 的 software，两边的工作都做一点。最流行的 web frameworks（用于 React）之一是 [Next.js](http://next.js/)，它能帮助完成诸如 defining URLs、pre-loading data 以使你的 pages 非常 fast，以及让添加 [authentication](https://technically.dev/universe/authentication) 变得容易之类的事情。

除了 web apps，还有 native apps——它们以 iOS 或 Android apps 的形式在 phones 上 run，或在 tablets 和 desktops 上 run，甚至在工厂、医生诊所及其他有趣地方的 special-purpose hardware 上 run。尽管这些 frontends 所用的 languages 和 frameworks 略有 different，但 concepts 是 the same。例如，mobile 上有 **React Native**，它通常通过 **Expo** 使用_。_

### backend 究竟是什么，又在哪里

Backends 大多 _不_ 在 browser 中或你的 device 上 run。它们而是在 [cloud](https://technically.dev/universe/cloud) 中 run，运行于一台或多台专为此目的 built 的巨型 servers 上。

大多数 backends 最重要的 component 是 **这个 database**。它是你正在 building 的 application 的支柱，因为它是 _data 的去处_。回想一下，你在 webpage 上看到的许多内容其实只是 data：你的 username 和 password（[希望不是](https://read.technically.dev/p/what-are-passkeys)）、你的 profile information、你在 Gmail 中的 emails、你在 Spotify 中的 playlists……全都是 data。它们全都 stored 在某处的 database 中。

Databases 是你往往最能看到 vendors 之间的 competition 渗入 vibe coding 的领域之一。如果你曾见过 Claude 建议使用 [Supabase](https://supabase.com/)、[Neon](https://neon.com/)、[Planetscale](https://planetscale.com/)，或（不太可能）[RDS](https://aws.amazon.com/rds/)，那你就是在选择 database provider。这样的 provider 有数百家，甚至可能有数千家，全都针对不同 types 的 data 和不同 types 的 customers 进行了 optimized。vibe coding 的出现让 database industry 受益；Supabase 的 co-founder Paul Copplestone 曾[发推文](https://x.com/kiwicopple/status/2062595351824187678?s=20)谈到，他们的 growth 中有很大一部分实际上来自 agents 和 vibe coders。

你可能以为 frontend 在需要 data 时，只会 directly talks 到 database，但事实并非如此。相反，你会有充当 translation layer 的 [**APIs**](https://technically.dev/posts/apis-for-the-rest-of-us)，原因有几个：

-   **Protecting 你的 backend，使其免受陌生人侵扰**：你的 database 中的 data 是 proprietary，你不希望随便什么人都能 [query](https://technically.dev/universe/query) 它。
-   **Data cleaning、formatting 和 organization**：databases 出于许多原因 store data，而你的 frontend 只是这些 data 的众多 consumers 之一。
-   **Centralizing query logic 以便 re-use**：你的 app 中的多个 pages 可能会 reuse 相同的 data。你不必在每个地方 rewriting 那个 query，而可以每次只使用一个 API endpoint。

并非 _所有_ APIs 都只是为了 protect 你的 database 而存在。你可能 build APIs 来 kick off workflows，甚至使用来自 Stripe 这样的 3rd party providers 的 APIs。

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/ed1b6d71e5007959d1a571c1b7e07e2aa7276df7-677x679.png>)

![](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/f9e3439170c9631e3bff7ee8/media/350fb0b3082bf07c040f052770390e0e5c8e4f3b-1178x708.png>)

这个 structure 相当一目了然，但值得注意的是，这 _并不_ 是 data 实际 stored 的方式。API building 和 design 的艰难工作中，有一部分恰恰就是这些：formatting、structuring 和 aggregating。在今后作为 builder 的日子里，你每天都会看到 JSON 这个词。现在你知道了：它只是 data。

如果我在几年前写这篇文章，到这里就会停笔。但 backends 中有一个新近流行起来的 component，那就是 **AI models**。如果你正在 building 一个包含 AI 的 product，那么有一整个全新的 AI Engineering™ discipline，涵盖 picking 合适的 model、正确地 prompting 它、做 [evals](https://technically.dev/posts/ai-user-guide-to-evals)、context management……内容很多。所有这些都可以算是 backend 工作。

那些 defines 你的 APIs 及其何时被使用的 code、这些 AI 的破事，以及其他类似的东西，_也_ 需要在某处的 server 上 run。你可能也见过 vibe coding tools 建议在哪里做这些事。如果你使用 Replit 或 Bolt 之类的工具，它们会收费提供自己的 hosting service（通常包括 database）。如果你使用 Claude Code 或 Codex 之类的工具，它们可能会建议 Vercel、Netlify，甚至 AWS 这样的 hosting provider。

把这些都放回 Vandelay Industries app 来看；当 Art prompted Claude 时，这个 model 也一并 built out 了整个 backend。其中有一个用于 storing supplier 和 shipment data 的 database，以及一组供 frontend 用来 access 该 database 的 APIs。

Art 很聪明，所以他决定把这一切 host 在 [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 上，这是一个 all-in-one intelligent cloud provider。它让他能在同一个地方 run 他的 database、API server、frontend、scheduled jobs，以及今后 Claude 可能为他捣鼓出来的其他任何东西。

### 现代 frontends 与 backends 之间的混乱地带

我刚才写的所有内容……大体上都是真的。对我们这些靠讲解谋生的人来说，不幸的是，frontend 与 backend 之间的界限正开始变得模糊，而其中一个罪魁祸首就是 [Next.js](http://next.js/)。

在 [Next.js](http://next.js/)（以及其他 web frameworks）中，你基本上在同一个地方 write 你的 frontend 和 backend；它会负责弄清哪个是哪个，以及什么在哪里 runs。事实上，你的 backend 往往与 frontend 位于同一个 folder 中。如果你在 app/api/applications/route.ts 放入一个 file，你就在 /api/applications 处 created 了一个 backend endpoint。同一个 project，同一种 language！过去，这可是两个 separate codebases，由两个不同的团队 maintained，他们偶尔还会互相吼上几句。

另一个界限变得模糊的领域是 **server side rendering**。当一个 app 或 website 需要向你 send 一个包含 data 的 page——换句话说，一个带有一些 backend content 的 page——时，实际上有两个地方可以 _create_ 这个 page。

-   你可以在 server side 完成这件事，先 pulling 所需的 data，_并且_ generating 和 formatting 整个 page，然后再将它 sending 给 [client](https://technically.dev/universe/client)。
-   或者，你可以在 client side 完成这件事，从 backend sending 的_只有 data_，然后再在 client 上（在 browser、phone 等中）实际将它与 webpage 进行 melding。

在实际应用中，区别在于 backend logic 在哪里发生：全部在 server 上，还是大部分在 browser 中，通过 calling server 上的 APIs 来完成。

过去，server side rendering 是 building web applications 的主流方式——它通常会带来快得多的 web pages。但随着 Javascript 变得更好，web apps 变得更 complicated，client side rendering 也越来越流行，以至于如今，对于大多数从零开始 building 自己产品的科技初创公司来说，它基本上已经是 default。React 就是这股潮流的典型代表。

那么，到底什么是 frontend，什么是 backend？这很复杂。我们可以放心地说，你的 browser 中的 HTML、CSS 和 JavaScript 肯定是 frontend。我们也可以放心地说，在 cloud 中 running 的 databases、APIs 和 AI models 肯定是 backend。至于其他的一切……嗯，魔鬼藏在细节里。