# JFrog 是做什么的？

JFrog 围绕 DevOps 提供一系列 products 和 services，也就是把你的 software 拿来，向全世界 deploying。

JFrog 围绕 **[DevOps](https://technically.dev/universe/devops)** 提供一系列 products 和 services，也就是把你的 software 拿来，向全世界 deploying。它们最受欢迎的产品线涉及 **package and dependency management**。

-   Software 大多是 **developed locally**（在 personal computer 上），之后再 **deployed remotely** 到一组 powerful servers，在“production”中 run
-   deploying 这些 software 的 process——尤其是随着 teams 使用**越来越多的 **[open source](https://technically.dev/universe/open-source)** packages**——可能变得相当 complex
-   JFrog 提供的 products 会把你的 local software 拿来，为 deployment **get it ready**，**manage** 那些 packages，**scan** 是否存在 security vulnerabilities，以及做其他一些有用的事

Adoption 高得有些夸张，Fortune 100 中居然有整整 82% \[1\] 引自 JFrog 最近的 10-K filing：截至 December 31, 2024，我们的 global customer base 约有 7,300 家 organizations，覆盖所有 industries 和 sizes，其中包括约 82% 的 Fortune 100 organizations。都是它的 customers（说实话，看着有点可疑）。JFrog [在 2020 年 IPOd](https://www.sec.gov/Archives/edgar/data/1800667/000119312520228195/d841831ds1.htm)，2024 年它们 generated 了 $428.5 million 的 revenue，year-over-year 增长 22% \[2\] 引自 JFrog 最近的 10-K filing：在截至 December 31, 2024 和 2023 的年度，我们 generated 的 revenue 分别为 $428.5 million 和 $349.9 million，year-over-year growth rate 为 22%。。所以，它们肯定是找对了方向。

## 回顾：deploying software 和 packages

JFrog 为什么会存在，它们 solve 什么 problems？关键是理解“[DevOps](https://technically.dev/universe/devops)”这个 buzzword，而我在这里就是要解释这个。引用一下 [_DevOps 是什么_](https://technically.dev/posts/whats-devops)那篇文章：

> _要理解为什么 DevOps 这个 concept 最近变得这么受欢迎，你需要理解 software delivery，以及它随着时间发生了怎样的变化。 **→ deliver software 意味着什么**当一个 engineers 团队 builds 一个 application 时，它还只是一堆 code。而那些 code 需要在某个地方 run，users 才能 access 它并从中获得价值。在 development 期间，developers 往往在自己的 personal computers 上 run 那些 code，但这显然不是 scalable 的——所以，当他们准备好把 software 分享给全世界时，就会**把那些 code 放到大型 powerful _**[servers](https://technically.dev/universe/server)<strong>_</strong> 上，让人们通过像 [https://technically.dev](https://technically.dev/) 这样的 domain name 来 access 它。 所以，一般来说，delivering software 就是把你已经 built 的 application 拿来，想办法向所有想使用它的人广泛 distribute。**→ 事情发生了多么大的变化**就在短短 10-15 年前，delivering software 在很大程度上真的是把 software 送到你手里——Microsoft Office 过去会**通过一张 _**[CD](https://technically.dev/universe/continuous-deployment-cd)**_** 寄给你，你直接把它 install 到自己的 computer 上。而且它并不是 web-based 的，所以使用 Excel 或 Powerpoint 不需要 internet access。public _[cloud](https://technically.dev/universe/cloud)_（_AWS_ 之类的）当时还不存在，所以，如果你需要在一两台 server 上 run software，就得真的自己 build 那套 _[infrastructure](https://technically.dev/universe/infrastructure)_，过去这往往需要预先花费数百万美元。因此，software delivery 自然是 bespoke 的，速度也比较慢。但后来，人们开始通过 internet 使用 software，而 public _[clouds](https://technically.dev/universe/cloud)_，比如 [AWS](https://aws.amazon.com/devops/what-is-devops/)，让使用 server 变得便宜又简单，不必自己 build 一个 data center。这**从根本上 changed 了 3 件事**：software 的 scale increased——通常，使用 software 的人比过去多得多。你的 application 确实可能需要 support 数百万 usersInfrastructure 变得更 complicated——对于 stack 的不同 parts，我们正转向越来越 specialized 的 managed infrastructure。一般来说，你不能再只是把 code 扔到一个 box 上，然后就不管了Teams 开始更频繁地 releasing——理念的变化意味着，现在 teams 向 users shipping code changes 的频率可以高达每天多次，这也意味着有多得多的机会把东西弄坏随着这些 fundamental shifts 发生，teams 需要开始 building processes 来 managing 这些事情，并确保它们的 apps 不会不断 break，让 users 失望。而这基本上就是 DevOps——确保你的 app 能 works at scale。_

要理解 JFrog，你还需要知道一件事——**packages**。如今，你使用的几乎所有 software 都是 built on top of 别人编写的现有 code“packages”，其中大多数是 [open source](https://technically.dev/universe/open-source)。几个常见的 examples：

-   [React](https://reactjs.org/)，一个用于 building interactive user interfaces 的 library
-   [Passport](http://www.passportjs.org/)，一个用于在 Node.js apps 中 building [authentication](https://technically.dev/universe/authentication) 的 library
-   [Tensorflow](https://www.tensorflow.org/)，一个用于 building [machine learning](https://technically.dev/universe/machine-learning) models 的 library

如果你在 applications 中使用这样的 packages（与其说如果，不如说当你使用时），它们会帮你节省大量时间，省去许多麻烦——但也会增加 complexity：

1.  **Versioning**——负责 [React](https://technically.dev/universe/react) 的人一直在 updating 和 improving 它。你是用哪个 version build _你的_ software 的？React 的更新 versions 会不会 _break_ 你的 software？你如何处理 upgrades？
2.  **Packaging**——你如何把 React 的 underlying code include 到你的 application 本身中？你是从 web 上 pull 它，还是把它 store 在自己的 servers 上？
3.  **Security**——你使用的 packages 是 secure 的吗？如果发现了 vulnerabilities，你如何 patch 它们？

你也会看到这些 packages 被称为 **dependencies**，因为你的 software 是 dependent on 它们才能 run 的。

#### 🔍 深入了解

如果你听说过 [NPM](https://www.npmjs.com/) 或 [Yarn](https://classic.yarnpkg.com/en/)，它们就是 package managers，它们的存在是为了解决我们上面概述的部分问题。它们会 register 你的 project uses 哪些 packages，将相关内容 tie 到 specific versions，并让你轻松 upgrade。

## JFrog 的 product suite

JFrog provides 一组 integrated products，试图一并解决所有这些 DevOps issues——将你的 software 从 local moving 到 [remote](https://technically.dev/universe/remote)、managing packages，以及 building [CI](https://technically.dev/universe/continuous-integration-ci)/CD pipelines。

![jfrog dev workflow](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/2126d492ada1667808b4e15a/media/2aa4b47da5257eceab077fb6b3c9f531b219eae2-2385x1161.jpg>)

我们来看看其中的几个：

### 1) Artifactory

这是 JFrog 的第一个 product（早在 2009 年！）。在 software 中，**artifact** 这个词指的几乎可以是任何 static group of code（你的 application、一个 package）。Artifactory 让你通过[一个简单的 REST API](https://www.jfrog.com/confluence/display/JFROG/Artifactory+REST+API) 来 upload 你的 code 和 dependencies（你正在使用的 packages），并通过 globally distributed network 将它们 distribute 到你的 servers 或 customers（因此速度很快）。

![artifact logos](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/2126d492ada1667808b4e15a/media/ca16e26546868d9665dfb2f74c2afb07e0d5a861-1280x720.png>)

因此，如果你为自己的 Node app 使用 NPM，并使用 [Helm](https://helm.sh/) 来处理自己的 [Kubernetes](https://technically.dev/universe/kubernetes) setup，Artifactory 就 sits on top of 它们，并与两者 integrates。其 value prop 在于让你把所有 artifacts 放在同一个地方，而不是使用多个 package managers，并担心它们如何协同工作。Gitlab 也 offers [一个类似的 product](https://about.gitlab.com/stages-devops-lifecycle/package/)。

### 2) XRay

XRay 会对你的 artifacts（再说一次，就是你的 code 和 dependencies）进行 scans，以查找 security vulnerabilities 和 compliance issues。

![jfrog xray dashboard](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/2126d492ada1667808b4e15a/media/41d1d779c08d88bb5cf991732f778ff1f851c9da-1920x1013.png>)

Github [也算是在做这件事](https://github.com/features/security)。

### 3) Pipelines

如果你正在使用 [CircleCI](https://circleci.com/) 或 [Azure Pipelines](https://azure.microsoft.com/en-us/services/devops/pipelines/) 之类的工具来 build CI/CD pipelines，你可以改用 JFrog 的 solution，并直接与其 ecosystem 的其余部分 integrate。

![ci pipeline dashboard](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/2126d492ada1667808b4e15a/media/3a2bf85fca5d2f87014cd95a628169ca3f0a3af2-2500x1128.png>)

关于 CI/CD 的更多内容，请看[这里的 Technically 原文](https://technically.dev/posts/whats-cicd)。

### 4) 借助 Qwak AI 的 MLOps

与众多同行一样，JFrog 也正在超越传统的 DevOps，向 AI 领域 expanding。他们现在有一款名为 JFrogML 的 AI product，它（相当笼统地）supports ML lifecycle 的所有 phases，从对 models 进行 [training](https://technically.dev/universe/training)，到对它们 finetuning，再到将它们 deploying 到 [production](https://technically.dev/universe/production)。

这套 feature set 的一部分得到了他们近期 acquisition \[3\] 摘自 JFrog 最新的 10-K filing：我们 released 了对 JFrog Advanced Security 的重大 enhancements，包括 JFrog Runtime Security；还通过 acquisition Qwak AI, Ltd. (Qwak)，将其作为我们 JFrog ML offering 的 foundational technology，大幅 expanded 了我们的 MLOps functionality。 [Qwak AI](https://investors.jfrog.com/news/news-details/2024/JFrog-to-Acquire-Qwak-AI-to-Streamline-AI-Models-from-Development-to-Production/default.aspx)（难听的名字总爱凑在一起）的支持，以 build out 他们的 Machine Learning operations (MLOps) capabilities。说白了，这意味着他们将能够帮助 companies 更轻松地将 ML models [deploy](https://technically.dev/universe/deploy) 到 production。别忘了，市面上大约有 1,000 种用于 productionizing ML 的 options，其中许多很可能比 JFrog 的 option 更好；但它们都没有 integrated 到 JFrog product 中，而这正是现有 JFrog customers 最关心的。

\--

JFrog product suite 还有很多其他内容，例如 [Distribution](https://jfrog.com/distribution/)、[Mission Control](https://jfrog.com/mission-control/)，以及一个 [Container Registry](https://jfrog.com/container-registry/)。这些 individual products 很少有单独使用就有意义的，而且每一个在市场上都有很有竞争力的 alternatives。但 JFrog 的 marketing 和 product strategy 完全围绕着 **[integration](https://technically.dev/universe/integration)**——将这些 products _全部_结合使用，会比各自单独使用带来强大得多的体验。留意他们的 website copy：

> _Universal package repository、SecOps、CI/CD 和 software _[distribution](https://technically.dev/universe/distribution)_，全都集于一个 platform。_

> _探索 end-to-end DevOps platform 的力量。_

重点全在于“platform”，以及它如何做到“end-to-end”。

## 延伸阅读

-   [The JFrog S-1](https://www.sec.gov/Archives/edgar/data/1800667/000119312520228195/d841831ds1.htm) has good contextual information on how they view the business, and more financial info
-   [Gitlab](https://about.gitlab.com/) has a [feature comparison](https://about.gitlab.com/devops-tools/jfrog-vs-gitlab/) between them and JFrog on their site (notice how similar the marketing is)