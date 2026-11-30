# GraphQL 是什么？

GraphQL 让常规 APIs 更 simpler，也更 organized。

## 内容概要（TL;DR）

[GraphQL](https://technically.dev/universe/graphql) 是一种用于 building 和 using [APIs](https://technically.dev/universe/api) 的 query language（以及 runtime）：developers 用它来 simplify making API requests。

-   大多数 apps 和 sites 都 built on 一个 **network of interconnected APIs**：当你 load 自己的 profile 或 feed 时，它们会 provide 所需的 data
-   APIs 通常以 **purpose-per-endpoint** 的方式 built，这意味着 getting 你需要的全部 data 会涉及**多次 calls 和 server trips**
-   GraphQL 充当你的 APIs 之上的 **wrapper**，因此你可以准确说出自己想要什么，而只需与 server 通信一次
-   GraphQL 还 supports **schemas 和 introspection**，让你的 data 更容易理解

几乎 [40% 的 Javascript developers](https://2019.stateofjs.com/data-layer/graphql/) 以前都用过 GraphQL，而且它也为 [Github 的 API](https://docs.github.com/en/graphql) 等相当知名的 APIs 提供支持。

## apps 如何与常规 APIs 配合工作

要理解 GraphQL，你需要先理解我们当初为什么需要它。在[什么是 Web App](https://technically.dev/posts/whats-a-web-app) 和[什么是 API](https://technically.dev/posts/whats-an-api) 中，我们介绍了每个 app 如何 built 的基础知识：

1.  **一个 [frontend](https://technically.dev/posts/the-details-frontends-and-backends)**，其中有供你 interact 的 components（Twitter 的“app”或 site）
2.  <strong>一个</strong> [backend](https://technically.dev/universe/backend)（[database](https://technically.dev/posts/the-beginners-guide-to-databases)），用于 stores application data，例如 user information
3.  <strong>API</strong> [endpoints](https://technically.dev/universe/endpoint)，在那个 [frontend](https://technically.dev/universe/frontend) 与那个 [database](https://technically.dev/universe/database) 之间进行 interface

当你 load 自己的 Twitter feed 时，你的 browser 会向 Twitter [backend](https://technically.dev/universe/backend) sending 一批 API requests，fetching 它需要的全部 data（tweet text、谁 tweeted 了它们、何时 tweeted 了它们、likes 的数量等），然后以美观的 format 将这些 information 展示给你。当你 click 某条 tweet、run a search 或 mute a word 时，也会发生同样的过程——一切都通过 Twitter 创建的 API endpoints 完成。

[web apps](https://technically.dev/universe/web-app) 基本上一直都是这样工作的。不出所料（毕竟这是一番推介），这种“architecture”会带来几个令人头疼的问题：

### 多次 server trips

由于 API endpoints 往往按 _resource_ 来 organized，要 getting 我们 populate 整个 Twitter page 所需的_全部_ information——你的 profile、你的 feed、search results——往往就要向多个 endpoints 发起多次 [API calls](https://technically.dev/universe/api-calls)。我这里只是随便猜猜，但我想 Twitter 应该有类似下面这些 endpoints，为你的 homepage 提供支持：

-   一个用于 profile data 的 `/profile` endpoint
-   一个用于 feed data 的 `/feed` endpoint
-   一个用于 trending topics 的 `/trending` endpoint

这种 _resource-based_ organization（每个 _thing_ 对应一个 endpoint）实际上是 [REST](https://ninenines.eu/docs/en/cowboy/2.8/guide/rest_principles/#:~:text=REST%20is%20cacheable.,to%20speak%20to%20one%20another.) 的一项关键原则——大多数 APIs 都 built on 这个 protocol——但它可能让 apps 的 efficient 程度大幅下降，manage 起来也更加 complex。

#### 🤔 尚未定义的 Terms

我们会在以后的文章中介绍 REST protocol，并解释这些想法（resource-based organization）。目前，只需把 endpoints 看作非常 single purpose 的即可（通常确实如此）。

### 过多的 data

Endpoints 往往会 return 比你实际需要的更多的 data。Twitter 的 `/profile` endpoint 可能会 returns 大量有关某个 user 的 data，而 frontend 实际上只会 _uses_ 其中几个 basic parts（followers 的数量、tweets 的数量等）。这是有意如此设计的——endpoints 可以用于需要不同 data 的多项 tasks——但这意味着，你通常需要 parse out 自己所需的特定 fields，而且大量额外的 data 需要通过 internet 传输。

### 整体上的 disorganization

API endpoints 彼此 independent——要全面了解有哪些可供使用、又该如何使用，唯一的途径就是 documentation（由 engineers 把答案写下来）。Endpoints 一直在 change，而我确实从未在一家 engineers 热衷于编写并维护最新 documentation 的公司工作过（不过有人告诉我，这样的人确实存在）。

## GraphQL，我们的救星

把时间拨回 2012：Facebook 的 users 刚刚超过 1 billion，正在以超大 scale 应对我们刚才概述的所有问题。他们开始开发一个内部 [framework](https://technically.dev/universe/framework) 来解决这些问题，并在 2015 将它 open sourced / released。它叫作 [GraphQL](https://graphql.org/)，是位于你的 APIs 之上的 wrapper；你不再 separately and directly querying 自己的所有 endpoints，而是对一个 **single, ergonomic GraphQL endpoint** 进行 [query](https://technically.dev/universe/query)，由它负责实际 getting 你所需 data 的繁琐工作。

![graphql api setup](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/32ced4d6ff69f164de0926c1/media/88060fb3a73e0f78ce6cc11d90f89438230ea606-2221x1452.jpg>)

你可以把 GraphQL [server](https://technically.dev/universe/server) 想成一种私人采购员。你不必前往 10 家不同的商店逐一购物，而是告诉采购员你在找什么，他们就会带着买齐的东西回来。你只需确保准确告诉他们你想要什么。

下面是一个 standard GraphQL query 可能的样子：

```
query {  allStarships(first: 3) {     starships {      name      model      crew      passengers    }   }}
```

我们正在 querying 自己的 Star Wars endpoint，以获取前 3 个 starship models，并 getting 它们的 names、models、crews 和 passengers。下面是我们会收到的内容：

```
{  "data": {    "allStarships": {      "starships": [        {          "name": "CR90 corvette",          "model": "CR90 corvette",          "crew": "30-165",          "passengers": "600"        },        {          "name": "Star Destroyer",          "model": "Imperial I-class Star Destroyer",          "crew": "47,060",          "passengers": "n/a"        },        {          "name": "Sentinel-class landing craft",          "model": "Sentinel-class landing craft",          "crew": "5",          "passengers": "75"        }      ]    }  }}
```

我从 [GraphQL 在这里提供的 working demo](https://graphql.org/swapi-graphql?query=query%20%7B%0A%20%20allStarships\(first%3A%203\)%20%7B%0A%20%20%20%20%20starships%20%7B%0A%20%20%20%20%20%20name%0A%20%20%20%20%20%20model%0A%20%20%20%20%20%20crew%0A%20%20%20%20%20%20passengers%0A%20%20%09%7D%20%0A%20%20%7D%0A%7D) 中得到了这个例子——不妨试着玩一玩，更好地理解它实际是如何工作的。

GraphQL solves 了我们在典型 API endpoints 中发现的那些问题：

-   **多次 server trips**：你准确 define 自己想要什么，GraphQL 会负责确定需要使用哪些 endpoints 来 return 那些 data，全部只需一次 server trip
-   **过多的 data**：GraphQL 只会 returns 你要求的 fields（name、passengers 等），即使原来的 endpoints 给出的比这更多
-   **整体上的 disorganization**：GraphQL endpoints 都 built on user defined schemas，这些 schemas 清楚展示有哪些可用的 fields，以及如何使用它们

这显然只是简化后的介绍，但其中的想法依然成立：GraphQL 正在增长，而且速度_非常_快，过去几年里，一整个 supporting tools 的 ecosystem 也一直在发展。

## Schemas、resolvers 和 introspection（模式、解析器与内省）

GraphQL 不会神奇地学会你的 endpoints 如何 work：你需要 explicitly define 它应当如何 find 它所需的 data。如果你有一个 returns 某个 user 的 profile data 的 endpoint（就像我们的 Twitter 例子中那样），你就告诉 GraphQL，当你请求“name”和“followers”时，它应当前往那个 endpoint 来获取它们。这些 functions 被称为 **Resolvers**，对于任何你想 access 的 fields，[你都需要 set 它们 up](https://graphql.org/learn/execution/)。

当你为所有 data points 进行 set up Resolvers 时，你基本上就在 documenting 你的 endpoints 如何 work——而 GraphQL 通过 [**Schemas**](https://graphql.org/learn/schema/) 和 [**Introspection**](https://graphql.org/learn/introspection/) 利用了这一点。在 building 你的 GraphQL endpoint 时，你会 define 一个 schema：它只是一个 list，其中包含所有 available fields、它们是什么 types，以及它们如何 relate to each other。GraphQL schema 的一部分可能如下所示：

```
type Starship {  id: ID!  name: String!  length(unit: LengthUnit = METER): Float}
```

一个 full GraphQL implementation 会为每个 available field 提供这些信息，而这非常有用：它基本上就像一套 automatically evolving 的 documentation。如果你想了解任何 data 的详情，可以通过一个 returns available data types 和 fields 的 query 来 introspect：

```
{  __type(name: "Starship") {    name    fields {      name      type {        name        kind      }    }  }}
```

#### 🚨 易混淆提醒

Schemas 和 introspection 可能让人困惑：其运作方式是，你先 define 一个 schema，然后就可以通过 GraphQL queries 来 introspect 那个 schema（也就是使用它、查看它）。

这里涉及很多事情，这就是为什么 GraphQL 通常需要在自己的 server 上 run。像 [Express.js](https://expressjs.com/) 这样流行的 JS frameworks 和 middleware 已经有了 [GraphQL extensions](https://github.com/graphql/express-graphql)，让你更容易把 GraphQL add 到现有的 setup 中。不过，随着 GraphQL 越来越流行，developers 开始围绕它 reorganize 自己的整个 architectures。[Fauna](https://fauna.com/) 是一个 supports GraphQL natively 的 database（这可是件大事），而 [Apollo](https://www.apollographql.com/) 和 [Prisma](https://www.prisma.io/) 则在 databases 和 APIs 之上提供 layers，让 GraphQL [integration](https://technically.dev/universe/integration) 更顺畅。现在还处于早期，但发展很快。

## 延伸阅读

-   Because using GraphQL spans the whole stack, tools like Apollo help with a lot, and they can be hard to understand. [This primer can help](https://flaviocopes.com/apollo/)
-   [The State of JS 2019 Survey](https://2019.stateofjs.com/data-layer/graphql/) has a lot of interesting data about GraphQL, Apollo, and JS in general
-   You can [query GraphQL in specialized IDEs](https://retool.com/blog/the-best-graphql-ides-and-their-features/) that help format queries and introspect [schemas](https://technically.dev/universe/schema)