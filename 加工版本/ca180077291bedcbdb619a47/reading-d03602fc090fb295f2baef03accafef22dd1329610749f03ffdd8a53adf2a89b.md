# dbt 能做什么？

dbt（没有大写字母）是一种工具，用于在你的 warehouse 中 transforming 和 organizing data。

## 简而言之

[dbt](https://www.getdbt.com/)（没有大写字母）是一种工具，用于**在你的 warehouse 中 transforming 和 organizing data**。它帮助 data teams 将 raw data 准备好，以便进行 analysis 并产生 impact。

-   **Data models** 是 effective data teams 的 core——它们将 business concepts map 到 cleaned、organized data 上
-   dbt 帮助 data teams 使用 SQL 来 **build useful、documented data models**，让公司的其他人也能从中受益
-   dbt 中的 Core concepts：**models**、**docs**、**seeds** 和 **runs**
-   dbt 与市场上的其他东西都不太一样，而且他们已经**与各类 tools 建立了 partnered 关系**

这个 [open source](https://technically.dev/universe/open-source) dbt product 获得了 engineering 和 data community 近乎狂热的支持；他们最近还完成了 [$150M Series C](https://technical.ly/philly/2021/06/30/dbt-labs-series-c/)。

## data model 究竟是什么？

#### 🔮 Dependencies（依赖关系）

如果你熟悉了 [ETL 是什么](https://technically.dev/posts/whats-etl)以及 [teams 使用什么来完成它](https://technically.dev/posts/the-details-etl)，理解 dbt 就会容易_得多_。你也需要熟悉 [data warehouse](https://technically.dev/posts/whats-a-data-warehouse) 这个 concept。

dbt 说白了就是一种用于 building data models 的工具。如果你在 data team 工作，大概知道这是什么意思。不过，唉，我亲爱的读者，如果你不在这样的团队里，可能就会觉得陌生。你听说过 machine learning models，但 data model 是什么？

### simple warehouse 的时代

首先来说 fundamentals。在[之前的一篇文章](https://technically.dev/posts/the-details-etl)中，我们谈过 data integration：

> _每家公司都对 data science 和 analytics team 抱有这样一种理想化的愿景：能够 full visibility 地了解 business 的经营情况、product 如何被使用、experiments 的表现，团队成员还都特别好看又有趣，等等。实现这一愿景的问题在于（这也是公司往往要等到 company lifecycle 较晚阶段才招聘 data teams 的部分原因），你回答重要问题所需的那些真实、冰冷而确凿的 data，通常散落在各处。而且它们还需要 cleaning。_

从 original sources gathering data、对其进行 cleaning，再将其放入 warehouse，这一 process 和 discipline 是一个繁琐且持续不断的 process，也占据了早期 data teams 的大量（大部分？）时间。

传统上，完成这件事有一个 three step process：先从 source 中 **extract** data，然后在传输途中对其进行 **transform**，以便 clean 它并为 analysis 做好准备，最后将其 **load** 到你的 data warehouse 中。Transformation 是在传输途中完成的，因为_先_把 raw source data 放入 warehouse，在财务或技术上都不可行。

不过，如今随着 data warehouses 变得更易使用、更便宜，而且我们已经[将 storage 与 compute separated](https://www.snowflake.com/blog/elasticitycomputeandstorageseparation/)，paradigm 正在改变——公司只是将 source data 直接送入自己的 warehouses，然后在那里处理它们。这被称为 **ELT**（因为 transformation 发生在 load 之后）。而这_非常重要_，因为它让 data transformation 变得像在你的 warehouse 中 writing SQL 一样简单。

### 为“Analysis”准备就绪的 data

Source data——换句话说，也就是你的 [production database](https://technically.dev/universe/production-database)、events，甚至 Stripe customers 的原貌——通常与你进行 analysis 时想要的 format 很不一样。你可能正在 capturing 像这样的 event data：

![resource event table](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/ca180077291bedcbdb619a47/media/0eac08b33145dcae6d0e9d1a33ca6319036686c7-1302x386.png>)

你如何从_这些东西_出发，去回答“我们最受欢迎的 product 是什么？”或者“我们的 retention numbers 是什么样的？”这样的问题？

答案是 **transformation**——data teams 编写 intermediate [SQL](https://technically.dev/universe/sql) queries，以一种更便于回答那些 high level questions 的方式 format 这些 data。下面是这类 transformations 的几个例子：

-   将所有不同 types 的 product events Aggregating 到一个 table 中
-   对你的 Stripe data 进行 Re-formatting，以按月 show MRR
-   将 website visits Grouping 为“sessions”，以便更容易地进行 analysis

Mature data teams 会有数百个这样的 transformations。当你把所有这些 group 在一起时，就得到了我们所说的 **data model**。拥有一个经过周密考虑、accurate、documented 的 data model，是当今 data teams 永恒的难题。而且这非常困难！Data 不断 changes，business 不断 changes，analysis needs 也一样。你可以认为，一个 model 由几样东西组成：

**从 business domain 到 data 的 mapping**。Businesses 有 users 和 revenue 这样的 concepts。但它们究竟_意味着_什么？user 是 signed up 使用 product 的人，还是为 product paid 的人？revenue 是否 include 你的 marketing team 发放的 startup credits？

**对 data 进行 transform 和 clean 的 SQL queries**。Data 在 source 中往往就是 dirty 的，需要 cleaning。这些内容，加上将事物 organize 并 name 到其 business context 中的 queries，将构成你的 model SQL 的大部分。

**说明各种事物含义的 Documentation**。我如何查明我们有多少 users？“address\_redacted”是什么意思？为什么有两个 tables 都包含关于我们 organizations 的 data？一套好的 documentation 能帮助 analysts 知道他们的 queries 应该从哪里 pulling，以及该如何 pulling。

### Data team structure（数据团队结构）

在深入了解 dbt product 之前，最后再说一下 data team structure，以及究竟是谁在使用这些 models。Data teams 是 fluid 的，它们的 structured 方式并没有放之四海而皆准的方案。不过，下面是其中可能存在的几种角色：

-   **Data engineer**——build complex data pipelines、connect [databases](https://technically.dev/universe/database) 等
-   **Data scientist**——build predictive [machine learning](https://technically.dev/universe/machine-learning) models 
-   **Data analyst**——基于 SQL 的 analysis、更深入的问题
-   ****[Analytics](https://technically.dev/universe/analytics)** engineer**——build data models
-   **Business analyst**——build dashboards

就 Model 而言，通常是 analytics engineer 和 data analyst 负责 building models，而 data analysts 和 business analysts（也）可能会 consume 这个 model。你可以把 data model 看作由 data team built、供公司其他人 consumption 的 **defined interface**（或 [API](https://technically.dev/universe/api)）。

## dbt product：核心概念 core concepts

[dbt](https://www.getdbt.com/) 是用于 building data models 的 toolset。它让 data teams 能够 run SQL 来 build models，为每个 table 添加 documentation，run tests 以 ensure data quality，以及做许多其他不错的事情。一个 dbt project 的主要 _output_ 是你可以 run 的一个 command（就是 `dbt run`），它会 runs 你的 SQL，并 builds 或 updates 你的 warehouse 中的 tables。

![data warehouse diagram](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/ca180077291bedcbdb619a47/media/ebd7205255ce8d2eefd504672feb9727b6c70f9a-1854x1491.jpg>)

### model（模型）

如果关于 dbt 只有一件事值得记住，那就是 model。一个 model 就是一个 SQL file，通常用于一个大的 SQL [query](https://technically.dev/universe/query)。你可能有一个 model，用来将你的 Stripe data 按 monthly increments 进行 format，另一个则用来将你的 marketing site events aggregate 为更 readable 的 format。Models 也可以 build on top of each other——你可能有一个 “core” model 来做一些 lower level cleaning，然后另一个 model uses 它来 build 你需要的 table。

每个 dbt model 最终都必须 creating 某种东西：要么是你的 warehouse 中的一个 **table**，要么是 **materialized view**。如果你不熟悉后者，可以把它看作一个 saved query。大多数 teams 会在自己的 warehouse 中 create 一个新的 project 或 [schema](https://technically.dev/universe/schema)，并让自己的所有 dbt models 都在那个 schema 中 result in 新的 tables 或 views。你的 “stripe\_monthly” model 可以被 configured 为 create 一个名为 analytics.stripe\_monthly 的 table。

#### 🔍 深入了解

即使你_可以_在别处 run 这个 SQL，并直接在你的 warehouse 中 store views，dbt 的好处之一仍是将你的 **所有** data model code 集中在同一个地方，通过 git 进行 versioned。

### Documentation（文档）

如果人们无法 use 你的 data model，它就没有任何价值。dbt 让你能够用 names、descriptions 和 data types 来 document 每个 table，甚至每个 table 中的每个 column。[dbt’s docs command](https://docs.getdbt.com/reference/commands/cmd-docs/) 的 output 是一个大的 JSON blob，但如果你付费使用 dbt 的 [cloud](https://technically.dev/universe/cloud) product，他们会提供一个不错的 [frontend](https://technically.dev/universe/frontend)，让你 view 这些 docs 并与之 interact。你也可以在 open source version 上[对它们进行 serve them locally](https://docs.getdbt.com/reference/commands/cmd-docs/)。

![dbt mrr model](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/ca180077291bedcbdb619a47/media/a64ac622ebc14f42afe98924f0c900ac62d08b4e-2500x1474.png>)

在 dbt 中 Writing SQL 很棒，因为他们提供了一些非常方便的 utilities。一个例子是 [**macro**](https://docs.getdbt.com/docs/building-a-dbt-project/jinja-macros/)：你可以用 macros 来 templatize repetitive SQL，就像在 code 中一样。还有一个例子：dbt 提供了一个神奇的小 utility，叫作 **reference**。如果你的任何 models 需要 [reference other models](https://docs.getdbt.com/reference/dbt-jinja-functions/ref/)，你可以 write ref(‘some\_table\_name’)，dbt 就会自动确定要按什么 order 来 run 这些东西（见下文）。

### Tests（测试）

与 software 一样，data 也需要被 unit tested，以确保一切都符合预期，没有 missing 的内容，没有 duplicates，等等。dbt 让你能够 write [column by column tests](https://docs.getdbt.com/reference/commands/test)，以 check for null values、specify 仅有某些 allowed values，并 validate unique primary keys。

### Seeds（种子数据）

如果你有需要带入 warehouse 的 external data——例如一个将 addresses maps 到 zip codes 的 CSV——你可以通过 [dbt’s seed command](https://docs.getdbt.com/docs/building-a-dbt-project/seeds/) 来完成。这是一种相当简单的方式，基本上就是将 CSVs 作为 tables upload 到你的 warehouse 中。

### Runs（运行）

dbt 中的一切最终都汇聚到一次 **run**，这基本上只是 running 你的所有 SQL 的一种花哨说法。当你输入 dbt run 时，它会 calculates 我们上面谈到的那个很酷的 dependency graph，并自动确定哪些 SQL queries 需要按什么 order 来 run。

![lineage graph](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/ca180077291bedcbdb619a47/media/057a6750921f20e24a72fd36c2f010462838bf00-2500x1332.png>)

在更 general purpose 的 [ETL](https://technically.dev/universe/etl) tool 中，例如 [Airflow](https://airflow.apache.org/)，你需要自己 build 这个 ordering。

通常，teams 会 schedule dbt runs（即 run 每个 model），让它们每天发生两次左右。[你可以用 cron 来完成这件事](https://technically.dev/posts/the-details-etl)，或者，如果你付费使用 dbt cloud，他们会替你完成。

## dbt 的 ecosystem 与 cloud model

关于 dbt，一个令人困惑的地方是，它在更广泛的 data ecosystem 中处于什么位置。它不完全是一个 ETL tool，也不是一个 warehouse，那么它到底是什么？他们与谁 compete？我们先从 dbt _不是_什么说起。

**dbt 不是 data warehouse**。dbt 不 store 任何 data，也不是 database。它与你的 [data warehouse](https://technically.dev/universe/data-warehouse) interacts，并从中 pulls data，以 build 新的 tables 和 views。

**dbt 不是 full service ETL tool**。dbt 仅支持 SQL——你不能 write 或 schedule Python、Scala 等。你不能 run Spark jobs。你对 dependency graph 没有 granular control。[你可以将 dbt 与 Airflow 一起 use](https://www.astronomer.io/blog/airflow-dbt-1)，而且配合得相当不错。

**dbt 不是 Looker 或 Tableau**。dbt 没有 visualization capabilities，也没有用于向 end users exposing attributes 的 native language。Looker 和 dbt 已经合作推出了[不少内容](https://info.looker.com/webinars/faster-data-modeling-with-looker-and-dbt-2)。

<strong>dbt（目前）还不是 full service testing</strong> [framework](https://technically.dev/universe/framework)。虽然 dbt 确实让你能够针对 data 来 run tests，但它不是一个 fully featured 的 unit testing 或 data diff tool。Datafold [最近写过关于一个 dbt integration 的文章](https://www.datafold.com/blog/datafold-dbt-integration/)。话虽如此，他们正在努力改进它，而且一位 community member 最近 [built 一个 package](https://hub.getdbt.com/calogica/dbt_expectations/latest/)，它能与 [Great Expectations](https://greatexpectations.io/) integrates。

说了这么多，我怀疑这些情况不会永远都成立。data tools 一向具有 expand horizontally 的特性。Snowflake 已明确表示，其目标是成长为一个 platform（而不只是 data warehouse），而我的直觉是，这将继续成为常态——因此，dbt 最终很可能也需要扩展 product suite 来与之匹配。

最后，分享两则有趣的小知识，供你一乐：

**dbt 是 open source 的**。他们有一个付费 cloud product，收费提供一些不错的 features——用于 docs 的 frontend、scheduled runs 等。他们仍在尝试完善它，而且它用起来确实有点别扭。

**dbt 实际上不是一家公司**。dbt 实际上是由一家名为 [Fishtown Analytics](https://www.fishtownanalytics.com/) 的公司制作的；这是一家 data consultancy，在他们从事——嗯——consulting 的时候，在内部 developed 了 dbt。_补记：自我写下这篇文章以来，_ _他们已将公司更名为“_dbt labs_”，而且它已不再是一家 consultancy。_