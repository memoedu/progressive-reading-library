# New Relic 是做什么的？

New Relic 是 observability software：团队用它来 monitor 其 apps 和 infrastructure 的 performance。

## 简而言之（TL;DR）

[New Relic](https://newrelic.com/) 是 **observability software**：团队用它来 monitor 其 applications 和 infrastructure 的 performance。

-   developing 一个 successful application 的一部分，是确保你 build 它之后，它仍然 **stays up and running**
-   团队需要获得 visibility 的两个主要方面，是 **application layer**（APM）和 **infrastructure layer**（你的 servers 等）
-   New Relic 提供一系列 [APIs](https://technically.dev/universe/api)，用于从这些 layers **collecting data**、**visualizing it**，以及针对为什么出了问题 **digging deeper**

New Relic 是最早 commercially available、用于 monitoring 的 SaaS products 之一（面向 developers），最初成立于 2008 年。他们于 [2014 年 went public](https://newrelic.com/press-release/20141211)，并在 fiscal year 2023 产生了 $925.6 million 的 revenue \[1\] 摘自 New Relic 最近的 10-K filing：我们在截至 March 31, 2023 和 2022 的 fiscal years 的 revenue 分别为 $925.6 million 和 $785.5 million，代表 18% 的 year-over-year growth。。

## 一段非常、非常简短的 deployment 历史

你在 internet 上使用的每个 app 都在[某处的 server 上 running](https://technically.dev/posts/whats-cloud)。直到不久前，这还确实意味着一台 [server](https://technically.dev/universe/server)——一台巨大的 computer——所以，你拥有的 computing power 就只有那么多；如果想知道为什么出了故障，或者更糟，为什么会 slow，你也只有一个地方可查。[Linux](https://technically.dev/universe/linux)——标准的 server [operating system](https://technically.dev/universe/operating-system)——中有用于 monitoring 许多此类情况的 basic utilities，比如 [htop command](https://www.geeksforgeeks.org/htop-command-in-linux-with-examples/#:~:text=htop%20command%20in%20Linux%20system,server's%20processes%20in%20real%20time.&text=htop%20supports%20mouse%20operation%2C%20uses,processor%2C%20memory%20and%20swap%20usage.)——提醒一下，它现在仍被大量使用——但这主要还是一个 reactive process。出了问题，你才会检查原因。

后来，有几件事发生了变化：

### Infrastructure 变得更容易了，却也更 complicated 了

one-app-one-server paradigm 已经不太符合实际了。如今，大多数主要 apps 都作为 distributed systems 来 run，也就是由多个 interconnected servers 组成的集合。显然，[debug 许多 servers 更难](https://www.splunk.com/en_us/data-insider/what-is-distributed-tracing.html)，比 debug 一台 server 更难；但这只是问题的一部分。

随着一切都在 [Docker](https://technically.dev/posts/whats-docker-and-what-are-containers) 上 running，“servers”这一 concept 变得 complicated 得多，因为你的 code 与它所 running 的 [infrastructure](https://technically.dev/universe/infrastructure) 之间，隔着厚厚的一层 abstraction。[Docker](https://technically.dev/universe/docker)\> 会在你的 servers 上 creates 一个 standalone container；现在，出问题的可能是你的 server，_或者_那个 container，甚至可能是两者之间的 relationship。

除了这种 increased surface area，这也意味着你要操心更小众的事情，比如你的 [Kubernetes cluster](https://technically.dev/posts/whats-kubernetes) 在 restarting pods 时遇到困难。针对 infrastructure 的新 approaches，以及用于 managing 这些 infrastructure 的新 layers，意味着 monitoring 比过去 complex 得多。

### internet 的规模变大了

随着 internet 的广泛普及，如今使用 apps 的人已经有几十亿之多。所以，当每小时有 2 billion 人而不是 200 人在 loading Facebook.com 时，可能出问题的地方就多得多，无论从 surface area（更大的 products）来看，还是从有_那么多_人在 hitting 你的 servers 来看，都是如此。Supporting 一个试图每秒 handle 数亿 requests 的 app，与 Supporting 一个每秒 handling 数千 requests 的 app，是_非常_不同的。此外，迅速 fix 问题也变得越来越重要，因为总有很多人试图使用那些已经出故障的东西。

### 一切都 moved 到了 cloud

最后一个需要记住的重要变化：如今，你 access 的大多数 apps 都在跨 web sending data，而不是在你公司的 local data center 上 running。[cloud](https://technically.dev/universe/cloud) 很棒！公司可以更快地完成 set up，成本也低得多（最初是这样），而且能 access 当下最快、最好的 infrastructure。但这_也_意味着，你从 browser 发出的每一个 request——无论是 fetch 电子邮件还是发送一条推文——都必须经过 public web，而不是穿过内部的短短几根线。这让 performance 变得更加 unpredictable，也让 measure 它变得加倍重要。

所以，概括而言，developers 面对的是更 complex 的 infrastructure，_以及_更大的压力：他们需要 understand、monitor，并让这些 infrastructure 保持 running smoothly。这也是 [DevOps](https://technically.dev/posts/whats-devops)（[development operations](https://technically.dev/universe/devops)）开始成为独立 discipline 的部分原因——公司雇用成队的 developers，_仅仅为了 _[deploy](https://technically.dev/universe/deploy)_ 和 monitor infrastructure_。

## 团队究竟在 monitoring 什么

要理解 New Relic，你需要理解什么是 monitoring。Building 你的 app 远不是终点：一旦把它交到 users 手中，就有一整套 workflows，用于确保它继续 working，而且是 _fast_ 的。

现代 application / infrastructure monitoring 包含两大部分：你的 application 和你的 infrastructure（也就是斜杠两边的内容）。

### Infrastructure monitoring（基础设施监控）

Infrastructure monitoring 就是密切关注任何与 non-application data 有关的 [metrics](https://technically.dev/universe/metric)。最容易入手的是你的 app 正在其上 running 的实际 server hardware，但它的范围不止于此，还包括 Docker 或你的 network performance 等。

先从[你的 server](https://technically.dev/posts/what-are-computers) 开始，有几个 metrics 是你需要密切关注的，以确保一切都在 running smoothly：

-   **CPU** – 你的 server 正在进行多少 processing，以其 total processing power 为参照（例如，4 个 CPUs 中的 3 个）
-   **RAM** - 你的 server 正在使用多少 [memory](https://technically.dev/universe/ram-memory)（例如，3GB/4GB memory）
-   **[Disk](https://technically.dev/universe/disk-ssd-hdd)** - 你的 server 正在使用多少 storage（例如，450GB/500GB stored）
-   **IO** - 你的 server 从 memory 和 disk 中 reading 和 writing 内容的速度有多快

请记住，大多数流行的现代 applications 都在 distributed systems 上 run，所以涉及的 server 很可能远不止一台。这意味着，你需要密切关注那些 servers 中_所有_ server 的此类 metrics，而 [frameworks](https://technically.dev/universe/framework) 已经演进到可以为你 automatically 完成这些工作。

#### 🚨 易混淆提醒

Observability 不只是要在出现问题时进行 _identifying_；它还要弄清问题出现的 _原因_，当然，也包括如何 fix 它们。答案通常就在 logs 中，它们是你的 app 和 infrastructure 在执行任何操作时输出的少量 text：比如“嘿，我们正在 starting up”或“嘿，这个具体环节出了问题”。这也就是为什么 monitoring tools 通常与 log storage 和 management tools tightly coupled。

除了 servers，团队还会 monitor 其 infrastructure 的其他部分。你的 [database](https://technically.dev/universe/database) 正在 storing 多少 data，还剩多少 space？你的 Docker containers 需要多久才能 build？不同 servers 之间相互通信需要多久？这些都是 developers 希望能够迅速且一致地回答的问题。

### Application monitoring（应用监控）

即使有最 performant、100% 完美的 infrastructure，也不能保证你拥有一个 high performing app：各种原因都可能导致问题。[回想一下，modern app](https://technically.dev/posts/whats-a-web-app) 由一个 [frontend](https://technically.dev/universe/frontend)——即由 [HTML](https://technically.dev/universe/html)、[CSS](https://technically.dev/universe/css) 和 [JavaScript](https://technically.dev/universe/javascript) 构成的 visual、interactive 部分——以及一个 [backend](https://technically.dev/universe/backend) 组成，后者负责处理支撑该 frontend 的 data 和 logic。这两者都可能出现问题，甚至它们之间的 interaction 也可能出现问题。一些常见的 use cases：

-   **Request performance**：你的 API [endpoints](https://technically.dev/universe/endpoint) responding 有多快？
-   **Error monitoring**：你的 requests 是否出现了 [HTTP](https://technically.dev/universe/http) errors？你的 code 是否在 erroring out？如果是，属于哪些类型的 errors？它们何时发生？
-   **Frontend load times**：你的 app loading 有多快？来自 users 的 interactions 是否 quick？

在某些情况下，这些 metrics 的问题可能与 app 的 infrastructure 中 underlying issues 有关。但很多时候，它们是需要 fixing 的 localized issues，比如你的 code 无法 handle 某些奇怪的 edge cases。

## 核心 New Relic product

了解了这些_详尽的_背景，你就可以理解 New Relic 是做什么的了。简而言之，他们提供一套全面的 tools，用于 developers 所需的所有 monitoring，涵盖 application、infrastructure 以及更多方面。[Datadog](https://technically.dev/posts/what-does-datadog-do) 是一个有助于理解的比较对象。

它的工作方式如下：

### 在任何你想 monitor 的对象上 Install New Relic 的 agents

为了 gather 你想查看的 data，你需要在任何想 monitor 的 property 上 install 一些 New Relic code——称为 _agent_。对于 infrastructure level 的对象，这相当直接：New Relic 为 [Kubernetes](https://docs.newrelic.com/docs/kubernetes-pixie/kubernetes-integration/installation/kubernetes-integration-install-configure/)、[Linux](https://docs.newrelic.com/docs/infrastructure/install-infrastructure-agent/linux-installation/install-infrastructure-monitoring-agent-linux/)、[AWS services](https://docs.newrelic.com/docs/infrastructure/amazon-integrations/get-started/connect-aws-new-relic-infrastructure-monitoring/)，甚至 [iOS](https://docs.newrelic.com/docs/mobile-monitoring/new-relic-mobile-ios/installation/ios-manual-installation/) 这样的 mobile platforms 提供易于 install 的 agents。虽然需要一些 configuration，但基本上都是 out of the box。

对于 application level 的内容，你需要 write 一些 code。New Relic 提供一个 SDK（一组 APIs），让你选择要 monitor application 的哪些部分，以及如何 monitor。对于 HTTP requests 这样的 basic 内容，这些 agents 可以 out of the box 地工作，但你也可以 add [custom instrumentation](https://docs.newrelic.com/docs/apm/agents/nodejs-agent/extend-your-instrumentation/nodejs-custom-instrumentation/)，按照你希望的任何方式 monitor 你的 app。

### Build dashboards 和 visualizations

一旦你的 agents 已经 installed，data 也在 flowing，你基本上就可以随意使用这些 data。团队通常会 build dashboards，将不同的 data sources 汇集起来：

![median latency graph](<media/1ae68ec7838acf5e9dbd4d1ae711baf69b9879b7-2048x1149.png>)

这些 dashboards 通常会结合 numerical data——我们在 frontend 上看到了多少 errors？requests 耗时多久？——以及有关 logs 和 performance 随时间变化的 aggregated data。请注意，New Relic 实际上会在他们的 servers 上 storing 他们正在 collecting 的 data，这也是其 value proposition 的一部分；否则，你就需要自行 store 这些 data。

### 借助 traces 和 logs 进行 Dig deeper

Monitoring 不只是要_知道_什么时候出现了问题；它还要让这些问题更容易 fix。那么，当你发现自己的 app 正遇到问题时，究竟该怎么做？好吧，福尔摩斯，你要展开调查，而最常查看的地方就是 logs，也就是你的 application / infrastructure 每次执行操作时输出的少量 text。如果你看到 elevated error rates，就会检查这些 errors 究竟是什么、来自哪里，等等。

请注意，你并不因为正在使用 New Relic 进行 APM 和 infrastructure monitoring，就_必须_使用 [New Relic 来 storing logs](https://newrelic.com/products/log-management)（你也可以使用 Elastic、Splunk 等），但为这两者选择同一个 platform 确实有其好处。

## New Relic 的其他好东西

除了上述 standard monitoring workflow，New Relic 还扩展了 product suite，纳入更多与 DevOps 相关的内容。举几个例子：

### Browser monitoring（浏览器监控）

任何 developer 都会告诉你，为现有的数百种不同 browser versions creating [web apps](https://technically.dev/universe/web-app)，实在是一件极其烦人的事。你在本地使用 Chrome developed 的东西，在 2 年前的某个 Safari version 上可能会 [render](https://technically.dev/universe/render) 得略有不同，而恰好有个大客户就在使用那个 version（甚至有像 [BrowserStack](https://www.browserstack.com/cross-browser-testing) 这样的整家公司专门帮助解决这个问题）。[New Relic 的 browser monitoring product](https://newrelic.com/products/browser-monitoring) 帮助 track 常见的 metrics，比如 page load time、time spent on page、visual stability 和 errors。

![new relic dashboard](<media/0d8604a185f9d206b165c384cbed24d0b567265d-1200x750.png>)

### 用于 monitoring 的 AI

我们生活在一个万事皆可用 AI 的时代，monitoring 也不例外。[New Relic 的 applied intelligence product](https://newrelic.com/platform/applied-intelligence) 会 automatically analyze 你的 performance data，以 find common errors 和 root causes。我认为这是一个有了更好的 side feature，而且在 New Relic 的 normal pricing 中免费提供。

### 你的 IDE 中的 Workflows

[New Relic bought CodeStream](https://techcrunch.com/2021/10/21/newrelic-acquires-codestream-to-provide-chat-in-developer-environments-inks-microsoft-ide-partnership/?guccounter=1&guce_referrer=aHR0cHM6Ly93d3cuZ29vZ2xlLmNvbS8&guce_referrer_sig=AQAAACYXMCkWlQeoFcGxFA8FKuuycX0YBBHPJm-pv2E9vNKUjWghMSjE0agTQ757W5KG3GrpzEwamizmD9JqzM8xXq4AvPMqItdeHPgfsY1dpW1yeVxeo9x40mxR4llPgVID-FRpQoJ0J898ync5otysUiRPyrk_DrGptoJ8sET6etRD)，时间是 2021 年的 June，并很快将其 integrated 到 product suite 中。基本思路就是把你原本会在 GitHub 或 New Relic [UI](https://technically.dev/universe/ui) 中做的许多事情 moving 到你选择的 development environment 中，而对更多人来说，这就是 VSCode。你可以用它做很多事情。一个常见的 use case 是把你的 [pull requests](https://technically.dev/posts/whats-version-control-and-github) 上的 comments 直接 bringing 到你的 IDE 中：

![relic bought codestream](<media/59b9bad9ccdade15769d27c3b528f75964bf3a63-600x415.gif>)

_来源：[TechCrunch](https://techcrunch.com/2018/11/16/codestream-lets-you-collaborate-and-talk-directly-in-vs-code/)_

已经有一些 basic VSCode extensions 能让你做到这一点，但在更 advanced 的用途上，CodeStream 相当受欢迎。你可以[做的一件很不错的事](https://docs.newrelic.com/docs/errors-inbox/errors-inbox/#connect-errors-inbox-to-codestream)，借助的就是这个 [integration](https://technically.dev/universe/integration)：在 NewRelic UI 中 find 你的 app 的一个 error，click 它，然后直接前往你 IDE 中的 offending code，而不必手动 search 它。

随着 [Dynatrace](https://www.dynatrace.com/)、[Splunk](https://www.splunk.com/)、[Grafana](https://grafana.com/)、[SumoLogic](https://www.sumologic.com/)、[Elastic](https://www.elastic.co/)，尤其是 [Datadog](https://www.datadoghq.com/) 这些规模庞大、地位稳固的选择出现，market 的竞争越来越激烈；New Relic 明确将 Datadog identifies 为 \[2\] 摘自 New Relic 最近的 10-K filing：就我们的 unified Observability platform 而言，我们与 Datadog, Inc. 和 Dynatrace, Inc. 等 vendors compete。它是 [observability category](https://technically.dev/posts/the-observability-tooling-market) 中的一个 key competitor。让我们看看接下来会如何发展！