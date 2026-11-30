# 什么时候不该 vibe code

我应该自己 ship 某个东西，还是请 engineering 来帮忙？

在 Railway 做 growth experiments 时，我一直在向我们的 web properties 和 content ship changes。

作为一个 technical person，但绝不是 [frontend](https://technically.dev/universe/frontend) engineer，我喜欢尽可能多地 vibe code - 从 growth experiments 到 POCs、internal tooling、新的 designs，不一而足。

这需要平衡，我也一直在琢磨，哪些东西应该尝试自己 build，哪些应该让 engineering team 参与。我们的文化是尽可能独立，同时不给其他团队增加负担。

我最常遇到的 use case 是 shipping 一个新的 landing page。我可以打开 Claude Code（或任何 coding agent），描述这个 page 的目标，然后瞧，我就有了一个 MVP。不过，vibe coded 的 result 也仅此而已：一个 MVP。

于是两难就出现了：我应该自己 ship 它，还是让 engineering 参与？

我发现，要回答这个问题，需要考虑两个因素：**consequences** 和 **ownership**。

## 你 build 它，就由你 own 它

即使每一行 code 都是 coding agent 写的，我仍然 own 最终的 product。无论成功还是失败，都由我 own。

所以我需要考虑：

**当我 shipped 的东西 breaks 时，会发生什么？** internal dashboard 上的一个 formatting bug 很烦人，但在一个 serving 数百万 users 的 live page 上出现 404，就是一次 incident。

你可以把这称为 blast radius。一个 issue 只是给我 + 我的直属团队带来麻烦，还是会波及我们的 users + customers？

**谁 owns making the fix？** 无论谁在凌晨 2 点被 paged，都需要掌握所有 context，才能 fix 底层的 issue。对于大多数 [production](https://technically.dev/universe/production) web [infrastructure](https://technically.dev/universe/infrastructure)，这个人很可能不是身为 marketer 的我。

## 自己 Ship internal tooling

我用 coding agents built 的一些最有用的 tools 并不需要 engineer，因为它们从不 touch production infrastructure。用于 data analysis 或 customer research 的 Internal tools 即使 break，也不需要 immediate fix。

例如，下面的每个 tools，我独自 create 所花的时间都不到 4 小时，甚至还可以通过 deployed 到 Railway，在 web 上 public。它们为我 + 我们的 customer engineers 节省了大量 manual research 时间。

虽然并不完美，internal tools 仍帮助我以远比原本更 automated 的方式 understand behavior 和 solve problems。

这类 tooling 是 internal，并不是 product 的 core part，每周只有几个人使用；如果它 breaks，blast radius 基本上也只是我自己的时间。

我 vibe coded 的 internal tools 有这样几个 examples：

### Template verification tool（模板验证工具）

在接纳一家公司加入 Railway 的 [partner program](https://railway.com/partners) 之前，我们会确保他们有一个 meets 我们 best practices guidelines 的 template。过去，Verifying 这一点需要一位 support engineer 来 launching 这个 template，并对它进行 QAing。

现在，我有一个 [app](https://template-best-practices-production.up.railway.app/)，只需 entering URL，就能 verify templates 是否 meet standards。这让我能够独立完成工作，也让 verification 几乎即时完成。

![](<media/26f7659a37c1286ac54ecbbbba3610db07cadb82-920x2048.png>)

*验证模板结构时的一份输出示例*

### Awareness campaign metrics dashboard（认知推广活动指标仪表盘）

2026 年，Railway 正在优先推动 broad-market awareness。这意味着 sponsorships + brand campaigns。众所周知，这些很难 track，尤其是因为它们依赖我们无法直接 collect 的 metrics，例如 YouTube views。我 built 了一个 dashboard，可以在其中 enter 我们 sponsor 的 YouTube videos 和 OSS tools 的 links，并借助 Youtube [API](https://technically.dev/universe/api) 和 public `npm` data，将它们的 engagement metrics 和 release dates map 到我们的 growth metrics 上，以 view correlation。

![](<media/dd678ab32f0d1df4311143b4f66a06aa7ce5d3a5-2048x1243.png>)

*将 Railway 的增长与我们资助的开源项目的增长放在一起比较*

### Content quality checker app（内容质量检查应用）

Community 对我们来说至关重要 - 这就是我们投入 [affiliate program](https://railway.com/affiliate-program)，以 reward 那些分享 Railway 的 users 的原因。

作为一次探索，我研究了为 user-generated content automate monetary rewards（我们称之为 bounties）会是什么样。

这个 app takes 一个 link 或 plain text，并根据一组 criteria audits 其 content，以 check authenticity 和 accuracy。_注意：这还不是 live，纯粹是一个 POC。_

![](<media/61b06e9fe2cfd82be21c0213d9952e4d83402c80-1616x1422.png>)

*通过程序审核用户生成的内容*

Claude Code 彻底改变了我的 workstream - 只需投入几个小时，vibe coding 一个能帮助我完成核心工作的 tool，我就能做出更 informed 的 decisions，同时减少新想法给相邻团队带来的负担。

### 什么时候你需要 engineering

回到 vibe coding 那个 landing page 的情境。

如果它不只是一个 landing page，而是 site 中一个全新的 section，位于一个新的 subdomain，并且有新的 structure，会怎样？这就让事情更 complex 了一些。

我需要考虑：

**Traffic 和 scale。** 如果 site 达到 1M daily users，会发生什么？在 Railway，我们的 website infrastructure 由 engineering team maintained - 因此，我们已经具备 load handling、caching、CDN configuration 和 graceful degradation。作为 marketer，这些并不是我想 setup 或 own 的事情。

**Security。** 如果 page collects user data 或 touches payments，这一点尤其重要。即便是 simple landing pages，也可能遭受 attacks。例如，我绝不会 vibe code 任何与我们的 Stripe [integration](https://technically.dev/universe/integration) 有关的东西。

**Defensive thinking。** 我曾发现过一个棘手的 bug：一个 marketing page 上的所有 buttons 都 broke 了，因为我们从 capital case 切换到了 sentence case，但 button paths 被 hardcoded 为 capital case。engineer 或许会通过 defensive programming 发现这一点，但 coding agent 没有。

**Monitoring。** 任何 user-facing 的东西都应该配备 tests 和 checks，这样如果出现 issue，我就能比我们的 users 更早知道。

所有这些 combine 在一起，form 底层的 **engineering system**。

只要可能，我都更愿意在 engineering team 已经 set up 的现有 systems 内 ship，而不是自己 adding 新的 systems。这让我可以 iterate quickly，同时把 ownership 留给 engineers。

下面是几个我能在现有 engineering systems 之上，自己 implement improvements 的 examples：

-   在 September 2025 launching 我们的 partner program 时，Implementing 一个新的 [landing page for partners](https://railway.com/partners)。它使用了现有的 design components、现有的 form integrations 和现有的 web infrastructure。真正新增的只有 URL 和 copy。
-   在 product experience 内 Testing 一个新的 banner，用于 promotes Railway 的 referral program。banner design 已经存在，而针对新 users 的 [GraphQL](https://technically.dev/universe/graphql) [query](https://technically.dev/universe/query) 也已经 exposed 给 frontend，以便只向 users 的一个 subset show 它。

![](<media/89b2b649c217ad431f3b7c68df34e8bafa2d427d-2048x1620.png>)

*Railway 的合作伙伴页面，大部分由我用 Vibe Coding 做成。*

这里的关键 insight 是：虽然我绝不是 frontend 或 design engineer，但我可以在 website 和 product 内自行开展 visual 和 copy-based 的 growth experiments，而不 introducing 新的 infrastructure complexity。

## 我如何选择何时 vibe code

non-engineers 借助 agents 进行 code changes（我的情况是对 web properties 进行修改），有适合的时间和场合。对我们许多人来说，现在就是时候，所以让我们选好场合。

**从你 own end to end 的 tasks 开始**。如果你 own 其 outcome，并掌握所需的任何 fixes 的全部 context，coding agents 就能让我们 ship 那些我们没有 skillset 或时间手动完成的东西。Research、internal tools 和 analysis 都属于这一类。

**对于 frontend (web) work，要 separate ownership**。Engineering 负责 maintains 这些 systems，non-engineers 在这些 systems 之上 build，并接受 review。关键问题不是“我能否 build 这个 page”，而是“这个 page 将依托的 system 是否已经 exist”。

**Engineering-heavy work**，比如实际的 product implementation，应该由 engineers 来 owned。Non-engineers 或许可以 implement MVPs，以 illustrate strategy 和 vision，但归根结底，user-facing 的 stakes 要求 production system 中具备 engineering rigor。

coding agents 所 facilitated 的最大变化，是 handoff 发生的位置。

Non-engineers（从事 marketing、growth、dev rel、product 等工作的人）如今拥有的 leverage 远比一年前多。但要让我们对 coding agents 的使用能够 sustainable，我们就必须在恰当的 boundaries 内工作，才不会让 engineering 的朋友们在凌晨 2 点被 paged。