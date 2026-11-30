# webhooks 是什么？

Webhooks 是让 apps 向其他 apps automatically send data 的一种方式。

## 简要概述（TL;DR）

[Webhooks](https://technically.dev/universe/webhooks) 是 [APIs](https://technically.dev/universe/api)，但方向是 backwards——它们是让 applications 向其他 applications automatically **send data** 的方式。

-   Webhooks 让 applications 在重要的 **events happen** 时 send data，例如 user signing up 时
-   与 passive 的 APIs 不同，webhooks 是 **active**，这意味着你不需要为了 updates 而 constantly poll 它们
-   像 **Stripe** 和 **Github** 这样流行的 business apps，会为 customer checkout 或 pull requests 等事情 provide Webhooks
-   webhooks 最流行的 use case 是 **small integrations**，也就是让你的 business apps 按照你需要的方式相互 talk

大多数 mature B2B apps 都 offer 某种 webhook integration，因此值得了解它们为什么存在，以及你能用它们做什么。

## Webhooks 与 APIs 的对比

理解 webhooks 最容易的方式，就是把它们看成 APIs 的 opposite（在某种意义上）。

#### 🧠 唤醒你的记忆

先快速回顾一下 API 是什么：APIs 让 applications 相互 talk——它们以 _request_ 的形式 take inputs，并向你返回一个 _response_。如果你正在 building 一个带有 profile page 的 app，你可能会向你的 users API send a request，以 get back 当前 user 的 information（address、settings 等）。大多数 APIs 仅供 internal use，但像 Twitter 这样的 apps 经常会 offer _external APIs_，让你能 programmatically 处理它们的 data。如果你仍然有点不确定，请阅读[这里最初那篇关于 APIs 的 Technically 文章](https://technically.dev/posts/whats-an-api)。

APIs 的特点是它们是 **passive**——你需要 send a request 才能 get a response。APIs 永远不会主动联系你，问你过得怎么样，以及为什么拖欠车贷。 或者，“responsive”可能是个更恰当的词。

另一方面，Webhooks 是 **active**——它们不是 taking a request 并 returning a response，而是在 internally 发生某件事时 **send out** data。这实际上与你查看 Robinhood portfolio 的方式非常相似。你可以每天 open 这个 app（哈哈，更像是每小时一次），看看自己的情况；或者，你可以 configure 这个 app，让它每次出现 meaningful change 时都 _notify 你_（如果你重视自己的心理健康，就别这么做）。Checking 这个 app 是 passive，而 notifications 是 active。

![api webhooks comparison](<media/6d83478a8e5e3d5cd3276069457c3cd12f6cda34-1365x958.jpg>)

## 一个比较接近实际的 Webhook example

到目前为止，这些内容都很 theoretical，而你来这里并不是为了这个。在实际使用中，webhook 通常是**一个 URL**（也就是一个 [endpoint](https://technically.dev/universe/endpoint)，位于某个 [server](https://technically.dev/universe/server) 上），你把它 paste 到 settings field 中，或者 manually add 到你的 app 中。为了理解_这是什么意思_，我们来看看 [Stripe](https://stripe.com/)。

Stripe 是一个 payment [processor](https://technically.dev/universe/cpu-processor)——businesses 用它来 process credit cards、manage subscriptions，以及 handle 它们的 customer data。Stripe 主要通过它们的 APIs operates——它们有用于 charging customers、creating 新 customers 等操作的 endpoints。

在我们的 example 中，假设我们是 [Madhappy](https://www.madhappy.com/)，正在 running 一个 built on top of Stripe 的 e-commerce store（其实不是，它用的是 Shopify，不过先忽略这一点）。每当有人 orders 自己的第一件 item，我们都想把他们 add 到我们的 [Local Optimist newsletter](https://www.localoptimist.com/) 中。我们该怎么做？

Stripe 有一个[用于 listing 所有现有 customers 的 API endpoint](https://stripe.com/docs/api/customers/list)。我们_可以_ repeatedly hit 那个 endpoint，每当 list 上出现一个新 customer，就把他们的 email address send 到我们的 newsletter system。但这样一来，我们就需要 set up 某种 recurring request、check lists 之间的 differences，还要 deal with pagination——会产生大量 overhead。不过，方便的是，[Stripe 会 offers webhooks](https://stripe.com/docs/api/webhook_endpoints/object)，所以我们可以让 Stripe 在每个新 customer gets created 时，都 _automatically_ 向我们的 newsletter system send an event。真不错。

![stripe api webhooks comparison](<media/623eef8b8d4ae1c7685db571e10faaf70681d866-1397x1082.jpg>)

这正是我们上面说到的 difference——APIs（例如 listing customers）是 passive，需要_我们的_ application take an action；而 webhooks（在 customer gets created 时 send an event）是 active，会自行 _initiate_ action。

#### 🚨 容易混淆的地方

并不是每个 application（如果你正在 building 一个，也包括你自己的 application）都 supports webhooks；即使它们支持，也可能不 support 来自你所需 application 的 webhooks。像 Mailchimp 这样流行的 newsletter providers，[会开箱即 support webhooks](https://mailchimp.com/developer/guides/sync-audience-data-with-webhooks/)。

一般来说，webhooks 往往用于 <strong>quick, simple</strong> [integrations](https://technically.dev/universe/integration)，就像我们的 newsletter example；如果 task 只是把 basic data（例如 email address）从一个地方 sending 到另一个地方那么简单，webhooks 就是一种不错的方式。但如果你需要更 involved 的 integration，例如带有 two way communication 的 integration，通常就需要更多 custom work。

## Webhooks mechanics（运作机制）

与 APIs 一样，webhooks 通常以 JSON format send data。在我们的 Stripe example 中，我们 set up 的 webhook 可能会在一个 customer gets created 时，向我们 send 类似下面的内容：

```
{    event: 'customer.created',  email: 'justin@technically.dev',  created_at: '2020-09-15',  subscription_type: 'monthly'}
```

如果你正在使用的 app（例如我们的 newsletter system）supports webhooks，你大概会在 settings page 中看到一个专门用于它们的 section。你需要获取一个 **URL**，app 会在那里 _receive_ data，然后把那个 URL 放入最初实际 sending 这个 webhook 的 application 中。

如果你在自己的 custom app 中 consuming webhooks，logic 也是一样的——你需要 build an endpoint 来 consume events，并把那个 endpoint pass 给 producing 这些 webhooks 的 application（例如 Stripe）。

## 延伸阅读

-   I wrote a more technical guide to [best practices for building webhooks into your app](https://workos.com/blog/building-webhooks-into-your-application-guidelines-and-best-practices) for the WorkOS blog
-   [Zapier’s deep dive into how Webhooks work](https://zapier.com/blog/what-are-webhooks/)
-   [Test Webhooks yourself with webhook.site](https://webhook.site/#!/797fcfdc-f036-473b-ad9f-97db1332eeaf)