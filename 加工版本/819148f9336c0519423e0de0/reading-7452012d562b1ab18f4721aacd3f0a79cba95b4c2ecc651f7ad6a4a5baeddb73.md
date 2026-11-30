# Postman 能做什么？

Postman 是一套 tools，帮助 developers build、test 和 use internal 和 external API endpoints。

## 简而言之：TL;DR

Postman 是一套 tools，帮助 developers **build、test 和 use **[API](https://technically.dev/universe/api)** endpoints**。

-   整个世界几乎都是由 APIs 构成的，而 developers 在 working with 它们上花费了**大量 developer hours**
-   working with APIs 的 default 方式是通过 **`cURL` 中的 terminal**，或你喜欢的 programming languages 中的 **client libraries**
-   Postman 为 developers 提供了好用的 **UI，用于 working with APIs**：making requests、authenticating、testing，甚至还有 permissions

在撰写本文时，这个 platform 上有超过 20M developers（至少他们的网站是这么说的），所以它相当受欢迎！

## 这是一个 API-First 的世界

software 中几乎所有东西都只是一堆 [APIs](https://technically.dev/universe/api)——所以，理解 Postman 意味着理解那些 APIs 是什么、能做什么，以及最重要的，developers 如何 work with 它们。

#### 🔮 前置依赖：Dependencies

如果你还没读过，不妨看看 Technically 关于 [API basics](https://technically.dev/posts/whats-an-api) 和 [working with APIs 101](https://technically.dev/posts/apis-for-the-rest-of-us) 的文章。本节会简要谈及 APIs，但如果想深入了解，你会需要读读这些文章。

我们先简要回顾一下 APIs 的历史。最早得到 widely adopted 的 API protocol 叫作 SOAP，它早在 1998 年就 released 了。如今，最常见的 protocol 是 REST，它于 2000 年 released。

不过，这些只是 protocols（blueprints）；真正重要的是 developers _用它们做了什么_。Amazon 和 eBay 在 2000 年代初期 create 了一些最早的 partner APIs。2000 年代中期，Twitter 和 Facebook release 了 [public APIs](https://technically.dev/universe/public-api)。但 [Amazon Web Services (AWS)](https://technically.dev/posts/aws-for-the-rest-of-us) 的 release 和 iPhone 的推出，才是真正推动 API-first 世界形成的两个催化因素。AWS 向我们展示了 web APIs 可以被用于 deploy [infrastructure](https://technically.dev/universe/infrastructure)——而不只是 interact with 一个 [database](https://technically.dev/universe/database)——这改变了公司的经营方式。iPhone 开启了“一切都是 mobile”的阶段，让 [Twilio](https://technically.dev/posts/what-does-twilio-do) 和 Google Maps 等 products 得以涌现，它们的 APIs 后来成为 mobile development 不可或缺的一部分。

你使用的每一款 software 都是 internal、public 和 partner APIs 的 collection，带有不同程度的“面孔”或 [frontends](https://technically.dev/posts/the-details-frontends-and-backends)。如果你曾用 Zapier 在 inbox 每出现一封新 email 时，就在 CRM 中 create 一个新 record，那么你就是通过一个漂亮的 [frontend](https://technically.dev/universe/frontend) 来 interact with 那些 APIs。

那么，developers 到底如何 _use_ 这些 APIs？有几种方式：

-   [`cURL`](https://curl.se/) 是一种流行的 command line tool，用于从你的 [terminal](https://technically.dev/universe/terminal) 中 making API requests
-   [Client](https://technically.dev/universe/client) libraries，以特定的 programming languages 编写，例如 Ruby 或 [Javascript](https://technically.dev/universe/javascript)
-   由 API provider 提供的 UIs（比较少见）

随着公司里越来越多的 non-developers 需要 interact with 各种 APIs，而现有 tools 在 collaboration 方面又不够理想，人们开始需要一套专门用于 testing 和 working with APIs 的 toolkit。

在 [2012](https://blog.postman.com/how-we-built-postman-product-and-company/) 年，Abhinav Asthana 决定把自己的 API testing 业余项目 release 到 Chrome Web Store。它很快就积累了五十万 users（！），于是他迅速把它从一个业余项目变成了一家真正的公司。这家公司就是 Postman！

## 作为 product 的 Postman

Postman 是一个“API platform”——得承认，这个描述既不太有用，也不太具体——它有许多不同的 products，可以帮助你 design、build、test 和 iterate on 你的 APIs。你可以把它看作 APIs 的 development environment。我们会在这里介绍 Postman 的一些 products 和 features，不过，如果你想深入了解，可以看看[他们的这个网站](https://www.postman.com/product/what-is-postman/)。

### API Client（API 客户端）

这是我初次偶然发现 Postman 时，最让我兴奋的 product。`cURL` 是一个很棒的 command line tool，但用起来有点令人望而生畏，而且它的 output 很难 parse。通过 Postman 的 client，你可以 explore、debug 和 test 针对 [HTTP](https://technically.dev/universe/http)、REST、SOAP、[GraphQL](https://technically.dev/posts/whats-graphql)，甚至 WebSockets 的 API requests。所有内容都经过 formatted，非常便于阅读，而且还有对 [authentication](https://technically.dev/universe/authentication) 的 built in support。至少可以说，比起在 terminal 中 writing `cURL` requests，这种体验要好得多。

通过 [Postman Collections](https://www.postman.com/collection/)，你可以 save 自己的 API requests 以便 reuse，并与队友 share 它们。以前我和团队一起 build 简单的 internal tools 时，能用 API Client 轻松 interact with 不同的 APIs，感觉非常棒。我可以 store 自己的 credentials 和 settings，而不用每次使用 command line 时都记着它们。Postman 的 [UI](https://technically.dev/universe/ui) 还帮助我了解有哪些 parameters 可用，此外，它还为 request headers 和 body 提供 autocomplete。

![twitter api single](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/819148f9336c0519423e0de0/media/e3be3b74adb7be429b8f7279f41fb37c295beb86-1200x768.png>)

### API Documentation（API 文档）

developers 在 working with 一个新的 API 时，Documentation 是他们最先查看的 resources 之一（显然如此），但在 developer 的待办清单上，_writing_ 这些 documentation 通常是 low priority。

例如，我在 GitHub 工作时，我们的一个 API 中有一个 [query](https://technically.dev/universe/query) param，`?w=1`，它会 ignores diff view 中的 white space。它从 2011 年就存在了，却从未被 documented，直到 2018 年才终于[被 turned into 一个 button](https://github.blog/2018-05-01-ignore-white-space-in-code-review/)。如果你正在用 [OpenAPI specification](https://www.openapis.org/) designing 自己的 API，Postman 会为你 automatically create documentation，让你更容易尽可能保持 documentation 的及时更新。

![postman api overview](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/819148f9336c0519423e0de0/media/e6bf245c33b6ea885cdafc40e281990bf3b7ff40-1200x768.png>)

### API Builder（API 构建器）

Postman 不只是用于 _using_ 别人已经 built 的 APIs——它还具有帮助你 build 和 design 自己的 APIs 的 functionality。[schema](https://technically.dev/universe/schema) editor 会使用其 built-in linting engine（基本上就是 code spell check）来 validate 你的 specifications，而 API Builder 会通过帮助你进行 versioning、testing 和 developing，让你能够 manage 从 creation 到 [deployment](https://technically.dev/universe/deploy) 的 lifecycle。

![slack web api](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/819148f9336c0519423e0de0/media/7a534f7e968af58ee5aa458cf809862604f20204-1200x768.png>)

### API Testing（API 测试）

building APIs 的一部分就是 testing APIs，并确保 requests return 它们预期应当 return 的内容、edge cases 得到 properly handled，等等。Postman 让你能够轻松地 test 你的 APIs，并将这些 tests integrate 到你的 [CI/CD pipeline](https://technically.dev/posts/whats-cicd) 中，所使用的是它们的 [Newman command line Collection Runner](https://learning.postman.com/docs/running-collections/using-newman-cli/command-line-integration-with-newman/)。

![postman echo test](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/819148f9336c0519423e0de0/media/d69d7af1fd81f6beff2fb05f2b183ef07ebd3601-1200x768.png>)

### API Network 和 permissions

随着你的公司规模扩大，谁对哪个 API 拥有 access 开始成为一件复杂的事。Postman 让你可以根据 user 是谁来 granularly allocate permissions。你可以仅向员工提供对你的 private network 的 access，借助你的 public network 培育一个 community，而不久之后，Postman 还将允许你向 external partners 提供对 specific APIs 的 access。

![postman workspaces](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/819148f9336c0519423e0de0/media/6f3af68c016ff230ade4ee5e534142ab677e8e30-1240x768.png>)

## 延伸阅读

-   Postman created a sweet [graphic novel](https://api-first-world.com/) that’s worth a read
-   The [explore section](https://www.postman.com/explore) of their site is a giant (interesting) public listing of APIs across the web