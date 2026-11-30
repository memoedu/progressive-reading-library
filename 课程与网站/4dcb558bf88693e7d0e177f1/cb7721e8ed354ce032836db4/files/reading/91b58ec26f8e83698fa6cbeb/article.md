# Cloudflare 是做什么的？

Cloudflare 提供 networking tools，帮助公司将其 apps 进行 globally 且 securely 的 distribute。

## 简而言之（TL;DR）

Cloudflare 提供 **networking tools**，帮助公司以 **secure way** 将其 apps 进行 globally 的 distribute。

-   为了确保无论你的 users 在哪里，你的 apps 和 sites 都是 fast，developers 会将其 site 的 copies 放在遍布全球的 data centers 中，这称为 **CDN**
-   Cloudflare 提供一个规模庞大、super fast 的 CDN，带有 **built in security features**，以 prevent 针对你的 site 的 attacks
-   随着时间推移，他们添加了 **adjacent products**，例如 [serverless](https://technically.dev/universe/serverless) workers、load balancing、video streaming 和 serverless storage

Cloudflare 早在 2019 年就 [IPO'd](https://www.sec.gov/Archives/edgar/data/1477333/000119312519222176/d735023ds1.htm)，此后不断发展，在 2024 年 generate 了超过 $1.67 billion 的 annual revenue \[1\] Revenue $1,669,626（截至 December 31, 2024 的 Year Ended），并拥有近 238,000 名 paying customers \[2\] 引自 Cloudflare 最近的 10-K filing：截至 December 31, 2024、2023 和 2022，paying customers 的 number 分别为 237,714、189,791 和 162,086。——所以他们肯定做对了些什么。让我们来看看究竟是什么！

## 为什么 investors 关注 Cloudflare

Cloudflare 的 CDN 最有意思的地方，或许在于：虽然它的 _core_ 职责是向 users 非常 quickly 地 serve static assets，但他们还在此基础上添加了一些很有吸引力的 features，让 product 更加令人心动——这些 features 的基础就是 **security**。Cloudflare 的 CDN 会 protects 你的 site，使其免受 **DDoS**，即 Distributed Denial of Service attacks；在这类 attacks 中，attackers 试图通过向你的 site 发起大量 requests 来 take down 它。

随着时间推移，他们添加了 **adjacent products**，例如 serverless workers、load balancing、video streaming 和 serverless storage。Cloudflare 已经证明，市场对他们在 networking infrastructure 上采取的 platform approach 存在巨大的 demand。

## 基础知识：Content Delivery Network

每个 website 或 app 基本上都可以分成两个部分：

1.  **Static assets** - 不会 change 的东西
2.  **Dynamic assets** - 会 change 的东西

Static assets 通常包括 images（logos、product images 等）、fonts，以及 site 上大多数 pages 的 skeletons——这些东西很少 change，因此有了“static”这个名称。

另一方面，Dynamic assets 是不断 changing 的东西——而且通常因 user 而异。引用一下 [Web App 是什么](https://technically.dev/posts/whats-a-web-app)那篇文章中的话：

> _想想你的 Twitter homepage：这里有很多东西不怎么 change。左侧 tabs 的 order 和 text、logo、search bar——所有这些对每个人来说都一样。但 feed 中显示的内容、左侧“profile”旁边我的小照片，以及右侧的 trending tweets——这些都是 dynamic 的。如果让我猜，这就是 Twitter page 在放入 dynamic content 之前的样子：一旦你 log in，Twitter 就会将你的 profile photo（他们将其 stored 在自己的 _[database](https://technically.dev/universe/database)_ 中）adds 到那两个灰色小圆圈里，并根据他们认为你想看的内容，用相应的 tweets 和 trending topics 来 populates 你的 feed。_

![twitter interface](<media/1db4fe7e387efac5de65f6881374c508a7ca5847-1456x745.png>)

![twitter dark mode](<media/79d98f98f0590ce2b8b55a087c9a6eabf6fe14b9-1456x745.png>)

static assets 与 dynamic assets 之间的 separation _非常重要_——因为它决定了你能让自己的 site 或 app 达到 **多 fast**。Static assets 的 distribute 成本低，也很容易——你可以将 copies 放在世界各地的 [servers](https://technically.dev/universe/server) 上，当 user visits 这个 site 时，就从距离他们 closest 的 server 向他们 send 这些 assets——无论它位于新加坡还是弗吉尼亚州。另一方面，Dynamic assets 要进行 geographically 的 distribute 就 _困难得多_，而且往往位于一个或少数几个 centralized servers 上。Dynamic content 由一个 [API](https://technically.dev/universe/api) backed，而这个 API 很可能又建立在一个 [database](https://technically.dev/universe/database) 之上，也就是说，它远比一堆 [HTML](https://technically.dev/universe/html) 或 [CSS](https://technically.dev/universe/css) 更 complex。

#### 🔍 深入了解

content 可以是 dynamic，并不一定意味着它是在 server 以外的地方被 _generated_ 的——不同类型的 apps 可以使用 _server side rendering_ 或 _client side rendering_。这场争论一直反复不休，不过 server side rendering 正在[重新流行起来](https://nextjs.org/docs/basic-features/pages)。

这就是 **Content Delivery Network**（CDN）发挥作用的地方。它是由遍布世界、geographically diverse 的 servers 组成的 network，你可以将自己的 static assets store 到那里，而不必自己 building data centers。如果这听起来像 [public cloud](https://technically.dev/posts/whats-cloud)，那是因为它确实就是——AWS 有自己的 CDN product（[Cloudfront](https://aws.amazon.com/cloudfront/)），GCP 和 Azure 也一样。你只需将自己的 static assets 放在那里，他们就会负责从距离 users closest 的 data center 来 serving 他们。这意味着 apps 会更 faster。

## Cloudflare 的 core product：CDN

Cloudflare 的 core product 正是这个——[一个 big、fast 的 CDN](https://www.cloudflare.com/cdn/)。不过，特别之处在于，他们 implement 它的方式有点不同寻常——采用 middleman tactic。

你并不像使用 [Netlify](https://www.netlify.com/) 或 [Vercel](https://vercel.com/) 时那样，让 Cloudflare 对你的 static assets 拥有 direct _access_，而是将它用作 [DNS](https://technically.dev/universe/dns)，即 Domain Name System。这意味着，你信任他们，让他们将你的 _domain_——例如 [technically.dev](https://technically.dev/)——route 到你实际的 servers。第一次有人从自己的 browser 向你的 site 发起 request 时，Cloudflare 会充当 middleman，并将该 request _forwards_ 到你的 servers。然后，他们会在自己的 network 中对 response（即 static files）进行 _[cache](https://technically.dev/universe/cache)_，将其 replicate 到他们的数百个 data centers，并在下次有 user 请求时 deliver 它。

![cdn diagram](<media/30e7f75b519f53f31242a026ff58a72e78e021d2-1795x840.jpg>)

用外行的话来说（毕竟我们都是外行），这有点像 franchise。McDonalds 的总部（server）决定 branding 和 product suite 是什么样的，所有 franchises（CDN 上的 servers）都照着做。当总部想做出改变时，例如加入 McRib（拜托了，上帝），所有门店都需要撤下菜单并更新。这就是 **invalidate 这个 **[cache](https://technically.dev/universe/cache)**** 的意思——它告诉 Cloudflare 的 servers，static assets 已经 changed，需要对它们重新 re-request。

![layman terms laypeople](<media/176a06366cb57c09af19e9ba814b9b91fc47a9ac-856x480.gif>)

如果你曾见过上面的 screen，你就用过 Cloudflare。虽然 Cloudflare 的 CDN 的 _core_ 职责是向 users 非常 quickly 地 serve static assets，但他们还在此基础上添加了一些很有吸引力的 features，让 product 更加令人心动——这些 features 的基础就是 **security**。Cloudflare 的 CDN 会 protects 你的 site，使其免受 **DDoS**，即 Distributed Denial of Service attacks；在这类 attacks 中，attackers 试图通过向你的 site 发起大量 requests 来 take down 它。这是一种出了名的、备受关注的 hacking 方法，Cloudflare 甚至[在自己 site 上列出了一份值得报道的 DDoS attacks 清单](https://www.cloudflare.com/learning/ddos/famous-ddos-attacks/)。

## Cloudflare 的 product suite

除了 DDoS-protected CDN，Cloudflare 还在 [networking](https://technically.dev/universe/networking) 领域提供_很多_其他东西。这里没法一一介绍，所以我们会讲几个有代表性的 examples：

### Cloudflare Workers（Cloudflare 工作器）

[Cloudflare Workers](https://workers.cloudflare.com/) 让你不再局限于 _static_ assets，还能 write 在 Cloudflare 的 distributed network 上 run 的 _[scripts](https://technically.dev/universe/script)_（想想 [Javascript](https://technically.dev/universe/javascript)、C+ 等）。这与 [AWS’s Lambda](https://aws.amazon.com/lambda/) 是 similar 的，而且大有希望让 developers 完全跳过 [infrastructure](https://technically.dev/universe/infrastructure)，只需关心 application code。最近，Cloudflare 也开始 supports [storing persistent data via a key-value store](https://www.cloudflare.com/products/workers-kv/)。

![web app workers](<media/468aae2c6a8b890a4c5ac6cdce86b41340a5b9e2-2220x1586.png>)

### Video Streaming（视频流传输）

[Cloudflare Stream Delivery](https://www.cloudflare.com/products/stream-delivery/) 让你使用 Cloudflare 的 CDN，快速向世界任何地方 stream video。这其实是个相当棘手的 problem，尤其是如果你还记得 [HQ Trivia](https://en.wikipedia.org/wiki/HQ_\(video_game\)) 早期的情况。

### Rate Limiting（速率限制）

Cloudflare 在其 CDN 上用来 block DDoS attacks 的同一种 technology，也可以用来 [prevent other types of attacks](https://www.cloudflare.com/rate-limiting/)（当然，要付费），并且更一般地说，可以具体规定谁能 access 你的 site。

### Load Balancing（负载均衡）

如果你的 website 的 traffic 多到一个 server 无法 handle（🤞），你可能就会有多个。Load balancers 在你的 user 和 servers 之间充当 intermediary——每个 request 都会 hits 这个 Load Balancer，再由_它_决定将这个 request send 到哪个 server，通常是根据 round robin 之类的机制。Cloudflare [provides this as a service](https://www.cloudflare.com/load-balancing/)，AWS 等公司也是如此。

这些 products 单独来看，很少有特别吸引人的，但把它们 aggregated 到同一个 [UI](https://technically.dev/universe/ui) 和 billing platform 中，它们作为一个 ecosystem 就开始显得有意义了。

Cloudflare 最大的 advantages 之一来自其 scale——因为他们 handle 的 internet traffic 实在太多，所以能够与 Internet Service Providers (ISPs) 谈成有利的 deals，将 equipment 直接 place 在这些公司的 data centers 中 \[3\] 摘自 Cloudflare 最近的 10-K filing：鉴于我们拥有庞大的 customer base，以及我们 manage 的海量 Internet traffic，我们能够与 Internet service providers (ISPs) 达成互利的 agreements，让我们可以将 equipment 直接 place 在他们的 data centers 中，从而降低我们的 bandwidth 和 co-location expenses。。这样做会大幅 reduces Cloudflare 的 bandwidth 和 hosting costs，你懂的，这有利于 bottom line，也有利于开发能以 thinner margins 来 operate 的新 products。

\---

从 strategically 的角度看，Cloudflare 处在一个有意思的位置。我通常会觉得他们是家_无聊_的公司——当然，networking 领域的一切都很无聊——但他们如今拥有的 product suite 其实相当吸引人。@sperand\_io 的这段话很好地概括了这一点：

![](<media/d33ff8fba2d985794fd224c273796a3d65c9cbae-1202x496.png>)

Cloudflare 的任何一项东西单独来看，都没有特别令人兴奋，但他们已经让自己占据了拥有 [distribution](https://technically.dev/universe/distribution)（即 CDN）的位置，因此在其上 adding serverless (Cloudflare Workers) 的做法实际上取得了相当不错的效果（而且根据我与 engineering teams 打交道的经验，这个 product 很受欢迎）。值得留意。

## 延伸阅读

-   [The Cloudflare S-1](https://www.sec.gov/Archives/edgar/data/1477333/000119312519222176/d735023ds1.htm) has good contextual information on how they view the business, and more financial info
-   Cloudflare has an [entire learning section on their site](https://www.cloudflare.com/learning/what-is-cloudflare/) dedicated to explaining what they do!