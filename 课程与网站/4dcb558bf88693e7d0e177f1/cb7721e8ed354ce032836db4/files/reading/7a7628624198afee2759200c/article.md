# Docker 是什么，containers 又是什么？

Containers 帮助 developers 在 isolated boxes 中 run code，让它每次都以相同的方式工作。

## 简要概述（TL;DR）

Containers 是一种在 [operating system](https://technically.dev/universe/operating-system) 内的 isolated boxes 中 run code 的方式；它们有助于避免灾难性的 failures，并为你 set up applications 的方式增加一些 consistency。

-   一种称为 **hypervisor** 的特殊 software 允许多个 isolated operating systems 在一台 computer 上 run，而 containers 对 operating systems 所做的也是同样的事（🤯）
-   Containers 还为 deploying software 提供了 **consistent environment**，因此 developers 不必把所有东西 configure 1000 次
-   最受欢迎的 container engine 是 [Docker](https://technically.dev/universe/docker)：它是 [open source](https://technically.dev/universe/open-source)，而且在所有 developers 中，[used by >30%](https://insights.stackoverflow.com/survey/2019)

Containers（以及 Docker）催生了一个全新的 ecosystem，其中有令人兴奋的 developer tools。你可能听说过 [Kubernetes](https://technically.dev/universe/kubernetes)，也就是 container infrastructure 的\*翻看笔记\*希腊之神。我们不会在这篇文章中介绍它，但它也与 Docker 有关。不用说，理解这些 container 小家伙，是理解现代 software 的一个非常重要的部分。

## 保持社交距离，不过是针对你糟糕的 code

要理解 Docker，你需要先理解 virtual machines。

我为 Technically 写的第一篇文章讲的是 [cloud](https://technically.dev/posts/whats-cloud)，以及公司如何在租来的大型 [servers](https://technically.dev/universe/server) 上 run 自己的 software，而不是自己 building 那些 [infrastructure](https://technically.dev/universe/infrastructure)。这个 cloud 最大的 provider，也就是 AWS，今年的收入[有望](https://www.cnbc.com/2020/04/30/aws-earnings-q1-2020.html)超过 $40B（！），而这一切都要归功于一项 technology：**hypervisor**。hypervisor 允许 AWS 在一台 server 上 run 来自_多个不同的人_的 code，而不是给每个人各分配一台；这是一种具有变革意义的构建方式。但这为什么重要？又为什么难以做到？

software 有一个棘手的事实：**你的 code 会 fail**，而且会引发问题。即使是那些难得一见的 10x engineers，也永远无法完全预料到_一切_（比如 server environments，不过稍后再说）。而当你的 code fails 时，它可能会在你的 operating system 上搞出一堆烂摊子；如果你曾因为一个 malfunctioning application 把整个 OS 都 froze 了，而不得不 restart 你的 computer，那你可以在心里举个手。

![virtualization diagram](<media/2a746cc35942a9e40d29fc62cb4a47e84fee58b3-1058x1244.jpg>)

如果你想尽可能把更多人的 code 塞进一台 server（AWS 就是这么做的），你就需要解决这个 error 问题；你不能让一家公司的 code 把其他所有人的 code 都 take down。Hypervisors 让你能够把一台 server（一台 computer）split 成多个 self contained 的“boxes”，每个都有 individual operating systems 和 infrastructure（CPUs、[RAM](https://technically.dev/universe/ram-memory)、storage）。这些被称为 **virtual machines**（简称 VMs），而这就是你使用 [AWS EC2](https://technically.dev/posts/aws-for-the-rest-of-us) 时得到的东西。

#### ⛓️ 相关概念（Related concepts）

Virtual machines 是 cloud 的入门基础，大多数使用 public cloud 的公司很可能都在以某种形式使用它们。但不只是这些公司：AWS（以及 GCP 和 Azure）的许多更 advanced 的 products，底层也都是 built on top of virtual machines 的。Virtualization 过去是、现在也仍然是一项相当重要的进展。

既然你现在（希望如此）已经理解了 isolation 这个 concept，以及 virtualization（“creating virtual machines”）如何帮助实现它，那么 containers 就是这个 concept 的一种 simple、自然的 extension。hypervisors 的问题在于，它们全都 run _各自的 [operating systems](https://technically.dev/posts/whats-an-operating-system)_，而这些 operating systems 从头 start 需要很长时间——containers 则让你可以在_一个 operating system_ 上 run 多个 isolated environments。那个 operating system 可以是 virtual 的（位于某处的一台 server 上），甚至也可以在你的 laptop 上。因此，当你在一台 public cloud server 上 run containers 时，你基本上是在做 isolation2——在一个“boxed” virtual machine 之上，再放一个“boxed” container。🤯

![virtualization containerization](<media/8ceef11efebe7c788286e8dc170d200c04624e37-1364x1039.jpg>)

最重要的是：由于多个 containers 可以在单个 operating system 上 run，它们 spin up 起来要快得_多_。

## Developer environments 糟透了

Isolation 并不是 containers 带来的唯一好处。一个_不断_困扰 developers 的问题，是他们的 code 所 runs 的 **environment**。Code 有许多 dependencies：

-   [Libraries and frameworks](https://read.technically.dev/p/ask-technically-5)（库与框架） 
-   Environment variables（环境变量）
-   Language versions（语言版本）
-   对 data 和 plugins 的 Access
-   services 之间的 [Networking](https://technically.dev/universe/networking)

所有这些（还不止这些！）共同构成了你的 environment。每当你 install 或 upgrade 一个新的 package、switch 到一个 language version，或允许 configure 一个通向 [database](https://technically.dev/universe/database) 的 connection 时，你都在 changing 你的 environment。

#### 😰 不必纠结细节

如果你不确定其中某个列表项是什么意思，不必担心。它们都是 code 或与 code 相关的 configurations，会 impact 你的 code 在某个给定 environment 中如何 runs。

对于 developers，典型的 workflow 是先 **develop locally**，然后 ****[deploy](https://technically.dev/universe/deploy)** 到 server**。也就是说，你会先让 code 在你的 laptop 上正常工作，然后把它放到一台 server 上 run；但那台 server 的 environment 几乎_从来不会_与你的 laptop matching。这就是为什么每当你 deploy 你的 app 时，总有没完没了的 [debugging](https://technically.dev/universe/debugging) 要做。

为了说得更具体一些，来看看我亲自遇到过的几种 errors：

-   在我的 laptop 上用 Python built 的 App uses Python 2，但 server 上 installed 的是 Python 3
-   在我的 laptop 上 built 的 App requires 对我的 database 的 access，但 server 在 connecting 到它时遇到了麻烦
-   在我的 laptop 上 built 的 App 需要 write to `/usr/bin/local` folder，但 server 没有 permission

这些问题糟透了，而且当你 building 和 deploying software 时，它们_总是_会出现。但如果你能在同一个 environment 中 develop _并且_ deploy 你的 code，里面 installed 的东西相同，versions 也相同，那会怎样？Docker 就能让你做到这一点。如果你在自己 computer 上的一个 Docker container 中 build 你的 app，你就可以把_那个 container_——连同你需要的_全部_ dependencies 一起 packaged——deploy 到一台 server 上。

![containers code environment](<media/ca57e1ba71348a1cf72c878daa5239a447c88dad-1486x992.jpg>)

这就像搬家，但把所有家具都保留下来。还有墙纸。

## Docker 101：Docker 入门

Docker 和其他 app 一样：你可以从 [Docker website](https://www.docker.com/) download 它，然后会看到一个带有 preferences 等内容的小 icon。不过，当你在 server 上 running Docker 时，一切都是通过 command line 进行的。我们来看看一些基础内容：

### 1) Docker images：Docker 镜像

Docker container 的基本起点是一个 **image**。image 就像一张蓝图，规定了你希望 containers 是什么样子：一旦你 built 一个 image，就可以从它 create infinite containers，而且它们看起来 exactly the same。Docker image 只是一个 static file，因此很方便 share：Docker 甚至有一个叫作 [Docker Hub](https://hub.docker.com/) 的产品，你可以在那里 host 和 share 你的 container images。

### 2) 这个 Dockerfile

**Dockerfile**（这个名字很贴切）就是你实际 build 一个 Docker image 的方式。它只是一个 text file，里面有一系列 commands，用来告诉 operating system 在你 building 一个 container 时该做什么：install 这个 package 的这个 version、run 这个 [script](https://technically.dev/universe/script)、open 这个 [port](https://technically.dev/universe/port)，等等。常见做法是把别人公开提供的 Docker image 用作 _base_，然后从那里继续 build（这通常叫作“pulling”一个 image）。

### 3) 为了 scale 而 Orchestrating containers - 🤩 Kubernetes 🤩

Docker 和 containers 的 terminology 与 virtual machines 很像：你会对它们进行 spin up 和 spin down。这是因为 containerized architecture 的另一个主要好处是更容易 scale。如果你的 application 正在 growing，并且需要更多 resources，你就可以轻松 spin up 新的 Docker containers。Docker 会负责把它们 networking 在一起，以及其他类似的 low level utilities；但这还只是开始。这就是 [Kubernetes](https://technically.dev/posts/whats-kubernetes) 发挥作用的地方。

Big apps（而且如今，不知为什么，甚至连 small 的也是如此）可以由一堆 Docker containers 组成：一个用于 app，一个用于 database，一个用于 adjacent services，诸如此类。对这个 complex workflow 进行 Orchestrating，并确保恰当的 containers 在恰当的时间 running（而且它们能彼此 talk），是一项艰难的工作，而这（简而言之）就是 Kubernetes 所做的事。Docker 也有 [Swarm](https://docs.docker.com/engine/swarm/)，它承担类似的工作，但 scoped 得更紧。以后的文章会再详细介绍。

## 了解更多

这只是对 containers 的基本介绍。如果你想了解更多，下面有几个可以深入探索的方向：

### 1) Managed services：托管服务

随着 containers 越来越深入 developer workflow，managed services 开始陆续出现。它们会 automate 你 run containers 所需的部分 infrastructure。最好的例子是 [AWS’s ECS](https://aws.amazon.com/ecs/)（elastic container service），它负责 deploying containers，也会承担一些 orchestration tasks。AWS 还提供 [Fargate](https://aws.amazon.com/fargate/)，这是一个用于 deploying containers 的 [serverless](https://technically.dev/universe/serverless) 选项（可以理解为：无需 infrastructure management）。

### 2) Kubernetes 与 orchestration

[Kubernetes](https://technically.dev/posts/whats-kubernetes) _真的_很受欢迎，而且不只是因为我在 Twitter 上讲的那些关于它的笑话；不管是好是坏，它正在成为 modern apps 被 deployed 的（几乎）默认方式之一。Kubernetes，简称 K8s，是一个用起来非常 complicated 的 software，而且很多决定都是出于追逐“闪亮的新玩意儿”。你的基本 [web app](https://technically.dev/universe/web-app) 在 10 年前不需要 Kubernetes，如今大概也不需要。

### 3) Networking 与 volumes

很多“environment”问题归根结底都在于把东西 connecting 在一起。如果你的 data 在一个 container 中，而 main app service 在另一个中，它们就需要恰当的 configuration，才能彼此 talk，同时又不让随便什么人都能进来。Docker 有一整套 [networking layer](https://docs.docker.com/network/) 来负责这件事。

还有一个相关问题——由于 containers 是 ephemeral，systems 需要一种办法来保留重要的 data（如果你在 destroyed containers 时也 destroyed data，那我们就什么都记不住了）。Docker 的 [Volumes](https://docs.docker.com/storage/volumes/) functionality 会帮助 persist 那些 data，让你能够继续使用它们。

### 4) Serverless 与 lightweight virtualization

Containers 正风靡一时，但正如 software 中几乎所有东西一样，总有更新、更酷的东西即将出现。其中之一就是 serverless（相关文章即将推出！）——这是一种 deploying _functions_ 而不是整个 app 的方式，而且完全不必与任何 infrastructure（比如 VMs）打交道。AWS 也正在研发一个名为 [Firecracker](https://aws.amazon.com/blogs/aws/firecracker-lightweight-virtualization-for-serverless-computing/) 的新 lightweight virtualization tool，它有可能改写这整个局面。