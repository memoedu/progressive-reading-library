# 什么是 microservices？

团队如何将自己的 apps 进行 separate，使之成为 independent、interacting services。

Elon Musk 最近对 Twitter 的 [backend](https://technically.dev/universe/backend) 问题发表了一番评论，（又一次）让 Twitter 上的 engineering 圈炸开了锅：

[在 X 上查看原帖](https://x.com/i/web/status/1592177471654604800)

那么，microservice 到底_是_什么？

## 简而言之

[Microservices](https://technically.dev/universe/microservices)（抛开那些炒作不谈）是一种 building application 的方式：将其建成一系列 **small, interacting services**，而不是一大捆 code。

-   所有 applications 都由一组 **interacting services** 组成：[databases](https://technically.dev/universe/database)、[API](https://technically.dev/universe/api) endpoints、[frontend](https://technically.dev/universe/frontend) 等。
-   通常，这些 services 都在同一套 infrastructure 上、同一个 codebase 中 **run together**
-   在 microservices based architecture 中，services 被 **separated** 成更小的 units，这些 units 会 run independently
-   Microservices 能帮助你更有效地 **scale** 并 **avoid downtime**，但也会带来高昂的 **complexity costs**

相当一部分较大的 tech companies（比如 Google、Pinterest、Uber 等）已经将自己的 apps 建成一系列 microservices，而它也正在成为较小团队越来越青睐的 design pattern。坐稳了，我们又要开始玩梗了。

## 什么是 service？

在讨论“micro”或其他描述 services 的形容词之前，我们需要先 define “service”究竟是什么；至少对我来说，我以前很少听到 engineers 使用这个 term。

**service** 指 application 中任何 functions independently 的部分。Services _通常_指 backend 上的东西，但也可以指 frontends。假设你在手机上打开 **Uber**，叫了一辆车。幕后正在发生许多事情：

-   Finding 离你 closest 的 drivers
-   Ensuring 那些 drivers 处于 vacant 状态，或正在 finishing up a trip
-   将你与 optimal driver 进行 Matching
-   Deciding 向你 show 什么 price
-   Deciding 向 driver show 什么 price
-   为 driver 进行 Creating，生成一条 ideal route，让其 navigate 到你所在的位置
-   ...

这些都可以称为 services。当然，这只是为了举例说明——我敢肯定我们遗漏了很多，Uber 的 backend 实在是太 complex 了。

一种 **heuristic**——往往正确，但并不完全成立——是从 API [endpoints](https://technically.dev/universe/endpoint) 的角度理解 services。上面描述的每项任务都可能有自己的 endpoint：

![microservice endpoints](<media/78f138ef24d0f8ae41d8b38a304ae3bf83a77326-1326x476.jpg>)

实际情况下，其中一些可能_不会_各自成为 endpoints；另一些虽然会各自成为 endpoints，但主要是在 call 其他 endpoints。price endpoint 背后可能是某个庞大的 [machine learning](https://technically.dev/universe/machine-learning) model，而 match endpoint 可能只是一个 simple algorithm 或几条 if statements。closest drivers endpoint 可能只是在从 database 中 reading basic data。我们无从确切知晓，而这也不重要；真正重要的是，这里的每一个“东西”都是一个独立的 service，并且在 backend 中有自己的 role。

#### �� 易混淆提醒

并不是只有 API endpoints 及其背后的 logic 才能被视为 services。你的 application 的 frontend（HTML、CSS、JavaScript）同样可以 run independently，甚至可能被 broken down 成[它自己的一组 microservices](https://micro-frontends.org/)。如今的 databases 也经常会为了 high availability 而在 multiple servers 上 replicated。

那么，实际中这些东西究竟是如何 built 的？

## 当心 monolith

过去占据主导地位的 building applications 的方式——也就是构建这些 interacting services 的集合的方式——被称为 **monolith**。这个听起来颇为吓人的名字，其实只是指把所有 services、database、frontend 等放在一大组 code files 中，并将它们 [deployed](https://technically.dev/universe/deploy) 在同一套 [infrastructure](https://technically.dev/universe/infrastructure) 上。

![monolith developers](<media/cdd6d64d08ca25937d79d9bd5112e16687fa2cfa-612x407.png>)

为了看看实际情况，让我们回到 Uber 的例子。如果 Uber 当初将其 systems 以 monolithically 的方式 architected，那么所有这些 API endpoints 都会在同一个 [server](https://technically.dev/universe/server) 上各司其职，或者被 replicated equally 到 identical sets of servers 上。因此，即使 endpoints 本身做着不同的事情，打个比方，它们也都**紧挨着彼此**。它们甚至可能与 database(s) 和 frontend 位于同一个 server 上。

Monolithic development 很容易，也很合乎情理。你不必过多考虑 code 放在哪里，而且对大多数 applications 而言，这不会太大地 impact performance。但随着 Uber 这样的公司不断壮大，需要处理越来越多的 volume（确切地说，就是向那些 endpoints 发出 requests 的人数），它们开始注意到 monolith 理念存在几个问题：

-   **Scale** – 每个 service 的使用情况都不同，有些比其他的更常用。如果它们都位于同一套 infrastructure 上，就不可能只对其中一个进行 scale up，而不对其余所有的都进行 [scaling](https://technically.dev/universe/scaling) up。
-   **Uptime** – 如果一个 service 出了问题，导致你的 server 出现 stalls / brings down，那么其他所有的也都完蛋了。
-   **Specialized Infrastructure** – 对于 machine learning 或 video processing 这样的某些 use cases，GPUs 之类的 specialized infrastructure 至关重要；在 monolithic architecture 中，你无法利用它们。
-   **Developer experience** – 当所有 services 都在同一个 box 上时，developers 即使只想对一个 service 进行 change，也需要 redeploy 和 retest 整个 server / application。此外，所有 services 都需要使用同一种 programming language。

因此，尽管 monoliths 更容易 build，也更容易上手，这些公司还是找到了一种更聪明的方式，将它们所有的 services 一起 build 起来。

## 亲爱的，我把 code 缩小了

在 microservices based architecture 中，services 会被 **separated 成 independently operating pieces**。每个 service 都可以单独 deployed，而不必 depending on 其他任何一个，并且通过某种 API endpoint 进行 communicates。[Martin Fowler 那篇精彩而深入的文章](https://martinfowler.com/articles/microservices.html)中的这幅 diagram 很好地解释了这一点：

![monolith vs microservices](<media/e8b5c527b506121bd40f5d03d8b57000b0d80007-850x520.png>)

并非每个 service 都会 deployed 在自己的 dedicated server 上（不过 Uber 很可能就是这么做的）。它之所以是 microservice，在于它可以 run independently，并通过 API endpoint 与 codebase 的其余部分进行 interfaces，而不是通过 function call 或 importing a library。

#### 🔍 深入了解（Deeper Look）

如果你想了解更深入的 technical definition，弄清什么可能 distinguish 一个 microservice 与一个普通的 service，我强烈建议阅读 [Fowler 的文章](https://martinfowler.com/articles/microservices.html)。简而言之，一个 service 需要是 independently deployable 的，并通过 request/response model 来 communicate。

当你把 application 和 backend build 成一组 interacting microservices 时，你就能 solve 团队使用 monoliths 时遇到的问题：

-   **Scale** – 你可以通过把任何 service 放到一个 bigger server、几个 smaller servers 等之上，对它进行 independently scale。
-   **Uptime** – independently deployed services 在 fail 时不会 take 其他 services down（不过，你仍然需要 fix 它们，并 handle 其他 services 在任何伙伴 failed 时的行为）。
-   **Specialized Infrastructure** – 你可以把一个 ML service deploy 到配备一些 big GPUs 的 server 上。
-   **Developer experience** – 每个 service 都可以用负责它的团队想用的任何 programming language 来 built，并可以被 edited 和 improved independently。

理解 monolithic architecture 与 microservices-based 架构之间的 difference，有一个有用（但承认并不完美）的办法，就是想想**把东西装在不同的集装箱里运输**。想象你是 Amazon，需要把一批东西运过大洋，送到客户手中。你要运送的物品种类相当丰富：

-   火柴
-   羊绒衫
-   大米
-   食品加工机

最简单的办法，就是把所有东西装进一个大集装箱，往船上一放，就算完事了。货量小时，这样或许可行，但效率极低，因为这些货物对包装、运输、速度和照料的要求都大不相同：

-   **火柴**：非常易燃
-   **羊绒衫**：很轻，怕水
-   **大米**：很重，有些容易变质
-   **食品加工机**：很重，怕水，易碎

把这些物品分别装进各自的集装箱，就能用彼此独立的方式包装、照料和运输它们。对 software services 来说，道理也基本相同。

## Microservices 并非万能药，此外还要考虑 ecosystem

虽然上面描述的听起来像是理想的 setup（把你的 services separate 开！），但 microservices architecture 有一个非常、非常大的 cost：**complexity**。Creating 和 maintaining 一个由 interacting services 组成的 network 是件极其麻烦的事，对较小的公司来说，很可能得不偿失。

当你所有的 services 都被 separated 成 independently deployed 的“东西”后，你现在就得应对新的问题：

-   我的 services 如何彼此 authenticate？
-   我的 services 如何知道彼此 exist？
-   不同团队各自负责一个 service 时，我们如何确保对于每个 service 的行为都有 SLAs（agreements）？Documentation 又怎么办？
-   如果某个 service 是用 Go written 的，但你的团队只会 [JavaScript](https://technically.dev/universe/javascript)，会发生什么？

或者换句话说，就是这张梗图：

![microservices meme](<media/f341a6a98c2816b548454179e0a699bc9cd691cb-500x672.png>)

所以总而言之，就像[software 中的每一个 architectural decision](https://read.technically.dev/p/ask-technically-1)一样，这个决定也有明确的 tradeoffs，并不存在对错之分。我曾在 implemented monoliths 的公司工作过，也在采用 microservices 的公司工作过，两者都找到了适合自身独特 constraints 的办法。

最后补充一点：有问题就会有 solutions，如今涌现出了一批有意思的新 projects 和 tools，旨在解决 microservice sprawl 带来的问题。如果你听说过 [service mesh](https://linkerd.io/what-is-a-service-mesh/)，它就是一个旨在解决 services 如何彼此 aware of、authenticate 和 interact 的问题的 concept。[Optic](https://www.useoptic.com/) 这样的 Tools（利益披露：我是它的小额投资者）帮助团队 document 和 test 它们的 API endpoints。换句话说，其中一些问题已经有人在着手解决了。