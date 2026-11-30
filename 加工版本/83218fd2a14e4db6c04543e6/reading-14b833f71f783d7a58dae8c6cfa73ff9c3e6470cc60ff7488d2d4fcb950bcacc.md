# Vibe Coder 的 Observability 指南

如何在你的 users 之前发现你的 app 已经出了故障。

_你们当中很多人可能正在用 AI building apps，而我们也想尽一份力，确保这些 apps 在接触到真正的 users 后能够茁壮成长。_

_这个共 6 篇的系列，**面向 Vibe Coders 的 Software Engineering**，讲述了 Art Vandelay 如西西弗斯般艰辛的历程：ship 一个 app，来管理 Vandelay Industries 的薯片进出口业务。_

_感谢我们在 [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 的朋友赞助这个系列，他们帮助你安心地 deploy 那些 vibe coded apps。_

有句老话说，无法衡量的东西，就无法改进。我要补充的是，如果你蒙着眼睛，就很难打开汽车引擎盖，弄清楚哪里出了问题。而且，如果没有发动机故障灯，你甚至很难知道自己该打开引擎盖检查了。

你的 app 也是如此——如果你对正在发生的事情没有 visibility，就会遇上一大堆问题；如果出了问题时你没有被 pinged，那么等你的 app goes down 时，你就会从 users 那里听说。Observability 会主动点亮你的发动机故障灯，并摘下眼罩，让你看清引擎盖下面的情况。它会在 issues 波及你的 users 之前，告诉你什么时候出了问题，并帮助你 investigate。

## 简而言之

Observability 帮助 teams monitor 什么时候出了问题，并 profile 情况如何随时间变化；基本上，就是知道你的 app 内部正在发生什么。本文将介绍：

-   **observability 究竟是什么**，以及你的 app 为告诉你到底发生了什么而 emits 的 logs 和 [metrics](https://technically.dev/universe/metric)。
-   **出了故障时如何使用这些 data**，从弄清楚问题在哪里，到让 app 恢复 online。
-   **如何在你的 users 之前发现问题**，借助 monitoring、alerting，以及当你想玩点高级花样时的 automated action。

让我们深入看看吧，敏锐的观察者们。

## 此前，在 Vandelay Industries

回顾一下，Art Vandelay 正在 vibe coding 那个运营 Vandelay Industries 薯片进出口帝国的 app，或者用我们在《教父》里熟悉的说法，家族生意。还有，永远别问我的生意。

![Jason Alexander, who played George Costanza, in a navy New York Yankees x Kith varsity jacket, sitting on a stool holding a paper coffee cup.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/4c9836a4f6a06d13356c59f49f1edaf3d0faf920-400x500.png>)

在这个系列中，到目前为止，我们已经逐一解释了 Art 如何得到一个 working app：

1.  在[第 1 篇](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)中，我们把它 split 成一个 [frontend](https://technically.dev/universe/frontend) 和一个 [backend](https://technically.dev/universe/backend)。
2.  [第 2 篇](https://technically.dev/posts/databases-for-vibe-coders)给了它一个 store data 的地方：Railway 上的一个 Postgres [database](https://technically.dev/universe/database)。
3.  [第 3 篇](https://technically.dev/posts/security-for-vibe-coders)通过添加 auth 锁上了门（这样 Newman 就无法读取出货时间表）。
4.  [第 4 篇](https://technically.dev/posts/deployment-for-vibe-coders)把它放进了 [cloud](https://technically.dev/universe/cloud)，并给了它一个真正的 public URL，让 users 确实能够 access 它。
5.  [第 5 篇](https://technically.dev/posts/cloud-scaling-for-vibe-coders)在它或多或少走红之后，对它进行了 scaled it up，以 accommodate 额外的 traffic。

所以，[第 5 篇](https://technically.dev/posts/cloud-scaling-for-vibe-coders)把你的 app 从可怕的“500 [server](https://technically.dev/universe/server) error”边缘救了回来，在这个过程中，我们了解了 scaling：horizontal 是增加你的 app 的 copies，vertical 是使用更强劲的 servers。我们还了解了如何确保你的 app scales up 来 accommodate load，然后再自动 back down，让一切保持 snappy，又不至于花费过多。事情能够自动运转当然很好，但总有一天，你会需要知道内部究竟发生了什么。

因此，在 scaling up/out 之后，Art 得以让他的 app 恢复 online；但现在他害怕了。他或许已经 fixed 了_这个_问题，却完全没有 visibility，无法知道_下一个_问题会是什么，也就是说，正在发生什么：谁在 accessing 它，他的 servers 距离 overloading 还有多近，或者是否有一个庞大的 bot farm 正在 DDOSing 他（好吧，也许这只是疑神疑鬼）。上一次，直到 Elaine 好心通知他自己进不去了，他才知道自己的 site 已经 down 了。

为了 Vandelay Industries 持续取得成功，Art 必须_在他的 users 之前_发现这个进出口 app 的 issues。他得设置一些该死的 _guardrails_。要理解该怎么做，让我们先深入了解一些 observability 的基础知识。

## Observability 入门

如果一个 system 的 maintainer 无需 access 它，就能理解它的 internal state，或者换句话说，仅使用这个 system _emitted_ 的 data 就能做到，那么就称这个 system 是 observable 的。_<strong>打哈欠</strong>_

不过，说真的。一个 system（这里就是 Art 的 app）需要 continuously publish data，告诉他到底发生了什么。这样，出了问题时，他就能检查这些 data，了解哪里出了问题，以及自己可以如何 fixing 它。这就像飞机上的 black box，只不过事关重大得多得多。这些 data 有许多 forms，但最常见的几种是 logs 和 metrics。

### Logs（日志）

Logs 是你的 system 内部**发生过的事情**的 record。`updated user account`、`attempting to connect to database`、`compiled code into binary`。诸如此类。

对于 Art 的 app，一条有用的 log 可能是这样的：

```
ERROR: Failed to create shipment: database connection refused
```

这比 Elaine 打电话说“那个进口的玩意儿用不了了”有用得多得多。现在 Art 知道自己遇到了 database 问题，可以去 troubleshoot 它了。

一条 log 其实可以采用任何 form；它就是一堆 text。有几种不同的 logs 值得了解：

-   **Build logs** 告诉你，当你的 platform 把你的 code 转变成它能够 run 的东西时，发生了什么。如果你 referenced 了一个不存在的 software package，或者你的 build system 在 packaging up 你的 app 时遇到了麻烦，答案很可能就在这里。
-   **Runtime/application logs** 是在你的 app 实际 running 时 emitted 的。你选择在 code 中 log 的任何内容，比如 warnings、errors、database connection failures，以及其他 application events，都会出现在这里。
-   **Request and network logs** 告诉你进出你的 application 以及在其周围流动的 traffic 情况：requests 正在 arriving、status codes 正在被 returned、network connections 正在 failing，等等。

作为 developer，你可以无限地 customize 你想 capture 哪些种类的 logs，以及它们如何 structured。作为 vibe coder……采用你所选 deployment platform 的 defaults，大概就不会有什么问题。

在 Art 选用的 platform Railway 上，logs 会自动被 captured，并在 dashboard 中 surfaced。不仅如此，它们还完全支持 searchable，并且能够按 severity 和 type 进行 filterable 的筛选。

![Railway's Observability log view for a production environment: a table of timestamped log lines from Frontend and Backend services, one expanded to show its service, deployment and replica ids, with a column picker open on the right.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/b2876880b53cdbd85684b690e4a8b61ab9ff158d-2048x1142.png>)

重要的是要知道，logs 为你提供了**可供 investigate 的 specific events**。如果 Art 知道他的 app 在 2:17 PM stopped working，他就可以调出 2:17 左右的 logs，开始寻找可疑之处。比如这样的内容：

```
ERROR creating shipment 1842: database connection timed out
```

这给了 Art 一个着手点；至少让他知道该在干草堆的哪一片寻找那根卡住他的 app 的讨厌的针。

### Metrics（指标）

如果说 logs 大体上是 qualitative 的，那么 metrics 就是它们那个痴迷 quant 的表亲。它们是随时间反复进行的 measurements 的 structured representations。

它们并不告诉你某一件具体的事发生了，而是告诉你，你的 system 的各个 _dimensions_ 在 aggregate 层面表现如何：

-   CPU usage 处于 92%。
-   Memory consumption 在过去一小时内已经 doubled。
-   Network traffic 突然变成平常的 five times。
-   Disk usage 正在 slowly approaching 它的 limit。

这些就是 metrics。一些最有用的 [infrastructure](https://technically.dev/universe/infrastructure) metrics 包括：

-   **CPU usage:** 你的 server 的 processor 正在做多少 work，相对于它有 capacity 完成多少 work。
-   **Memory usage:** 你的 application 正在 consuming 分配给你的 RAM 中的多少。
-   **Disk usage:** 你正在 using 多少 persistent storage。
-   **Network traffic:** 有多少 data 正在 moving into and out of 你的 services。

Railway 会为 services _automatically_ collects 这些 resource metrics，并将它们 exposes 为易读的 graphs。

![Railway's Metrics tab for a service called Docs Frontend over seven days: a CPU chart with occasional small spikes, and a Memory chart climbing repeatedly toward a 4 GB line, dropping at each deploy and climbing again.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/bdb742a93ca6bc29db30d39c2fe0583cc883ff5b-1754x1222.png>)

Metrics 之所以特别有用，是因为你可以随时间查看它们。看到你的 app _此刻_正在 using 700 MB 的 memory，可能说明不了什么。看到它昨天 used 200 MB，今天早上 used 400 MB，现在则是 700 MB，就说明可能出了问题。

**所以，把这点记牢，年轻的 vibesmith：Logs 告诉你发生了什么，一件一件地告诉你。Metrics 告诉你 system 正在发生什么，一次呈现全貌。**

这两者一起使用时最有威力。假设 Art 收到反馈，说 app 在中午前后变得 slow，慢得让人受不了。他的 metrics 显示，CPU usage 在 11:58 飙升至 100%（你可不希望自己的 CPU 处于 100%）。随后，他查看同一时间的 logs，发现有数千个 requests 正在 hammering 那个 shipment-search [endpoint](https://technically.dev/universe/endpoint)。

现在，他能够从“app 很 slow”进一步判断为“这个 endpoint 正在 overwhelming 那个 server”，而且 shipment search 出了问题。

朋友们，这就是 observability。

## 使用 Observability Data

那么，一旦我们的 app 是 observable 的，我们该做什么？人们真正会用到 observability data 的时候有两种：incident 发生期间，以及为了 prevent 一次 incident。后一种做得越多，前一种就越少需要做。Art 选用的 platform Railway 自带多种 observability features，我们接下来会陆续介绍。

![A Railway Observability dashboard for a project: usage cost tiles (current usage $359.16, estimated $425.54), Frontend CPU and Database CPU charts, a live All Logs panel, and Database Memory and Service Memory charts over the last day.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/79c9186e2af705e4b599ab1f78608317e9e07f39-2048x1196.png>)

### 面向初学者的 incident management 指南

当你的 app 出了严重的问题——人们看到错误的 data，users 无法 check out，app 彻底 goes down，或者任何事情 prevents 某个 user 使用你的 app 中相当大的一部分或 critical portion——恭喜，你碰上了一次 incident。说真的，这是必经的成人礼，你应该花点时间祝贺自己。然后，你该打开一罐含咖啡因的饮料，打起十二分精神，因为你的 uptime 岌岌可危。

incident 期间的首要任务，是弄清楚**问题究竟发生在哪里**。遗憾的是，“app 已经 down 了”并不是特别有用的 diagnosis。也许 app 的最新 version 根本没有 built successfully。也许它完成了 built 和 deployed，却一 starts 就 crashes。也可能 app 完全 healthy，却无法 connect 到 Postgres，或者某个特定 endpoint 正在 throwing errors，又或者一切在技术上都 works，却需要 45 seconds 才能 load。可能的罪魁祸首有一大堆，所以我们刚才谈到的那些 observability data，其意义就在于缩小排查范围。

一个不错的起点是**最近发生变化的东西**。如果 Art 在 2:03 deployed 了 app 的一个新 version，而 Vandelay Industries 在 2:04 就停止运转，这可不是什么需要 Sherlock 出马的谜案；新 version 里有东西坏了。Railway 会保存你的 deployments 的 history，因此 Art 很快就能看出时间是否对得上，并在必要时 rollback（revert 到先前的 version）。

![Railway's Deployments tab for vandelay-industries-import-manager, showing its public railway.app URL and an active deployment, 'Updating node version', pushed via GitHub two minutes ago and marked Deployment successful.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/60bbf0fc024231591c3aae01e4f19d0d9d1a00a3-1636x584.png>)

如果 deployment 本身 failed，接下来就该查看 **build logs**。Applications 必须从 source code 转变为真正能够 run 的东西，而 build logs 会 record 这个 process。也许某个 dependency 无法 install，某些 code 无法 [compile](https://technically.dev/universe/compile)，或者 AI hallucinated 了一个 `potato-chip-sdk` package，那股自信劲儿，通常只有面对那些——你懂的——确实存在的 packages 时才该有。如果 app 根本没有完成 building，那么 investigating 它 started 之后做了什么就没有意义，因为它根本就没 started。

![A failed Railway deployment: Initialization passed, Build image failed after 12 seconds with 'Failed to build an image. Please check the build logs for more details.', and the Deploy and Post-deploy steps marked Not started.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/cb95f52edfe94254a645d6a4980232434fa84e44-1614x644.png>)

如果 build 成功了，我们就接着查看 running application 的 logs。在这里，Art 会看到 app 正在 starting、connecting 到 database、handling requests，以及最关键的：其中任何一件事出问题时，它正在 throwing logs。像 `database connection timed out` 这样的 error，比起“Elaine 说它坏了”，能让我们清楚得多地了解正在发生什么。

Railway 允许你 search 和 filter logs，因此，不必逐行阅读 app 曾经 emitted 的所有内容，而应从 incident 开始的时间附近入手，寻找明显的可疑线索：errors、failed connections、timeouts，或者 users 遇到问题的 app 部分所发出的 messages。

![Railway's Observability log view again: timestamped log lines from Frontend and Backend services, searchable with a filter bar along the top.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/b2876880b53cdbd85684b690e4a8b61ab9ff158d-2048x1142.png>)

直接查看从 internet hitting app 的 requests 也可能有用。每次你的 browser 向 backend 请求某样东西时，该 request 都会通过一个 [HTTP](https://technically.dev/universe/http) status code 得到 resolved，而这些 codes 能以极其简洁的方式说明情况如何。

-   `200` 大体上意味着一切正常。
-   一个 `400`\-something response 通常意味着 request、[authentication](https://technically.dev/universe/authentication)、permissions，或者 [client](https://technically.dev/universe/client) side 的其他东西出了问题。
-   一个 `500`\-something response 意味着 server 把什么东西搞砸了。

如果 Art 看到 `/shipments` 正欢快地 returning `200`s，而 `/exports` 突然开始 returning `500`s，我们现在就知道，整个 application 根本没有 down；是 exporting 的某个环节坏了。

![Railway's HTTP Logs tab: a table of requests with method, path, status and response time, mostly 200s and 302s, ending in a POST that returned 502. It is expanded to show the details, including 'failed to forward request to upstream: connection closed unexpectedly'.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/c156c3ba1f8bd30e0a98281fe46cd509c47e9c6d-1077x722.png>)

对 Art 来说，不幸的是，想找到一条漂亮的 error message，准确告诉你发生了什么，这种高尚追求常常落空。这时 metrics 就能派上用场了。logs 告诉我们 individual events，而 metrics 则让我们拉远视角，查看 system 的 overall health。

如果 users 在 2:17 开始抱怨，而 CPU 在 2:16 达到 100%，我们就有了线索。如果 memory consumption 在六小时内一直缓慢 climbing，随后 app crashes，那看起来就很可疑，像是有什么东西正在“leaking” memory。如果 network traffic 突然直线上升，Art 可能又经历了一次我们在 [Part 5](https://technically.dev/posts/cloud-scaling-for-vibe-coders) 中处理过的那种爆红时刻。

这里的诀窍，与其说是判断某个特定 number 是否“糟糕”，不如说是寻找在 app 开始表现异常的同时发生了变化的东西。

![A Railway memory usage chart for a service called Memory Hog, climbing in steps from about 1 GB to over 4 GB in two minutes without ever coming back down.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/b8d4b160bcc18df5a61c9981196d571a78f57787-1382x990.png>)

![Railway's Metrics tab for a service called cpu-killer: CPU sits near zero until about 8:14 AM, then jumps to roughly 1 vCPU and stays pinned there, with brief drops to zero.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/cb685269e06d12b2935affed388b88586be8c39b-1594x998.png>)

一旦你大致弄清楚什么坏了，眼下的目标不一定是把它为什么坏了的每个细节都理解透彻。眼下的目标是让那些薯片继续流动（呃……importing / exporting）。所以，如果 app 在一次新的 deployment 后立即挂掉，就直接将它 roll it back 到上一个能够 working 的版本。如果 app 只是被 traffic 淹没，那就对它 scale it up，给自己争取一些喘息空间，再去弄清 root cause。

对一次 incident 进行 **mitigating** 和 **fixing**，二者有一个重要区别：mitigation 是止血，让 app 重新 working；而 fixing 则意味着理解 underlying cause，并确保同样的事情下次不会再把你击倒。这就引出了你会关心 observability 的另一个时候：

### 如何 prevent 一个 incident

1980 年，每百万美国人中约有 29 人死于火灾。到了 2024 年，这个数字已接近 12。想必在这几十年间，Firefighters 在 fighting fires 方面有所进步，但这一 reduction 中大得多的一部分，要归功于 fire detection 和 prevention 的改进。Building codes、smoke detectors、sprinklers，以及少干些拿引火柴盖房子、再用蜡烛照明的事。换句话说，一分预防胜过十分治疗。

同样的原则也适用于让 application 保持 running。每次 incident 之后，等到一切都恢复 online，咖啡因引起的手抖也平息下来，你都应该问两个问题：**我怎样才能更早知道这件事，又怎样才能 prevent 它，让它根本不发生？**

第一个问题把我们带到 alerting。第二个问题把我们带到 automated action。这就是聪明绝顶、真正的 engineer 在 operating software 时的做法：逐渐把 app 曾经让你措手不及的各种情况找出来，为它们设置 guardrails，让它们不再成为意外。

#### **Alerting（告警）**

到目前为止，我们所有的 observability 都需要 Art 主动去查找。Elaine 告诉他 app 已经 down，Art 打开 Railway，Art 查看自己的 metrics，Art 发现自己的 app 在过去半小时里一直以 100% CPU 拼命挣扎。这比完全没有 observability 要好，但它仍然离不开 Elaine。

我们真正想要的是让 _system_ 注意到有异常情况正在发生，并且 **proactively** 告诉 Art。我们想让技术抢走 Elaine 的工作。这就是 **alert**：某个 condition，大致是在说：“这个 number 已经糟糕到可能该让人知道的程度了。”

Railway 让你在它的 Observability dashboard 中 monitor CPU、memory、disk usage 和 network egress 这些 resources。Art 不必定期打开 Railway，确认一切看起来是否正常，而是可以提前决定什么算“不正常”，并为此 set up monitors 和 alerts。比如，Vandelay app 平时 uses 的是其 available memory 的 20-40%，于是 Art creates 一个 monitor，在它超过 80% 时起作用。这样，如果 memory 在凌晨 3:00 开始向 limit 攀升，Art 就会收到 notification（email、Slack，什么都行），不必等某个身处更合适时区、干劲十足的出口商先发现问题。

![Railway's Add monitor dialog over a metrics dashboard, set to trigger an alert when CPU is above 10 vCPU, with a note that you'll get an email when the monitor is triggered.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/af61fe62a6d0d318401f488c0b43a87e838087f8-1920x1080.png>)

具体选择什么 threshold，取决于 application，而你不会希望每次小小的 spike 都触发 alert。有人 requested 一份特别详尽的薯片 report，导致 CPU 在五秒内 hitting 80%，只要不是两个 users 同时这么做，大概就没什么问题；但如果 CPU 一直处于 95%，同时 response times 连续二十分钟恶化，那大概就值得 investigating。目标是找到这样的 conditions：既能在出问题时给你有用的 warning，又不至于让 Art 的 inbox 变成一股他大多会忽略的 messages 洪流。

还有一些 events，它们的 threshold 更简单。比如，如果某次 [production](https://technically.dev/universe/production) deployment fails，非要等它 _特别彻底地_ fail 之后才告诉别人，并没有多大价值。Railway 可以通过 webhook 将 project events send 到任何 system，这意味着 deployment failures 和其他 events 最终都能进入你的 team 真正在意的那个 system，无论那是 Slack、Discord，还是更复杂的东西。

![Railway's New Webhook form: a webhook URL field, a note that payloads are formatted automatically for Discord and Slack, and event types to choose from, including Monitor Triggered and Deployment Crashed, Oom Killed and Failed.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/0db63fbff93a02f1f4ce5fab7051b6af3fce82a1-1258x1290.png>)

这里的关键是，Art 如今已经颠倒了自己与 observability data 之间的关系。他不再需要不停地问 system 一切是否正常。出现异常时，system 会告诉他。

#### **Automated action（自动采取行动）**

不过，比收到一条说你的 application 即将垮掉的 message 更好的结果是：**application 自己对此采取行动。**

我们已经在 [Part 5](https://technically.dev/posts/cloud-scaling-for-vibe-coders) 中通过 scaling 见过这种做法的一种形式。Railway 会对 services 进行 vertically autoscales，也就是说，app 可以按需 consume 更多 CPU 和 memory，直到该 service 的 available limits。不必由某个人收到“CPU 很 high”的 alert，再立刻冲过去 provision 一个更强劲的 server，platform 自身就有一定余地来 absorb 增加的 load。

![The Scale settings for vandelay-industries-import-manager on Railway: one replica in US West (California), with replica limits of 24 vCPU and 24 GB of memory, both at the plan limit.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/0e021382ca05b04742cc416a7cfd70728a0cc3ee-1642x1232.png>)

Crashes 是另一个例子。By default，Railway 可以在 service 出现 exits unexpectedly 的情况时 restart 它。如果某位薯片大亨碰巧 hit 了某个离奇的 edge case，导致 backend 在 4:12 AM crashes，第一步应对未必需要 Art 在 4:13 打开 laptop，手动点击 Restart。platform 自己就能让 service 恢复运行。这不意味着 Art 应该忽略 crash，但有时候，老掉牙的关掉再打开这一招确实管用，即使是在 cloud scale 下。

![The settings for a Postgres service on Railway, with the restart policy set to On Failure, restarting the container if it exits with a non-zero code, up to 10 times.](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/83218fd2a14e4db6c04543e6/media/863a75ecb2eb473782291b5e0e637bd61f00e294-1642x898.png>)

由于上面讨论的 webhook system 可以将任意数量的 generic events send 到任何 URL，你可以通过 hosting 自己的 webhook handler，将 automated action 的想法发挥到你想要的程度。当某些 events 被 received 时，就采取某些 actions - 比如，如果 RAM 变得过高，就 increasing application copies 的 number；如果某个 service 在 job 进行到一半时 fails，就 re-running 一个 pipeline；或者，如果某次 deployment 彻底 fails，就 pinging 你的手机。

基本规则是，对已经充分理解的 failure modes 的 responses 进行 automate。如果你知道 traffic spikes 是正常的，而恰当的 response 是增加 capacity，那么 automated scaling 就是不错的候选方案。如果某个 process 偶尔 crashes，而且可以安全地 restart，那就对它进行 restart automatically。如果出现了某种古怪而前所未见的情况，正确的反应是“这什么鬼……”，那大概最好还是找个人来。

这就是 Art 在整个系列中一直 building 的东西的要旨。不是一个永远不会 break 的 app——那是神话——而是一个越来越少有 failures 演变成全面 incidents 的 app。第一次出问题时，Art 接到 Elaine 的电话。第二次，希望他收到的是 alert。最终，对于那些无聊且可预测的情况，app 自己就会 handles 好。

## Art（以及你）接下来会怎样

亲爱的读者，我们一起走过了多么精彩的一段旅程。我们确实见证了 Vandelay 先生从无名小卒变成英雄。从 architect 到 importer / exporter，也从一个不入流的 vibe coded app，到在 cloud 中 running 的 bulletproof software。

如果你正在 vibe coding apps——而现在确实是做这件事再好不过的时候——我们希望这个系列已经为你提供了有用的 introduction，介绍了 real software engineering 中那些值得了解的内容，帮助你强大的小 app 取得成功。

如果你从这部神圣的巨著中只记住六个要点，那就记住这些：

**你的 app 很可能是两个 apps。** frontend 是你的 users 直接操作的部分；backend 则是实际工作发生的地方。让这些 concerns 保持 separate，会让后续的一切少遭许多罪。

**如果 data 很重要，就把它放进 database。** Variables、JSON files，以及 AI 想出的其他小藏身处，原本都没什么问题，直到 process restarts，Vandelay Industries 丢失了整个 shipping ledger。使用 Postgres。

**不要 trust 这个 user。即使这个 user 就是你自己。** Authentication proves 某个人是谁；authorization decides 他们被允许接触什么。两者都很重要，除非你愿意给予 Newman admin access，然后看看这个下午会闹出什么事。

**你的 laptop 不是 production environment。** 总有一天，app 需要离开 localhost，获得一个真正的 URL，并安顿在一个能够 consistently deploy 它、让它保持 running，而且总体上像 cloud server 而不是 MacBook 那样运作的地方。

**成功也可能 break 你的 app。** 更多 users 意味着更多 CPU、更多 memory、更多 requests，以及最终更多 app 的 copies。在你的第一次爆红变成第一次 outage 之前，先了解 scaling up 与 scaling out 之间的 difference。

**当 app breaks 时，它应该主动揭发自己。** Logs 告诉你发生了什么，metrics 告诉你 system 看起来病得多重，alerts 告诉你什么时候该关注，而 automation 会在 Elaine 不得不打来电话之前处理好那些无聊的事情。

祝你一切顺利！