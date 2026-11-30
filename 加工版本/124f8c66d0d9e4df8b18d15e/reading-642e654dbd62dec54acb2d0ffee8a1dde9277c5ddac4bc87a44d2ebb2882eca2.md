# Vercel 是做什么的？

Vercel builds 一款 frontend-as-a-service product——它让 engineers 能够轻松 deploy 和 run 他们的 applications 中 user facing 的 parts。

## 简而言之

[Vercel](https://vercel.com/) builds 一款 **frontend-as-a-service** product——它让 engineers 能够轻松 deploy 和 run 他们的 applications 中 user facing 的 parts。

-   Applications 有两个 parts：frontend 和 backend（我是不是[以前提过这个](https://technically.dev/posts/the-details-frontends-and-backends)？？？）
-   frontend 通常在 single server（或一组 servers）上 **deployed with the backend**，这意味着有 infrastructure 需要 set up 和 manage
-   Vercel 让 teams 可以 **deploy 他们的 frontend，轻松得不可思议**，而且与他们的 backend 分开
-   使用 Vercel 进行 Deploying 会给你带来**好用的 features**，例如 deploy previews、functions as a service、analytics 等等
-   除了 frontend，Vercel 一直在添加 cloud-like features，例如 **storage 和 databases**

几年前，你如何 deployed 自己的 frontend 还没人关心，而现在，Vercel 这样的 tools（也许？）已经成了 teams 将其 frontends 放到 web 上的 standard。连 [Technically website](https://technically.dev/) 都是用 Vercel built 的！

你可能会注意到，我在这篇文章里对这个 product 热情得有些反常，但这不是赞助文章——我只是用了这个 product 好几年，而且真的很喜欢它。

## deploying 是什么意思？为什么我的 frontend 需要这么做？

你的 [application 的 frontend](https://technically.dev/posts/the-details-frontends-and-backends) 是你的 users 看到的 part。但实际上，它的作用还不止于此。你通常使用的 [frontend](https://technically.dev/universe/frontend) codebase 会做许多事情：

-   用 [HTML](https://technically.dev/universe/html) 和 [CSS](https://technically.dev/universe/css)，Builds 你在 web page 上看到的 visual element
-   通过 [JavaScript](https://technically.dev/universe/javascript) 来 Handles interactivity 和 animations
-   向 internal 和 external [APIs](https://technically.dev/universe/api) 进行 Makes calls，以用 data 来 fill pages（例如 user profile page）

Frontends 通常被 organized 为一系列 files，用于 representing 有哪些 pages、它们的 structure 是什么，以及配套的 JavaScript，用于 handling interactivity、logic 和 [API calls](https://technically.dev/universe/api-calls)。我们曾用餐厅前场（是的，主厨）与后厨作比喻，这个比喻还算贴切。FOH 是顾客通往后厨的 interface，确保订单送到厨房、正确的菜品送回顾客手中，等等。

#### 🔍 深入看看

有些 engineering teams 坚持使用所谓的 **monorepo**，所有 application code——整个 frontend 和 backend——都放在一个巨大的 repository 中，也就是一个 master folder。另一些团队为 frontend 和 backend 分别设置 separate repositories，还有一些团队为 backend 的不同 parts 设置多个 repositories。teams 选择哪种 setup，取决于他们的优先事项，以及他们的 application 有多 complex。

无论你想怎样理解 frontend，这里重要的是：frontend code 总得有个地方来 _sit_。Developers 在自己的 laptop 上 build frontend，然后需要把它放到某处的 [server](https://technically.dev/universe/server) 上，让 web 上的 users 能够 access 它。那么他们怎么做呢？有几种 options：

-   把它放到 dedicated server 上，与你的 [backend](https://technically.dev/universe/backend) 分开
-   把它放到与你的 backend 相同的 server 上
-   把它（带上或不带上你的 backend）放到 AWS 这样的 [IaaS](https://technically.dev/universe/iaas)，或 Heroku、Railway 等这样的 [PaaS](https://technically.dev/universe/paas) 上

所有这些 options 都需要大量 setup 和 configuration。基本 requirements 包括：为你的 local setup 以及（可能还有）backend server(s) 进行 [authentication](https://technically.dev/universe/authentication) / [networking](https://technically.dev/universe/networking) 的 setting up；在世界各地 caching 你的 frontend，让它靠近你的 users；handling [DNS](https://technically.dev/universe/dns)，让你能通过一个好用的 URL 来 access；以及许多其他“有趣”的事情。我不是想用你不知道的 terms 或 concepts 吓唬你，只是确实有很多事情要做。

Vercel 以及类似的 products（也就是 [Netlify](https://www.netlify.com/)，我也用过，而且很喜欢）都是**专门为 deploying frontends 而 built 的**，并且让上面所有工作都尽可能简单。

## 基本的 Vercel product

Vercel 让 [deploy](https://technically.dev/universe/deploy) 和使用你的 frontend 变得尽可能简单。和任何 software project 一样，我把 technically.dev 的 frontend code 放在一个 GitHub repository 中。要让它在 web 上 running 起来，我只需要 create 一个 Vercel account，给予它访问我的 technically.dev repository 的 permissions，然后 configure domain name。搞定，你的 site 就 live 了：

![technically software engineering](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/124f8c66d0d9e4df8b18d15e/media/dea6699c5abd0d16d6c9197636825fe83bbf1d5e-1436x1001.png>)

在幕后，Vercel 已经把我的那些 code 放到世界各地的 servers 上，为它配上 URL，并将它 optimized，使其能够快速 run 和 load。但这还只是开始！

如果我想对自己的 website 做 changes，只需要把这些 changes push 到我的 Github repo，Vercel 就会 _automatically_ redeploys 这个 site，并把新的 code 放到 server 上。对于每个你已经 deployed 的 site，你都会得到这样一个好用的 dashboard，提供 status、最近的 deploys，以及它所在的 domains 等信息。

![deployment dashboard](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/124f8c66d0d9e4df8b18d15e/media/abe483d65ab1a2639cb8b7d290fc6beba28114cf-2048x1232.png>)

如果你的 build 过程中出了问题，导致 code 在 server 上不能 working，你可以查看 server logs 来 debug（通常你需要在自己的 [terminal](https://technically.dev/universe/terminal) 中做这件事）：

![node js version](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/124f8c66d0d9e4df8b18d15e/media/e4857bf409dc24631967a85500547f7c08a5f621-1968x1297.png>)

另一个非常好用的 feature 是 deploy previews。当你 open 一个新的 [pull request](https://technically.dev/posts/whats-version-control-and-github)，其中包含对你的 frontend codebase 的 changes，而你正在考虑 [merging](https://technically.dev/universe/merging) / applying 这些 changes 时，Vercel 会 automatically 尝试在一个_新的_ server 上 deploy 那些 code，让你在同意 apply 这些 changes 之前先看看效果。我正在考虑给 Technically 改名（其实没有），所以我 opened 了一个 PR 来更改 site 上的名称：

![github pull request](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/124f8c66d0d9e4df8b18d15e/media/02b4beda63414def1d95886a32d4626eff309677-2048x1091.png>)

Vercel automatically pre-deployed 了新的 code，并 created 了一个我可以在 web 上 access 的 deploy preview。我们来看看：

![rektnichally software engineering](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/124f8c66d0d9e4df8b18d15e/media/e55f09c8f243224291b8528b6a431cf447c1865f-1294x489.png>)

好吧，这看起来简直蠢爆了，我们不该这么做。我早就知道会这样，因为我已经在自己的 laptop 上 locally developed 了它，但这个 deploy preview 让在 web 上查看并 confirm 变得很简单。我的 teammates 也一样，可以轻松看到它 live 时的样子，甚至在 [UI](https://technically.dev/universe/ui) 上给我留下 comment，而不必由我给他们发送 screenshots。不过，如果我_确实_ merge 了这个 PR，Vercel 就会把新的 code 放到 [production](https://technically.dev/universe/production) server 上。这个 deploy preview feature 让 testing 新的 changes 变得极其简单，而且基本不需要任何 configuration。

#### 🚨 困惑提醒

如果你的 code 是 hosted 在 Github 网站上的，为什么它没有在那里被“deployed”呢？为什么我的 users 不能直接 access Github 上的 code 呢？答案很复杂，但基本意思只是，Github 并不是为此而设置的。你缺少 domain handling、exposing the server externally、preview functionality，以及 Vercel 和其他产品提供的所有其他好用的东西。倒是 _确实_ 有一个很少被提及的 feature，叫作 [Github Pages](https://pages.github.com/)，在那里你多少可以这样做，但它还不够 feature-rich，无法满足真正的 application 的需要。

最后，by default，Vercel 会为你的 project assigns 一个 random URL，让你立刻就能在 web 上 access 它。不过，你可以轻松地 buy/add 自己的 custom domains，就像我这里为 technically.dev 做的那样。不过，有件有趣的事：你可以在 [https](https://technically.dev/universe/http)://technically-app.vercel.app/ access 这个 site 的旧 version。

## Next.js 的情况

Vercel 最有意思的地方或许在于，他们是 [Next.js](https://nextjs.org/) 的 creators 和 maintainers，而它是目前全世界最受欢迎的 web [frameworks](https://technically.dev/universe/framework) 之一，面向 [React](https://technically.dev/posts/whats-react)。Next.js 是 [open source](https://technically.dev/universe/open-source) 的，而且免费，很可能比严格作为 commercial product 的 Vercel 受欢迎得多。

一个 web framework 是一组小型 facilities，可以让 build 一个 web server——尤其是 frontends——变得更容易，而不必 write 大量 custom code。细节超出了本文的范围，不过，只需知道，基本上每一个 modern web application 都在 using 某种 web framework。你可能听说过以下几个受欢迎的例子：

-   [Django](https://www.djangoproject.com/) 或 [Flask](https://flask.palletsprojects.com/en/2.3.x/)，用于 Python
-   [Ruby on Rails](https://rubyonrails.org/)，用于 Ruby
-   [Laravel](https://laravel.com/)，用于 PHP
-   [Spring](https://spring.io/)，用于 Java

随着 [React](https://technically.dev/universe/react) 越来越受欢迎，Next.js 作为一个 React-specific web framework 出现了（其他的还有 [Create React App](https://create-react-app.dev/)、[Gatsby](https://www.gatsbyjs.com/) 等）。

由于 Vercel 是 Next.js 的 owner / maintainer，他们能够以几种有趣的方式，将它 natively integrate 到自己的 commercial frontend-as-a-service product 中。除了一些巧妙的 performance optimizations，“api” folder 中的每一个 function 都会 automatically 被 deployed 为 Vercel 中的一个 [serverless function](https://technically.dev/posts/whats-serverless)，这至少是 build 一个简单 backend 的 _一种_ 方式。

## 作为 frontend cloud 的 Vercel

除了 frontend-as-a-service offering，Vercel 还一直在 released 配套的 features，让它真正成为一个可以 build 你整个 application 的地方：

-   [**Edge Functions**](https://vercel.com/features/edge-functions) – 以 serverlessly 的方式 run server side / backend code，来 handle authentication、[experimentation](https://read.technically.dev/p/what-is-ab-testing-and-what-did-linkedin-do-wrong) 等事情。 
-   [**Analytics**](https://vercel.com/analytics) – 提供关于你的 site 的 performance 和 accessibility 的 statistics 和 dashboards
-   [**CLI / API**](https://vercel.com/docs/rest-api) – 与 Vercel 进行 interact programmatically，以执行 run deployments、run performance checks 等操作。

Edge Function 这部分大概是最值得关注的。虽然 [Serverless](https://technically.dev/universe/serverless) 和 functions as a service 并不是新 concept，但 Vercel 的 implementation 很有意思。在 AWS Lambda 这样的 service 上，你的 functions 通常是 deployed 在一个地方（单个 geographical region），而 Vercel 让这些 functions 在全球多个 locales 中 running。据他们的团队说，它比其他 providers 既 faster 又便宜。

如今，重要的 applications 通常仍然是 deployed manually 在某处的 servers 上（即使通过 PaaS 也是如此）——serverless 正在兴起，但还没有用于 core backend 这部分。这会改变吗？也许吧！

把所有这些 features 都考虑在内，如今把 Vercel 称为一个 **frontend **[cloud](https://technically.dev/universe/cloud)**** 大概更准确，也就是一组以 frontend 为中心、让 building apps 更容易的 services。在他们上周的 [conference](https://vercel.com/ship) 上，他们宣布了一批新 features，为这一说法提供了支撑：

-   **Storage**：简单的 object storage——可以想想 files、videos 等——但 embedded 在“the edge”，也就是世界各地靠近你的 users 的 servers 上（叫作“Vercel Blob”，这个名字念起来挺有趣）
-   **[Databases](https://technically.dev/universe/database)**：managed 的 [databases](https://technically.dev/universe/database)，首先提供 [key-value store 和 Postgres](https://technically.dev/posts/the-beginners-guide-to-databases)
-   **Visual editing**：只需 clicking 和 typing 就能 edit 你的 frontend 的能力 \[1\] 算是吧。其背后是与你的 content management system 的 integration，因此还是需要做 \*一些\* 工作。不过，它很酷。

如果你在想“哇，这听起来像一个 [cloud](https://technically.dev/universe/cloud)”，那你就想对了。cloud 为 developers 提供 managed 的 [infrastructure](https://technically.dev/universe/infrastructure)，让他们能够 build faster；Vercel 到这个阶段无疑已经是一个 cloud，但它是一个专注于 [**frontend**](https://technically.dev/posts/the-details-frontends-and-backends)、并 abstracting 其 backend 的 cloud。

围绕 security 和 code management 还有其他一些小公告，但上面这些才是重头戏。从我开始使用它到现在（那时它还叫 Zeit），看到 Vercel 从一个简单的 frontend deployer 逐渐变成一种能够妥善 build 和 run 整个 app 的方式，一直是件很棒的事。