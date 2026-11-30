# ORM 是什么？

ORM 将 database 的表达 translates 成 application 的表达。

## 简要概述（TL;DR）

ORM 是一种 software，让 developers 能够用自己选择的 programming language 与他们的 [database](https://technically.dev/universe/database) 进行 interact，而不是用 SQL。

-   大多数 apps 都 built on 像 MySQL 或 PostgreSQL 这样的 **relational databases**，你通过 **using SQL** 与它们交流
-   SQL 很好，但在 building web apps 时可能变得 **complicated and unwieldy**
-   ORMs 将 **SQL** **translate** 成 developers 正在用来 building 的 languages，例如 JavaScript 或 Python
-   **Popular ORMs** 包括 Django、SQLAlchemy、Sequelize 和 ActiveRecord

几乎每个 developer 都会使用某种 ORM；而新一波 databases 正在出现，它们 built in 了 ORMs。你可能没听说过它们，但它们是 [backend](https://technically.dev/universe/backend) stack 中未得到充分重视的一部分。

## 使用 relational databases

你大概听说过 [SQL](https://technically.dev/universe/sql)（如果没听说过，请[读这篇文章](https://technically.dev/posts/sql-for-the-rest-of-us)）。它是 developers 和 data teams 与 [relational databases](https://technically.dev/posts/whats-a-relational-database) 进行 interact 的主要方式，而后者是用于 building apps 和 [data warehouses](https://technically.dev/universe/data-warehouse) 的最 popular 的 database type。SQL 被写成 **“statements”**，也就是一小组 instructions，看起来像这样：

```
SELECT  username,  email,  user_created_atFROM usersWHERE user_created_at > ‘2022-01-01’
```

这个 statement 告诉 database 前往 users table——其中 stored 了关于我们 users 的所有 data——并向我们提供今年一月一日之后 created 的所有 users 的 user name、email，以及该 user 被 created 的 date。这个 [query](https://technically.dev/universe/query) 的 result 会是一批 data，通常以 table format 来 organized。Developers 也用 SQL 将 data **insert** 到 database 中、**update** 已有的 data、**delete** records，以及执行诸如 creating 新的 tables 和 handling user permissions 这样的 admin tasks。

#### 🗣️ 感谢我们的赞助商

说到 SQL……如果你的团队需要 admin panel，不妨看看本文的赞助商。[Basedash](https://www.basedash.com/?utm_source=newsletter&utm_medium=email&utm_campaign=technically) 就是那个你不必自己 build 的 admin panel。Basedash 只需 minimal set up 即可工作，因此你的团队可以执行 issuing Stripe refunds、updating profile information，或让客服人员 search orders 等 tasks，而不必浪费 engineers 的时间去 building custom internal tools。

Building web apps 基本上就是被无数琐事一点点折磨。那些为你提供所需 data 的 SQL statements 通常都 **pretty small**。例如，如果你正尝试 load 自己在 Twitter 上的 profile page，Twitter backend 就需要通过一个 SQL statement 来 fetch 一些关于你的 information，它可能像这样：

```
SELECT  username,  number_of_followers,  last_5_tweetsFROM usersWHERE username = ‘itunpredictable’
```

类似地，当一个新的 user 被 created 时，SQL statement 可能像这样：

```
INSERT INTO users (username, user_created_at)VALUES (“itupredictable”, “2021-01-01”)
```

在 [analytics](https://technically.dev/universe/analytics) 和 data warehouses 中，queries 通常非常 long，并涉及将 multiple tables joining 在一起；与之不同，这些为 apps 提供支持、更加 **transactional** 的 queries 通常 short 而简洁。Snowflake 中的一个 query 可能长达数百 lines，而 transactional queries 通常只有几 lines。

## Object oriented programming 与 databases

SQL 很好。事实上，它可能是我最擅长的“language”（尽管这可能说明不了什么）。_问题_在于，当你 building 一个 application 时，你主要是在用一种 **object oriented programming language** 来 writing，例如 JavaScript 或 Python（稍后会进一步介绍这个术语）。所以，如果你想从 web app 向 database issue SQL statements，就需要 create 这些 large、unwieldy 的 strings：

```
var database = database.connect()var sql_statement = “””  SELECT   …  …“””database.execute(sql_statement)
```

当 statements 变得 sufficiently complex 时——尤其是当你需要在将它们发送给 database 之前，把 custom data interpolate 到其中时——这会带来令人沮丧的 developer experience。

除了把 SQL 作为一堆 text 写在 variables 里很别扭之外，还有另一个问题：developers 使用的 programming languages 是 **object oriented** 的，而 SQL 不是。Object oriented 意味着这些 languages 围绕着被称为 objects 的 **reusable units of code** 展开，它们 represent 重要的 concepts，例如 user 或 product。每个 object 都有 properties——也就是那个 object 可以_具有什么_——以及 methods，也就是 objects 可以_做什么_。

```
// Create a new instance of an objectvar justin = new Person(name=”justin”)// Set the object’s age to 27justin.age = 27
```

这种关于 properties 和 objects 的 paradigm，就是大多数 developers build apps 的方式。它与 issuing SQL statements 非常不同，后者更像是一种 declarative、提出所需内容的 pattern。

#### 😰 不必纠结细节

理解 Object orientation 可能需要一点时间。就本文而言，只需记住，developers write code 的方式与 SQL 被 structured 的方式并不十分契合。

ORM 所做的，就是通过用友好、ergonomic 的 functions wrapping 你的 database，来 **bridge the gap**，连接 SQL 与 object oriented programming 这两者；这些 functions 更贴近 developers build apps 的方式，能更 closely map 到它们。

## 使用 ORMs

简而言之，使用 ORM，体现为下面这种写法：

```
SELECT   username,   email FROM users WHERE user_created_at = ‘01-01-2022’
```

与这种写法之间的区别：

```
var user  = users.where({ user_created_at: ‘01-01-2021’ })
```

前者是 plain SQL；后者是一个带有 `.where` method 的 user object，其中一个 dictionary 被 passed into，作为 filter。它向 database 提出的“request”完全相同，但 ORM 让你可以像写一 line 普通 code 那样 write 它。在幕后，ORM 会取用这些 code，并将其 transpiling 成你的 database 熟悉而喜爱的 SQL statement。

_一幅来自 Bill Tran 的出色 diagram_

![orm database python](<media/ad13657431430098826938736a098007ca802df6-800x320.png>)

一个有用的类比是你见到的 **[client](https://technically.dev/universe/client) side libraries**，它们与 [NoSQL](https://technically.dev/universe/nosql) databases 关联，例如 [MongoDB](https://technically.dev/posts/what-does-mongodb-do)。由于 MongoDB 不是 relational 的，你 query 它的方式就是直接使用 object oriented languages。例如，下面就是你如何在 MongoDB 中使用[它们的 Node.js (JavaScript) driver](https://docs.mongodb.com/manual/crud/) 来 run 上述 query：

```
var users = db.collection.find({ user_created_at: ‘01-01-2022’ })
```

（这也是 NoSQL 变得如此 popular 的部分原因；[ORM](https://technically.dev/universe/orm) 基本上是 built in 的。）

[ORM 的 benefits](https://blog.bitsrc.io/what-is-an-orm-and-why-you-should-use-it-b2b6f75f5e2a) 不仅仅在于将 SQL translating 为 [object oriented](https://technically.dev/universe/object-oriented) languages。ORMs 是 database _之上_的一层 abstraction，所以在许多情况下，如果你的团队想做出改变，你可以轻松将一个 database switch out 为另一个。你还会获得一些 built in 的有用 utilities，例如 [migrations](https://technically.dev/universe/migration)（changing 你的 database 的 [schema](https://technically.dev/universe/schema)）和 transactions（确保 queries 不会导致 bad data）。

有些 ORMs 格外 popular，但大多数往往是针对 specific programming languages 而 built 的：

-   [**SQLAlchemy**](https://www.sqlalchemy.org/) 用于 Python
-   [**Sequelize**](https://sequelize.org/)、[**Knex**](https://knexjs.org/) 或 [**Prisma**](https://www.prisma.io/) 用于 [JavaScript](https://technically.dev/universe/javascript)
-   [**ActiveRecord**](https://guides.rubyonrails.org/active_record_basics.html) 用于 Ruby

此外，一些 popular 的 web [frameworks](https://technically.dev/universe/framework)，例如用于 Python 的 [**Django**](https://www.djangoproject.com/) 和用于 PHP 的 [**Laravel**](https://laravel.com/)，都 built in 了 ORMs，因此如果你用它们 build 自己的 [web app](https://technically.dev/universe/web-app)，就能随手使用 ORM，而不必直接 installing 和 configuring 它。

#### 🖇 工作中的 Example

我曾任职的一家初创公司使用 Postgres 作为他们的 database，并在其上使用 Sequelize，这样他们就可以编写 JavaScript 来 access 这个 database。他们很少直接针对 database 编写 SQL queries。

几乎所有 ORMs 都是 [open source](https://technically.dev/universe/open-source) 且免费的，毕竟它们对于 backend toolchain 而言如此 fundamental。但较新的 database 公司正在从最近一波 NoSQL 浪潮中吸取经验，并为自己的产品配上 built in ORMs。一个很好的 example 是 [Fauna](https://fauna.com/)，它是一个 [serverless](https://technically.dev/universe/serverless) database（即不需要 configuring [servers](https://technically.dev/universe/server)），你通过 native [API](https://technically.dev/universe/api) 来 access 它。[Hasura](https://hasura.io/) 也是如此，它会为你 provision 一个 Postgres database，并在其上提供一个 automatic [GraphQL](https://technically.dev/universe/graphql) API。这些产品都颇受欢迎：不妨留意它们接下来的发展。