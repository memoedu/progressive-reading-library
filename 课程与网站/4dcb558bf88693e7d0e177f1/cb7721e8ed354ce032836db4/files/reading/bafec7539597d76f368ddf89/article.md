# 当 app goes down 时会发生什么？关于 outages 的一切

死亡、税收和 outages：为什么当 software engineer 并不总是那么轻松。

一位睿智的 engineer 曾说，只有 3 件事是确定的：死亡、税收和 outages。而当 app goes down 时，对公司来说，这就像一场俗称的泰坦尼克号灾难——所有人紧急出动，engineers 在深夜的奇怪时刻 getting paged，大家慌忙进行 Slack Huddles，直到找到罪魁祸首（通常是 DNS）。但 outage 到底_是_什么？app go down 意味着什么？为什么 teams 就不能 build _永远不会_ go down 的 apps 呢？

请欣赏下面这 2,000 字，讲述每位 engineer 最可怕的噩梦。

## cloud apps 神奇的内部运作

要理解 app goes _down_ 时发生了什么，最好的办法是先理解 app _没有_ down 时发生了什么。要让你能够 open Twitter、scroll through 你的 home page、click on 一条 tweet 并 send 一条 reply，哪些事情必须_顺利进行_？事实证明，必须顺利进行的事情_非常多_。

Technical 读者一定非常熟悉 engineering 中常见的老问题：“当你把 URL type 到 browser 中时，会发生什么？”——这是一个经典的 coding 101 interview question，远比表面看起来复杂。这里我们不妨把注意力放在一个 functioning app 必须具备的各种 _components_ 上。当你使用 Twitter 这样的 app 时，下面这些东西都在努力工作，各司其职：

### 1\. 一个 [frontend](https://technically.dev/universe/frontend)

[这个 frontend](https://technically.dev/posts/the-details-frontends-and-backends) 对 app 而言，就像餐厅的前厅。FOH 的工作是充当 [client](https://technically.dev/universe/client) interface：接受预订、安排你入座、给你上菜，等等。而 app frontend 的工作同样是充当 client interface：这是 app 中你实际 see、interact with、click on 等等的部分。

frontend 需要放在某处的一台 [server](https://technically.dev/universe/server) 上，这台 server 位于 [cloud](https://technically.dev/posts/whats-cloud) 中，这样当你把那个 URL type 到 browser 中时，就会有一些 formatted 得很漂亮、外观简洁的 [HTML](https://technically.dev/universe/html) pages 被 sent back 给你。frontend 所做的事情通常不需要多少 raw processing power，因此像 [Vercel](https://technically.dev/posts/what-does-vercel-do) 这样热门的 hosting 选项会把你的 frontend [cache](https://technically.dev/posts/whats-a-cache) 在世界各地的 data centers 中，让它们更靠近你的 users → load faster。

### 2\. 一个 [backend](https://technically.dev/universe/backend)（两个部分）

backend 就像餐厅的后厨。BOH 的工作是备菜和做饭，这（[也许](https://www.amazon.com/Unreasonable-Hospitality-Remarkable-Giving-People/dp/0593418573)）才是让餐厅能够开门营业的最重要环节。你在 Twitter 上看到的所有 data——tweets、usernames、like counts 等等——都是在 Twitter backend 中备好并烹制出来的食物。

在理解 outages 时，我喜欢把 backend 看作包含**两个部分**：[database](https://technically.dev/universe/database)，以及其他所有东西。**database** stores 所涉及的实际 data：likes 的 number

、tweet 的 text，等等。<strong>“其他所有东西”</strong>负责 retrieving 那些 data、对其进行 formatting，并让它们准备好供 frontend use。Developers 非常重视 separating data and logic；可以把“其他所有东西”理解为所有 supporting code，它们让 database stores 的 data 变得有用。

backend 通常是 application 的 performance bottleneck：你能以多快的速度 retrieve 和 format data，是 fast apps 与 slow apps 之间最大的区别。因此，backend [infrastructure](https://technically.dev/universe/infrastructure) 是\_非常\_重要的。这就是为什么会有复杂的 app deployment [frameworks](https://technically.dev/universe/framework)，例如 [Kubernetes](https://technically.dev/posts/whats-kubernetes)，用来确保 complex backends 能够 running smoothly and quickly。

### 3\. Networking（网络通信）

[Networking](https://technically.dev/universe/networking) 就是你的各种 app components 彼此 talk to each other 的方式。过去，apps 的 networking 相当简单，因为你的整个 app 都 ran 在一台大型 server 上。client（用着 laptop 的你）所需要做的，只是向这台 server make requests，然后 get back 一个 response。

唉，我们已经偏离了前辈们的简单生活。如今的 Apps，即使规模并不庞大，也可能变得极其复杂，有数十甚至数百台不同的 servers 彼此 communicating（[“microservices”](https://technically.dev/posts/what-are-microservices)）。每台 server 都需要 permission，才能通过正确的 [ports](https://technically.dev/universe/port) access 其他 servers。事实上，这些事情已经复杂到出现了整套 frameworks（例如 [Envoy](https://www.envoyproxy.io/)），专门用于 _managing the communication between_ 你的庞大 [microservice](https://technically.dev/universe/microservices) fleet 中的各个成员。

…

所以，你想知道 app goes down 时会发生什么？这些东西中，任何_单独_一个出了足够严重的问题，你的 app 就完蛋了。

## 当 \[\] 不工作时会发生什么？

那么，这些 app components 中的某一个不工作时，究竟会发生什么？首先，值得一提的是，你实际上可能遇到三种 major outages：

1.  **明显的那一种，**

也就是 app 对你来说根本无法 load，

2.  **不那么明显的那一种，**

也就是 app 能够 loads，但部分 functionality 遇到了 errors，例如你尝试 tweet，它却说“抱歉，我们的 servers 现在很忙”，还有

3.  **最隐蔽、最凶险的那一种，**

也就是一切_看起来_都工作正常，但 backend 上的某个地方正在出大问题，你的 data 正在被弄乱。这种情况的一种常见表现是：你 tweet，app 说一切顺利，但实际上你的 tweet 从未真正被 tweeted。

所以，记住 outages 可能以各种不同方式表现出来这一点……

### 1) Frontend outages（前端故障）

这些情况通常相当少见，因为 frontends 的 run 相对简单，而且如今往往会在世界各地的 servers 上被 [cached](https://technically.dev/posts/whats-a-cache)。偶尔，一些看似无害、试图 correctly format 一个 date 的 frontend code 会 misfire，导致整个 page 无法 load。但更有可能的是，如果你的 frontend 要引发问题，那也会是较小却烦人的事情，比如 button 不 working、[UI](https://technically.dev/universe/ui) 不 acknowledging 某个 action，等等。我把这些看作 bugs，而不是 outages。

但两者之间只有一线之隔。假设 Twitter frontend 是 broken，以至于当你 write 一条 tweet 并 click tweet 时，它实际上并不 work。backend 完全 working 正常，但 frontend 不让你 press 那个 button；于是全世界的人都被 blocked，无法 tweeting。我想，大多数人都会把这称为 downtime 或 outage。

我的理解是，frontend 是你通向 backend 的 interface。而如果它 broken 的程度足以让你无法 normally use backend，那就是 outage。

### 2) Backend outages（后端故障）

与 frontend outages 不同，backend outages / downtime 经常发生。最常见的罪魁祸首是 **database**。以下是几种常见的 scenarios：

#### Data 被意外地从 database 中 deleted

这就是 [2022 年 massive Atlassian outage](https://newsletter.pragmaticengineer.com/p/scoop-atlassian) 背后的原因：一个 [script](https://technically.dev/universe/script) 意外地 deleted 了 customer data。一个不明就里的旁观者可能会想：得有多蠢，才会从自己的 database 中 delete customer data？实际上，这比你想象的容易得多。看看下面这个 [SQL query](https://technically.dev/posts/sql-for-the-rest-of-us)，它会从 users table 中 deletes 一个 _single user’s_ data；如果你需要 comply with GDPR regulations，这就是一种常见的 use case：

```
DELETE FROM usersWHERE user_id = ‘123’
```

看到末尾带有 `WHERE` 的那个 clause 了吗？它告诉 database，_只_ delete 那个特定 customer 的 row。如果你意外地从 [query](https://technically.dev/universe/query) 中 deleted 了那一行，就会变成这样：

```
DELETE FROM users
```

而且，你猜对了，这就会 [delete 你的整个 users table](https://www.postgresql.org/docs/8.1/sql-delete.html)。如今，大多数公司都会 backup 自己的 data，诸如此类，但我想说的是，这种手滑绝非不可能发生。

围绕 deletion 的另一种变体，是意外地 rewriting 那些需要采用 specific format 的 data，就像 [Retool 几年前做的那样](https://retool.com/blog/running-safe-database-migrations-using-postgres)。

#### database 承受的 load 太多，因而不 work

如果一切顺利，你的 app 会 grows，每天都有更多 users sign up。这当然很好！但如果你的 database 没有能力 handle 所有这些新的 data 和新的 traffic，它就可能不堪重负，以至于不再 normally responding to requests。我在 Retool 工作时，这种情况发生过好几次。这也是去年一次短暂的 [AWS Lambda outage](https://aws.amazon.com/message/061323/) 的原因。

要 fix 这个 issue，你通常只需要 size up 这个 database。但要发现你的 app 已经 down、查明_为什么_，然后真正 fix 它，都需要一段时间。不能仅仅因为 fixes 显而易见或是基础性的，就认为问题会很快得到 resolved（不过，后面再详细谈这一点）。

> <strong>🔍 深入看看 🔍</strong>databases 难以 scale 到更高的 traffic 量，背后有许多不同原因。显而易见的一个就是 storage size：当你 [deploy](https://technically.dev/universe/deploy) 一个 database 时，你会选择需要多少 storage。而如果你有很多 users，就可能耗尽这些 storage（就像相机里的 SD card 一样）。但你的 database 也可能遇到 speed 方面的问题：如果有海量 requests 涌入，你可能需要 [scale your database horizontally](https://technically.dev/posts/whats-serverless)。

#### Database migrations（数据库迁移）

Database [migrations](https://technically.dev/universe/migration)（Technically 关于这个主题的文章即将推出）是不断成长的公司日常工作的一部分。到了某个时候，你会想把自己的 [production database](https://technically.dev/posts/the-details-production-databases) move 到另一家 vendor，采用对你而言 faster、cheaper 或在其他方面更好的 solution。而如果你进行 database migration，从 statistically 的角度看，似乎 experience downtime 的可能性比不发生还大。过去几年的例子包括 [Slack](https://slack-status.com/2023-08/8ec13e4962a9bf43) 和 [Google Cloud](https://www.crn.com/news/cloud/the-15-biggest-cloud-outages-of-2022?page=2)。

### 3) Networking outages（网络故障）

也许_最_常见的 outage 类型就是 networking outage，也就是 application 的不同 parts 无法 properly talk to each other。networks 出岔子的方式大约有一百万种（例如[这次 Microsoft outage](https://www.crn.com/news/cloud/the-15-biggest-cloud-outages-of-2022?page=10)），但 software 的 network outages 最常见的原因，远远领先于其他原因的，是 **DNS**。这就是 2021 年那次大规模 Facebook/Instagram outage 的原因，我[曾在这里写过](https://technically.dev/posts/what-happened-to-facebook)：

> 要理解 Facebook 发生了什么，你还需要知道最后一块拼图，它叫作 BGP routing。BGP 代表 _Border Gateway Protocol_，通常被称为 [internet 的“邮政服务”](https://www.cloudflare.com/learning/security/glossary/what-is-bgp/)。它的工作很简单：find 让 data 在 internet 上的 two points 之间 travel 的 most efficient route。  
>   
> 当你 load [www.facebook.com](http://www.facebook.com/) 时，BGP 负责通过 internet 这个疯狂而混乱的 computers network，finding 通往 Facebook 的 servers（以及返回）的 quickest、most efficient path。BGP 的奇怪之处在于，它基本上是 autonomous 的——没有 central body 在 controlling 它，尽管它似乎是 internet 基础中最重要的部分之一。这意味着，misconfiguring 任何与 BGP 有关的东西，都可能让 internet 的大片区域 offline，因为 traffic _无法 find 它们_。  
>   
> 许多人认为，Facebook 似乎就发生了这样的事情。Big Blue operates 自己的 data centers——其中有数千甚至更多的 interconnected servers——它们 store 你的全部 data、host 这个 app，还 carry Facebook 的 internal services，比如 email 和 internal tools。他们似乎（意外地？）removed 了那些将其 [DNS](https://technically.dev/universe/dns)——也就是 Facebook domains 到其 server [IP addresses](https://technically.dev/universe/ip-address) 的 mapping——connect 到 web 其余部分的 BGP routes。Facebook 的 servers 或 apps 并没有任何 _wrong_；只是我们无法通过 internet access 它们。

像 BGP 这样的 DNS-related 事物造成了如此多的 outages，以至于如今这已经成了一个梗。

![it was dns](<media/f55df8b3286a7fc1eecbc9be9529016bf8e621f6-1475x879.png>)

更多例子请参见 [Square](https://squareup.com/us/en/press/an-update-on-last-weeks-outage)、[Microsoft](https://www.networkworld.com/article/971873/global-microsoft-cloud-service-outage-traced-to-rapid-bgp-router-updates.html) 和 [Virgin Media](https://blog.cloudflare.com/virgin-media-outage-april-4-2023)。

### 4) \[额外内容\] 其他 outages

outages 最有趣的地方在于，它们每天都能找到新的发生理由。虽然大多数多少都会与我们已经介绍的 3 类有关，但还有其他原因（多得多）。例如，Cloudflare 去年发生了一次 [big outage](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage)，因为公用事业公司进行计划外维护，导致他们的一个 data centers 失去了 power（就是字面意义上的电力）。也可能是夏天天气太热，导致[你的 data center cooling systems break](https://www.crn.com/news/cloud/the-15-biggest-cloud-outages-of-2022?page=11)。谁知道呢！！

## 好吧，但为什么它们要花这么长时间才能 resolve？

如果你已经读到这里，希望你对于理解 outages 为什么会 _happen_ 已经有了相当的把握。但一直困扰我的是：为什么有时要花_那么长时间才能 fix 这些问题_？去年 Atlassian 的 outage 持续了 _9 days_，你尽可以拿自己的银行存款打赌，当时能调动的 engineers 肯定全都投入其中，试图 fix 它。他们很笨吗？不是。

首先，大多数 outages 都会极其迅速地得到 resolved。但就像地方新闻频道从不会报道没有发生谋杀案一样，你也很少听说规模小、很快就得到 resolved 的 outages（除非你是某个 tool 的 power user 之类）。所以，这一点值得说明。话虽如此……

**大多数** outages 需要一段时间才能 fix，是因为弄清楚究竟哪里出了问题本身就需要时间。Developers 有相当 sophisticated 的 infrastructure，可以在_某些地方_出了问题时向他们 alert——例如 [Datadog](https://technically.dev/posts/what-does-datadog-do)、[PagerDuty](https://www.pagerduty.com/) 等——但这只是第 1 步。当你知道自己的 app 已经 down 时，就需要寻找究竟是什么 caused 它 go down。然后，一旦知道问题出在某个部分（frontend、backend、database），你还需要弄清楚那个部分中具体的哪个 _part_ caused 它 go down。接下来还得弄清楚这一切_为什么_会发生，这样才能 fix 它，并确保它不会再次发生。这一切都需要时间！而有时，导致 app go down 的问题是如此 niche 且 unrepeatable，简直令人啼笑皆非，查起来真像一桩悬案。

但 outages 需要一段时间才能 resolve，并不总是出于这个原因。有时，即使知道了病因，也未必能立刻看出该怎么治疗。我们再用 Atlassian 的例子：他们似乎很快就意识到了自己的 apps _为什么_处于 down 状态，但[情况如此 complicated](https://newsletter.pragmaticengineer.com/p/scoop-atlassian)，以至于要 _fixing 这个问题_，就必须针对每位 customer 采用 bespoke process：

> 那么，为什么 backup 要花上几周？在他们的“How Atlassian Does Resilience”页面上，Atlassian 确认，他们可以在几小时内 restore 被 deleted 的 data：  
>   
> “Atlassian 每季度都会 tests backups，以便进行 restoration；这些 tests 中 identified 的任何 issues 都会被 raised 为 Jira tickets，以确保所有 issues 都会得到 tracked，直到被 remedied。”  
>   
> 不过，这里有个问题：Atlassian 确实可以在几小时内将所有 data restore 到某个 checkpoint。  
>   
> 然而，如果他们这样做，虽然受影响的 ~400 家公司会取回自己的全部 data，其他所有人却会失去那个时间点以来 committed 的所有 data。  
>   
> 因此，现在每位 customer 的 data 都需要被 selectively restored。Atlassian 没有 tools 能够批量完成这件事。  
>   
> 他们也在这次更新中确认，这就是问题的根源：  
>   
> “我们（目前）尚未 automated 的，是在不 affecting 任何其他 customers 的情况下，将 customers 的一个 large subset restoring 到我们现有的（而且目前正在使用的）environment 中。”  
>   
> 在 outage 最初的几天里，他们通过 manual steps 来 restored customer data。他们现在正在 automating 这个 process。不过，即使有了 automation，restoration 的规模仍然很小，而且只能以 small batches 进行：  
>   
> “目前，我们正在分 batches restoring customers，每次最多 60 tenants。End-to-end，将一个 site 交还给 customer，需要经过 4 到 5 elapsed days。" 我们的 teams 现在已经 developed 了 run multiple batches in parallel 的能力，这有助于 reduce 我们的 overall restore time。”

各位，事情就是这样。要迅速 resolve 一次 outage，你需要知道它正在发生，找出罪魁祸首，再 fix 它，而且这一切都要在几小时内完成（理想情况下还要更快）。有时候，当 software engineer 并不像人们想象的那么轻松！