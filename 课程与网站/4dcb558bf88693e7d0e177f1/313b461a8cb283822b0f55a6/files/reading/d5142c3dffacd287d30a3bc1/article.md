# 什么是 integrations，它们如何 work？

apps 如何相互 talk，以及 data 如何在 systems 之间 moves。

## 简而言之（TL;DR）

Integrations 是两个 software 相互 talk 并 share data 的方式。

-   **Interoperability** 是当今的关键：人们期望自己的 apps 能够相互 talk 并 share information
-   在花哨的 UI 背后，大多数 apps **只是** **data**：而通过它们的 <strong>public</strong> [APIs](https://technically.dev/universe/api)，你可以 read 那些 data（甚至可能向其中 write）
-   使用这些 tools 来 Building 和 maintaining 你自己的 integrations，可能会**复杂且有风险**（情况随时都可能变化）
-   像 Paragon 这样的 Startups 正在 building platforms，帮助 developers **automate 整个 process**

如果你曾 created 带有 Zoom link 的 GCal invite，或收到过有关 Salesforce status changes 的 Slack notification，那么你以前就使用过 integration。它们无处不在！

## （native）integration 究竟是什么

你每天使用的 apps 中充满了 [integrations](https://technically.dev/universe/integration)。它们究竟如何 work？Slack 如何知道 Jira ticket 何时 changes status？Google Calendar 如何 create Zoom meeting？

答案分为两部分，我们将逐一说明：

1.  Integrations 就是 **data interchange**：也就是两个 tools sharing 或 modifying 彼此中的 data
2.  在 technical 层面，这是通过 **APIs** 完成的

我们先从 #1 开始。

### Integrations 就是 data interchange

继续来看我们的 Slack notification example：当 Jira ticket changes status，而你在 Slack channel 中收到通知时，究竟发生了什么？

![private slack channel](<media/0d4f07a0d901ee69122a5e287b1b164ca0b77f8d-1351x900.png>)

其实很简单：

-   当有人 changes 某个 Jira ticket 的 status 时，就会 changes 一些 data，这些 data 位于 `tickets` table [中，而该 table 位于 Jira 的 database 中](https://technically.dev/posts/the-beginners-guide-to-databases)
-   这一 change triggers Slack，并将 updated data sends 到 Slack 的 [servers](https://technically.dev/posts/whats-cloud)
-   updated data（ticket name、status 等）会被 formatted 并 sent 到相应的 Slack channel
-   _（补充）这些 data 也会被 stored 在 Slack 的 _[database](https://technically.dev/universe/database)_ 中，就像所有 messages 一样_

这是一个会 **writes data** 的 integration 的 example——当 Jira 中的 ticket status changes 时，data 会被 actively sent 到 Slack，在那里被 written 到 Slack 的 [database](https://technically.dev/universe/database)，并 shown 在你的 #updates channel 中。另一个会 writes data 的 integration 的好 example 是 GCal/Zoom integration：当你 create 一个 GCal event 并 click “add Zoom”时，GCal 正在与 Zoom 的 [servers](https://technically.dev/universe/server) talk，creating 一个新的 meeting，并将那些 info adding 到你的 calendar 中。

但也有一些 integrations 只会 **read data**。一个好 example 是 [Salesforce 与 Gmail 的 integration](https://help.salesforce.com/s/articleView?id=sf.email_int_user_overview.htm&type=5)，它会 reads Gmail data，让你能够看到与某个 opportunity 最近的 points of contact。Integrations 的形式多种多样。

### Integrations 通过 APIs 和 Webhooks 发生

现在来看 #2。两个 tools 之间 shared 这些 integration data 的方式，无论它们是在 reading、writing，还是两者兼有，都是**通过 APIs**。我们以前已经写过大量关于 [APIs](https://technically.dev/universe/api) 的内容，既有 [101 level](https://technically.dev/posts/whats-an-api) 的介绍，也有[更深入](https://technically.dev/posts/apis-for-the-rest-of-us)的讨论。它们是 companies 用来 safely and securely share data 的方式，通过 standardized interface，让 tools 真正能够相互 talk。

我们来讲得更具体一些。Slack 有一系列 APIs，用于向 specific channels posting messages。要向某个 channel post 一条 message（假设你已经正确地 [authenticated](https://technically.dev/posts/how-does-authentication-work)），你会做类似这样的操作：

```
POST https://slack.com/api/chat.postMessage// adding whatever you want to say in the message
```

而在 Jira 这一端，有一个 [Webhook](https://technically.dev/posts/what-are-webhooks)，会在某个 issue 的 status changes 时通知你。

> **🧠 帮你回忆一下 🧠**[webhook](https://technically.dev/universe/webhooks) 就像 API，但方向相反：当某些内容 changes 时，它会 actively publishes information。在 Jira 的 context 中，每当有人对某个 issue makes a change（或者 creates an issue，具体取决于你的需要），Jira 就会通过 API 向你指定的任何 server send 一条 notification。

于是，将 Slack `postMessage` API 与 Jira ticket status change webhook 神奇地结合起来，我们就有了一个 integration。

### Native integrations 与 vanilla integrations 的对比

你以前很可能见过在“integration”前面加上 **native** 这个词。它的意思只是，这个 integration 由你正在使用的 tool actively built 和 supported，不需要你做大量 custom work 就能让它 running。任何人（理论上）都可以自行使用 Slack 和 Jira 的这两个 APIs 来完成这件事——但那会很烦人。如果你的 tool 为你 builds 这个 integration（比如 [Jira 和 Slack](https://slack.com/blog/productivity/an-easier-way-to-use-jira-with-slack)），事情就轻松多了；你只需要 configure 一些小细节，例如 selecting 你希望 bot 在哪个 channel 中 post，或者不同的 Salesforce fields 在你的 app 中意味着什么。

![salesforce field mapping](<media/2d9ccc797d173d43f4efb8d3e214e45e7739ed71-1536x902.png>)

在当今市场上，customers 开始要求 native integrations，以及 apps 之间的 interoperability——对于大多数 teams 来说，在某个时候_不得不_开始考虑 native integrations，已经是很常见的情况。而且 integrations 确实很棒！PMs 会告诉你，它们能够 exponentially expand SaaS products 可以做的事情的数量，并将它们更深入地 integrate 到 customers 的 workflows 中（这里无意玩双关）。

另一方面，building 你自己的 integrations 很繁琐，是 highly manual 的，而且它们最终通常会变得 brittle。我们将在下一节进一步讨论这一点。

_（这里只是随想：理解 [**Zapier**](https://technically.dev/posts/what-does-zapier-do) 的一种方式是，它可以用来 building 所有那些你希望是自己的 tool 的 native integrations、但实际上并不是的 integrations。）_

## 自己 build integrations 是怎样的（以及为什么这么难）

无论是你自己把一个 integration 串接起来，还是一组 developers 为他们正在创建的 native integration building 背后的 scaffolding，整个 process 通常都差不多。我一直说这件事既难又烦，那就深入看看为什么会这样。

### 1) 从你（或 customer）的 requirements 开始

你首先需要做的，嗯，就是弄清楚自己想做什么。你想在自己的 tools 中 surface 来自其他 tools 的哪些 data？你想让其他 tools 的 users 能够在你的 tools 中执行哪些 actions？听起来很简单，不过嘛，要是这些都不言自明，大概也就不需要 product managers 了。

### 2) 对 authentication 进行 Handling

building native integrations 最棘手的部分之一就是 [**authentication**](https://technically.dev/posts/how-does-authentication-work)。由于你的 integrations 很可能会使用属于 customers 的 private data，你不能突然就去 access 它们；你需要向你正在 integrating 的 tool 证明，你的 customer _愿意_来回 share 自己的 data。

回到我们 Slack 和 Jira 的 example，这两个 apps 都受到 [authentication](https://technically.dev/universe/authentication) 的 protected，因为如果_任何人_都能在你的 Slack channels 中 post，或查看你的 Jira tickets 的 statuses，那可就很糟糕了。通常，tools 会为 customers build UIs，让他们为自己选择的 integration configure authentication，比如 Jira 和 Slack：

![slack integration settings](<media/730765f5a980aa9ce6aaed16d90ff942341677c3-1351x900.png>)

**为什么这很难**：每个 app 都会以不同方式 [handles authentication differently](https://www.useparagon.com/blog/challenges-with-integration-authentication)。从 authentication 的 type，到 authentication 持续多久，再到它不起作用时给出的 error 的 type，你都得为自己想要 support 的不同 tools build 不同的 workflows。

例如，大约 50% 的 companies 为自己的 APIs 使用一种叫作 [OAuth 2.0](https://auth0.com/intro-to-iam/what-is-oauth-2) 的特定 authentication scheme，但还有大量其他种类需要 support，而且即使是 OAuth2.0 implementations，也可能有极大差异。Error messages 可能是 ambiguous。再说一次，如果任何部分 breaks，都可能直接影响你的 customers。

### 3) 弄清楚哪些 APIs 是 available，以及它们如何 work

所有 integrations 都通过 [APIs](https://technically.dev/posts/whats-an-api) 实现。这意味着，如果你想 integrate 的 tool 并不_具有_能做你想做之事的 API，你就无法做那件事。反过来，对你自己的 tool 也同样如此（不过你可以自行改变这一点）。

例如，Slack 没有用于向你的 workspace adding an emoji 的 API，[除非你使用的是 Enterprise Grid](https://api.slack.com/methods/admin.emoji.add)。所以，你根本无法 build 能做这件事的 integration（除非你的 customers 使用的是 Enterprise Grid）。好在这件事可能并没有那么重要。

一旦你 verified 你的 target tool _具有_能完成你所需操作的 API，你就得弄清楚_那个 API 究竟如何 works_。它要求你 pass 哪些 data？又会给你返回哪些 data？你能以多高的频率使用它而不被 throttled？

**为什么这很难**：每家公司的 APIs 都有各自独特的 quirks 和 gotchas。有些只会 return 你所需 data 的一部分，还有些有奇怪的 pagination schemes。大多数 APIs 都有所谓的 _rate limit_，基本上就是当你使用得太快时，它会 throttles 你；那么，如果某个 customer 一次性 imports 10K Salesforce records，你该怎么办？而且，正如我之前所说，那个 API 可能从一开始就不存在。

但还不止这些——APIs 甚至会随时间 change！Companies 可以 change 它们的 response 的 shape、其中 includes 哪些 fields，实际上什么都可能改。而你可能会收到通知，也可能不会，这意味着它可能 break 你的整个 integration（并毁掉你的 customer 一天的好心情）。一般来说，company 越大，其 APIs 就越 mature、越 stable；但归根结底，谁也不能保证一切始终不变。developers 将这种 change 称为 **breaking change**，也就是说，这种 change 会 break 你那些 relying on 它的 code。

### 4) 通过 Webhooks 进行 Listening for updates

你想 build 的某些 integrations 要求你的 app 对其他 apps 中的 changes 作出 **react**。从 Slack 的角度看，Slack/Jira integration 要求 Slack 对 Jira 中的 changes（一个 ticket status change）作出 [react](https://technically.dev/universe/react)。我们已经看到，这些 changes 是通过一种叫作 [Webhooks](https://technically.dev/posts/what-are-webhooks) 的 technology 实现的：Jira 向 Slack sends out 一个 notification，告知某些 data 已经 changed，然后 Slack takes action。

**为什么这很难**：Webhooks 有它们自己的使用 rules。对 Jira 来说，你没法那么轻易地“拿到” Jira Webhooks：你需要在 admin console 中（或通过 API）register 它，提供 name 和 purpose 等 information，并给它一个用于 send data 的 [URL](https://technically.dev/posts/whats-an-ip-address)，等等。而且，每家公司的处理方式都略有不同。如果你的 application 处于 offline，漏掉了几个 Webhooks，会怎样？如果 _Jira_ goes down，漏发了 Webhooks，又会怎样？

### 5) Maintenance（维护）

从某些方面来说，building native integrations 最难的部分[根本不在于 building 它们](https://www.useparagon.com/blog/native-integration-maintenance-challenges)，而在于对它们进行 _maintaining_。APIs、Webhooks 和 authentication 都有会随时间 change 的部分，无论是某家公司 updating 其 API 的 work 方式、允许 user 保持 authentication 多久，还是 Webhook consumer 没有 responding 时所采用的 policy。一旦你 build 了一个 integration，及时掌握所有这些 changes，并确保它们不会 break 你的 app，就成了_你的职责_。

## 将你的 native integrations Outsourcing

对你来说（尤其是对 PMs 来说），幸运的是，在 2024 年，你不必从零开始 build native integrations。现在有不少不同的 providers。所以，让我们逐类看看它们能为你做什么，以及你为什么可能会选择其中一类而不是另一类。

### Embedded iPaaS（嵌入式集成平台即服务）

这个术语听起来吓人，实际上[只是指](https://www.useparagon.com/blog/what-is-embedded-ipaas)一种 platform，帮助你 build customer-facing、native integrations，让它们看起来、用起来都像是你的 product 的一部分。

[Paragon](https://www.useparagon.com/) 是一种 embedded iPaaS。它自带精致的 [UI](https://technically.dev/universe/ui)（如果你愿意，还提供带有 version controlled code 的 SDK），用于 building integration workflows。下面是[他们的 docs](https://docs.useparagon.com/tutorials/building-a-salesforce-integration) 中的一张截图，介绍如何 configuring 一个简单的 Salesforce integration：

![create lead salesforce](<media/8460d647342e8fe10cdbffcc2ce33bd371d01bfc-1236x867.png>)

他们还提供一个用于 authentication 和 sending events 的 SDK，你可以将其 integrate 到你的 application code 中。也许最巧妙的部分是他们的 [white-labeled, prebuilt UI](https://www.useparagon.com/connect-portal)，供你的 users connect 他们的 3rd party accounts，并 configure 你所 surface 的任何 user settings。

在幕后，Paragon 会处理我们前面谈到的所有麻烦：不断 changing 的 APIs、complex authentication schemes，等等。你只需要关心你希望自己的 integration 做什么，以及如何将 Paragon connecting 到你的 application。顺便说一句，iPaaS 代表 integration platform as a service。

### Unified API（统一 API）

[Unified API](https://www.useparagon.com/blog/what-is-a-unified-api) 采用截然不同的 approach 来帮助你 build integrations。它不像 embedded iPaaS 那样，给你一个可以 embed 到 app 中、并逐个 integration 进行 configure 的 platform，而是尝试把你想要 integrate 的 tools 所提供的各种 APIs 全部塞进单个 API 中（因此叫 unified）。它有点像一种 universal language。

举个具体的例子，假设你正在 building 一个 integration，让你的 customers 能够与他们的 CRM 进行 sync data。市面上的 CRMs 多得很（Salesforce、Hubspot、Zoho 等等）。你不必了解每个 CRM 的 APIs 的细微差别，Unified API spec 会 define 一个 universal concept，例如“contact”，让你只需发出一次 API request 就能 create 一个，并将相关 details translating 到每个 individual API。目前已有几个这样的产品，例如 Merge、APIdeck 和 Unified.to。

在实践中，Unified APIs [存在 significant limitations](https://www.useparagon.com/blog/what-is-a-unified-api)，而且通常被 limited 在较小的 scopes 内，例如 accounting 和 finance。

### Workflow automation 与 ETL（工作流自动化与提取、转换、加载）

这一类很简单：你可以使用 [Zapier](https://technically.dev/posts/what-does-zapier-do) 这样的 workflow automation tools，甚至使用 Airflow 或 Prefect 这样的 [ETL tools](https://technically.dev/posts/whats-etl)，为你的 app build integrations。Zapier 往往更多用于 internal integrations，而较少用于 customer facing 的内容。而 [ETL](https://technically.dev/universe/etl) tools 通常更多是为 internal data platform / [analytics](https://technically.dev/posts/how-do-product-analytics-work) use cases 而 built 的。

所以，使用这一组 tools，你通常到头来还是需要完成我们谈到的大部分 manual work。