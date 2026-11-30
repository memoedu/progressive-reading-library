# Databricks 的 worth 显然达到了 $100B。它们到底是做什么的？

我们真正应该问的是：“Databricks 有什么是不做的？”

如果你和我一样，你大概也对 Databricks 有点困惑。

在不明就里的旁观者看来，它们有时仿佛在_不停地_宣布新的 fundraising round，每年好几次，每次的 valuation 都比下一次高得离谱。这些大得离谱的 valuations 中，最近一次[是 $100B](https://www.databricks.com/company/newsroom/press-releases/databricks-raising-series-k-investment-100-billion-valuation)（没错，一千亿），使它们成为全球 5 家最 valuable 的 private companies 之一。到这个地步，Databricks 已经 raised 了如此多的 funding rounds，以至于用来给它们命名的字母都快不够用了（顺带一提，这次是它们的 Series K）。

这一切都引出了那个显而易见的问题。**Databricks 到底是做什么的？**

它们网站上的标题也完全没把事情说清楚。

![AI data platform ad](<media/c916d39dfd218886e614e190f3af5d9fe0faaf8f-1600x473.png>)

*为什么主标题用了三个句点，副标题末尾却一个也没有？*

data intelligence platform 是什么？从配图来看，你完全有理由相信，Databricks 不知怎么就靠卖这些东西获得了 $100B 的 valuation：

![Shape sorting toy](<media/32c048aa8d3b43667e42f0c3789a151bc1439590-894x894.png>)

魔法八号球说：别指望了。

早在 2020 年，我就[第一次写过](https://technically.dev/posts/what-does-databricks-do)这家说实话非常古怪的公司，当时它们的 worth 还只有区区 $6B。下面是我放在那篇文章开头的 TL;DR：

> _Databricks sells 一个 data science 和 [analytics](https://technically.dev/universe/analytics) platform——也就是一个供你 [query](https://technically.dev/universe/query) 和 share data 的地方——它 built on top of 一个名为 Apache Spark 的 [open source](https://technically.dev/universe/open-source) package。  
>   
> \- Apache Spark 是一个 open source engine，用于在 distributed、giant datasets 上 **running analytics 和 [machine learning](https://technically.dev/universe/machine-learning)**  
>   
> \- 众所周知，Spark **很难在你自己的 [infrastructure](https://technically.dev/universe/infrastructure) 上 run**，而 companies 往往没有做到这一点所需的 expertise  
>   
> \- Databricks provides 一项 **managed service for running Spark clusters**，以及用于 visualization 和 exploration 的 notebooks，还能 schedule pipelines  
>   
> \- 最近，Databricks 一直在 **expanding the product portfolio**，将 ML 和 data warehousing 纳入其中  
>   
> 综合来看，这是一家相当大的公司——$6.2B 是[它们最近的 valuation](https://www.cnbc.com/2020/06/16/databricks-prepared-for-recession-with-fundraising-real-estate-cuts.html)，而且它们正计划在 2021 年 going public。_

从那时起，很多事情都变了（除了 Databricks 仍然是 private 这一点。_计划在 2021 年 going public_。我们都信了这话）。世界上到处都是 [Generative AI](https://technically.dev/posts/what-is-generative-ai)。整个企业界都在推翻原有的做事套路，转向 AI，OpenAI 和 Anthropic 的 worth 达到了数千亿美元\[1\] 我的意思仅仅是，有人愿意按这个 price buy 它们的 shares。它们的“worth”达到数千亿，并不是指它们像一块劳力士手表，或者说一根金条那样，“worth”各自的 prices。，而 NVIDIA selling [GPUs](https://technically.dev/posts/whats-a-gpu) 的速度比它们制造的速度还快。

说这些，是为了说明 Databricks 已不再仅仅是 The Spark Company™。随着时间推移，它们已经成了一个一站式商店，包办与一家公司的 data 有关的一切，从 [training](https://technically.dev/universe/training) models，到 storing data，再到用这些 data 来 building pipelines。和 Snowflake 一样，它们正将自己 positioning 为一个 **all-in-one “data universe”**：只要涉及任何一种 data，你能想到的任何事情都可以在这里完成，不需要其他 vendors。当然，还有 AI 相关的东西。

这个 all-in-one 的魔法乐园究竟由什么组成？可以把它分成 4 个 categories：

1.  **Storing** data（存储数据）
2.  **Moving** data（移动数据）
3.  **Analyzing** data（分析数据）
4.  **AI** 相关的东西

我会逐一深入讲讲，好让我们弄明白这家公司到底是做什么的。

在深入之前，你得先明白一点：Databricks 的 SKUs 确实有几十个。下面这些还只是 high-level categories，每个里面又包含几个 SKUs：

![Databricks Platform snapshot](<media/04758a6100b65edf834fca9d3666591518f3e6ef-1600x653.png>)

记住，朋友，其中大多数都不重要。它们相当于企业版的爱意轰炸，目的就是用多到让人招架不住的 gadgets、名称和 features，淹没 Fortune 500 customer，让他们忍不住觉得：“哇，Databricks 什么都有。”因为 Fortune 500 customer 最初 buys Databricks，就是因为这个：它什么都有。

## Moving data（移动数据）

这一节我会花最少的时间，因为在[我第一次写 Databricks 时](https://technically.dev/posts/what-does-databricks-do)就已经深入讲过了。这部分 business 基本没有变化。Engineers 需要把 data 从一个地方 move 到另一个地方，同时对它进行 transforming 和 cleaning，让它变得有用。Databricks [替你做这些事](https://www.databricks.com/product/data-engineering)的方式，是采用一个流行的 open source [framework](https://technically.dev/universe/framework)——Apache Spark——让它好用得多，同时免去你 manage 自己的 infrastructure 的需要。

## Storing data（存储数据）

自 2020 年以来，Databricks 的 product offering 在这个领域发生了相当大的演变。当时，它们正在推介一种叫作“Lakehouse”的 experimental 东西——它是 [data lake](https://technically.dev/universe/data-lake) 与 [data warehouse](https://technically.dev/universe/data-warehouse) 的 combination，据说比单独使用其中任何一个都 faster、cheaper：

> _随着进一步进入 analytics 和 BI 领域，Databricks 最近 released 了一个相当有意思的 solution，让你能 query 自己的 data lake，就像它是一个 data warehouse 一样。简单回顾一下，data lakes 是 big、unstructured 的地方，让你能非常 cheaply 地 store raw data；而 warehouses 则用于需要被 queried quickly 的 structured data。新的 [Delta Lake](https://databricks.com/product/delta-lake-on-databricks) product 声称，能在 querying 你的 data lake 时提供 data warehouse speeds，因此你可以让 storage costs 保持得非常 low。_

时间快进到今天，它们已经明确将其 marketing 为一个 Snowflake-competitive [data warehouse](https://www.databricks.com/product/databricks-sql)：

![Databricks SQL landing page](<media/c7e75b0a0bd0af2fa822955d016ed19604f2533e-1600x757.png>)

仅从 documented features 来看，这个 product 自 2020 年以来就已经进步了很多，如今确实已成为一个像样的、可供你 store analytical data 的地方。如果你相信[这样的调查](https://www.clouddatainsights.com/the-rise-of-data-lakehouses-in-an-ai-driven-era/)，大多数“IT leaders”（？）都计划随着时间推移，moving 到这类 Lakehouse architectures。

截至 2025 年，你能在 Databricks 中 store 的已经不只是 _analytical_ data。继 5 月[它们以 $1B purchase](https://www.databricks.com/blog/databricks-neon) managed [database](https://technically.dev/universe/database) 公司 Neon 之后，Databricks 如今也 offers 一个 [production](https://technically.dev/universe/production) data store。回想一下，Postgres 这样的 production databases 为你的 business 和 apps 的日常 operations 提供支撑，而 analytical data 更多用于 analysis、training AI models、data science 等等。如果你好奇，我几个月前写过一篇文章，谈[Databricks 为什么可能会进行这次 acquisition](https://read.technically.dev/p/technically-dispatch-why-databricks?r=44h0yc)。

记住，所有这些东西都相互促进。如果你在 Databricks 中 store 你的 data，那么在 Databricks 中 Moving data 就会更容易。这两者又都让你更容易 analyze 你的 data。说到这里：

## Analyzing data：分析数据

这是 Databricks 在 2020 年的另一个 foundational area，我当时在文章中大概应该多着墨一些。这里我们谈的是 Data Science：对 data 进行 prepping、analyzing 和 modeling，以帮助企业做出更好的决策（甚至 power product experiences，大概做不到，但反正我已经这么说了）。据我身边的个别情况来看，我认识的几位使用 Databricks 的 engineers，主要是从 analyzing data 的角度来看待它的。

![NYC taxi trips analysis](<media/5e74e1c77a5cdad5cdadf0e23a5a4205695af457-1532x964.png>)

Databricks 为日常 data science 工作 provides 一种 fully managed experience。这里有几个值得一提的 SKUs：

-   [Notebooks](https://www.databricks.com/product/collaborative-notebooks)，本质上是用于 data science 的 IDE。在这里，你可以 write 自己的 Python/R/Scala code，查看 interactive visualizations，与队友 share，诸如此类。
-   [Dashboards](https://docs.databricks.com/gcp/en/dashboards/visualizations)，你可以在其中 build 和 pin 对企业很重要的 recurring views，比如 revenue，或者那些存在的唯一目的就是折磨 marketing department 的东西，比如 MQLs。
-   [Apps](https://www.databricks.com/product/databricks-apps)，让你可以把自己的 data 变成整个团队都能使用的 interactive apps。这样，他们只需自行 adjust chart 上的 date range，而不必通过 Slack 找你来做。
-   这一切都 runs 在他们于 [cloud](https://technically.dev/universe/cloud) 中 manage 的 servers 上，因此你不必操心 managing 自己的 infrastructure。

重点不在于这些 products 有哪一个是 unique 的（并没有），或比 independent competitive alternatives 更好（也没有），而在于所有这些东西都_聚在一起_，位于同一个地方。你 store 自己的 data 的地方，就是你 move 自己的 data 的地方，也是你 analyze 自己的 data 的地方。

## AI 相关的东西

大家一直等着的这一节终于来了，坦白说，这大概也是最新这次 valuation 能达到如此水平的主要原因。_Databricks 是一家 AI company，笨蛋。_事实上，[他们的 CEO 发的这条推文](https://x.com/alighodsi/status/1957795160416309717)就在解释，他们为什么进行了最近这轮融资：

![Ali Ghodsi Databricks tweet](<media/9aefb4c5cc8534e8a8a6fad48cc41c9a36f1e7da-1194x594.png>)

目前，他们希望你从 **agents** 的角度来看待他们的 AI 相关东西。当然，这是一个毫无意义的炒作词，不过我们姑且把它们称为具有一定 autonomous 能力的 software，能够使用 AI 为你的客户做事。这里最典型的例子就是 customer support bot，等等。

![AI agent system landing page](<media/20b5407112e030bd9143710615e9d5d32c83abed-1600x677.png>)

那么，要 build 这些 agents，你能从 Databricks 获得什么呢？他们迅速拼凑出了一大堆 minimum viable AI products：

-   一种用于对 custom AI models 进行 **training and fine-tuning** 的 [solution](https://www.databricks.com/product/machine-learning/mosaic-ai-training)（built on top of [他们在 2023 年收购的 Mosaic](https://www.databricks.com/company/newsroom/press-releases/databricks-completes-acquisition-mosaicml)）
-   一种用于 **deploying** 这些 models 的 [solution](https://www.databricks.com/product/model-serving)，让客户能够真正使用它们。
-   他们的“[Agent Framework](https://www.databricks.com/product/machine-learning/retrieval-augmented-generation)”，本质上不过是他们的 RAG feature。它通过把更多你的 data 放进 models 中，帮助你 build 更好的 models。
-   他们的 [Vector Search](https://www.databricks.com/product/machine-learning/vector-search)，因为别忘了，每一家公司最终都会向你销售一种 [vector database](https://technically.dev/universe/vector-database)。
-   Databricks platform 的其余部分在这里也能帮上忙：storage、data prep / pipelines、notebooks，等等。

然后还有这个叫 [Agent Bricks](https://www.databricks.com/product/artificial-intelligence/agent-bricks) 的东西。它的营销宣传让人摸不着头脑，但我认为，理解它的最好方式是把它看作一个“agent platform”——本质上就是许多小 tools，你在 build 某一种 agent 时可能会需要它们。

![How Agent Bricks works](<media/8c45b6e39c2bd89fe4de325887e293fe1bb3d332-1600x796.png>)

我很喜欢他们做的这个粗糙的 [video demo](https://www.youtube.com/watch?v=VEYYgy0HrqM)，你能听见背景里汽车隆隆驶过的声音。如果有 Databricks 的人在读这篇文章，请修一下这里的 vertical alignment。

![Recommendation button](<media/74ce7f48b5f70929db7fc58f64cd5f5a3304992b-742x116.png>)

## 所以 Databricks 到底做什么？

我认为这个问题问错了。我们真正应该问的是 **“Databricks 有什么是_不_做的？”**