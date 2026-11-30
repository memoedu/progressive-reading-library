# Vibe Coder 的 Cloud + Scaling 指南

如何在你的 app 爆红时撑住。

_你们当中很多人可能正在用 AI building apps，而我们也想尽一份力，确保这些 apps 在接触到真正的 users 时能够茁壮成长。_

_这个共 6 篇的系列，**面向 Vibe Coders 的 Software Engineering**，讲述了 Art Vandelay 为 ship 一个 app 来 manage Vandelay Industries 的薯片进出口业务而踏上的西西弗斯式旅程。_

_感谢 [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 的朋友们赞助这个系列，他们帮助你安心地 deploy 那些 vibe coded apps。_

_你可以在 [railway.com/new](https://railway.com/new?utm_medium=sponsor&utm_campaign=technically) 为你的 vibe coded app spin up 它可能需要的任何东西。_

_如果你之前错过了，不妨看看：_

-   [_第 1 篇（关于 frontends + backends）_](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)
-   [_第 2 篇（关于 databases + storage）_](https://technically.dev/posts/databases-for-vibe-coders)
-   [_第 3 篇（关于 auth + security）_](https://technically.dev/posts/security-for-vibe-coders)
-   [_第 4 篇（关于 deployment）_](https://technically.dev/posts/deployment-for-vibe-coders)

## 简要概览（TL;DR）

[第 4 篇](https://technically.dev/posts/deployment-for-vibe-coders)让你的 vibe coded app deployed 到了 [cloud](https://technically.dev/universe/cloud)，也就是一台不是你的 laptop 的 computer。这让你之外的 users 也能真正 access 它，除非你想把自己的 computer 向 public internet traffic 开放——相信我，你绝对不会想这样做。这一篇要讲的是，你分到的那一小块 cloud 里究竟发生着什么，以及当你的 app 大受欢迎、那一小块已不够用时会发生什么：

-   supporting 大量 users 同时 using 你的 app 的 **mechanics**，以及哪些地方容易 break
-   **Scaling limits**，以及达到这些 limits 时会发生什么
-   **如何 scale 你的 app**，以及 vertical 与 horizontal scaling 的区别
-   **借助 Railway 进行 Scaling**，即使在 heavy load 下，也能轻松让你的 app 保持 alive 和 snappy。

## 前情回顾：Vandelay Industries

回顾一下，Art Vandelay 正在 vibe coding 那个 runs Vandelay Industries 薯片进出口帝国的 app，或者用我们在《教父》中熟悉的说法，就是家族生意。

![A mocked-up TIME magazine cover, Person of the Year: The Architect, with George Costanza's portrait over a foggy city skyline.](<media/cc0f3f9725a30757064d55d712a1d3dfedf64904-1532x2048.png>)

到目前为止，这个系列已经解释了 Art 如何获得一个 working app 的每个环节：

1.  在[第 1 篇](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)中，我们把它 split 成了一个 [frontend](https://technically.dev/universe/frontend) 和一个 [backend](https://technically.dev/universe/backend)。
2.  [第 2 篇](https://technically.dev/posts/databases-for-vibe-coders)给了它一个 store data 的地方：Railway 上的一个 Postgres [database](https://technically.dev/universe/database)。
3.  [第 3 篇](https://technically.dev/posts/security-for-vibe-coders)通过 adding auth 锁好了门，让 Newman 无法查看出货时间表。
4.  [第 4 篇](https://technically.dev/posts/deployment-for-vibe-coders)把它放到了 cloud 中，并给了它一个真正的 public URL。

Art 已经不再说“嗯，它在我的 machine 上 works”，这就是成长（字面意义上的）。但危险已在前方浮现。

我们的老板还不知道，Kramerica Industries 在一份颇受欢迎的行业通讯中提到了 Art 的 app，它随即爆红：4000 名薯片经纪人疯狂地 click 这个 link，想来分一杯羹。对 Art 来说是个好消息……真是如此吗？

起初，经纪人们都能顺利进入，但随后 app 开始需要很久才能 load。2 秒，5 秒，10 秒，然后终于：

![George Costanza slumped over a diner counter with his head in his hand, beside the words 502 Bad Gateway.](<media/310dc53f89d30a02b89e52fd65aa40dbb2638235-1650x928.jpg>)

这个 page 彻底停止了 working。经纪人们失去了耐心，不再尝试……就这样，Art 错失了一生难遇的增长高峰。

每周都有快速增长的 apps 上演同样的故事（好吧，大体相同）：意料之外的增长高峰 overloads 你的 app，使它宕掉，而你也失去了机会。从 mechanics 的角度来看，当你租用的那一小块 cloud 对于涌向你的 app 的 traffic 来说太小时，就会发生这种情况。没有任何东西遭到 hacked，code 也没有 broken，我们只是达到了 cloud 的 limits。

这种事怎么会发生在我们身上？我们怎样才能避免这种情况，确保为 demand spikes 做好准备？还有，cloud 到底是怎么回事？

## cloud 中的 Scaling limits

我们之前在 Technically 讲过 [cloud](https://technically.dev/posts/whats-cloud) 是什么，最近一次是在[第 4 篇](https://technically.dev/posts/deployment-for-vibe-coders)。当你使用 cloud 时，你是在租用 data center 中一台巨型 [server](https://technically.dev/universe/server) 的一部分。在大多数情况下，你会与许多、可能有数百个像你这样 的 apps 一起 _share_ 这台巨型 server。

租用的方式有很多种，就像租公寓一样。我们使用的 provider Railway（慷慨赞助了这个系列），就相当于其中带家具的公寓。它配套齐全，与 Github integrated，会为 external access creates 一个 public domain，还自带 observability。

但无论你选择用小块、房间，还是其他比喻，它们都有不同的 sizes，而选对 size 很重要。那一小块太小，你的 servers 就无法 handle traffic；太大，你就得为用不到的 capacity 付钱。这个问题如此普遍，以至于 [infrastructure](https://technically.dev/universe/infrastructure) 社区居然把它变成了一个动词：“right-sizing”。

在纽约市，为公寓选个合适的大小还算容易（负担得起就加第 2 间卧室）。在 cloud 中，就没那么容易了。

当 Art 把自己的 app 放到 Railway 的 hobby tier 上时，他订下的是一小块 cloud，也就是一定固定数量的 CPU（compute power）、memory 和 bandwidth（moving data around）——他肯定没读说明就飞快地一路点了过去。Railway 根据实际使用量按分钟计费，但这个 plan 仍有上限，也就是它会为 app allocate 的 computational resources 的 maximum amount。当所有那些经纪人尝试同时 log in 时，allocated servers 的 capacity 就被用尽了，没有剩余的 compute 可供分配，performance 随之 tanked。想住进这间公寓的人太多了。

![A Railway memory usage chart over three minutes, a single series called Memory Hog climbing in steps from about 1.7 GB to over 4 GB and staying there.](<media/b8d4b160bcc18df5a61c9981196d571a78f57787-1382x990.png>)

![A Railway response time chart over half an hour, with the p99 line pinned at roughly 20 seconds across the whole window while the p50 line spikes to meet it again and again.](<media/6af7348dff16a7001444bc2ba766e882341095f5-1570x606.png>)

一次 demand spike 导致我们达到 capacity constraints，并不意味着 Art 选错了 plan；刚开始时，他并没有预料到会有这么多 users。这_确实_意味着，他需要做些改变，而且得快。

那么，当我们的 application traffic overflows 我们的 servers 时，该怎么办？

**我们要 scale 它。**

## 对 Vandelay Industries 进行 Scaling

Scaling 是一个含义宽泛的 term，但我们所说的 scaling，是指 upping 一个 application 可用的 resources，以 handle 更多或更 complex 的 work。scale 有许多 ways，其中有些比另一些更好。

Scaling 可以沿两个“方向”发生：

-   Vertical Scaling（纵向扩展）
-   Horizontal Scaling（横向扩展）

通过 upping 你的 workloads 可用的 resources，你就能 **vertically** scale infrastructure——换句话说，就是 beefing up 你现有 server 的 size 和 power。你可以把这理解为只是搬进一套更大的公寓。

另一方面，**Horizontal** scaling 是指通过 adding 你的 workloads 的更多 _instances_ 来 scale infrastructure。你可以把这理解为保留现有的公寓，同时在走廊对面再租一套，用作办公室和/或窝在里面刷 Netflix 排解抑郁的小天地。这些公寓的面积不变，但数量增加了。

这两种 methods 都各有适用的时候和场合，客观来说，哪一种都不比另一种更好。你的 server 只能 size up 到一定程度，再往上就会太大、太贵——这里可没有 7 间卧室的公寓。而拥有多套不同的公寓，又会带来它们之间的 coordination problems。

![A two-panel diagram. Vertical scaling: one server cylinder growing through 8, 16, 32 and 64 vCPU. Horizontal scaling: one cylinder of fixed size becoming two, then five.](<media/7727c00f8b6c38d1130dbd3c648e852270b57222-960x540.png>)

对于 Art 的 use case——一个带有 database 的普通 web application——此时对一个更大的 server 进行 vertical scaling 才是正确的做法。如果 Art 进行了 vertically scale，他的问题就会消失，但又会出现一个新问题：cost。要知道，更 powerful 的 servers 要花更多的钱。

以前，在 cloud 出现之前，这是你唯一的选择。你需要购买并 run 能够 accommodate 你的 peak demand 的 infrastructure——它必须足够 big，能够 support 你可能遇到的 most demanding 时刻，即便对于你平时的日常 activity 来说，它已经严重 _overpowered_。

但现代 cloud 引入了 **elastic scaling** 这一 idea——一种 computational real estate，可以 automatically _grow_ 以 meet demand，并在派对结束后 _shrink_ 回去。没有 elastic scaling，就好比为了办一场超嗨的家庭派对而买下一座豪宅，然后在余下的按揭期里一直花钱让它空着。Art 倒不至于穷困潦倒，但 Art 也没钱买豪宅。

![A day of traffic plotted against a flat dashed line labelled fixed server capacity, with the whole gap between the workload curve and the line shaded as deadweight loss.](<media/1a08c648a4a84323bd5131a8162cb2bb80c6fea0-1472x662.png>)

Art 很幸运，因为他选择的 platform Railway 会对他的 app 的 memory 和 CPU 进行 automatically vertically scales，然后只按他实际 uses 的部分向他 bills。如果 Art 的 app 变得更 complex，需要 horizontal scaling，Railway 也允许他在多个 regions 中 create 多个 replicas，让更多地方的更多 concurrent users 能够 sign up 和下单。

Art 的问题在于，他达到了 hobby tier 的 ceiling。这听起来可能只是个小细节，却是 vibe coders 在自己的 apps 上常犯的错误。你得留意 plans 和 billing！

## 借助 Railway 进行 Scaling

Railway 的 hobby tier 为每个 service 提供最多 48 vCPU 和 1GB RAM，这就是我们的 vertical ceiling；同时将他的 services 数量限制为 50，包括 replicas，这就是我们的 horizontal ceiling（呃……墙壁？）。

为了便于这次讨论，我们假设这两个 ceilings 都需要解决 👍

-   Registering 新的 import/exporters 是 _computationally intensive_ 的，因为它会 kicks off 一个 recommendation [machine learning](https://technically.dev/universe/machine-learning) algorithm 来 predict 薯片选择——这要求我们对 machines 进行 vertically scale。
-   此外，大量 concurrent users 正在 bombarding 我们的 application，这要求我们通过遍布全球、越来越多的 service 的 replicas 来 scale out，也就是 horizontally。

通过 upgrading 到 **pro tier**，我们就能 automatically handle 我们的 vertical limit：现在，Railway 无须任何额外 configuration，就会根据 system 上的实际 demands，对我们的 CPU 和 RAM 进行 scale up，最高达到 1000 vCPU 和 1TB RAM，足以 handle 新增的 traffic。

关键的是，热潮过后，它还会把这些东西 scale 回去。我们的 allocation 和 utilization 大致会是这样：

![The same day of traffic, with a green stepped line labelled provisioned capacity tracking the workload up and back down, leaving only a thin band of overhead.](<media/4dc6cb936e9a4a38850e60bb1f9027740eb3391e-1472x662.png>)

因为 Railway 是按 resources 的实际 utilization 来 bills，而不是按 allocated 的部分，所以你只需为实际 workload（蓝线）付费。

如果 Art 想为每个 service 可以 consume 的量 set limits，我们可以在他的 service 的 settings 中轻松做到：

![Railway's Replica Limits panel: CPU set to 8 vCPU and Memory to 8 GB, both sliders at the far right against a plan limit of 8 vCPU and 8 GB, above an Upgrade for higher limits link.](<media/9f6a60c30da593e9e93af2c225e2d232a4d9f5ee-912x446.png>)

horizontal scaling 的 process 没那么 automatic，因为它需要 developer 作出更多判断。我们通过 replicas 进行 horizontally scale；replicas 是我们的 application 的 exact copies，incoming requests 的 work 可以在它们之间 shared。Art 只需 changing 他的 service 旁边的 instances 的 number，就能轻松 create replicas。

![Railway's Regions panel, with one instance in US East (Virginia), two in EU West (Amsterdam), three in Southeast Asia (Singapore) and one more US East instance marked Metal Beta.](<media/30f918f2056a1f7b9166daa352e811a8bee636a5-1370x934.png>)

不过等等，我看到的那些旗帜是什么？

Art 可以在全球不同的 **regions** 中 deploy replicas，而他可能出于两个原因想这么做：response time 和 resiliency。

如果 application 的一个 copy 在更靠近 users 生活和工作的地方 served，Response time 就会 gets quicker。对于 Art 的全球进出口业务来说，这一点至关重要。假如意大利的一位 user 迫切想把 Art 的优质薯片进口到自己的家乡米兰，却不得不等他的 request 一路跑到弗吉尼亚州再回来，这可能要花上一秒多，让人感觉 sluggish，而且很不专业。通过向荷兰 deploying 一个 replica，app 就能保持 snappy 和 responsive。

我们所说的 resiliency，是指 software 承受损害后仍能继续 working 的能力。non-resilient 的 app，是指单个 issue 就能让它彻底 take it down 的 app。如果 Art 的 app 只 deployed 在一个 region，而那个 region 发生了 outage——虽然少见，但确实会发生——他的 users 就会被 locked out。反过来，如果他向多个 regions deploys replicas，那么当一个 region goes down 时，Railway 就会 automatically route requests 到下一个最合适的 region。

## Art（以及你）现在处于什么位置

实际来说，作为 vibe coder，你大概不需要深入研究 colocating servers 和 configuring replicas 的细枝末节。等到你的 app 足够受欢迎，开始遇到这些幸福的烦恼时，希望你已经雇到了一位真正懂 cloud 如何 works 的专家……他们可以替你处理这些事。但了解你有哪些可用选择的 basics，以及如何理解你所选 vibe coding platform 的 billing plans，将有助于避免一次 demand spike 让你白白错失机会。

那么，我们现在进展到哪儿了？app 如今位于一个 Art 永远不会去的 data center 中，运行在他按秒租用的 machines 上，所在的 regions 靠近他珍视的 users。当行业通讯、海外土豆短缺或爆火的土豆表情包为他的 site 带来 traffic 时，他可以把这块切片变大，或者增加更多切片，让他的 app 持续 alive，让生意不断运转。

但他怎么知道该在_什么时候_ scale 呢？这一次，Art 是因为 Kramer 给他打了电话，才知道 app 很 slow。他对自己的 app 进行了 _reactively_ scaled up，但那时 app 已经 crashed，热切的 importer/exporters 也已经决定去别处做生意了。他就像靠听尖叫声来确保安全驾驶飞机。

对于 Vandelay industries，以及任何认真看待自己 app 能否成功的 vibe coder 来说，这都是不可接受的。

要从 reactive scaling 走向 proactive scaling，从救火走向防火，我们需要揭开一个全新的麻烦盒子：_observability_。也就是那些在为时已晚之前，让你看见 black box _inside_ 的 data、dashboards 和 alerts。

这就是第 6 部分的内容。