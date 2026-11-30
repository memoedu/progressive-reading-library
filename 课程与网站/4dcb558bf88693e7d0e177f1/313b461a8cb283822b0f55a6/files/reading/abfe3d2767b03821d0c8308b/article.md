# 什么是 Serverless？

这是一个统称，指那些不要求你 manage 自己的 servers 的 apps 和 products。

## 简而言之（TL;DR）

[Serverless](https://technically.dev/universe/serverless) 是一个统称，指那些**不要求你 manage 自己的 servers** 的 apps 和 products。

-   每个 app 都 runs 在某处的一组 servers 上，而 managing 它们涉及 **high overhead**
-   Serverless 只是说，你的 app——或者你付费使用的 infrastructure——**不要求 server management**
-   实际上，人们用这个词来指 **function-based architecture**，而不是 app-based 的 architecture
-   每个主要的 [cloud](https://technically.dev/universe/cloud) 都有一个 serverless platform，其中最知名的是 ****AWS** 的 Lambda**

人们谈起 serverless 时，所指的东西五花八门，所以我们会从几个不同的角度来探讨它。重要的是，它正变得极其流行，而且未来大家可能都会以这种方式 ships apps。我说的是**未来**。

![people mean million](<media/cdc0ede6efd37a935826cf1cc221679ddbc07c76-200x200.gif>)

## 简单回顾：如今的 backends

如果你是一位正在 building 自己的 app 的 developer，如今你会如何 [deploy](https://technically.dev/universe/deploy) 你的 [backend](https://technically.dev/universe/backend)？

记住，你使用的大多数 apps 都有两个主要的 components：

-   一个 **[frontend](https://technically.dev/universe/frontend)**——也就是 user interface，通常位于 web browser 或 phone app 中 
-   一个 **backend**——也就是 app 的 logic 和 data，通常位于一个 [database](https://technically.dev/universe/database) 以及它上面的 [APIs](https://technically.dev/universe/api) 中

一个很好的 example 是 [Substack](https://substack.com/)，那群可爱的人帮我发送这些邮件和文章。Substack 有一个 [frontend](https://technically.dev/universe/frontend) 和一个 backend：

-   Substack 的 **frontend** 就是那个 [web app](https://technically.dev/universe/web-app)，我用它写文章、查看 [analytics](https://technically.dev/universe/analytics)，以及发送邮件。它是用 [HTML](https://technically.dev/universe/html)、[CSS](https://technically.dev/universe/css) 和 [Javascript](https://technically.dev/universe/javascript) written 的
-   Substack 的 **backend** 会 stores text、recipients 和 stats，也有用于 sending mail 和 adding subscriptions 的 APIs。它使用一个 database 和一种 backend language（也可能是 Javascript，不过这不是重点）

frontend 和 backend 会 work together，让你在最喜欢的 app 中 load 一个 page 时看到相应的内容。backend 通常是 app 中 build 和 deploy 起来最 _complex_ 的部分，因为它承受的“stress”最大，而且需要 scale appropriately。如果有 1,000 人同时使用你的 app，你的 database 就需要能够每隔几秒 handle 1,000 次 queries——所以你可以看出，情况很快就会失控。

#### 🔮 前置知识：Dependencies

如果你对这如何运作仍然有些不确定，可以读一读什么是 DevOps，以及 engineering teams 如何 deploy high performing apps。

当你想确保你的 database 和 APIs 能跟上 app 的 traffic 时，你有几个 options：

-   [Scaling](https://technically.dev/universe/scaling) **vertically**——无论你的 database 正在什么 [server](https://technically.dev/universe/server) 上 running，都让它变得 bigger、faster、stronger
-   Scaling **horizontally**——create 你的 server 的 copies，让每个都分担一点 load

Scaling vertically 真的很容易（你只需让 AWS 多吸走你一点钱），但并不完全 sustainable，也不 cost efficient；而 scaling horizontally 则是出了名的困难。

如果这种魔鬼交易还不够，scaling 还不是你在 running 自己的 backend 时会遇到的唯一问题。确保你的 servers 是 performant，这件事是 highly stack dependent 的，但很可能涉及：

-   首先对 servers 进行 Setting up，installing 各种东西，等等。
-   对你的 app 进行 Monitoring，确保 requests 正在 running smoothly
-   对你的 hardware 进行 Monitoring，以 check [CPU](https://technically.dev/universe/cpu-processor)、[RAM](https://technically.dev/universe/ram-memory) 和 [Disk](https://technically.dev/universe/disk-ssd-hdd) 的 utilization

这些只是 engineers 在 managing 自己的 servers 时需要处理的部分事情（尤其是当你的团队专注于 [DevOps](https://technically.dev/universe/devops) 时）。

#### 🚨 容易混淆的地方

Scaling 的需求也适用于 frontends。而 stack 中充当 frontend 和 backend 之间 glue 的部分——比如当你使用 NextJS 这样的 web framework 时——也需要 run 在某处的 server 上。因此，虽然我们这里主要讲的是 backend，但这有点 oversimplification。

## serverless 的几种 definitions

所以，如果上面讲的是与 servers 打交道，那么 serverless——在 _theory_ 上——就应该仅仅意味着任何_不_要求你使用 servers 的东西。但这个 definition 有点蠢，因为很多东西都不要求你与 servers 交互。如果你付钱让 GitHub 来 manage 你的 code repositories，那算 serverless 吗？Gmail 算 serverless 吗？

[在 X 上查看原帖](https://x.com/i/web/status/1379553278363631621)

为了在这片浑水中找清方向，我将在下面提出 serverless 的 3 种 definitions。第 3 种，也就是最后一种，最为重要，因为 developers 谈论它时通常指的就是这一种。

### 1) 作为 SaaS 的 Serverless

当你（也就是 developers）通过 SaaS 将 software stack 的任意部分 outsource 给 third party 时，从技术上说，那就是 serverless。举几个 examples：

-   使用 [GitHub](https://github.com/) 来 hosting code repositories
-   使用 [Auth0](https://auth0.com/) 来处理你的 app 的 [authentication](https://technically.dev/universe/authentication)
-   使用 [Datadog](https://technically.dev/posts/what-does-datadog-do) 来进行 monitoring
-   使用 [Stripe](https://technically.dev/posts/what-does-stripe-do) 来处理 payments

认识到所有这些 SaaS solutions 都让 developers 无需 build 和 maintain 自己的 [infrastructure](https://technically.dev/universe/infrastructure)，_确实_有用，但这通常不是我们说 serverless 时的意思。我把这叫作 MBA definition——也就是说，它没什么用。

### 2) 作为 PaaS 的 Serverless

再往 infrastructure layer 深入，把你的 infrastructure 的一部分 outsourcing 给我们喜爱的那些邻家 cloud providers 所提供的 managed services，也可以称为 serverless。下面是几个例子：

-   [Vercel](https://vercel.com/) 和 [Netlify](https://www.netlify.com/) 用于 frontends 和非常 light 的 backends
-   [Confluent](https://www.confluent.io/) 用于 event busses
-   [S3](https://aws.amazon.com/s3/) 用于 object storage

“serverless database”或“serverless frontend”这样的 terms 就适用于这种情况。

### 3) 作为 functions 的 Serverless

最后，serverless 最 specific 的 definition，就是 developers 大多数时候谈论的意思：它是一种通过 **functions** 而不是 monolithic apps 和 [endpoints](https://technically.dev/universe/endpoint) 来 deploying 你的 app 的 method。每个主要的 cloud provider 都有自己的对应 product：

-   AWS 有 [Lambda](https://aws.amazon.com/lambda/)
-   GCP 有 [Cloud Functions](https://cloud.google.com/functions)
-   Azure 有 [Functions](https://azure.microsoft.com/en-us/services/functions/)

所以换句话说，你不只是不必 manage servers——你还会把你的 app **deploy 为一系列 separate functions**，这与通常的做法_相当_不同。从这个意义上说，serverless 既是一种 architecture decision，也是一种 product。

\---

所以，这里基本可以总结为：当你看到“serverless”这个词时，一切都取决于上下文。人们也会试图借用这个 term，让自己听起来更高深——但正如我们已经看到的，许多“serverless” products 并不一定会 _replace_ 你_原本会_用 server 来做的事情。所以，要保持怀疑 🙂

## AWS Lambda 与对它不满的人

developers 说 serverless 时，通常指的就是 Lambda 这样的 Platforms。那么 Lambda（以及 cloud 伙伴们提供的其他 equivalent offerings）究竟做什么？

-   在 Lambda 中，你把你的 code deploy 为 separate、logically independent 的 **functions**
-   你可以 manually **trigger** 那些 functions，也可以通过 AWS ecosystem 中 defined 的 **events** 来触发它们

你的 app 中可能有一个 single function，负责把一个新的 user inserts 到 database 中。你不必把它与其他所有 functions 一起 running 在一个 central server 上，而是可以把它们全部 separately upload 到 Lambda，再从你的 frontend trigger 它们。确实如此，Lambda 的 [UI](https://technically.dev/universe/ui) 让你只需把 code paste 到那里，作为一个 function：

![aws lambda function](<media/3857564b071cca407975c7951b54cc8b83cda383-1334x646.png>)

_（感谢 [Daniel 提供 screenshot](https://itnext.io/creating-aws-lambda-applications-with-sam-dd13258c16dd)）_

一旦你 trigger 那个 Lambda function，AWS 就会负责 spinning up 一个 server，或把它 allocating 给已有的 server。因此，它叫 serverless。

但我们竟然把这当成 serverless 的 definition，实在非常讽刺，因为 Lambda 实际上_几乎算不上_ serverless。原因是：

1.  **Lambda 不是 database**。你仍然需要 database，还得操心它的 scaling 等事情。
2.  **你需要为 Lambda functions 进行 size**。你必须提前为 Lambda functions [allocate a specific amount of RAM](https://aws.amazon.com/lambda/pricing/)。我也不知道，这听起来就像 server……

这就是为什么在实践中，Lambda 及其同类的大多数用途往往是处理 **app 的 non-core parts**。网站上的大多数 [customer case studies](https://aws.amazon.com/lambda/resources/customer-case-studies/) 谈论的都是 image pipelines、analytics 或一般的 [machine learning](https://technically.dev/universe/machine-learning) 之类的事情。High growth startups 通常并不在 Lambda 上 running 它们的 core app logic（至少在有人证明我错了之前是这样）。

#### 🔍 深入看看

确实如此，AWS 为自己的 managed database service——RDS——built 了一个 proxy service，好让它能 connect 到通过 Lambda running 的 functions。因此，在他们的“serverless” product 的 features page 上，他们告诉你的却是如何与 app 中“server-full”的 parts 打交道。这是不是有点奇怪？

这是如今 function-driven architectures 的一个问题——developer experience 还不够到位，尤其是在 locally developing functions，然后再把它们 uploading 到 cloud 这方面。就我个人而言，我曾在一个 project 中使用 [GCP Cloud Functions](https://cloud.google.com/functions)，体验简直_令人抓狂_——我需要 test passing 一种 specific data type，但基本没有 tooling 能让我在自己的笔记本电脑上 mock 或 run 它。这就是为什么我们看到一些 [frameworks](https://technically.dev/universe/framework)，例如 [SST (Serverless Stack)](https://docs.serverless-stack.com/)，正试图为 Lambda 这样的 platforms improve DevEx。

与此同时，我们在 database 领域看到了更多有意思的东西。[Fauna](https://fauna.com/pricing) 自称是 serverless，并且只按 usage 向你收费（不是根据 server size 或类似的东西）。BigQuery 是一个 [popular data warehouse](https://technically.dev/posts/the-details-data-warehouses)，它无疑是 serverless。大家的共识是，我们在这方面仍处于起步关口，但这绝对值得持续关注。