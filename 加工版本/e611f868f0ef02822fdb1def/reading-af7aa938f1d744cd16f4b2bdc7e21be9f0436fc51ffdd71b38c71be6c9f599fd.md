# Modern Data Stack 是什么？

data teams 用来完成工作的一套新 tools。

## 简要概述（TL;DR）

[The Modern Data Stack](https://technically.dev/universe/the-modern-data-stack)™ (MDS) 是一套比较新的 tools，data teams 正在用它们来 collect、transform、explore 和 make use of 公司的 data。

-   虽然我们所熟悉的 data team 是一个相对较新的 concept，但 data-related software 和 stacks 已经有着丰富的历史
-   _较早的_ data stacks 大多 run 在 **[open source](https://technically.dev/universe/open-source)** data stores 上，hosted 于 **on premises**，而且需要大量 configuration 和 maintenance
-   _现代的_ data stack 侧重于 **speed 和 simplicity**：[serverless](https://technically.dev/universe/serverless) cloud data warehouses、易用的基于 [cloud](https://technically.dev/universe/cloud)\-的 SaaS tools，用于 modeling，以及与其他 tools 的 native integrations
-   MDS 因为逐渐变成一种**被过度使用的 marketing gimmick**，已经在 data community 中有点成了一个 meme

在这篇文章中，我们会拨开 marketing 的喧嚣，关注 MDS 中_真正重要_的东西、它如何帮助 data teams 更有效地工作，以及人们具体在使用哪些 tools 来做到这一点。

## data stack 究竟是什么？

Data teams 的存在，多多少少是为了在你的公司里 build knowledge。他们的工作是弄清 business 正在发生什么、接下来可能发生什么，以及这些 information 如何帮助 Product、Marketing 和 Sales 等 teams 赚更多的钱之类的。因此，我们谈论 **data stack** 时，指的就是这些 teams 用来完成工作的 tools。

对 data stack 进行 cut 的方式有无数种，但一般来说，它会归入几个 categories：

-   用于从 data 被 generated 的地方 **pull in data** 的东西
-   用于 **store** 你的 data 的地方
-   用于 **transform** 你的 data 的东西
-   用于 **visualize and analyze** 你的 data 的东西

没错，原来像[能帮我 pull 上个月的 revenue 吗](https://motifanalytics.medium.com/why-cant-you-pull-data-real-quick-318f90024712)这样的“简单问题”，背后涉及许多安排。

#### 🔍 深入了解

想更深入地了解 data teams 在其 data stacks 中使用的具体 tools，请看我们这里的文章“What Your Data Team Is Using（你的 Data Team 在用什么）”。

让我们再逐一细看。

### 1) 用于从 data 被 generated 的地方 pull in data 的东西

当你想 analyze data 时，遇到的第 1 个问题就是找不到 data。通常，像“_我们这个月的 revenue 是多少？_”这样的 [analytics](https://technically.dev/universe/analytics) 问题，需要 integrating 来自多个 sources 的 data——在我们的例子中，可能就是 Stripe 和包含 user information 的 [production database](https://technically.dev/universe/production-database)。更普遍地说，重要的 data 会在公司可能使用的许多 tools 中被 generated：

-   Salesforce
-   Hubspot
-   Stripe
-   Facebook Ads
-   Zendesk
-   ……你明白我的意思

当你使用这些 tools 来 categorize 一个 lead 或回答一个 support question 时，就在 generating data，这些 data 位于 SaaS provider 拥有的一个 [database](https://technically.dev/universe/database) 中。而要将这些 data _与其他 data 一起_ analyze，你就需要把它们从那里取出，放入你的 [data warehouse](https://technically.dev/universe/data-warehouse)。你的公司的 application 很可能也在 generating data——比如你的 users 是谁，以及他们正在做什么——你也会希望把这些 data 放进去。

### 2) 用于 store 你的 data 的地方

你需要一个地方来放我们一直在谈论的那些不错且有用的 data。这里的简单答案是 database：但究竟是哪一种 database？一般来说有两个 categories：

-   [**OLTP**](https://technically.dev/posts/the-details-production-databases) [**databases**](https://technically.dev/posts/the-details-production-databases)：为 _applications_ 而设计，用于 small 和 quick queries
-   [**OLAP databases**](https://technically.dev/posts/whats-a-data-warehouse)：为 _analytics_ 而设计，用于 long 和 multidimensional queries

你不会想为 application 和 analytics 使用相同 type 的 database，因为两者的 queries 差别很大。Special purpose analytics databases 帮助 data teams 更 faster、更 efficiently 地 run 他们的 queries，而不必担心会 impacting 公司所销售的任何 application。

你可能熟悉“data warehouse”——一种正在变得越来越 standard 的 OLAP database。不过，我们先别讲得太超前。

### 3) 用于 transform 你的 data 的东西

你从 systems 中 pulling in 的 data，很少（也就是说：从不）恰好处于你想要的 format。以下摘自 [Technically 关于 ETL 的文章](https://technically.dev/posts/whats-etl)：

> _一个典型的 transform workflow 可能是这样的：从“order\_value” column 中 Remove dollar signs（clean）→用“anonymous”来 Fill in“username” column 中的 missing values（clean）→按月 Aggregate orders（transform）→_ _将 order data Join 到 user data，以获取 shipping location（transform）_ _典型的 _[ETL](https://technically.dev/universe/etl)_ workflows 对每个 dataset 都可能有几十甚至几百个这样的 transformations。_

你可以用 [SQL](https://technically.dev/universe/sql)、Python 或任何其他 language 来 transform 你的 data——不过，无论使用什么，你都需要某种 system 和 [server](https://technically.dev/universe/server) 来 running 这些东西、在它 fails 时通知你、进行 [debugging](https://technically.dev/universe/debugging)，等等。

### 4) 用于 visualize and analyze 你的 data 的东西

一旦你的 data 处于所需的 format 和地方，就该 analyze 它们了。analysis 有许多不同的 _types_：

-   进行 Exploratory、open ended analysis
-   进行 Ad hoc question answering（“能帮我按这种方式 cut the data 吗？”）
-   使用 Dashboards 并进行 regular reporting
-   进行 Building ML models
-   进行 Building data apps

每一种都需要某种程度的 specialized tooling，或者至少能从中受益。Data Scientists 需要一个地方来 write one off SQL queries，但也需要一个地方来 build 和 maintain charts；这个地方又可能不同于他们 share experiment results 的地方，诸如此类。

上述所需的所有 tools（或许再加上其他一些）的总和，就构成了 **data stack**。

## 旧的（legacy）data stack

谈论一个 _modern_ data stack，就意味着存在一个旧的 data stack。通常，steps 是一样的，但 tools 不同。以下是几个亮点（或槽点，取决于你当时是否亲历过）：

-   **Oracle** – 用于 storing 和 moving data
-   **Teradata** – 一种 on-premise data warehouse
-   **Hadoop** – 一套用于 storying 和 querying large datasets 的 tech
-   **Trifacta** – [ETL](https://technically.dev/universe/etl) tool \[1\] 感谢 Technically 的读者 Ashwin 指出，过去 Trifacta 特意以 \*circumventing\* legacy ETL tools 来宣传自己。如今，我认为 ETL 的含义已经宽泛、宽松得多，把 Trifacta 的主要 value prop——“data prep”——归入其中也合情合理
-   **Informatica** – ETL tool（ETL 工具）

除了 Oracle，你可能没听说过这些 tools 中的任何一个。如果你听说过，那么你要么是一位资历古老的 data scientist，要么是某个古老 data team 心怀不满的前 stakeholder，或者更糟，是一位 equity research analyst。

#### 🖇 职场示例

如果你想了解我们在这里说的都是些什么样的公司……Teradata 的网站上有整整一个页面，专门罗列关于其 40 年历史的新闻标题。下面这条来自 2019 的标题，尤其深思熟虑、切合实际：“Teradata 庆祝 40 年来持续带来 technology innovation。”真是扣人心弦。

总之，这些 tools 有几个共同特点：

-   **On premise**：这些 tools 是你在自己的 data center 中 set up 和 run 的 software，而不是通过 internet 来 accessing
-   [Open source](https://technically.dev/universe/open-source)**（算是吧）**：Hadoop 是 open source，而且在 2006-2015 期间曾是 data 的主要 building blocks 之一（安息吧）
-   **Highly complex**：把这些 tools set up 和 configured 好，实在很折腾

这些特点又涉及另一个重要特点：_真正的_ analytics 主要是那些有大量 resources 可以投入 data 的较大 enterprises 才能享有的。想想 banks、insurance companies 等等。而且，那大多还是 cloud 真正出现之前的事……这就说到了 modern data stack。

## modern data stack：一切围绕 cloud

modern data stack 基本上只是把 cloud philosophy applied 到了 data stack 上。公司不再使用 large、highly configurable、on premise software，而是开始使用 cloud-based、容易上手、更加 opinionated 的 software。modern data stack 中的 tools 具有以下特点：

-   **Cloud first** – 你的 data 存放在 cloud 中别人的 servers 上；无需 manage 自己的 servers，也不用处理 upgrades 等等
-   **Simple** – products 的设计让人能够快速上手，并且只 require minimal configuration；你应该坐下来一次就能把东西弄到 working 的状态

值得指出的是，旧 data stack 并不是因为有人_想要_它难用才变得难用的：只是 technology 已经 progressed 了，而且进步很大。

那么，这一切在实际中意味着什么？让我们再看一遍 data stack 的 4 个组成部分：

### 1) 用于从 data 的 generated 之处 pull in data 的东西

[Fivetran](https://www.fivetran.com/) 是这里的经典选择，而它的 open source competitor [Airbyte](https://airbyte.com/) 正在崭露头角。使用 Fivetran 时，你只需 connect 你的 source（比如 Stripe）和 destination（比如你的 data warehouse），然后 set up 你的 syncs。你可以 configure 让 data 多久 get moved 一次、要 keep 和 throw out 哪些内容，甚至可以 configure 出问题时的 alerts。

![salesforce connection details](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/e611f868f0ef02822fdb1def/media/75a7de7a989604662e555d8c525edd4df884710c-2048x926.png>)

Fivetran 完全是 cloud based，这意味着你不需要为了这些 data moving 而 set up 或 manage servers。Airbyte 可以在 on premises [deployed](https://technically.dev/universe/deploy)，但也有可付费使用的 cloud 选项。

### 2) 一个用来 store 你的 data 的地方

Oracle 和 Teradata 的时代已经过去：在 modern data stack 中，teams 使用 cloud based data warehouses。引用[Technically 关于 data warehouse 细节的文章](https://technically.dev/posts/the-details-data-warehouses)：

> __Snowflake_ 在 enterprise adoption 方面大概处于领先地位（根据我非常科学的猜测）。它的 basic _[UI](https://technically.dev/universe/ui)_ 是这样的：_Snowflake_ 的亮点（即它的独特之处）包括：对 diverse file types 的 Support（Parquet、Avro，以及其他随意起的名字）High quality permissioning 和 data sharing capabilitiesCredits-based pricing model，按 _[query](https://technically.dev/universe/query)_ run time charging_

上手 Snowflake 真的就和在它的网站上注册一样简单——不需要 [infrastructure](https://technically.dev/universe/infrastructure)。你还会得到一个不错的 query UI，因此可以在 browser 中 write SQL。一切都被设计得 powerful，同时又容易上手。

_图片来源：Carto_

![snowflake sql query](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/e611f868f0ef02822fdb1def/media/f622e4e1507e0f0a6e402d74d49ccd8f0edf1c81-1100x632.png>)

除了 Snowflake，[BigQuery](https://cloud.google.com/bigquery) 和 [Redshift](https://aws.amazon.com/redshift/) 也很受欢迎。之前围绕[将 data lakes 用作 data warehouses](https://technically.dev/posts/whats-a-data-lake) 曾有过一番热闹，但如今那股炒作似乎正在消退。

### 3) 用于 transform 你的 data 的东西

[dbt](https://technically.dev/posts/what-does-dbt-do)，就它了。

说到这里，如果你们有人正想多写点东西，我最近[在他们的会议上做了一场演讲](https://www.youtube.com/watch?v=_Qx8PYrVFNU)，讲的是如何写出更好的博客文章。

### 4) 用于 visualize 和 analyze 你的 data 的东西

这里可说的太多了，也有许多旧 BI tools 留下的 legacy baggage。只需说，有无数种方法可以 analyze 和 chart 你的 data。我个人最喜欢的是 [Hex](https://hex.tech/)——和 modern data stack 中的其他 tools 一样，它是 cloud based，而且极其容易上手。

![querying writing python](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/e611f868f0ef02822fdb1def/media/f88a5f19f0b254a73d44e7d950b710b80c99fa4f-1491x846.gif>)

你会得到一个用于 querying 和 writing Python 的 UI、通过 comments 和 multiplayer 进行的 collaboration、漂亮的 charts，以及更多功能。

\---

**所以，总结一下**：modern data stack 是新一波 tools，它把 analytics moves 到 cloud，并且 focuses on simple、intuitive interfaces。

不过，新旧之间的界限很模糊，而且所谓 modern stack 中的_许多_公司一直都_过分_滥用这个词：只要搜索“modern data stack”，你就会看到数量惊人的垃圾内容和数不清的 Google 广告。朋友们，保持警惕。下次见。