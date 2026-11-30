# Stripe 是做什么的？

Stripe 销售面向 internet businesses 的 payments infrastructure：主要是帮助你向 customers 进行 bill、process payments，以及处理你的 payment data。

Stripe 销售**面向 internet businesses 的 payments infrastructure**：主要是帮助你向 customers 进行 bill、process payments，以及处理你的 payment data。

-   在 web 上 Accepting payments 是一件**烦得要死的事**，需要 **special bank accounts**，还得与名字叫 SecureNet、Authorize.Net 之类的公司打交道（哎哟）
-   Stripe 为 developers 提供一**组 simple APIs**，用于 accepting 和 managing payments，还提供一个 **web interface**，用于手动 explore 和 manage data
-   随着时间推移，Stripe 已**对其 product suite 进行了 expanded**，将范围更广的 financial services 和 data products 纳入其中

在 developer 圈子里（以及更广泛的 tech 圈子里），Stripe 被公认为向 technical（也就是 software engineer）audience 进行 market、并为其 build products 的 gold standard。它们还[有着 $36B 的 worth](https://techcrunch.com/2020/09/25/the-highest-valued-company-in-bessemers-annual-cloud-report-has-defied-convention-by-staying-private/#:~:text=That%20company%20is%20Stripe%2C%20which,worldly%20valuation%20of%20%2436%20billion.)，并且正在向范围更广的 financial services 进行 expanding。

## 核心：payments

Stripe 提供许多 products，这可能让人难以弄清它们究竟做些什么。为避免这个问题，我们不妨假装自己是一家叫 Dubstack 的公司，让人们 create 和 write newsletters（只是我随口想到的一个点子）。为了让我们的 users 能凭借自己的 content 获得 paid，我们需要做一大堆事情：

-   能够 store 和 charge 一个 credit card number
-   允许 users 进行 select，选择 monthly 或 yearly plans，并在每个 interval 对他们进行 charge
-   对 invoices 进行 Generate 和 send（如有此要求）
-   以 ad hoc 方式处理 payment data（对 customer 进行 refund，等等）

这是一大堆工作。而且这并不是那种 _straightforward_ 却耗时的 developer 工作——它既 _difficult_ 又耗时。一般的 developer 没有处理 payment processing 的经验，而一般的 early stage startup 也没有能帮助那位 developer 的 finance 高手。

Stripe 通过设计得非常出色的 [APIs](https://technically.dev/universe/api) 为你处理所有这些事情。你不必操心 storing data、charging cards 或 managing subscriptions。我们来看看几个 API [endpoints](https://technically.dev/universe/endpoint) 的 examples，它们可能会用于我们在 Dubstack 的日常工作。

#### 🧠 唤醒你的记忆

API 会接收 input data，并为你 performs 某种 task，通常会 returning 一些新的 data。就 Stripe 而言，你可以让它们的某个 APIs 在其 system 中 create 一个新的 customer，并提供一个 email address 供其使用。想了解更多，请阅读[这里完整的“什么是 API”讲解](https://technically.dev/posts/whats-an-api)。

## 对 credit card 进行 Charging

当 user 为 paid plan 进行 signs up 时，我们需要对他们的 card 进行 charge，这样我们才交得起房租。Stripe 的 [charge creation API](https://stripe.com/docs/api/charges/create) 让你能够 send 一个 basic [HTTP](https://technically.dev/posts/whats-http) request，其中包含 amount 和 optional customer ID。

```
curl https://api.stripe.com/v1/charges \  -u YOUR_STRIPE_TEST_SECRET_KEY: \  -d amount=2000 \  -d currency=usd \
```

你只需要发出 request——其他一切都由 Stripe 处理。

_（注意：Stripe 正在向一个名为 [Payment Intents](https://stripe.com/docs/payments/payment-intents/migration/charges) 的新 API 进行 migrating）_

### 对 customer information 进行 Updating

我们无需 maintaining 自己的 [database](https://technically.dev/universe/database) 来保存 paying users 及其 card information，Stripe 会负责将这一切 storing securely，并为我们提供好用的 APIs 来 read 和 update 这些 information。如果我们某位 customers 需要 change 其 credit card information（Citi Double Cash 现在对所有消费都提供 2% cash back，所以这完全合情合理），我们就会使用 Stripe 的 [customer endpoint](https://stripe.com/docs/api/customers/update?lang=curl)：

```
curl https://api.stripe.com/v1/customers/cus_IHlSyIQldcZgPg \  -u YOUR_STRIPE_TEST_SECRET_KEY: \  -d "metadata[order_id]"=6735
```

Stripe 中的每个 customer 都有 unique ID（在这个 example 中是 cus\_IHlSyIQldcZgPg）。要 update 这个 customer，我们只需找到那个 ID，将其 append 到 base endpoint，然后 send 我们想 change 的 data。这个 API 可以为我们 site 上一个简单的 form 提供 power，让 users 能够 input 他们的新 info。

### 对 subscription 进行 Cancelling

如果我们的忠实读者犯傻，想从 paid plan 中 unsubscribe，我们就需要停止对他们 charging，并 refund 他们的 prorated balance。Stripe 的 [subscriptions endpoint](https://stripe.com/docs/api/subscriptions/cancel?lang=curl) 也能让你做到这一点：

```
curl https://api.stripe.com/v1/subscriptions/sub_AfFjc0iXtLSAxo \  -u YOUR_STRIPE_TEST_SECRET_KEY: \  -X DELETE
```

和上一个 example 一样，我们需要向 Stripe 进行 specify，说明我们要 cancel 哪个 subscription ID。我们也可以深入细节，决定是否针对 customer 的 remaining balance 向其 invoice，或者对 cancellation 进行 prorate。

\---

所以，基本上，Stripe 处理了所有这些烦人的事情，否则我们就得自行在内部 build。这里给出的三个 examples 都涉及采取 _action_（也就是说，它们是 POST requests），但 Stripe APIs 也允许你 _read_（即 GET）你的 data，并在整个 application 中使用它。

#### 🚨 易混淆之处提醒

要使用 Stripe，你（一般而言——见下文）仍然需要在自己的 site 上 build 一个 frontend，来实际询问 users 的 name、email、credit card info 等信息。但你不用自己 storing 这些 data，只需从那个 form 直接将它 send 给 Stripe 的 APIs。这通常就是所谓“API company”的含义。

## 不断 Expanding 的 product lines

Payments（accepting 和 managing card 及 customer info）与 billing（subscriptions 和 invoices）是 Stripe 的两条 primary product lines，而且如果让我猜，它们占据了其 revenue 的绝大多数。不过，就像任何公司在大幅成长时都会做的那样，Stripe 已经 released 了新的 product lines，这些 product lines 相互 integrate，并将 Dubstack 这样的公司进一步吸引到它们的 ecosystem 中。

在其 site 上，Stripe 将自己的 products 组织成 4 个 categories：

![payment services icons](<media/11b39875778cca29d542094965bc658bb69b069d-2246x720.png>)

我觉得，把它们组织成 3 个 categories 其实更简单：

### 1) Payments（支付）

除了 payments 和 billing，Stripe 还提供：

-   [Terminal](https://stripe.com/terminal) - 一个 physical POS system，可在你的甜甜圈店或其他什么地方使用
-   [Connect](https://stripe.com/connect) - 让你可以向自己的 customers 进行 send payments（想象一下你正在经营一个 marketplace）
-   [Payouts](https://stripe.com/connect/payouts) - 让你可以 programmatically pay out 给你的 freelancers、users 或其他人（这里与 Connect 有些 overlap，我没弄明白）

在过去 1-2 年里，Stripe 在 payments 下 released 了两个新的小 products，我认为它们非常重要：

-   [Checkout](https://stripe.com/payments/checkout) - 一个完全 out of the box、由 Stripe hosted 的 checkout page，用于从新 customers 那里接收 credit card info
-   [Portal](https://stripe.com/docs/billing/subscriptions/customer-portal) - 一个完全 out of the box、由 Stripe hosted 的 billing portal，customers 可以在其中 update 自己的 info，以及 adjust / cancel 自己的 subscriptions

一般来说，你需要 build 一个 [frontend](https://technically.dev/universe/frontend)（一个带有 form 的 web page），再用 Stripe APIs 为其提供 _back_ 支持——这两个 products 意味着你几乎不用 build _任何东西_。它们目前还没有引起太多轰动，但我亲自用过，如果你处于 resource constrained 的状态，它们相当棒。

### 2) Financial Services（金融服务）

这一直是 Stripe 最具实验性的领域。

-   [Issuing](https://stripe.com/issuing) - 用于 creating credit cards（physical 或 digital）的 API
-   [Corporate Card](https://stripe.com/corporate-card) - 让你为自己的 company create 和 manage corporate cards
-   [Capital](https://stripe.com/capital) - 为 growing businesses 提供 debt financing 的 access
-   [Atlas](https://stripe.com/atlas) - 轻松完成 company incorporation 和 formation（LLCs、C-Corps 等）
-   [Treasury](https://stripe.com/treasury) - 提供 banking as a service（hold funds、payouts 等）

Issuing 与 Corporate Cards 之间的 overlap 可能有点令人困惑，不过，如果你想 create _external_ cards（例如 Venmo releasing 一张 Venmo card），可以把 Issuing 看作这样一种 service；而 Corporate Cards 则是用于 creating _internal company_ cards 的 service（这样你就能 expense“星期五”的欢乐“时光”了）。

正如常见的情况一样，这些 product lines 中的每一个都可能独立成为 billion dollar business，这应该提醒你们这些小朋友：做得好的 product ecosystems 有多大力量。

### 3) Working With Data（处理数据）

除了帮你办事——例如 charging cards 和 updating subscriptions——Stripe 也是你的 payments 的 system of record。它们 store 所有相关的 data，包括你的 customers 是谁、他们的 payment info 是什么、何时被 charged，以及许多类似的信息。因此，Stripe 自然也提供用于 working with 和 understanding 这些 data 的 tools：

-   [Sigma](https://stripe.com/sigma) - 让你针对自己的 Stripe data write [SQL](https://technically.dev/universe/sql)，并与你的 team save 和 share queries
-   [Radar](https://stripe.com/radar) - 提供 automatic fraud detection 和 alerting，让你免于受骗

这两个 products 已经推出一段时间了。巧的是，Radar 的 marketing page 上有一句我最喜欢的 headline copy——“使用真正管用的 ML”：

![radar fraud detection](<media/907cc12113390f800a411dfee8a24b309c7437ac-776x718.png>)

Stripe 文案团队，你们这是开炮了啊。

这些 categories 本身并不 map 到 Stripe 靠什么赚钱（你也可以把 products organize 成 loss leaders 和 money makers）。它们最近还加入了 [Climate](https://stripe.com/climate)，它并不能明确归入这些 categories 中的任何一个。

## UI、pricing，以及热捧

### UI / web interface（用户界面 / 网页界面）

我们主要关注了 Stripe 的 APIs，公平地说，正是它们让 Stripe 走到了今天——尤其考虑到这是一家主要专注于服务 software engineers 这一 technical audience 的 company。不过，Stripe 也有一个非常不错的 web interface，供你在需要 search 自己的 customer base、快速 update 某个 subscription，或在 Radar 中 check 某笔 payment 是否存在 fraud 时使用。

我可以查看 Dubstack 的 active subscriptions：

![subscription dashboard](<media/015397048eefe63ee0ff818f44e48b915f31b25a-2500x1648.png>)

然后，如果我不喜欢他们，就 cancel 其中一个：

![update subscription menu](<media/0daa96605245fb756de6e3fd6b50257c38057513-840x610.png>)

Stripe 还为你提供一个 [UI](https://technically.dev/universe/ui)，用于 viewing 你的 customers、individual charges、invoices，以及 universal search 等许多其他有用的功能。

### Pricing（定价）

和任何拥有多个 product lines、面向 developer 的 startup 一样，[Stripe pricing](https://stripe.com/pricing) 复杂而令人困惑。

对于 payments，Stripe 对每笔 successful charge 收取 2.9% + 30 cents。你还需要应对 domestic bank transfers（0.8%，设有 $5 的 cap）、额外的 payment methods 和 instant payouts 各自的 pricing models。如果你想用 Radar，每笔 screened transaction 是 5 cents，_但_采用 standard pricing 的 accounts 可以 waived 这笔费用。Sigma 每笔 charge 从 2 cents 起（尽管 Sigma 并不用于 charges，这很奇怪），而且“可能还需支付 [infrastructure](https://technically.dev/universe/infrastructure) fees”，不管这到底是什么意思。哦，你还可以付费购买 premium support，其费用每月_起价_为 $1,800，但你需要联系 sales 才能获得实际的 quote。

_（这还仅仅是 payments 的 pricing sheet）_

![stripe pricing sheet](<media/f8c18a5785bb7147ba055ab8b213d1ebfbea358a-1030x1406.jpg>)

Stripe 很贵，但 developers 从中获得的 value 如此巨大，以至于它们并没有因为“我选了更便宜的方案”而流失太多 customers。而且，为多个 products 和 services 进行 pricing 非常、非常困难（我在 DigitalOcean 做过这件事，一点也不好玩）。所以，对于这张噩梦般的 pricing page，我倒也不一定会责怪它们。不过，我还是想知道，一个 pricing calculator 加上一些设计巧妙的 bundles，能否让这一切简单得多。

### 热捧

如果你在 tech 行业工作，你大概已经知道，Stripe 在这个圈子里_基本上受到顶礼膜拜_。它们的 APIs、site design、product detail、support 和 [documentation](https://stripe.com/docs) 普遍受到相当高的评价。它也被认为是一个很棒的工作场所，以至于“我们 Stripe 正在招聘”已经成了 Twitter 上的一个梗。每天，你都会看到一些连 product 都没用过的人发帖盛赞这家 company——在我看来，这似乎……很奇怪。

不过，[我可不是什么文化分析师](https://twitter.com/itunpredictable/status/1254807547149598724?s=20)——我只是来解释 tech 如何 works 的。重要的是，Stripe 在 developers——也就是它们的 core audience——中的声誉牢不可破，而我自己也是 user，它们的 APIs 和 documentation 确实相当出色。所以，一般来说，如果你想排除杂音，弄清某样东西到底好不好，就看看实际的 users 都在说什么。

## 延伸阅读

-   A guide on [how to accept internet payments](https://www.bigcommerce.com/blog/how-to-accept-credit-card-payments-online/#merchant-account-payment-gateway) if you’re _not_ using Stripe is a good advertisement for Stripe
-   There are [plenty of Stripe alternatives](https://www.g2.com/products/stripe-stripe-payments/competitors/alternatives) that generally fly under the radar but should get more attention, like [Adyen](https://www.adyen.com/)
-   Stripe’s [guide to PCI compliance](https://stripe.com/guides/pci-compliance) does a good job explaining why building your own systems is so hard