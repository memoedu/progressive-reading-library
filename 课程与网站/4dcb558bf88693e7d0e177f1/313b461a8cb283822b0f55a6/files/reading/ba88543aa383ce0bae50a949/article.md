# 面向 Vibe Coders 的 Software Eng：Databases + Storage

你的 vibe coded app 究竟把 data 保存在何处，以及当真正的 users 到来时，它可能如何 break。

你们当中许多人可能正在用 AI building apps，我们也想尽一份力，确保这些 apps 在接触真正的 users 后仍能蓬勃发展。

这套共 6 篇的系列，**面向 Vibe Coders 的 Software Engineering**，讲述了 Art Vandelay 为了 ship 一个 app 来 manage Vandelay Industries 的薯片进口与出口业务，而踏上西西弗斯式征途的故事。

感谢我们在 [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 的朋友赞助本系列，他们帮助你安心 deploy 那些 vibe coded apps。到 [railway.com/new](https://railway.com/new?utm_medium=sponsor&utm_campaign=technically) 为你的 vibe coded app Spin up 它可能需要的任何东西。

如果你之前错过了，可以看看[这里的第 1 篇](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)。

## 简要概览

你的 app 通过把事物 storing 在 [**database**](https://technically.dev/universe/database) 中来记住它们。

-   一个 **database** 就像 spreadsheet（有 tables + 包含 data 的 rows），只是对如何与它 interact 有更多 rules。
-   database 的 [**schema**](https://technically.dev/universe/schema) 就是规则手册：每个 column 可以 hold 什么，以及 tables 如何相互 connect。
-   在 live app 上 Changing schema 就是一次 [**migration**](https://technically.dev/universe/migration)，必须谨慎进行。
-   Big files（images、PDFs）不放在 database 中。它们放在 **object storage** 中（如 [AWS](https://technically.dev/companies/aws) S3）。

你的 coding agent 很可能已经为你 created（**provisioned)** 一个 database，这很好。在 AI 出现之前的旧日时光里，你得去老港口边拜访一家 database vendor，再念上一连串仪式咒语，才能让 database up and running。如今，只需点击几下。

Databases 并不光鲜，但它们是 stack 中最有可能毁掉你盛大 launch 的一环，所以你最好知道该如何妥善照料它们。

## 此前，Vandelay Industries 的故事

让我们快速回顾一下这个系列中正在 building 的东西……

**Art Vandelay**——Vandelay Industries 的老板，优质薯片的进口商和出口商——vibe coded 了一个 app：这是一个 public app，让潜在供应商可以与 Vandelay 做生意。Art 对它非常自豪。

在[第 1 篇](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)中，我们把这个 app split 成两半：[**frontend**](https://technically.dev/universe/frontend)（供应商看到的一切）和 [**backend**](https://technically.dev/universe/backend)（他们看不到的一切），两者通过 [API](https://technically.dev/universe/api) 相互通信。如果你想 vibe code 出真正能 work 的 apps，理解这两个 foundational app building blocks 之间的 difference 至关重要。

要与 Vandelay 先生合作，你必须提交申请（他非常挑剔）。下面这张表列出了 Art 接下来要逐一查看和评估的所有待处理申请：

![The Vandelay Industries supplier applications page, listing five applicants with columns for company, contact, country, chip type, monthly kg and status.](<media/92984daaae15ab58f29c5bb97025ce69b983165e-2048x1091.png>)

但这些申请究竟_住_在哪里？

Art 合上 laptop 后，它们依然存在。如果这门薯片生意像 Art 所想的那样腾飞，它们还得经受住一千家供应商同时申请。

那个地方就是 database。

如果你曾 built 过任何带有 login 或 saved list 的东西，你的 app 也有一个。如今大多数 coding agents 都会与 database providers（如 Supabase、Railway、Neon 等）integrate，并为你 set up 一个。

## database 究竟是什么

一个 database 就是一个[长大了的 spreadsheet](https://technically.dev/posts/the-beginners-guide-to-databases)。Open 一个 database，你就会看到熟悉的 shape——tables、rows、columns：

![The same applications data seen in a Postgres table browser, with a SELECT * FROM applications query above columns named company_name, contact_name, country, chip_type and est_monthly_kg.](<media/cb58cb2268d62c32610bcc189ffd8ef6b5e4a7fe-2048x875.png>)

*进出口管理应用里的供应商申请表*

如果你用过 Excel，这里的东西应该都不会吓到你。

difference 在于_是谁在 reading 它_。spreadsheet 由人来 read，人可以瞥见一个笔误或 missing data，耸耸肩，然后（试着）fix 它。

database 由 code 来 read，而 code 不会耸肩（据我们所知）。所以 database 更 stricter：每个 column 都有一个 fixed job（例如 hold country names），而且无论如何都会坚守这个职责。如果你试图把 phone number 放进那个 country name column，database 就会让你哪儿凉快哪儿待着。这是好事，因为这意味着从 database reading 的 apps 确切知道自己会得到什么。

所以，你的 vibe coded app 的整个 stability，乃至命运，都 depends on 你 clearly defining 自己的 table structure（就像你在 spreadsheet tabs 中会做的那样）。

这里还有一些细节，当你的 app 吸引更多 users 时，它们就开始变得重要，比如：

-   tables 如何 connect 在一起（使用一种叫作 **foreign keys** 的东西）。database 的一项看家本领，就是通过使用多个 interconnected tables 来 _efficiently_ storing data。
-   tables 应该如何被 optimally queried（称为 **indexes**）。随着 tables 因大量 data 而变得很大，你就得开始关心，自己能多快从中 get 出所需的 data。

当你的 app 势不可挡地取得成功时（也许像一列货运火车），你最好知道如何运用这些工具，免得 app “fall over”，让 users 收拾烂摊子。

## 为什么 coding agents 会 pick Postgres（以及 Railway、Supabase 和 Neon 究竟是什么）

当你的 coding agent built 你的 backend 时，它做了一个你可能没注意到的决定：它选用了 [**relational database**](https://technically.dev/universe/relational-database)。对于 [web app](https://technically.dev/universe/web-app) 赖以运行的日常 data，Relational databases 是 default choice，其中两大主流是 [**Postgres** 和 **MySQL**](https://technically.dev/posts/whats-a-relational-database)。Postgres 似乎最受 coding agents 欢迎。

但“Postgres”只是 engine。它必须在某个地方 run，而_这_才是你的 coding agent 真正替你做出的决定。有许多 options，而且它们各有不同：

-   [**Railway**](https://railway.com/?utm_medium=sponsor&utm_campaign=technically)：一站式提供 Postgres、用于 store 照片等东西的 object storage，以及将 app publish 到 internet 的 app deployment。
-   [**Supabase**](https://supabase.com/)：managed Postgres，还包含 [authentication](https://technically.dev/universe/authentication)（让 users 可以 sign up）+ object storage。你需要分别 deploy 自己的 app + backend（通常在某项 [cloud](https://technically.dev/universe/cloud) service 上，例如 [Vercel](https://technically.dev/companies/vercel)）。
-   [**Neon**](https://neon.com/)：与 Supabase 类似，只不过它是“[serverless](https://technically.dev/universe/serverless)”，意思是它会随 usage 而 scales up and down（而不是给你一台固定专属的“database server”）。

它们底层都是 open-source Postgres database engine；你选择的是由谁来 runs 它，以及还附带什么。

![Railway's New menu: choosing Database, then PostgreSQL from a list that also offers Redis, MongoDB and MySQL.](<media/07472e2aba3156c5ae32a70e0fde43260b8eceb9-2048x1155.jpg>)

由于 vibe coding，[database market](https://technically.dev/posts/the-details-production-databases) 正迎来高光时刻；providers 报告称，它们新增增长中的很大一部分，来自 AI agents spinning up 像你这样的 databases。

如今有数百家（也许更多）database providers。除了上面列出的这些 user friendly、刷张信用卡就能轻松上手的好伙伴，还有 Oracle、[MongoDB](https://technically.dev/companies/mongodb)、AWS 等巨头。但由于用 agents 进行 vibe coding 往往优先考虑眼下最容易 set up 的东西，你大多数时候最终都会选上面这些。如果你成为像 JetBlue 那样、每秒有数百万次 transactions 的庞大企业……你可能就会接到 Oracle 销售团队的电话。

## Schemas 和 relations：规则手册

database 的 strictness——哪些 data 被允许放在哪些 columns 中——必须写在某个地方，而这个地方就是 [**schema**](https://technically.dev/posts/the-excel-users-guide-to-databases-schemas)：每个 table、每个 column、每个 column accepts 什么 type 的 data，以及这些 tables 如何彼此 connect。

Art 为什么在意？因为他的 code 正指望着这些 rules。

例如，applications 中的 suppliers 需要以 kilograms 来 report 他们的 estimated monthly volume（伙计们，用上 metric system 吧）。est\_monthly\_kg column holds 一个 number，而 app 中的 dashboard displays 那个 number。

![Railway's Postgres data browser beside the Vandelay applications page, showing the same Kostanza Logistics row in the database and on the site.](<media/1cf77ad526a7d51e189070db6663a430fee81094-2048x1125.jpg>)

如果那个 column 中 stored 的是一个 word（比如 Newman）而不是 number，就会在某个层面 break 这个 app，因为这个 app 在 built 时就 assume 它在那里 getting 的是一个 number。那个 error 的“blast radius”取决于你的 code 在 guarded against data type errors 方面做得有多好，但总会有某个地方的某个人不高兴。在 worst case 下——真实的公司一直都在遇到这种情况——这个 error 可以 break 整个 app。

schema 就是用来 prevents 这种情况的：将 column declare 为 number，database 就会拒绝任何不是 number 的东西。它就像一个拿着写字板的夜店保安，只有 10 分的人才被允许进场（这比喻绝了）。

schema 也是 databases 将 data _split_ 到不同 tables、而不是把所有东西堆进一张巨大 sheet 的原因：让重要的 data 只 store 一次，从而便于 update。这个 concept 通常叫作 Normalization，值得再多解释一点。

假设 Kostanza Logistics 两次申请成为 supplier（他们当然会这么做）。如果他们的 country（“Latvia”）在每份 application 上都被 individually stored，那么当他们 updated 自己的 country 时，也得在每份 application 上把它找出来。

所以，你改为在 schema 中将它 split：一个 suppliers table holds 每家 company，且 exactly once，而 applications table 只通过一个 supplier\_id 来 points back 到它：

![Two tables side by side — a suppliers table with one row, and an applications table with three rows whose supplier_id column all point back to it.](<media/d496b9ec9dbc688724ab6a86fd75f2a7844f7c07-2048x462.png>)

一个 supplier，多份 applications。这被称为 **relation**，也是它们被称为 [relational databases](https://technically.dev/posts/whats-a-relational-database) 的原因。希望这些 relations 比我的家庭关系相处得更好。

#### 🚨 易混淆提醒

你还会听到 NoSQL databases，它们以这种 strict structure 换取 flexibility 和更容易的 scaling。它们确实存在，也被 widely used，而你几乎肯定不需要一个——普通的 relational Postgres 对你将 build 的几乎任何东西都绰绰有余。因为想象着 viral scale 而选择 NoSQL，就是给自己找了个你还没到时候需要面对的难题。

用心 designing 这些 relations 的艺术（抱歉）与科学，作为 database administration 这门 discipline 的一部分。

## 当 suppliers 到来时，什么会 breaks

上面的内容已足够让你 _understand_ 自己的 database。但我们希望，当它爆红、Art 被数百万份 applications 淹没时，它仍然能保持 running。

databases 的问题（和 apps 中许多东西一样）在于，当你独自在 laptop 上 testing，或者和几个朋友在本地小餐馆里 testing 时，一切都 works perfectly：

![George Costanza sitting at the Monk’s Cafe counter, talking to one other person in a nearly empty diner.](<media/dd5d6c334f1a2a9b1754d66b8a000e78029bdec7-860x484.png>)

问题会在最糟糕的时候出现：当你真的开始有 users，而他们开始做你没有预料到的事情时。我们来推演几个场景：

**两个人，一托盘货。** Vandelay 的 Costanza's Sea Salt 只剩最后一托盘，而两份 orders 相隔一 millisecond，目标都是它。是什么阻止 app 把同一托盘货卖两次？

在这种情况下，靠的是一组 guarantees，其 acronym 是 [**ACID**](https://technically.dev/posts/the-details-production-databases)。这些字母各有所指，但核心承诺是：database **按顺序处理 actions，不让它们发生冲突（in order, without letting them collide）**，即使它们在同一瞬间到达也是如此。底层的 Postgres engine 就是专门为 handle 这类情况而 built 的。

它 locks 那个 row，完成一份 order，然后礼貌地告诉第二份，来晚了。只有一个 user 时，这种情况根本不可能出现。

**Connections 耗尽。** Postgres 同时只能 hold 几百个 open connections。本来没问题，直到你的 app 被 deployed 为 serverless functions，每个都抓取自己的 connection，traffic 突然激增，数千个 functions 开始争抢那些 slots。

突然间，app 开始 refusing logins，并提示“too many connections”，这正是 vibe coded app 遇上真正的 traffic 时最经典的翻车场面。fix 是一个 **connection pooler**，它让许多 app connections 经由少量实际的 connections 通过（Supabase、Neon 和 Railway 都提供这个东西）。你不必 build 它，但需要知道要把它 turn it on。

**在 100 rows 时还 fast 的 page，到了一百万 rows 就 dies 了。** 没有 **index** 时，database 要通过 checking _每一个_ row，才能 finds 正确的 row(s) 来 match 一个 [query](https://technically.dev/universe/query)。users 有限时不是什么大事，但随着你 scale，就会痛苦不堪。index 是一种 shortcut，你把它 add 到实际用于 search 和 join 的 columns 上，比如 supplier\_id。

这就是 app 在 demo 中 snappy、却在走红那一周变得 unusable 的最常见原因，没有之一。

#### 🖇 工作中的例子

问任何一个 engineer，某次 page“突然变 slow”是怎么回事，你都会听到同一个故事：它以前并不是不 slow——只是 data 从来没多到足以让它 slow，直到有一天终于够多了。fix 几乎总是一个自 launch 起就一直缺失的 index。你的 AI 不会 add 你需要的每一个 index。知道要让 coding agents review 你的 indices（indexes？），这一点很重要。

**知道在哪里找到你的 database backups。** managed providers（Railway 等）通常会进行 automatic backups，并且能把你的 database roll 回某个时间点（或者至少是前一天，取决于你付了多少钱）。

backup 就像灭火器。你很少会需要它，但当你需要它时（比如 coding agent 不小心 wipes 了你的 database），你就真的非常需要它。

拜托，现在就检查一下，只要一分钟。

## Storage：大块头放在哪里

还有一件事，你的 AI 可能已经悄悄做对了，也可能悄悄做错了。Databases 很擅长处理 structured data（names、numbers、dates），却不擅长 storing images 和 videos 这样的 big files。

当 supplier 给 application 附上一张薯片工厂的照片时，那张照片不该放在 database _里面_；把 files 塞进去会让每个 query 都 slower，整个系统的 run 成本也更高，而且每多一个 user，情况都会更糟。

相反，files 应该放进 **object storage**，你可以把它想成一大堆东西。想象一个巨大的、贴好标签的储物柜房间，里面放着 images、PDFs 和 video。

最有名的是 Amazon S3；在 Railway 上，它叫作 **Bucket**。

![Two Railway service cards: a Postgres database marked Online with a postgres-volume, and a new storage service labelled Bucket.](<media/2ea8fee60580ca2b8afaab3a4a41948d65344a62-1234x418.png>)

这两个 systems 协同工作：file 放在 storage 中，database 则保留指向它的 _link_。database 就像一张索引卡，上面写着“照片在这个地址”。Storage 则是真正存放照片的储物柜。

## Migrations：在不 taking it down 的情况下 changing 一个 live database

没有 database schema 会永远保持不变，除非是被 Atlassian 收购的产品。

在用最初的 database schema designed 最初的 app 之后，Art 意识到，他想向 suppliers table 中 add 一个 phone number column。这听起来很简单，但对于一个 real users 正在 actively hitting 的 database 来说，这是一个需要谨慎处理的 operation，因为 app depends on 当前的 shape，而一个 change 就可能 take the whole thing down。

[**migration**](https://technically.dev/posts/the-excel-users-guide-to-databases-migrations) 是安全完成这件事的方法。不是手动操作 live database，而是将 change 写成一个 file（add\_phone\_number\_to\_suppliers），再用一个 command 来 applied（在 running 一个 deployment 时，作为 [CD](https://technically.dev/posts/whats-cicd) 的一部分）。

因为它是一个 file，这个 change 就是 documented、在 runs 之前是 reviewable 的，而且是 reversible 的。它还会与你的 code 一起被 committed，因此你的 project 会保留一份 ordered history，记录你的 database 曾经发生过的每一个 structural change。

如果你出于某种原因需要 create 你的 database 的一个新 version，你真的只需按顺序 rerun 这些 files。

对 AI-generated migrations 保持怀疑很重要。你的 coding agent 会满怀信心地交给你一个 migration，但如果你不小心，“只是 adding a column”很容易变成 deleting 一整个 table。

为了避免这种情况，你（以及你的 coding agent）应当在你的 laptop 上 running 的 local database 上，或者在 cloud 中专用的 staging database 中 test database changes。不要让你的 coding agent 拥有对你的 [production database](https://technically.dev/universe/production-database) 的 access——那应当只由你和你的 deployment process 来操作。

## Art（和你）现在走到了哪一步

Part 1 中的 applications page 不再是谜：data 位于 Railway 上的一个 Postgres table 中，schema 让每个 column 都规规矩矩，relations 避免 suppliers 被 stored 两次，而 ACID 避免两个 orders 买到同一个 pallet。希望你现在已经明白这一切意味着什么。

你现在知道了那些最终会在 production 中咬你一口的恶龙（managing schema changes、connection limits、indexes、backups），这意味着你可以在 launch 那一周_之前_，而不是在那一周期间，向你的 coding agent 询问这些问题。

还剩一个问题，而且是个大问题：那个满是 supplier data 的 dashboard？现在，internet 上的任何人都可以 open 它。Art 还不知道。Newman 知道。这将在 part 3 中讲到，那一篇将介绍 auth + security。