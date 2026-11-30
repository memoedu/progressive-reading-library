# 你的 data team 在用什么：analytics stack

深入了解 data teams 用于开展工作的各种 tools。

知道这件事的人不多，不过 Tolstoy 在 1869 年完整发表《战争与和平》之前，[最初给它起的标题是](https://www.youtube.com/watch?v=qqS1Ty79mOE)：_Analytics：它到底有什么用_。而在 Technically，我们也经常琢磨同一个问题。自从 Snowflake 凭借——_看看笔记_——[$80B market cap](https://www.google.com/search?q=%24snow&oq=%24snow&aqs=chrome.0.0i433i457j0j46i175i199j0l3j0i395l4.3372j1j7&sourceid=chrome&ie=UTF-8) 引爆互联网以来，所有人——无论身处 tech、finance，还是其他 industries——都开始更加关注 analytics stack。他们有这些问题：

-   这些 data analysts 在用什么？
-   这个不断出现的“analytics engineer”职称是什么？
-   为什么会选择使用 Snowflake，而不是 BigQuery 或 Redshift？
-   Segment 是做什么的？Fivetran 又是什么？
-   Looker 怎么样了，dbt 又是什么？

别担心——虽然我在攻读 Data Science 专业期间可能没学到多少东西，但在 analytics teams 工作的这几年，让我掌握了必要的知识，足以照亮这些恼人的 jargon 所笼罩的重重黑暗。

## 几点免责声明

和往常一样，先说明几点，免得我还得应付愤怒的评论：

**→ Analytics stacks 在很大程度上取决于 company**

我曾在 5+ 家不同的 companies 从事 data 工作，它们的 analytics stacks 都非常不同。你选择的 infrastructure **在很大程度上**取决于你的 budget、technical history、stakeholder needs，以及在职人员的类型。它**并非**一套方案适合所有情况。

**→ Analytics stacks 与 Data Science stacks 非常不同**

Data _Science_——或者按我个人的 definition，指 creating 和 utilizing predictive models 来 drive business value 的实践——与 analytics 是 distinct 的，而这种 distinction 超出了本文的范围。只需知道，Machine Learning 自成一体，有它自己的 tools，我不会在这里介绍那些 tools。不过，话虽如此，Machine Learning stacks 通常会与 analytics stacks **overlap**，并且依赖某些相同的 tools（例如 data warehouses）。

**→ 这个世界一直在变化——别在未来读这篇文章**

在我进入职场的短短几年里，用于 analytics 的 tooling 已经发生了剧变。说真的，整个 analytics practice——尤其是 team organization 和 roles——都与我本科毕业时完全不同了。我记得是 Yogi Berra 说过：“变化是唯一不变的事物”，他的智慧也同样适用于这个领域。

**→ 这些内容并不 exhaustive**

在 data ecosystem 中有数千种可用的 tools，不可能全部介绍。我也并未全部使用过，甚至并不知道所有这些 tools。所以，如果你觉得我遗漏了什么，尽管[联系我](mailto:justin@technically.dev)！

## analytics stack——从 10K 英尺高处俯瞰

任何 [analytics](https://technically.dev/universe/analytics) stack 的目标，都是能够**用 data 来 answer 关于 business 的 questions**。这些 questions 可以很 simple：

-   我们有多少 active users？
-   我们上个月的 recurring revenue 是多少？
-   我们这个季度达到 sales leads 的 goal 了吗？

但它们也可以是 complex 且 bespoke 的：

-   user 在第一天的什么 behavior indicates 他们很可能会 sign up for 一个 paid plan？
-   对于拥有 more than 50 employees 的 customers，我们的 net dollar retention 是多少？
-   过去 7 天里，哪个 paid marketing channel 最 effective？

Answering 这些 questions 需要一整套 tools 和 instrumentation，以确保所需的 data 已经就位。你可以把一个出色的 analytics stack 的 **end product** 想象成一个 formatted 得整整齐齐、实用的 [data warehouse](https://technically.dev/universe/data-warehouse)，里面装满了像“user\_acquisition\_facts”这样的 tables，让 answering 上述 questions 变得像一条 basic [SQL](https://technically.dev/universe/sql) query 一样简单。 \\

但通往这个目标的道路崎岖而凶险。你实际需要的 data **散落各处**，siloed 在不同的 tools 中，而这些 tools 又有不同的 interfaces。它是 **dirty** 的，需要 reformatting 和 cleaning。它**一直在 changing**，需要 maintenance、照料和周到的 monitoring。analytics stack 及其相关工作的核心，就是让这些 data 处于你需要的 format 和 location。

基本内容：

1.  **data 从哪里来**：[production](https://technically.dev/universe/production) data stores、instrumentation、SaaS tools 和 public data
2.  **data 去哪里**：managed data warehouses 和 homegrown storage
3.  **data 如何 moves around**：[ETL](https://technically.dev/universe/etl) tools、SaaS connectors 和 streaming
4.  **data 如何准备就绪**：modeling、testing 和 documentation
5.  **data 如何被使用**：charting、SQL [clients](https://technically.dev/universe/client)、sharing

每个部分，我们都会列举几种常用于完成相应工作的 tools。

## data 从哪里来

在 data warehouse 中，那些整整齐齐、formatted、joined 的 data——也就是组成 dashboards、models 和 slide decks 的 data——总得有个来源。它们通常来自以下四个地方之一：

##### 1\. Production data stores（生产数据存储）

几乎每个 app 背后都有一个 [database](https://technically.dev/universe/database)、一系列 databases、一个 stream；总之是某种 data。如果你使用的 app 允许你 log in，就会有一个 database 来 store user information。你在 Gmail 中的 emails 被 stored 在一个 database 中。你的 tweets 也被 stored 在一个 database 中。在许多情况下，这些 data 对 analytics 其实相当有用。你或许可以从 users database 中 answer“我们有多少 active users？”之类的 questions，诸如此类。

说到 tools，市面上确实有数千种 databases，从 relational 的（Postgres、MySQL、MSSQL 等），到 [NoSQL](https://technically.dev/universe/nosql) 的（MongoDB、Firebase、DynamoDB），再到 streaming 的（[Kafka](https://technically.dev/universe/kafka)，不过显然 [Kafka 并不是 database](https://materialize.com/kafka-is-not-a-database/)）。

##### 2\. Instrumentation（埋点）

如今更流行的是为你的 product 进行 **instrumenting**，也就是每当 user 在 product 中做了什么，就 firing 一些小小的“events”。这些 events 会进入 database，并可用于日后回答问题。如果 user 在你的 app 中 clicks 了“settings” tab，你可以 automatically fire 一个这样的 event：

```
{  name: “settings_tab_clicked”,  user_id: “e2uirh2837yrfh4ur3f34”,  user_email: “justin@technically.dev”,  created_at: “2021-01-01”,} 
```

现在，如果我好奇 users 多久 click 一次“settings” tab，只需用 basic SQL 来 aggregate 这些 events。从 events 而非 production databases 中获取 information 的这种转变，被称为 _Event Driven Analytics_，而且正在[日渐流行](https://www.littlemissdata.com/blog/givemedata)。

Instrumentation 大多在 code 中完成，teams 往往（通常？）会 manually 完成它。不过，[Segment](https://technically.substack.com/p/what-does-segment-do) 也提供了用于 firing 和 managing 这些 events 的 library 与 [infrastructure](https://technically.dev/universe/infrastructure)，而且正变得相当流行。我们也开始看到像 [Iteratively](https://iterative.ly/) 这样的新 startups，帮助 teams manage 和 test 它们的 product events。

##### 3\. SaaS tools（SaaS 工具）

Businesses 使用 Salesforce、Hubspot 和 Stripe 等 tools 来 run operations，而这些 tools 会 output 有价值的 data，对回答关键 business questions 至关重要。如果你通过 Stripe 处理 billing，_那里_就是你的 revenue data 的来源。Salesforce 中有关于你的 deals 如何通过 sales process 的有趣 information、关于你的 leads 的 demographic data，等等。

难点在于把 data 从这些 Saas tools 中**取出**，再**放入**一个能将它与所有其他 data 一起 analyze 的地方，也就是 warehouse。后面的章节会进一步讨论。

##### 4\. Public places / demographic data（公共来源／人口统计数据）

这种情况不太常见，但 teams 有时会从 public sources 中 source data，或者使用 Clearbit 这样的 enrichment providers，获取关于其 customers 或 site visitors 的 information。我们也开始看到像 [Iggy](https://docs.askiggy.com/docs) 这样的 domain-specific providers，以服务形式提供 high quality data。

## data 去往哪里

如今的共识是，要做 analytics，你需要一个 **data warehouse**，把所需的全部 data centralized 在**一个 location**，并针对 **large queries** 进行 optimized，使其能够 <strong>run fast</strong> （关于为什么不能直接 [query](https://technically.dev/universe/query) 已有的内容，可[在这里进一步阅读](https://technically.substack.com/p/whats-a-data-warehouse)）。

一般来说，building 和 maintaining warehouses 曾经相当烦人，需要 specialized infrastructure 和 expertise。不过如今（谢天谢地），我们正处在 managed data warehouses 的黄金时代，你可以付钱给 Snowflake 或 BigQuery，让它们替你处理这些繁琐事务（当然，价格不菲）。

##### 1\. Managed data warehouses（托管式数据仓库）

这个领域的三大厂商是 [Snowflake](https://www.snowflake.com/)、[BigQuery](https://cloud.google.com/bigquery)（来自 Google）和 [Redshift](https://aws.amazon.com/redshift/?whats-new-cards.sort-by=item.additionalFields.postDateTime&whats-new-cards.sort-order=desc)（来自 Amazon），新加入的厂商（[Firebolt](https://www.firebolt.io/)）也获得了一些媒体关注。这些 solutions 很贵，但它们免去了 manage [servers](https://technically.dev/universe/server) 和 infrastructure 的需要，让 analytics stack 简单了 <strong>许多</strong> 。

我经常被问到，为什么 teams 选择 Snowflake 而不是 BigQuery，也经常被要求 analyze 这些不同 products 各自的优点。我本人用过全部 3 个主流产品，performance 各不相同，不过这主要取决于 architecture 和 data types。这个问题**没有放之四海而皆准的答案**：companies 通常会根据 cost、feature set、[integrations](https://technically.dev/universe/integration) 和 portability 来 evaluate solutions（例如，Snowflake 是 multi-[cloud](https://technically.dev/universe/cloud)，算是吧）。

##### 2\. 自己搭建的东西

如果你出于 cost、security 或 feature 方面的考虑，想 build 自己的 data warehouse，有许多 [open source](https://technically.dev/universe/open-source) software 可供使用。一种流行的 stack 是 [Hive](https://hive.apache.org/) 运行在 [HDFS](https://hadoop.apache.org/docs/r1.2.1/hdfs_design.html) 之上，两者都属于 Hadoop ecosystem。我也见过在这里将 [Presto](https://prestodb.io/) 用作 query engine，运行在 [Mesos](http://mesos.apache.org/) 这类用于 compute management 的东西之上。

## data 如何流转

一旦清楚掌握了 data 从哪里来、将进入哪个 warehouse，你就需要开始考虑如何把它从一个地方 move 到另一个地方。这部分 stack 的目标，是将 data **从 siloed systems 中取出**，再**放入你的 centralized warehouse**，让你可以在那里随意 query 它。

##### 1\. Workflow orchestrators（工作流编排器）

将 data 从 source systems 中取出并放入 warehouse，通常不是简单的“拿起来搬过去”这类 operation——你通常会想[在途中对这些 data 做许多事情](https://technically.substack.com/p/whats-etl)，比如 transform 它、clean 它（见下一节）。对于拥有 complex datasets 的较大 companies，你可能会看到这样的 pipelines：仅仅为了 build warehouse 的一个小部分，就要 rely on 20+ 个不同的 source tables。这类 Pipelines 通常用这样的 diagrams 来 represented：

![airflow dag](<media/29ce130260c295d8140a3d8f8fb82f977490224c-580x257.png>)

Workflow orchestrators 帮助 teams build 这些 complex pipelines，确保它们按时 run，并在出问题时向你 alert。这个领域最流行的 open source tool 是 [Airflow](https://airflow.apache.org/)，[Luigi](https://github.com/spotify/luigi) 仍在坚持，而后起之秀 [Prefect](https://www.prefect.io/) 和 [Dagster](https://dagster.io/) 也掀起了一些波澜。

在 DigitalOcean，我们用 Airflow 来 author 这些 complex data pipelines。思路是从诸如我们的 这样的 source locations 中取出 data，将其 move 到 warehouse，再以一种便于 report 我们的 invoices 和 revenue 的方式 aggregate 它。

我[在这里](https://technically.substack.com/p/the-details-etl)更深入地写过这个领域。请注意，有些 architectures 可能会先将 source data copy 到 warehouse，再 transforming 它，而不是在途中完成：这就是 ETL (extract - transform - load) 与 ELT (extract - load - transform) 之间的区别。虽然我主要是在 [machine learning](https://technically.dev/universe/machine-learning) 的语境中见到它，但有些 teams 确实会用 [Apache Spark](https://spark.apache.org/) 来 author distributed data pipelines。如果你听说过 [Databricks](https://databricks.com/)，那就是它们的赚钱方式——卖 Spark。

##### 2\. SaaS Tools（SaaS 工具）

仿佛回应了全球 analytics teams 的祈祷，如今你可以使用 SaaS tools 来 move data，而不必 write 大量 code。这些 tools 通常面向位于 SaaS tools 中的 data sources，例如我们前面提到的一些工具（Salesforce、Hubspot 等）。

位于 Salesforce 或 Stripe 等 SaaS tools 中的 Data 有一个好处：它们有 <strong>fixed</strong> [schema](https://technically.dev/universe/schema)——对所有人而言，data 的 stored 方式基本上都是 identical 的。每家使用 Stripe 的公司都有（允许少许差异）identical 的 table names、column names 和 database structure——因为 Stripe 已经把一切设置好了。Salesforce 和 Hubspot 的情况也大体如此。而这种 consistency 让不依赖 custom code 的 move data 简单得多。

这类 data movement 最受欢迎的 tool 是 [Segment](https://technically.substack.com/p/what-does-segment-do)，它帮助你把 data 从 Salesforce 等 sources 中 move 到你的 warehouse，甚至其他你希望放入 Salesforce data 的 tools 中。[Fivetran](https://fivetran.com/) 是另一个受欢迎的选择；它的 open source 竞争对手 [Airbyte](https://airbyte.io/) 最近刚刚结束隐身状态，而 [Meltano](https://meltano.com/) 则提供了一个更偏 full stack 的选择。

##### 3\. Streaming（流式传输）

反复将 data 从 source moving 到 destination 的 model，并不是你 architect 自己的 systems 的唯一方式。随着围绕 Event-Driven Analytics 的共识逐渐落地，一种想法开始流行：所有 events 都应该直接被 streamed 到一个 central place，让 teams 可以 continuously **subscribe** 它们。Jay Kreps（Confluent 的创始人 + Apache Kafka 的共同创建者）在[这里](https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying)为这种思路写下了一篇宣言。

Streaming 是一项超出 analytics 本身的决策，通常会涉及 engineering teams，而且一般面向更偏 real time 的 use cases（即 user facing analytics、Machine Learning 等）。这类 streaming 的 default solution 是 open source 的 [Apache Kafka](https://kafka.apache.org/)，你可以通过 [Confluent](https://www.confluent.io/) 付费将其作为 managed service 使用；此外，还有 AWS 和 GCP 上的 closed source alternatives。新入场的 [Materialize](https://materialize.com/) 正在采取一种 SQL-centric approach。

#### 🚨 容易混淆，注意

这个领域的 Overlap 可能非常令人困惑——teams 可以使用上述 _全部三种_ categories，也可以只使用其中一种，或者一种都不用。在 developer tools 领域，公司之间“competitive”究竟意味着什么，比其他领域要微妙得多。

## 对 data 进行 Transforming 和 modeling

处于 source format 的 Data 很少会按照你的 analyses 所需的方式 organized。当你使用 ETL tools 将这些 data 从 source move 到 warehouse 时，通常会希望 apply transformations，使 data 具有更好的 format。除此之外，**如何 build 和 organize 一个 data warehouse** 本身就是一门艺术：我们应该有哪些种类的 tables？我们该如何 document 不同 columns 的含义？我们该如何 test，确认 data types 是 correct 的，而且没有东西被 duplicated？这就是 transformation 和 modeling tools 发挥作用的地方。

##### 1\. Modeling（建模）

Effective analytics teams 拥有所谓的 **data model**——也就是它们如何将 business 的 domain（users、dollars、activity）map 到实际的 underlying data。Modeling 涵盖 warehouse design 的几个重要方面：

-   **Definitions**——_user_ 是什么意思？_active_ 是什么意思？_recurring_ 是什么意思？也就是你如何将 concepts map 到你的 data
-   **Intermediate tables**——取用 common queries，对它们进行 scheduling，并将它们 materializing 为 warehouse 中的 tables（例如 daily\_active\_users）
-   **Performance 和 structure**——如何将 longer 和 wider tables organize 在一个能 optimizes query speed 和 cost 的 schema 中

Modeling 是一门古老得不能再古老的学问，直到今天，teams 仍然会付钱请 consultants 来研究它们的 business domain，并 intelligently map 到 data 应有的样子。[The Star Schema](https://en.wikipedia.org/wiki/Star_schema) 是一种相当受欢迎的 warehouse design 方法。

通常，modeling 一直被留给零散的 SQL files，以及通过 ETL tools 进行的 scheduling。但 [dbt](https://www.getdbt.com/) 这个通过 templated SQL 进行 data modeling 的 open source package，在过去几个季度里风靡一时。他们乘着“Analytics Engineer 兴起”的浪潮，提供了一套用于 building、testing 和 documenting 一个 warehouse 的完整 solution。我认为这里的老牌厂商是 [Looker](https://looker.com/)，它提供的诸多功能中，包括一种用于 data modeling、名叫 LookML 的 [markup language](https://technically.dev/universe/markup-language)。

##### 2\. Testing 和 monitoring

如今的 application codebases 会被 [checked into version control](https://technically.substack.com/p/whats-version-control-and-github)，在 deploying 之前进行 rigorously tested（但愿如此），并针对 performance issues 进行 monitored closely。Teams 开始意识到，data 也应该如此——pipelines 和 tables 应该定期被 tested，以避免 data mishaps 和 inaccuracies，并被 continuously monitored，让 uptime 尽可能接近 100%。

dbt 为在你的 warehouse 中 building basic testing 提供了 [native support](https://docs.getdbt.com/docs/building-a-dbt-project/tests/)，而 open source 的 [Great Expectations](https://greatexpectations.io/)，以及 [Monte Carlo](https://www.montecarlodata.com/) 和 [Datafold](https://www.datafold.com/)，则作为 standalone solutions 来解决 testing / monitoring 问题。

##### 3\. Documentation（文档）

只有你的 team 真正理解一个 warehouse，它才有用；如果没有一套 documentation 来解释各个 tables 的含义，以及它们是如何 built 的，你很快就会陷入困境。dbt 在这里再次凭借它的 [documentation feature](https://docs.getdbt.com/) 在关键时刻派上用场，而 [Atlan](https://atlan.com/) 和 [Metaphor](https://metaphor.io/) 等新来者则致力于让 [metadata](https://technically.dev/universe/metadata) 更 accessible。Open source 的 [Amundsen](https://github.com/amundsen-io/amundsen) 已经存在一段时间了。如果愿意，你也可以直接把这些内容放在 Google Doc 里。

## 对 data 进行 Visualizing 和 using

好了——你已经把 source data 整理妥当，已经 set up 用于 move 和 transform 这些 data 的 systems，已经有了一个组织完善且 documented 的 data warehouse，也已经 set up monitoring 和 testing，确保它始终保持这种状态。接下来呢？最后一步，就是实际针对你的 team 辛苦 curate 的 data 来 writing queries，并进行 visualizing。

##### 1\. 进行 Writing queries

如果你拥有你的 data warehouse 的 credentials，几乎在哪里都可以 write SQL。除了通过 command line 来 running SQL files，analysts 和 scientists 在用于 write SQL 的 software 上确实有数百种选择，从 [PopSQL](https://popsql.com/) 这样颇有现代初创公司风格的产品，到 [DBeaver](https://dbeaver.io/) 这样的老前辈。我怎么强调都不足以说明这类产品有多少，实在多得离谱。大多数 data warehouses 甚至允许你通过它们自己的 tools 来 write queries。

##### 2\. 进行 Visualization 和 sharing

对于从事 analytics 的人来说，制作 charts 和 graphs 最后可能成为整个 data workflow 中最令人烦恼的部分。通常，这是一套彼此脱节的操作组合：先 querying data，再将其 copying and pasting 到 Google Sheets 中，然后把那个 graph 通过 screenshotting 放进 slideshow（或者类似的东西）中。解决这个问题基本上有 4 种方式：

1.  **你喜爱的 tools** – 把 data 从你的 warehouse 中取出，放进一个熟悉的 tool，比如 Excel 或 Google Sheets
2.  **Visualization + modeling（可视化与建模）** – Looker 和 Tableau 这样的 platforms 内置了 visualization，但你必须接受它们的整个 ecosystem
3.  **在你的 SQL client 中** – 直接 visualize 你 write 的 SQL，比如在 PopSQL 或 [Numeracy](https://www.snowflake.com/blog/numeracy-investing-in-our-query-ui/) 中（安息吧）
4.  **独立的 Standalone dashboarding tools** – write SQL 并获得 charts，比如 [Metabase](https://www.metabase.com/) 和 [Redash](https://redash.io/)（安息吧）（这里与 #3 存在 overlap）

此外，还有 [Mode](https://mode.com/) 这样的 tools，基本上能让你完成上述所有事情，还能加入 Python 和 R。[Hex](https://hex.tech/) 这样的公司也能帮助你 visualize _并且_ share 你的工作成果。

在实践中，你会看到 teams 配合使用这四种方式（我以前任职时确实如此）。总体趋势是，visualization 对于这个领域的 tools 来说属于“必须具备”的能力，但未必是 differentiation 的所在。

## 一个 Practical example：这一切如何协同运作

为了让上述内容更具体，我们来看一个假想的 example。假设若干年后，越来越多像你们这样的忠实 subscribers 持续涌向 Technically，我们突然变成了一家拥有 data team 的大公司。我们希望对 business 拥有 **basic visibility**：

-   我们有多少 subscribers？
-   free:paid subscribers 的 ratio 是多少？
-   我们最有 valuable 的 referral channels 是哪些？
-   哪些 content 的 types 最受欢迎？

这个 team 的任务是 creating 几个 dashboards，其中放满 charts，并以 SQL 为支撑，让 management team 可以定期查看这些 data。下面是我们可能 build 的 stack：

**→ data 来自哪里**

Technically 被 hosted 在一个 web server 上。我们有一个 production **Postgres database**，其中包含 users 和 subscriptions，而且每当某个 user visits 一个 page 或 reads 一篇 content 时，我们都会通过 **Segment** 来 fire events。我们还使用 **Salesforce** 来 tracking leads，使用 **Stripe** 来处理 billing 和 subscriptions。

**→ data 去往哪里**

我们选择了 **BigQuery** 作为我们的 data warehouse，因为我们手头正好有不少 Google startup credits。

**→ 将 data 进行 Moving**

Technically 使用 **Segment** 将 data 从 Salesforce move 到 Hubspot，也反向 move，同时还用它把 Salesforce data 放入我们的 BigQuery warehouse。我们评估过使用 **Airflow** 来 author 更 complex 的 pipelines，不过目前还没有合适的 use case。

**→ data 如何准备就绪**

Technically 的 warehouse 通过 **dbt** 来 modeled 和 documented，我们还使用 **Great Expectations**，确保每次 pipeline run 都 returns 合理且 clean 的 data。

**→ data 如何被 used**

我们的 analysts 会在 **BigQuery** console 中、在他们自己使用的 **DBeaver** 等 clients 中，以及在我们 shared 的 **PopSQL** instance 中 write 他们的 queries。我们使用 **Metabase** 来进行 dashboarding 和 visualization。

总结起来，这就是我们的 stack：

-   Postgres / Salesforce / Stripe
-   Segment
-   BigQuery
-   dbt
-   Great Expectations
-   DBeaver / PopSQL
-   Metabase

这在现在是最先进的，不过两年后再来看，它可能就不是了。

#### 其他未包括的 tools

这个领域还有很多其他 tools，它们并不能完全归入 analytics stack，但与之相关，也值得了解。下面举几个例子：

**→ 从 Warehouse 到 SaaS 的 sync**

一个组织良好的 data warehouse，实际上不只是 data team 的资产，对 business 的其他部分也同样如此。[Census](https://www.getcensus.com/) 和 [Hightouch](https://www.hightouch.io/) 这样的 Sync tools，帮助 non-technical end users 将 warehouse data sync 到他们需要的 SaaS tools 中，比如（颇为矛盾地）Salesforce。

**→ 面向所有人的 Insights**

继续沿着让公司里的 non-technical end users 能够使用 data 这一主题，[Glean](https://glean.io/) 这样的 tools 可以帮助你把 modeled warehouse 以直观的方式 expose 给你的 sales、marketing、product 等 teams。可以想象一下，click 一个 graph 就能 drill in，等等。请注意，如果 implemented correctly，这也是 Looker 的 value proposition 的一部分。这里的老前辈是 [Amplitude](https://amplitude.com/)，它专门聚焦于 [product analytics](https://technically.dev/universe/product-analytics)。

（感谢 [Taylor Murphy](https://twitter.com/tayloramurphy)、[Claire Carroll](https://twitter.com/clairebcarroll) 和 [Barrald](https://twitter.com/barrald) 帮忙修改 😏）