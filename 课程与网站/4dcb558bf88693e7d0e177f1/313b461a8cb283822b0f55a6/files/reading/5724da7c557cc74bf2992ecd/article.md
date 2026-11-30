# Elastic 是做什么的？

Elasticsearch 是一种流行的 open source database，用于 storing 和 searching unstructured data。

## 简而言之（TL;DR）

[Elastic](https://www.elastic.co/) 是 Elasticsearch 背后的 commercial company，而 Elasticsearch 是一种流行的 open source database，用于 storing 和 searching unstructured data。

-   公司会 collect 大量以 logs、requests、sessions、server metrics 等形式存在的 **unstructured data**。
-   Elasticsearch 是一个用于 store 这些 data 的 **database**，也是一个让你轻松 comb through 这些 data 的 **search engine**
-   与 MongoDB 或 MySQL 不同，Elasticsearch 是一种 **analytical database**，而不是 production database
-   Elasticsearch 通常与 **Kibana** 一起使用，后者是与它配套的 **data visualization tool**

对于 log management 方面的 use cases，Elasticsearch 是一个非常受欢迎的选择，通常适用于较大的公司。这个 open source software 背后的公司早在 2018 年就[上市了](https://www.cnbc.com/2018/10/05/elastic-estc-ipo-stock-makes-debut-on-nyse.html)，此后实现了令人瞩目的 growth，2024 年的 revenue 达到 $1.27 billion——超过了其 2020 年 $400M 数字的三倍 \[1\] 摘自 Elastic 最近的 10-K filing：在分别截至 April 30, 2024、2023 和 2022 的年度中，我们的 total revenue 分别为 $1.267 billion、$1.069 billion 和 $862.4 million；截至 April 30, 2024 的年度的 year-over-year growth 为 19%，截至 April 30, 2023 的年度则为 24%。。

## 又一个 database？先来做些 taxonomy

又来一个 [database](https://technically.dev/universe/database)！？是的，亲爱的读者，又一个 database。但 Elasticsearch 与其他 databases 不同；它是 **use case specific** 的，也就是说，它被 designed 用来针对特定 types 的 data 做特定的事情。它的一项旗舰 features 还是 **built-in search**（名字也由此而来），这在如今的 [NoSQL](https://technically.dev/universe/nosql) database 世界中正变得常见，但在它最初 released 时却很新颖。要理解 _任何 database_，你首先得理解团队为什么使用它，我们这一期 Technically 就从这里开始。

### OLTP 与 OLAP databases 的比较

大体而言，现有的 databases 有两种 [types](https://technically.dev/posts/the-beginners-guide-to-databases)。

**(1)** 第一类用于 **power 我们熟悉且喜爱的 apps**：它们 store 关于我们的 information、我们的 profiles，以及任何与我们有关的 content，例如我们在 Twitter 上的 Tweets，或在 Gmail 中的 emails。它们被称为 OLTP databases——OLTP 是 OnLine Transactional Processing 的 acronym——并且针对短时间内接连发生、只有少量 joins 的大量 small queries 进行了 optimized。MySQL、PostgreSQL、Redis 和 MongoDB 都（主要）是 OLTP databases。

**(2)** 第二类用于 **store long term data 并 analyze 它们**。这种 analysis 可以与 business 有关——例如想知道本月的 revenue 是多少——也可以是 operational 的，例如弄清今天是哪个 [Kubernetes node](https://technically.dev/posts/whats-kubernetes) 导致 app 不断 crashing。它们被称为 OLAP databases——OLAP 是 OnLine Analytical Processing 的 acronym——并且针对数量较少、更加 complex、带有大量 joins 的 queries 进行了 optimized。Snowflake、BigQuery 和 Elasticsearch 都是 OLAP databases。

Elasticsearch 属于后一类。公司通常不会将 Elasticsearch 用作 backing 其 apps 的 primary data store。它不会 store user information，也不会 store 任何对公司实际销售的 app 而言 mission critical 的东西。它通常也不会直接与你的 [web app](https://technically.dev/universe/web-app) interact。相反，它主要用于 storing **performance-related data**，并在以后 **analyzing 它们**。

#### 🔍 深入了解

虽然 Elasticsearch _主要_被用作 OLAP database，但有些团队确实会用它来 power [user facing search experiences](https://www.elastic.co/app-search/)（想想 searching 你的 emails 或过去的 tweets）。这个 use case 处于 OLTP 与 OLAP 之间。

### Structured 与 unstructured data 的比较

Data 通常有两种形式：**structured 和 unstructured**。Structured data 被 organized 成大家熟悉的 table structures，就像你在 Excel 中看到的那样，而 unstructured 则可能只是大块的 text 或其他类似的 data。你的 [production database](https://technically.dev/universe/production-database) 中的一个 user 就是 structured 的：

![structured data](<media/8e96d35094a7ba5eba9eb0f8a7feb0696ca9c245-1328x210.jpg>)

而你的 [server](https://technically.dev/universe/server) 在发生 error 时 sent 的一条 log 则可能是 unstructured 的，甚至只是一堆零散的 text：

```
[kafka.log][INFO] Retrying leaderEpoch request for partition logs-0 as the header reported an error: NOT_LEADER_FOR_PARTITION
```

一般来说，MySQL 或 Snowflake 这样的 [SQL](https://technically.dev/universe/sql) databases 最适合 storing structured data（无论是 transactional 还是 analytical），而 MongoDB 或 Redis 这样的 NoSQL databases 最适合 storing unstructured data。Elasticsearch 是一个 unstructured data store。

![nosql vs sql](<media/f17944807c02e7a73032bf1142241a2aef09d1f1-2048x1280.jpg>)

因此，记住上面这个诚然还很 rudimentary 的 taxonomy，并理解 Elasticsearch 是一个用于 unstructured data 的 analytical database 之后，我们就可以深入了解团队实际上_用它来做什么_了。

## Elasticsearch 的 primary use cases

Elasticsearch 的 primary use cases 围绕着那些通常需要——你猜对了——search 的事情展开。其中一大主题是 [infrastructure](https://technically.dev/universe/infrastructure) management，但团队也会将它用于 security，甚至 user facing search engines。

### 1) Application 和 server 的 logs

你的 application——以及你用来 run 它的 server(s)——会不断输出海量 logs。它们基本上只是说明正在发生什么的 text，例如“我们正在 installing 这个”，或“这东西 failed 了”，或“我们正在 starting up 这个 program”。不过，朋友，这些 logs 里面藏着金子。当事情出了问题，而你试图弄清原因时，engineers 最先查看的东西里就有它们。

借助 Elasticsearch，你可以从 source stream 你的 logs，无限期地 store 它们（或者 set 一个 retention window），并对它们进行 granularly 的 search。在这张 screenshot 中，user 正在 searching 与其 [Kafka cluster](https://technically.dev/posts/whats-kafka-and-what-does-confluent-do) 相关、并包含“error”一词的 logs。

![metrics explorer](<media/a8dda68e9be4ee60aa577c53529e1b5e53a85151-1000x562.png>)

#### 🚨 易混淆提醒

请注意，本节中的 screenshots 实际上展示的是 Kibana，而不是 Elasticsearch。你可以将 Elasticsearch 理解为 stores data 并 powers search 的 backend，而 Kibana 则是用于 visualization 和 UI / filtering 的 frontend。它们几乎总是配套使用的。

### 2) Infrastructure metrics（基础设施指标）

如果你在像 [Kubernetes](https://technically.dev/posts/whats-kubernetes) 这样的 complex infrastructure，或者说任何 distributed system 上 running 你的 application，developers 就会 collect 关于该 system 中每个 element 的 performance 的 [metrics](https://technically.dev/universe/metric)，例如 [CPU](https://technically.dev/universe/cpu-processor) usage 或 utilization。Elasticsearch 让你可以 store 这些 data，并使用 Kibana 对其进行 visualize hierarchically。

![metrics explorer](<media/2f96fca727b1a0124024d6d4475692945e1542d8-1366x768.png>)

### 3) SIEM（安全信息与事件管理）

SIEM 是 Security Information and Event Management 的缩写，指的是 documenting 和 analyzing 对你的 internal systems 的任何 access 这一 practice。在规模较大的 organizations 中，IT admins 会查看来自 external computers 的 logins 和其他 data points，以 find patterns 并 prevent breaches。你可以将这类 data store 在 Elasticsearch 中，并在 Kibana 中轻松地对其进行 visualize 和 filter：

![siem hosts](<media/f14c339efab0c3b584f9184447f7ce72fc127282-1000x562.png>)

这些是 3 个主要的 examples，但你用 Elasticsearch 能做的远不止这些。Elastic 在自己的 blog 上有一篇[很棒的文章](https://www.elastic.co/blog/found-uses-of-elasticsearch)，介绍了 users 用这款 product 做的一些很酷的事情。

## ELK Stack 与 Elastic 的 business model

### Elastic 或 ELK stack（技术栈）

虽然 Elasticsearch 在这里是 database 和 search engine，但它原本就应当作为一个由其他相关的 [open source](https://technically.dev/universe/open-source) tools 组成的 **stack** 的一部分来使用。Elastic 将其称为 Elastic stack \[2\] 摘自 Elastic 最近的 10-K filing：我们的 platform 是 built on Elastic Stack 的，后者是一套强大的 software products，能够以任何 format 从任何 source ingest data，并对这些 data 执行 search、analysis 和 visualization。，但老读者会记得，他们以前将其称为 [**ELK Stack**](https://www.elastic.co/what-is/elk-stack)，这名字嘛……也算是个名字。它过去是 **Elasticsearch, Kibana, Beats, and Logstash** 的缩写，换句话说，他们负责 acronym 的部门是不是开小差去了？总之，其中除 Elasticsearch 以外的 3 个 tools 值得了解一下：

-   **Kibana**（可视化工具）

[Kibana](https://www.elastic.co/kibana/) 是一个 open source visualization tool，原本就应当在 Elasticsearch 之上使用。实际上，最准确的说法是，它是 Elasticsearch 的 frontend，让 Elasticsearch 更加 interactive。你可以在 [UI](https://technically.dev/universe/ui) 中 search 和 filter，build visualizations 和 graphs，甚至进行 [Machine Learning](https://technically.dev/universe/machine-learning)，例如 anomaly detection。几乎每个使用 Elasticsearch 的人也都在使用 Kibana。

![web traffic dashboard](<media/9d85e0c652c976b4303f3d68437eef1378b03d55-1094x616.png>)

-   **LogStash**（数据导入工具）

[LogStash](https://www.elastic.co/logstash/) 是一个 utility，帮助你真正将自己的 data _get_ 到 Elasticsearch 中。你将它 install 在希望从中 send data 的 servers 上，它就会帮助你 collect 这些 data，对其进行 transform，然后将其 send 到你的 Elasticsearch cluster。它具有针对常见 log formats 的 pre-built connectors，还能 infer structure，帮助你在 Elasticsearch 中正确地 store 这些东西。这里没有截图，因为它是一个 [headless tool](https://technically.dev/posts/whats-headless-e-commerce)。

-   **Beats（不是 Dre 的那个）**

你可以将 [Beats](https://www.elastic.co/beats/) 看作 Logstash 的 lightweight version。[它做的是同一件事](https://www.elastic.co/guide/en/beats/filebeat/current/diff-logstash-beats.html#:~:text=Beats%20are%20lightweight%20data%20shippers,of%20operational%20data%20to%20Elasticsearch.&text=Logstash%20has%20a%20larger%20footprint,from%20a%20variety%20of%20sources.)——帮助将 data 从你的 sources send 到 Elasticsearch——但它是一系列较小的 single purpose utilities，而不是一个较大的 general purpose utility。如果你正在向 ES sending 的 data 是 simple 的，那么较小的 size 和 ease of use 就可能带来好处。

### Elastic 的 business model

如果你愿意在自己的 infrastructure 上 run 这些 ELK stack products，它们全都是 open source 且 free 的。Elastic 赚钱的方式与 [Confluent](https://technically.dev/posts/whats-kafka-and-what-does-confluent-do) 或 [MongoDB](https://technically.dev/posts/what-does-mongodb-do) 等大多数 commercial open source vendors 相同——向你收费，为你 abstract infrastructure 并代为 run。self hosting 这项 technology 以及[针对你的 use cases 对其进行 fine tuning](https://www.elastic.co/guide/en/elasticsearch/reference/current/size-your-shards.html)需要大量 configuration，许多团队并不想费这个劲。

![elastic pricing](<media/ad47e250841023a329ad9f6ccb89f534ea2217e8-1456x863.jpg>)

使用 Elastic 的 [cloud](https://technically.dev/universe/cloud) product 时，你按所使用的 infrastructure 付费（较大的 VMs 需要更多费用，等等）。他们有几个 [tiers of plans](https://www.elastic.co/pricing/)，起价约为 $20/mo，最高可达数十万美元。

Elastic Cloud 已大幅增长，在 2024 年占 total revenue 的 43%——而在 2020 年仅占 22% \[3\] 摘自 Elastic 最近的 10-K filing：在截至 April 30, 2024 和 2023 的年度，Elastic Cloud 分别贡献了我们 total revenue 的 43% 和 40%。。大多数新 customers 都在选择 Elastic Cloud，而不是 self-managed deployments。对于 enterprise customers，Elastic 会在你自己的 infrastructure 上 [deploy](https://technically.dev/universe/deploy) 这些 products，或者采用一种 [hybrid managed cloud situation](https://www.elastic.co/ece/)。

### Elastic 的 competition + license change

search 和 [analytics](https://technically.dev/universe/analytics) 领域相当拥挤，Elastic 面临着大量 competition，尤其是来自主要 cloud providers 的 competition。

最值得一提（也最过分）的是 Amazon，它与 Elastic 之间有过不少风波，具体来说，就是搭 Elastic 的 open source software 的便车，却向它 contributing 0（他们对 MongoDB 等也做过同样的事）。基本上，AWS 推出了自己的 open source Elasticsearch software 的 managed version，却完全没有参与相关协作 \[4\] 摘自 Elastic 最近的 10-K filing：Amazon 推出了一个名为 OpenSearch 的 open source project，它基于 Elastic Stack 的一个 forked version，该 version 是 licensed under Apache 2.0 的，并将其既有的 Elasticsearch Service rebranded 为 OpenSearch Service。。

Elastic 在 2021 年因 trademark infringement sued 了他们（！），这也促使 Elastic [change 其 license](https://www.elastic.co/blog/why-license-change-aws)，以防止将来再发生这样的事情。虽然 Elastic 最近决定将其 license 改回一个更 permissive 的 license，但 OSS license switches 是我们过去几年经常看到的一个 trend：仅举几个例子，就有 Hashicorp、Redis 和 MongoDB。