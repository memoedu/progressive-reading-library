# Alteryx 能做什么？

Alteryx 是一组 tools，帮助 business teams 从他们的 data 中 get insights，而无需 write 任何 code。

## 简而言之（TL;DR）

[Alteryx](https://www.alteryx.com/) 是一组 tools，帮助 business teams **从他们的 data 中 get insights**，而无需 write 任何 code。

-   Business data 是 **messy 且 disorganized** 的，需要被 moved 和 cleaned，才能从中获得价值
-   但 specialized data teams 是一种 **scarce resource**，尤其是在较大的公司中
-   Alteryx 帮助 non-technical teams 对他们自己的 data 进行 move、clean 和 analyze，**而无需 code**
-   Alteryx 最初只有一个简单明了的 **workflow builder tool**，但此后已扩展出许多其他 analytics-related products

听起来是不是很像你在 data 领域见过的许多其他 tools？因为它确实如此！但它以前并不是这样；Alteryx 早在 90’s 就以一个相当不错、在当时也独树一帜的 data cleaning tool 起步。不过，这个稍后再说。

## Data 是 messy 且 disorganized 的：为什么需要 ETL

如果你读 Technically 已经有一段时间，就会熟悉这样一个基本事实：你**需要**的 data 通常不是你**拥有**的 data。想象一下，你是一个 marketing team 的成员，想对最近某个 campaigns 的表现获得一些 insight。很简单，对吧？先别急。你需要的 data 在实际存放位置上分散在各处：

-   来自 HubSpot 的 Form signups 和 whitepaper downloads
-   通过 [Segment](https://technically.substack.com/p/what-does-segment-do) collected、位于你的 [data warehouse](https://technically.substack.com/p/whats-a-data-warehouse) 中的 Web traffic data
-   来自 Google、位于 AdWords 中的 Paid search data
-   ……这样的例子还有很多

因此，首先你需要把所有这些 data 集中到一个地方，才能一起 analyze 它们。但在那之前，你还有另一个问题：这些 data 是 dirty 的，需要先被 cleaned 才能使用。举几个例子：

-   你需要 filter out 来自你队友的 whitepaper downloads
-   由于一个 bug，去年 7 月的 Web traffic data 被 erroneously overstated
-   你在 AdWords 中的 campaigns 被 poorly organized 和 named
-   ……这样的例子还有很多

这些 cleaning 都不算_困难_，但却是必要的，而且很耗时间。这种现象远不只限于 marketing team——几乎每个 team 的 data 都分散在各处，需要好好打理一番。

[ETL](https://technically.substack.com/p/whats-etl)——即 extract、transform、load 的缩写——就是解决上述所有问题的 process。

#### 💡 深入了解

在这里深入阅读更多关于 ETL 的内容。

如果你足够幸运，你的组织会有一个 **dedicated data team**，他们的工作就是与你合作，把你的 data 整理妥当。但许多组织_没有_ dedicated data teams；更糟的情况是，虽然有 dedicated data teams，他们却没有足够的时间关注_你_的需要，因为这个季度 CEO 说了，我们要把 resources 集中在 Sales initiatives 上。不管原因是什么，data teams（就像 software engineers 一样）现在是、而且很可能永远都会是 scarce resource。我在 DigitalOcean 的 data team 工作时，我觉得自己最常发送的 Slack 消息（从统计上说）是：“抱歉，我现在没有精力处理这件事。”\[1\] 注意：如果你总这么说，别人会不喜欢你。

那么，一个 non-coding marketer（或者 sales leader、designer、product manager、operations lead）该怎么办呢？

## 最初的 Alteryx product：visual pipelines

Alteryx 实际上起源于 UC Davis 的一个 research project，并于 1997 年以“SRC”的名称 incorporated。他们当时 developing 的 products 类型确实五花八门，但有一个共同主题：它们**帮助 business teams 对他们的 data 进行 organize 和 analyze**。Alteryx 的“现代”时代真正始于 2006 年，当时“Alteryx” product released（显然，这个名字最终也成了公司名称）。

他们在 2011 年 raised 了第一轮 funding，随后在 2017 年 going public 之前又 raised 了更多。但公司在 December 2023 宣布 \[2\] 以下来自 Alteryx 最近的 10-K filing：在 December 18, 2023，我们与 Azurite Intermediate Holdings, Inc.（即 Parent）以及 Azurite Merger Sub, Inc.（即 Merger Sub）entered into 一份 Agreement and Plan of Merger，即 Merger Agreement。Merger Agreement 规定，按照 Merger Agreement 中载明的 terms，并 subject to 其中载明的 conditions，Merger Sub 将 merge with and into Alteryx，我们将此称为 Merger；Alteryx 将 surviving 此次 Merger，并 becoming Parent 的 wholly owned subsidiary。Parent 和 Merger Sub 是由 Clearlake 和 Insight managed 的 investment funds 的 affiliates。公司将被一组 investment funds taken private。不过，历史就说到这里。这个 product 能做什么？

核心 Alteryx product 帮助像你这样的 non-technical 人士**对他们的 data 进行 move 和 clean**，让 data 为 analysis 做好准备。它基本上就是一个 visual workflow builder：

![Marketing workflow diagram image](<media/8628aeb2b0a43d1c0da639c7ba518f40485e1d09-1456x869.png>)

你把不同的 operations drag 到 canvas 上，再使用 GUI 告诉 Alteryx 你想对 data sources 做什么。这是一个 marketing workflow，它 pulls in 两个 data sources——advertising clicks，以及来自 [data warehouse](https://technically.dev/universe/data-warehouse) 的 sales leads——然后 cleans 和 merges 它们。我们来看几个具体细节。

advertising click data 中，每次 click 的 timestamp 都以一种奇怪的方式 recorded。这个 workflow 把那个 column splits 成两个，按每项中的 space（‘ ‘）进行 separating。

_Alteryx 中的 split column functionality_

![text to columns](<media/fa24b0aad4a37ee185a8342692f4418650b17b41-804x1284.jpg>)

在也对 sales leads 做了一些 cleaning 之后，这个 workflow 会 merges 这两个 datasets：

_Alteryx 中的 data merge functionality_

![The data merge functionality in Alteryx](<media/f1eae50db8142058d5c31ed9656546ba1c5cdc76-1456x1038.jpg>)

随后，它会 summarizes 一些 aggregated data，并将其 exports 到一些 Excel sheets 中，让 team 能够确定要针对哪些人 run promotions。

这个 tool 的强大之处在于，使用它不需要任何 code——一切都是 graphical 的。虽然确实存在 learning curve，但 functional teams 自己（在我们的例子中是 marketers）完全有能力独立完成传统上所谓的“data work”。

你可以在 workflow designer tool 中做的事情相当多：filter rows、create formulas、sort data、pivot data、join 两个或更多 data sources、extract text，等等。而且，一旦你 defined 了一个 workflow，就可以 save 它，并针对任何新到来的 data re-use 它，也可以 schedule 它在特定时间 run，等等。

## 此后的 Alteryx：利用你的 cleaned data

除了 workflow designer（据我了解，这是 Alteryx 的主要 product）之外，Alteryx 还提供了许多其他 products，帮助 non-technical teams 利用自己的 data。一种理解方式是：workflow designer 帮你把 data 整理成所需的 format；而这些其他 tools 则帮助你 **use** 那些 data，并从中获得 value。让我们来看几个 products。

### Auto Insights（自动洞察）

没错，你猜对了。Auto Insights 会为你提供 automatic insights。

你 pick 一个 dataset 和一个你关心的 [metric](https://technically.dev/universe/metric)——比如一家 sheet metal manufacturer 的 total spend——然后 Alteryx 会 runs 一些 automatic analysis，帮助你弄清什么在 changing，以及为什么。在这个 example 中，看起来本月的 spend decreased 了 20%，主要是由 engineering 和 construction 中 lower expenditures 所 driven。我不需要 write 任何 queries 就能得到这些信息，这很不错。

![Spend decrease chart analysis](<media/1eac8f480f6f0514112b6c615b66b97225958574-1456x871.png>)

### Machine Learning（机器学习）

Alteryx ML 让你无需 writing 任何 code，就能基于自己的 data 来 build [Machine Learning](https://technically.dev/universe/machine-learning) models。你先 picking 自己的 dataset——在我们的例子中，我 uploaded 了 [database database](https://technically.dev/database-database)。然后，你 choose 想要“predict”的 column，以及想 use 哪种 model。

![Database select machine learning](<media/78f7ae50f1bcd49e12973480a385062e1c19b2db-1456x798.png>)

随后，它为我 picked 了一种 algorithm，并告诉我 predictions 有多 accurate：

![ML algo auto select](<media/a51ce470212d4ad735f08e7af9738e406b24306e-1456x599.jpg>)

还不错！（不过在 practice 中，它可能相当差）

说到 target audience，这里就有点让人困惑了。使用 Alteryx ML 时，你需要 select 的许多 configuration——比如你想 use 的 model 的 type、查看并 evaluating 你的 model 有多 accurate，等等——都 requires 相当多的 domain expertise。我理解这些是什么意思，因为我有 Data Science 学位，但我不确定普通人是否一看就懂。不过，我扯远了。

### 其他值得一提的产品

为了尊重你的时间，也为了让本文保持简短，下面简要介绍一些其他 Alteryx products：

-   **Location Intelligence**：一张巨大的 map，你可以在上面 overlay 自己的 data、draw shapes、四处 zoom，诸如此类
-   **App Builder**：一种 build interactive apps 的方式，这些 apps 会 use 你的 data（带有 filters、dropdowns 等）
-   **Reporting**：类似于 dashboard builder，你可以在其中 add tables、images、maps 等内容

而且还不止这些！这是一套相当庞大的 tools。

敏锐的读者读完本文后会想：Justin，我觉得你以前就在这份 newsletter 里介绍过做的事情完全一样的 tools。你没想错；[analytics](https://technically.dev/universe/analytics) 领域相当拥挤，有数百种 overlapping tools。而 marketing websites 上的描述不够具体，只会让这个问题更加严重。

你能 use Alteryx 来替代 Looker 吗？大概可以。如果你正在 using Airflow，还需要 Alteryx 吗？也许吧。不是已经有大约 10 家 startups 在做 visual ML model builders 了吗？也确实如此。请自行 Analyze，风险自负。