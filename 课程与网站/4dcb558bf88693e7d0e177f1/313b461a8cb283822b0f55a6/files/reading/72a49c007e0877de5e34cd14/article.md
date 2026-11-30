# DuckDB 是什么？

来认识一下世界上最友好的 database（据说如此）。

Data 从业者对 DuckDB 爱不释手。这个以鸭子为主题的 database 突然无处不在——既 embedded 在 [analytics](https://technically.dev/universe/analytics) software 中，也 embedded 在 Fortune 500 公司的 data pipelines 中。它每月的 downloaded 次数超过 [40 million 次](https://duckdb.org/library/duckcon-opening/)。

它的创造者，一家名叫 DuckLabs 的公司，称它为“[世界上最友好的 SQL database](https://youtu.be/L_lttD-d1wc?t=51)”。显然，它实在太友好了，以至于 [AWS](https://technically.dev/companies/aws) 最近以 **<<redacted>>** 的金额 acquired 了 DuckLabs。

那么，它究竟是什么？

## Databases 的两种供应方式

首先，回顾一下。大体而言，[relational databases](https://technically.dev/universe/relational-database) 主要有两种 types：transactional 和 analytical。Transactional databases 擅长 recording application 的 data 中 frequent changes——有人给你的帖子点赞，database 就会 updates。Transactional systems 将 rows 一起 store，让你能够 cheaply grab 或 update 一整个 record。

Analytical databases 擅长 crunching large amounts of data——Kim Kardashian 今年的帖子获得了多少个赞？那可是_非常多_的 data。Analytical systems 擅长回答这类问题，因为它们将每个 column 一起 store，因此，一个 touching two hundred 个 columns 中 three 个的 [query](https://technically.dev/universe/query) 只会 reads 那 three 个。

_（拜托，也给这篇帖子施舍一点点赞吧……）_

你听说过的大多数 databases 都 use 一种 _[client](https://technically.dev/universe/client)\-server_ model：作为 application developer，你在某处（通常是在 cloud 中）启动一个 database _server_，然后使用一个 _client_（例如你的 application）connect 到它。app 使用其 native protocol connects 到 remote database，然后向 database server sends queries 来 execute。

_In-process_ databases 在 host application 的 process 内 run 所有 data storage 和 processing，而不是作为 separate server 运行；它们不需要到 client 的 remote connection。

![A two-by-two of database types. Columns transactional and analytical, rows client-server and in-process: PostgreSQL and MySQL top left, Snowflake, BigQuery and Redshift top right, SQLite bottom left, DuckDB bottom right.](<media/e04006056ba45c0c1d475d26f4439e8177eee83a-1288x872.png>)

## 鸭子登场

这就引出了 DuckDB——一个名字俏皮的 in-process、analytical database。DuckDB 由 [DuckLabs](https://ducklabs.com/) maintained，这家公司的学术渊源来自 _Centrum Wiskunde & Informatica,_，它是位于 Amsterdam 的研究机构，也是 Python 的诞生地。只需 downloading 单个 file，你几乎就能在任何地方 run 它，无须进行恼人的 setup。仔细听，你就能听见 DuckDB 爱好者欣喜若狂地喊道：“它就是好用！”

DuckDB 从 coding agents 的兴起中获益_巨大_。以下内容来自 AWS 宣布其 acquisition DuckLabs 的博客：

“而对日常 queries 管用的东西，对 agents 也同样非常管用（这并不令人意外），因为 agents 在 interacting with data 时的行为与人非常相似。它们试探。它们 experiment。它们先对 small data sets run exploratory analysis，再弄清自己真正想做什么。结果，DuckDB 自然而然地成为了为 [AI agents](https://technically.dev/universe/ai-agent) 使用而 optimized 的工具。”

让 Claude Code 处理一个 huge CSV file，你很可能会看到 `installing duckdb` 出现在你的 [terminal](https://technically.dev/universe/terminal) 中。它 fast、powerful，而且 agents 使用起来很 simple，不需要多少 user direction。

无论是人类还是铁皮家伙，DuckDB users 都有很多共同之处。下面是几个最受欢迎的 use cases。

### 针对 files 的 Local analytics

DuckDB 在 local analytics 方面表现出色，它使用你的 local machine 的 processing power 来 explore 和 analyze datasets。DuckDB 可以直接 query 多种 formats 的 files，无须 user 先将 file load 到 database 中，因此，相比于 setting up database server、building ingestion pipeline、attaching 你的 client，再_终于_ writing query，这样的 analytics lifecycle 更 fast。

例如，假设你有一个 file，其中记录了 web application 中 occurring 的 events：

![A ten-row table of raw web events with columns event_id, user_id, event_type, page and timestamp, the event_type cells colour-coded for page_view, click and signup.](<media/6efdc3fd51194eb5d72358fa43e6be97debc091d-1260x848.png>)

这些 data 本身可以以多种 _tabular_ formats 存在：comma-separated values (CSV)、Parquet files，或者老派而可靠的 Excel。它可以实际位于你的 local machine 上，通过 [API](https://technically.dev/universe/api) served，或 hosted 在 Amazon S3 这样的 cloud object storage 中。

DuckDB 并不在意。你无须亲自 moving data，就能回答“有多少 pageviews landed 在 pricing page 上？”这样的问题——DuckDB 会替你处理。这可真是件鸭了不起的大事。你不必仅仅为了开始 exploring 一个 dataset，就 run 一个 database server 并 build 一个 ingest pipeline。

注意，在下面的 query 中，DuckDB 如何直接从 S3 storage bucket reads。这只是 DuckDB 的 simplicity 的一个例子：使用你的 local machine 上已有的 processing power 来 querying 一个 remote dataset。

```
SELECT COUNT(*) AS pricing_pageviews
FROM 's3://my-bucket/events.csv'
WHERE event_type = 'page_view'
  AND page = '/pricing';
```

你问：“我究竟在哪里 run 这个 [SQL](https://technically.dev/universe/sql)？”你几乎可以在任何地方使用 DuckDB，从 Jupyter notebooks 到 command line interface，甚至在 [browser](https://shell.duckdb.org/#) 中。或者，如果你完全不想考虑 installations 或 SQL syntax，就直接让你的 coding agent 来做。Claude、Codex 以及它们的同类都是熟练的 DuckDB users。

就 scale 而言，DuckDB 在大多数现代 MacBooks 上都可以轻松 crunch through 数百 gigabytes（大概是 Kim K 的 Insta data 吧）。当然，beefier machine 会有所帮助，但并非必要。DuckLabs 团队甚至通过[在 MacBook Neo 上 running DuckDB](https://duckdb.org/2026/03/11/big-data-on-the-cheapest-macbook) 完成了一些相当棘手的 benchmarks——那是 Apple 的 entry-level laptop，只有区区 8GB 的 memory。得益于 DuckDB 出色的 _larger-than-memory_ workload processing，它可以驾驭远大于你的 local machine 的 memory 的 files。

### 借助 WebAssembly 进行 In-browser queries

有些 web applications 是 slow 的，有些则是 fast 的。一直以来，business intelligence tools 都属于 slow 的那一类。

没错，只要 tuning 得当，较早的 tools _可以_很 fast。但是，这要看情况(™)。很多时候，query engine 仍然位于 server 上——无论它有多 fast，你所体验到的 speed 总会受到经由 network 来回传输的 requests 和 responses 的限制。即使是 [Snowflake](https://technically.dev/companies/snowflake) 和 Google BigQuery 这样的 fast systems，return results 的速度也只能达到 network 所允许的程度。

你如今使用的那些 über-fast、interactive [web apps](https://technically.dev/universe/web-app)（说的就是你，Figma）经常 use WebAssembly。WebAssembly，也称 Wasm，让你能够直接在 browser 中 run 来自 C++ 或 Rust 等 fast languages 的 code，其中也包括 DuckDB！

DuckDB-Wasm 改变了 query execution 发生的位置。filtering 和 scrubbing 这样的 Interactions 直接在你的 machine 上 run，而不是 round-tripping 到 server。这些都是真正的 queries，由 DuckDB 在 browser 本身中 run。这之所以可能，仅仅是因为 DuckDB 是一个 in-process analytical database——你可没法把 Snowflake 塞进 browser。

一种 common pattern 是先在 server-side database engine 上 run 一个 initial query，将 results 作为 table persist 在 DuckDB-Wasm 中，然后 wire up front-end，让它针对那个 copy run live queries——这样，新的 slices 和 pivots 就能保持 fast 和 local。

![Two architectures compared. Classic BI: the dashboard in the browser sends a query to a BI server and warehouse and waits on the network for results. With DuckDB-Wasm: one initial query loads the warehouse results into a DuckDB cache inside the browser, and the dashboard then filters and pivots against that copy locally.](<media/eeeb1d0c23968447af8d5c76973033748e37c372-2048x1190.png>)

像 [Evidence](https://news.ycombinator.com/item?id=39385801) 这样的 Modern business intelligence tools 使用 DuckDB-Wasm，将这种 instant interactivity 带入 browser。当然，实际中存在 limitations，但既然能开 Ferrari，谁还想要一辆 Prius 来充当 dashboard 呢？

### 作为 cloud data warehouse 进行 Running

如果 DuckDB 如此 fast 且 powerful，为什么不把它用作 [data warehouse](https://technically.dev/universe/data-warehouse) 呢？你知道 data warehouses；它们在 cloud 中 store 和 process 你的所有 data，为的是做现代职场中最重要的一件事：_generating insights。_

事实证明，有几家公司也觉得这是个聪明的主意。我的前雇主 [MotherDuck](https://motherduck.com/) 就是其中之一（利益关系声明）。通过在 DuckDB 的基础上 building，将其作为 cloud data warehouse 的 core engine，MotherDuck 能够在一个极其古老的 software category 中做出一些非常新颖的东西。

其中之一就是 _hypertenancy_ architecture。MotherDuck 的 users（或他们的 agents）并非由许多 users 来 sharing compute resources（“multitenancy”），而是各自获得自己的 dedicated DuckDB compute nodes。简而言之，这意味着许多 users 可以 query 同一份 data，而不必 contending for compute resources。这种 model 带来了 superbly fast、cost-efficient 的 analytics。

![MotherDuck's hypertenancy layout: an AI agent and two human users each routed to their own dedicated DuckDB compute node, with all three nodes reading the same shared storage.](<media/0659d032839d8867047a19b2708a4af0e1fb482f-2048x1203.png>)

说到以动物为主题的 software companies，[PostHog 最近](https://posthog.com/blog/why-we-rebuilt-our-data-warehouse) 分享了他们为 data warehouse product 从 ClickHouse（另一种 analytical database）到 DuckDB 的 migration。

ClickHouse 的 tooling ecosystem，以及在许多 users 之间 sharing resources 所带来的难题，促使他们 implement DuckDB，为 end users 提供了一个友好得多、更加 extensible 的 data warehouse。他们甚至 built 了 _DuckHog，_ 这是一个 DuckDB extension，能让 users 使用来自 local machine 的 compute power，来 query cloud data warehouse 中的 data。

PostHog 在没有“forking the codebase 或痛苦的 UDF deployments”的情况下 implemented DuckDB。翻译一下就是：_这东西 build 和 maintain 起来容易多了。_

当这些备受推崇、以动物为主题的公司把全部身家押在 DuckDB 上时，你就可以确信，它确实有值得嘎嘎称道的地方（好了，鸭子梗到此为止）。如果你不信我，就去问问你身边的 coding agent。