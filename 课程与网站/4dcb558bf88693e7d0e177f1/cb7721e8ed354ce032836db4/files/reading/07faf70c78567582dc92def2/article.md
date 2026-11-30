# Vibe Coder 的 Deployment 指南

你的 app 如何离开 laptop、走上真正的 internet，以及 deploy 出故障时该怎么办。

_你们当中许多人可能正在用 AI 来 building apps，我们也想尽一份力，确保这些 apps 在接触真正的 users 后能够茁壮成长。_

_这个共 6 篇的系列，**Software Engineering for Vibe Coders**，讲述 Art Vandelay 如西西弗斯般艰辛的历程：ship 一个 app，来管理 Vandelay Industries 的薯片进出口业务。_

_感谢我们在 [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 的朋友赞助这个系列，他们帮助你安心地 deploy 那些 vibe coded apps。在 [railway.com/new](https://railway.com/new?utm_medium=sponsor&utm_campaign=technically) 为你的 vibe coded app Spin up 它可能需要的任何东西。_

_如果你错过了，不妨看看：_

-   [_第 1 篇（关于 frontends + backends）_](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)
-   [_第 2 篇（关于 databases + storage）_](https://technically.dev/posts/databases-for-vibe-coders)
-   [_第 3 篇（关于 auth + security）_](https://technically.dev/posts/security-for-vibe-coders)

## 简要概览

Deployment 就是你的 app 离开 laptop、走上真正的 internet，让其他人也能使用它的那一刻。你也可以把它看作一场毕业典礼。

-   一个 [**server**](https://technically.dev/universe/server) 是一台 computer，它的全部工作就是 always on，就像许多人向心理咨询师坦白的那样。
-   你很可能听说过 [cloud](https://technically.dev/universe/cloud) 行业，它靠购买巨大的 servers，再将其分成小份租给我们这样的人来赚钱。
-   你（大概）已经不再手动 configure servers 了：一个 [**PaaS**](https://technically.dev/universe/paas)（比如 Railway）会直接从你的 Git repo 中 builds 并 runs 你的 code。
-   一次 deploy 分两个 phases 进行，分别是 **build time** 和 [**runtime**](https://technically.dev/universe/runtime)，而出问题的 deploy 则通过 **rollback** 来修复。

你的 coding agent 可以在几分钟内 deploy 一个 app，但它在背后究竟做了什么？

本文会介绍它这么做时实际发生了什么，以及当真正的 users 依赖你时，如何让 deployments running smoothly。

运行不善的 deployment pipeline 可能会 bring down 你的整个 app（而且这种事经常发生），所以朋友们，请负责任地 deploy。

## 前情回顾：Vandelay Industries

Art Vandelay 正在 building 一个 app，用来经营 Vandelay Industries 的薯片进出口帝国。

在前面三篇文章中，这个 app 有了一个 [frontend](https://technically.dev/universe/frontend) 和一个 [backend](https://technically.dev/universe/backend)，两者通过一个 [API](https://technically.dev/universe/api) 进行通信（[第 1 篇](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)）；有了一个装满供应商申请的 Postgres [database](https://technically.dev/universe/database)（[第 2 篇](https://technically.dev/posts/databases-for-vibe-coders)）；还有了阻止 Newman 偷走所有 data 的 auth（[第 3 篇](https://technically.dev/posts/security-for-vibe-coders)）。

![Newman from Seinfeld in his postal uniform, mid-sentence behind a counter, holding a pen and a notepad.](<media/9301d94509ac75b87436dc3cfdb3e73a25f8e525-299x256.png>)

这一切在 Art 的 laptop 上都 works 得非常好，我们称之为 local development。当一位“业内”的朋友提出想看看这个 app 时，Art 能提供的只有 localhost:3000，也就是他在自己的 local machine 上 accessed 这个 app 的 address。

![The Vandelay Industries homepage in a browser, with a red arrow drawn to the address bar reading localhost:3000.](<media/eb25d4945e9600f68ee26debd65790b8a1bae60d-2048x1790.png>)

## 你的 laptop 不是 internet

localhost 的字面意思是“就是这里的这台 computer”。

要让其他人使用这个 app，它就必须在一台不是 Art 的 laptop 的 computer 上 run。那台 computer 叫作 **server**，它最鲜明的一个优点就是 always on：它不会合上盖子，也不会断开咖啡店的 Wi-Fi。

它位于 cloud 中，在一个 data center 里等着为任何 requests 你的 app 的 authorized user 来 run 它。

#### 🚨 易混淆提醒

“Host”和“server”经常被混用，而这通常无关紧要。host 是 network 上的任何 device（你的手机也算），而 server 则是一种 host，其工作是向其他 devices serving data。所有 servers 都是 hosts；并非所有 hosts 都是 servers。我后悔写这条提醒了。

## 离开 laptop

“The cloud”只不过是指[租用 computers，而不是购买它们](https://technically.dev/posts/whats-cloud)。要把你的 app deploying 到 cloud，有大量选项，真正的问题是：你想自己做多少 setup，又想自己 manage 多少：

[**IaaS**](https://technically.dev/universe/iaas)（Infrastructure as a Service）就像租一块空地。Amazon 的 EC2 就是经典 example：你得到一台 data center 里的 bare computer，其余一切（[operating system](https://technically.dev/universe/operating-system)、web server，以及一个叫“nginx”、你会被迫了解的词）都得由你来操心。

**PaaS**（Platform as a Service）则是租一套没有家具的公寓：地基已经浇好，水管也能正常使用，你只需要把自己的东西搬进去。你把 platform 指向你的 code，它就会处理 servers、[networking](https://technically.dev/universe/networking) 和 deploys。[Heroku 开创了这个类别](https://technically.dev/posts/the-details-platform-as-a-service)；[Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 则是一个更“modern”的 PaaS，第 2 篇中这个 app 的 Postgres database 已经放在那里了。

Art 很聪明，当然不想从头开始。所以他只打算把包含自己 app 的 GitHub repo connect 到 Railway，让 Railway pull 并 build 这些 code，然后拿到一个在任何地方都能使用的 deployed URL。整个过程只需要几分钟，确实是现代 app development 的奇迹之一。这玩意儿真他妈棒。

![Railway's Source settings for a service, showing the GitHub repo ReadTechnically/vandelay-industries-import-manager connected, with a Disconnect button.](<media/2c2c96022511d0d0251afea8660eb17696f6391d-1374x420.png>)

这种 deployment pattern——你的 app 中任何 recorded change 都会为你的 users automatically triggers 一个 new version——叫作 **continuous deployment.** 这个 PaaS 会 watches 你的 repo；当你 [merge](https://technically.dev/posts/whats-version-control-and-github) 一个 [pull request](https://technically.dev/universe/pull-request) 到你的 main（production）[branch](https://technically.dev/universe/branch) 时，它就会 deploys 这个 repo 中的所有内容。所以里面的东西最好靠谱。

#### 🔍 深入看看

PaaS 并不 strictly better than IaaS——你要多付一些钱，并放弃 fine-grained control，换来省去一大堆 setup。一切都是 tradeoff，而 Art 要是能遇上需要决定是否从 PaaS -> IaaS 进行 scale 的问题，那已经算幸运了。

## 不能随你一起搬过去的东西：environment variables

从 laptop 搬到 cloud 有一个麻烦之处，而且总有点烦琐。即便是受过训练的 software engineers，也有人在这里栽过跟头。

麻烦在于，你的 app 的一些 settings 会因它_在哪里 runs_而不同。

在 laptop 上，app 会 talks to 一个 local test database，因此你很容易 prototype changes；不过在 production 中，它需要 connect to [production database](https://technically.dev/universe/production-database)。在我们的例子里，那是 Railway 上的一个 Postgres instance，其 location 与 local version 完全不同，address 和 password 也不同。[第 3 部分](https://technically.dev/posts/security-for-vibe-coders)中的 Clerk secret key 也是如此——locally 的 Auth environment 并不是你的 users 所使用的那个。

幸运的是，在这些实际的 infrastructure 之间 switching，就像换上 Railway 之类的 providers 提供的正确 keys 一样简单。不过，这些 values 都不能直接 checked into 你的 Git repo（出于 security 考虑），所以 secrets 在你的 laptop 上会存放在一个叫作 .env 的特殊 file 中，而在 production 中则存放在 Railway 的 Variables tab 中。

![Railway's Variables tab for the vandelay-industries-import-manager service, listing five masked variables: AUTHORIZED_EMAILS, BUCKET, CLERK_SECRET_KEY, DATABASE_URL and NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY.](<media/557176610e70da8beac2cda846c83f31ae66c37f-2048x785.png>)

这话我先说在这里：你迟早会遇到至少一个与这个 file 和这个 tab 有关的问题。

第一次 deploy 因为 environment variables 缺失或不正确而 broken，是必经的成人礼，就像 Art Vandelay 在与 broker 的第一笔交易成交后剪掉对方的领带一样。

![A stock photo of a person in a suit cutting their own red polka-dot necktie in half with scissors.](<media/bd546208c23cb443bab4a915504de8d3a1a11d13-612x408.png>)

## 当你 push 时，实际会发生什么

你以前肯定收到过 notification，告诉你 deploy failed（真扫兴）。一次 deploy 分为两个 phases，知道 failed 的是哪一个，能省下许多盯着 logs 发呆的时间。

**build** phase 会接收你的 raw code，并使其 runnable：installing 你的 app 所 depends on 的 software packages，compiling 这个 app，将 frontend 进行 bundling，变成 browser 实际 loads 的 files。这些具体细节有点晦涩，不过你可以把它想成将乱糟糟的 app 整理成一种适合 server 和你的 users 的漂亮 format。

这里有几件事可能出错。一个 typo 就可能阻止 code 进行 compiling，从而 breaks 这个 build。理论上，你的 coding agent 应该在 committing 到你的 repo 之前就 caught 这样的 error，不过我们都会犯错。

好在 broken builds 实际上不会 go live，所以 user 不太可能因为这个 broken build 而遇到问题。

另一方面，**Runtime** 是一次 deployment，呃，deployed _之后_的一切：也就是在 server 上 running 的 live app。Runtime errors 非常令人头疼。它们意味着 app 的 built 完全没问题，但 running code 本身出了问题。

要 fix 你的 runtime errors，你得通读 server 就当前情况 emitted 的 logs。你可能很想让 coding agent 替你做这件事，它也确实能帮忙——但面对 error logs，你会逐渐形成判断问题可能出在哪里的直觉，而培养这种直觉的唯一办法，就是亲自看看 errors。抱歉啦。

好消息是，logs 相当 human readable。无论你使用哪个 deployment platform，它都会把 logs 展示给你——好的坏的都有——你只需要通读一遍，看看发生了什么。logs 中实际的 error messages 可能完全令人摸不着头脑，不过把它们粘贴给你的 agent(s)，让它们解释一下，有助于你培养那种至关重要的直觉。

![Railway's Network Logs tab for the deployed app, listing HTTP requests by time, method and path, with two 502s at the top followed by a run of 200s and 307s.](<media/e89d335a8b594d52493c05dba878d2f33932411b-1823x1645.jpg>)

## 如何不 break prod

Vibe coding 是一件严肃的事。让新手 builders 始终不敢按下 deploy 的恐惧，在于 app 哪怕只有极小的可能，也会对真实 users 出现 go down。问题是，这迟早会发生（谁都逃不过失败），不过就像生活一样，关键在于你如何 recover。

每次 deploy 都是一个 snapshot——你可以把它想成整个 app 在某个时间点的照片——而 hosting platform 会替你保存它们。因此，当 Art 的“小调整”在周一早上 takes out 了 supplier applications page 时，他不必手忙脚乱地让 coding agent 开工。他只需点击一下，revert 到上一次 deploy，platform 就会把 live app 换回之前那个 working 的 version，通常还挺快。朋友们，没什么可怕的。

![Railway's Deployments tab: an active deployment marked Deployment successful, above a history of earlier deploys marked REMOVED and one marked FAILED.](<media/e1f6cb6efea2f0c2660e8ebe871e2b57616732ba-2048x1122.png>)

*Railway 的部署历史记录，回滚按钮就在这里。*

[Version control](https://technically.dev/universe/version-control) 在这里也能帮忙。你随时可以在 Git 中 undo 一个 commit，并将 production branch 进行 roll back，使其回到 working state，这也是 trigger 一个 working deploy 的另一种方式。

## 当供应商到来时，什么会出问题

真正的 apps 显然不会只 deployed 一次。Art 会在 Saint Frank 里 tokenmaxxing，不断 pushing 新的 features。他需要留意几件事：

<strong>Code 和 [schema](https://technically.dev/universe/schema) 不会在同一瞬间 land。</strong>一个新的 feature 往往意味着新的 code 和一次 database [migration](https://technically.dev/universe/migration)（[第 2 部分](https://technically.dev/posts/databases-for-vibe-coders)），而在 deploy 期间短暂的一刻，旧 code 可能会对着新的 schema 进行 running。

workaround 是让 schema changes 保持 additive：在旧 column 仍然 working 的_同时_，add 新 column，ship 使用它的 code，等到没有任何东西 depends on 旧 column 时，再在之后的一次 deploy 中 remove 它。

不要在 live app 上一口气 renaming 一个 column，吃了苦头才学会这一点。

<strong>在 users 之前 Catching problems。</strong>使用 coding agent 来 Building，意味着你很可能比过去的人类 shipping 多得多的 changes，而这正是 [CI](https://technically.dev/posts/the-details-ci)（continuous integration）诞生的目的。

CI（coding agents 很擅长对它进行 setting up）会对每个 commit 进行 runs automated checks（app 能否 build，tests 能否 pass）。它对 frontend bugs 帮助不大，不过 browser use tools（例如 Playwright）能帮忙，而 [LLMs](https://technically.dev/universe/llm) 很擅长使用这些工具。

再进一步，就是一个 [staging environment](https://technically.dev/posts/whats-cicd)：它是 app 的 full copy，会 mimics production，changes（包括那些 database migrations）可以先在这里 land，即使 break 也不会造成危害。

把这些都做好，或许有一天 shipping 就不再吓人了。开玩笑的，它永远都会吓人。抱歉啦。

## Art（和你）如今走到了哪一步

这如今是一个 fully assembled app，而且确实已在 internet 上 live：有一个 suppliers 能看到的 frontend，一个将它维系在一起的 backend，一个记得每份 application 的 database，负责 deciding 谁能进入的 auth，以及一个在真实 address 上始终醒着的 server。

这个 app 已经不在 laptop 上了。Art 睡觉时，它仍在 runs，等待 suppliers、buyers，以及偶尔出现、绝对进不来的 Newman。而最棒的是，Art 从来不必弄懂 nginx 是什么。

还剩一个问题，也是下一篇文章的主题：当某个东西在 3am breaks 时（而某个东西迟早会如此），Art 怎么才能比 suppliers 更早发现？