# PMs 应了解的关于 engineering 的 5 件最重要的事

这些 Engineering 和 code basics，能让你成为更好共事的 PM。

关于 product managers 应该有多 technically minded，一直存在争论。一方面，理解你的 developers、他们的 process 和他们的工作，是 effectively shipping products 不可或缺的一部分。另一方面，你不想越俎代庖，干涉 engineers 的工作，而且过于深入 codebase 也不是善用时间的方式。不过，有一点我们都能同意：扎实的 technical knowledge foundation 意味着更 effective 的 PM。因此，本着这一想法，本文将介绍 PMs 应了解的五件最重要的 technical 事项。

如果你不理解这里的某些 ideas，没关系！你与 engineers 共事得越多（也越肯下功夫），就越能得心应手。当然，每家公司都不同；有些公司只招聘 super-technical PMs，另一些则更喜欢 generalists，甚至是 design-focused 的人。但无论如何，你理解得越多，就能做得越好。

## 1\. 你公司的 tech stack

<strong>需要了解什么：</strong>你公司的 app、site 和 infrastructure 使用哪些 technologies。例如，[Technically.dev](https://technically.dev/) 是用 [React](https://technically.dev/universe/react) 和 Next.js 来 built 的，deployed 在 Vercel 上，并以 HTML、CSS 和 JavaScript 来 written。

CompanyAppLanguagesInfrastructureAirbnbReact, Rails, MySQL, RedisJS, RubyAWSFigmaReact, Node, Postgres, RedisJS, RubyAWSSpotifyElectron, Postgres, CassandraPython, C++, JSAWSSlackReact, Node, MySQL, RedisTypeScriptAWSSegmentNode, MongoDB, RedisJSAWSShopifyReact, Rails, MySQL, RedisJS, Python, GoGCPStitch FixBootstrap, RailsRubyHeroku
公司、应用、语言与基础设施：Airbnb、Figma、Spotify、Slack、Segment、Shopify 和 Stitch Fix 所用的技术如上所列。

_（Data 来自 [**Stackshare**](https://stackshare.io/)）_

<strong>为什么重要：</strong>programming languages、frameworks 和 infrastructure 的选择，都伴随着重要的 trade-offs，它们会影响一个 project 究竟只需几小时，还是要花几周。如果你使用的是 [NoSQL database](https://technically.dev/universe/nosql)，那么在 adding 新的 features 时，可以跳过 migrations，但可能遇到 data quality issues。如果 stack 的某些部分是 legacy，你可能会想避开涉及它们的 projects。不过，从更偏 qualitatively 的角度看，讲 engineers 的语言有助于建立信任，并改善沟通。

<strong>如何了解：</strong>尽可能自己摸索，然后直接问你的团队。

首先，看看你公司的 GitHub repositories。你应该能看到里面有哪些 programming languages，以及与 app 所依赖的 frameworks 有关的 files 或 notes。下面是 [Supabase’s main repo](https://github.com/supabase/supabase) 的一张 screenshot，Supabase 是一个 [open source](https://technically.dev/universe/open-source) 的 Firebase 竞争对手。注意 GitHub 如何告诉你 code 是用哪些 languages 写的（在右下角）：

![supabase readme](<media/0354d2c33bd79902091ef0dd95fde2b686e3cfb1-2048x915.png>)

除了 languages，团队的 project structure 也可能表明他们正在使用哪些 frameworks。如果你看到某些 files 以 `.next` 作为前缀，你的团队很可能在使用 NextJS。如果你在任何 files 中看到 `import { useState } from ‘React’`，你的团队很可能在使用 React。通读 code files 不太有趣，也不是最值得你花时间的事，但稍微看几份至少能让你有些基础认识。

自己摸索一番、让他们刮目相看之后，直接找一位 developers 问问就好。

## 2\. codebase 中的 Sensitive points

<strong>需要了解什么：</strong>codebase 中哪些部分——无论是 logical 还是 procedural——是 tangled、sensitive，或由于其他原因而难以处理的。

<strong>为什么重要：</strong>知道 app 中哪些部分最难处理，可以帮助你更 effectively 地 plan，并避免 project delays。如果 updating marketing site copy 要花几天，因为 [Gatsby](https://www.gatsbyjs.com/)（一个流行的 JS [framework](https://technically.dev/universe/framework)）需要通过 re-[deploy](https://technically.dev/universe/deploy) 来 change content，你可能会对这项工作 de-prioritize，转而做一些能更快推进的事。作为 PM，你对此也许没有多少能 _做_ 的事，但掌握这类知识很有用，也能帮助你更 effectively 地 allocate resources。

<strong>如何了解：</strong>与其他 PMs 聊聊那些进展出乎意料地快或慢的 projects。举个我自己的例子：做了一些 improving onboarding experience 的工作后，我对进展如此缓慢感到沮丧。后来我才了解到，我们 codebase 中处理 onboarding 的那一部分 poorly organized，而且很难 test locally。这就说得通了！当然，也要问问你的 engineers；他们比谁都清楚。

## 3\. build 和 deploy 的 process

<strong>需要了解什么：</strong>你的 app 如何被 built 并 deployed 给 users，哪些环节是 manual 的，哪些是 automated 的，以及通常需要多长时间。

<strong>为什么重要：</strong>Writing code 只是成功了一半——你还需要通过将 changes deploying 到 [production](https://technically.dev/universe/production)，把它交到 users 手中。较大的 teams 和更 complex 的 apps 可能有持续数天的 deployment processes，这可能使 projects 延误，并增加 lead time。了解这些 pressure points，也能帮助你更 effectively 地 batch features，并理解什么时候值得做什么。

一个很好的例子是，你的公司如何 distributes [cloud](https://technically.dev/universe/cloud) builds 与 on-premise builds。如果将 software 的较新 versions 交付给 on-premise customers 需要一段时间，那么作为 PM，你可以尝试在更紧凑的 timeline 内 batch 几个 features，以便团队将它们 bundle 在一起，作为 single release。对于 copy changes 这类小 updates，如果 release process 很简单，你可能会放心地自己动手；但如果 deploys 耗时较长，你可能会安排它们与另一位 PM 的 release 一起进行。

<strong>如何了解：</strong>问问你的 developers，但在此之前，你也可以先做些功课，看看已经 merged 的 [pull requests](https://technically.dev/universe/pull-request)（PRs），以及 GitHub checks（或你的 [version control](https://technically.dev/universe/version-control) system 所用的其他工具）针对 builds 会 run 什么。下面是 Supabase 的一个例子；这个团队看起来正在使用 [Vercel](https://vercel.com/) 来 deploy app，因为 Vercel bot 在 PR 上发表了带有 deploy previews 链接的评论。

![git pull request](<media/9e0b05488967e008fd4be529c1538bcd4fdfbd1c-1999x1015.png>)

知道这一点很有用——对 Vercel 做些了解之后，你可能会访问它的 site，并了解到它的 product 能让 deploys 变得 quick 而 easy，通常不到 5 minutes。日后，当你想知道能否在截止时间前完成那次 copy change，或者请 engineer 做一次 quick change 会不会太麻烦时，这些信息就可能派上用场。要在 GitHub 中找到团队 repositories 上的 open PRs，只需进入 repository，点击“Pull Requests”tab，再点击其中任意一个。

如果你的 app 也有将其 deploy 在 on-premise 的 customers，你就需要了解 upgrades 如何运作（customers 会 automatically 获得它们吗？团队建议多久 updating 一次？）、它们落后 cloud 多少，以及 one-off builds 有多 difficult。

## 4\. 如何 contribute code

<strong>需要了解什么：</strong>如何 make code changes 和 open a PR，尤其是针对 small、self-contained changes，例如 updating copy 或 changing colors。

<strong>为什么重要：</strong>出色的 products 有出色的 copy，而且你不应该非得依赖你的 engineers 来 fix typos。能够自己 make small changes，无论是 copy，还是 fixing 一个有问题的 border radius（通常是 [frontend](https://technically.dev/universe/frontend) 方面的事情），都会让更 polished 的 products 更快地 shipped。不过，不要贪多嚼不烂；把你 contribute 的 code 限制在较小的、与 copy 或 design 相关的 tweaks 上，会为你赢得好感。

<strong>如何了解：</strong>刚开始时，和团队里你最喜欢的 engineer 坐下来，请对方带你走一遍如何 contribute code。这个过程大概\_ 会\_是这样：在本地 cloning 你的 app 的 repository，在本地 running 它，making a fix 并 committing 你的 changes，然后在 GitHub 中 opening a PR。你甚至可以偷个懒，直接在 GitHub 中 edit 一些 code，只要它是 low-risk 的（比如这个 markdown file）：

![github readme](<media/7829f772f80038bbf43c77e85f7e950eee1028b6-2048x1394.png>)

学习如何 code 显然超出了这篇文章的范围。就我个人而言，我最初是通过学习大学里一门 Python 课的 slides 入门的（我当时_并没有_选那门课），之后通过 [Codecademy](https://www.codecademy.com/) 温习巩固，后来在职业生涯中利用业余时间 building full-stack apps。如果你的目标是达到能上手做点事情的程度，就专注于团队的 primary programming language，并和一位 developer 一起设定一个合理的目标。也许是 updating 网站上的 copy，或者其他简单的事情。最难的部分往往不是 code 本身，而是围绕 code 的 process，例如 handling version control 和 [CI](https://technically.dev/universe/continuous-integration-ci)（continuous [integration](https://technically.dev/universe/integration)）。

## 5\. Technical basics 101：技术基础入门

<strong>需要了解什么：</strong>除了公司的 codebase，你还需要基本了解 apps、data 和 [infrastructure](https://technically.dev/universe/infrastructure) 如何 work。除了能够 code，在 conceptual 层面理解哪些 pieces 共同用于 build applications，也是基本要求。

<strong>为什么重要：</strong>如果没有恰当的 technical foundation，你的 developers 告诉你的许多事情听起来都会完全不知所云。而且，无论你是否知道如何 code，你都会想知道，当 developer 说他们能把这个 feature 限定为“frontend change only”时，究竟是什么意思。

**如何了解**\_\_:\_\_ 没有比经验更宝贵的老师。现实是，知道如何 code——具体来说，知道如何 build 与公司 stack 相关的 apps——是让自己更 technically literate 的最佳方式。但这需要很长时间，也确实并不适合所有人！好在与此同时，你可以走一些捷径。以下几种对我有用：

1.  **阅读 engineering blogs**

它们有时出乎意料地容易理解，也能让你熟悉 engineers 日常使用的 terms。我喜欢阅读 [Segment 的博客](https://segment.com/blog/engineering/)、[Slack 的博客](https://slack.engineering/)、[Netflix 的博客](https://netflixtechblog.com/)和 [Stitch Fix 的博客](https://multithreaded.stitchfix.com/)。Teams 通常是为了 recruiting 而写这些内容——看看我们 built 了多少酷东西！——但其中仍然可能包含有用的 base knowledge。做到 technically literate，很大程度上在于理解 software 如何在 _in practice_ 中被 used，而这些 blogs 很适合帮助你了解这一点。

2.  **查清所有你不懂的东西**

Technical writing 和口头表达建立在一层又一层的 concepts 之上；你需要从底层开始，才能理解上层。遇到不理解的 terms，要去搜索，而不是一带而过。网上能帮助你在 technically literate 方面从 0 到 1 的优质集中式资源并不多，但许多单独的 concepts 都有实用的讲解。一个不错的例子是 [Duo Security 关于 SAML 的指南](https://duo.com/blog/the-beer-drinkers-guide-to-saml)。只要搜索得足够多，再加上有辨别力的眼光，你就会找到自己喜欢的写作风格。

3.  **找一位公司之外的 developer 朋友**

你很可能在公司之外也有 developer 朋友；请对方喝杯咖啡吧！提前准备一些问题再去。让对方一股脑地把知识灌输给你，通常不会有什么成效，但围绕某个特定主题提出一系列有针对性的问题，可以带来富有收获的交流。例如，我在撰写 newsletter 时，有时会找一位 engineer 朋友聊 30 分钟，以确保自己充分理解正在写的主题。关键是事先做好研究，确保自己能提出好问题。