# Datadog 是做什么的？

Datadog 是 monitoring software - developers 使用它来获得对其 servers 和 applications 的 operational visibility。

Datadog 是 **monitoring software** - developers 使用它来获得对其 servers 和 applications 的 operational visibility（什么 broken 了？什么 taking too long 了？）。

-   随着 applications 和 infrastructure 变得更加 complex，developers 需要知道什么在 **going on under the hood**，以便他们能够 pre-empt 和 troubleshoot
-   Datadog 提供一个 product 和一系列 SDKs（小型 code libraries），让你能够 **instrument 你的 application**、record 你的 metrics，并对它们进行 analyze visually
-   一般来说，Datadog platform 有 **4 个 major components**：server monitoring、application monitoring、logs 和 Other Stuff™

这家位于纽约的 company（说来还挺意外）早在 2019 年就 IPOd 了，并在 2024 年达到 $2.68 billion 的 revenue，year-over-year growing 26% \[1\] 以下出自 Datadog 最近的 10-K filing：我们在最近几个 periods 中 grown rapidly，截至 December 31, 2024、2023 和 2022 的 fiscal years 的 revenues 分别为 $2,684.3 million、$2,128.4 million 和 $1,675.1 million，意味着从截至 December 31, 2023 的 fiscal year 到截至 December 31, 2024 的 fiscal year，year-over-year growth 为 26%，而从截至 December 31, 2022 的 fiscal year 到截至 December 31, 2023 的 fiscal year 为 27%。。所以，他们显然找对了路。

## Servers、apps 和 metrics

这是我们第一次写 monitoring 和 observability，因此值得退一步来理解：(a) 为什么 developers 需要这种 _visibility_ 和所有这些 _[metrics](https://technically.dev/universe/metric)_，以及 (b) 我们是如何走到今天的（为什么 10 年前没有 Datadog？）。

你在 internet 上使用的每个 app 都在[某个地方 running on a server](https://technically.dev/posts/whats-cloud)。直到不久前，这还真的就是指一台 [server](https://technically.dev/universe/server) - 一台巨大的 computer - 所以，你拥有的 computing power 就只有那么多；如果你想知道为什么东西 slow 了，以及为什么你的 users 在用 Java 给你发送 infinite 的“去你妈的” loops，你也只有一个地方可以查看。在[你的 server](https://technically.dev/posts/what-are-computers) 上，有几个 metrics 是你需要留意的，以确保一切都在 running smoothly：

-   **[CPU](https://technically.dev/universe/cpu-processor)** – 你的 server 正在进行多少 processing，以其 total processing power 为参照（例如，4 个 CPUs 中的 3 个）
-   **RAM** - 你的 server 正在使用多少 [memory](https://technically.dev/universe/ram-memory)（例如，3GB/4GB memory）
-   **[Disk](https://technically.dev/universe/disk-ssd-hdd)** - 你的 server 正在使用多少 storage（例如，450GB/500GB stored）
-   **IO** - 你的 server 从 memory 和 disk 中 reading 和 writing 东西的速度有多 fast

[Linux](https://technically.dev/universe/linux) 中有一些 basic utilities，可以对其中很多东西进行 monitoring，比如 [htop command](https://www.geeksforgeeks.org/htop-command-in-linux-with-examples/#:~:text=htop%20command%20in%20Linux%20system,server's%20processes%20in%20real%20time.&text=htop%20supports%20mouse%20operation%2C%20uses,processor%2C%20memory%20and%20swap%20usage.) – 提醒一下，它现在仍被大量使用 – 但这基本上是一个 reactive process。出了问题，你才会去检查原因。

后来，有几件事发生了变化：

### 1) Infrastructure 变得更容易了，但也更加 complicated

[Docker 和 Kubernetes](https://technically.dev/posts/whats-docker-and-what-are-containers) 一出现，情况就发生了很大变化 - “servers”这个 concept 变得复杂得多，因为在你的 code 与它所 running 的 [infrastructure](https://technically.dev/universe/infrastructure) 之间，多了一层厚厚的 abstraction。这意味着问题的 surface area 更大了 – 你遇到的问题可能出在 Docker _或者_你的 server 上 – 但也意味着有一些更小众的事情需要担心，比如你的 [Kubernetes](https://technically.dev/universe/kubernetes) cluster 难以 restarting pods，以及其他一些我也没完全弄明白的事情。

### 2) internet 变得更大了

另一件事是，internet 变得广泛可用了，所以现在 apps 的使用者有，怎么说呢，数十亿人。因此，当每小时 loading Facebook.com 的人是 2 billion 而不是 200 时，可能出问题的地方就多得多，而且关键在于，_fix 它们、并且 fix 得 quickly，变得更加重要了_。

#### 🔍 深入看看

除了 servers，developers 也需要开始 monitoring 他们的 **application performance**。发往我们 backend 的 requests 需要多长时间才能 fulfill？users 在他们的 profile page 上会遇到任何 errors 吗？其中任何一项出现问题，都可能是 server 的 fault，_也可能_是 application 的 fault，这让 investigating 变得更加烦琐。

这就是最主要的两项变化，但与此同时，幕后还发生了很多其他事情，共同形成了让 Datadog 能够 grow fast 的环境。从 monolithic apps 转向 [microservices](https://technically.dev/universe/microservices)，为 monitoring 创造了更多 individual entry points。而随着 companies 从 on-prem 转向 [cloud](https://technically.dev/universe/cloud)，通过 building native [integrations](https://technically.dev/universe/integration) 来节省时间，也变得更加 feasible。

所以，总的来说，developers 面对的是更加 complex 的 infrastructure，_以及_更大的压力：他们必须 understand、monitor，并让这些 infrastructure 保持 running smoothly。这也是 [DevOps](https://technically.dev/universe/devops)（development operations）开始成为一门独立 discipline 的部分原因 – companies 雇用整支 developers 团队，_就只是为了 _[deploy](https://technically.dev/universe/deploy)_ 和 monitor infrastructure_。于是，在 3AM 的 pager 嗡鸣声和愤怒的经理们留下的灰烬中，一个巨头诞生了。

## basic Datadog product 是怎样的

对 DevOps teams（以及在你的规模还不足以拥有 DevOps team 之前，那些普通的 full stack developers）来说，Datadog 简直是天赐之物。它会 hooks up 到你的 infrastructure（[Docker](https://technically.dev/universe/docker)、Kubernetes、普通的 Linux 等），并 automatically pulls CPU 和 Disk usage 等 metrics。

![how datadog works](<media/df5fc5b34ff19aaa63d74c0b45891f9b24c752fd-1456x842.jpg>)

这个 basic product 的工作方式如下：

1.  在你的 servers 上 Install Datadog（他们把它称为“agent”）
2.  Datadog 会 collects 你的 performance data，并 stores 它
3.  你可以随心所欲地 visualize 这些 stored data，并对它们 set alerts

与大多数 developer tools 一样，Datadog product 由两部分组成：一部分是你必须与你的 application 进行 integrate 的 code libraries（SDKs），另一部分是供你执行 admin tasks、dashboarding、setting alerts 等操作的 web interface。一个 basic Datadog dashboard 可能是这样的：

![rum performance overview](<media/e4c1d1cae1fde5915bf81a1571db6ab8f9c5aafa-2500x1417.png>)

你会注意到，它正在 tracking page views、[frontend](https://technically.dev/universe/frontend) errors、server errors 和 long running server tasks - 你可以使用 Datadog SDK，在你的 app 中 instrument 这些 specific metrics。

尽管你可以用它来 monitor on-prem servers \[2\] 以下出自 Datadog 最近的 10-K filing：Infrastructure Monitoring。我们的 Infrastructure Monitoring platform 提供对 public cloud、private cloud 和 hybrid environments 中，以及 containers 和 serverless architectures 中的 IT infrastructure 的 real-time monitoring，确保 applications 的 performance 和 availability。，但 Datadog 本身_只能够 works in the cloud_，这很有意思，因为考虑到他们的 market cap 和 customer list，你会以为他们正在向那些根本不会考虑 cloud 的 organizations 销售产品。这些 companies 可能更愿意将 cloud 用于 monitoring，因为其中涉及的 PII 很少或根本没有，但这条线索值得继续追踪（注意：主要 competitor [New Relic](https://newrelic.com/) [也不 deploy on prem](https://technically.dev/posts/[https://youtu.be/Tk0gGDsmUtQ?t=1656%20490]\(https://youtu.be/Tk0gGDsmUtQ?t=1656%20490\))）。

## Datadog 的 product suite

没有哪家 $34B 的 enterprise software company 只有一个 product，Datadog 也不例外。一般来说，他们的 product suite 可以归入 4 个 distinct buckets。Dashboards 和 alerting 有点像一个 meta-layer，在所有这些东西之上 works。

### 1) Infrastructure monitoring（基础设施监控）

Infrastructure monitoring 就是关注你的 core infrastructure，它在 application level _below_。Datadog 有适用于 Docker、Kubernetes、Heroku、Ubuntu 等的 [agents](https://docs.datadoghq.com/agent/)（integrations）——只要你不是被困在某个 legacy data center 里，而它的管理者是一个名叫 Karl、穿着工装裤和 Slayer T 恤上班的家伙，那基本上你会用到的一切都包括在内。例如，以下是 Datadog 为其 [Docker agent](https://docs.datadoghq.com/agent/docker/?tab=standard) 默认 collects 的 metrics：

![metrics table](<media/8fe23858395f03d06221dbcbf219e32cf6b9f905-1344x1042.png>)

还是那句话，这些 data 只是放在那里，并没有多大价值——Datadog 真正厉害的地方，在于能够把这些 data pull 到 dashboard 中，对它们进行 visualize，并 set alerts，让你在出现问题时知道。

### 2) Application monitoring (APM)（应用监控）

Application monitoring 比 server monitoring 高一个 level——developers 通过它查看自己的 frontend 和 backend performance。如果你有一个 [endpoint](https://technically.dev/posts/whats-an-api)，它会 returns user information，而你用这些信息来 populate 一个 profile page，那么你可能想 monitor 这个 request 有多 fast，以及它是否 returns 你所预期的那类 data。

![error graph](<media/3645e6faf87123bf2b0aa0ae9547e98ea89fe0fe-1920x1200.png>)

APM 本身就是一个 category，还有像 [AppDynamics](https://www.appdynamics.com/)、[DynaTrace](https://www.dynatrace.com/) 和 [Sentry](https://sentry.io/welcome/) 这样的其他公司，整个公司大部分收入都来自这项业务。

### 3) Log management（日志管理）

最近，Datadog released 了一款 [log management product](https://www.datadoghq.com/product/log-management/)——它 gathers 你的 server generates 的所有 logs，对它们进行 stores，并让你可以 analyze 和 search 它们。Using logs 通常是 _monitoring 之后_的下一步——如果 Datadog 显示你的 server 出了什么乱子，你就会去找这个 server 正在 emitting 的 logs，其中应该 contain 关于正在发生什么的有用 info。

![log explorer pipelines](<media/7f67516ae25a5d93fcbc483a3405bd14565b8bf2-1500x900.png>)

这与 [Splunk](https://www.splunk.com/) 和 [Elastic](https://www.elastic.co/) 赖以赚钱的业务构成直接竞争，所以看看它接下来会如何发展，会很有意思。

前面这 3 个 categories——infrastructure metrics、APM 和 logs——经常被称为 [3 pillars of observability](https://www.oreilly.com/library/view/distributed-systems-observability/9781492033431/ch04.html#:~:text=Logs%2C%20metrics%2C%20and%20traces%20are,ability%20to%20build%20better%20systems.)（像是什么希腊万神殿之类的说法）。

### 4) 其他东西™

有点像 Segment，也在一定程度上像所有逐渐成熟的 developer focused companies，Datadog 一直在 release 新的 products；这些 products 单独来看并没有开创性，可能也只占 revenue 的极小一部分，但有助于 build 他们的 ecosystem，让整个 Datadog suite 更具吸引力。举几个 examples：

-   [Continuous Profiling](https://www.datadoghq.com/product/code-profiling/)：在 [production](https://technically.dev/universe/production) 中对 code 进行 analyzing，方式是 automatically
-   [Security Monitoring](https://www.datadoghq.com/product/security-monitoring/)：在你的 app 各处进行 real time thread detection
-   [Real User Monitoring](https://www.datadoghq.com/product/real-user-monitoring/)：查看 apps 之间的 user journeys

其中有些迟早会 sunset；每家 enterprise software company 最终都会成为一个 ecosystem，因为每个 individual product 在一起 integrated 到一个 single package 中时，value 都会高得多（至少我的 strategy textbooks 是这么告诉我的）。

而且 Datadog 的 ecosystem strategy 显然正在奏效——约 83% 的 customers 使用不止一个 product，50% 使用超过四个 products，26% 使用超过六个 products。\[3\] 摘自 Datadog 最近的 10-K filing：此外，截至 December 31, 2024，我们约 50% 的 customers 正在使用超过四个 products，高于一年前的约 47%；约 26% 的 customers 正在使用超过六个 products，高于一年前的约 22%。

## 延伸阅读

-   My friend Adam wrote [a great piece](https://napkinmath.substack.com/p/datadog) on the history of DevOps and how Datadog came to be
-   Datadog’s documentation is generally just ok, but [their getting started guide](https://docs.datadoghq.com/getting_started/application/) is useful for breaking down the different product lines

\---

## 更新：Datadog 的新 security products

自撰文以来，Datadog 一直在大力投资新的 security products。下面简要介绍它们是什么，以及它们做什么。

可以这样理解这些 products：它们为这个 product 已经在 collecting 的 data 添加一个 **security view**。例如，Datadog 知道你的 servers 上 running 的 commands，以及它们正在做什么，因为你为了 performance monitoring 而 installed 了它：他们很容易就能用另一种方式 organize 这些 data（不同的 charts、不同的 alerts 等），使其帮助处理 _security_ 方面的事情，而不是 performance 方面的事情。

### 1) Cloud security management（云安全管理）

Datadog CSM 帮助 teams find 其 infrastructure 中的任何 vulnerabilities：hacker 可能 get into 的 unsecured [endpoints](https://technically.dev/universe/endpoint)、在 machine 上 run 的可能来自 hacker 的 errant commands，等等。你首先得到的是一个 dashboard，它 shows 你的 infrastructure 各个部分的 status，以及它们彼此之间如何 relates to each other：

![cloud security management](<media/4c8744ddd3680e7b68bc913ce0efda6426f0c474-1456x819.jpg>)

对于 infrastructure 的每个部分（一个 server、一个 [database](https://technically.dev/universe/database) 等），你都能得到一个 view，看到其中有哪些 commands 正在 running、status 如何等。如果某个 suspicious command 被 run（例如，在 server 上 changing permissions），Datadog 就会 notify 你。它还提供了 managing **incidents** 的 facility——也就是真正发生 breach，或者 infrastructure goes down 的时候。

### 2) Application security management（应用安全管理）

这个 product 与上面的类似，但针对的是你的 _application_，而不是你的 _infrastructure_。基本思路是，当有人试图 attack 你的 application 时，Datadog 会 detect，并 notify 你正在发生什么以及发生在哪里。

![application security management](<media/99e5e074d278c6cb15897a496e5c32d20de662e5-1456x910.jpg>)

### 3) Cloud SIEM（云 SIEM）

这个挺有意思，因为 Datadog 正在进入一个已有一些大玩家（比如 Splunk）的领域。SIEM（Security Information and Event Management）是一种久经考验的 practice：从你的 infrastructure 中 ingesting 海量、其中大部分没什么用的 logs，然后看看它们里面到底他妈的出了什么事。

每当 server 上，或者更 enterprise-focused 的 SaaS product 中发生_任何事情_，都会 generated 一个 **log**。这个 log 就是一堆 text——再加上一个 timestamp——describing 发生了什么。User 已 logged in。Server 已 restarted。Configuration 已 changed。你懂的。总之，这些东西数量太多——而且大多数都是 innocuous——以至于 manually 逐一查看，尤其对于大公司来说，几乎是不可能的。SIEM products 帮助 teams ingest、transform 和 analyze 这些 big data，看看究竟发生了什么：

![cloud siem](<media/3b81980b1952b9e514034a5a7cbe7ba3ff110c70-1456x734.jpg>)

我没本事判断这是不是一个_好_的 SIEM product，但他们似乎正在将其 positioning 为 Splunk 这类 products 的一种 cost effective、更 simpler 的 alternative。