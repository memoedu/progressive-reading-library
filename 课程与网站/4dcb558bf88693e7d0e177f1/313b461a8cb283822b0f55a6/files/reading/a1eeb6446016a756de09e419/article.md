# Kafka 是什么，Confluent 又做什么？

Apache Kafka 是一个用于 streaming real time data 的 framework，而 Confluent 将 Kafka 作为 managed service 提供。

## 简而言之（TL;DR）

Apache Kafka 是一个用于在 internal systems 之间 **streaming data** 的 framework，而 **Confluent** 将 Kafka 作为 managed service 提供。

-   如今我们要处理大量 data——Big Data™——而 recording、storing 和 moving 这些 data 是**困难且昂贵的**
-   Kafka 帮助你在整个公司内 **stream 那些 data**，并将它们 **distribute** 到需要使用它们的 systems
-   Kafka architecture 通过一种 **publish-subscribe** pattern 运作
-   Kafka 101 的 **terminology**：producers、consumers、messages 和 topics

Kafka 出现得相对较晚，但正变得相当流行：由 Kafka 最初的创建者创立的 managed service provider Confluent，自 2021 年起就是一家 public company，而且仍在快速增长。

## 我就两个问题，仅此而已

[Kafka](https://technically.dev/universe/kafka) 的存在，是为了解决几乎每家公司中的每个 data [infrastructure](https://technically.dev/universe/infrastructure) 团队都面临的两个根本问题。

### 1) data 很多，而且都在飞快地产生

随着 storage 变得更便宜，我们一直在 collecting 越来越多的 data。大多数 software 公司会在 [data warehouse](https://technically.dev/posts/whats-a-data-warehouse) 中 record 每一次 website visit 和 click，有些还会做得更深入。一旦有不止几个 users 与你的 product 进行 interacting，你面对的就是每天数百万个不同的 events。要 Storing 和 managing 具有那种 **size 和 velocity** 的 data，很困难。

### 2) Data 需要 move 才能发挥价值

即使你非常擅长 collecting 和 storing 你的 data，仍有一个问题：你需要 move 它们，才能让它们发挥价值。data 最初被 collected 和 stored 的地方，很少就是它们能派上用场的地方。

我们以当时在 [DigitalOcean](https://www.digitalocean.com/) 使用的 internal systems 为例。当 users 与我们的 product 进行 interacted 时，就会 generate 一个 event：`resource_created`、`resource_destroyed` 等等。这些 events 需要被 routed 到多个 systems：我们的 [analytics](https://technically.dev/universe/analytics) 团队需要它们进入 warehouse，以便进行 dashboarding；我们的 billing 团队则需要它们进入 billing system，以便 track 和 generate invoices。

![data flow diagram](<media/2847882c13b340339751ebad234f004ed29c1cbf-1379x1120.jpg>)

按照 [consistent basis 和 schedule](https://technically.dev/posts/whats-etl) 来 Moving 这些 data，实际上非常困难，尤其是在事后。

早在 2011 年，LinkedIn 的几位 engineers 就在处理这两个问题，并 developed 了 Kafka 来解决它们（以及其他一些问题）。Kafka 是一个 **distributed messaging system**——这堆 jargon 的意思是，它能让你轻松地在组织内 collect 和 move data。Kafka 就像你的 data 的中央公交枢纽，从不同的 sources（你的 site、你的 app、Salesforce 等）中 ingesting 它们，再将它们 distributing 到所有需要到达的 destinations。

![kafka architecture diagram](<media/b20619435fb53607f8fc262fd5d153a463dc84a8-1358x1195.jpg>)

让我们深入看看 Kafka 是如何运作的。

## Pub-sub：像一份电子通讯，而不是一块三明治

Kafka 通过 engineers 所称的 **publish-subscribe model** 运作，通常简称为 pub-sub（这样念起来能省 10 milliseconds）。这是一种通过 messages 在组织内 sharing data 和 tasks 的 architecture。要理解这是什么意思，可以想想创办一份电子通讯。不过在现实中，可千万别真想着创办一份电子通讯。

如果你想让别人阅读你的电子通讯，基本上有两种分发方式。

### 1) 等别人索取时再发送（request-response）

你可以等别人向你索取某一期电子通讯，再通过 email 发过去。你等待他们的 request（“我想读这个”），然后发回你的 response（“电子通讯在这里”）。在 software 中，这叫作 **request-response model**。

### 2) 发布出来，让所有人都能看到（publish-subscribe）

等别人开口索取你的内容，既傻又低效。相反，大家的做法是在网上广泛发布内容，然后任何感兴趣的人都可以报名接收。你进行 _publish_（“电子通讯在这里”），然后其他人进行 _subscribe_（“我想读这个”），所以叫 **pub-sub**。operations 的 order 被 reversed 了。

#### 😰 别纠结细节

request-response 和 pub-sub 之间的区别远不止这些，第一次接触时可能不容易理解。简单起见，只要记住 pub-sub 的目标：确保 data 能轻松到达需要去的地方。

Kafka 是一个用于 implementing 第 #2 种 pattern 的 system：你将 data publish 到一个 central location（Kafka），然后 destinations（一个 [data warehouse](https://technically.dev/universe/data-warehouse)、另一个 app、你的 billing system）就可以在那些 data 到来时 _subscribe_ 并 _consume_ 它们。Data 只会被 _retained_ 一段有限的时间：那些 destinations 需要接收并使用这些 data，否则它们就会被丢弃，为新到来的 data 腾出空间。

有一点值得注意：Kafka _并不是_唯一可以用来 build pub-sub systems 的 software，而且它肯定不是最早出现或最流行的。例如，[RabbitMQ](https://www.rabbitmq.com/) 已经存在近十年了。Kafka 的独特之处在于它的能力有多强，以及它如何帮助 data 到达需要去的地方。

你也完全可以合理地认为，[Segment](https://technically.dev/posts/what-does-segment-do) 是 Kafka 的 competitor。它们面向不同的 target customers，但 underlying tech 非常相似；事实上，Segment engineering 团队写过[一篇 technical blog post](https://segment.com/blog/introducing-centrifuge/)，介绍他们如何 built 出一个基本上看起来就是 Kafka-lite 的东西。

#### 🚨 容易混淆的地方

Kafka 是一个 software，但不是说你把它往 codebase 里一放，它就会解决你的问题。你需要_围绕它来 orient 你的 architecture_——它是一个有用的 tool，能帮助你 implement 某种特定类型的 data infrastructure，但它只是整幅拼图中的一块。

## Kafka 101 与 terminology

Now that we’ve got the basics down, let’s get into how people actually use Kafka. There’s special terminology for the different types of system elements that we’ve spoken about. Because it wouldn’t be software if it wasn’t confusing.

-   **Producer** – an application that acts as a **source** of data in Kafka.

This might be your website producing click data, or your app producing product data. Producers do the publishing, like you producing your newsletter(s).

-   **Consumer** – an application that acts as a **destination** for data in Kafka.

This might be your data warehouse storing that click data, or your CRM storing customer details. Consumers subscribe, like the homies subscribing to and reading your newsletter(s).

-   **Topic** – an individual stream of organized data.

If you produce multiple newsletters (one called Dank Memes Weekly and another called Shitposting Quarterly), this corresponds to an individual one of them. Producers and consumers can produce and subscribe to a topic.

-   **Message** – an individual unit of data.

This is the lowest level of data, and corresponds to an individual issue of an individual newsletter in our (mediocre) example. 

To put it all together in a sentence: **producers** write **messages** to **topics** that **consumers** subscribe to. Phew. Part of why pub-sub is important is that multiple consumers can subscribe to a topic; that means that you only need to _send_ data once, even if multiple places need access to it. 

![data warehouse diagram](<media/ab6e322ceb4e5c18432f7c0d67635d9ea81cc328-1499x1367.jpg>)

The last important thing to know about Kafka – and part of why it can be complex to set up – is that it’s built as a distributed system by default. In order to handle crazy throughput - data coming in very, very quickly – Kafka is usually [deployed](https://technically.dev/universe/deploy) across multiple [servers](https://technically.dev/universe/server) in a data center. [Networking](https://technically.dev/universe/networking) these servers together and making sure they’re in sync is pretty difficult, and it’s part of why managed service providers like Confluent are printing money.

## （额外内容）Confluent 是做什么的？

Confluent 将 Apache Kafka 作为 managed service 来 provides。你可能会问，这是什么意思？如果你是 developer，使用 Confluent 就意味着你可以使用 Kafka，而不必在自己的 servers 上 set it up。Confluent 为你 _hosts_ Kafka，而你按 usage 付费。这家公司由 LinkedIn 最初 built 并 open-sourced Kafka 的 engineers 团队创立，因此他们知道自己在做什么。

Jay Kreps 是 Confluent 的 founders 之一，也是其 CEO；他写了这篇长文，解释 logs，以及为什么他认为 software 正朝 event-driven 的方向发展。文章是 technical 的，但如果有条件，非常值得一读。

Confluent 是一个典型的 [open source](https://technically.dev/universe/open-source) 故事，与 Elastic、Redis Labs、MongoDB 等属于同一 category。事情是这样的：

-   一支 engineers 团队在公司里 builds 一个 open source [framework](https://technically.dev/universe/framework)
-   Software 很难在自己的 infrastructure 上 run
-   他们离职创办公司，通过为你 hosting 这个 software 来将其 commercializes

我说的 _hosting_，并不一定意味着你要把 environment 的全部 control 都交给 Confluent——[你也可以 self host](https://docs.confluent.io/platform/current/installation/installing_cp/overview.html)。Confluent 最近 acquired 了 WarpStream，为 customers 提供了第三种 deployment option——一种 'bring your own cloud' approach：_data_ 留在你的 cloud environment 中，但 Confluent 仍然 manages 这个 _service_。这样，你就能对自己的 data 拥有更多 control，同时仍可避免 operational 方面的头疼事。关于这个 BYOC model，以后再多聊。

除了为你 managing Kafka deployment，Confluent 还 built 了[一系列不错的 plugins](https://www.confluent.io/hub/)（他们称之为“hub”），用于让 data 进出 Kafka。他们还一直在大力支持 [ksqlDB](https://www.confluent.io/blog/kafka-streams-vs-ksqldb-compared/)，这是一个在 Kafka 之上 built 的新 product，帮助公司 build 需要 real-time streaming 的 applications（即 real time fraud detection）。

[Confluent 的 pricing](https://www.confluent.io/confluent-cloud/pricing/) 不出所料地令人困惑。如果你使用他们的 [cloud](https://technically.dev/universe/cloud) product，就需要 calculate 5 个 line items，才能知道自己的 monthly bill 会是多少。下面是他们的 pricing calculator 的 screenshot，我将它 configured 为使用 AWS 上的 standard multi-zone setup：

![confluent pricing](<media/7c20175dca48bd582c5196ac991ecfd6904f9a67-824x1478.jpg>)

这里的 absolute number 并不那么重要（managed services 很贵，这没什么问题）——更值得关注的是，这个 pricing model 在 flexibility 和 simplicity 之间，优先 optimizes 前者。我第一次了解 Confluent 时——大概是 2 年前左右——他们只是针对 data in 和 data out 收费。很简单。但随着公司 move upmarket，pricing models 注定也会随之变化。这就是他们现在需要 calculator 的原因。

Confluent 的 customer base 一直在稳步 growing，截至 2024 年底约有 5,800 个 customers——比前一年 up 17% \[1\] 来自 Confluent 最近的 10-K filing：截至 December 31, 2024 和 2023，我们分别约有 5,800 和 4,960 个 customers，代表 year-over-year growth 为 17%。。他们增加的也不只是 small customers——Confluent 现在有 1,381 个 customers 每年支付 $100,000 或更多 \[2\] 来自 Confluent 最近的 10-K filing：截至 December 31, 2024 和 2023，我们分别有 1,381 和 1,229 个 customers，其 ARR 为 $100,000 或更高。。他们的 net dollar retention 是 117% \[3\] 来自 Confluent 最近的 10-K filing：截至 December 31, 2024，我们的 dollar-based NRR 为 117%，展现了我们在 existing customers 中 expand 的能力。，对于一家 infrastructure 公司而言，这相当不错。这实际上意味着，随着时间推移，existing customers 的支出正在增加。

## Further reading（延伸阅读）

-   You can get a glimpse of how popular Kafka is and which companies are using it [on Stackshare](https://stackshare.io/kafka)
-   Confluent’s site has a [great video](https://www.confluent.io/what-is-apache-kafka) explaining the thinking behind Kafka and what exactly it is
-   My friend Muji wrote a great teardown of Kafka and Confluent (really in depth) for his paid subscribers [here](https://hhhypergrowth.com/premium-a-kafka-deep-dive/)