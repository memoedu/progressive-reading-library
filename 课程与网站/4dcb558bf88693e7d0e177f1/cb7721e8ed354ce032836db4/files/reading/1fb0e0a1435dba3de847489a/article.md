# 面向初学者的 Databases 指南

有 300+ 种 databases；它们各自都有什么用途？

![buzz lightyear nosql](<media/70cd41d07f1fb1a24465138ac17b2cbb6eb6b8e7-500x598.png>)

​市面上_至少_有 <strong>300+</strong> 种 [databases](https://technically.dev/universe/database)，而它们各自做的事情都有些不同。从 Postgres 到 Elastic 再到 Cassandra，store 和 query 你的 data 的方式几乎无穷无尽；大多数公司也会同时使用其中好几种。所以，当你的 engineering lead 告诉你，project 要额外花两周，因为他们需要 create 一个新的 data store 来进行 log analysis 时，这究竟是怎么回事？

容我先打个比方。

我最近迷上了烘焙，而选择用哪种面粉，竟然成了其中出乎意料的重要一环。每种面粉的 protein content 都不一样；更多的 protein 意味着更多的 gluten，而这（通常）意味着更厚实的面包。做酥点时，要用 protein 较少的面粉，因为你希望它们轻盈酥松。做披萨面团的面粉应该含有更多 protein，因为你希望它有嚼劲。然后还有通用面粉，它大致介于两者之间，你_可以_用它做任何东西，不过效果不会像为具体用途选对面粉那么好。

![flour types uses](<media/13c2f26aac86211406696c5ee17dd10ab3478f1e-1536x2048.png>)

Databases 基本上也是这么回事。每一种在 designed 时，都考虑了一组特定的 constraints。你_可以_拿其中任何一种做任何事情——其中有些比其他的更 general purpose——但如果你想获得尽可能好的面包成品，为你的 use case 找到合适的 database 就很重要。

要理解 database 的用途以及你为什么会使用它，可以问 2 个问题：

-   **data 是什么样的？**

从技术上说，你可以在任何 database 中 store 任何一份 data。Postgres 是 relational 的，但也 supports 大块的 text blobs。没有什么能阻止你把 user data 存入 [Elastic](https://technically.dev/posts/what-does-elastic-do)，进行 storing。尽管如此，许多 databases 在 designed 时，考虑的是 data 的特定 _types_ 或 _shapes_。graph database 是为 modeling 由 interconnected nodes 构成的 data 而打造的。Snowflake 是为 storing large analytical data sets 而打造的。每一种都有它经过完善、专门适用的 use case。

之所以 data type 很重要，_真正_的原因并不是 data 实际的 storage——记住，你可以在任何地方 store 任何东西——而是 data 的 **insertion 和** **retrieval**。说到这里……

-   **你需要用它做什么？**

data 的不同 types——甚至面向不同 use cases 的 data 的相似 types——也会以不同方式使用。一个很好的例子，是想想 transactional 的 [production databases](https://technically.dev/posts/the-details-production-databases) 与 [analytical databases](https://technically.dev/posts/whats-a-data-warehouse) 的区别：

-   **OLTP (online transactional processing)** – 这些是你为 application 中的 core data 使用的 databases，比如你的 user data。Data 不断地被 read 和 inserted。Queries 通常是 small 且 quick 的。Data integrity 是关键。
-   **OLAP (online analytical processing)** – 这些是你用于 analytics 和 data science 的 databases，比如 Snowflake 等。Data 被 sporadically read 和 inserted。Queries 通常是 large 且 complex 的。

由于 database 的 users 需要对其中的 data 做不同的事情，就必须以不同的方式 storing 这些 data。

OLTP vs. OLAP 是一个例子，但还可以用许多不同的方式来划分这些 use cases。有些 databases 在上面提供专门用于 analysis 的 UIs（比如 Kibana 和 Elastic）。另一些从一开始就是为 massive scale 而打造的。还有一些旨在相当好地 handle _许多_不同情况。无论你面对什么 database，思考它 stores 哪种 _kind_ 的 data，以及你需要_如何_使用这些 data，都是理解每一种 database 的关键。

## databases 的 3 个主要 categories 及其用途

虽然这种划分可能很粗略，但我觉得把 databases 看作 3 个主要 categories 很有帮助。有些 databases 可以 overlap，也可以跨越 categories。例如，有些 [NoSQL](https://technically.dev/universe/nosql) databases 是为 powering 你的 app 而打造的，但也有些 NoSQL databases 是用于 in-[memory](https://technically.dev/universe/ram-memory) 事务的（例如 Redis 从技术上说就是 NoSQL）。以下是主要的几类：

-   **为 user-facing app 提供 power 的 Databases** – 这些 production databases 会 store 你的 app 要 run 所需的 data。
-   **为 analytics 提供 power 的 Databases** – 用于 analysis、machine learning，以及 data team 所做的一切的 databases。
-   **为 operations 提供 power 的 Databases** – 用于 monitoring、logs、security，以及使上述工作得以进行的任何 internal processes 的 databases。

我们逐一看看这些 category，并为每一类介绍几个例子。

![types of databases](<media/c12b536119e4db0cebe6e4af7d2e6ed3e923fc68-2048x1552.jpg>)

## 为 user-facing app 提供 power 的 Databases

为 user-facing app 提供 power 的 [Databases](https://technically.dev/universe/database)——通常被称为 [production databases](https://technically.dev/posts/the-details-production-databases) 或 [production](https://technically.dev/universe/production) data stores——是 developers store 和 [query](https://technically.dev/universe/query) 其 app 要 run 所需的任何 data 的地方。你[在屏幕上看到的任何“data”](https://technically.dev/posts/the-details-frontends-and-backends) 都在这里。

-   **如果你是 Twitter**：tweets、user profiles、trending topics、DMs
-   **如果你是 Gmail**：emails、settings、spam filters
-   **如果你是 Amazon**：orders、users、credit cards

[Production databases](https://technically.dev/universe/production-database) 是为 support small 且 quick 的 queries 而打造的。最重要的是 data integrity 和 reliability——你可不想 lose 一个 order 或一张 credit card。

### User-facing DBs / Relational Databases（面向用户的数据库 / 关系型数据库）

[Relational databases](https://technically.dev/posts/whats-a-relational-database) 是 database 界的老前辈。它们存在的时间，几乎和 databases 本身一样久，如今也是 storing 你的 application 要 run 所需的 basic data 时的 default choice。Data 以一种 **very structured** 的 format 被 stored，其中对 tables、columns，以及 tables 如何彼此 relate 都有 rigid definitions；这样一来，queries 就能 run quickly and reliably。

[**Postgres**](https://www.postgresql.org/) 是一种 open source 的 [relational database](https://technically.dev/universe/relational-database)，最初 released 于 1997 年。对于开始开发新 app 的团队来说，它是标准的“boilerplate”选择之一。你可以自己在 [server](https://technically.dev/universe/server) 上 run Postgres，也可以付费请 Amazon 这样的公司[为你 run 它](https://aws.amazon.com/rds/postgresql/)。

[**MySQL**](https://www.mysql.com/) 也是一种 open source relational database，最初 released 于 1995 年。它是大多数团队会选择的另一种 database，不过，自从 Oracle 收购 Sun（因而也收购了 MySQL）之后，为 commercial use 而 _modifying_ MySQL code 就涉及法律后果。至于 MySQL vs. Postgres，简而言之，它们非常、非常相似，但在如何 handle data types、storage engines 以及其他一些方面，有[几个重要区别](https://kinsta.com/blog/postgresql-vs-mysql)。

[**MSSQL**](https://www.microsoft.com/en-us/sql-server) 是 Microsoft 的 proprietary [SQL](https://technically.dev/universe/sql) database。它在非常大的公司中很受欢迎，但在较小的初创公司中并非如此。

[**Oracle**](https://retool.com/blog/why-is-oracle-worth-260b/) 是有史以来第一个 commercial relational database。如今，它有着加利福尼亚州行动最迟缓公司的名声，但依然 powers 着非常多 Fortune 50 公司的 apps。和 MSSQL 一样，这是一种面向庞大组织、而非初创公司的 database。

[**MariaDB**](https://mariadb.org/) 是另一种 [open source](https://technically.dev/universe/open-source) relational database，出自 MySQL 最初的创建者之手。他们似乎对 Oracle 限制向 MySQL 提交 contributions 相当恼火（而且表现得有些不客气），所以他们着重强调 community 有多 open，以及 software 永远都不会要求 license。

[**SQLite**](https://www.sqlite.org/index.html) 是一种 software library，让你能够在 application 内部 run 一个 small database。非常多的 apps 都以某种方式使用它，通常将其用作 intermediate database，而不是 core production store。其网站称，每一台 Android、iPhone 等设备上都有它。

### User-facing DBs / NoSQL Databases（面向用户的数据库 / NoSQL 数据库）

[NoSQL](https://technically.dev/posts/whats-nosql) databases 从 relational databases 中 remove 了 structure 和 rigidity，让你可以先把 data dump 进去，以后再考虑它是什么样子。各种不同的 database categories 都有 NoSQL databases（[analytics](https://technically.dev/universe/analytics)、operational），但这里这些是用于 production、user-facing 用途的。

[**MongoDB**](https://technically.dev/posts/what-does-mongodb-do) 使 NoSQL 这个称呼流行起来；如果你想找一个 NoSQL database 来 power 你的 app，它就是 default choice。他们的 [cloud](https://technically.dev/universe/cloud) product [Atlas](https://www.mongodb.com/atlas/database)，是 basic NoSQL 中相当于 [AWS RDS](https://technically.dev/posts/aws-for-the-rest-of-us) 的产品。

[**Cassandra**](https://cassandra.apache.org/_/index.html) 是为那些需要 store 大量 data 并 retrieve 它们且速度要 fast 的大型公司 built 的 NoSQL database。MongoDB 是作为 _document_ database 来 built 的，与它不同，Cassandra 是 _columnar_，也就是说，data 是按 entire columns 来 stored 的（其实就像 Snowflake 一样）。使用 Cassandra 的感觉更像是在使用 relational database。

[**DynamoDB**](https://aws.amazon.com/dynamodb/) 是 AWS 的 proprietary NoSQL database。

[**Firebase**](https://firebase.google.com/) 是一系列用于 building apps 的 tools（早些年被 Google 收购），面向较小的团队，并着重于 simplicity。他们的 database 叫作 [Firestore](https://firebase.google.com/docs/firestore)，对于想快速上手、先开始再说的那类 DB 需求来说，它是一个非常受欢迎的选项。

### User-facing DBs / Graph Databases（面向用户的数据库 / 图数据库）

每家公司的 data 都不同，对其中一些公司而言，把事物 model 为某种由 interconnected nodes 构成的 graph 最为合理。Facebook 在一个名为 Tao 的自研 graph database 上 [runs 他们的 social graph](https://engineering.fb.com/2013/06/25/core-data/tao-the-power-of-the-graph/)，这件事很有名。graph DBs 的 use cases 大多是 user-facing 的，但它们有时对 analytical 用途也有帮助。

[**Neo4J**](https://neo4j.com/) 是最受欢迎的 graph database。它是 open source 的，但如果你打算对它进行 scale it up，就需要和他们谈谈 enterprise license。Neo4J 中的 Data 被 represented 为 nodes，而 nodes 可以以不同的方式相互 connected。Cyper 是他们用于 querying graph 的 SQL-esque language 的名称。

## 用于 power analytics 的 Databases

data team 对 database 的需求，与开发 app 的 developers 的需求 _很不一样_。对于 data science 和 analytics 工作，你 store 的 data 往往是 redundant 的，数量 _极多_，而且你的 queries 会同时 join 来自 multiple tables 的 data。Data 通常由坐在电脑前做研究的人，或正在 building pipeline 的 system 来 queried，并且会按 regular intervals 被 inserted（比如一天两次）。

### Analytical DBs / Data Warehouses（分析型数据库 / 数据仓库）

[Data warehouses](https://technically.dev/posts/technically.dev/posts/the-details-data-warehouses)（通常）是用于 storing analytical data 的 relational databases，例如你的 users 一直在做什么、按月统计的 revenue，诸如此类。它们针对 big、long、multi-table queries 做了 optimized。它们本质上通常是 relational databases，尽管 implementation details 可能不同。

[**Snowflake**](https://technically.dev/posts/what-does-snowflake-do) 是用于 analytics 的 cloud [data warehouse](https://technically.dev/universe/data-warehouse)。它是 columnar 的，也就是说，data（在底层）是按 entire columns 而不是 rows 来 stored 的；这会让 large analytical queries 更快，因此它是 build analytical DBs 时的一种常见选择。

[**BigQuery**](https://cloud.google.com/bigquery) 也是用于 analytics 的 cloud data warehouse。它与 Snowflake 非常相似。

[**Redshift**](https://aws.amazon.com/redshift/) 也是用于 analytics 的 cloud data warehouse。它与 Snowflake 和 BigQuery 非常相似。

[**Clickhouse**](https://clickhouse.com/) 是用于 analytics 的 open source（!）data warehouse。它最初在 Yandex 被 developed，如今越来越受欢迎。

#### 🚨 易混淆提醒

🤔 为什么我不能把 Postgres 用作 data warehouse？你可以，人们很长时间里一直这么做，现在仍有人这么做。但对于相当数量的 data 上的 large queries，现代 cloud data warehouses 就是要快得多得多。这就是 databases 的特点：你可以把任何东西用于任何用途，但到了某个时候，你就需要专门的 tool 来完成这项工作。

### Analytical DBs / Data Lakes（分析型数据库 / 数据湖）

[Data Lakes](https://technically.dev/posts/whats-a-data-lake) 基本上就是巨大的 data 保险箱。你想放什么就往里面放什么——structured、unstructured、大的、小的、organized、disorganized，什么都行——等到要把 data 取出来时，再考虑 structure。与之相比，data warehouse 就像 relational database 一样，对 tables、columns 和 data types 有 rigid structure。

[**S3**](https://aws.amazon.com/s3/) 是 AWS 的 object storage solution——通常用于 storing applications 所需的 images、videos 等东西——但也经常被用作 [data lake](https://technically.dev/universe/data-lake)。你不能像对 database 那样“query” S3，因此需要在它上面使用一个 layer（例如 AWS 的 [Lake Formation](https://aws.amazon.com/lake-formation/)）来 intermediate。

[**Databricks**](https://technically.dev/posts/what-does-databricks-do) 是一家我早些年写过的公司，销售一款他们称为“这个 lakehouse platform”的 product。剥开好几层厚厚的营销妆容，它是一个 [open source data lake 和 storage layer](https://www.databricks.com/product/delta-lake-on-databricks)，被 built 成类似某种 data warehouse 的样子；他们试图模糊这两者之间的区别。

尽管今天你不太可能在 production 中看到它，但在 cloud data warehouse 时代之前，[**HDFS**](https://hadoop.apache.org/docs/r1.2.1/hdfs_design.html) 曾是 build data lake 的一种非常受欢迎的方式。它由 Hadoop 来 powered，而 Hadoop 是最早用于对大量 data 进行 performing distributed computations 的 [frameworks](https://technically.dev/universe/framework) 之一。它过去／现在都因极其难以 set up 和 run 而臭名昭著。

### Analytical DBs / GIS Databases（分析型数据库 / 地理信息系统数据库）

这一类有些小众，但值得一提：有一类 databases（或者在某些情况下，是 database _extensions_）是专为 working with **geographical data** 而构建的。GIS 代表 Geographic Information System。就这里实际被 stored 的 data 而言，它可以是 points 和 lines，也可以是 complex 3D data；这些 structures 不能很好地 map（无意双关）到 traditional database [schemas](https://technically.dev/universe/schema)。

[**PostGIS**](https://postgis.net/) 是一个用于 storing 和 working with geographical data 的 PostgreSQL extension。它结合了用于 storage、analysis（诸如 intersections、measuring distances 等 special geographical functions）的 features，以及 geocoding 等其他杂项功能。

[**Kinetica**](https://www.kinetica.com/) 是一个用于 storing geospatial 和 time series data 的 enterprise-focused database。

[**Oracle Spatial Database**](https://www.oracle.com/database/spatial/) 也是一个用于 storing geospatial data 的 enterprise-focused database，出自我们在大红那边的朋友之手。

_（感谢 Ajay Anand 提供所有这些信息！）_

## 为 operations 提供 power 的 Databases

如果你不是 engineer，这可能是你接触得_最少_的一类。第 3 类 databases 涵盖了 developers 用来为 internal operations 提供 power 的 data stores：monitoring application performance、storing logs 和 security information、improving application speed，甚至是其他 databases 之间的 intermediate layers。

### Operational DBs / Key Value Stores（运维型数据库 / 键值存储）

虽然我们到目前为止介绍的几乎所有 databases 都 store _permanent data_——[saved 在 harddrive 上](https://technically.dev/posts/what-are-computers)——但有一类 databases 只将 data 保留在 _in memory_ 状态。它们面向的是你需要快速 store 和 use、但不介意日后消失的 ephemeral data。这些 databases 被称为 key value stores（或 KV stores），因为它们 store data 的方式就像 dictionary，其中每个 entry 都有一个 key。

[**Redis**](https://redis.com/) 是 key value store 中的老前辈。它是一个 in memory database，团队用它来做各种不同的事情：building [caches](https://technically.dev/posts/whats-a-cache)、managing [authentication sessions](https://technically.dev/posts/how-does-authentication-work)、chat 和 messaging，以及其他任何优先考虑 real time、非常 quick data retrieval 的 use cases。Redis 是 open source，但你也可以付费让他们为你 host 它。

[**SingleStore**](https://www.singlestore.com/)（以前称为 MemSQL）是一个像 Redis 那样的 in memory database，相比 typical in memory database use cases，它更侧重 general purpose 类型的 workloads。

### Operational DBs / Time Series Databases（运维型数据库 / 时间序列数据库）

Time series databases 是专为按某种 time frame 来 storing data 而构建的 DBs：daily financial data、second-by-second sensor readings、对你的 servers 进行的 hour-by-hour health checks，以及诸如此类的数据。

[**Timescale**](https://www.timescale.com/) 是 Postgres 的一个 extension，以 independent cloud hosted database 的形式销售。它在大家最喜欢的 relational database 上，adds 了 special time-series specific functionality，例如 automatic partitioning 和 query optimizations。

[**Prometheus**](https://prometheus.io/) 是一个具有 built in alerting 和 visualization 的 open source time series database。

[**InfluxDB**](https://www.influxdata.com/) 也是一个 open source time series database。

### Operational DBs / Logs and Search Databases（运维型数据库 / 日志与搜索数据库）

[**Elastic**](https://technically.dev/posts/what-does-elastic-do) 是一个为 storing 和 searching through logs 而构建的 NoSQL database；logs 也就是关于 server performance、[API](https://technically.dev/universe/api) requests 及类似 internal 事务的非常 granular records。Elasticsearch 通常与它的姊妹 data visualization tool——Kibana——一起使用。

[**Solr**](https://solr.apache.org/) 也是一个为 storing 和 searching through logs 而构建的 NoSQL database。

## 收录 Database 的 Database

为了方便使用和快速查阅，我把上述内容整理成了一个易于使用的 table interface，你可以在[这里](https://technically.dev/database-database)找到它。

![the database database](<media/970135627b77f25c7d62f986446f98dc9295b5b1-1456x849.jpg>)

如果你觉得这篇文章有用，欢迎分享！