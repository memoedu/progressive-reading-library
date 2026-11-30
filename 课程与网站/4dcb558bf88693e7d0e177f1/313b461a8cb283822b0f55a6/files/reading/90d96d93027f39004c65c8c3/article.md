# Hashicorp 是做什么的？

Hashicorp 销售 software，帮助 developers 通过 code-based configuration 来 manage 他们的 cloud infrastructure。

## 简而言之（TL;DR）

Hashicorp 销售 [open-core](https://technically.dev/posts/whats-open-source) software，通过 code-based configuration 和 access，**帮助 developers manage 他们的 cloud infrastructure**。

-   [Cloud](https://technically.dev/universe/cloud) infrastructure 正在 **constantly evolving**——较大的组织需要经常 create 和 modify 其 resources 
-   随着组织转向 multi-cloud，且 infrastructure breadth increases，**managing 这些东西变得越来越烦人**
-   Hashicorp 提供一套 **open-core tools**，例如 Terraform 和 Vault，让 developers 更容易完成这一过程
-   这家公司通过**向 large enterprises selling packaged solutions**赚钱（也有少量收入来自 cloud）

Hashicorp 是一个深受 developers 喜爱和尊重（这一点很重要）的品牌。自 2020 年 3 月以 [$5B valuation](https://techcrunch.com/2020/03/16/hashicorp-soars-above-5b-valuation-in-new-175m-venture-round/) 融资，并于 2021 年 12 月 going public 以来，他们不断发展，2024 年的 revenue 达到 $583.1 million。\[1\] 摘自 Hashicorp 最近的 10-K filing：截至 2024 年 1 月 31 日的 fiscal year，即 fiscal 2024；截至 2023 年 1 月 31 日的 fiscal year，即 fiscal 2023；以及截至 2022 年 1 月 31 日的 fiscal year，即 fiscal 2022，我们的 revenue 分别为 $583.1 million、$475.9 million 和 $320.8 million，period-over-period growth 分别为 23% 和 48%。

## Hashicorp 的核心 product：simplifying cloud

你可以把 Hashicorp 看作你的 infrastructure 之上的一个 layer，无论是 cloud 还是其他形式，它都 agnostic 于你实际使用的是谁——Amazon、Google、两者都用、on-prem，随便哪一种。而且，他们帮助 developers 以 simple、scale-friendly 的方式 create 和 manage 这些 infrastructure。他们的 products 涵盖几个 categories——cloud、security、networking 和 apps——能够 abstract 那些 lower level details，让 developers 更容易专注于 building 他们的 apps。

## 为什么 infrastructure 需要 managing

要理解 Hashicorp，我们首先需要了解 manage [cloud infrastructure](https://technically.dev/posts/whats-cloud) 是什么样的，尤其是在较大的公司里。让我们戴上透视眼镜，走进靠墙那片照不到光的桌子堆——他们把 software engineers 安排在那里。

如果你如今正在 cloud [infrastructure](https://technically.dev/universe/infrastructure) 上 running 你的 app(s)（这在一定程度上也适用于 home-grown 的东西），你的团队会遇到 **4 个主要问题**。好吧，不止这些，但本文只谈 4 个。

### 1) Product 过多（Product overload）

[AWS 确实有数百种 products](https://technically.dev/posts/aws-for-the-rest-of-us)，而公司同时使用其中 10 种甚至 20 种，一点也不罕见。引用 Technically 最初那篇关于 AWS 的文章：

> _即使是中等规模的 startups，也经常从一开始就使用 10+ AWS services，而更成熟的企业轻轻松松就能超过 100。假设我们是一家向 tech businesses 销售 technical literacy 和 education software 的 startup（就假设一下）。我们有一个 basic web application，还有一个小小的 _[data warehouse](https://technically.dev/universe/data-warehouse)_，供我们的 Growth Lead 用来 report 公司的 basic _[metrics](https://technically.dev/universe/metric)_。我们可能会使用：[**EC2**](https://aws.amazon.com/ec2/) 来 _[deploy](https://technically.dev/universe/deploy)_ 我们的 _[web app](https://technically.dev/universe/web-app)_，放在几个 _[Docker](https://technically.dev/universe/docker)_ containers 中；[**Lambda**](https://aws.amazon.com/lambda/) 来 process marketing site 上的 form submissions；[**EBS**](https://aws.amazon.com/ebs/) 用于 connected 到我们的 EC2 instance(s) 的 block storage；[**S3**](https://aws.amazon.com/s3/) 来 store app 和 marketing site 的 backups 和 files；[**Route53**](https://aws.amazon.com/route53/) 来 connect 我们的 domain name 与我们的 AWS _[servers](https://technically.dev/universe/server)_；[**RDS**](https://aws.amazon.com/rds/) (Postgres) 作为我们 web app 的 managed _[database](https://technically.dev/universe/database)_；[**Cloudfront**](https://aws.amazon.com/cloudfront/) 作为我们的 CDN，用于 serving assets quickly；[**VPC**](https://aws.amazon.com/vpc/?nc2=h_ql_prod_fs_vpc) 来 isolate 我们的 resources，使其处于 private、secure network 中；[**Backup**](https://aws.amazon.com/backup/?nc2=h_ql_prod_st_bu) 来跨 services back up 我们的 data；[**Redshift**](https://aws.amazon.com/redshift/?whats-new-cards.sort-by=item.additionalFields.postDateTime&whats-new-cards.sort-order=desc) 来 store _[analytics](https://technically.dev/universe/analytics)_ data，作为我们的 _[data warehouse](https://technically.dev/universe/data-warehouse)_。这些还只是你会用到的 AWS products——ecosystem 中还有其他部分，帮助支持这些 product 的使用；有点像把这些东西粘在一起的胶水。_

你可以想象，使用所有这些 products 会变得有点棘手。很难弄清楚什么正在 running、它处于什么 state，以及 spinning up 新的 apps 或 services 时应该使用什么。

### 2) Configuration 地狱

每个 infrastructure product 都有不同的 configurations。你的 EC2 instance 应该位于哪个 region？你的 Lambda function 的 timeout 是多少？你的 EBS instance 的 size 是多少？

这些 configurations 对于 efficient infrastructure setup 至关重要，但 creating 和 maintaining 它们很 complex，这也不难理解。而 AWS console 又出了名地难用，更是雪上加霜。

### 3) Permissions（权限）

当你只是一家有几个 developers 的小公司时，让所有人都拥有你的 infrastructure 的 master access，并没有什么问题。但随着团队壮大，对 access controls 管得太松就可能变得危险——你会希望开始给不同的 developer groups 分配不同的 permission levels。也许你的 platform team 拥有 adjusting 现有 configurations 的 access，而你的 application team 只能 create _新的_ instances。

AWS——以及其他 cloud providers——提供 internal IAM (Identity & Access Management) utilities，但它们也并不特别流畅或容易使用。

### 4) Multi-cloud（多云）

绝大多数 cloud-native enterprises 都在使用多个 cloud providers。至于 multi-cloud 在实践中究竟意味着什么，则超出了本文的范围（你需要做到多大程度的 diversified？），不过，只需知道 large enterprises 在使用来自多个 cloud providers 的 products 就够了。这意味着要用多个 UIs 和 CLIs 来 manage 这些东西，还要面对多个 billing portals，等等。这可不好玩。

## Hashicorp 是你的 infrastructure 之上的一个 layer

这就是 Hashicorp 派上用场的地方。你可以把它看作你的 infrastructure 之上的一个 layer，无论是 cloud 还是其他类型（就像我刚刚在标题里说的那样），它对你实际使用的是谁保持 agnostic——Amazon、Google、两者都用、on-prem，怎样都行。而且，它帮助 developers 以简单、scale-friendly 的方式 create 和 manage 那些 infrastructure。

#### 🚨 当心混淆

“Infrastructure” 可以指很多不同的东西——很多人会把 Hashicorp 本身也称作 infrastructure 的一部分。在本文中，你可以把它理解为任何能让你在其上 run 一个 application 的东西：一个 virtual machine、一个 [Docker container](https://technically.dev/posts/whats-docker-and-what-are-containers)，或这类东西的任意 combination。

我们先快速过一遍（慢跑着过一遍？）Hashicorp 的 core products 的一些 high level descriptions，然后再深入看看其中最受欢迎的那个，名叫 Terraform。而且，与 AWS 不同，Hashicorp 的好心人似乎真的能给他们的 products 起些好名字，我们很喜欢这一点。

![hashicorp cloud platform](<media/b0f741e3da58a52430543a3d339ac4429b65b5aa-2024x698.png>)

#### 😰 别纠结细节

如果你觉得这一节太细，可以随意跳读——这里的内容很多。只要记住，Hashicorp 的目标是成为填补你的 infrastructure 中各种缺口的一站式选择——包括 AWS 及其同类不做的任何事情，还要让它们全都协同工作。

### Infrastructure（基础设施）

这些 products 帮助你 manage 你的 infrastructure primitives。

-   [**Terraform**](https://www.hashicorp.com/products/terraform) – 通过一个易用的 programmatic interface，create、manage 和 destroy 来自任何 provider 的 infrastructure。
-   [**Packer**](https://www.packer.io/) – 用于 building images 的 service，你可以把这些 images 放到 virtual machines 上。
-   [**Vagrant**](https://www.vagrantup.com/) – 算是一种 Docker alternative。这是 Hashicorp 的第一个 product，早在 2010 年就有了。

### Security（安全）

这些 products 帮助你 manage 你的 credentials 和 access controls。

-   [**Vault**](https://www.hashicorp.com/products/vault) – create 和 manage 对 secrets 的 access（[API](https://technically.dev/universe/api) Keys、access tokens 等）。
-   [**Boundary**](https://www.boundaryproject.io/) – 用于 managing [remote](https://technically.dev/universe/remote) access 的 system（比如 [SSH](https://technically.dev/universe/ssh) Keys 或一个 [VPN](https://technically.dev/universe/vpn)）。

### Networking（网络）

[**Consul**](https://www.hashicorp.com/products/consul) 是用于 running 你的 [networking](https://technically.dev/universe/networking) infrastructure 的 server / service——可以把它想成包含你所有不同 infrastructure 的 centralized registry，以及规定它们如何彼此 connect 的 policies。

### Applications（应用程序）

这些 products 帮助 teams 在已有的 infrastructure setups 上 deploy 他们的 apps。

-   [**Nomad**](https://www.hashicorp.com/products/nomad) – 算是一种 [Kubernetes](https://technically.dev/posts/whats-kubernetes) alternative。让你能在一个 infrastructure pool 上 deploy apps，无论它们是 containerized 还是其他形式。
-   [**Waypoint**](https://www.waypointproject.io/) – 对在任何 infrastructure 上 deploying 你的 app 这一过程进行 Automates，比如 [Kubernetes](https://technically.dev/universe/kubernetes) 或 EC2。

\---

上述所有 products 都是 [open source](https://technically.dev/universe/open-source)。但 Hashicorp 确实至少赚到了一些钱，其做法是把其中几个 services packaging 成一种 cloud-based offering，主要面向 enterprises（on-prem）。其中最大的两个是 Terraform 和 Vault，它们在 2024 年贡献了其 revenue 的 88% 以上。\[2\] 以下摘自 Hashicorp 最近的 10-K filing：Terraform 和 Vault 是我们最成熟、拥有 at scale 的 commercial offerings 的 products，占我们 revenues 的大部分，在 fiscal 2024 和 fiscal 2023 分别合计贡献了我们 revenues 的 88% 以上和 85%。

他们的 HashiCorp Cloud Platform (HCP) 现在将 Terraform、Boundary、Consul、Vault 和 Waypoint 作为 fully managed services 提供。\[3\] 以下摘自 Hashicorp 最近的 10-K filing：HCP 是一个 common foundation，用于通过我们的 fully-managed cloud platform，跨 public cloud providers delivering 我们的 products。我们的所有 products 都可以是 self-managed；我们的 Terraform、Boundary、Consul、Vault 和 Waypoint products 均可通过 HCP 以 managed services 的形式使用。——这意味着你不需要 run 自己的 HashiCorp servers。这项 cloud business 正在增长，在 fiscal 2024 创造了 $76.1 million 的 revenue（约占其 total revenue 的 13%）。

## 深入了解：Terraform

为了更好地理解你会用这些 products 做些什么，我们再深入看看 Terraform。它是 Hashicorp 中你在网上最常看到被讨论的部分。Terraform 帮助你 manage infrastructure primitives——比如 virtual machines、[Docker](https://technically.dev/universe/docker) containers、[databases](https://technically.dev/posts/whats-a-relational-database)，实际上几乎什么都行。

### 你为什么会使用 Terraform

如果有以下情况，你可能会使用 Terraform：

-   你在一个 platform team 中，需要 build 一个 interface，让公司里的其他 engineers 能 securely 使用你的 infrastructure
-   你想用一种更简单的方式使用 AWS API
-   你需要一种简单的方式，同时 create / manage / destroy 来自多个 providers 的 infrastructure

这个 product 的适用范围相当广，所以无论是较小还是较大的 teams（以及 companies），你都能找到它的 users。

### Core concepts（核心概念）

你可以使用 Terraform 来 create、manage 和 destroy infrastructure。

-   **Create** – spin up 新的 virtual machines、Docker containers、Kubernetes clusters 等。
-   **Manage** – change machine sizes、regions、rollover clusters 等。
-   **Destroy** – 你可以猜到这个是什么意思

Terraform 的独门秘诀（或者至少其中一部分）是 [**state**](https://www.terraform.io/docs/language/state/index.html) 这个 concept。这个 product 会持续保留一份 log，精确记录你的 active infrastructure 在某个给定 point in time 的样子——这能帮助 developers debug 并 make changes，而不至于 breaking things。你甚至可以 remotely store 那个 state，这也是人们愿意为 Terraform Cloud 付费的部分原因。

### 简短的 example

Terraform 中的一切都从一个 **provider** 开始。你可以使用 Hashicorp 官方的那些，比如 AWS provider，但还有数百个是由 community 自己 built 的。所有这些都可以通过他们的 [Registry site](https://registry.terraform.io/) 获取。

在我们的 example 中，我们需要的 provider 是 AWS。因此，我们会先 declaring 我们想要使用的 provider 和 resources：

```
terraform {  required_providers {  aws = {    source  = "hashicorp/aws"    version = "~> 2.70"    }  }}
```

然后，我们可能会 add 一个 resource，希望公司里的其他 developers（或我们自己）使用它：

```
resource "aws_instance" "example" {  ami           = "ami-830c94e3"  instance_type = "t2.micro"}
```

这些 properties（AMI 和 Instance Type）是 infinitely configurable 的，而且根据你的 provider，有数百种可供选择。Terraform 的强大之处在于，一旦你在这里 define 了它们，就可以让 users 根据 existing configurations 来 spin up 新的那些。

如果之后我们想 update 这个小 resource 所基于的 machine image，Terraform 会给我们提供一个好用的 change management utility：

```
resource "aws_instance" "example" {ami           = "ami-830c94e3"
```

这只是你能做的事情中的一小部分——[在这里的 docs 中阅读更多内容](https://www.terraform.io/docs/index.html)。