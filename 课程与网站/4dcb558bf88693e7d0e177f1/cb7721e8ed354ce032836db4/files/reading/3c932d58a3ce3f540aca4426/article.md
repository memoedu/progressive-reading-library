# 给 vibe coder 的 real coding 指南

作为 vibe coder，你应该知道这些事，让你的 app 真正 work / 不至于挂掉。

于是，你坐下来，vibe coded 了一个你早就想 build 的 app。仿佛变魔术一样，你 prompted 了一个 model（也许是在 [v0](https://technically.dev/posts/how-to-build-apps-with-ai) 这样的 product 中），梦想中的 app 就出现了。显而易见的问题是……接下来呢？你的 app 到底_是_什么？你又怎样确保它 works fast and smooth？

![Two sets of human lungs side by side labeled “Coded app” and “Vibe coded app,” contrasting a clean, healthy version with a dark, unhealthy one.](<media/afc63460f54eceae7d413f296410446fa5f17d20-2048x1149.png>)

这就是给 vibe coder 的 real coding 指南。我会讲一遍你需要了解的、关于你所 build 的 app 的 5 件最重要的事，让你能把它送上月球……或者至少避免 getting hacked。

## 1) 关于 servers 和 cloud 的方方面面：你的 app 正在哪里 running（或者需要在哪里 run）

当你从零开始 build 一个 app 时，需要操心的事情之一就是 **[distribution](https://technically.dev/universe/distribution)**——怎样让它在某处的 [server](https://technically.dev/universe/server) 上 running，好让所有人都能 access 它？如今，大多数 developers 在 building 自己的 apps 时，都采用分为两步的 process：

-   首先，他们 **locally** build 这个 app：也就是在自己的 laptops 或 desktops 上。所有 code 都在你的 computer 上 runs，其他人都无法 access 它。可以把它想成你自己的 sandbox。
-   等 app 准备好，就会被 [deployed](https://technically.dev/universe/deploy) 到 **[cloud](https://technically.dev/universe/cloud)**：也就是租来的大型 servers。users（希望人数很多）通过这些 servers，经由 internet 来 access 这个 app。

这就是 cloud [infrastructure](https://technically.dev/universe/infrastructure) 的世界。你大概听说过其中的巨头——AWS、GCP 和 Azure——甚至可能听说过 Heroku 这样规模较小的 managed service providers。如今，让你的 app 进入 cloud 的办法真有一百万种。重要的是要知道，apps 总得在_某个地方_ run；而你选择在哪里、怎样 run 它们，会对它们如何 perform 产生重大影响。

如果你是用 v0 或 [Lovable](https://lovable.dev/) 这样的东西 built 了一个 app，这一步就已经有人替你处理好了。v0 提供一个一键选项，让你把 app deploy 到 Vercel 的 cloud；你只要点击 deploy，就能得到一个 URL。但如果你用的是 Claude Code、OpenAI Codex，甚至只是普通的 Claude 或 [ChatGPT](https://technically.dev/universe/chatgpt)，要把那个 app 变成所有人都能使用的东西，你可能就需要一些帮助。

developers 喜欢 cloud（而不是购买并 racking 自己的 servers）的众多原因之一，就是 **scale** 非常容易。如果你的 app 获得成功——当然，我们确实都在为此祈祷——它需要的 compute power 和 data storage 都会越来越多。有了如今的 cloud services，做到这一点就像点击一个更大的 server 并付钱一样简单。当然，如果你有朝一日达到疯狂的 giga-scale（像 Meta 或 Google 那样）……事情就会复杂一些。不过，还是一步一步来。

说到 [backends](https://technically.dev/universe/backend)……

## 2) 关于 backends 的基础入门：你的 app 和 data 的 foundation

Websites 差不多就是一堆 text、images 和 colors。相比之下，Apps 就复杂得多了。容我引用一下自己的话，我很乐意这么做：

> _一个 application——比如你正在用来阅读这篇文章的这个——只由两个 parts 构成：一个 [frontend](https://technically.dev/universe/frontend) 和一个 backend。_

> _关于 frontends 和 backends，我想到的最佳类比是一家餐厅。假设你正和好兄弟们度过一个美好的夜晚（当然，已经先拥抱、亲吻过他们了），然后悠然走进你最喜欢的布鲁克林高档餐馆。你体验到的，是与以下几样东西的 interfacing：_

-   _一张漂亮的餐桌，配着舒适的椅子_
-   _送到你桌上的优质食物和饮品_
-   _满足你每一个念头的服务员_

> _太棒了。不过在幕后，要提供这样的体验，需要做大量后勤工作。尤其是，有一整个厨房团队在操心：_

-   _菜单上应该有什么_
-   _怎样始终如一地把每道菜做得完美_
-   _从哪里采购优质食材_
-   _怎样处理和储存这些食材_
-   _食材短缺或变质时该怎么办_

> _作为顾客，你不需要考虑或处理这些事——你与餐厅的“frontend”进行 interface，而“backend”负责确保送到你桌上的食物能让你想留下一条 5 星好评。_

更具体地说，每一个 app backend 都会从一个 [database](https://technically.dev/universe/database) 开始。Databases 是你 store 大多数与你的 app 相关的 data 的地方。每个 app 都会为了不同的事情 uses databases。Gmail 在其中 stores 你的 emails，Twitter 在其中 stores 你的 tweets，Substack 也在其中 stores 你的 posts、likes 和 comments。有 300+ 种不同的 databases，其中许多都是为了非常特定的 use cases 和 apps 类型而 custom built 的。

然后还有你大概听说过的 [APIs](https://technically.dev/universe/api)。它们就像 database 前面的小型免下车服务窗口，帮助 developers 把 database 上的 common operations roll up 成几行 code，而不是一条很长的 [SQL](https://technically.dev/universe/sql) [query](https://technically.dev/universe/query)。有时 developers 甚至会向客户提供 APIs，让他们能 programmatically 使用自己的 apps……不过我扯远了。

![A simple diagram showing inputs going into an API “black box” and outputs coming out, illustrating how APIs process data behind the scenes.](<media/9a048e88a4723e1b10f62b0a2d32856bebd99e87-1476x942.png>)

如今，backends 还有其他负责后勤的 parts。其中之一是 [authentication](https://technically.dev/universe/authentication)：让 users 能够 quickly and securely log into 你的 app。然后还有 **payments**，如今大多数 startups 都会把它们 outsource 给 Stripe。现在，你也越来越可能使用 OpenAI 或 Anthropic 的 LLMs……使用它们同样属于 backend 工作。

Backends 大概是 vibe coders 最需要理解的东西，因为它们决定了你是获得成功，还是 app 真的完全无法 working。如果你是用 v0 这样的东西 built 了 app，就能使用与 Supabase 和 Neon 等 database providers 的 built-in integrations——它们会自动替你处理这些，无须你 create / manage 其他 accounts。但随着你不断 build out 自己的 app，你很可能需要看看引擎盖下面的东西，再多了解一点自己的 database。

## 3) Version control 与对你的 app 进行 safe changes

modern app development 中最被低估的挑战之一，就是_与朋友好好合作_。Startup codebases 会有几十甚至几百名 developers 同时参与工作。如果说的是 Gmail 这样庞大的 app，那就更不用说了；你可能会有几千甚至几万名 developers，同时 editing 同一份 code。这到底是怎么做到的？

简短的答案是 [version control](https://technically.dev/universe/version-control)，而在大多数情况下，更具体地说就是 Git。它就像你在 Microsoft Office 中使用的“save as” functionality，不过是威力加强版：

> _你不再只是 saving，然后丢掉之前的所有进展；version control 会让你把 changes 作为新的 versions 来 commit，同时仍然保留旧的 versions：而且你可以在任何时候回到任意一个 commit。这基本上就像你把每组 changes 分别 saved 为一个新 file，只是方式简单得多，也 efficient 得多。_

如果你是一名想要 change codebase 的 developer——比如 fixing 一个 bug，或者 building 一个新 feature——你首先会在自己的笔记本电脑上对它 **making a copy**。你在那份 copy 上工作，尽情 editing 和 adding。在这个过程中，随着工作推进，你会把每组 changes 归入一个 **commit**，然后像 save 一个 file 那样 save 它们。完成后，你会把自己的 changes **merge** 到那个实际在 cloud 中 running 的 central、shared codebase 中。

![A comparison chart showing how saving in PowerPoint overwrites versions while version control keeps every past version accessible.](<media/d64c4969d8370ab9a6b5d3542a99568fb61f11aa-1668x1516.png>)

所以本质上，developers 并不是_真的_都在同一时间 editing 同一份 code，不像 8 个人围着餐桌一起伸手去拿肉汁。他们是在 making copies、changing 那些 copies，然后想办法 reconcile 所有不同的 versions。这听起来可能很绕（有些人也会说确实如此），但这正是如今 safely built apps 的基础。

现在来说说 vibe coder。对于你的 app 最初的几个 versions，你可能觉得直接 making changes 就挺好；你还在摸索，尚未达到自己想要的样子。但一旦 app 进入 stable 状态，而你准备把它分享给 users，你就应该更谨慎地对待 making changes 的方式。你肯定不希望一个糟糕的 prompt 就 break 你的 app，而且还没办法 revert back 到之前的好状态。这里同样，[v0 会自动 tracks 你的 versions](https://v0.app/docs/versions)，所以你随时都能 roll back 到先前的 state。如果某个 prompt 把你的 app 带偏了，那就回到之前，继续 building。

## 4) Monitoring 与 observability：确保你的 app 正常 working

要说人们最讨厌什么，那就是 slow、buggy 的 websites 和 apps。无数研究表明，人们对自己使用的 software 中出现的小毛病，容忍度_非常_低。10 年前，web 上的一切都让人觉得新鲜，带着 experimental 的意味。如今，人们期待的是近乎完美。如果你的 software 不 work，users 就会去找别人能 work 的 software。

但 fast、bug-free 的 apps 不会凭空从天上掉下来。它们是通过受到 tightly monitored 的 feedback loops，一丝不苟地打造出来的。最优秀的 engineering teams 会仔细 track 整个 stack 中的 metrics，从不同 API endpoints 遇到多少 errors，到他们在 Amazon 上的 server 今天平均 utilizing 多少 CPU。这就是 Datadog 为什么能一直赚得盆满钵满！

对于一个 high performing app，engineers 会关注几大类情况：

-   不同 screens 需要多久才能 load
-   Bugs 和 errors，以及它们有多常见
-   API requests 需要多长时间
-   最常见的 API requests

Datadog 这样的 tool 所做的，就是按照你的要求 check 各种情况（比如 API requests 的 length）。如果 number 超过某个 threshold——比如你的 app 需要 30+ seconds 才能 load 一个 user 的 profile——它就会 **alert** 团队出了问题，然后那场被称为“[一次 incident](https://technically.dev/posts/what-happens-when-an-app-goes-down)”的手忙脚乱便开始了。

不过，developer 必须 monitor 的不只是 app。别忘了，apps 是在 cloud 中的专用租赁 servers 上 run 的……而那些 servers 从来都不尽完美。你可能需要持续 check：

-   server 正在 using 多少 CPU
-   server 正在 using 多少 RAM
-   server 正在 using 多少 disk
-   这些指标的 Peaks 和 valleys

作为 vibe coder，这些 server 相关事项大概大多有点超出你的关注范围。但你_绝对_应该密切 monitoring 自己的 app 在常见 scenarios 中如何 performs。由于 v0 本质上只是把你的 project deploys 到 Vercel，你可以使用 Vercel 的 [Observability](https://vercel.com/docs/observability) features 来 monitor 你的 app 的 error rates、response times 和 traffic 等情况。

![A dark-themed analytics dashboard showing invocation metrics, error rates, and API routes over time.](<media/393799fa80b3ab2116dbfb02bcf86f3867e88a09-2048x1072.png>)

如果你还有 database，大概也会想为它设置 checks。

## 5) Security 入门 101

每个 developer 最大的噩梦，都是自己的 app 无人问津，没有人想用。而第二大的噩梦就是 getting hacked。**不管是 Vibe code 还是 real code，你都需要 secure 你的 app**。否则你就会 get hacked。大概如此。

要给你细讲 developers 如何 secure 他们的 applications，我们俩今天的时间加起来都不够。只需说，想要_真正_拥有一个 secure app——不，应该说是一个 secure 的 _organization_——就必须密切关注与你的 attack surface 有关的**每一个细节**。举几个例子：

-   为 firewalls 进行 Setting up，让你的 servers 只能被 authorized individuals accessed
-   围绕你的 app 中的每一个 form 进行 guardrails 的 Setting up，让 hackers 无法通过它们 submit malicious evil code
-   让你的 secrets——也就是你的 app 各部分的 credentials——保持 securely managed

你的 app 越大、越成功，需要 locking down 的 components 就越多。但与此同时，你越出名，就越会有更多 hackers 来 target 你。成功真是一把再典型不过的双刃剑。

对于 AI apps，security 就更难了。Hackers 已经[找到了 manipulate LLMs 的方法](https://simonwillison.net/2025/May/23/remote-prompt-injection-in-gitlab-duo/)，使它们 revealing 其他 users 的 credentials。人们会不假思索地随手把 passwords、social security numbers 和其他 sensitive digits send 给 models。外面简直就是无法无天的蛮荒之地。

vibe coders 绝对必须开始思考这件事。如果你不 lock down 自己的 app，你就_一定会_ get hacked。

![Two tweets from Leo about building a SaaS with Cursor and later facing API issues.](<media/421c38f0740829892bdc8336ce38e91100e1afd2-1080x1289.png>)

可以先从一份 best practices 的 checklist 入手。确保你的 frontend code 中没有任何被 hard-coded 的 API keys 或 passwords。试着 use 一个更 secure、不是 username/password 的 authentication mechanism。确保你已经为 firewall 完成 set up。

如果你正在使用 v0，它已经为你[做了其中几件事](https://vercel.com/blog/v0-vibe-coding-securely)：

-   你的所有 credentials 都由 Vercel 进行 managed tightly。除非_你自己_出岔子，否则没人能 steal 它们。
-   对于 authentication 和 database access 等事项，提供 Safe defaults。
-   Vercel 会采取措施，帮助 prevent 那个讨厌的 prompt injection（他们甚至专门写了[一篇博客文章](https://vercel.com/blog/building-secure-ai-agents)）。

除非你真的花时间去理解 security，否则你的 app 不会是 bulletproof 的（即使你花了时间……）——但 v0 至少从一开始就给你 secure defaults。

\---

> _“遵守这些规矩，你就能赚得盆满钵满，拿出来与大家分享。”_

> _– Christopher George Latore Wallace_