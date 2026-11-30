# Snowflake 是做什么的？

Snowflake 向 analytics 和 data science teams 销售功能强大的 cloud data warehouse。

Snowflake 是一个 cloud [data warehouse](https://technically.dev/universe/data-warehouse)。Data teams 用它来 store 和 query 他们的 analytical data。

你可能已经注意到，Snowflake 现在把自己称为“AI Data Cloud”。2 年前，它还只叫“Data Cloud”，而在那之前，我敢肯定它还有过别的名字。不要让这些 marketing 分散你的注意力，忘记 Snowflake 实际上是什么：它就是一个附带了几样有趣玩意儿的 data warehouse。

## 回顾：Data Warehouse 是什么？

一个 data warehouse 是经过专门设计、用于 holds analytical data 的 [database](https://technically.dev/universe/database)。它是为 handle 由 data scientists、analysts 和 machine learning engineers 编写的 long、complicated queries 而构建的。

如果你还不太清楚 data warehouses 是做什么的，现在正适合读一读[这里的原文](https://technically.dev/posts/whats-a-data-warehouse)。它涵盖了：

-   为什么我们为 apps 和 analytics 使用 separate databases
-   data 如何通过 [ETL or ELT](https://technically.dev/posts/whats-etl) 进入 warehouse
-   analytical queries 的 Typical types，即常见类型

data warehouses 让人困惑的一个原因，是弄不清它们究竟是什么。答案是，一个 data warehouse 同时涉及以下两点：

-   用来 store 你的 data 的另一个地方（一个 separate database server）
-   另一种 storing data 的方式（新的 data sources、structures 等）

大多数拥有 data teams 的公司，至少会在两个 separate 的地方处理 data：它们的 [production database](https://technically.dev/universe/production-database)，以及一个 data warehouse。production database 只包含与其 app 的 core operations 相关的 data（users、business concepts 等）。而 data warehouse 则可能包含其 production data、payment data、website traffic data 的 copies，以及许多其他东西——[任何 data team 想要 analyze 的内容](https://technically.dev/posts/how-do-product-analytics-work)。

![transactional vs analytical](<media/7add6b0fea9300b9e74e1ea3a8a894ab529b4b9e-1267x826.png>)

data warehouses 有着丰富的历史，其 state of the art 也一直在变化。有一段时间，teams 在同一种 database software 上 ran 它们的 data warehouses，而这些 software 也为它们的 [production databases](https://technically.dev/posts/the-details-production-databases) 提供支持，比如 PostgreSQL。在过去 10 年里，Hadoop ecosystem 曾风靡一时（根据我的亲身经历，这是一条非常棘手的路）。

如今，大多数 startups（以及越来越多的 big companies）都在使用 **cloud native, fully managed data warehouses**。当你购买 Snowflake 或 BigQuery 这样的产品时，它们会全权负责 infrastructure，你完全不需要 manage 任何 servers。

基本亮点如下：

-   采用 Fully managed infrastructure（不需要碰 servers，具备 automatic scale 等能力）  
-   采用 Pay per use model：通常按 $/storage 和 data queried 的 amount 计费
-   提供流畅的 browser-based user interfaces，用于 managing permissions 和 data

这些产品正在彻底占领 market——Snowflake 曾是[有史以来最大的 tech IPO](https://edition.cnn.com/2020/09/16/investing/snowflake-ipo/index.html)（哈哈）。

## 销售 storage 和 compute

从本质上说，Snowflake 只是一个 data warehouse as a service，而这样的产品有很多（BigQuery、Redshift 等）。我们会逐一介绍它的主要 components，但请记住，关于 BigQuery，也完全可以写出一组非常相似的段落。

说到底，Snowflake 提供的“product”其实只是一个让你 store analytical data、然后对它进行 [query](https://technically.dev/universe/query) 的地方。以下是它们划分 product offering 的方式：

![Snowflake architecture diagram showing compute and storage separation](<media/8686ec7cde19248043c7bb9b8481f8b54160ffb4-1154x1132.png>)

### storage 与 compute 的 separation

现代 [cloud](https://technically.dev/universe/cloud) data warehouses 的一项重大 innovations，就是 storage 与 compute 的 separation。回想一下，data warehouse 的独特之处在于，它是为大得要命的、complex、long queries 而构建的。因此，让这些 queries 在各自的 [servers](https://technically.dev/universe/server) 上 _run_，也就是在与 data 所在的 servers 相 separate 的 servers 上运行，可以大幅 improve performance。

在 Snowflake 中，storage 与 compute 是 separated 的：

-   **Storage**：Snowflake 会负责你的 data 如何被 stored：它们会在幕后 optimize 它、compress 它、处理 [metadata](https://technically.dev/universe/metadata) 等
-   **Compute**：Snowflake 允许你 create 任意数量的“virtual warehouses”，以便在上面 run 你的 queries

Snowflake 中的一个“virtual warehouse”，基本上就是用于 running analytical queries 的 dedicated server。你可以直接在 Snowflake [UI](https://technically.dev/universe/ui) 中 create 和 configure 任意数量的它们：

![new warehouse dialog](<media/8686ec7cde19248043c7bb9b8481f8b54160ffb4-1154x1132.png>)

Snowflake 选择把这些东西命名为“warehouses”，显然有点让人困惑，因为 Snowflake 本身就是一个 data warehouse；为此，它们的 marketing team 真该挨个小小的教训。如果你正在好奇那些 _credit_ 是什么，请继续往下看。

总之，这里需要记住的是，你的 queries 正在 running 的 servers，与 data 被 stored 的 servers 并不相同。这让 Snowflake 能够：

-   在幕后 **Optimize 你的 data 被 stored 的方式**，而不必担心如何向你 expose 它（它们的成本更低，你的速度更快）
-   **对你的 query resources 进行 Scale up，而且可以 infinitely 扩展**。需要 run 一个巨大无比的 query？只需 create 一两个新的 virtual warehouse。不再需要它们了？把它们 Shut down！
-   **Separate 各个 query performance，让 long running queries 不会 affect 你正在 running 的其他 queries 的 performance**

在实际使用中，并不是每个 Snowflake user 都会 create 多个 virtual warehouses，但这里重要的是 architecture。

## Accessing 你的 Snowflake data

Snowflake 提供了许多不同的方式，让你 query 和 access 已 stored 在它们的 systems 中的 data。下面是其中几种主要方式。再次强调，这些方式不一定与其他 warehouses 有所不同。

### 1) 通过 Snowflake UI

Snowflake 有一个 web interface，你可以通过 browser 来 access 它。除了其他功能外，它还允许你 create worksheets，在其中针对你的 warehouse 编写 [SQL](https://technically.dev/universe/sql)。我们将在下一节更深入地介绍这个 UI。

### 2) 通过 [Snowflake Python SDK](https://docs.snowflake.com/en/user-guide/python-connector.html)

如果你正在用 Python 进行 Data Science，就可以通过[他们的 Python package](https://pypi.org/project/snowflake-connector-python/) 来 access 你的 Snowflake data。和大多数用于 programming languages 的 database wrappers 一样，它并没有多么令人惊艳：它主要只是几个用于 [authentication](https://technically.dev/universe/authentication)、然后用于 executing queries 的 functions。下面是一个 simple query 的 example：

```
conn = snowflake.connector.connect( ... )cur = conn.cursor()cur.execute('select * from products')
```

### 3) 通过他们的 command line interface (SnowSQL)

虽然从技术上说，它显然是 built on top of Snowflake Python package 的，但 [SnowSQL](https://docs.snowflake.com/en/user-guide/snowsql.html) 是 Snowflake 用于与你的 Snowflake data 进行 interacting 的 command line interface (CLI)。如果你想用自己的 [Terminal](https://technically.dev/universe/terminal) 来 write queries，就可以这样做。

![terminal warehouse created](<media/b54e797f5c137d24f8b9b6a7c7e3c59e9d5b6e2a-680x327.png>)

### 4) 其他 connectors 和 drivers

除了 Python connector（可能是 connectors 中开发得最完善的选项），Snowflake 还为 [JavaScript](https://technically.dev/universe/javascript)、Go、.NET、PHP、Java 等提供了其他 connector。这些 programming languages 的 use cases 则更不明确一些——你可能需要在这些更偏向 application 的 languages 中 access Snowflake data，作为 operational [Machine Learning](https://technically.dev/universe/machine-learning) model 的一部分，但我也不确定。

#### 😰 不必纠结细节

如果这些具体细节让你摸不着头脑，只需记住，实际 access 你的 Snowflake data 有好几种不同方式，从老牌的 SQL 到 native programming language packages 都有。

## Snowsight，也就是 Snowflake 的 UI

与过去的 data warehouses 相比，Snowflake 最出色的地方之一，就是它的 web interface 非常 rich 且 powerful。你可以从 snowflake.com log into 你的 account，做很多事情。

你可以查看你的 data，细到具体的 tables 和 columns：

![snowflake table view](<media/13b20178bc6abefacca28b0d4a526faf18a8197c-2048x1250.png>)

你可以在 Snowflake 名为 Worksheets 的 feature 中 write SQL queries：

![snowflake sample data](<media/9086000edc2c23300b846bcec4d9f1f0cdde83db-2048x1261.png>)

查看和 adjusting administrative information settings，例如 analyzing 你的 usage，都很简单：

![aws usage dashboard](<media/fe0c06ec9c9c8ee58f01eb045017d9c80722d707-2048x1248.png>)

## Snowflake 的 marketplace

Snowflake 比较有意思的 features 之一是它的 marketplace。在这里，Snowflake users 可以找到有意思的 datasets、data applications 和其他 data products，并能在自己的 Snowflake environment 中轻松 used 它们。

marketplace 中的 data 基本上有两大 types：

-   **Public, free datasets**——例如 lookup tables（用于 finding zip codes 之类）、medical data、weather 等这类 public 内容。
-   **Proprietary connections with other tools**——例如与 Hubspot 和 Mixpanel 的 connections。

public datasets 倒没什么，自己 find 和 upload 它们并不太难。但这里的第二类很有意思，也暗示着 Snowflake 开始涉足 data moving 业务。基本想法是，如果你在用 Hubspot 之类的工具，它们会把你的 marketing data storing 在自己的 internal databases 中；将其与 Snowflake 进行 connecting，就会在你的 warehouse 中生成这些 data 的一些 carbon copies，无需 configuration。

![hubspot crm platform](<media/e9a505413cb0fc62addba831e971b3578213faf7-2048x1432.png>)

除了 data marketplace，Snowflake 还有一个相似得让人困惑的 feature，叫作 **partner connect**。根据 [documentation](https://docs.snowflake.com/en/user-guide/ecosystem-partner-connect.html)，partner connect 似乎是一种获取相关 software 免费试用的方式，例如 [dbt](https://www.getdbt.com/) 或 [Domo](https://www.domo.com/)，同时会将这些 accounts automatically integrating 到 Snowflake 中。

![partner connect categories](<media/d027b914e4197ce5d88a9fa80f2e3acd36215817-2048x1228.png>)

## Snowflake 的 AI capabilities

正如我一直说的，没有哪家公司能抵挡把 AI 放进自家 products 的强烈冲动。Snowflake 也不例外。2024 年，他们推出了 [Snowflake Intelligence](https://www.snowflake.com/en/news/press-releases/snowflake-unveils-snowflake-intelligence-the-future-of-data-agents-for-enterprise-ai/)：它让 business users 可以 create 'data agents'，通过 natural language 来 analyze 他们的 Snowflake data 并对其 take actions，而不需要 technical knowledge 或 coding skills。这些东西实际 work 得怎么样，仍有待观察。不过，值得注意的是，Snowflake 希望触及 organizations 内更广泛的受众——不只是 data scientists 和 engineers，也包括 business analysts，以及其他需要从 data 中获得 insights 的 non-technical users。

这些东西实际 work 得怎么样，仍有待观察。不过，值得注意的是，Snowflake 希望触及 organizations 内更广泛的受众——不只是 data scientists 和 engineers，也包括 business analysts，以及其他需要从 data 中获得 insights 的 non-technical users。

## Snowflake 的 pricing

简单补充一下 [Snowflake 如何 prices](https://www.snowflake.com/pricing/)，因为这在社区里多少是个话题。理论上，cloud data warehouse 的一大好处是，你只为自己实际 use 的部分付费，而不必在一大批 servers 上投入数百万美元的 fixed costs。不过，Snowflake 按一种叫作 **a credit** 的 unit 向你 charges：

![snowflake edition comparison](<media/b75efc1a70d156c996166b0c124567699bcc15a6-2048x1255.png>)

那么，你在这里买的究竟是什么？

Snowflake 中的每种 resource——无论是 storing data、对它 querying，还是 using 围绕它的 cloud services——都以 [credits per hour](https://docs.snowflake.com/en/user-guide/credits.html) 来计费。例如，如果你已经 set up 一个 virtual warehouse 来 query 你的 data（回想一下：这是 Snowflake 对其用于 compute 的 servers 的称呼），并选择了“X-Small” size，那么它每小时会花费你 1 credit。如果你使用的是 standard plan，那就是 $2/hr，看起来还算合理。

credit model 存在一些争议。有些人更希望 Snowflake 直接按他们正在 using 的 resources 向他们 charge，并以各自特定的方式为每种 resource 进行 price。