# 什么是 Observability？

Observability 是 businesses 了解其不同 systems 和 operations 中正在发生什么的方式。

## 简而言之

Observability 是 businesses 了解其不同 systems 和 operations 中正在发生什么的方式。

-   Businesses 由**不同的 software systems** 组成，从 apps 和 infrastructure 到 data pipelines
-   Observability 帮助 teams 在出现问题时进行 **monitor**，并随时间推移对变化方式进行 **profile**；说白了，就是了解内部到底在发生什么
-   有 **4 种主要的 observability 类型**，从 infrastructure 到整个 business，每种都有不同的 tools 和负责的 teams

当 teams 能够清楚地看到其 systems 中正在发生什么时——无论是 app、server，还是 business 的某个部分——他们就能做出更好的 decisions，并最终取得更好的 outcomes。

#### 感谢我们的赞助商

不过，先来看看我们慷慨的赞助商带来的一则消息——[Rupert](https://www.hirupert.co/?utm_campaign=jan24-launch&utm_medium=paid-placement&utm_source=technically&utm_content=what-is-observability) 是一种 no-code business observability solution，能够对你的 data warehouse（也包括 BI dashboards）中的任何 metric 或 event 进行 monitoring 和 alerting。Rupert 帮助 teams 将他们关心的 actionable issues、opportunities 或 anomalies 呈现出来，并将它们直接 push 到 Slack。

## Observability basics：到底发生了什么？

![man in suit](<media/5f74067913b14ad491585ab3849b62c25174c282-540x220.png>)

Observability 是个复杂的词，说的却是一件相当简单的事：companies 想知道其 systems 和 business **正在发生什么**。Startups，尤其是大 companies，有许多事情在发生，从 software 到 operations，再到为什么我的 campaigns 这周没有 converting，而负责这些事情的 teams 希望对它们有一些 visibility。

更根本地说，如今的 businesses 建立在 systems 之上——当然有 software systems，但也有 _people_ 和 _operational_ systems。你的 application 自行 running 在 [infrastructure](https://technically.dev/universe/infrastructure) 上，而这些 infrastructure 位于 [cloud](https://technically.dev/universe/cloud) 中，你的 engineering team 想确保它运行良好；同样，你的 ad campaigns 也在 Google AdWords 中自行 running，你的 marketing team 也想确保它们运行良好。

在实践中，observability 通常表现为一款 software——由你自己编写，或从别人那里购买——它 monitors 你的 system 的 signals，并输出一些东西。这种 observability 的 consumers 通常关心出现问题时的 **alerts**，但也希望更好地对其 system 进行 **profiling 和 understanding**，以便做出 improvements。下面是一个例子：

-   **谁**：你的 [backend](https://technically.dev/universe/backend) engineering team
-   **关注什么**：[database](https://technically.dev/universe/database) running queries 的速度有多 fast
-   **如何观察**：[query](https://technically.dev/universe/query) plans 和 times
-   **使用什么**：built-in Postgres functions 或 Datadog

再看一个例子：

-   **谁**：你的 data team
-   **关注什么**：一个新的 data pipeline 有多 clean
-   **如何观察**：missing 和 null values
-   **使用什么**：custom queries 或 Datafold

还有一个例子：

-   **谁**：你的 product team
-   **关注什么**：larger customers 如何 using 一个新的 feature
-   **如何观察**：feature adoption 和 user growth
-   **使用什么**：[product analytics](https://technically.dev/universe/product-analytics) tools 或 Rupert

这样的例子不胜枚举。不过，为了提供更 conceptual 的依据，可以相当清楚地将 observability 分成 **4 个 distinct categories**。对于每一种，我们都会看看 teams 想 monitor 什么、这是谁的工作，以及他们可能使用什么 tools 来完成。

## Application observability（应用可观测性）

![overview of observability](<media/78bda3b7b0a5540fa7fde34cd26c7f89f1858bac-960x191.png>)

我们先从最 user-facing 的 observability 类型开始，也就是 **application** 这一类。简单回顾一下，如今大多数 applications 至少有一部分是 [over the internet](https://technically.dev/posts/whats-a-web-app) delivered 的，借助的是 [the cloud](https://technically.dev/posts/whats-cloud)。Twitter 是一个 application，Google Sheets 是一个 application，Salesforce 也是一个 application，诸如此类。

Engineers 希望他们的 apps 是 responsive、fast 且 error/bug free 的——因为你我都想 _use_ 那些 responsive、fast 且 error/bug free 的 applications。Application observability 就是 developers monitor 这些 applications，以 measure 和 improve 这些方面的方式。以下是 developer 可能为其 app tracking 的一些常见 [metrics](https://technically.dev/universe/metric)：

-   不同 screens 需要多久才能 load
-   Bugs 和 errors，以及它们有多 common
-   [API](https://technically.dev/universe/api) requests 需要多长时间
-   最 common 的 API requests

这个领域的老大（无意玩双关）是 [Datadog](https://technically.dev/posts/what-does-datadog-do)，但它并不是 app observability 唯一有用的 tool。还有 [NewRelic](https://technically.dev/posts/what-does-newrelic-do) 这样的替代选择，而且许多 companies 会用 [open source](https://technically.dev/universe/open-source) tools，比如 [Prometheus](https://prometheus.io/) 和 [Grafana](https://grafana.com/)，来“自己搭一套” system（意思是：自己构建）。一个示例 Datadog dashboard 可能是这样的：

![rum performance overview](<media/4d6fc1c92d6e9b94f19dfea22fc31c6781d5e65f-1456x825.png>)

还值得一提的是 [Fullstory](https://www.fullstory.com/) 和 [Hotjar](https://www.hotjar.com/) 这样的 session recording tools，不过它们开始更多地进入 [_analytics universe_](https://technically.dev/posts/how-do-product-analytics-work)，而超出了 observability 的范畴。

## Infrastructure observability（基础设施可观测性）

![infrastructure observability](<media/394e5be3979bf5e9244c038445fff07ef1ebae5e-960x188.png>)

与 app observability 密切相关的是 infrastructure observability（这就是为什么“如何观察”基本相同——以为抓到我偷懒了？）。Apps run 在 infrastructure 上，而 monitoring 这些 infrastructure 的 performing 情况，或许（很可能？）是这个所谓“market”中最大的部分。如果你的 [servers](https://technically.dev/universe/server) 不 efficient，那就意味着你的 app 也不会 efficient。

从基本层面来说，一家 company 制作并 runs 的每一款 software 都会 run 在某个 server 上，而 server 就是一台巨大的 computer，位于 [in the cloud](https://technically.dev/posts/whats-cloud)。Developers 会想 monitor：

-   [CPU](https://technically.dev/posts/what-are-computers) 被 server using 了多少
-   [RAM](https://technically.dev/universe/ram-memory) 被 server using 了多少
-   [disk](https://technically.dev/universe/disk-ssd-hdd) 被 server using 了多少
-   这些指标的 Peaks 和 valleys

有点像观察你的汽车用了多少汽油，以及它在不同 gears 下达到了什么 RPM。

但 infrastructure observability 不只是 server metrics。它也涉及 measuring 你在这些 servers _上_ running 的 higher level components，比如你的 [database](https://read.technically.dev/p/the-details-production-databases-sql-and-nosql)，或者，如果你真的玩得很高级，还有 [microservices](https://technically.dev/posts/what-are-microservices)。对于 database，你可能想 track：

-   queries 需要多长时间
-   你的 queries 需要多少 compute power
-   你的 data 正在 using 多少 storage
-   你的 database 对旧 data 进行 vacuums up 的速度有多快

因此，对于 infrastructure observability，developer 会使用哪些 tools，高度取决于 use case。无论如何，几乎每个人都会使用 Datadog，但你也可能为你的 database 使用 built-in [analytics](https://technically.dev/universe/analytics)，如果你使用的是 [PlanetScale](https://planetscale.com/) 这样的 provider。此外，还有一整个 log management tools 的世界（什么是 log？[读读这篇](https://technically.dev/posts/what-does-splunk-do)）。

## Data observability（数据可观测性）

![data observability](<media/702de6ff5bb600c6a6616edb3fd05c3cdb2eaf54-960x189.png>)

受邀参加 observability 派对的不只是 software engineers。随着 data 深入 integrated 到现代公司的各个方面及其运作方式中，data teams 如今_也_需要 monitor 其 systems 的 performing 情况。这就是 Data observability！

data team 工作中的很大一部分，是通过 [ETL](https://technically.dev/posts/the-details-etl) 从各种 source systems **building data sets**。他们有定期 run 的 pipelines，或称“jobs”，从 source systems 中 pull data，对其进行一番处理，直到它是 right，然后将其 deposit 到一个合适的地方，比如 [data warehouse](https://technically.dev/posts/whats-a-data-warehouse)。对于 data teams 而言，monitoring 通常是 checking 这些 **data has gone bad** 的时候。Bad 可能意味着：

-   一天的 website click data 是 missing 的
-   Online orders 被错误地 marked 为比应有 cost 高出 10%
-   新的 signups 没有被 added 到 users table
-   metrics table 认为 user base 在一夜之间 shrunk 了 50%

data teams 中有句话：“incorrect data 比完全没有 data 更糟”，因为 wrong decisions 是根据 wrong data 作出的，而没有 data 就不会作出 decisions。因此，data teams 能够 identify 何时 data 是 incorrect 的，并能够迅速 fix 它，是 **critical** 的。这就是 data observability 的全部意义所在 \[1\] 此外，还有一种不太可能的情况：公司确实有一个 app 在 consuming 某个 data product（比如 real time personalization 之类的东西）。但这在实践中非常少见..

这种 observability 的难点在于，相对于 app 或 infrastructure observability，它是 **highly subjective** 的。data 何时是 missing 的？这还算简单。但人们怎么知道 data 是否是 _wrong_ 的？_right_ 究竟意味着什么？有一些 heuristics，比如在某个 metric 或 value 超过昨天的 2x 时进行 alerting，但这些只能 catch 明显的 problems。因此，data team 的工作很难，最终总会涉及大量 manual work 和 sanity checks（此外，还要与了解 data 含义的 teams 进行 collaboration）。

从事 data observability 的 startups 正在不断增多。像 [Datafold](https://www.datafold.com/) 这样的 Tools 允许你 create automated data tests，并 compare 旧的和新的 datasets，以确保一切都 checks out。下面是在 Datafold 中对一个旧 table 与其 updated 版本进行 comparison 的 example：

![beer name diffs](<media/7d7a1e939e2934d6b97b2b760bec9b12c7f5d912-1558x1138.png>)

[Monte Carlo](https://www.montecarlodata.com/) 是这一领域的另一个 tool，它 focused on 规模更大的公司。

## Business observability（业务可观测性）

![business observability](<media/292d7d34af8190ae19ded7f0f5e4b61ab2b8eb98-960x185.png>)

有一个新兴的 observability category，建立在前面 3 种 types 的基础上，称为 **business observability**。它与 _software_ system 的关系没有那么大，但它仍然是一个 system：你的 business 如何 runs，initiatives 的 performing 情况如何，revenue 正在向什么方向 trending，等等。Business observability 基本上就是 monitoring：

1.  **你的 metrics 如何 trending** – unexpected swings、anomalies 等。
2.  **何时有任何 important events occur** – 新的 high profile customers、feature usage down 等。

几个简单的 examples：

-   你最大的 customer 的 Product usage 正在 tanking，你的 **CS team** 需要主动联系，弄清发生了什么
-   你的 **marketing team** 对 marketing site homepage 做了一次 update，而 visitors 点击“sign up”的 **conversion rates** 自上周以来已经 tanked，因为那个 button 更难找到了
-   你的 **product team** 上周 released 了一个小的新 feature，而 customer base 中有高得惊人的 percentage 正在**积极 using 它**
-   checkout 时的一个 unknown bug 使 revenue 在这个月 plummet 到了 0

Business observability 就是 monitoring 并持续掌握这类 changes。

如果你在想“嘿，这听起来像 data observability”，那你说对了！两者之间存在 significant overlap，就像 app 与 infrastructure observability 之间的 overlap 一样。但其中有一个重大 difference，那就是 **context**，具体而言，是关于 **data 实际意味着什么**的 context。大多数 data observability 都具有一定的 objectivity：某个 value 是 missing 的，某些 data 是 wrong 的，某个 job 没有 run。但对于 business observability，公司中每一种独特的 business situation 和 function 都意味着要留意不同的一组事情，以及 data 中的某个 anomaly 可能意味着什么。

#### 🔍 深入了解

你可能听说过 data science 中一种叫作“anomaly detection”的东西——它是查看 dataset 并找出哪些 data points 看起来不太合理的 process。如果你的 sales 每月在 $1M 左右徘徊，而某一天 data 显示为 $5M，那就是一个 anomaly，你很可能希望收到关于它的 alerted 通知。Data teams 会使用 ML models，对各种 company data 中的 anomalies 进行 automatically detect。

几十年来，teams 用来 monitor 其 business 的默认 tool 一直是 **dashboards**。Functional teams 会有 marketing dashboard、sales dashboard 等，并定期 check 它们，以确保 metrics 合乎情理，而且正在朝正确方向 trending。公司有时会从零开始 build 这些东西，但更常见的是使用像 [Looker](https://cloud.google.com/looker?hl=en) 或 [PowerBI](https://www.microsoft.com/en-us/power-platform/products/power-bi) 这样的 tool。

dashboards 的问题在于（我也不想把它们说得太糟），它们只给了你 business observability 拼图中的一块。你必须定期 check 它们，它们很难 change，而且它们是 _reactive_ 的，而不是 _proactive_ 的。像 [Rupert](https://www.hirupert.co/?utm_campaign=jan24-launch&utm_medium=paid-placement&utm_source=technically&utm_content=what-is-observability) 这样的 Tools 更进一步，帮助 teams **proactively** create alerts 并据此 take actions。基本上，你不必再去寻找并 check 某个 dashboard，而是可以在发生变化时，让合适的 data 被 _pushed_ 给你。

![influencer revenue drop](<media/3f11bc5570921b2391bc4ffd5ce169ccf207c5fa-1357x601.png>)

下面是一个在 Rupert 中 creating 某个 alert 的 example：如果 campaign performance 相比 7-day moving average 出现 >15% 的 drop，就 notify 你的 marketing team：

![alert creator](<media/9a39fbd7c0dee4750ecf058bbbb9ade733601587-2048x1280.png>)

你可以将这些 alerts send 到 email 或 Slack，还可以 add action buttons，link out 到你希望某人采取的任何操作，以“remedy”这个 issue。你还会获得一个 dashboard，用于 tracking 所有已 sent out 的 alerts，以及谁 engaged with 了它们：

![dunder mifflin sales](<media/1ee954865073e7cd055e62e5b34f4f946208bae0-2048x1280.png>)

