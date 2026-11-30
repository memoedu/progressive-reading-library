# 写给我们这些其他人的 AWS

一份非 developer 写的 AWS 指南。

AWS 是首屈一指的 [cloud](https://technically.dev/universe/cloud) provider——他们出售用于 build modern apps 的 infrastructure building blocks。

-   如今，大多数 applications 都 run 在 cloud 中——例如在租用的 servers 上——而 AWS 靠出售它们，**去年赚了 $107.6B**（还有高达 **$39.8B in profit**) \[1\] From Amazon's most recent 10-K filing: AWS - Net sales $ 80,096 million (2022), $ 90,757 million (2023), $ 107,556 million (2024)
-   AWS 的 products 可归入 **3 类**：Infrastructure as a Service (IaaS)、Platform as a Service (PaaS) 和 Software as a Service (SaaS)
-   AWS 提供了一个 **web UI**，用于 provision 和 configure servers，但更大的团队会改用他们的 **[API](https://technically.dev/universe/api)**，通过 code 来完成这些操作
-   AWS 最受欢迎的一些 products 是 **EC2**（simple compute）、**S3**（simple storage）和 **RDS**（一种 managed [database](https://technically.dev/universe/database)）

还有其他大型 cloud providers——即 Google（[GCP](https://cloud.google.com/)）和 Microsoft（[Azure](https://azure.microsoft.com/en-us/)），但 AWS 占据了接近 [50% market share](https://www.businesswire.com/news/home/20190729005169/en/Gartner-Worldwide-IaaS-Public-Cloud-Services-Market)。如果你认识 developer，或者与 developer 共事，他们很可能用过 AWS。

## Cloud services：一份入门介绍

要理解 AWS 实际上做什么，你需要先从整体上理解 cloud。想看更深入的解释，可以读读[这里这篇关于 cloud 的 Technically 文章](https://technically.dev/posts/whats-cloud)。

run 一个 app 基本上有两种方式——**locally 或通过 internet**。在“过去”（也就是高中时），大多数 apps 都 ran locally——你会通过一张 [CD](https://technically.dev/universe/continuous-deployment-cd) 获得一份 Excel，或者从 web 上 download 它。Excel 所做的所有 computing——无论是你与之 interacted 的“graphical” [frontend](https://technically.dev/universe/frontend)，还是在幕后发生的所有 math——都在你的 laptop 上进行。即使 Excel _有时_确实会与 web 进行 communicate，也只是为了 pull in 一个 data source 和 get updated。你通常支付一次性费用来购买 software，或者按年 licensed 它。

从那以后，情况发生了很大变化。如今，大多数 software 都通过 internet 来 runs——你通过 browser 来 access 它。即使有 desktop app，许多繁重的工作也是通过 internet 完成的。那么，一个 app 在 web 上 run，到底_意味着_什么？

![Cloud architecture diagram showing how web apps run on servers](<media/8e794c9a94e0ac796d277e1ca654f1dade24bc59-1456x1609.jpg>)

Cloud-based apps 的大部分 code 都 deployed 在别人 data center 中的一台大型、powerful server 上——_而不是_在你的 computer 上。当你 load up Twitter 时，你的 browser 正在向一个 web server sending 一个 request——那个 server 会 runs 一堆 code，generates 你的 feed，然后 sends back 一堆 HTML，构成你看到的内容。当你通过 web 使用 Office365、Gmail 或其他任何 cloud-based service 时，也会发生同样的事情。

负责 handle 和 route 来自 browser 的 requests 的 Web servers，只是一个大得多的拼图中很小的一块。大多数 apps 需要一个 database；许多 apps 需要多种 types 的 databases；而随着 apps 变得更大、更复杂，它们开始需要越来越 unique 和 specialized 的 services。举几个 examples：

-   用于 analytics 的 [data warehouse](https://technically.dev/posts/whats-a-data-warehouse)
-   用于 streaming data 的 Messaging services（Technically 的相关文章即将推出）
-   Video encoding 和 decoding（Technically 的相关文章近期不会推出）
-   用于 moving data around 的 [ETL](https://technically.dev/posts/whats-etl) [tools](https://technically.dev/posts/the-details-etl)

AWS 为这些需求_全部_提供了 solutions，此外大概还解决另外 400 件事。难的是如何组织它们。还有如何给它们命名。AWS 给自家 products 起名的水平糟糕得令人费解（如今这已经成了一个梗）。

## IaaS、PaaS 和 SaaS

AWS 确实有数百种不同的 products，而且它们每一种都_有人_在用。就连 AWS 团队也很难有效地组织和推广它们。不过，理解这种划分最简单的方式，是将它们分成 3 类，按从 basic 到更“white glove”或“managed”的顺序排列：

### 1\. Infrastructure as a Service (IaaS)（基础设施即服务）

[IaaS](https://technically.dev/universe/iaas) 就是你 build 一个 app 所需的 basic、lower level [infrastructure](https://technically.dev/universe/infrastructure)。一般而言，具体包括：

-   virtual machine 上的 Basic **compute**（AWS 的 product：[EC2](https://aws.amazon.com/ec2/)）
-   Basic **storage**（AWS 的 products：[S3](https://aws.amazon.com/s3/)、[EBS](https://aws.amazon.com/ebs/)）
-   Basic **[networking](https://technically.dev/universe/networking)**（AWS 的 products：[Route53](https://aws.amazon.com/route53/)、[VPC](https://aws.amazon.com/vpc/)）

这些 products 除了基础功能之外，并没有做太多事。使用 EC2（当然，它代表 Elastic Compute Cloud），你得到的只是一台 virtual machine——你需要处理 upgrades、sizing correctly，以及 backing 你的 data up。与自己建一个该死的 data center 相比，这仍然_棒极了_，但它是 barebones 的。如果你在想：“是只有我这样觉得，还是这些名字真的很糟？”——不，不只是你。没错，它们确实很糟。

![aws naming meme](<media/8deabea26a7a8e2605966f9a1acce4a38ee8bf53-500x500.jpg>)

### 2\. Platform as a Service (PaaS)（平台即服务）

[PaaS](https://technically.dev/universe/paas)（读作“pass”，但其中的“a”更像“acquiesce”里的发音）是再往上的一层——这些 services 更贵，但它们会替你处理一些烦人的 operational tasks，让你的日子轻松些；使用 IaaS 时，这些事仍然得由你负责。举几个 examples：

-   Managed 的 [**databases**](https://technically.dev/universe/sql)（AWS 的 products：[RDS](https://aws.amazon.com/rds/)、[Dynamo](https://aws.amazon.com/dynamodb/)）
-   Managed 的 **data warehouses**（AWS 的 products：[Redshift](https://aws.amazon.com/redshift/?whats-new-cards.sort-by=item.additionalFields.postDateTime&whats-new-cards.sort-order=desc)）
-   Managed 的 **compute**（AWS 的 products：[Lambda](https://aws.amazon.com/lambda/)、[Elastic Beanstalk](https://aws.amazon.com/elasticbeanstalk/)）
-   Managed 的 **[machine learning](https://technically.dev/universe/machine-learning)**（AWS 的 products：[Sagemaker](https://aws.amazon.com/sagemaker/)、[Rekognition](https://aws.amazon.com/rekognition/)、[Bedrock](https://aws.amazon.com/bedrock/)）
-   其他 **misc.** 的 managed 东西（AWS 的 products：[Elasticsearch](https://aws.amazon.com/elasticsearch-service/)、[SQS](https://aws.amazon.com/sqs/)）

AWS 正在为新一轮 GenAI 浪潮大举押注 AI infrastructure——他们正在大力投资 GPUs，并在 SEC filings 中特别指出，GPU supply constraints 是一项 potential business risk。他们也一直在 building 自己的 。

这些 services 被称为“managed”，是因为 AWS 会负责 upgrades、backups、handling downtime，以及向上和向下 [scaling](https://technically.dev/universe/scaling)（还包括其他事情）。Developers 支付额外费用，就是为了不用处理这些事。

### 3\. Software as a Service (SaaS)：软件即服务

尽管 PaaS 是_更为_ managed 的，你仍然需要 manage infrastructure、log into [servers](https://technically.dev/universe/server)，并考虑 scaling / pricing。听到 SaaS 时，你可能会想到 Salesforce 或 Intercom 这样的东西，你并没有想错——AWS 也 provides 像这样 _fully managed_ 的 services——也就是说，你完全不需要接触任何 infrastructure。举几个例子：

-   AWS [Quicksight](https://aws.amazon.com/quicksight/) - 一种 **data visualization** tool
-   AWS [Forecasting](https://aws.amazon.com/forecast/?sc_icampaign=Adoption_Campaign_w30y20-edit-slot2-Forecast&sc_ichannel=ha&sc_icontent=awssm-5091&sc_ioutcome=AIML_Digital_Marketing&sc_iplace=ed&trk=ha_a134p000003yUDtAAM~ha_awssm-5091&trkCampaign=2020_PAITW_Forecast_PDP) - 以 service 形式提供的 **time series forecasting**
-   AWS [Cognito](https://aws.amazon.com/cognito/?nc2=h_ql_prod_se_cog) - 以 service 形式提供的 **identity management**

这三个 categories 之间的界限相当模糊，这也不是一个 perfect taxonomy，但它有助于把这些东西放回语境中理解，尤其是 AWS 那些更为 niche 的东西。

有一点值得注意：AWS 的_厉害之处_不仅在于它提供的东西有多广泛（希望到这里我已经说清楚了），还在于这些 products 实际上有多_好_。像 RDS 和 Redshift 这样的 Products 普遍被认为极其 useful、reliable，而且总体而言，即使不比市场上的其他东西更好，也至少同样能把事情做好。

不过请注意，AWS 也做了很多糟糕的 products。AWS 的 Elasticsearch service [糟糕得出了名](https://news.ycombinator.com/item?id=21227479)，它的很多 products 都让 engineers 和 analysts 摸不着头脑，不知道用意何在。Billing 和 pricing——我们接下来会看到，它们是任何 IaaS offering 的 core part——可能是业内最糟糕的。所以说到底，和许多这类故事一样，AWS 并不是简单的好或坏。

## Example：一个 typical AWS setup

熟悉 AWS suite 最容易的办法，就是看看它实际用起来是什么样。我们先从 AWS 的 [web app](https://technically.dev/universe/web-app) 开始：它让你可以 provision 新的 resources（products 的泛称），并 manage 你现有的 setups。这是 homepage：

![AWS Management Console homepage interface](<media/9ff629ebd46c39768e5be99e6fd3f8a8c5a3b74f-1999x1014.png>)

每个 AWS product 都有自己的 management console page。这是 EC2 的：

![AWS EC2 management console interface](<media/cb42690986f20c990368c0462a571b643c91869a-1999x1012.png>)

这个 [UI](https://technically.dev/universe/ui) 经常变化，因为 AWS 还在琢磨哪些 functionality 应该 include 在这里，哪些应该放在它的 [API](https://technically.dev/universe/api) 中。通过 EC2 console，你可以 launch 一个新的 instance、查看 service health、add elastic IPs，还能做许多其他有趣的事情，developers 得做这些才能保住饭碗。

即使是中等规模的 startups，也常常从一开始就使用 10+ 个 AWS services，而更成熟的 businesses 很容易就会超过 100 个。假设我们是一家向 tech businesses 销售 technical literacy 和 education software 的 startup（姑且这么假设）。我们有一个 basic web application，还有一个小型 [data warehouse](https://technically.dev/universe/data-warehouse)，供我们的 Growth Lead report basic company [metrics](https://technically.dev/universe/metric)。我们可能会使用：

1.  [**EC2**](https://aws.amazon.com/ec2/)，用于把我们的 web app [deploy](https://technically.dev/universe/deploy) 在几个 [Docker](https://technically.dev/universe/docker) containers 中
2.  [**Lambda**](https://aws.amazon.com/lambda/)，用于 process marketing site 上的 form submissions
3.  [**EBS**](https://aws.amazon.com/ebs/)，用于提供 connected 到我们的 EC2 instance(s) 的 block storage
4.  [**S3**](https://aws.amazon.com/s3/)，用于 store app 和 marketing site 的 backups 和 files
5.  [**Route53**](https://aws.amazon.com/route53/)，用于把我们的 domain name connect 到我们的 AWS servers
6.  [**RDS**](https://aws.amazon.com/rds/) (Postgres)，作为我们 web app 的 managed database
7.  [**Cloudfront**](https://aws.amazon.com/cloudfront/)，作为我们的 CDN，用于 serving assets quickly
8.  [**VPC**](https://aws.amazon.com/vpc/?nc2=h_ql_prod_fs_vpc)，用于把我们的 resources isolate 到一个 private、secure network 中
9.  [**Backup**](https://aws.amazon.com/backup/?nc2=h_ql_prod_st_bu)，用于跨 services 对我们的 data 进行 back up
10.  [**Redshift**](https://aws.amazon.com/redshift/?whats-new-cards.sort-by=item.additionalFields.postDateTime&whats-new-cards.sort-order=desc)，用于 store [analytics](https://technically.dev/universe/analytics) data，作为我们的 data warehouse

如果这些 individual use cases 中有哪个你没看懂，不用担心——只要记住，不管是好是坏，running 一个 modern application 确实有点难，你需要很多 specialized tools 才能做到。

这些还只是你会用到的 AWS _products_——ecosystem 中还有其他部分，帮助 _support_ 这些 product 的 usage；有点像把各种东西粘在一起的胶水。一个很好的例子是 IAM，也就是 [Identity and Access Management](https://aws.amazon.com/iam/)——它是一个 AWS utility，让你能够在 organization 内 allocate 不同的 permissions。你会用它来确保合适的 teams have access to 合适的 resources，并把 mission critical resources restrict 给那些知道自己在做什么的 developers。

如果这一切看起来很多，那确实如此。而且花费也很高——每月可能要 $10K+。不过，放到整体来看，这其实不算多；AWS 的大部分收入来自非常非常大的 enterprise [clients](https://technically.dev/universe/client)。Lyft [每年在 AWS 上 spends $80M](https://www.cnbc.com/2019/03/01/lyft-plans-to-spend-300-million-on-aws-through-2021.html)，而 Netflix [可能 spends 超过 $100M](https://www.intricately.com/articles/netflix-aws-spend#:~:text=Based%20on%20Netflix's%20utilization%20of,allocated%20across%20different%20AWS%20products.)。

截至 2024 年底，AWS 来自 customer contracts 的 committed future revenue 高达 **$177 billion**，long-term contract 的平均期限为 4.1 年。下次你想不通为什么打电话找不到任何 support agents 来聊聊你的 $10 invoice - this is why. It's because you're irrelevant. \[3\] From AWS's most recent 10-K filing: Additionally, we have performance obligations, primarily related to AWS, associated with commitments in customer contracts for future services that have not yet been recognized in our financial statements. For contracts with original terms that exceed one year, those commitments not yet recognized were approximately $ 截至 December 31, 2024 为 177 billion。

## Pricing models 与困惑

Infrastructure as a Service 是一种 commodity business，或者至少非常接近，而这使 pricing 成了这门 business 真正的 driving force，而不只是事后才考虑的东西。事实上，你可以说，对于 AWS 的 IaaS offerings 而言，pricing 其实就是 _整个 product_——能够按 **per use** 付费，而不必提前投入大量 **capex**，正是 public cloud 最初令人兴奋的原因。人们把 business models 的这种变化称为 **shifting your capex**（capital expenditures）**to opex**（operating expenditures）。

了解了这个背景，就很容易理解 AWS 为什么这样 prices 各项服务了。基本上有两种 pricing schemes：

### 1\. 按所用 time 付费

有些 AWS services 按 hour charged，具体 prices 取决于你使用的 resources 有多“big”。最好的例子就是 EC2（[pricing 链接在这里](https://aws.amazon.com/ec2/pricing/on-demand/)），也就是 AWS 的 basic IaaS compute product。配有 1GB [RAM](https://technically.dev/universe/ram-memory) 的 t3.micro instance 每 hour costs $0.0104，配有 2GB RAM 的 t3.small instance 每 hour costs $0.0208，以此类推。一般来说，machine 越 powerful，你付的钱就越多。如果你 shut down 自己的 machine，就不再为它付费。

### 2\. 按所用 resources 付费

有些 AWS services 让你可以选择按 compute 或 storage usage 付费，而不是按 time。DynamoDB 是 AWS 的 managed [NoSQL](https://technically.dev/universe/nosql) database（[pricing 链接在这里](https://aws.amazon.com/dynamodb/pricing/on-demand/)），每 million write requests costs $1.25，每 million read requests costs $0.25。许多 AWS products 都让你可以选择这两种 pricing models，有些甚至还有更古怪的模式。

但事情还不止这些。如果你打算长期使用 AWS（1+ 年），就可以通过承诺在更长一段时间内使用 resources，获得大幅 volume discounts——[称为 Reserved Instances](https://aws.amazon.com/ec2/pricing/reserved-instances/)。这类 commitments 对 AWS 很有价值，因为它让 capacity planning 容易了太多——所以这些 discounts 往往能超过 50%。AWS 最近推出了[一个名为“ Savings Plans”的新 program](https://aws.amazon.com/savingsplans/)（终于有个名字起得贴切了），对这个 model 做了小幅 adjusts。

如果你以前听说过 AWS pricing，很可能是因为它在整个科技圈里的名声几乎垫底——它 opaque、复杂得难以置信，而且总体上一点也不对新手友好。如果你在使用 15 种不同的 AWS services（正如我们在上一节看到的，这一点也不罕见），你就得应付 15 种不同的 pricing models。甚至有[整家公司](https://www.duckbillgroup.com/)的存在，就是为了帮你理解并降低 AWS bill。

是一家与 AWS competing 的 cloud provider，而其 value proposition 的很大一部分是 。如果你觉得以此来 differentiate 很奇怪，那是因为你没在 commodity businesses 工作过——在 IaaS 中，pricing transparency 对 smaller businesses 而言是一个巨大的 selling point。

## 更多 clouds，更多钱

你大概已经听说过，AWS 并不是唯一的 public cloud——而且由于这门 business 的性质，它也不是唯一出色的选择。总体而言，infrastructure as a service 的 landscape 大致 splits 为两个 distinct segments：

### 1\. 为 scale 而打造的 High end

这里指的是 AWS、Google（GCP）和 Microsoft（Azure）。这三家公司都有为自己 building data centers 的丰富经验，然后把这些经验转向了面向公众的 product。而且，这三家 clouds 都受益于各自 parent companies 提供的数十亿美元 cash 支持。[IBM](https://www.ibm.com/cloud)、[Oracle](https://www.oracle.com/cloud/) 和 [Alibaba](https://us.alibabacloud.com/en) 也属于这一类。

AWS 从一开始就完全 dominated 这个 market，但如今局面稍微均衡了一些。许多 startups 和 companies 都很乐意在 GCP 或 Azure 上 run 自己的 infrastructure（比如鄙人）。而且，GCP 和 Azure 都有一些单独的 products 是 market 上最好的——GCP 的 [BigQuery](https://cloud.google.com/bigquery) 通常被认为是市面上最好的 [serverless](https://technically.dev/universe/serverless) data warehouse。

### 2\. 为 small projects 而打造的 Low end

这里指的是 [Hetzner](https://www.hetzner.com/)、[Scaleway](https://www.scaleway.com/en/)、[OVH](https://www.ovh.com/world/)、[Linode](https://www.linode.com/) 和 [Vultr](https://www.vultr.com/)——如果你从没听说过它们，你并不孤单——美国的大多数 developers 可能也没听说过。它们出售非常便宜、非常 barebones 的东西，主要面向 small, personal projects 或 [VPNs](https://technically.dev/universe/vpn)。因为它们不必应付 hyper scale，managing capex 就稍微容易一些，而这些也可以成为不错的 medium margin businesses。

不过，这里面也有不少让人看不下去的事，比如 Linode 的 marketing team 曾以为，比 AWS 更早进入 cloud 领域，就多少能弥补 AWS 把它们的生意抢得他妈一干二净这个事实：

![linode_website](<media/933a242c30487504fb29d4a9ed1489a5079b3985-3675x682.png>)

抱歉了，各位。

这个名单里漏掉的一家 cloud（好吧，是 IaaS cloud）是 [DigitalOcean](https://www.digitalocean.com/)——它们大致处于这两个 segments 的中间。综合来看，DigitalOcean server 通常比那些大型 cloud providers 提供的同等配置略便宜——但这家公司也提供更 advanced 的 products，比如 [Load Balancers](https://www.digitalocean.com/products/load-balancer/)、[Managed Kubernetes](https://www.digitalocean.com/products/kubernetes/) 和 [Managed Databases](https://www.digitalocean.com/products/managed-databases/)。