# 什么是 Reverse ETL？

data 如何从你的 warehouse 进入需要它的 tools。

## 简要概括（TL;DR）

[Reverse ETL](https://technically.dev/universe/reverse-etl) 是将 data _从_你的 [data warehouse](https://technically.dev/universe/data-warehouse) syncing _到_ Salesforce 和 Hubspot 等 business tools 的 process。

-   Data teams 将时间花在把 data organizing 到一个 **centralized warehouse** 中
-   不过，sales 和 marketing 等 operational teams 才是那些**需要在日常 SaaS tools 中 use 这些 data** 的人
-   Reverse ETL 是**将 data 从 warehouse moving 到那些 tools 中**的 process，让 operational teams 能够据此 take action
-   它之所以叫 reverse ETL，是因为 data 正在 **_leaving_** **这个 warehouse**

随着所谓的“modern data stack”围绕 centralized [cloud](https://technically.dev/universe/cloud) warehouses 逐渐 consolidated——例如 [Snowflake](https://www.snowflake.com/) 和 [BigQuery](https://cloud.google.com/bigquery)——将这些 data reverse ETL-ing 到 SaaS tools 中的 process 已变得更加容易，而 [Census](https://www.getcensus.com/) 等 tools 则将其作为一种简单的 SaaS service 提供。

## warehouse 中有哪些类型的 data？

reverse ETL 中令人困惑的一点，是要理解 data warehouse _中_究竟有什么，以及这些内容来自哪里。若想回顾 data warehouses 是什么，可以看看[这里原来的 Technically 文章](https://technically.dev/posts/whats-a-data-warehouse)。每个 warehouse setup 都不同，但你应该能看到以下内容的某种组合：

### User data（用户数据）

每个 app 都有一个 `users` table，位于其 [production database](https://technically.dev/posts/the-details-production-databases) 中，而这通常构成你在 warehouse 中拥有的、关于你的 `users` 的那类 data 的基础。常见的 attributes 包括 user 何时 signed up、他们的 email address、姓名、就职的 company，有时也包括 high level activity data，例如他们上次 signed in 的时间。

### Product usage data（产品使用数据）

`users` 在你的 tool 中做了什么，是你能够 capture 的最有价值的一类 [analytics](https://technically.dev/universe/analytics) data。Teams 往往以 **events** 的形式 track 这些情况。为你的 app 提供支持的 code 会在每次 user clicks 某个特定 button、navigates 到某个特定 page，或在 product 中做了任何值得注意的事情时，records 一个“event”；这些 events 随后会被 sent 到 data warehouse，供以后 analysis。你可以将这些 data roll up，来回答诸如你的 `users` 中有多少 percentage tried 某个特定 feature 之类的问题。

### Marketing 和 attribution data（营销与归因数据）

与 product events 类似，data teams 会 collect 相关 information，包括 `users` visit 哪些 website pages、什么 source 将他们 referred 到这个 site（podcast sponsorship？Google Search？），以及他们在 signing up 前经过 marketing materials 的“journey”。这有助于 marketing teams 理解哪些 channels 正在 performing well，以及应当在哪里 allocate spend。

### Payment 和 billing data（支付与计费数据）

关于 `users` 和 teams 使用哪些 plans 的 Data——以及他们每月 paying 多少——有助于 teams 理解 revenue 来自哪里，以及它可能与什么 activity tied to。其中一部分来自你自己的 systems，另一部分来自 payment [APIs](https://technically.dev/posts/whats-an-api)，例如 [Stripe](https://technically.dev/posts/what-does-stripe-do)。

\---

无论我们谈论哪种 data，它们都会通过 [ETL](https://technically.dev/universe/etl)（或 ELT）_进入_ warehouse；这个 process，[Technically 已在这里详细介绍过](https://technically.dev/posts/whats-etl)。Data teams 将时间花在获取 source data、对其 modeling 以使其可用于 analytics，以及将其 depositing 到 data warehouse 中。让 data 以有用的 format 进入 warehouse，是 data team 的关键职责之一！

但 **reverse ETL** 恰好相反：让它_离开_ warehouse，并_进入_你所在 team 的 SaaS tools。

## Data 需要处于 context 中

Companies 在 operationally 运作时，依靠的是某种[拼凑起来的组合](https://future.a16z.com/excel-in-tech-without-learning-to-code/)，其中包含各种 SaaS tools。每个 team 使用不同的 tools，但共同点是一样的：它们都需要 user 和 activity data 才能发挥作用。我们先来看几个例子：

### Sales（销售）

大多数 sales teams 将 [Salesforce](https://www.salesforce.com/) 用作他们的 system of record 和 operations 的 central hub。Salesforce 会 tracks 你所有的 open opportunities 和 accounts，让你可以在 stages 之间 move companies（例如 prospect → customer），automatically pulls in email data，并让 teams 能够 build pipeline reports……你在其中能做的事情很多。

### Marketing（营销）

Marketing teams 也使用 CRM：通常是 [Hubspot](https://www.hubspot.com/) 或 [Marketo](https://www.marketo.com/)。这些 tools 让 teams 能够 track 他们所有的 leads，将它们 organize 成 groups，并根据 triggers 在特定时间 send targeted email campaigns。如果你曾为某个 product signed up，并在一天后收到 welcome email，那很可能就是使用这些 tools 中的某一个 sent 的。

### Support（客户支持）

Support teams 使用 [Intercom](https://www.intercom.com/) 和 [Zendesk](https://www.zendesk.com/) 等 tools，来 track 所有 open tickets 和 requests，并通过 email 或 chat 与 customers communicate。这些 tools 让 teams 能够 triage 并将 open tickets organize 到不同的 statuses，与其他 team members collaborate（例如 tag 一位可能知道答案的同事），以及 send CSAT surveys 等。

尽管所有这些 tools 都会 generate 和 manage 自己的 data，但当你能够从 data warehouse 中 pull in 关于你的 `users` 的 external data 时，它们就会变得有用得多。回到我们的例子：

**Sales** – product usage data（销售——产品使用数据）

-   例如，这个 user 在 product 中花了多少时间？他们 used 了哪些 features？有多少 team members 是 active 的？
-   有助于 qualify prospects，并更有效地 allocate time

**Marketing** – demographic data（营销——人口统计数据）

-   例如，这家 company 有多少 employees？他们 signed up 时，说自己打算将 product 用于什么？
-   有助于 build 有用的 groups，并开展 target messaging / drip campaigns

**Support** – payment data（客户支持——支付数据）

-   例如，这位 customer 使用什么 plan？他们 paying 多久了？这个 account 有多 large？
-   有助于为更 mission critical 的 accounts prioritize support

这些只是举例：teams 会发挥创意，你永远不知道哪些类型的 data 会在不同 contexts 中变得有价值。重要的是，data 需要_处于_ team 用来采取 **action** 的那个 tool 中。

## Reverse ETL 如何 works

现在，你已经知道 warehouse 中通常有哪些 data，也知道能够将这些 data 从 warehouse 中取出并送入你团队的 operational SaaS tools 很重要。**Reverse ETL** 就是实现这一点的 process。换一种理解方式，Reverse ETL 让你能够 operationalize 你的 data，这不过是换个花哨的说法：你确实可以将 data 用于日常的 actions 和 decisions，而不是把它送入一个几周后就会 stale 的 dashboard。

### SaaS tools 有你可以使用的 databases

前面提到的所有 tools——Salesforce、Hubspot 等——都允许你向它们 send data，它们会为你 store 这些 data，并在 tool 的 [UI](https://technically.dev/universe/ui) 中 surface 这些 data。它们通常通过一组 [APIs](https://technically.dev/posts/whats-an-api) 来 expose 这项 functionality——例如 [Salesforce 的这一个](https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/custom_fields.htm)。一旦将 data 送入，你在使用 tool 时就能在 context 中看到它。下面是 Intercom 中的一个 example，你会在与 user 的 support conversation 旁边看到它：

![company id](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e4950d49cabf82ee4807b154/media/3e3ca745823e21fafdd675e0403db0314e9dcc52-672x346.png>)

无论是谁 set up 了这些内容，他都在 pulling 关于这家公司的 internal ID、team size、monthly spend（他们什么也没花！）以及 website 的 data，而 website 也未知。他们使用 Intercom 的 [API](https://technically.dev/universe/api) 将这些 data 送入 Intercom 的 systems，现在便可以在使用 tool 的同时使用它。你在这里看到的 data，是通过 Reverse ETL 到达当前位置的。

### 第一波：从零开始 build reverse ETL

直到不久前，最先进的做法仍然是 manually 做 reverse ETL。要实际将 data 从你的 warehouse 送入 SaaS tools，你需要 set up 某种 recurring job，让它 pulls 出 data，并使用 SaaS tool 的 APIs 将 data 送入它们的 systems。APIs 会要求 data 符合特定的 format，因此你很可能需要在传送途中 transform 它。你还需要 set up reporting 和 retry scheme，以应对 errors，因为 errors 总会发生。

#### 🔍 深入了解

从零开始 building reverse ETL pipelines 的 process，实际上与从零开始 [building normal ETL pipelines](https://technically.dev/posts/the-details-etl)、以便将 data 送入你的 warehouse _之中_非常相似。这里更让人烦恼的是，每个 destination——也就是你的 SaaS tools 的 APIs——都要求 data 采用略有不同的 formats 和 configurations，这意味着每条 pipeline 都需要被 customized。

如果我的措辞还没说清楚，这事确实挺他妈麻烦的，尤其是 APIs 和 formats 还会随时间变化。几年前，专门为此打造的 tools 开始出现，让事情变得容易一些。

### 第二波：专为 reverse ETL 打造的 SaaS

如今，你可以相当轻松地使用 [Census](https://www.getcensus.com/) 或 [Hightouch](https://hightouch.io/) 这样的 tools 来替你做 reverse ETL——你只需要预先做一点 configuration。这些 tools 会 connect 到你的 **sources**（data warehouse 等）和 **destinations**（Salesforce、Hubspot 等），让你能够使用 [SQL](https://technically.dev/universe/sql)，轻松地在它们之间 move data。你还可以 create [models](https://docs.getcensus.com/basics/core-concept#building-models)，用来 organize 你的 data，并将它准备成你的 tools 希望 intake 的 format。

一个常见的 use case 可能是每天一次，将你的 marketing attribution data 从 warehouse sync 到 Hubspot。Census 会让你 schedule 这次 sync，在有需要时提前 transform 这些 data，并向你展示每次 sync 情况的 history：

![sync history failed](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e4950d49cabf82ee4807b154/media/c6b07b19c1afa2034e889d41d122423a73039efd-1842x624.png>)

在幕后，它们负责对你的 warehouse running queries、即时 transforming 这些 data，并 hitting 你的 SaaS tools 的 APIs，以定期 insert 和 update 你想要的 data。

## 延伸阅读

-   Census’s [explainer on Reverse ETL](https://blog.getcensus.com/what-is-reverse-etl/)
-   A [roundup of Reverse ETL tools](https://blog.panoply.io/best-reverse-etl-tools)
-   Benn Stancil’s post about [the warehouse as a platform](https://benn.substack.com/p/entity-layer)