# Data Lake 是什么？

Data Lake 是一个用于 put data 的 unstructured 场所。

## 简而言之（TL;DR）

**[Data Lake](https://technically.dev/universe/data-lake)** 是一个**用于 put data 的 unstructured 场所**。它通常用于 long term storage 和 infrequent querying。

-   Companies 正在 collecting 比以往更多的 data（诸如此类的老生常谈），但并非所有 data 都会立即被 used
-   data lake 是一个以 unstructured format **drop data** 的场所，通常用于 long term storage
-   通过**与 data warehouses 作对比**，最容易理解 Data lakes；在 data warehouses 中，schemas 会预先被 defined
-   最近的一个趋势是 data lakes 开始**充当 quasi data warehouses**，而且这些 categories 可能会……merge？

你经常会在那些臭名昭著、谁都看不懂（包括我自己）的 infrastructure diagrams 中看到 data lakes。所以，值得了解 companies 为什么 use 它们，以及它们在 [modern data stack](https://technically.dev/posts/what-your-data-team-is-using) 中处于什么位置。

## Use cases 与背景

要深入了解 company 为什么可能会 use [data lake](https://technically.dev/universe/data-lake)——以及它与 [data warehouse](https://technically.dev/universe/data-warehouse) 有什么不同——我们需要更清楚地了解 companies 正在 working with 哪些类型的 data。_一般来说_，你可以认为 companies 正在 generating 并 working with 两大 categories 的 data：

### 1) Structured operational data（结构化运营数据）

大多数 companies 在日常 operations 中 generate 相对 simple 的 data。举几个 examples：

-   关于你的 users（用于 [authentication](https://technically.dev/posts/how-does-authentication-work) 及其他用途）和 organizations 的 Data
-   关于你正在销售的 products 和你的 customers 所下 orders 的 Data
-   每个 SaaS app 都有一个 [production database](https://technically.dev/posts/whats-a-web-app)，其中包含可供 analyze 的有用 information
-   你的 products 的 Invoicing 和 payment data

这类 data 通常是 **structured**，以 **reliable cadence** 被 generated，而且并不 massive。它很可能已经被 stored 在某个 system 中，这个 system 要么是你自己的（一个 [production database](https://technically.dev/universe/production-database)），要么属于 3rd party（例如，你正在使用 [Stripe](https://technically.dev/posts/what-does-stripe-do) 来处理 payments）。

### 2) Unstructured data（非结构化数据）

除了你正在 capturing 的 basic structured operational data，你可能还有其他在业务过程中被 generated、值得 analyze 的 data。举几个 examples：

-   如果你的 product 涉及任何形式的 text generation，你可能希望 store 那些 text（例如，Twitter 会 stores tweets 的 content）
-   用于任何 [server or application performance monitoring](https://technically.dev/posts/whats-devops) 的 Log data
-   Website 的 click 和 pageview data
-   Granular product usage data（细粒度产品使用数据）

这些类型的 data 通常是 unstructured，并不一定能很好地 fit 到某种 [relational data structure](https://technically.dev/posts/whats-a-relational-database) 中，例如 [SQL](https://technically.dev/universe/sql) database。而且，即使它_能够_ fit 到 structured [schema](https://technically.dev/universe/schema) 中，这些 data 也可能 (a) 过于 voluminous，或者 (b) 被 generated 得太 quickly，以至于无法放进你的 data warehouse（稍后会进一步讨论这一点）。

当你已经 stored 了所有这些 data，接下来要拿它们做什么？Analytical use cases 一般 split 为两个 categories（方便的是，它们可以 map 到上面的 data categories）：

### 3) Operational、regular cadence、reporting（运营性、定期报告）

Companies 有一些日常 questions，需要按 regular cadence 来 answer：

-   我们有多少 users？
-   我们这个月取得了多少 revenue？
-   我们的 churn rate 是多少？

这些 questions 的 answers 会被放进某处 dashboard 上的 graph 中，并由 data team、management team 以及任何关心这些 answers 的人定期查看。

用于 answers 这些 questions 的 _data_，通常来自我们在 Technically Taxonomy™ 中的第一类 data，即 **structured data**。要知道你有多少 users，很可能需要 rely on 你的 users table；revenue 会来自 revenue table，等等。unstructured data 不太可能影响你 company 的 core [metrics](https://technically.dev/universe/metric) \[1\] 随着 companies 规模扩大、teams 变得更加 specialized，这一点可能会改变。例如，Twitter 可能有一个 team，其主要 KPI 是 increasing 每条 tweet 中 words 的 number，因此，他们的某个 core metric <em>会</em> rely on unstructured data（tweet text）。但我可不能在这份 newsletter 里操心那些无聊的事情了……

### 4) Project basis、ML、real-time（按项目开展、机器学习、实时）

除了 regular reporting，companies 还会拿自己的 data 做很多其他事情！Teams 可能想对某个特定 metric 做更深入的 analysis，build 一个 [Machine Learning](https://technically.dev/universe/machine-learning) model 以更好地理解 user base，或者 funnel 能够 personalizes 部分 product experience 的 real-time data。

有时，teams 开展这种更深入的工作所需的 data 是 structured。在上一份工作中，我被安排 building 一个 model，用来理解我们 customers 的 churn profile；结果发现，大多数有用的 data 都是我们已经 stored 的 basic operational 内容。

但很多时候，它 relies on companies collect 的那些更深入、更 detailed 的 unstructured data。Twitter 就会做类似的事情来 surface trending topics：

![afghanistan taliban kabul](<media/96bdc22ddac547cdbc6ef04862f0404e4083916f-782x1212.png>)

为了做到这一点（我猜），他们会 in real time 地 looking through tweet content。

## Data warehouses 与 data lakes 的对比

现在，我们更清楚地了解了 data teams 如何 generate 和 use company data，整个“data warehouse vs. data lake”的 discussion 就会更容易理解了。TL;DR 是：

-   **Data warehouses** 很适合 structured、regularly occurring 的 data
-   **Data lakes** 很适合 unstructured、用于 special use case 的 data

#### 🧠 帮你回忆一下

[Data warehouses](https://technically.dev/posts/whats-a-data-warehouse) 是专为 storing 和 querying analytical data 而 built 的 special purpose databases。

让我们先从 differentiates 这两个 products 的 technical definition 开始，再深入探讨为什么它们各自适合对应的 use case。

### 1) Schema on write 与 schema on read 的比较

当你采用[诸如 Snowflake、BigQuery 等的 data warehouse](https://technically.dev/posts/the-details-data-warehouses) 时，需要事先 define 你的 schema（这是任何 [relational database](https://technically.dev/universe/relational-database) 都有的 general feature）。例如，如果你想在 data warehouse 中有一个 table，用来 tracks 关于 users 的 information，就需要事先决定 columns 是什么、它们 contain 什么 data types，等等。这就是 **schema on write**，也就是在你将 data write（put）到 warehouse 中时。

而在 data lake 中，你可以直接把 data 放进去，不需要任何 specific structure。只有当你从 data lake 中取 _出_ data 时，你才需要 define 它的 schema，才能真正 use 这些 data。这就是 **schema on read**。

#### 🔍 深入了解

在底层，大多数 data lakes 使用 **object storage** 作为 storing data 的 mechanism。它将 data 的每个“unit”视为一个 independent object，带有 associated metadata 和一个 identifier。这种 less structured mechanism 使得跨不同 data centers 进行 scale 和 replicate 更容易。

顺便说一下，schema on read 并不指任何 specific product feature——它只是意味着，你需要在从 data lake 中取出 data 时处理这些“messy” data，而不是在放进去之前处理。

### 2) Regular reporting 与 special projects 的比较

schema on write 与 schema on read 之间的 tradeoff，在于 **reliability 与 flexibility 的比较**。当你为每日 reports 而 pulling data 时——而你今天 writing 的 [query](https://technically.dev/universe/query) 看起来与昨天、前天写的极其相似——data warehouse 提供的 structure 就很不错。但如果你是在为一次性的 ML project 而 gathering 和 working with data，那么这份 overhead 可能不值得你花时间。

Schema on read 和其他选择一样，也是一种 tradeoff。它意味着 store data 更容易——因为你在放入 data 时，不需要 clean 或 structure 它们——但到了 analysis 的时候，你就有更多工作要做。让 unstructured data 在没有任何 schema 的情况下堆放着，也可能导致更长期的 data hygiene 和 governance issues。

![data warehouse data](<media/74dc84a56ad52eaa6b3c109dfec2aacdee808c19-1643x1049.jpg>)

这就是为什么——与大多数 technology choices 一样——在 warehouses 和 lakes 之间作决定，最终取决于 use cases。亲爱的读者，如果有什么心得是我希望留给你们的，那就是这一点。

因此，一般来说，对大多数公司而言，问题并不是“data warehouse _还是_ data lake”——而是**如何最有效地配合 use 这两者**。至少在 SaaS 领域，大多数 startups 会从 data warehouse 开始，之后随着它们 generating 更多 unstructured data、公司不断成长，才可能投入 data lake。

#### 🚨 易混淆提醒

如果你看到“unstructured”这个 keyword，心想……这不就是 [NoSQL](https://technically.dev/posts/whats-nosql) 吗？NoSQL 仍然是一种 database——它是_专门_用于 unstructured data 的，而且通常 supports production use cases。Data lakes 实际上只是用于 storing analytical stuff 的巨大 buckets——它们并不是为 running apps 而设计的。

## 常见的 data lakes + DeltaLake

人们实际使用哪些 data lakes？

最常见的 data lakes，其实就是各大 [cloud](https://technically.dev/universe/cloud) provider 提供的 native object storage products。[AWS’s](https://technically.dev/posts/aws-for-the-rest-of-us) object storage solution——[S3](https://aws.amazon.com/s3/)（Simple Storage Service）——可能是目前使用最广泛的 data lake。S3 是一种 general purpose product——你最喜欢的 apps 可能就用它来 store profile pictures——不过 AWS 还有一些 [ancillary products and services](https://aws.amazon.com/big-data/datalakes-and-analytics/)，可以对它进行 format，以便作为 data lake 使用，例如 [LakeFormation](https://aws.amazon.com/lake-formation/?whats-new-cards.sort-by=item.additionalFields.postDateTime&whats-new-cards.sort-order=desc) 允许你为 S3 中的 data 设置 data access policies。

在 [open source](https://technically.dev/universe/open-source) 领域，[HDFS](https://hadoop.apache.org/docs/r1.2.1/hdfs_design.html)——即 Hadoop Filesystem——是最早获得主流欢迎的 data lakes 之一。它是一个 [framework](https://technically.dev/universe/framework)，用于跨多个 [servers](https://technically.dev/universe/server) setting up distributed file systems，团队也用它来 storing unstructured data。

#### 🖇 工作中的例子

在 DigitalOcean，我们曾用 HDFS 作为 data lake，最后才 migrating 到 Snowflake。为了 manage schema 这部分，我们使用了 Hadoop ecosystem 中的另一个组件 [Hive](https://hive.apache.org/)，将 raw data organize 为 partitions，并针对它们 write SQL。最终结果是：一块块 data 作为 objects stored 在 HDFS 中，上面再有一个 system 来 query 它们，就像它们是一系列 database tables 一样。

![dfs health summary](<media/d2a65c4f75f3d9fed7488dd14f485977049fcc49-1301x744.png>)

最近，来自 [Databricks](https://technically.dev/posts/what-does-databricks-do) 的一些 open source tech 引起了不少关注。他们称其为 [DeltaLake](https://databricks.com/product/delta-lake-on-databricks)，并声称它能同时带来 data warehouses（structure）_和_ data lakes（unstructured、flexible）两者的最佳之处。引用我自己说过的话：

> _“新的 [Delta Lake](https://databricks.com/product/delta-lake-on-databricks) product 声称，能让你在 querying data lake 时获得 data warehouse speeds，从而让 storage costs 保持在很低的水平。从实现上说，Delta Lake 是一个 open source layer，位于你常用的 data lakes（例如 S3 或 HDFS）之上。我想，[这个 open source version](https://delta.io/) 最初来自 _Databricks_，但他们似乎在借一家名为 [LF Projects](https://lfprojects.org/) 的 shell company，刻意掩盖这一事实。要是我主持一档真实犯罪播客就好了……”_

这能否持续下去，还有待观察（参见[这篇关于从 DeltaLake migrating 到 Snowflake 的文章](https://www.netlify.com/blog/2021/08/10/how-the-netlify-data-team-migrated-from-databricks-to-snowflake/)），不过值得留意。