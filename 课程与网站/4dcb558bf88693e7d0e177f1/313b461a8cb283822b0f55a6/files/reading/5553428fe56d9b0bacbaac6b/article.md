# 什么是 SOC 2 certification？

Companies 获取 SOC 2 report，是为了向 potential customers 展示自己的 processes 有多么 secure 和 compliant。

## 简而言之（TL;DR）

Companies 获取 SOC 2 report，是为了向 potential customers **展示自己的 processes 有多么 secure 和 compliant**。

-   规模更大的 companies 要求其 vendors（也就是它们向其购买东西的 companies）达到 **high security and compliance standards**
-   **SOC 2** 是由 **third party auditor** 所 issued 的一份 **report**，用于 certifying 你的 company meets 一套 standards
-   大多数 SOC 2 standards relate to 的是 **software best practices**、**company governance** 和 **system security** 之类的内容

随着越来越多 startups 开始专注于 moving up-market 和 selling into enterprises，SOC 2 最近颇受关注——我工作过的几乎每一家 company 都经历过 report process。

## SOC 2 – 为什么需要它

Security certifications 之类的东西并非只适用于巨型 companies——如今，就连小型（真的只有 5 个人的那种）startups 也在考虑 SOC 2。那么，发生了什么变化？

1.  **Startups moving up market**——companies 开始更多地思考，如何在其 lifecycles 中更早地 sell into 规模更大的 organizations（钱都在那里！）。而这些规模更大的 orgs 有更 stringent 的 security requirements。
2.  **Security’s general awareness**——对 security 和 compliance 的 tight requirements 正在向 _down_ market 移动，因为即使是 small to mid sized companies，也要求其 vendors 达到 high standards。

SOC 2 严格来说并不是一种 certification，因为并没有一个 central body 来决定哪些 startups 能获赐荣誉性的“SOC 2 皇冠”。相反，它是一份由 third party auditor 所 issued 的 **report**，用于 verifies：“没错，这家 company 在 security 和 compliance 方面还算过得去。”

#### 🚨 容易混淆，注意

SOC 2 从技术上说有 **two types**——Type I 和 Type II（命名真有创意）。Type I assesses 你在某一 point in time 的 security chops，而 Type II 则在一段更长的时间内这样做（通常为 3 到 12 个月）。通常，companies 会先从 Type I 开始，随后再完成 Type II。

不过，auditors 所关注的 standards _确实_由一个 central body 来 determined——它叫 American Institute of Certified Public Accountants（[AICPA](https://www.aicpa.org/)），我们只能想象，这个组织的人周末一定玩得很疯。

## SOC 2 – 它包含什么

啊，没错，终于到了你一直在等的部分——这个 CeRtIfIcAtIoN 到底意味着什么？auditors 关注的 governance 和 security 基本上分为两个部分：

1.  **Organizational**——例如 performance reviews、maintaining 一个 org chart，以及 security awareness [training](https://technically.dev/universe/training)
2.  **Technical**——例如 running vulnerability scans、对你的 data at rest 进行 encrypting，以及 tracking 你的 software development lifecycle

你的 auditor 会给你一份 itemized list，列出你的 company 需要做的事情，而你的 team 需要向他们提供 proof，证明你们确实在做这些事情。如果你们还没有做（例如，你们尚未为 codebase set up issue tracking），就需要把它们 set up 起来。

![soc2 certification process](<media/b7f3fe87c1466d97bb50e189513e52bee20bafb4-1456x722.jpg>)

如果你好奇 Technically 为什么要介绍 SOC 2（我们_不是_一份 compliance newsletter），那是因为 SOC 2 reports 往往会涉及_大量_ tech 内容。Engineering teams 需要深度参与 reporting process，因为 auditors 要求对 software development process 施加非常 specific 的 controls。举几个 examples：

-   使用 [JIRA](https://www.atlassian.com/software/jira) 或 [Linear](https://linear.app/) 之类的工具，对 software features 和 bugs 进行 Issue tracking
-   针对 releases 的 Change management（例如一个 [Git workflow](https://technically.dev/posts/whats-version-control-and-github)、multiple environments）
-   对 customer data at rest 进行 Encrypting
-   使用 [Datadog](https://technically.dev/posts/what-does-datadog-do) 之类的工具进行 Basic application performance monitoring

在我合作过的、经历了 SOC 2 audits 的 companies 中，通常会有一位 **developer lead** 负责处理其中大部分事情。而且，他们得做大量 manual、颇为烦人的 non-technical 事情，比如四处查找信息、对 settings 拍摄 screenshots 等等。Teams 开始使用 [Secureframe](https://www.secureframe.com/?utm_source=partner&utm_medium=cpm&utm_campaign=technically-041221) 之类的 SaaS 来 automate 这个 process，不过这一点稍后再谈。

如果你有兴趣更深入地了解这里的 technology 部分，我前段时间[在 WorkOS blog 上写过相关内容](https://workos.com/blog/the-developers-guide-to-soc-2-compliance)。

#### 🔍 深入看看

对于规模更大的 companies，SOC 2 reports 的篇幅可能相当大，其 auditors 也往往颇有名气。一个很好的 example 是 Carta 从其 auditor BDO 那里取得的那份 [SOC 2 report](https://drive.google.com/file/d/1gD8BOHzd6ME8h2uZktt_MrTB3UEq7OcW/view?usp=sharing)。

## 如何获得 SOC 2 certified 资格

“audit”这个词很吓人，但取得那份 SOC 2 report 并不一定是场噩梦。Standards 通常非常清楚直接，虽然你需要投入时间，但这是一个 predictable cycle。一般来说，要预留：

-   **3-4 months**，以及几名 core team members 每周相当一部分的时间（借助一个不错的 automation tool，你可以大幅缩短这段时间）
-   **$10-40K**，用于 audit costs
-   **$3-30K**，用于一次 [pen test](https://searchsecurity.techtarget.com/definition/penetration-testing#:~:text=Penetration%20testing%2C%20also%20called%20pen,software%20applications%20or%20performed%20manually.)（并非完全必要，但做了有好处）

换句话说——这是一项不小的 investment，但它会有回报，也不该耗尽你的全部时间。

### 寻找一位 auditor

取得那份难以企及的 report，第一步就是寻找一位可以合作的 auditor。可选的 auditor 真的有成千上万位，这可能让人有些不知所措——做一次简单的 Google search 会有帮助，或者考虑与 [Secureframe](https://www.secureframe.com/?utm_source=partner&utm_medium=cpm&utm_campaign=technically-041221) 这样的 company 合作，它可以帮你接洽经过 vetted 的 auditor network，并通过 in-house compliance team 协助处理细节。

### 与 technology partner 合作

由于 SOC 2 的 tech 部分往往是 audit requirements 中最繁琐、最 specific 的部分，你可以将其中一些部分 outsource 给 [Secureframe](https://www.secureframe.com/?utm_source=partner&utm_medium=cpm&utm_campaign=technically-041221) 或 [Vanta](https://www.vanta.com/) 这样的 companies。它们会 connect 到你的 tech 和 [infrastructure](https://technically.dev/universe/infrastructure)（例如 AWS、Rippling、Github），并对你的 auditors 所要求的部分 process（或 proof）进行 automate。

### 其他 certifications

当你尝试 expand 你的 customer base 时，你会明显发现，SOC 2 只是一个_开始_。规模越来越大的 enterprises 会要求更 specific 的 certifications 和 reports，而且这些 certifications 和 reports 往往是针对 healthcare 或 finance 等领域 specialized 的。下面是几个 examples：

-   [ISO 27001](https://www.iso.org/isoiec-27001-information-security.html)，一种类似 SOC 2 的 standard，在 U.S. 以外很流行
-   [HIPAA compliance](https://www.hhs.gov/hipaa/index.html)，用于 healthcare data
-   [PCI](https://www.pcisecuritystandards.org/)，用于 payments data
-   [CMMC](http://cmmc.com/)，适用于 Department of Defense contractors

\---

> **借助 Secureframe 快速获取你的 SOC 2 report**_（显然，这是一则广告）_Secureframe 帮助 companies 在几周而非几个月内为 SOC 2 和 ISO 27001 做好准备，并能为它们节省 50% 的 audit costs（以及数百小时的时间）。它们会 end-to-end 地处理整个 process——为你联系一位 trusted auditor，对来自你的 vendors 的 audit evidence collection 进行 automate，并由它们的 in-house compliance team 来 manage 你的 reports 和 policies。它们也都非常友善。你可以在[这里](https://www.secureframe.com/?utm_source=partner&utm_medium=cpm&utm_campaign=technically-041221)获取 demo。