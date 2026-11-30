# Product analytics 与 data warehouse

为什么 Mixpanel 这样的 product analytics tools 正在关注 warehouse。

## TL;DR（简要概述）

多年来，[data warehouse](https://technically.dev/universe/data-warehouse) 一直在逐渐成为 organizations 用来 store 和 use 其 data 的_那个_ central place。然而，在很长一段时间里，[product analytics](https://technically.dev/universe/product-analytics) tools 始终避开 data warehouse，转而使用 clickstream event data；但情况正在改变！

-   **Product analytics** 是 analytics universe 中最重要的 subsets 之一：公司需要了解其 users 的情况，才能做出改进
-   Mixpanel 和 Amplitude 这样的 product analytics tools 已形成一个**相当成熟的生态**（有些公司甚至已经上市）
-   过去，这些 product analytics tools 一直通过 **clickstream data** 运作，也就是直接来自你的 app 的 events 和 logs
-   但 **data warehouse** 正越来越多地成为公司及其 data 的 data operations 中心（以及 source of truth）

随着 [data warehouse](https://technically.dev/posts/whats-a-data-warehouse) 的核心地位日益稳固，我们开始看到 product analytics tools 为抢占先机而转变：[Mixpanel 的新发布](https://mixpanel.com/releases/data-warehouse-connectors/?utm_source=technically&utm_medium=paidsponsorship&utm_campaign=warehouse-connectors&utm_content=technically-newsletter)允许你将 data warehouse 中的 data 引入 tool，与 clickstream data 一起使用。因此，我们将拉远视角，介绍这意味着什么、为什么理解这一点很重要，以及它对 product analytics（乃至整个 analytics）意味着什么。

## 基本背景：product analytics 是什么，为什么它很重要

我们[以前介绍过 product analytics](https://technically.dev/posts/how-do-product-analytics-work)：它的核心就是帮助 product teams（实际上，也包括你公司里的任何人）理解 users 在你的 product 中做些什么。但实际上，它的重要性远不止于此。

好的 product [analytics](https://technically.dev/universe/analytics) 通常从一个问题开始。有些问题可能很具体：

-   我们的 users 中，有多少 percentage 正在 utilizing 这个新的 feature？
-   users 会 engage with 我们的 onboarding screen，还是直接 skip 它？
-   真的有人 use 那个新的 dropdown 吗？

但有些问题可能很宽泛：

-   我们最 popular 的 features 是哪些？
-   users 觉得哪些 screens 令人困惑？

这类问题是 [PM 所做的工作](https://www.lennysnewsletter.com/p/the-top-5-things-pms-should-know)的根本。在完全不了解 users 实际如何 engage with 一个 product 的情况下尝试 improve 它，就像试图用伏特加调制尼格罗尼：这是徒劳的尝试，最终只会让你失望。你还可以做到更 granular：[A/B testing](https://read.technically.dev/p/technically-dispatch-what-is-ab-testing) 能为你提供极其具体的答案，回答那些过去的 PMs 梦寐以求想要解答的问题。

但这不只关乎 PMs。我们生活在一个 product centric 的世界：一家 product 烂透了的公司，靠一位富有个人魅力的 salesperson 请人打场高尔夫、单凭意志力就 close a deal 的日子，（大体上）已经过去了。无论是否采用 PLG，拥有出色的 product 都已成为 table stakes。因此，从某种意义上说，product analytics 实际上就是你整个公司的 analytics。它的范围和重要性，远远超出了“我们 PMs 查看的一些 numbers”。

这些 product analytics 问题的答案汇总起来，有时会被 organized 成 funnels。一个 funnel 就像是你希望 users 经历的 journey 的一种（非常）reductive view。它有几个 stages，你期望 users 逐一经历，并希望（🤞）他们一路走到最底端。

![website conversion funnel](<media/48c1b2d2ee12bdb11227baeb9a29258db18fe1dc-1193x745.png>)

那么，这些问题的答案，以及那个 funnel 中的 numbers，究竟从哪里来？

## Product analytics tools 是依靠 clickstream data 发展起来的

要理解 product 问题如何得到解答，我们必须先稍微绕个弯，学习一下 **clickstream data**。Clickstream data 就是 users 进行操作时，你的 product 所 generates 的全部 _events_。例如：

-   Page views（页面浏览）
-   Button clicks（按钮点击）
-   Dropdown selections（下拉选项选择）
-   将某个东西 Dragging 到各处……
-   ……人们在你的 product 中做的任何事情

每当一个 user 做出其中某项操作时，假设你的 engineers 已正确完成设置，就会 generated 一批 data，记录是谁执行了这个 event、它是什么，以及任何 relevant context。如果你使用 [Segment](https://technically.dev/posts/what-does-segment-do) 这样的 tool 来 send 这些 events，那么，每次 user 对其 profile 执行 saves changes 时 fires 的一个 sample event，可能如下所示：

```
analytics.track(  {    event_name: "save_changes_button_clicked",    timestamp: "2022-03-09 23:45:33",    context_page: "/profile/edit",    user_id: "239hg72eyrhdaadgdg99277hd7ve88d"  })
```

在大多数情况下，这些 events 中任何一个 \_individual \_event 基本都没什么用。但把它们拼在一起，你就能理解 users 在你的 product 中倾向于做什么，以及为什么这样做。不过，它们的数量极其庞大，你需要对它们进行 sift through 和 aggregate，它们才能具有意义。

从某种意义上说，你可以把 clickstream data 看作我们这个故事中与 data warehouse 截然不同的角色。warehouse 是 data teams 将这些 events organize 成有意义的 information，并将其与 [Stripe](https://technically.dev/posts/what-does-stripe-do)、Salesforce 等 tools 中的 data 进行 combine 的地方。在 warehouse 中，一切都经过精心整理，干净整齐。Clickstream events 则像是一种 lower level、更加 product-specific 的视角。

## Product analytics 正在转向 data warehouse

过去，product analytics tools 一直**主要基于 clickstream data** 来 built。它们与 data warehouse 并没有多少 integrate，而是对你发送给它们的 raw events 进行_它们自己的_ aggregation、calculation 和 manipulation。

但为什么呢？为什么你会想使用 raw clickstream data，_在你自己的 tool 中_费力弄清它的含义，而不是使用 data team \_已经 \_curated 好的、data warehouse 中整洁的 clean tables 呢？有两个原因：

1.  **这个 **[cloud](https://technically.dev/universe/cloud)** data warehouse 是相对较新的事物**

这就用得上前面那段历史介绍了。**Data warehouses 并非一直都是这样的！** Mixpanel 创立于 2009，比 [Snowflake](https://technically.dev/posts/what-does-snowflake-do) 早 3 年。大多数 product analytics tools 成长的那个年代，很少有公司拥有 [cloud](https://technically.dev/universe/cloud)\-ready data warehouses，里面装满 pristine、comprehensive 且易于 [query](https://technically.dev/universe/query) 的 data。它们是 heavy、slow、[on-premises](https://technically.dev/posts/whats-cloud) 的，主要属于那些具有重大 analytics use cases 的较大公司的领域。你不可能只用几个步骤就“与它们 integrate”。因此，product analytics tools 转而直接找上了源头。

2.  **你在 aggregate 时会 lose fidelity**

当 data teams 在 warehouse 中对 events data 进行那些出色的 rolling up 时，你必然会 lose events 所提供的 granularity。回到前面那个“save changes”的例子：如果 data team 将那个 event rolls up 成一个 aggregate，counts 每天有多少 users 对其 profile 执行 save changes，你就会得到如下这样一个整洁、易于 read 和 query 的 table：

datecount\_users\_saved\_changes03-21-24344503-22-243467

但如果你有一个更 **deeper** 的问题呢？例如，这种情况在一天中的什么时间发生得最多，哪些 types 的 users 倾向于进行 profile changes，等等——你会在 aggregation 中 lose 那种 fidelity。Product analytics tools 的核心就是让你能够 dive deep，真正 investigate 你的 data；如果它们_只_使用 warehouse 中的 aggregated data，那它们根本就不会有多大用处。

所以，足以说明，product analytics tools 从第 1 天起就没有采用 warehouse-native，是有充分理由的。但如今 cloud data warehouses 已成为 standard，未来又会是什么样呢？

### 将 data warehouse 与 clickstream 进行 Combining，以实现 maximum profit

这正是 Mixpanel 这次新发布发挥作用的地方，也是它如此有趣的原因。如果你能把 warehouse 中 data 的 rigor 和 breadth，与 clickstream data 的 granularity 和 depth 进行 **combine**，会怎么样？

那些优质的 warehouse data 能帮助你将 users 的行为 tie 到 business impact，避免 clickstream events 带来的 messy data issues，并且总体上更快地得到答案。你可以 bring in 不像 stream 那样运作的 data，例如 Salesforce 中的 revenue、CRM 中的 stages，或 AdWords 中的 ad spend。Mixpanel 的 product 叫作 [Warehouse Connectors](https://mixpanel.com/releases/data-warehouse-connectors/?utm_source=technically&utm_medium=paidsponsorship&utm_campaign=warehouse-connectors&utm_content=technically-newsletter)，它做的正是这件事。

这表面上可能看起来很简单，但实际上需要一些巧妙的 engineering 手段。由于 warehouse 中的 data 不断 changing——这与 immutable clickstream events 截然相反——Mixpanel developed 了一种名为 [Mirror](https://mixpanel.com/blog/mirror-product-analytics-data-warehouse-sync/?utm_source=technically&utm_medium=paidsponsorship&utm_campaign=warehouse-connectors&utm_content=technically-newsletter) 的 technology，能够 automatically captures 在 warehouse 中发生的任何 data changes。确实很巧妙。

下面是一个 graph 的例子，只有当你将 clickstream data（users viewing videos）与 data warehouse data（来自 Intercom 这类 support desk 的 tickets）进行 combine 时，你才能 build 这样的 graph：

![support tickets video](<media/cd71ef2f955dd6b34255a63d88f8bbe239c6dea5-2048x1121.png>)

这张 chart 背后幸运的 data team 可以满怀热情地建议：制作更多有帮助的 videos，将有助于 reduce support team 的 load。

### 这一切将走向何方

我们当中经验丰富的 data users 会敏锐地注意到，随着 Mixpanel 这样的 product analytics tools 开始 integrate 来自 warehouse 的 data，product analytics 与 BI 之间曾经清晰的界限开始模糊。Snowflake 一直在大力推动将 warehouse 作为 platform 的理念：它不只是一个 **store** data 的地方，而是你所有 data workloads 的某种“[operating system](https://technically.dev/universe/operating-system)”。此外，陪伴我成长的两大 BI tools——[Tableau](https://www.tableau.com/) 和 [Looker](https://cloud.google.com/looker)——都已被更大的公司 acquired。

那么，什么是 product analytics，什么是 BI，又什么是 warehouse？这一切是否会 consolidate 到少数几个 tools 中？Mixpanel 这样的 product analytics tools 会不会成为公司进行所有 reporting 和 investigation 的_那个_地方？我们只能拭目以待。