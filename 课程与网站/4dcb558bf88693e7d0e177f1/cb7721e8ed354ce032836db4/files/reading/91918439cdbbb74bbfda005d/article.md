# product analytics 是如何运作的？

Product analytics 就是 teams 对其 product usage 的 data 进行 instrument 和 analyze 的方式。

Product analytics——这到底是什么鬼？为什么 Amplitude 是一家 public company？product managers 到底都在做什么？

这篇 Technically 文章将深入介绍 companies 如何 analyze 其 users 在 product 中的行为。我们将介绍 teams 想回答哪些问题、data 如何 generated 和 moved，以及有哪些 tools 能让事情变得简单。

#### 感谢我们的赞助商

本文由 PostHog 慷慨赞助，它是一个可以 self-host 的 open source product analytics platform。PostHog 在整个 stack 中为你提供帮助，从 instrumentation 到 exploration，而且可以说是完全免费。

## 一切都从 decision making 开始

product analytics 的奇妙世界始于知识，或者至少始于对知识那永恒却又转瞬即逝的渴望。Startups 和 large companies 都希望对其 users 如何使用 digital products 拥有 **visibility**。它们想了解这样一些事情：

-   我们最 popular 的 features 是哪些？
-   我们 website 上哪些 pages 的 convert 表现最好？
-   我们 product experience 的哪些部分令人困惑？
-   users 为完成某件事而采用的 common paths 有哪些？

掌握这些 information 后，product teams 就能对应该 **improving 和 building** 什么作出有依据的 decisions。这类 analytics 还能帮助 catch bugs：如果某天 visiting 某个 page 的 users 数量骤降，很可能是那个 page 出了问题，需要 fixing（或者你的 analytics 坏了 😏）。

### Product funnels（产品漏斗）

Product 和 growth teams 喜欢用 **funnel** 这个 concept 来 visualize 某个 user 在 product 中经过的 paths。funnel 的 top 更 wider——representing _很多人_都会执行的 actions，比如 visiting 一个 website；bottom 则更 narrower，representing _较少人_会执行的 actions，比如 signing up for 这个 product 并使用它。

![website conversion funnel](<media/e92a334ddbc9e26089239736cf92a73af96d420e-1193x745.png>)

funnel 的每个 stage（top 那个除外）都有一个 **conversion rate**，representing 上一个 bucket 中到达当前 step 的人数所占的 percentage。Teams 会尝试将自己的 conversion rates 与其他 products 进行 [benchmark](https://technically.dev/universe/benchmark)，以了解它们是否太 low（或者，希望是太 high）。

#### 🚨 容易混淆的地方

虽然它被称为 _product_ analytics，但这个领域与 _marketing_ data 之间存在界限模糊的 overlap。Growth funnels 可以包含 website visits 的 data，以及哪些 sources（referrals、organic search 等）在 driving quality leads。由谁负责使用这些 data，各处有所不同；所以，如果你在本文中看到 traffic-related information——也就是你通常会认为属于 marketing 的内容——不要惊讶。

### User research 与 session recording

Numbers 能帮助 product teams 了解 users 在 product 中究竟在做什么，但作用终究有限。有时，你就是需要亲眼**看到**他们如何 navigate，以及如何完成 tasks。传统上，**user research** teams 会找到 prospective 或 existing users，实际 observe 他们在你的 app 中完成 common tasks。例如，Microsoft 的 user research team 可能会付钱邀请 users 参加一项 study，并让他们在 Excel 中 build 一个 basic financial model；他们会密切注意 users 究竟做了什么，以及遇到了哪些问题。

近些年，像 [FullStory](https://www.fullstory.com/) 这样的 tools 出现了，让 teams 能够真正 **record** users 日常在 product 中的行为，使这一切容易了许多。稍后会进一步介绍这些 tools。

## 这一切在底层是如何运作的

和所有涉及 data 的事情一样，要为 company 准备好 data，以便_回答_ product teams 的所有问题，真是件麻烦得要命的事。你需要 instrument 你的 product，以“record” users 的行为，将这些 data 放入 warehouse，把它 transform 成对 analysis 有用的 format，然后 build 能提供所需 information 的 visualizations。

本节将逐步介绍这是如何做到的，下一节则会介绍一些较新的 tools，它们正在让事情比过去更容易。

_注：如今大多数 tech companies 都在使用 event-driven architectures，就像我们即将介绍的这种。不过，也存在其他更糟糕的做法。_

### 对 product 进行 Instrumenting

第一步是实际 create data。这做起来相当简单，尽管需要 custom：每当某个 user 在 product 中做了什么，你只需 send 一个所谓的 **event**。假设我们想 record 每次 user 在 editing 自己的 profile 时 clicks “save changes” button 的情况。我们就会 fire 一个这样的 event：

```
analytics.track(  {    event_name: “save_changes_button_clicked”,    timestamp: “2022-03-09 23:45:33”,    context_page: “/profile/edit”,    user_id: “239hg72eyrhdaadgdg99277hd7ve88d”  })
```

这个 event 会有一个 name、一个 timestamp，以及一些 [metadata](https://technically.dev/universe/metadata)：在这个例子中，就是它发生时的 context（在 edit profile page 上），以及执行该 action 的 user 的 ID。

有趣的是，你不必只听我说。如果你现在已经在电脑上 logged into 某个 SaaS product，就打开 developer tools（chrome 的快捷键是 ⌘ + Option + C），然后 click “network” tab。Click app 中任意一个 button 或 link，你应该就能看到一些 events 出现在底部。

#### 🔍 深入看看

如何 sending 这些 events，细究起来就有意思了。大多数 companies 会在 client side send 它们，例如直接从你的 browser 发出。但如果你正在使用 ad blocker，它会阻止任何 client side JavaScript hitting external servers，导致这些 events 失去作用。因此，有些 companies 会 set up 一个 proxy server，并从那里 send 这些 events；工作量更大，但能避开 ad blocker 的问题。

你在 product 中做的几乎任何事情，都会有相应的 events 被 created 和 fired，随后再被 assembled 成有用的 insights。但首先，data 需要被 stored 在某个地方。

### 把 data 放入 warehouse

事情从这里开始变得复杂。event 一旦被“fired”，会去哪里呢？

如今，最先进的做法是把它直接放进你的 [data warehouse](https://technically.dev/posts/whats-a-data-warehouse)。实现这一点有几种方式。你可以自己 build——你需要 build 一个 system，通过 SQL 来 parses event data，并将其 inserts 到 [Snowflake, BigQuery, etc.](https://technically.dev/posts/the-details-data-warehouses) 中——或者，更常见的是使用 [Segment](https://technically.dev/posts/what-does-segment-do) 或 [PostHog](https://posthog.com/) 这样的 third party tool 替你完成。

最终的“产物”通常是 warehouse 中的一批 tables，每种 event 对应一个。你会有一个叫 `clicked_save_changes` 的 table，一个叫 `edited_profile` 的 table，等等。有时，这些 events 会被 aggregated 到一个大的 events table 中，它的名字嘛，就叫 `events`。每个这样的 table 都会有 columns 来存放重要的 data：event 发生的 time、是哪个 user 执行的、发生在哪个 page 上，等等。

现在总算有点眉目了！

### 将 data 进行 Transforming，使其成为有用的内容

一堆 raw events 对 product manager 来说并不怎么有用，即使他们 _能够_ write [SQL](https://technically.dev/universe/sql)。当我面对一堆 random events 时，我怎么知道自己的 funnel 是什么样的？这个 process 的下一 step，就是将 event data **transform** 为 aggregated、更有用的 information。

如今，Transforming data 就意味着 writing 一些 SQL，用来获取这些 events，并对它们进行 filters 和 aggregates。举个具体例子，假设我们想找出 product 中最 popular 的“page”，并查看每周有多少 users visit 每个 page。raw event data 看起来是这样的：

![event data](<media/f074d2972ebf3b86dd7c401d43442ce4f47bc664-848x295.jpg>)

但我们希望 data 看起来是这样的：

![transformed event data](<media/01805bbaffa81aea598d1658dc834b23142d7049-848x259.jpg>)

为此，我们 write 一些 SQL（具体细节就不折腾你了）。如今最先进的做法是使用类似 [dbt](https://technically.dev/posts/what-does-dbt-do) 的工具来完成这件事。这通常是 data team 的职责，他们会与 product team 等 business stakeholders 合作，弄清楚这些 transformations 实际上应该是什么样的。

SQL 不一定是用于 analyzing 这类 event data 的理想 tool。虽然我们最终确实希望将大量这样的 data aggregate 为上面那样的 rollup tables，但有时，要通过 explorations 弄清 users 为什么执行某个 action，就需要 **diving into the granular events themselves**。为这些问题反复 Writing custom SQL queries，再 tabularly 地 analyzing results，[简直是一场噩梦](https://motifanalytics.medium.com/the-missing-tool-for-data-exploration-dd8cf8d4921e)。换句话说，关于如何对这类 data 进行最 effectively 的 analyzed，仍有许多悬而未决的问题。

### Visualization、BI 与 exploration：可视化、商业智能与探索

一旦 data 变成我们想要的 format，我们就会希望把它放进某种 chart 中。实现这一点的方法_多得很_，从 [Metabase](https://www.metabase.com/)、[Retool](https://retool.com/)、[Hex](https://hex.tech/)，到自行开发的 solutions，应有尽有。就连 [Looker](https://www.looker.com/)，在几乎[被收购方 Google 毁掉](https://www.reddit.com/r/Looker/comments/t5jpwk/google_cloud_just_laid_off_the_entirety_of/)之前，也是 teams 用于这件事以及其他用途的 tool。你通常会得到一系列定期 update 的 graphs，向你展示你关心的 [metrics](https://technically.dev/universe/metric)。

不过，最终产物并不_总是_一个 static graph。data teams 越来越多地在寻找办法，**empower** non-technical stakeholders，让他们自行 explore data 并回答自己的问题。我曾在[这里](https://medium.com/@itunpredictable/data-as-a-product-vs-data-as-a-service-d9f7e622dc55)写过一些关于这种区别的内容。

## 用于 product analytics 的 Tools

你现在应该（希望如此）已经看出来了，那个向你展示 product 有多少 users 的 graph，背后涉及很多工作，从 raw events 到 transformation，再到 visualization。虽然如今大多数公司都会做一些类似上述流程的事情，但市场上的 tools 正变得越来越好，能够 automate 这个 process 的部分环节，让 non-technical teams 更容易使用它们。

优秀的 data team 无可替代，而且_总会_有些问题过于深入，SaaS tools 无法帮你回答。因此，即使你使用了下面的一些 tools，你很可能仍需要一个 data team 来完成上面列出的 steps。当然，还有非常多的 tools 我没有在这里提到——欢迎留言分享你喜欢的工具。

### Segment – instrumentation 与 routing：埋点与路由

Segment 能帮助完成这个 process 的多个部分，从用于 tracking events 的 library，到将这些 events routing 至你的 warehouse（以及其他 destinations）。我在[这里](https://technically.dev/posts/what-does-segment-do)更深入地介绍过 Segment。​​

![data pipeline diagram](<media/8db1b38cf4f42e4b387c63b5981c818e6970e287-1456x1260.png>)

Segment 在 2020 年[被 Twilio 收购](https://techcrunch.com/2020/10/12/twilios-3-2b-segment-acquisition-about-helping-developers-build-data-fueled-apps/)，所以它那边的情况还有些不确定。

### Amplitude – visualization 与 exploration：可视化与探索

Amplitude 是一个专门为 events 打造的 data visualization platform。你可以 ingest 自己的 product events，并 build charts、dashboards 等。它主要面向 non-technical teams，因此你不需要 write SQL 就能 analyze 自己的 data；但正如上面提到的，用 SQL 来 analyze event streams 实在不是什么轻松事。就我个人而言，我喜欢用 Amplitude 来处理比较简单的问题。

![subscriber health metrics](<media/fbd456db3e29a26087f7b22336c189d2101bfa98-2048x1726.png>)

Amplitude 的好处在于，对于某些问题，它能让你跳过 _transformation_ 这一步。例如，如果你想知道 product 中 visited 最 popular 的 pages 是哪些，直接在 Amplitude 的 [UI](https://technically.dev/universe/ui) 中操作即可，而不必让 data team build 一个包含这些 information 的 table。不过，正如前面提到的，对于更 complex 的 explorations，它可能就不是合适的 tool 了。

### FullStory / HotJar – session recording：会话录制

[FullStory](https://www.fullstory.com/) 和 [HotJar](https://www.hotjar.com/) 是 session recording tools：它们观察 users 执行的 actions，并向你 replay 这些 actions，就像你在观看他们 screen 的视频一样。具体来说，它们并不是_真的_在 recording 某个 user 的 screen——那就太吓人了——而是观察 user 的 actions 如何 impact page 的 [HTML](https://technically.dev/universe/html)，然后 rendering 出我们推想的、user 执行这些操作时可能看到的样子。

![fullstory analytics dashboard](<media/1dfc6864b2470fac703fe5a8414f92a52452542d-1440x900.png>)

​​由于底层主要是 HTML tagging，你可以针对 user visited 了哪个 page、clicked 了什么等内容进行 filter。

我还没听说过有 teams 自行 building 这项 functionality，不过，如果你知道这样的团队，欢迎在这篇文章下留言！

### PostHog – full stack，一应俱全

PostHog 可能是这里最独特的 tool，因为它让你基本上不再需要经历建立 [product analytics](https://technically.dev/universe/product-analytics) 实践的**整个** process。他们的 product 从 [event capture](https://posthog.com/docs/integrate/ingest-live-data#capture-user-events) 一直覆盖到 visualization 和 exploration；他们甚至提供 heatmaps 和 session recording 相关的 functionality，而这些通常需要使用 Fullstory/HotJar 才能实现。他们押注的是，product [analytics](https://technically.dev/universe/analytics) 应该全部在一个地方完成，而且 non-technical teams 应当能够在很少甚至不需要帮助的情况下，回答自己_几乎_ _所有_的问题。

![conversion funnel analysis](<media/3d71de8f3660ca92ece4347e1fb45cd95af87973-2048x1192.png>)

PostHog supports 各种专为 product analytics 打造的 visualizations，例如 [funnels](https://posthog.com/product/funnels)、[user paths](https://posthog.com/product/user-paths) 等。他们甚至还提供对 [feature flags](https://posthog.com/product/feature-flags) 的 support，让你向 user base 中的一个 segment release 一个新的 feature，以 test 他们会如何对其作出 [react](https://technically.dev/universe/react)。其中或许最有意思的一点是：[PostHog 是 open source](https://github.com/PostHog/posthog)，这意味着在你自己的 [infrastructure](https://technically.dev/universe/infrastructure) 上 run 它完全免费（这个列表中的其他所有 products 都要付费，而且价格昂贵）。

_感谢大名鼎鼎的 [Claire Carroll](https://twitter.com/clairebcarroll) 为这篇文章提供帮助。_