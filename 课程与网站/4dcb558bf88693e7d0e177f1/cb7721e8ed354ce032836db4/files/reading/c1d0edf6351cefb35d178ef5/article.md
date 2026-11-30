# Kubernetes 是什么？

developers 如何将各自的 containers 变成 full fledged、working applications。

Developers 使用 [Kubernetes](https://technically.dev/universe/kubernetes)，将各自的 **individual containers 和 virtual machines** 变成 full fledged、**working applications**。

-   Modern apps 往往由许多各做各事的 containers 组成，而它们**需要 work together**
-   Kubernetes **orchestrates** 这些 containers，并负责向你我这样的用户 **exposing 它们**
-   你大体上可以将 Kubernetes 的“意义”分成三类：**container health**、**networking** 和 **configuration**
-   整个 Kubernetes ecosystem 是 **complicated 且 intense** 的，它并不适合所有人或每个 app

不管这是好是坏，如今，只要是稍微有些 complex 的 software，在 deploying 时，K8s（大家偏爱使用的 acronym）就正成为首选 system。

## 为什么它难以理解

与大多数 software concepts 一样，人们难以理解 Kubernetes，是因为缺少 _background knowledge_——在你能弄懂 K8s 之前，有些其他东西需要先了解。这些东西是（排名不分先后）——[cloud](https://technically.dev/universe/cloud)、[microservices](https://technically.dev/universe/microservices) 和 containers。

#### 🔮 Dependencies：前置知识

如果你还没读过有关 Docker 和 containers 的介绍，那就应该读一读！

这里的 basic idea 是，developers 如今相当普遍地通过 containers，在 public cloud [infrastructure](https://technically.dev/universe/infrastructure) 上 deploying 自己的 apps，而 organizing 这些 containers，让它们 work together，是一件很有挑战的事。

### cloud：云

公司如今不再购买自己的 [servers](https://technically.dev/universe/server)，而是付钱给 [AWS](https://aws.amazon.com/) 等公司，租用 compute 和 storage，按实际使用量每月或每年付费。最常见的 _unit_ 称为 virtual machine（用 AWS 的说法，这通常是一个 [EC2](https://aws.amazon.com/ec2/) instance），它有点像单独一台 computer 或 server。大多数 apps 都由多个这样的 instances 组成，各自做不同的事。

### Microservices：微服务

在过去 10-15 年里，developers 越来越倾向于将自己的 applications splitting up 成 small、易于理解的 units，而不是一大块 code。你可能有一个专门向客户 sending emails 的“service”，一个专门 processing 来自 app 的 [analytics](https://technically.dev/universe/analytics) events，还有一个用于你的 [backend](https://technically.dev/universe/backend) APIs。

### Containers：容器

引用我自己在[最初那篇解释 Docker 和 containers 的文章](https://technically.dev/posts/whats-docker-and-what-are-containers)中的话：

> _Containers 是一种在 _[operating system](https://technically.dev/universe/operating-system)_ 内 **run code in isolated boxes** 的方式；它们有助于避免灾难性的 failures，并为你 set up applications 的方式增添一些 consistency。一种称为 **hypervisor** 的 Special software 允许多个 isolated _[operating systems](https://technically.dev/universe/operating-system)_ 在一台 computer 上 run，而 containers 对 operating systems 也起同样的作用（🤯）Containers 还为 deploying software 提供 **consistent environment**，因此 developers 不必将所有东西 configure 1000 遍。最受欢迎的 container engine 是 _**Docker**_：它是 _[open source](https://technically.dev/universe/open-source)_，而且所有 developers 中有 >30% 在使用它。Containers（以及 _Docker_）催生了一整个令人兴奋的 developer tools 新 ecosystem。你可能听说过 Kubernetes，这位 \*翻看笔记\* container infrastructure 的希腊神。_

请记住，按照 microservices 的理念，applications 通常由 _multiple_ containers 组成。而事情正是从这里开始变得有趣的。

## 为什么 scaling 很难，以及 Kubernetes 从何而来

那么，假设你是一名 developer，一直非常努力地开发这个新的 application，你已经将它 containerized，并 packaged 到一个很不错的 [Docker](https://technically.dev/universe/docker) container 里面。你 log into 自己 powerful 的 AWS server，在 command line 中输入 `docker run`，然后，砰，在 configuring domains 之后，你的 application 就在 `coolsite.com` 上 running 了。你的 Google Analytics 告诉你，每天有 50 个人使用它，你非常满意。但是，[当它 grows 时会发生什么](https://www.youtube.com/watch?v=QJ4fODH6DXI)？

到了某个时候，你的 app 会成功得有些过了头，accessing 它的人太多，那个小小的 Docker container 已经无法 handle。于是，你再次 log into 自己的 AWS server，做两件事：

1.  你 spin up 另一个 Docker container（所以现在有两个了）
2.  你添加一个叫作 load balancer 的东西，它在你的两个 containers 之间 distributes traffic

很好，现在你就可以继续了。但如果出了问题，会怎么样呢？假设你忘了在 code 中添加一个 error handler，导致其中一个 containers 停止 working。作为一名非常谨慎的 developer，你已经 set up alerts，所以会收到一条 Slack 消息，告诉你情况不太对。于是，你再次 log into 自己的 server，restart container #1（第二个没问题），然后就又可以继续了。

但当你需要 upgrade 自己的 app 时，会怎么样呢？当你需要 10 个 containers，而不是 2 个时，又会怎么样呢？当你的 load balancer 上的 load 太大，以至于你需要_另一个_ load balancer 时，会怎么样呢？问题没完没了——big、scaled software 就是如此。所以，你可以安排一名专职 engineer，专门坐在那里等问题发生——但当你的 application 有 15,000 个 containers 时，这种办法实在不太管用。你真正_需要_的是一套 tools，让 creating、managing 和 [scaling](https://technically.dev/universe/scaling) containers 这些工作很容易就能 _automate_。

这正是 Google 在 2000 年代中后期内部遇到的问题。他们当时 operating 的 scale 极其庞大（数十亿 users！），需要确保所有东西始终都能 worked，而且要非常 fast。于是，他们 developed 了一个叫作 [Borg](https://research.google/pubs/pub43438/) 的 system，由它 _automatically_ handled 所有这些烦人的 operational work。最终，他们[在 2014 年将它的一个较新 version 进行了 open sourced](https://blog.risingstack.com/the-history-of-kubernetes/)，并将其命名为 Kubernetes。它是 [open source](https://technically.dev/universe/open-source)，这意味着[你确实可以在 Github 上 read 和 use 这些 code](https://github.com/kubernetes/kubernetes)。

## Kubernetes 实际上做些什么

互联网上的大多数地方都把 Kubernetes 称为“container orchestrator”，仿佛我们身处 Radio City Hall 之类的地方。理解这些事情的最好方式，是看看 Kubernetes 为 developers 执行的 **specific tasks**，而你通常可以把它们分成 3 个 categories。

### Health（健康状况）

Containers 总会遇到 issues——你的 [database](https://technically.dev/universe/database) 可能会 get stuck in a transaction，你可能忘了为某个新的 error type 添加 handler，或者你的 code 可能会 stuck in an infinite loop。发生这种情况时，你需要 **restart** 你的 container，或者 [deploy](https://technically.dev/universe/deploy) 一个新的——Kubernetes 可以为你 automatically 完成这件事。

你也可以用 K8s 来 run **custom health checks**，让它每小时 ping 你的 containers，或者 check 特定的 responses，并在它们 wrong 时采取行动。你可以 [send a request](https://technically.dev/posts/whats-an-api) 到你的 `/users` [endpoint](https://technically.dev/universe/endpoint)，如果 response 是 null，就通知你的团队并 replace 一个 container。

### Networking 与一个“master layer”

Kubernetes 帮助你把 containers <strong>expose 到 public web，通过</strong> [DNS](https://technically.dev/universe/dns)（可以这样想：`yourwebsite.com/api` maps to `api` container），而且，如果有大量 traffic 进入，并且你想把它 distribute 到多个 containers，它也能进行 load balance。

K8s 也会帮助你的 containers access shared resources，比如 cloud storage，因此你不必 individually connect 每一个 container。

#### 🔍 深入了解

shared resource 的一个好例子是 secrets，也就是 developers 对 passwords 和 API keys 的说法。团队通常把它们 store 在 secure 的地方（其中一个热门选择是 Hashicorp Vault），让 services 和 applications 能够 accessed programmatically，而 Kubernetes 则帮助你把它们 connect 到 containers。

### Configuration（配置）

Kubernetes 做的最后一件事——或许也是最 complex、最令人兴奋的一件事——是对你的 infrastructure 进行 automatic configuration。它的工作方式基本如下：

1.  你向 Kubernetes describe 你的 app 应该 _look like_ 什么样——用一个 service 做这个、另一个做那个，等等——这被称为“desired state”
2.  Kubernetes 负责执行——spinning up containers、对它们进行 [networking](https://technically.dev/universe/networking)、running commands、upgrading——以实际达到那个 state

在 K8s ecosystem 中，这些“desired states”使用 [Kubernetes Objects](https://kubernetes.io/docs/concepts/overview/working-with-objects/kubernetes-objects/) 来 organized，这是对某种特定 configuration language 和 system of organization 的花哨称呼。基本上，你需要会说 Kubernetes 的语言，才能利用它提供的能力。

\---

如果这些 features 中有哪一组你没看懂，也没关系——只需记住，K8s 正在处理 deploying containerized applications 时那些令人头疼的 _operational_ 部分——这些事情通常得由 developers manually 完成，或者为此编写 complex [scripts](https://technically.dev/universe/script)。

## Kubernetes 101 入门

值得深入了解这些 Kubernetes Objects 究竟是什么，并对这个 system 如何工作做一个 basic overview。如果你觉得信息太多，或者这里对你来说讲得太深入，尽管跳过这一节。如果你不打算以某种方式使用 K8s，那么这些 concepts 并不十分重要。

如果你是一名 developer，随意翻开 [Kubernetes documentation](https://kubernetes.io/docs/concepts/overview/components/)，你就会发现这张 diagram 正盯着你：

![kubernetes cluster diagram](<media/7f36785564c976d3667af1281a731cf1c637e1ad-1252x585.png>)

我前 (2)7 次看它时都没看懂，所以这里给出一个更简单的版本。Kubernetes system 有 3 个主要部分：**nodes**、**pods** 和 **control plane**。它们有点像是组成了一支 infrastructure 小军队。

#### 😰 别为细节发愁

这些“master groups”中的每一个都包含许多 Kubernetes specific components，还有更多名称和 acronyms。只需关注这个 group 想完成什么；如果以后你真的继续深入，自然会弄清楚那些名称。

### 1) Nodes（节点）

这个很容易理解——一个 node 就是 **single piece of infrastructure**，通常是一个 VM。你可以把它看作一个 server，而由于 Kubernetes 是为 manage _distributed systems_ 而构建的，它也具备 manage _multiple_ servers 的能力。你在每个 node 上 install 几个 Kubernetes components（[kubelets](https://kubernetes.io/docs/concepts/overview/components/#kubelet) 和 [kube-proxies](https://kubernetes.io/docs/concepts/overview/components/#kube-proxy)），这样 system 就能 control 它。

一个 node 就像军队中的一名入伍人员。这个人只是一个 resource（当然不是字面意义上的，只是在这个例子里这么说）——他还没被分配到陆军、海军或空军，也还没被安排到某个具体地点。

### 2) Pods（容器组）

一个 Kubernetes pod 就是一个 **group of containers**（它也可以只有一个 container，这种情况相当常见）。这又把我们带回了“desired state”这个 concept——假设你的“application” pod 应该有 3 个 containers。如果这个 pod 目前有 3 个，其中一个 fails，Kubernetes 就会负责 replacing 它。如果这个 pod 目前有 4 个，其中一个 fails，它可能 _不会_ replace 它，因为它仍处于 desired state。

一个 pod 就像一支部队，比如第 101 空降师，也就是[广受好评的 HBO 迷你剧](https://en.wikipedia.org/wiki/Band_of_Brothers_\(miniseries\))《兄弟连》描写的部队。这是一群有着特定目的的特定人员。

### 3) Control Plane（控制平面）

control plane 是幕后指挥者，负责 **orchestrates** Kubernetes 正在做的所有酷炫事情，比如 scheduling containers，让它们出现和消失，把不同的 pods allocating 到不同的 nodes（想象一下，我们希望把“application” pod 放在我们最 powerful 的 server 上），等等。

control plane 就像军事领导层，既负责战略（我们应该在哪里 allocating 我们的 resources？），也负责实际行动（我们去 allocate 那些 resources 吧）。

## 你需要 Kubernetes 吗？有谁需要吗？

过去几年里，Kubernetes 的受欢迎程度急剧上升。如今，大多数 developers 至少（大概）都听说过它，而且 [13% 的 professional developers 表示他们用过它](https://insights.stackoverflow.com/survey/2020#technology-platforms-professional-developers5)。

![google trends graph](<media/268ced9f2b2976384a744c954c767d8759530dc2-1174x418.png>)

但如果你一直读到这里，大概已经明白，K8s 非常 complicated，而且似乎是面向那些庞大得吓人、需要 maintain 最高 levels 的 performance 的 applications。你理解得没错——这_正是_ Google 内部当初 built Kubernetes 所针对的情况。

K8s documentation 中有一段有趣的文字，将这个 system 与 [PaaS](https://technically.dev/universe/paas)（例如 [Heroku](https://www.heroku.com/)）进行 compares：

> “_Kubernetes 不是一个 traditional、all-inclusive 的 PaaS (Platform as a Service) system。由于 Kubernetes 在 container level 而不是 hardware level 上 operates，它 provides 了一些 PaaS offerings 中常见的 generally applicable features，例如 deployment、scaling、load balancing，并让 users 可以 integrate 他们的 logging、monitoring 和 alerting solutions。不过，Kubernetes 并不是 monolithic，而且这些 default solutions 是 optional 和 pluggable 的。_”

简而言之，虽然 Kubernetes 让 deploy complex containerized applications 变得更容易，但它并不是实现这一点的 simplest way。Heroku 或 [DigitalOcean 的新 App Platform](https://www.digitalocean.com/products/app-platform/) 也能让你在 load balancer 后面 deploy Docker containers。和所有 software 一样，凡事都有 tradeoffs，K8s 的 power 也伴随着 complexity 和 steep learning curve。

这是 open source software 中反复上演的故事——像 Google 这样的公司在非常 specific constraints 下 develops 一个 internal system，然后将它 releases 给全世界（Kubernetes 是在 2014 年）。而人们忽视那些 specific constraints，觉得自己需要使用它，最后[反而因此把一切都弄得更复杂](https://blog.bradfieldcs.com/you-are-not-google-84912cf44afb)。所以，你真的需要 Kubernetes 吗？

一般来说，答案是不需要。如果你在 running 一个 blog，你不需要 Kubernetes。如果你在做一个有几千名 users 的 side project，你不需要 Kubernetes。如果你在 deploying 一个 simple website，你不需要 Kubernetes。世界上大多数 largest、最 complex 的 applications，即使没有 Kubernetes，也照样运行得很好。

随着时间推移，关于 apps 什么时候需要这样的东西、什么时候不需要，应该会逐渐形成更清晰的社会共识。与此同时，一个完整的 ecosystem 正围绕这项 technology 发展起来：

-   主要 cloud providers 提供的 Managed Kubernetes services：[EKS](https://aws.amazon.com/eks/) (AWS)、[GKE](https://cloud.google.com/kubernetes-engine) (GCP)、[AKS](https://azure.microsoft.com/en-us/services/kubernetes-service/#:~:text=Azure%20Kubernetes%20Service%20\(AKS\)%20offers,and%20scale%20applications%20with%20confidence.) (Azure)，甚至还有 [DigitalOcean](https://www.digitalocean.com/products/kubernetes/)
-   为在 Kubernetes 上 running 的 MySQL 等 databases 提供的 Managed services（例如 [Planetscale](https://www.planetscale.com/)）
-   针对 Kubernetes 的 Monitoring 和 observability（例如 [Grafana](https://grafana.com/grafana/dashboards/315) 和 [Datadog](https://www.datadoghq.com/blog/monitoring-kubernetes-with-datadog/)）

最后——如果你也好奇——这里有 [Kubernetes 这个名字背后的故事](https://www.geekwire.com/2016/ever-come-kooky-kubernetes-name-heptio/#:~:text=They%20also%20explained%20the%20origin,Hmm.)。

## 延伸阅读

-   Writers across the web have struggled to explain Kubernetes in an accessible way, and [this post’s approach](https://enterprisersproject.com/article/2017/10/how-explain-kubernetes-plain-english) is to aggregate explanations from different engineers in the industry
-   The New Stack has [an e-book](https://thenewstack.io/ebooks/kubernetes/state-of-kubernetes-ecosystem-second-edition-2020/) that talks about the K8s ecosystem and some key open source projects

_(Thanks to Jake Cooper for feedback and additions)_