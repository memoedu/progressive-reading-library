# Next.js 是什么？

你的下一个 vibe-coded app 很可能会用这个 web framework 来 built。

## 简而言之（TL;DR）

[Next.js](https://nextjs.org/) 是一个 web [framework](https://technically.dev/universe/framework)，供 [React](https://technically.dev/universe/react) 使用。只要你遵循几条规则，它就能帮助 developers（如今也包括 agents）用 React 快速、轻松地 create web applications。

-   我们习以为常的神奇体验——type in 一个 URL，就能 see 一个 website——依赖于后台发生的无数复杂事情
-   **Web frameworks** 帮助 developers 少操心那无数事情的具体安排，多关注他们真正想 build 的 website
-   大多数 web frameworks 都是 specific to 某一种 **programming language** 的，比如 Django 对应 Python，Rails 对应 Ruby
-   **Next.js** 是如今最受欢迎的 web frameworks 之一。它是免费的，也是 [open source](https://technically.dev/universe/open-source) 的，但由 Vercel 团队 managed

你在 browser 中 loaded up 过的几乎每个 website 或 app，都在使用某种 web framework，而它们也是 open source [infrastructure](https://technically.dev/universe/infrastructure) ecosystem 中最关键的一些组成部分。

## 背景：web framework 究竟是什么

要理解 Next.js，你首先需要理解 web framework 在 developer 的日常工作中发挥的一般作用。而要理解 web framework，就要理解当你 load 一个 web page 时，幕后发生的种种不可思议的事情。那么，当你把 `mail.google.com` type 到 browser 中时，**究竟会发生什么** 1 懂技术的读者看到这是一道常见的 software engineering 面试题，想必会笑出来；这道题迟早会出现。？

我就不让你费心去考虑那些_实在_太 low level 的东西了，比如 signals 在空中 traveling 之类的事情。下面是整个过程的大致情况：

1.  你把 `mail.google.com` type 到 browser 中，然后按下 enter
2.  browser 会确定哪个 [IP address](https://technically.dev/universe/ip-address) 是那个 `mail.google.com` URL 所 maps to 的
3.  browser 会 connects（或尝试 connect）到具有那个 IP address 的 [server](https://technically.dev/universe/server)
4.  browser 会向 server requests 那个 web page，使用的是 [HTTP](https://technically.dev/universe/http)
5.  server 会 responds，给出 webpage，或者给出它无法 return 这个 web page 的原因
6.  browser 会向你 shows 那个 webpage，或者说明为什么 failed

![](<media/ad438ff21b3aa74a8df7dcbfb809f7119bd9b8a6-1456x910.jpg>)

主要 steps 就是这些，可能还会多几个或少几个。[DNS](https://technically.dev/universe/dns)——那个让人闻风丧胆、把 URL 与你的 app 的 server(s) 的 IP address connects 起来的 system——负责前两个 steps。web frameworks 发挥作用的地方是 **steps 3, 4, and 5**——也就是 browser requests 你想要的 web page，而 server 把那个 webpage sends 回给你的时候。

这一切表面上可能看起来很简单，但实际上远非如此。一个从零开始做 app 的 developer，往往会发现自己在琢磨：

-   对于不同的 URLs，我该如何挑选哪个 file 中的 code 会被 returned？
-   如果有人 requests 一个不存在的 web page，会发生什么？
-   我该如何 organize 不同的 pages，让它们位于不同的 URL routes 下？（例如 \`[mail.google.com/filters/filter-1](http://mail.google.com/filters/filter-1)\`）
-   我该如何把某些 pages restrict 给已经 signed in 的 users？

你的 server 需要像空中交通管制员一样，决定哪些飞机降落、何时降落、在哪里降落。各种各样的飞机有各种各样的需求，requests 不断涌入，而 building 用于 handle 这一切的全部 programming logic，需要做大量工作。这就是 web framework 派上用场的地方：它为你提供一个好用、舒适的 environment，里面具备替你完成所有这些事情所需的 building blocks。

#### 🚨 容易混淆，注意

“web framework”这个 term 的含义可能非常宽泛，有些 developers 可能会用它指代任何处理 web 的 framework，包括 React 或 Redux 这样的 frontend frameworks。在这篇文章中，我解释的是更传统的那一类，它处理的是 web server 的基础事务。

Web frameworks 通常是 **programming language specific** 的，也就是说，你想使用哪种 programming language，就会有相应的不同选择。举几个例子：

-   如果你的 [backend](https://technically.dev/universe/backend) 使用 **Python**，你可以使用 [Django](https://www.djangoproject.com/) 或 [Flask](https://flask.palletsprojects.com/en/3.0.x/)
-   如果你的 backend 使用 **Ruby**，你可以使用 [Rails](https://rubyonrails.org/) 或 [Rack](https://github.com/rack/rack)
-   如果你的 backend 使用 **Java**，你可以使用 [Spring](https://spring.io/)
-   如果你的 backend 使用 [JavaScript](https://technically.dev/universe/javascript)，你可以使用 [Next.js](https://nextjs.org/)、[Angular](https://angular.io/)、[Meteor](https://www.meteor.com/)，还有很多……

如果你使用 Next.js 这样的 framework，做事就会有特定的、明确规定的方式；如果你接受它们的 system，就可以避开所有 low level HTTP 工作，让 apps 快速 up and running。每个 web framework 对上面那些问题都有不同的回答方式——有些略有不同，有些则大不相同——而 developer 选择哪一个，既取决于他们选择的 programming language，也取决于他们喜欢哪些回答、不喜欢哪些回答。

## Opinionated web frameworks 与 general purpose web frameworks 的对比

在 web frameworks 的世界里，有些类型更 opinionated，有些则没那么 opinionated。如果挑选一个 web framework 有点像加入俱乐部——只要你同意遵守规则，就能获得组织安排和特殊待遇——那么 opinionated web frameworks 就是规则_特别多_的俱乐部。有组织安排不一定是好事或坏事。安排越多，就越容易做出选择，并 standardize 出好的 output。但如果你不喜欢这些规则，用起来就不会愉快。

为了说得更具体一些，我们可以看看两个受欢迎的 Python web frameworks：Django 和 Flask。[Django 是一个 opinionated web framework](https://hackernoon.com/opinionated-or-not-choosing-the-right-framework-for-the-job-6x1u2ga0)，而 Flask 是一个 un-opinionated web framework。这具体体现在哪里呢？

Django 有很多规则：

-   Files 需要放在特定的 folders 中，否则 Django 就不会 recognize 它们，也不知道该把它们 send 到哪里
-   你需要 create 一个具有特定 name 的特定 file，来 specify 你希望不同的 web pages 位于哪些 URLs
-   要 create web page templates，你需要遵循 Django 特定的 syntax 和 file structure

但正因为这些规则如此 rigid，你才能获得许多在拥有完全 flexibility 时无法获得的价值。Django 随附一个 built-in [admin panel](https://read.technically.dev/p/what-do-internal-engineering-tools)，用于 managing 你的 user data，还附带一个 [ORM](https://technically.dev/universe/orm)，以便与你选定的 [database](https://technically.dev/universe/database) 顺畅配合。此外还有许多其他好用的东西，比如 automatic sitemaps、一个 RSS feed 等。

#### 🖇 工作中的例子

我在 Retool 工作时，Django Admin Panel 是我们在销售时必须与之竞争的最大 competitive alternatives 之一。

另一方面，Flask 并不是 opinionated。你需要 manually define 每个 URL，以及它 maps to 哪个 web page。你需要 manually 逐一写明你希望某个 URL support 的每一种可能的 HTTP method，并将其 hard code。从某种意义上说，这些 building blocks 是 lower level 的——你能用它们做的事情多得多，但入门所需的时间也长得多。

Opinionated 并没有好坏之分：某些 projects 和某些 developers 更适合某一种特定类型的 web framework。这确实取决于许许多多的因素。

## Next.js 是一个面向 JavaScript、具体而言是面向 React 的 opinionated web framework

![](<media/231af133fcfac1859b9915208134a18d237950ed-1456x869.png>)

这番冗长的背景介绍（抱歉）终于把我们带到了 Next.js。它和其他 web framework 一样，也是一个 web framework，但有 3 件主要的事情你会想要了解：

1.  **Next.js 是 highly opinionated 的。可以说极其如此**

Next.js 是一个教科书式的 opinionated web framework。它有数不清的规则：files 需要放在哪里、你需要给 functions 起什么名字，等等。但好处是，它的入门简单得令人难以置信。

例如，如果我想为 technically.dev website 在 technically.dev/sponsorships 处 create 一个新的 page，我就_必须_在名为 pages 的 folder（或较新 versions 中名为 app 的 folder）里 create 一个 `sponsorships.js` file。但 Next.js 会负责实际 creating 那个 page，以及在有人输入那个 URL 时 serving 它的全部工作。

![](<media/f4b7107f8455e212679e5566cb6896b1541fabd5-512x756.jpg>)

2.  **Next.js 是 specific to React 的**

大多数 web frameworks 都是 specific to 某种 programming language 的；Next.js 则既是 specific to 某种 programming language（JavaScript）的，也是 specific to _另一个 framework_——[React](https://technically.dev/posts/whats-react) 的。如果你没听说过 React，它是一个用于 building interactive UIs 的 framework——有些人也会称它为 web framework——就像你现在阅读本文所用的这个 UI 一样。

不论好坏，React 都是如今 developers 用来 build frontends 的 standard tools 之一，而 Next.js 则完全押注于它。如果你想使用 Next.js，就需要使用 React。

3.  **Next.js 专注于 performance**

与许多其他 web frameworks 不同，Next.js 的 feature set 很大程度上专注于帮助你让自己的 website 变得 faster 和 more efficient。举几个例子：

-   你可以告诉 Next.js 某个给定的 page links to 哪些 pages，它就会 automatically preload 它们，这样，如果某个 user clicks 一个 link，下一个 page（无意双关）就会 load fast
-   你可以告诉 Next.js，你是否希望某个东西 [render](https://technically.dev/universe/render) [在 server 上还是在](https://technically.dev/posts/whats-react) [client](https://technically.dev/universe/client) 上
-   Next.js 会 automatically handles [caching](https://read.technically.dev/p/whats-a-cache)，因此你的 app 不需要每当有人 loads 一个 page 时都 run requests

这一切的 TL;DR 是：有一条清晰的路径，可以让你的 Next.js 变得非常 fast 且 performant，而不需要自己 build 大量 middleware。

就我个人而言，我 built 的几乎所有 projects 都使用 Next.js，包括获奖的2 并未获奖 [technically.dev](https://technically.dev/) website。它既容易入门，又装满了 advanced features。

## Vercel 对阵 Cloudflare，门票开售

Next.js 的处境有点奇怪，因为尽管它本身是 free 和 open source 的，却由一家 for-profit company（Vercel）owned 和 maintained。据我所知，其他任何 web frameworks 都不是这种情况，或许 [Gatsby](https://www.gatsbyjs.com/) 除外。而且，由于 Vercel 运营着 Next.js，他们得以在两者之间 build 一些非常方便的 integrations。

Vercel 提供了一种 frontend [cloud](https://technically.dev/universe/cloud)——类似 AWS，但面向你的 [frontend](https://technically.dev/posts/the-details-frontends-and-backends)，而不只是 databases 或 app servers。因此，当你 [deploy](https://technically.dev/universe/deploy) [你的 Next.js app](https://vercel.com/solutions/nextjs) [_到_](https://vercel.com/solutions/nextjs) [Vercel](https://vercel.com/solutions/nextjs) 时，你会得到一系列不错的 features，例如 automatic [API](https://technically.dev/universe/api) generation、非常 fast 的 builds，以及当你的团队对 app 所在的 GitHub repository 做出任何 changes 时 automatically redeploy 你的 app 的能力。

并不是每个人都对这种情况感到满意。他们觉得，Vercel 的 for-profit 性质与 [Next.js](http://next.js/) 的 open source 存在方式构成了 conflict of interest——这导致了 undocumented behaviors、roadmap 和 releases 不够清晰，以及围绕 Next 的 OSS ecosystem 整体上不那么活跃。重大的 security incidents，例如[这一起](https://vercel.com/blog/postmortem-on-next-js-middleware-bypass#next-steps)，往往会重新点燃这场经年不休的讨论（例如，参见这篇 Netlify [blog post](https://www.netlify.com/blog/how-we-run-nextjs/)）。

最近，这一切集中爆发：借助 AI agents 的神奇力量，Cloudflare [得以](https://blog.cloudflare.com/vinext/)自行“rebuild”[Next.js](http://next.js/) 并将其 release。他们最初在 X 上发布的帖子将这次 release 描绘成一种摆脱 Vercel 团队邪恶魔爪的“解放”，这显然让 Vercel 团队很不高兴。[随后便是一番唇枪舌剑](https://blog.pragmaticengineer.com/the-pulse-cloudflare-rewrites-next-js-as-ai-rewrites-commercial-open-source/)，例如：

![](<media/d57e2fc2021f1b08a9bbb5ea3668e3b895cbd9de-1194x794.jpg>)

现在，Vercel <> Cloudflare 之间至少算是有了些过节，例如这场围绕 forking just-bash 的[近期争执](https://x.com/cramforce/status/2033285112478171373)。各位，这互联网真让人不得不爱。

![](<media/b3a9ae9c5dd7bfe1c3eeb5a8ae9bca3251419450-1184x302.jpg>)

