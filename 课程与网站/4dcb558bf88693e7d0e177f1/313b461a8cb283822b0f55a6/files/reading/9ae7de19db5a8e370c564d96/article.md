# 什么是 relational database？

大多数 developers 如何 store 和 analyze application data。

## 简而言之（TL;DR）

[relational database](https://technically.dev/universe/relational-database) 有点像 Excel，不过是给 developers 用的：applications 就是用它来 store 和 analyze data 的。

-   MySQL 和 PostgreSQL 这样的 Relational databases 是用于 storing data 的 **default software**
-   Relational DBs **全都围绕 schemas 展开**：也就是规定 data 如何被 stored 和 organized 的 rules
-   向 relational DBs 进行 Inserting data 时，要 follows **ACID specification**
-   **SQL** 是一种 programming language，让你能够 **pull 和 analyze** 你的 relational DB 中的 data

你日常使用的几乎每一个 application，都至少有一部分由 Relational DBs 来 power。

## 什么是 relational database？

### 首先：一般来说，什么是 database

[database](https://technically.dev/universe/database) 就是用来 store data 的地方；严格来说，连 Excel 也是 database。但 developers 谈到 databases 时，通常指的是用来 store 来自 _applications_ 的 data 的 _specialized software_。当你在 Facebook 上 sign up 时，Facebook 的 users database 中就会 added 一个新的 entry，里面有一堆关于你的 information；之后每次你 sign in，这些 data 都会被 pulled 并加以 used（这也是 [backend 是什么](https://technically.dev/posts/whats-an-api) 的一部分）。

![database sign up](<media/4719096f4eb20ecf4988f100d551e576598287fd-1317x1497.jpg>)

市面上有数千种不同的 databases，都针对不同 types 的 applications 做了 optimized，有些免费，有些付费。你可能听过其中一些流行的名字：MySQL、PostgreSQL 和 MongoDB。

#### 🚨 易混淆提醒

人们用“database”来指很多不同的东西：大多数时候，指的是我们讨论的主题（programmatically accessed data stores），但你也可能听到“我的顶尖 CEOs database”之类的说法，那很可能只是一个 spreadsheet。留意上下文就不会有问题。

其次：什么是 relational database

Relational databases 是最流行的一类 DBs，而且相当简单：它们为 data 如何被 stored 加上了 **rigidity 和 rules**。为了理解这是什么意思，想象一下我们正在搬家到全国另一头（_没错_，我还在哭；_不_，我不想谈这件事）。你家里有一大堆东西：衣服、家具、舍不得扔的各种钥匙扣，还有厨具等等。你要怎么存放／打包这些东西？

-   你可以像大学时那样，把所有东西随便扔进箱子里

_或者_

-   你可以按大小或类别整理物品，分箱打包并贴上标签

这里在 speed 和 efficiency 之间有一个**明显的 tradeoff**。好好打包要花多得多的时间，但能让你更充分地利用空间，以后也更容易找到东西。事实证明，databases 也有完全相同的 tradeoff，而 relational DBs 就像好好打包，而不是把东西随手扔进去。

在 relational databases 中，你要事先 specify 关于 data 的所有内容：

-   它是什么 type（text、number、yes/no 等）
-   它如何被 organized（不同的 tables、这些 tables 如何彼此 related 等）
-   所有内容的 Names（columns）

所有这些合起来被 called 一个 **[schema](https://technically.dev/universe/schema)**，它是 relational DBs 的基础。但为什么它们被称为 relational 呢？

## 再谈 Relations

relational database 之所以叫这个名字，是因为它在你的 data 之间 _models 的 relationships_。

在 relational DB 中，data 被 organized 成带有 **rows 和 columns 的 tables**：你可能有一个 table，用来存放 app 的 users 相关的 data，另一个 table 则用来存放 app 的 orders。这些 tables 是 related 的，因为每个 order 都有一个 made 该 order 的 user。大型 applications 可以有**数百或数千个这样的 tables**，你需要 define 它们之间的 relations，才能让它正常运作。

![database relations diagram](<media/7bee510dab0527b88c0736d99f7b43442e828726-1431x1549.jpg>)

这张 diagram 中（我猜 Amazon 的 internal systems 中也是如此）有一个 users table 和一个 orders table：这些 tables 之间的 _relation_ 是，每个 order 都有一个 created 它的 user。

之所以这样 designed，而不是把所有 data 都塞进一个巨大的 table，是有充分理由的：这样会让 inserting 和 pulling data 容易_得多_，也更 efficient。在 internet 的早期，这项 technology 刚刚起步时，store 和 retrieve data 的成本高得_惊人_。所以，人们花了大量时间 optimizing 它：确保同样的 data 绝不会被 stored 两次（这被称为 **normalization**），寻找最 efficient 的方式来 store 不同的 data types，以及处理各种超出我能力范围的 low level 问题。

## Transactions 与 SQL

要是你还嫌缩写不够多，放心，我这就给你安排。

### ACID transactions（ACID 事务）

现代 software applications 需要足够 _fast_，并且少出错或不出错。Facebook 不能弄乱你的 login，也不能把你误认为另一个 user：因此，relational DBs 围绕 **transactions** 提供了一些 special features。transaction 就是与 database 的一次 interaction，要么向其中 **inserting data**，要么从其中 **querying 和 pulling** data。Transactions 可能因各种各样的原因_随时_出错，但有_一套叫作 ACID 的 standards_（兄弟啊啊啊），能帮助避免这些问题。

ACID 的具体细节并不太重要。只要记住，看到“ACID compliant transactions”这样的说法时，它指的就是这些 standards。

### SQL（结构化查询语言）

从 database 中 Pulling data 被称为 querying，有一系列专门的 programming languages 能让你这样做，叫作 [Structured Query Languages (SQL)](https://technically.dev/posts/sql-for-the-rest-of-us)。[SQL](https://technically.dev/universe/sql) 有各种不同的 types 和 flavors（取决于你使用哪种 relational DB），但它们都相当相似。一个典型的 SQL statement 可能是这样的：

```
SELECT     first_name,    last_name,    address,    last_order_dateFROM usersWHERE signup_date > '2019-01-01'
```

SQL 相当 human readable——即使你不懂，也能猜出我们在这里做什么——而且它确实值得每个人学习，即使你不是 engineer。

#### 🖇 职场 Example

Software developers 需要懂 basic SQL，才能 building 自己的 apps，但_最厉害的_ SQL experts 通常是 Data Scientists 和 Analysts：他们整天都在从 databases 中 querying 和 manipulating data（我以前就是其中一员！）。因为这一点以及其他几个原因，一些 developers 把 SQL 当作 second-tier 的 programming language，认为它不算“真正的”programming language。

## 涵盖的 Terms 和 concepts

```
Database
```

```
Schema
```

```
Relations
```

```
Normalization
```

```
Transaction
```

```
ACID
```

```
SQL
```

## 延伸阅读

-   As data storage has gotten considerably cheaper, new types of databases that _aren’t_ relational have started to take off, like MongoDB
-   There’s a ton of annoying overhead to running databases in [production](https://technically.dev/universe/production), so major [cloud](https://technically.dev/universe/cloud) providers like AWS offer expensive ones that simplify things and save developers time