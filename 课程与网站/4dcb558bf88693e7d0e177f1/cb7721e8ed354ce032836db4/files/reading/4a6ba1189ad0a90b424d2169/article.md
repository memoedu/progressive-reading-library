# 一个 feature 是如何被 made 的？

实际走一遍 engineer 如何 builds 某样东西的过程。

## 简而言之：TL;DR

在 Technically Inc.，我们引以为豪的是，以通俗易懂、亲切友好的方式[解释 software stack 的每个 part](https://technically.dev/posts/what-your-developers-are-using)。不过，时不时想一想这些部分如何相互 fit，以及 engineers 如何 use 它们，也很重要。本周，我们将详细走一遍 engineer 在 builds 新东西时究竟会发生什么，从 ideation 一直到新的 code 到达 users 手中。

如果你是：

-   在 tech company 工作，想知道为什么你的 developers 告诉你，一个 small feature 需要 3 个月才能 build
-   一位 financier，试图弄清楚 [CI](https://technically.dev/universe/continuous-integration-ci)/[CD](https://technically.dev/universe/continuous-deployment-cd) 是什么，以及它在 stack 中的位置
-   总的来说是个随和又酷的人

那么这篇文章就是为你写的！

我喜欢把 building process 分成 4 个 steps：

1.  **决定要做什么**
2.  **在本地进行 Build**
3.  让 code\_\_ 为 production **做好准备**
4.  让 code **进入** production

为了让这个故事更容易理解，我们不妨假设你是一位[在 Substack 工作的 engineer](https://substack.com/jobs)。

## 决定要做什么

在 tech companies，software engineering 几乎总被认为是公司最 scarce 的 resource。Engineers（尤其是优秀的 engineers）很难招聘、薪酬很高，而且 work product 很明确——所以，公司让他们做什么，自然值得反复思考和权衡。

如果你在 tech company 工作过，这一点会让你觉得理所当然；但如果没有，就值得强调一下——决定 engineers 要 build 和 fix 什么，是 startups 和 large companies 都有的 core decision making processes 之一。如果一家公司有 product manager，那么这份工作的一大部分就是 building 一份 roadmap，说明我们应该 build _什么_\_ \_，以及_为什么_应该 build 这个而不是别的东西。在其他情况下，engineers 自己有 autonomy，可以决定做什么。

你可以把 engineers 所做的工作分成 4 类：

1.  **Bug fixes** – 对 product 中不能正常 work 或显示不对的东西进行 fixing。公司的 product 越 complex，这类事情就越常见，需要的时间也越多。
2.  **Small features**– 对 product 进行 small、straightforward 的 additions 或 changes。在 Substack，这可能是向 subscribers view 中 adding 一种新的 filter。
3.  **Big features** – self contained、有实质意义的新 product capabilities。在 Substack，这可能是 adding 一项 functionality，让你能向 newsletter 中 adding referrals。
4.  **Refactoring**– 回到旧 code，对其进行 cleaning it up，让它更 efficient、更容易 read，也更 stable。

Bug fixes 通常最快，而 small features 与 big features 之间的界限可能模糊。此外，还有围绕 [infrastructure](https://technically.dev/universe/infrastructure)（[DevOps](https://technically.substack.com/p/whats-devops)）的 code 和 process；为简单起见，我们在这里略过。

公司为 engineering teams 使用 project management software，以便 keep track of 哪些工作需要完成、它们有多重要，以及未完成工作的当前 status。engineering teams 最常用的 tracking software 叫作 [Jira](https://www.atlassian.com/software/jira)，由 [Atlassian](https://www.atlassian.com/) 开发。后起之秀 [Linear](https://linear.app/) 和 [Shortcut](https://clubhouse.io/)（以前叫 Clubhouse）也很受欢迎。在 Linear 中，每个 unit of work 都是一个“issue”，并有与之 associated 的 [metadata](https://technically.dev/universe/metadata)，例如 status、由谁 created、有多重要，等等。

![issue tracker screenshot](<media/2c2f8447b56953b992ee04acd8084e2d4d5938a0-2048x1082.png>)

这些 project management tools 还会与 GitHub 等 engineering tools 进行 integrate，让查看的人能够看到 attached 到特定 issues 的新 code。顶部 ECM-10 和 ECM-9 旁边的小 green icon 表示，GitHub 中有一个与该 issue associated 的 [Pull Request](https://technically.dev/universe/pull-request)（稍后详谈），也就是说，某位 engineer 已经为这项工作写出了 working code。

公司会根据 engineering work 对业务可能产生的影响来 prioritize。不过，这说起来容易做起来难；如果你的 sales team 正在洽谈一份 $1M 的 contract，而要 close the deal 就必须先 built 一个新 feature，会怎么样？如果你积累了太多 [technical debt](https://technically.dev/universe/technical-debt)，导致一些很有影响力的 features 可能永远都无法真正 work，又会怎么样？总之，我很庆幸自己不是 product manager。

回到我们的例子，继续兼职扮演 Substack engineer。我们的 product team 一直在 improving posts page，writers 可以在这里看到自己写过的所有 posts，并对其进行 edit。他们发现了一个问题——一旦你有了一大堆 posts，就很难找到想要的那篇，因为这里只是一个巨大的 list：

![what does mongodb](<media/ddf6ed30c31f72577c0b32536e3c52fd2f0b811b-1330x1210.png>)

solution 是 add 一个 **search bar**，让 users（writers）可以 search for 自己要找的任意 post。顺便说一句，Substack，请真的 add 这个功能。

第一步（除了 planning 以外）是让这个 feature 在你的 laptop 上 working。

## 在本地进行 Build

作为 engineer，一旦你决定好要做什么，以及打算如何 build 它，下一步就是在你的 local machine 上 build 一个 working version。

1.  **local development model：本地开发模型**

首先，让我们理解一下这套运作方式的 model。

-   Application code（users 与之 interact 的东西）位于一组 [servers](https://technically.dev/universe/server) 上，而这些 servers 位于 [cloud](https://technically.dev/universe/cloud) 中
-   公司通过 [GitHub](https://technically.substack.com/p/whats-version-control-and-github) 这样的 cloud service 来 manage 所有 code
-   Developers 在自己的 personal machines 上 maintain 一份该 code 的 copy
-   Developers 首先在自己的 laptops 上 building features locally，然后 uploading 到 web

大多数公司的 software development 运作方式有点让人困惑——developers 在自己的 laptops 上 maintain 所有 application code（[frontend](https://technically.dev/universe/frontend) 和 [backend](https://technically.dev/universe/backend)）的 full copy。在 developing 一个新 feature 时，你先在本地 build 它，让它在你的 laptop 上 working，_然后_再考虑如何把它放进实际的 [production](https://technically.dev/universe/production) application。

GitHub 通过 **branches** 运作——它们是同一组 code 的 unique versions——developers 用它们来 manage 自己正在处理的 code。最新的 code 通常位于一个 [branch](https://technically.dev/universe/branch) 上，名字是 `master`，而这就是 served 给 users 的 code version。有时还会有一个 `dev` branch，它更 experimental，其中有一些尚未经过 fully tested 的新 features。

-   **做好准备**

所以，开始时，我们会把主要的 Substack code repository clone 到自己的 laptop 上（如果还没这样做），并 pull 其他 developers 最近一直在做的 changes。然后，我们会为这项 search bar 工作 create 一个新 branch，并将其命名为 `justin/add-search-bar-to-posts-page`。这样，我正在 editing 的 code 就是全新的，不会 affect 任何已有的东西。

我们还需要确保 app 确实在本地 _running_，也就是说，我们的 local backend 正在 accepting requests，而 frontend 也在 running，并 showing 我们需要的 pages。Dev teams 会围绕这一点 build tooling，让队友的工作更轻松，例如能轻松 start up app 并 troubleshoot 常见 issues 的 [scripts](https://technically.dev/universe/script)。

-   **对 feature 进行 Building**

现在，开始真正的工作——building 这个 feature。

对于我们的 search bar，需要 add 这个 text input [UI](https://technically.dev/universe/ui) element，build 某种 function 来 filter 一位 user 的 posts，然后决定如何 [render](https://technically.dev/universe/render) 它（highlight text matches？）。如果 feature 很容易，就不会花太长时间。我向 [Technically 的 website](https://technically.dev/) added search 时，最多只花了几个小时。

如果 feature 更大或更 complicated，进度就可能慢一些。一个值得问的重要问题是：**这是否 require backend changes？** 对我们的 search bar 来说，答案通常是否定的——这是一个 frontend only change（至少对于 basic implementation 而言）。

#### 🔍 深入探讨

从反面考虑，如果一个 user 有数千篇 posts，把 search 做成 frontend filter 最终可能会太 slow。在这种情况下，我们会想要 build 一个新的 API endpoint 来 searching posts，使用 SQL query（或者你正在使用的任何 database）在 database 中按 search term 来 filter posts，并将 results return 给 frontend。所以还是那句话，一切都取决于你的 app 的 constraints 和 users。

如果你确实需要 change app backend，这可能会让预计的 project length 增加不少时间。一个很好的例子是 changing 任何 **user information**。如果我们想 add 让 users 在 light 和 dark mode 之间 toggle 的 ability，就需要把这些 data store 在我们的 database 中某个地方。如果我们有一个 `users` table，就可以 add 一个叫作 `dark_mode` 的 column，它的值要么是 `true`，要么是 `false`，然后根据 user 的选择来 update 它。

如果你正在使用 [relational database](https://technically.substack.com/p/whats-a-relational-database)（大多数公司都是如此），那么每当团队 change backend 时，都会 apply **database migrations**。[migration](https://www.cloudbees.com/blog/database-migration) 是对 database 中任何 [schema](https://technically.dev/universe/schema) changes 的 granular record，比如上面的 column add。它们帮助 track 你的 database 随时间发生的变化，并确保 developers 都在使用你的 schema 的同一个 version。

于是，听着一些 low-fi 节拍埋头干了几个小时后，我们终于让 search bar 在 laptop 上 working locally 了。下一步是让它与 codebase 的其余部分 integrated，并为 production 做好准备。

## 让 code 为 production 做好准备

一旦我们的 local code 准备就绪，就需要将这些 changes 与 codebase 的其余部分 integrate。developers 会在完成后，或者在 developing 期间定期将自己的 changes **push** 到 cloud——让新的 branch 存在于 web 上——然后 open 一个 GitHub 所称的 **pull request**。一个 pull request 基本上就是在说：“我想把我写的这些新 code merge 到 codebase 中。”

#### 🚨 易混淆提醒

“develop locally，再 push 到 cloud”这个 workflow 一开始可能有点让人困惑。你可以把它想成保存文档——你希望时不时保存一下，以免丢失工作成果，但不是每 2 秒就保存一次。同样，当我在 locally 编写 code 时，每完成一部分工作并将其 [commit](https://technically.substack.com/p/whats-version-control-and-github) 后，我可能会把 branch push 到 cloud，确保它在那里 backed up。

不过，在你能 merge 它之前，你会想让其他 engineers 有机会看看你写的 code，以便他们 comment。有时他们会提出让它更 efficient 的建议，或者询问你为什么采用这样的做法。GitHub 会显示你的 branch 与你据以 built 它的那个 branch 之间的 [difference between](https://www.earthdatascience.org/courses/intro-to-earth-data-science/git-github/github-collaboration/how-to-submit-pull-requests-on-github/)，这样 engineers 就能看到你做了什么：

![git diff output](<media/58bf8e59a59e4c88ab8204abeffd51275a5e4bb4-2048x945.png>)

但最重要的是，pull requests 是你 run 那个传说中的 [CI](https://technically.substack.com/p/whats-cicd)，也就是 continuous [integration](https://technically.dev/universe/integration) 的时候。将新 code [merging](https://technically.dev/universe/merging) 进来的最大风险，是它可能因为某种在你 developing locally 时没有显现的原因而 break 你的 app。Engineering teams 会 build [extensive suites of tests](https://martinfowler.com/bliki/UnitTest.html)——数量真的可能达到数千个——以确保所有 code 在向你的 users [deployed](https://technically.dev/universe/deploy) 时都能 work as expected。这些 tests，或者 checks，可以检查诸如此类的问题：

-   code 是否 follow 恰当的 formatting rules（linting）？
-   running 这些 code 是否会导致任何 errors？
-   running 这些 code 是否会得到我们预期的 result？

你可以把用于这些 checks 的任何 system（[CircleCI](https://circleci.com/) 等）与 Github integrate，让它们在每个新的 pull request 上针对相应的 code run：

![merge pull request](<media/b4cf0264942a5a621373e1134cbdb7f2fbd7cf1e-1778x1052.png>)

到了某个时候，当你 running 数百或数千个 tests 和 builds，而你的 engineering team 每天 opening 20+ 个新的 pull requests 时，事情可能会变得棘手——像 [MergeQueue](https://mergequeue.com/) 这样的 tools 会在你的 Github setup 之上运行，帮助你 manage 你的 pull requests 的 queue。

最后，在 developing 一个较大的新 feature 时，你还需要 write 新的 tests，以 verify 它正在 working as expected。一旦你的团队 approves 新 code，并且 tests 都是 in the green，你就可以将新 code merge 到 production；最后一步是 building 和 deploying。

## 将 code 放入 production

从这里开始，做法就不那么 standard 了。每家公司 deploys 自己的 app 的方式都有些不同。不过，一切都从 [version control](https://technically.dev/universe/version-control) system 中的一个 code 的 branch 开始。我们刚刚把新的 branch merged 到 codebase 中——但这到底意味着什么？

许多团队都会有我们提到过的那个 `dev` branch。它通常\_\_与一个 staging \__environment 关联——这是 app 的第二个 version，只有公司内部人员才能 accessible，并且尽可能 closely mirrors production version。你会先在那里 build 新 code，test 它是否 working（再\_次_），然后再将它 push 给你的 users。区别在于，CI 期间的 automated tests 能做的毕竟有限——你仍然希望 manually 看看 app 的样子，并 test 你 built 的 feature。对我们而言，这意味着进入 Substack 的 staging environment，在新的 search bar 中 type 几个词，看看它如何 [reacts](https://technically.dev/universe/react)。理想情况下，它的 behaves 应当与我们在 laptop 上 built 时完全相同，而那仿佛已经是很久以前的事了。

#### ⛓ 相关概念

使用 [Heroku](https://www.heroku.com/) 或 [DigitalOcean’s App Platform](https://www.digitalocean.com/products/app-platform/) 这样的 Platform as a Service 时，它们允许你 set up automatic deploy triggers。你 connect 到自己的 GitHub setup，choose 一个 repository 和一个 branch（比如 master），此后每当这个 branch changes，它就会自动用新 code 来 redeploy 你的 app。

每天、每周，或者任何合适的时候，就该把 `dev` branch 上的内容 promote 到 `master`，并让它在 production 中 deployed 了。这基本上涉及把新 code 送到你的 app [所处的 deploye](https://technically.substack.com/p/whats-kubernetes)d 位置——Heroku、[Kubernetes](https://technically.dev/universe/kubernetes)，或者其他地方——然后 rebuilding / redeploying 它。这[包括](https://technically.substack.com/p/whats-docker-and-what-are-containers) starting up containers、applying updates、starting up databases 等等。好的 engineering teams 已经让其中的大部分 automated（这就是 CI/CD 中的 CD 部分），但有时也会为了 fix 重要的 bugs 或其他原因而 run manual builds。

然后，这个 cycle 又会从头开始！想进一步了解 developers 在整个过程中使用的 software 的具体组成部分和名称，可以看看[这里的 software stack 文章](https://technically.dev/posts/what-your-developers-are-using)。