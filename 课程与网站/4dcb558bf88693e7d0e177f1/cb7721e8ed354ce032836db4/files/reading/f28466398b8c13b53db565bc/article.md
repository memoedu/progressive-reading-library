# 什么是 open source？

理解 open source software movement 及其对 modern development 的 impact

## 简而言之（TL;DR）

[Open source](https://technically.dev/universe/open-source) 从 _technically_ 的意义上说，是指 app 的 code 是 publicly available，但更 _generally_ 地说，它指的是 **communities of developers** 为所有人免费 use 而 building **transparent, open codebases** 的 movement。

-   如果一个 application 是 **open source**，它的 code 就是 freely readable 和 usable 的
-   我们的 applications 所 use 的许多**日常 basics**都是 open source，例如 [Linux](https://technically.dev/universe/linux)、PostgreSQL、Nginx、Node 和 [React](https://technically.dev/universe/react)
-   Open source codebases 由 **communities of developers** 来 supported，这些人免费 improve 它们，并向它们 **contribute**
-   Open source 面临一个严重的 **“tragedy of the commons” problem**：人们 use 它，却不回馈 community
-   新的 business models **built on open source**，正成为 selling software as a service 的一种流行方式

Open source 眼下或许正在经历中年危机，但它很 powerful，而且会长久存在。要讲的内容很多，坐稳了，往下翻吧！

## 什么是 open source？

我们 use 的所有 applications（而且还为它们花了不少钱！）都不过是一堆 [code](https://technically.dev/posts/whats-code)。要理解 open source 的含义，我们先来解释过去 20 年占主导地位的 software model：**closed source**。

### closed source 是什么意思？

大多数情况下，如果你能 access 一个 application 的 code，你就拥有了这个 application：这就是 application code 通常是 _private_，甚至被 classified as intellectual property 的原因。最好的例子就是 Microsoft Windows；它是 _迄今为止_最流行的 desktop [operating system](https://technically.dev/universe/operating-system)，而且它是 **closed source**。这意味着 Microsoft 将 Windows code 保持为 private，并向 businesses _licenses_ 它，由这些 businesses 付费。如果你以某种方式得以 access Microsoft Windows codebase，并在没有 licensing 它的情况下 used 它，那就是 **pirating，而且是 illegal 的**。Bill Gates 现在生你的气了。

你如今 use 的大多数 applications 都是 closed source：Twitter、Gmail、Google Docs、Excel、TikTok，诸如此类。这些公司的 Engineers 十分努力地 writing 为这些 apps 提供 powers 的 code，因此这些 code 不是 publicly available 的，也可以理解。

### open source 是什么意思？

惊不惊喜，open source 意味着一个 application 的 code _不是_ private：任何人都可以 read 和 use 它。要举出 open source 的 **user facing** applications 的例子就比较难，因为像 Excel 这样的 apps 很少是 open source；这种 model 在 **developer tooling** 中要流行得多。我们的 apps 所 built on 的许多 tools，例如 Linux（operating systems）和 Homebrew（package managers），都是 open source。

为了说得更具体一些，我们来深入看看 [**Homebrew**](https://brew.sh/)。它是 Mac 的一个 package manager——也就是 developers 用来 install 东西和 manage versions 的 tool——而且它完全是 open source。Homebrew 的 code 在 Github [这里](https://github.com/Homebrew) freely available，任何人都可以提出建议，或 write code 来 improve 它并 add 新的 features。

![closed source vs](<media/82c3a47bb441193812d8677914c851a89e2636e9-1454x1330.jpg>)

#### 😰 不必纠结细节

因为大多数流行的 open source projects 都是 developer tools，non-developers 有时很难理解它们究竟是怎么回事。你不必先理解 Homebrew 做什么，才能理解 open source：只要把它想象成 Gmail 那样的 application 就行。

## Open source 的核心在于 community

到目前为止，我给你的是 open source 的 _technical_ definition：publicly available、free 的 code。但这只是冰山一角。open source 如今 _真正_意味着的是一个 **active、engaged 的 community of supporters**。当一个 open source application 发展到足够大的规模时，通常会有 3 类这样的 supporters 帮助它：

-   **Core committers** – 花大量时间 building codebase，并管理有哪些事情需要完成的人
-   **Contributors** – 偶尔通过完成 core committers 列出的 tasks，或提出自己的建议来帮忙的人
-   **Sponsors** – 在 _financially_ 方面 support 这个 open source application 的 companies 和 individuals

我们来看另一个很好的例子——**Apache Airflow**——并看看这些人分别是谁。[Airflow](https://airflow.apache.org/) 是一个用于在特定时间 running 特定 programs 的 developer tool（我在上一份工作中经常 use 它）。[Project Management Committee](https://airflow.apache.org/community/) 中有一个 20 人的团队：他们就是 core committers。不过，如果你去看看 [Airflow 的 Github](https://github.com/apache/airflow/graphs/contributors)，就会发现有超过 1,000（！）名 committers：其中大多数是 contributors。最后，Apache（其 parent organization）拥有 Google、Facebook 和 Microsoft 等[知名 sponsors](https://www.apache.org/foundation/thanks)。

大多数时候，contributors 是从事 application 的 core codebase 工作的 developers。但有时，他们也可能是 technical 程度没那么高的人；你也可以向 application 的 **documentation**，甚至 **marketing site** 进行 contribute。我以前的雇主 [DigitalOcean](https://www.digitalocean.com/) 每年都会举办一个很棒的活动，叫作 [Hacktoberfest](https://hacktoberfest.com/)，鼓励各种 professional backgrounds 的人以力所能及的方式向 open source 进行 contribute。

## open source 中丑陋的部分

open source 的世界并非事事美好。因为 open source libraries 和 apps 可以免费 use，它们往往面临一个 “tragedy of the commons” problem：大多数 users 从 communities 中获取东西，却从不向这些 communities contribute 任何东西。这是一个[已有充分记录的 problem](http://dtrace.org/blogs/bmc/2018/12/14/open-source-confronts-its-midlife-crisis/)，也不是什么新问题；但它持续给 core committers 带来压力，人们期待他们 produce 一个 high quality、functioning 的 application，而他们却**几乎得不到任何回报**。

使这个 problem 更加严重的一个因素，是对 open source 的 **corporate use**。Companies 在数百个 open source packages 之上 build 自己的 applications，却往往因为这些 packages 是 free 的，而不给它们任何回馈。有远见的 software organizations 会确保留出 budget，用于 sponsoring 它们所 use 的 software，并允许自己的 developers 在工作时间向这些 open source repositories contribute code。DigitalOcean uses 一种名为 Ceph 的 open source technology 来 build [其 storage products 之一](https://www.digitalocean.com/products/spaces/)，并通过 [sponsoring Ceph Foundation](https://ceph.io/foundation/) 来回馈。

![sponsor contribute diagram](<media/d93d4e3be1c9920c381e2b26a5434433609dc24d-1363x1255.jpg>)

这个 problem 并不只存在于一方：向 open source 进行 contributing 往往可能是一个 complex、令人沮丧，甚至充满敌意的 process。进入别人的 codebase 是一项令人望而生畏的 task；如果不花大量时间 gaining context 并逐渐熟悉，developers 很难 _真正_为 open source repository add value。而且，open source communities 有时会对新成员表现得很恶劣。大多数 developers 都熟悉 Linus Torvalds，也就是 Linux 和 Git 的 creator——他因[是个超级混蛋](https://www.newyorker.com/science/elements/after-years-of-abusive-e-mails-the-creator-of-linux-steps-aside)而出名。这种情况很少见——大多数 open source communities 都友善而热情——但它确实会发生。

## 把 Open source 作为 business

我们到目前为止介绍的所有 open source projects 都是 **not for profit** 的——它们通常由 foundations 来 managed，没有人靠它们发财。但这并不是 open source 中唯一的 model：有些 companies 让自己的 applications 保持 open source，但在这些 software 之上提供 **value-add services 和 support**，并收取高额费用。[MongoDB](https://www.mongodb.com/)、[Elastic](https://www.elastic.co/) 和 [Confluent](https://www.confluent.io/) 就是基于这种 business model 建立的、价值数十亿美元的 companies 的例子。

为了更好地理解这是什么意思，我们来看看 Elastic 的 core product。它叫作 [Elasticsearch](https://www.elastic.co/what-is/elasticsearch)，是用于 storing 和 searching unstructured data 的 developer tool。Elasticsearch 在 [Github 上是 open source 且 free 的](https://github.com/elastic/elasticsearch)，你可以自己在 [servers](https://technically.dev/universe/server) 上 run 它。但这样做很困难，而且需要耗费大量 developer 的时间。你也可以选择[付费给 Elastic](https://www.elastic.co/elasticsearch/service?baymax=rtp&elektra=home&storm=sub1&rogue=default&iesrc=ctr)，让他们为你 [deploy](https://technically.dev/universe/deploy) <strong>Elasticsearch</strong>；他们会处理烦琐的工作，并提供 plugins 和 support 等 value-add services。

并不是所有 open source business models 都一样好，有些 companies 一直难以让这种安排行得通。MongoDB 曾经[更改了自己的 license](https://techcrunch.com/2018/10/16/mongodb-switches-up-its-open-source-license/)，并停止 developing 自己的 open source offering，这件事广为人知。Sentry 也不得不[这样做](https://blog.sentry.io/2019/11/06/relicensing-sentry)。最典型的例子可能是 [Docker](https://technically.dev/universe/docker)；[30% 的 developers 都 use 它](https://insights.stackoverflow.com/survey/2019)，但其 parent company [始终没能找到](https://techcrunch.com/2019/11/13/mirantis-acquires-docker-enterprise/)一个能赚钱的 business model。看起来，当 software 在 [infrastructure](https://technically.dev/universe/infrastructure)\-方面难以 deploy 时，paid open source 的效果不错，但这件事仍未有定论。

## 本文介绍的 Terms 和 concepts

```
Closed source
```

```
Open source
```

```
Committers
```

```
Contributors
```

```
Sponsors
```

## 延伸阅读

-   It’s not realistic to support every piece of open source software you use, but [contributing is a lot easier than you might think](https://opensource.guide/how-to-contribute/)
-   Open source as a business model is still in its relatively early stages, and [companies are still figuring things out](https://stratechery.com/2019/aws-mongodb-and-the-economic-realities-of-open-source/)
-   [A first person account](http://antirez.com/news/129) of the struggles of being an open source maintainer