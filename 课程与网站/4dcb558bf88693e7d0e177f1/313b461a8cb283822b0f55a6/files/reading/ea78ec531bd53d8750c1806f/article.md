# MongoDB 能做什么？

MongoDB 是一种非常流行的 unstructured、NoSQL document database，用于 powering 你的 applications。

## 简而言之（TL;DR）

MongoDB 是一种非常流行的 **document database**（即 NoSQL），用于 powering 你的 applications。

-   **每个 app**（可能有少数例外）都由一个 **production database** 来 powered
-   如今，你可以选择 **structured**（SQL）或 **unstructured**（NoSQL）的方案
-   Document databases 使用 **flexible schemas**——你只管把 data 放进去，以后再考虑 structure
-   MongoDB 围绕其 document DB 提供了一个 **ecosystem**——包括 managed services、IDE、analytics、search，甚至还有 vector search（以及其他功能）。

在我眼中的现代 tech ecosystem 里，MongoDB 算是元老之一（早在 2017 年就 IPOd 了），并为超过 57,000 家客户的 apps 提供 powers。但他们可不是一家古板的公司。他们的 cloud product（[Atlas](https://www.mongodb.com/products/platform/atlas-database?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)）最近发展得像野草一样迅猛，而且他们的网站居然（倒吸一口气）真能解释清楚 product 是干什么的。那么，我们就深入看看他们到底是怎么回事。

## 回顾一下——NoSQL 是什么？

虽然近年来他们的 marketing 已不再强调 NoSQL 这个称呼，但要理解 MongoDB，以及他们为什么对 ecosystem 产生了如此重大的影响，关键在于理解 NoSQL。

#### 🔮 前置知识（Dependencies）

> 如果你还没读过，先看看 Technically 关于 relational databases 的文章，再看看 NoSQL 的文章。本节会帮你唤起记忆，但如果想深入了解，还是得读读这几篇好文。

在技术发展史的大部分时间里，apps 都由 relational databases 来 powered。relational database 的核心就是 **structure**——在放入任何 data 之前，你要先规划好自己的 data 会是什么样。我的 column names 会是什么？我的 tables 将如何彼此 relate？每个 column 会 store 什么 type 的 data？这些 information 合在一起就称为 **schema**，它是 relational data 的不可或缺的条件。你通常会听到人们把 relational databases 称为 **SQL databases**。

（顺便说一下，**SQL** 是 Structured Query Language 的缩写，它是一类 mini-programming languages，人们用它们将 data 存入这些 databases 或从中取出。Rigid structure 意味着 querying data 很容易，也很直接。）

另一方面，NoSQL 正如你所想——它是 **unstructured**。你不用在 storing data 之前 rigidly defining 它的样子，而是直接把它放进去，以后再考虑。对它进行 Querying 更困难，但要 scale horizontally 到 multiple servers 则容易得多。下面快速看看这些 storage patterns 有什么不同：

![](<media/1ac937d4035b4c24985266d9d4dd86b5fbd08907-1415x1152.png>)

NoSQL 的特点在于，那两个人（Justin 和 Selin）甚至不需要有相同的 attributes。Justin 可以有一个“最喜欢的食物” value，而 Selin 则有一个“发色” value。在 SQL 中，如果一个 record 有某个 column，那么 table 中的所有 records 都需要有同一个 column。你可以想象 NoSQL 提供的这种 **flexibility** 有多方便——但这也意味着，以后你对 data 会是什么样的 predictability 会更低 最近，更多 NoSQL databases 增加了事后 create 一个 schema 的能力——也就是为你的 data 增加 rigidity。后面再详细说。 。

NoSQL databases 有各种不同的种类——key value stores、wide column stores 等等。不过，最流行的 type 叫作 **document store**，它也是 MongoDB 工作方式的核心。其中 canonical 的“unit”——也就是主要对象——是 document，它只是不同 keys 和 values 的一个 collection。下面这个 document represents 我的乐队：

```
{
```

```
    guitar_players: {
```

```
        justin_gage: {
```

```
            height: 5"3,
```

```
            weight: "wouldn't you like to know"
```

```
            },
```

```
        jake_mendel: {
```

```
            height: 5"11,
```

```
            weight: 170,
```

```
            axe: “mary kaye”
```

```
            }
```

```
        },
```

```
    drum_players: {
```

```
        chris_behrens: {
```

```
           height: 6"0,
```

```
           weight: 185,
```

```
           cymbal: “zildjian”
```

```
        }
```

```
    }
```

```
}
```

每个 entry 都有一个 key（这个 data 是什么意思？）和一个 value（实际的 data）。对 Jake 而言，height 是一个 key，而 5”11 是一个 value。在更高的 level 上，guitar\_players 是一个 key，而 Justin 和 Jake 两人的完整 entries 则是 values。注意，这里实际上完全没有 structure——values 和 keys 可以是任何东西，data types 不需要 match，等等。这就是 NoSQL 的双刃剑。

## 基础的 MongoDB product

MongoDB [最初是一家名为 10gen 的公司](https://petedejoy.com/writing/mongodb)——当他们在 2008 年 open sourced 自己的 document database 时，在 production 中使用 NoSQL database 的想法还没有被广泛接受。直到 2013 年，他们才更名为 MongoDB；那时，他们已经打造出了一套完整的 product suite，包括 cloud、backups、monitoring 和 enterprise offering。这就是你今天大概听说过的 MongoDB。我们会先介绍基础的 open source product，再探索更广泛的 suite，以及 MongoDB 在 ecosystem 中的位置。

## MongoDB 是一种 document database

MongoDB 基本上发明了我们如今所熟知的现代 document database（至少在商业层面如此）。那么，我们就深入看看它是什么。

如上所述，document database 只是一系列 keys 和 values。MongoDB 对 data 的 **taxonomy**（即什么 contains 什么）有自己的一套 terminology：

-   一个 **document** 是一系列 keys 和 values。它可能 correspond to 单个 user。
-   一个 **collection** 是多个 documents 的 group。它可能 correspond to 你的所有 users。它就像 SQL database 中的一个 table。
-   一个 **database** 是 collections 的 group，就像这个名称在 SQL databases 中的含义一样。

你可以在[他们这里的 docs](https://www.mongodb.com/docs/manual/core/databases-and-collections/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant) 中进一步了解 information hierarchy。

## 与 MongoDB 进行 Interacting

一旦你的 database 已经 provisioned 并准备就绪，你就可以通过几种不同方式实际与它 interact。大多数 databases 都是如此（SQL 也是），不过我们在这里也介绍一下：

-   [**mongo Shell**](https://www.mongodb.com/docs/manual/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)——你可以直接通过 terminal 用 JavaScript 来 write commands。通常适用于 setup、quick commands 和 administrative tasks。
-   [**Drivers**](https://www.mongodb.com/docs/drivers/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)——drivers 让你能够用自己喜欢的 programming languages（例如 Python 和 JavaScript）来 write MongoDB queries。它与 _client libraries_ 是 Synonymous 的（如果你见过这个术语的话）。
-   **GUIs**——你可以通过 local machine 上的 graphical user interface 与 MongoDB data 进行 interact。MongoDB 提供了一个名为 [Compass](https://www.mongodb.com/products/tools/compass?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant) 的免费 GUI，不过也有[其他流行的选择](https://retool.com/blog/the-best-mongodb-guis-in-2020/)，例如 [Studio3T](https://studio3t.com/)。

这些方式背后都是相同的 data，但根据你与 database 进行 interacting 时所处的情境（testing、production 等），你可能会使用其中一种或全部 methods。

## 使用 MongoDB 是什么样的

一个基本 app 的 lifecycle 通常称为 **CRUD**——它代表 **Create**、**Read**、**Update**、**Delete**。大多数 apps 做的事情大致就是这 4 件。为了尽可能简单，不妨想象一个由 MongoDB backed 的 note taking app。Notes 被 stored 在 database 中，而这个 app 让你能够：

-   对一个新的 note 进行 **C**reate（向 MongoDB 中 insert 一个新的 value）
-   对一个已有的 note 进行 **R**ead（在 MongoDB 中 find 一个已有的 value）
-   对一个已有的 note 进行 **U**pdate（edit MongoDB 中一个已有的 value）
-   对一个已有的 note 进行 **D**elete（remove MongoDB 中一个已有的 value）

要真正与你的 MongoDB instance 进行 _interact_，你可以直接通过 Terminal 使用它们的 CLI，或者在你喜欢的 programming language（如 JavaScript）中使用 client library。如果我们正在 building 自己的 note taking app，下面就是我们可能使用的一些 Mongo commands 示例：

-   用 \`[insertOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.insertOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\` 对一个新的 note 进行 **C**reate
-   用 \`[findOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.findOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\` 对一个已有的 note 进行 **R**ead
-   用 \`[updateOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\` 对一个已有的 note 进行 **U**pdate
-   用 \`[deleteOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.deleteOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\` 对一个已有的 note 进行 **D**elete

这样的 [commands 有数百个](https://docs.mongodb.com/manual/introduction/)，带有各种不同类型的 filters 和 parameters，而这些还只是皮毛。

#### 🔍 深入了解

Mongo 也有用于 aggregating data 的 commands。如果你想 find 一个 collection 中有多少 documents 能 match 某些 criteria，或者想 add up 过去 3 个月售出产品的 revenue，你就会 build 它们所称的 aggregation pipeline。这 analogous to SQL 中的 GROUP BY。

## MongoDB 的 ecosystem

既然你现在已经理解 MongoDB 这个 _database_，我们就可以进一步了解是什么让这家公司如此有价值——它们围绕这个 database 所 built 的所有 supporting products。与 developer tools 领域的大多数成熟公司一样，Mongo 的大部分收入来自 managed services（为你 hosting 你的 database），并利用 monitoring 等 ancillary services，让整个 product suite 更有吸引力。

## Atlas（产品名称）

Atlas 是 Mongo 的 fully managed cloud database——它就是 MongoDB，但你不必自己 host 它。在 set up Atlas 时，你会在 3 种不同的 plans 中进行选择，并选择任何你想附加的 services。而在 deploying 时，你可以选择想使用哪个 cloud（以及这些 clouds 中的任何特定 regions）——AWS、GCP 或 Azure。你可以[在这里阅读更多关于 pricing 的内容](https://www.mongodb.com/pricing?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)。

MongoDB 刚起步时，大部分收入来自在客户的 data centers 中 deploying 这个 DB（例如 enterprise deals）。但自 Atlas 于 2016 年正式 released 以来，它便迅猛增长，如今[占它们 revenue 的比例已超过 70%](https://www.fool.com/earnings/call-transcripts/2025/06/04/mongodb-mdb-q1-2026-earnings-call-transcript/)（！）。这既证明了产品的出色，也反映出越来越多 workloads 转向 cloud 的趋势。

Atlas 在 web 上为你提供了一个很不错的 management console，用来与你的 MongoDB data 进行 interacting。下面是我为工作 set up 的一个 test cluster 的概览：

![](<media/4e23a51b50fdbd629551632abeeae521866593bc-2048x1005.png>)

你也可以点击进入自己的任意 collections，查看 data，并 write 基本的 queries：

![](<media/160456ed92483f1027c36cdffd90875e34a3ae16-2048x1136.png>)

我只在一个基本 project 中用过它，但就我个人而言，setting up 和使用 Atlas 的体验很顺畅。而且还是免费的！

如果你是一家规模较大的 enterprise，希望在自己的 data center 中 deploy MongoDB，可以使用[它们的 Enterprise Advanced 产品](https://www.mongodb.com/products/self-managed/enterprise-advanced?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)。这是一个面向真正巨型公司的 MongoDB software、support 和 services 套装。

## Compass（产品名称）

为了实现功能更全面的 querying，MongoDB 提供了一个名为 [Compass](https://www.mongodb.com/products/tools/compass?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant) 的 IDE（integrated development environment），你可以将它 download 到自己的 Mac 或 PC 本地。它完全免费，而且根据我的体验，它是在本地 query 你的 MongoDB data 的最佳方式（也是功能最丰富的方式）。

![](<media/e9eb914a6110902a422c923e4cb602df19351181-2048x941.png>)

## Search（搜索）

对于 document databases 而言，一大难题是 **search**——团队需要 Google 为自己内部 built 的那种东西。通常最先进的选择是 [Elasticsearch](https://www.elastic.co/)，这是另一个为 search 而 optimized 的 document database，团队通常用它来 storing performance data，例如 logs。常见的 workflow 是，团队基本上要将自己的 MongoDB data duplicate 到一个单独的 Elasticsearch cluster 中（顺便说一句，它也很难 run，因此才会有一家出售 managed service 的上市公司）。

自 2019 年起，MongoDB 就提供了[一个针对你在 Atlas 中的 data 的 search 产品](https://www.mongodb.com/products/platform/atlas-search?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)。

## 还有一些其他东西

除了 Atlas、MongoDB on prem、Compass 和 Search，MongoDB 还有其他几条 product lines，旨在让 MongoDB 成为你处理 data 时唯一的首选之地。举几个例子：

-   [Realm](https://www.mongodb.com/realm)——基本上就是 Firebase，是一套用于 building mobile apps 的 services
-   [Realm Sync](https://www.mongodb.com/realm/mobile/sync) - 用于 building mobile apps 的 out-of-the-box data synchronization service
-   [Charts](https://www.mongodb.com/products/charts)——用于 visualizing 你的 MongoDB data（以及 sharing 该 viz）的 service
-   [Atlas Data Lake](https://www.mongodb.com/atlas/data-lake)——让你能够 join 自己的 MongoDB 和 S3 data

我之前提到过这一点，但如果你看看 MongoDB 的网站，就会发现它们正在逐渐淡化“NoSQL”的 branding，转而更强调自己只是一个面向 developers 的好 database。而围绕这个 ecosystem 不断积累的这些产品，也有助于支撑这一叙事。

## MongoDB：competitive landscape（竞争格局）

MongoDB 是一种 database，因此存在_大量_ competition 的角度：

-   **Most direct** 的：其他 [production](https://read.technically.dev/p/the-details-production-databases) [NoSQL](https://read.technically.dev/p/whats-nosql) databases，例如 Couchbase、Firebase 和 Cassandra
-   **Less direct** 的：[production](https://read.technically.dev/p/the-details-production-databases) [SQL](https://technically.dev/posts/sql-for-the-rest-of-us) databases，例如 PostgreSQL、MySQL 和 [Oracle](https://retool.com/blog/why-is-oracle-worth-260b)
-   **Indirect** 的：其他 database formats，例如 Graph

Database companies 不仅与 directly substitutable products（例如 NoSQL databases）存在 competition，也与 adjacent products 存在 competition；在理由合适的情况下，后者也可能被用作 replacements（例如 Graph databases）。阅读我们的 [databases 入门指南](https://read.technically.dev/p/the-beginners-guide-to-databases)，了解现有的各种不同 types 的 databases。

换个角度看：所有主要的 cloud providers 都有广泛的 database offerings——就 AWS 而言，甚至有 MongoDB 的 direct copy——因此它们也在这次讨论之内。仅在 AWS ecosystem 内，你就可以使用 [DocumentDB](https://aws.amazon.com/documentdb/)、[RDS](https://aws.amazon.com/rds/)（有许多 flavors）、[DynamoDB](https://aws.amazon.com/dynamodb/)、[Neptune](https://aws.amazon.com/neptune/)，等等。此外，还有一大批 database as a service providers，例如 [Heroku](https://read.technically.dev/p/what-does-heroku-do)、[DigitalOcean](https://www.digitalocean.com/)、[Aiven](https://aiven.io/)，以及 [Supabase](https://supabase.com/) 和 [Planetscale](https://planetscale.com/) 这样的 startups。每个人都需要 database……所以可选项非常多。

站在买家的角度，你为什么会选择某个 database，而不是另一个？这确实取决于你的 app 是什么样的。你需要巨大的 scalability 吗？作者的看法是，databases 之间已经没有多少 differentiation 了，[这一观点在其他地方也表达过](https://planetscale.com/blog/nonesql-all-the-devex)。在 databases 领域，一条通常适用的经验是：理论上，大多数公司都可能对多个 vendors 感到满意。

这就是为什么你会看到 MongoDB（与处于同一阶段的其他 databases 一样）在 marketing 中强调“all in one”的信息：一个 database，统领一切。其想法是，如果能让 customers 使用 MongoDB，不只是用它来 powering 自己的 user 和 app data，他们就更可能留下来，也更不容易 churn 到其他 products，即使那些 products 对某个特定 use case 而言客观上更好。