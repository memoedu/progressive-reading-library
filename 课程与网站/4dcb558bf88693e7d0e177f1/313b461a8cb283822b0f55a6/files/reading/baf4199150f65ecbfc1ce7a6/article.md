# DigitalOcean 是做什么的？

DigitalOcean 是一家 independent infrastructure as a service provider；你可以把它看作 AWS 或 GCP，不过是面向普通人的。

## 简而言之（TL;DR）

DigitalOcean 是一家 independent **infrastructure as a service provider**；你可以把它看作 AWS 或 GCP，不过是面向普通人的。

-   DigitalOcean 向在 web 上 building applications 的 developers **rents out servers**（以及这些 servers 上的 software）
-   与 AWS、GCP 或 Azure 不同，DigitalOcean 是一家 **standalone company**，不属于市值高达万亿美元的庞大科技巨头
-   DO 因优先考虑 **simplicity** 和 <strong>user experience</strong> ，而非一味追求 power 和 products 的数量，打响了名声

DigitalOcean [于 2021 年 went public](https://www.nasdaq.com/market-activity/ipos/overview?dealId=911923-96241)，去年的 revenue 超过 $500M，因此它远非一家小公司。不过，正如我们接下来将看到的，它的做事方式与一般的 [cloud](https://technically.dev/universe/cloud) provider 有些不同。

_注：我曾是 DigitalOcean 的员工，但目前没有、过去也从未持有过任何 shares。_

## 快速回顾：什么是 cloud provider？

cloud provider 为 developers 提供一个 run 其 apps 的地方，让他们不必自己来做。

#### 🧠 唤醒你的记忆

想回顾一下什么是 cloud，以及 developers 如何 use 它吗？看看 Technically 关于 cloud 的文章吧；如果你兴致正浓，或许还可以看看 Technically 关于 web apps 的文章。

没有人比我自己说得更好了，以下内容出自 Technically [关于 AWS 的文章](https://technically.dev/posts/aws-for-the-rest-of-us)：

run 一个 app 基本上有两种方式——**locally 或 over the internet**。在“以前”（也就是高中那会儿），大多数 apps 都是 ran locally 的——你会通过 CD 得到一份 Excel，或从 web 上 download 它。Excel 所做的全部 computing——包括你与之 interacted 的“graphical” [frontend](https://technically.dev/universe/frontend)，以及幕后发生的全部 math——都在你的 laptop 上进行。即使 Excel 有时确实会与 web 进行 communicate，也只是为了 pull in 一个 data source 和 get updated。通常，你会支付一次性费用来购买 software，或者按年 licensed 它。

从那以后，情况发生了很大变化。如今，大多数 software 都是 runs over the internet 的——你通过 browser 来 access 它。即使有 desktop app，许多繁重工作也是通过 internet 完成的。那么，一个 app 在 web 上 run 究竟意味着什么？

![cloud based apps](<media/82882f07a29c7a54a9c7c5f865b67a2c00c6f2fb-960x1060.jpg>)

Cloud-based apps 的大部分 code 都 deployed 在别人 data center 中一台 big、powerful 的 server 上，而不是你的 computer 上。因此，当你把一个 URL type 到 browser 中时，你就是在通过 web accessing 那台 server。而当你与一个 app 进行 interact 时——比如在 Gmail 中 sending 一封 email，或在 Twitter 上 deleting 一条 Tweet——你又是在与那台 server 进行 communicating，并把一些工作 sending 给它处理。

如果一家公司规模_真的_很大，或者在一种不太常见的情况下，公司虽小，却有非常严格的 security requirements，那么它可能会购买 **自己的 servers**，在某处仓库中 set 它们 up，把它们 network 在一起，再让它们接入 web。实际上，在 AWS 出现之前，大家都是这么做的。但如今，大多数 developers 不想这么做，而是付钱让 DigitalOcean 这样的公司代劳。于是，我们就有了 cloud。

## DigitalOcean 的 basic product

我们稍后会看看 DigitalOcean 的 [UI](https://technically.dev/universe/ui) 是什么样子，不过首先，值得把 DO 这样的 cloud providers 所 offer 的东西分成不同的 _types_ 来看。通常，你可以把 software 分成 3 个 categories：

1.  ****[Infrastructure](https://technically.dev/universe/infrastructure)** as a service** – low level、basic 的 [servers](https://technically.dev/universe/server)，配有 [operating systems](https://technically.dev/universe/operating-system)。你需要 install 任何你想 use 的 software，并相应地 configure。
2.  **Platform as a service** – installing、configuring 和 maintaining software 的部分 process 由别人为你 managed。
3.  **Software as a service** – 你完全不必考虑 infrastructure。想想 Gmail、Twitter、Salesforce 就明白了。

你可以在[前面提到的文章](https://technically.dev/posts/aws-for-the-rest-of-us)中深入了解这些 categories。DigitalOcean 这样的 Cloud providers 最初只 offering #1，但后来扩展到了 offering #2，少数情况下甚至包括 #3。在我们逐一介绍 DO 的 product offering 中那些 popular 的部分时，请留意这些 categories。对于每个 product，也请注意，与 AWS 这样更 powerful、complex 的 product 相比，其 process 是多么 simple、straightforward。

我们的旅程从 homepage 开始，在这里，你可以清楚地看到自己正在 running 的每种不同 type 的 server，以及它们各自的 status（注：AWS 上没有具备相应 simplicity 的 page）。

![Justin Gage project settings](<media/824d3ca48b136a34a9e8854bc753798954d21077-960x499.png>)

就我而言，我有两个 Droplets、一个 Space 和一个 [Kubernetes](https://technically.dev/universe/kubernetes) Cluster。它们是什么？继续读下去吧！

### 1\. 元老：Droplets

Droplet 是 DigitalOcean 的第一个 product，如今仍是最 popular 的一个。它就是你在 cloud 中 rented 的 basic server，你可以在上面 run 任何东西，从 web application 到 [database](https://technically.dev/universe/database)。

![Create droplets choose region datacenter](<media/9670b7f06474eaa42f4dcbbbda259370bc7c1205-960x449.png>)

要 create 一个新的 Droplet，你只需选择几样东西：

1.  **你希望它位于哪里？** DigitalOcean 在纽约、旧金山、阿姆斯特丹以及世界上许多其他地方都有 data centers。
2.  **你想要什么 image（template）？** 你可以选择 popular 的 [operating systems](https://technically.dev/posts/whats-an-operating-system) 的 versions，比如 [Linux](https://technically.dev/universe/linux)，也可以 use 你 upload 的 custom 版本，甚至通过它们的 [Marketplace](https://marketplace.digitalocean.com/) 选择一整个已经 installed 了 software 的 pre-configured app。
3.  <strong>你希望它多 big、多 strong？</strong> 你可以从不同 sizes 的 Droplets，以及针对不同 types 的 applications 而 optimized 的不同 configurations 中选择。Bigger 的价格更高。
4.  **你希望如何 access 它？** 你可以从现有的 [SSH](https://technically.dev/universe/ssh) keys 中选择，用来 log into 你的 server；你可以把这些 keys 看作自己的身份证。

除了这里那里的一些小 tweaks，基本上就这些。你不必成为 DigitalOcean ecosystem 的专家，就能理解这些东西各自是什么意思。而你所选 configuration 的 total price，无论 monthly 还是 hourly，都会固定显示在 screen 底部：

![Paypal recurring payments user interface](<media/d87358e6c00a859c9c5a0205ab6399cdf4e8e854-960x66.png>)

一旦 create 了 Droplet，你就会看到一个不错的 screen，其中包含它的 details、它的 performing 情况，并且可以进行一些调整，比如 adding 新的 SSH keys 或 storage options。

![Bandwidth CPU usage graphs](<media/8395f5ba33b3f203446fecccbbe6469fc5e3d1a6-960x550.png>)

顺便说一句，你也可以通过 command line（你的 [Terminal](https://technically.dev/universe/terminal)）来 create 和 manage 你的 Droplets，而不只是通过 web UI。

### 2\. Droplet support：Volumes、Spaces、Backups、Snapshots 等

因为 Droplet 是 DigitalOcean 世界中的核心通货，所以 ecosystem 中的大多数其他 products 主要都在 supporting 这个 Droplet。以下排名不分先后：

-   **Volumes** 让你能够把 permanent storage attach 到你的 Droplet 上。它就像你 computer 上的 hard drive。因此，当你的 Droplet goes to sleep，或你 destroy 它时，你不会 lose 所有 data。
-   **Spaces** 让你能够 store objects，例如 videos、images 和 files，并在以后 easily access 它们。
-   **Backups and Snapshots** 让你能够 backup 你的 Droplets，以防它们出现什么状况。
-   **Load Balancers** 让你能够在不同 Droplets 之间 distribute traffic，这样在你的 app 大受欢迎的日子里，就不会有任何单个 Droplet gets overwhelmed。

![Add a volume dialog box](<media/b4eff8e14247df27fd5939c6192bd3e2963aa2b9-960x821.png>)

这里还有更多内容可以介绍，不过你已经明白大意了。这些 add-on products 每一种都要花钱，通常与你的使用量相应。

### 3\. PaaS：apps、databases、K8s（应用、数据库与 Kubernetes）

自 Droplets 之后，DO 在 platform-as-a-service（[PaaS](https://technically.dev/universe/paas)）上投入了很多。回顾一下，这类 products 不仅仅提供一个 simpler server，还会 automate infrastructure management 中一些烦琐的部分：通常包括 installing software、把 servers [networking](https://technically.dev/universe/networking) 在一起，以及 upgrading 和 maintaining 上述 software 等。

DigitalOcean 的第一个 managed service 是 Databases，他们 released 它的时间恰好就在我刚入职前后。你不必在 Droplet 上自行 installing、running 和 managing 自己的 database，而是可以额外付钱给 DO，让他们替你做这些事。Creating 它很 straightforward：

![Create database cluster interface](<media/8e57c4157c66d28f3a3d25ca405b2c0165ac41b0-960x663.png>)

你 pick 你的 location，pick 你的 database，然后决定希望 underlying servers 有多 big、多 powerful。DO 会 automatically installs database software，负责 backups、upgrades 到新 versions，以及其他一些省心的事情。我工作过的大多数 startups 都选择了这样的 managed database option（AWS 的 equivalent 是 [RDS](https://aws.amazon.com/rds/)），而不是自己动手。

#### ⛓️ Related Concepts（相关概念）

如果你听说过 Supabase 和 PlanetScale 这样的公司，并想知道它们处于什么位置，那么它们基本上就是 DigitalOcean 的 managed database service 这类服务的 independent alternatives。它们的 offering 通常更 feature rich，因为整家公司都专注于 databases，而 DigitalOcean 的 managed databases 只是他们 support 的众多 products 之一。DO 提供的其他 managed services——Kubernetes、serverless functions 和 apps（想想 Heroku）——在性质上是 similar 的。尤其是 DO Kubernetes，上手之 easy 令人印象深刻（连我都能做到）。

## DigitalOcean 有什么不同

到这里，这篇文章听起来可能很像我为任何其他 cloud provider 写的文章。确实如此！但 DigitalOcean 的不同之处，在于他们对 simplicity 和 user experience 的重视。他们希望 creating 一个 Droplet——甚至一整个 Kubernetes cluster——的 experience 是 easy 且 simple 的，并为此投入了大量时间和精力。不过，这也伴随着 tradeoff，我们稍后就会看到。

举个 illustrative example，让我们回到 creating 一个 Droplet 的 screen，也就是 DigitalOcean 电影宇宙中的 basic server。在 AWS 中，Droplet 的 equivalent 是 EC2，它是 Elastic Compute Cloud 的缩写。下面是 Droplet 的 create screen，展示了完整滚动范围：

![Create Droplets web interface screenshot](<media/303ba648e1d05e2e62f4b62490809e7529ed6450-960x1883.png>)

下面则是 AWS 的 EC2 对应的 page：

![Launch an Instance form](<media/a792b744269fcd634ae1cb4146b3b1b4abbee523-636x1999.png>)

与 creating 一个 Droplet 相比，creating 一个 EC2 instance 的 complicated 程度简直令人发笑。screen 上有 100 项东西需要 configure，每一项都有某个 proprietary、解释不清的 name。而且，任何特定 choice 会带来什么 pricing consequences，也并不完全清楚。

并不是 AWS 无法把东西做得 simple——显然，easy to use 比 hard to use 更好——而是他们专注于不同的 clientele。对于大多数 AWS users 而言，那 100 个不同 options 所具有的 power 和 flexibility，恰恰就是他们选择 AWS 的原因。而在许多情况下，DigitalOcean 的 products 并不具备那些 developers 所需要的东西。因此，我更愿意把这看作一种“萝卜青菜，各有所爱”的情况。

由于这个原因（以及其他原因，例如 reliability issues），DigitalOcean 作为一家“严肃”的 cloud provider，口碑一直褒贬不一。从历史上看，他们的大部分 business 都由在 Droplets 上 running smaller projects 的 individual developers 推动，这些 projects 往往只是一个 simple blog 或 VPN。过去几年，他们一直试图通过更多 managed services，以及 VPCs 这样重要的 underlying features 来 move upmarket。