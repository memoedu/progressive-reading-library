# GitLab 是做什么的？

一个用于 building 和 deploying software 的 complete platform。

## 简而言之（TL;DR）

GitLab 对 [DevOps](https://technically.dev/posts/whats-devops) 的看法有些不走寻常路：它基本上是一个庞大的 tool，凡是你想做的、与 building 和 deploying software 有关的事情，它都能涵盖。

-   DevOps 在 software 中**几乎无所不包**，从 source control 到 performance monitoring 都涵盖在内
-   过去，teams 一直为 DevOps pipeline 的各个部分使用**不同的 tools**
-   GitLab 用一个面向 DevOps 的 **single platform** 将整个 process 整合在一起
-   **Product lines** 包括 source control、issue tracking、CI/CD 和 monitoring

GitLab 是一家_非常_不走寻常路的公司——除了独特的市场策略，它还完全以 remotely 的方式运作，team members 遍布 60 个国家，公开 [publish 其 internal guidelines](https://about.gitlab.com/company/culture/)，并且是 open source。它还[在 2021 年 IPOd](https://www.cnbc.com/2021/10/14/gitlab-jumps-in-nasdaq-debut-after-pricing-ipo-above-expected-range.html)，如今已拥有超过 50 million registered users，Fortune 100 companies 中超过一半都是其 customers \[1\] 摘自 Gitlab 最近的 10-K filing：我们拥有超过 50 million registered users。——所以，这是一家值得了解的组织。

## 回顾一下：DevOps 是什么？

理解 GitLab 就意味着要理解 [DevOps](https://technically.dev/universe/devops)，好在[最近这篇 Technically 文章](https://technically.dev/posts/whats-devops)谈的正是这个话题。如果你懒得点击，这里就快速回顾一下。

building software 的繁琐 process 中，有很大一部分其实发生在你写出 working code _之后_：对这些 code 进行 testing，确保它能为你的 users 正常 work，然后真正将它交付出去，再对它进行 monitoring，确保它 performing well。这三个部分通常被 categorized 为：

-   [**CI**](https://technically.dev/posts/whats-cicd)，即 Continuous [Integration](https://technically.dev/universe/integration)——frequently testing 你的 code 
-   [**CD**](https://technically.dev/posts/whats-cicd)，即 Continuous Deployment——frequently deploying 你的 code
-   [**APM**](https://technically.dev/posts/what-does-datadog-do)，即 Application Performance Monitoring——留意你的 app 的 performance

想象一下，你是一名 engineer，正在为公司 building 一个新的 feature。你让 code 在自己的 laptop 上 working，并按预期运行。接下来呢？在 users 能拿到它之前，你还剩下两个大步骤。首先，你需要将**那些 code 进行 merge**，并入 codebase 的其余部分，包括从几个 dimensions 对它进行大量 testing，确保它不会 break 任何东西。其次，你需要将 updated codebase 进行 push，交付给 application 的 users。最后，一旦它投入实际使用，你就希望确保它永远 performs well，而且不会 break。

这基本上就是 DevOps，即 shipping software 的 operations。而且它实际上是一个 cycle，因为这个 process 一直在发生：

![devops cycle](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/b03fb1eaa6a83266c142864a/media/ad855b5b5ecc77908070bdb20f31c8a99e703b9e-1450x639.png>)

听到“DevOps”这个词时，有一个常见的“陷阱”——它可能指上述理念的各种变体：一种 philosophy、一系列 tools、一个 process，诸如此类。我们在这里使用的 definition 与 workflows 和 tooling 有关，而这正是理解 GitLab 所需要的那一种。

## GitLab 的 philosophy：一站式服务

理解了这一点，GitLab 是做什么的就很容易明白了——它为 DevOps process 的**每一个 step**提供 tools，从 issue tracking 一直到 monitoring。

通常的情况——至少在中小型公司肯定如此——是这个 DevOps workflow 的每个部分都需要一个不同的 tool。常见的 stack 可能是这样的：

### Issue tracking（问题跟踪）

-   **它是什么**：用于 software engineering 的 project management software。对 bugs 和有待 build 的新 features 进行 Keep track。
-   **公司使用什么**：[JIRA](https://www.atlassian.com/software/jira)、[Linear](https://linear.app/)、[Shortcut](https://shortcut.com/)

### Source control（源代码控制）

-   **它是什么**：为你的 code 提供 [hosting](https://technically.dev/posts/whats-version-control-and-github)，并具备围绕 branching 和 [merging](https://technically.dev/universe/merging) 的 features。
-   **公司使用什么：[GitHub](https://github.com/)、[Bitbucket](https://bitbucket.org/product)**

### CI/CD（持续集成／持续部署）

-   **它是什么**：frequently 且 securely 地对你的 code 进行 [testing 和 deploying](https://technically.dev/posts/whats-cicd)。
-   **公司使用什么：（多得列举不完）[CircleCI](https://circleci.com/)、[Jenkins](https://www.jenkins.io/)、[TravisCI](https://www.travis-ci.com/)、[Harness](https://harness.io/)、[JFrog](https://technically.dev/posts/what-does-jfrog-do) 等。**

### Monitoring（监控）

-   **它是什么**：对你的 app 的 performance 和 scalability 进行 monitoring。
-   **公司使用什么：[Datadog](https://technically.dev/posts/what-does-datadog-do)、[Grafana](https://grafana.com/) 等。**

呼，真不少——而且这还只是 DevOps。虽然针对特定 tasks 使用 purpose-built tools 来 customizing 你的 stack 有其好处，但不难看出，时间一长，这可能会变得烦人：每个 software 都需要各自的 integrations、maintenance 和 billing scheme。

#### 🔍 深入了解

Buying、integrating 和 maintaining software——尤其是 developer tools，尤其是在较大的公司——可能是一件出乎意料地 resource intensive 的事情。Integrating 一个像 Datadog 这样的 tool，需要对 application code 作出 changes，例如[在 Node 中 using tracers](https://docs.datadoghq.com/tracing/setup_overview/setup/nodejs/?tab=containers)。虽然 setup costs 通常发生在前期，但它们可能不容忽视，这也正是 GitLab 的卖点所在。

GitLab 的看法是，你应该在一个、单一的 tool 中完成所有这些事情，以 consolidate 你的 stack。它们[主页](https://about.gitlab.com/)上这张诙谐的 visualization 让这一点变得直观：

![streamlined work process](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/b03fb1eaa6a83266c142864a/media/ffc9a4f8176d14c321daa0e65f469461311fdf0d-2048x1144.png>)

理解了这一点，我们再深入看看它们提供的 products 是什么样的。

## GitLab 的 product lines

GitLab 希望你将它用于一切与 DevOps 有关的事情，从 tracking 你正在做的工作，一直到 monitoring 你的 application 的 performance。我们会介绍其中重要的几项：

### Issue tracking（问题跟踪）

你可以使用 GitLab 来[对你的 software engineering 进行 project manage](https://docs.gitlab.com/ee/user/project/issues/)，就像你会使用 [Jira](https://www.atlassian.com/software/jira) 一样。你想要 build 的每个 feature、需要 fix 的每个 bug，甚至是那些 small cosmetic 的“等有时间再处理”的事情，都会得到一个所谓的 _issue_ 或 _ticket_。如果你听 engineer 说过“从 backlog 中 pick 一个 ticket”，他们指的就是这个。

![gitlab contribution analytics](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/b03fb1eaa6a83266c142864a/media/37729b4d7b100221d7503e47e3c365e17855356b-715x513.png>)

与其他 tools 一样，GitLab 还会在你的 issues 基础上为你提供 [analytics](https://technically.dev/universe/analytics)：事情正在以多快的速度被 built、谁 contributing 得最多，以及诸如此类的情况。

_Alternatives_（替代方案）：Jira, Linear, Shortcut

### Source / version control（源代码／版本控制）

你可以使用 GitLab 来 [manage 你的 code repositories](https://technically.dev/posts/whats-version-control-and-github)，并处理将你团队的 changes 进行 merging 的工作，就像你会使用 [GitHub](https://github.com/) 一样。实际的 application code 被 hosted 在 GitLab 的一个 [server](https://technically.dev/universe/server) 上，而 developers 会将 local copies 进行 pull，放到自己的笔记本电脑上，以 develop 新的 features 或 fix bugs。一旦他们准备好将那些新的 code 进行 merge，你就会使用 GitLab 所称的 [Merge Request feature](https://docs.gitlab.com/ee/user/project/merge_requests/)，它大致 comparable 于 [GitHub pull request](https://docs.github.com/en/github/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)。

![gitlab repository](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/b03fb1eaa6a83266c142864a/media/383cff66adfd9a16931e26b1a5cf8125163a266b-950x692.png>)

_Alternatives_（替代方案）：GitHub, BitBucket

### Package / container registry（软件包／容器注册表）

GitLab 提供了一个 utility，用于 packaging 和 storing 你的 application 所 relies on 的任何 **dependencies**。例如，如果你使用 [React](https://technically.dev/posts/whats-react) built 了你的 web application，你就需要一个地方来 store Facebook 为 build [React](https://technically.dev/universe/react) 而 wrote 的实际 code。大多数 teams 使用像 [npm](https://www.npmjs.com/) 这样的 package manager，但对于更为 mission critical、packages 更大的 applications，teams 会使用像 GitLab 这样的东西来 store 和 host 那些 packages。

![container registry](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/b03fb1eaa6a83266c142864a/media/be1f5b67999c0e75ff4fecc5e03db4f6b927e47d-950x692.png>)

_Alternatives_（替代方案）：[JFrog](https://technically.dev/posts/what-does-jfrog-do), npm

### CI/CD（持续集成／持续部署）

你可以使用 GitLab 来 run 你的 [CI/CD pipelines](https://technically.dev/posts/whats-cicd)。对于 CI，你可能会使用 GitLab 来 run unit tests，以确保在你 create 一个 merge request 时，你的 code 能 operates as intended。对于 CD，你可能会使用 GitLab 来 run 你的 app 的 build steps，并将它 release 给你的 users。

![ci cd pipeline](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/b03fb1eaa6a83266c142864a/media/cca48da9248987d17079c84c453952fd112cb0ad-950x692.png>)

_Alternatives_（替代方案）：CircleCI, Harness, JFrog

### Monitoring（监控）

一旦你把 application 交到 users 手中，就可以使用 GitLab 来 monitor 它的 performance，就像你可能会使用 [Datadog](https://technically.dev/posts/what-does-datadog-do) 一样。Teams 通常会查看与 speed 相关的 [metrics](https://technically.dev/universe/metric)，也就是 [APIs](https://technically.dev/universe/api) 多快能 respond to requests；也会查看 reliability，也就是 requests 有多经常 return successful responses，以及是否有任何 errors 出现得异常频繁。

![response metrics graph](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/b03fb1eaa6a83266c142864a/media/99eea83320ffd5f6b78d130078e5a8dcf74cec32-950x692.png>)

_Alternatives_（替代方案）：[Datadog](https://technically.dev/posts/what-does-datadog-do), Grafana, [Elastic](https://technically.dev/posts/what-does-elastic-do)

### AI-powered development（人工智能驱动的开发）

GitLab 也凭借其 GitLab Duo 的一套 AI features 跟上了 AI 热潮 \[2\] 摘自 Gitlab 最近的 10-K filing：我们已在 GitLab 的各项 services 中 implemented AI capabilities，包括将其作为 GitLab Duo 的一套 AI features 的组成部分。。这些 tools 提供的帮助涵盖从 writing code 到 finding security vulnerabilities 的一切，实质上是给 developers 配备了一个能在整个 DevOps lifecycle 中工作的 AI pair programmer。

例如，他们有一个像 Cursor 或 Windsurf 那样的 code assistant。当 code test fails 或未能按预期进行时，有 AI-assisted root cause analysis。还有一个用于 understanding 你的 code 中的 vulnerabilities 的 AI assistant。这些单独的 products 中，每一个都（很可能）远不如市面上专门的 products（比如针对 vulnerabilities 的 Snyk），但唉，当它们被放到一个 PlAtFoRm 中时，它们的 sum 就 greater than 它们的 parts。而这本来就是 GitLab 的整个 philosophy。

\---

最后，再说几句关于 GitLab 的结束语。这是一家 enterprise company，靠在行动迟缓的大型 companies 中进行 large deployments 来赚钱——超过 50% 的 Fortune 100 companies 都是 GitLab 的 customers \[3\] 摘自 Gitlab 最近的 10-K filing：超过 50% 的 Fortune 100 companies 都是 GitLab 的 customers。。这也就是为什么许多人很难理解他们究竟在做什么。

如果你读 Technically 已经有一段时间，就会熟悉 Technically Sniff Test™——如果一家公司的 website **没有**解释它的 product 是做什么的，那它就是在面向 enterprises。GitLab 在这方面显然也犯了这个毛病。homepage 的大部分内容都在谈论更快的 iteration、business value、transformation 和 innovation cycles（？）。  Documentation 在他们的 navigation 中被 nested 到了两层深的位置。above the fold 的位置宣传着 webcasts（？）和 e-books。这是一家向 executives 而不是 developers 进行 selling 的公司。