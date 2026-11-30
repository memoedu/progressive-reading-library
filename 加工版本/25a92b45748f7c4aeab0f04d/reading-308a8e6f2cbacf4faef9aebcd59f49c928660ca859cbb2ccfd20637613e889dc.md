# Segment 是做什么的？

Segment 帮助 teams track 他们的 product 和 marketing data，并将其 send 到需要接收它的任何 tools。

## 简而言之

Segment 是一个用于你的 customer data 的 **routing platform**（他们称之为“customer data platform”）。Engineering 和 data teams 使用 Segment 来：

-   每当他们的 customers 在 product 中 take actions 时，就 **Fire events**（例如 page viewed）
-   在 standard sources 之间 **Move data**，例如从 Mixpanel 到 Salesforce
-   通过单个“persona”来 **Manage customer profiles**，并 on the fly **transform data**

如果这些要点看起来彼此毫无关系，那你确实看出了问题——Segment 真的很难解释，因为它把许多事情放在一起做，而在你分别理解它们之前，整体是讲不通的。这也就是为什么，一般来说，很少有 non-developers 真正理解 Segment 是做什么的。

## managing customer data 的种种艰辛

如今，Companies 围绕着 data 运转（这还用说），而这些 data 大多以 **customer** 为中心。他们是谁？他们如何与 product interacting？我们是如何 acquire 他们的，又花了多少 cost？事实上，可以说 data science 和 [analytics](https://technically.dev/universe/analytics) 的全部意义，就是理解你的 customers。但就像 data 领域里的任何事情一样，做起来既困难又烦人！

### 1) Generating standardized data patterns 很难

Standard practice 是，每当 customer 在你的 site 或 product 上执行值得关注的 action 时，就 **fire an event**。举几个例子：

-   Visiting 你的 website
-   Signing up（注册）
-   向他们的 account 中 Adding 更多 users
-   Upgrading 他们的 billing plan

这些 events 都发生在你的 product 中，因此你需要 write custom code，获取 information（刚刚发生了什么），将其 wraps 到一个 data structure 中，再 sends 到它需要去的地方（例如 Salesforce、你的 [data warehouse](https://technically.dev/universe/data-warehouse) 等）。

让这件事格外困难的一点是 **associating anonymous sessions with authenticated users**。当有人第一次 visits 你的 site 时，你根本不知道他们是谁——如果他们最终 sign up 并向你提供 information，你就需要将这些 information _tie that back_ 到他们的 pre-signup activity，这样才能理解你是如何 acquire 你的 customers 的（例如，你的 site 上哪些 pages convert best）。

### 2) Customer data 来自许多 sources

你的 app 和 website 并不是唯一 generate customer data 的地方，也就是 generate 对你的 team 有用的、关于你的 customer 的 data 的地方。Stripe 在 generating 你的 billing data，Salesforce 在为你的 customers 如何与 Sales team interact 创建 data of record，而 Google Ads 则在 recording 你的 search ads 的 perform 情况。

要让这些 data 有用，就需要 (a) 通过 [ETL](https://technically.dev/posts/whats-etl) 将其 centralized 到一个 [data warehouse](https://technically.dev/posts/whats-a-data-warehouse) 中，以及 (b) 将其 pushed 到你的 team 需要 use 这些 data 的其他地方，既用于 operationally 的用途（我需要它来 make 这笔 sale！），也用于 analytically 的用途（我需要它来 answer 这个 question！）。于是就有了第 3 个问题。

### 3) Customer data 需要去往许多 sources

Analytics teams 需要将 customer data 放在一个 centralized warehouse 中，以便针对它 write 非常 fast 的 queries，并 answer CEO 提出的那些烦人的 questions。但他们并不是唯一需要这些 data 的 team——这些 data 也有 operational 的用途！

-   **Sales team** 需要知道他们的 leads 多久 using 一次 product（destination：[Salesforce](https://www.salesforce.com/)）
-   **Marketing team** 需要根据他们从哪个 source acquired users，来 target email campaigns（destination：[Marketo](https://au.marketo.com/) / [Hubspot](https://www.hubspot.com/) / [Customer.io](https://customer.io/)）
-   **Success team** 需要 proactively monitor top accounts，并查看他们的 product usage 是否正在 dwindling（destination：[Vitally](https://vitally.io/)）

亲自 Manually sending 这些 events，再将这些 data sources connecting 在一起，简直是噩梦中的噩梦。你需要 schedule jobs，让它们 run regularly；在它们（不可避免地）break 时 maintain 它们；每个 destination 都有 custom [schema](https://technically.dev/universe/schema)（例如 Marketo 中的 `email` 与 Salesforce 中的 `customer_email`），等等。你不会想做这些事的。你会辞职的。

\---

这就是 managing customer data 并从中获取价值所面临的 3 个根本挑战。而它们也正是 Segment 做得非常好的三件事。

## Segment 的 product：几件事

Segment 作为 product 的定位（以及他们向 enterprise buyers market 自己的方式）是一个 **Customer Data Platform**（CDP）。这听起来可能有些含糊，但现在你已经理解了 engineering teams 在 managing 他们的 customer data 时面临的所有问题，这个定位就开始说得通了——Segment 提供了一个能解决这些问题的 product，基本分为两类：

### 1) 一个 tracking library

Segment 的第一个“product”旨在解决第一个问题——从你的 product 中 fire events，以及 manage 你的 customers（和尚未成为 customers 的人）的 identities，是多么困难。这个 package 叫作 [Analytics.js](https://segment.com/docs/connections/sources/catalog/libraries/website/javascript/)，它是一个你可以在 application 中使用的 library，用来 fire standardized、clean 的 events，让它们直接进入 Segment 的 system（它也有其他 languages 的版本）。

对于 customer data 应该如何 structured，Segment 有一套严格的 **philosophy**，并将其 apply 在 Analytics.js 中。customer 的任何 action 都会被 classified 为[五种不同的 types](https://segment.com/docs/connections/sources/catalog/libraries/website/javascript/#basic-tracking-methods) 之一，而你需要为自己 fire 的每个 event 决定使用哪一种。如果你听到“identify calls”或“track calls”，很可能是有人在谈论 Segment。

Analytics.js 的 killer features 之一是，Segment [会负责 managing 你的 anonymous traffic](https://segment.com/docs/connections/sources/catalog/libraries/website/javascript/identity/)（也就是尚未为你的 product signed up 的 site visitors）。Segment 会处理向他们 allocating IDs 的过程，并在他们 sign up 后，将此前的“anonymous sessions”与如今的 authenticated user associating 起来。

#### 🔍 深入了解

为了绕过 ad blockers，一些公司会 create 自己的 tracking libraries，_然后_再把_那些_ events send 到 Segment。在这种情况下，你需要从零开始 build tracking，但你仍然可以从 Segment 用于 identify management 的 internal mechanics（就是前面那些讨厌的 anonymous users）及其 routing platform 中获益。

不过，Segment 真正有意思的部分是 routing platform，而这两样东西结合起来，威力十足。

### 2) 一个 routing system

Segment 提供了一项 service，让你无须 writing 任何 code，就能在 sources 和 destinations 之间 sync data。如果你通过 Analytics.js generating events，Segment 就会 ingests 它们，并让你按照 regular schedule，把它们 send 到你想要的任何 source——Salesforce、Marketo、S3，什么都行。它们还提供了非常好用的 tooling，用于在出问题时进行 [debugging](https://technically.dev/universe/debugging)、checking 哪些类型的 events 正在通过，以及 managing 你究竟想 sync 哪些 data、不想 sync 哪些 data。

你的 Segment dashboard 会 shows 这些 sources（你正在 creating 或 ingesting 的 data），以及你正在把它们 sending 到哪些 destinations：

![data flow diagram](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/25a92b45748f7c4aeab0f04d/media/74dde837bd596377c421eb860ba7dcf41ba11b0f-1634x1414.png>)

你可以 click 进入任何 source 或 destination，进一步了解它们是如何 connected 的，以及哪些 events 正在通过：

![source json data](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/25a92b45748f7c4aeab0f04d/media/ce64b18c22a4781e6ac1dae18dc5fa10474d5a3b-1089x912.png>)

我工作过的 3 家 startups 都用过 Segment，它是一个_棒极了_的 product。说实话，我真不知道没有它，我们要怎样维持运转——它节省的时间大概相当于一整个 data engineering team 的工作时间。

## 新的 product lines、pricing，以及结语

### 新的 product lines

过去几年，Segment 开始在上述两个核心 product 的基础上 releasing 新的 products。我还没有用过它们，不过这里列一下：

1.  [**Warehouses**](https://segment.com/product/warehouses/?ref=nav) 为你 automatically provision 和 manage 一个 data warehouse，并将你的 customer data 直接 syncs 到其中
2.  [**Personas**](https://segment.com/product/personas/) 让你在 Segment 中 pull together 你关于 single customer 的所有 data，以获得一个 centralized view / profile，你可以将其 export 到其他 tools
3.  [**Functions**](https://segment.com/product/connections/functions/) 让你在 data 正在 sources 之间 moving 时 execute code on the fly，这样你就可以 clean 和 prepare 它，而无须 build 单独的 [infrastructure](https://technically.dev/universe/infrastructure)

当你把 Segment 看作 manage 你的 customer data 的_那个_地方时，这些就都很合理了——只要能帮助你做到这一点，就都在考虑范围之内，无论它位于 stack 的哪个部分，也无论哪个 team 可能需要使用它。不过总体而言，它们还处于 adoption 的早期阶段。

### 定价 Pricing

有价值的 Products 往往很贵，Segment 也不例外（而且远远谈不上例外）。[它们有 3 种 basic plans](https://segment.com/pricing/)：free、team 和 business。大体上，你是按 **per MTU，也就是 monthly tracked user** 付费。一般来说，每月每 1K tracked users 需要支付 $10-$12，因此，如果每月有 50K 人 visiting 你的 site，你至少要支付 $500/mo。

### 结语

Segment [在这个周末 got acquired](https://segment.com/blog/segment-and-twilio/)，收购方是 [Twilio](https://www.twilio.com/)（market cap：$45B) for around $3B。这比 Segment 上一次 valuation 有 ~2x 的 markup，但仍然低得令人费解——大家对 Segment 的总体评价相当不错，很多人（包括我自己）原本都预期会有 $10B+ 的 outcome。不管怎样，这次 acquisition 从纸面上看似乎很合理，因为 Twilio 的核心是 **contacting 你的 customers**，而 Segment 的核心则是 managing 你关于他们的 data。

## 延伸阅读

-   You know who does a good job explaining Segment? [Segment](https://segment.com/docs/guides/)!
-   There are other tools that focus on moving data between standardized sources, like [Fivetran](https://fivetran.com/) (who, funny enough, has [a Segment integration](https://fivetran.com/connectors/segment))