# 写给我们这些普通人的 SQL

如果你不是 data scientist，但有问题想弄明白，你就会想了解 SQL。

如果你不是 data scientist，但有问题想弄明白，你就需要了解 SQL。这篇指南会介绍入门所需的一切：从 technical topics，到如何成为有用、聪明的队友。

-   **SQL 到底是什么？**
-   ****[Database](https://technically.dev/universe/database)** schemas（数据库模式）**
-   **SQL query 的 Basics**
-   **在哪里以及如何 write SQL**
-   **Query performance（查询性能）**
-   **进阶内容：window functions、nesting 等**
-   **提升水平、成为好队友的实用建议**
-   **去哪里进一步学习**

有一点非常、非常重要的提醒：[SQL](https://technically.dev/universe/sql) queries 可以向 database **write** data，而不只是 read 它。不过，这主要是 engineers 和 database admins 的工作，所以本文将重点介绍 **reading** data——这大概占你想做的事情的 99%。

## SQL 到底是什么？

[database](https://technically.dev/universe/database) 中的 Data 几乎从来都不是你需要的 format。SQL 是一种 programming language，让你能够 pull 这些 data 并 rearrange 它们：把东西 add 在一起、按时间 group、replace dollar signs，诸如此类。

当你 write SQL 时，你是在 building 一种叫作 **query** 的东西：你 write 的每一“段” SQL 都会 return 一个 data 的 set。一个 SQL [query](https://technically.dev/universe/query) 可以短到只有几个词，也可以长达数百行。这有点像在餐厅点餐：你需要准确告诉 [database](https://technically.dev/universe/database) 你想要什么，它就会端上你要的 data。通常，前几次你会弄错，之后才能做对。

### Database schemas（数据库模式）

在理解 SQL 如何工作之前，你需要理解 data 是如何 stored 的。如果你正在用 SQL querying 一个 database，那么这个 database 很可能被 organized 成**一系列 tables**，每个都有 **columns**——想想 Excel 中的 spreadsheet。一个 row 就是一个 single “data point”，而一个 column 是一种 data 的 type。因此，如果我们有一个 database，里面全是 customers 下的 orders，那么一个 row 就会 represent 一个 order，而一个 column 可能是“order type”或“order date”。

你经常会听到有人（没错，是真人）提起一个叫作“[schemas](https://technically.dev/universe/schema)”的奇怪词语——不过别担心！一个 **schema** 只是对 database 的 structure 的 description。一个 schema 通常会说些类似这样的话：“这个 database 中有这些 tables，每个 table 有这些 columns，而这些 tables 以这些方式彼此 related。”

#### 🚨 易混淆提醒

不知出于什么原因，PostgreSQL——最受欢迎的 relational databases 之一——用“schema”这个词指代另一种东西：tables 的 collection。不过，大多数时候你听到这个词，它指的都是 database structure。

翻看 schemas 是一种有用的方法，可以帮助你更好地理解正在处理的 data，并避免日后产生困惑。一个 schema 可能如下所示；你会注意到，table 中的每个 column 都有一个 entry，还有关于 data types 的信息。

![database schema](<media/e50aecaf27128e136116646d04e4b6efcbd2f50d-2500x1241.png>)

### SQL query 的 Basics

我们先来过一遍 SQL query 的 basics，然后再深入了解如何把它 write 好。

1.  **基础知识（basics）**

我们先从一个 query 入手，再倒过来看。我们在一家 [DTC floss company](https://twitter.com/itunpredictable/status/1258546133304897537?s=20) 工作，名叫 [Flossier](https://twitter.com/VeerajChugh/status/1258547254006124544?s=20)，我们想 analyze 自己的 order volume。这个 SQL query 会为我们 gets 今天所有 orders 的 order ID、order date 和 user ID。

```
SELECT  order_id AS id,  order_date ,  user_idFROM ordersWHERE order_date = CURRENT_DATE()ORDER BY order_date
```

你_大概_能明白它在做什么：从我们想要的 table（它叫作“orders”）中，SELECTing 我们想要的 columns，使用 FROM，并通过 WHERE 来 filtering 出 order\_date 是今天（CURRENT\_DATE()）的内容。每个 SQL query 都会以 SELECT 和 FROM 开始，其中大多数还会使用 WHERE。我们来更深入地了解一下这些 keywords：

**→ SELECT（选择）**

SELECT keyword 会 designates 你希望 results 中有哪些 data 的 columns。Tables 通常会有比你的 analysis 所需更多的 columns，所以你会在 query 中 pick 它们的一个 subset。如果你想 return 一个 table 中的_所有_ columns，可以 write SELECT \*，而不必逐一写出所有 column names。

#### 🖇 工作场景示例

“select star”这个说法在 data 和 engineering teams 的对话中相当常见。你可能会听到“select star 不能用了”之类的话，意思是某个 table 已经 down，无法 queryable，因为你不能从中 select 任何东西（也就是说，SELECT \* 不起作用）。

不过，query 的 SELECT 部分不只是用来 pick columns；SQL 强大的一部分原因在于，你可以_对_正在 selecting 的 columns 进行操作，例如把它们 adding 在一起，或对它们 transforming。我们会在“其他内容”一节中介绍这一点。

**→ FROM（来源）**

一个 database 通常有许多 tables，所以你需要 specify 想从哪个 table 中 pull 你的 data。每个 query 只能有一个 source table，但你可以把其他 tables **join** 到它上面：稍后会进一步介绍。

**→ WHERE（筛选条件）**

WHERE clause 让你能够 filter 出想要的 rows；没有它，你的 query 就会 return 这个 table 中的每一个 row。一般的 format 如下：

-   你想据以 filter 的 column（例如 order\_date）
-   一个 operator（例如 `>`,`<`,`=`）
-   一个 filter value（`2020-01-01`）

在上面的 query 中，我们只想查看今天发生的 orders：所以我们使用 WHERE order\_date = CURRENT\_DATE()。CURRENT\_DATE() 是一个 built in function，会 gets 今天的 date。

**→ ORDER BY（排序）**

它（惊喜吧！）让你能够按一个 column 或多个 columns 来 order 你的 results。在我们的 example query 中，我们按 order\_date column 对 results 进行了 ordered。默认情况下，ordering 是 ascending，但我们可以将其调整为 ORDER BY order\_date DESC，以便 order descending。

**→ AS（别名）**

你可以使用 AS keyword 来 rename 你在 SQL 中处理的任何东西——columns 或 tables。这叫作 **aliasing**。如果你的 tables 有很长、很复杂的 names，你不想每次都完整输入，或者你有许多听起来相似的 columns，或需要处理 aggregations，它就很有用。

### Grouping 与 aggregating（分组与聚合）

SQL 真正强大的地方在于它能够 **aggregate**。Aggregation 让你能够回答这样的问题：

-   过去几个月里，我们收到了多少 orders？
-   过去一周里，customer 下过的 biggest order 是什么？
-   过去一年里，我们的 monthly revenue 是多少？

这些问题的答案需要对事物进行 summing up 或 taking the max/min，而这基本上就是 SQL 中的 aggregation。要 aggregate，你需要做两件事：在 SELECT statement 中添加一个 aggregation keyword，并在 query 的末尾添加一个 GROUP BY clause。这里的 query 会为我们获取从月初开始的 daily orders 的 number：

```
SELECT  order_date,  COUNT(*)FROM ordersWHERE order_date >= ‘2020-05-01’GROUP BY order_date
```

`COUNT()` keyword 会 counts up 每个 order\_date 的 rows 的 number——我们在里面使用 \*，因为大家通常都这么做（我们也可以写 COUNT(order\_id) 或任何其他 column，而不会有什么区别）。我们还在底部添加了一个 GROUP BY statement，告诉 database 按每个 order\_date 来 aggregate 那个 COUNT()，而不是按任何其他 column。

要熟悉 Aggregation 需要一点时间，所以别着急。

### Joining（连接）

有时，你需要的所有 data 都在一个 table 中。那你可真幸运！但其他时候，你需要把来自两个（或十五个）不同 tables 的 data 结合起来，才能得到问题的答案。SQL 让你能够将 tables 一起 JOIN，ON 一个 shared column——也叫作 key——这样你就能利用两个 data sets。

来看个例子！我们一直在 pulling orders data——但如果我们还想知道下了 order 的 user 的 name 呢？问题在于，user 的 name 在 users table 中，而不在 orders table 中。幸好，user\_id column 在两个 tables 中都 exists，可以用它把两者 join 在一起：

```
SELECT  orders.order_id,  orders.order_date,  orders.user_id,  users.user_nameFROM ordersJOIN usersON orders.user_id = users.user_id
```

学习 JOINs 可是一段漫长的旅程，因为它们有不同种类：INNER JOINs、OUTER JOINs、LEFT JOINs、CROSS JOINs，还有其他种类。这个话题真的有[一整个网站](http://www.sql-join.com/sql-join-types)专门介绍。不过，别为细节发愁；你写的 SQL 越多，学到的也就越多。目前，只要确保自己理解这个 concept 就行。

### 其他所有内容

你还可以用 SQL 做成千上万种其他事情，例如：

-   将 words 一起 Concatenate
-   对 numbers 进行 Round
-   对 date intervals 进行 Add 和 subtract
-   使用 conditional logic（如果这样，那么就那样）

它不完全是一种 programming language，但相当强大。我们会在下面的 advanced 部分再介绍一些内容，不过只要记住：只要你想得到，大概就能用 SQL 做到。

## 在哪里以及如何 write SQL

如果你像我的朋友 Zach 一样，可能并不知道“code”该放在哪里。

![coding microsoft word](<media/adfbbd7d0566e70c0cbbaffa8e04da9eeffdeb0b-900x120.png>)

与任何 programming language 一样，人们会在许多不同的地方 write SQL；最常见的是 SQL **IDE**，它是 **Integrated Development Environment** 的缩写。IDE 让你能够 connect 到 database、write SQL queries、查看 results，还提供其他好用的 features，例如 schema explorer，或将 results download 到 spreadsheet 的能力。

![sql query results](<media/15287b8aefcd0086174fadfc3f60079a38df92f9-2500x1582.png>)

这样的工具真的有数百种；我用 [Postico](https://eggerapps.at/postico/)（上图所示）处理 PostgreSQL databases，在 DigitalOcean 的 data team 工作时，则用 [DBeaver](https://dbeaver.io/) 处理 Presto。不知为什么，它们自 1993 年以来都没有更新过自己的网站设计。

IDEs 并不是你唯一能 write SQL 的地方。如果你的团队正在使用 Looker 或 Periscope 这样的 BI tool，你就可以在那里 write SQL：Looker 有 SQL Runner，让你能够直接 run SQL。_从技术上说_，这也是一个 IDE，但它位于 browser 中，这并非常态。你也可以通过 command line 来 run SQL；一个常见的例子是 [psql](https://www.postgresqltutorial.com/psql-commands/)，也就是 PostgreSQL 的 command line interface。

### Query performance（查询性能）

你希望自己的 queries 是 fast 的。如果你的 orders table 中有几千个 rows，就不太需要担心 query performance——无论你如何 structure 它们，通常都会是 fast 的。但如果你正在处理一个 voluminous 的 data set（如今这种情况越来越常见），就需要开始考虑 queries 的 run 速度，以及如何 optimize 它们，让它们更快。Query performance optimization 听起来很吓人，也很有工程师范儿，但你很容易就能掌握基础。

1.  **LIMITs**（数量限制）

如果你只是查看几个 rows，想大致了解自己的 table，就不需要从 query 中 return 整个 results set。你可以在 query 末尾使用 LIMIT keyword，以 return 指定数量的 results。如果我们想要今天的前 500 个 orders：

```
SELECT *FROM ordersWHERE order_date = CURRENT_DATE()ORDER BY order_dateLIMIT 500
```

许多你会用来 write SQL 的地方（Looker、Periscope 等）都会为你 create default limits，以免 pulling 太多 data。

2.  **Indices**（索引）

Database tables 通常会有一个 index（或几个），帮助 speed up queries。如果一个 column 是 indexed 的，只是意味着会提前完成[一些 low level programming 的魔法](https://stackoverflow.com/questions/1108/how-does-database-indexing-work)，使 sorting 和使用那个 column 比平常更快。但因为 indices 是 computationally expensive 的（它们会占用大量 storage space），所以每个 table 通常只有一两个。因此，如果你能够在一个 indexed column 而不是普通 column 上 sort 或 filter，你的 query 很可能会 speed up。

3.  **Materialized views 与 intermediate tables**（物化视图与中间表）

每家公司都想知道自己每个月赚了多少钱；你不必不停地在 raw orders data 上 running a query，而是可以 schedule 那个 query，让它每隔几小时 run 一次，并把 results 放入另一个 table 中。之后，你只需 query 那个 intermediate table，就能节省大量时间。你可以直接用 [materialized views](https://www.postgresql.org/docs/12/rules-materializedviews.html) 来做到这一点，也可以使用 [Cron](https://en.wikipedia.org/wiki/Cron) 这样的 workflow scheduler 在 background 中完成。如果你听说过 [ETL](https://technically.dev/universe/etl)，其中很大一部分都与此有关。

4.  **常识**

说到底，query performance 其实极其简单：你需要 scan 的 data 越多，花费的时间就越长。因此，要有意识地仔细考虑 queries 需要查看多少 data。如果你正在寻找一个 table 中 order\_id 的 MAX()，你的 query 就需要查看每个 row，诸如此类。最终，这种思考方式就开始与 [algorithms 和 big-O notation](https://www.interviewcake.com/article/java/big-o-notation-time-and-space-complexity) 产生交集。

## 更 advanced 的内容：window functions、nesting 等

与任何 programming language 或 domain 一样，你都可以沿着 SQL 这条路钻研得很深：在更大（或成立更早）的公司，你甚至可能发现，有些完整的 job descriptions 专门负责 administering 和 managing databases。现在，让我们再介绍几个你在学习 SQL 的过程中可能遇到的 advanced topics：

1.  **Window functions（窗口函数）**

啊，window functions——大概是 SQL functionality 中最令人困惑、也最常被用错的部分了。从本质上说，window functions 是一组 functions，让你可以 apply aggregations，而不必 reducing 你的 dataset。为了解读这句话，让我们回到最初的 aggregation example，也就是按 day 划分的 orders：

```
SELECT  order_date,  COUNT(*)FROM ordersWHERE order_date >= ‘2020-05-01’GROUP BY order_date
```

这个 table 中的 data 是每个 order 对应一个 row，但我们的 aggregation 将其 reduced 为每个 order date 对应一个 row。如果我们想让 data 保持原来的 row format，同时又包含 orders 的 daily count，该怎么办？Window functions 让我们可以执行同样的 aggregation——每天的 orders——但将它 attach 到每个 row，而不是 squashing 整个 dataset。

```
SELECT  *,  COUNT(*) OVER (PARTITION BY order_date) AS daily_order_countFROM ordersWHERE order_date >= ‘2020-05-01’
```

这个 syntax 确实很古怪，你还会注意到，我们 removed 了末尾的 GROUP BY statement。这个 query 为我们 gets 与第一个相同的 data，但 format 完全不同。window functions 的另一个常见 use case 是 finding 某个事物的 first occurrence。假设我们想 find 每个 user 的 first order——我们可以用类似下面这样的写法：

```
SELECT  *,  FIRST_VALUE(order_id) OVER (PARTITION BY user_id ORDER BY order_date) AS first_order_idFROM orders
```

如果你想更深入地了解 window functions 及其能力，[Mode 的博客](https://mode.com/sql-tutorial/sql-window-functions/)是个很好的资源。我一直在使用它们，但至今仍未深入了解其 functionality 中更 advanced 的部分。

2.  **Nested queries（嵌套查询）**

一个 nested query 就是另一个 query 里面的 query 🤯。对于需要大量 formatting 的特殊 use cases，它们很有帮助——一个常见 example 是 getting 某个 customer 的 first order、largest order 的 details，或者诸如此类的 combo aggregations。你需要在一个 query 中 find 某个对象，然后在另一个 query 中 pull 它的 details。下面这个 example 做的正是这件事：

```
SELECT *FROM(SELECT  *,  ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY order_date) AS row_number  FROM orders)WHERE row_number = 1
```

SQL filters（即 WHERE clause）只能 filter 直接 exists 于 table 中的 data，因此你在 SELECT statement 中 generated 的 row\_number 不能成为 filter 的一部分。为了绕过这一点，我们将原来的 query nesting 在另一个 query 中，并在那里使用 filter。不难看出，nested queries 很容易迅速变得非常 complex。

3.  **Common Table Expressions (CTEs)（公用表表达式）**

Common Table Expressions 让你可以 define 一些“mini tables”，供之后的 queries 使用。基本上，你先 write 一个 query，给它一个 name，然后就可以把 _那个_ query 当作 table 来 query。这很像 nesting，但条理清晰得多。下面这个 example 与上面的 query（nesting 一节中的那个）所做的事情完全相同：

```
WITH(SELECT  *,  ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY order_date) AS row_numberFROM orders)AS orders_with_row_numbers,SELECT *FROM order_with_row_numbersWHERE row_number = 1
```

它只是一个 nested query，但采用了更清晰、更 human readable 的 order。我们把这个 nested subquery “call”为 orders\_with\_row\_numbers，随后就能像对待 table 一样对它进行 SELECT FROM。对于需要从许多不同 data sources 进行 pull 的较长 queries，CTEs 真是宝贝。

## 提高水平、成为好队友的实用建议

Writing SQL 只是实现某个结果的工具：无论你属于 support、marketing、sales，还是其他团队，你读这篇文章，很可能是因为想变得更 data driven。你当然应该学习 SQL，但也应该学习我喜欢称为“SQL etiquette”的东西，或者换个说法，“如何在 writing SQL 时不惹人恼火”。

1.  **把你的东西 Name 好**

当你深陷一个 complex query 时，很容易想走捷径，比如将 tables aliasing 为 a 和 b。请使用 informative、distinct 的 column 和 table names，让任何阅读你的 query 的人都能理解它。

2.  **为你的 queries 添加 Comment**

如果你想做的事情并不 intuitive，就在 SQL queries 中 add comments，解释你的 logic。比如，如果你发现了一个奇怪的 anomaly，其中 order\_date 的某些 values 是 NULL，随后又使用 COALESCE statement 来 fix 它们，那就说明这一点！如果你写的时候感到困惑，别人读的时候也会感到困惑。

3.  **发现问题，就说出来**

Data Science™ 中非常、非常大的一部分工作，就是 **finding 和 dealing with bugs**。Duplicate rows、incorrect data formats、missing data，诸如此类的问题都会发生。如果你发现了奇怪的情况，就提出来！不过要记住，总得有人在某个时候 fix 它，因此，如果可以，请尽可能让对方省事。如果你的公司使用 JIRA 或 Linear 之类的工具，就 create 一个 ticket，并写下一些关于问题的 details。附上你的 query，以及你为 find 这个 error 的 source 所做的任何 investigation。我保证，Engineers 会为此感谢你。

4.  **自己把事情弄明白**

你的队友都很忙，并不总想回答你的问题（扎心了）。刚开始处理 data 时，你会有很多问题——这很正常。尽量自己回答其中一些问题，或者至少先动手：

-   如果你不确定某个 column 的含义，就查看几个 stats（min、avg 等）
-   如果你正在使用 intermediate table / materialized view，就阅读 populated 它的 query
-   如果你不确定某个 table name，就四处找一找
-   阅读公司所有可用的、关于 data sources 的 documentation

只要你还不确定某个东西的含义，在得到明确答案之前，就**不应该**根据那些 data 做决定。不过，提前做一点功课，多花一些心思，你就能[提出更有力、更有针对性的问题](https://medium.com/@itunpredictable/https-medium-com-jgage718-how-data-scientists-can-work-better-with-engineers-583d70fdfaec)。

## 去哪里进一步学习

提高 SQL 水平最简单、最可靠的方法就是——先耐心听我说——真正动手 write 它。你 write 的 SQL 越多，水平就越高。在开始加入 data team 工作之前，我在网上读过很多内容，但连续 2 周整天 writing queries 给我的帮助，比几个月的研究还大。话虽如此，阅读和听讲也很好。下面是一些可能有帮助的资源。

### 课程 / 课堂教学

-   [Codecademy SQL 课程](https://www.codecademy.com/learn/learn-sql)
-   [Khan Academy SQL 课程](https://www.khanacademy.org/computing/computer-programming/sql)
-   [完整的 SQL 训练营 (Udemy)](https://www.udemy.com/course/the-complete-sql-bootcamp/)
-   [学习 SQL (Chartio)](https://dataschool.com/learn-sql/')

### 书籍

-   [SQL in Ten Minutes (Ben Forta)](https://www.amazon.com/SQL-Minutes-Sams-Teach-Yourself/dp/0672336073/ref=sr_1_3?dchild=1&keywords=sql&qid=1589689281&sr=8-3)
-   [Learning SQL (O’Reilly)](https://www.amazon.com/Learning-SQL-Generate-Manipulate-Retrieve/dp/1492057614/ref=sr_1_7?dchild=1&keywords=sql&qid=1589689281&sr=8-7)
-   [Practical SQL (Anthony DeBarros)](https://www.amazon.com/Practical-SQL-Beginners-Guide-Storytelling/dp/1593278276/ref=sr_1_4?dchild=1&keywords=sql&qid=1589689281&sr=8-4)

### 博客

-   [Mode](https://mode.com/blog/category/analysis)
-   [Chartio](https://chartio.com/learn/tutorials/)
-   [DBT](https://blog.getdbt.com/)