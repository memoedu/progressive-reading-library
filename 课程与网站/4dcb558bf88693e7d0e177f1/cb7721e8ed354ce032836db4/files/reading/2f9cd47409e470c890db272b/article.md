# Plaid 做什么？

Plaid 充当 apps（如 Venmo）与你的 bank 之间的 intermediary，让你能够 log in 并 share data securely。

## 简而言之（TL;DR）

Plaid 充当 **apps（如 Venmo）与你的 bank 之间的 intermediary**，让你能够 log in 并 share data securely。

-   随着**越来越多的 personal finance apps**（比如 Robinhood、Venmo、Current 等）出现，developers 需要能够 connect to 并 access 你的 bank accounts 的方法 
-   这种 connection **出了名地困难**——每家 bank 都有自己 idiosyncratic APIs、legacy architectures 和 ugly UX
-   Plaid 为 developers 提供一个 **connection layer**，让他们能够轻松 connect to 并 work with bank accounts，还为像你这样的 users 提供一个 **simple UI** 来 log in

虽然这个 product 听起来可能很简单，也很容易理解，但幕后有_大量_艰苦工作，才使那种 smooth experience 成为可能。而且这家公司也上了新闻——在 **Visa 的 $5B acquisition** 被 DOJ blocked 之后，他们再次 independent，并准备 grow。

> _Justin，你为什么要写 Fintech？你懂什么？_

嗯，我对什么都一无所知，这也不例外。不过，既然 Plaid 的 users（那些用 Plaid 的 APIs 来 _build_ 的人）是 developers，就值得解释一下！

## 为什么 apps 需要你的 financial information

要理解 Plaid 为什么存在，最简单的方法就是想想那些实际使用它的 apps，也就是他们的 customers。[Venmo](https://venmo.com/) 就是一个很好的例子，本文接下来都会沿用这个例子。

Venmo 需要 **access 你的 bank account(s)**。这样你才能真正把 money 放进 system，make payments beyond your balance，付房租，把钱交给卖大麻给你的人，等等。那么，如果你是 Venmo，究竟该怎么做呢？没有 Plaid，日子可不好过：

### 1) 外面有很多 banks

世界上有数千家 financial institutions，而且还有更多正在 coming online（像 [HMBradley](https://www.hmbradley.com/) 这样所谓的“Neobanks”正风头十足）。虽然 Venmo 的 users 中，占比最大的一群可能使用 Bank of America 或 Chase 这样受欢迎的 banks，但仍有数百万 potential users _并不_使用这些 banks。如果 Venmo 能够 support connecting to 它们，就能 expand 其 potential user base。[很可能有](https://en.wikipedia.org/wiki/Banking_in_the_United_States#:~:text=As%20of%20December%2031%2C%202019,savings%20institutions%20in%20the%20U.S.) 5K+ 家 banks，仅在 U.S 就是如此。

### 2) 每家都有不同的 requirements

Venmo 想要 connect to 的每家 bank 都有非常不同的 [APIs](https://technically.dev/universe/api) 和 [authentication](https://technically.dev/universe/authentication) schemes。Bank of America 可能只需 username 和 password 就够了，而 Chase 则可能 require multi factor authentication。在 Bank of America 进行 Viewing balances 可能 require 一个 account name，而在 Chase 则 requires 一个 account number。这些_听起来_可能只是小细节，但当你尝试 support 50+ 家 institutions——_而且_ requirements 还在不断 changing——最终就会形成令人不堪重负的 workload。

#### ⛓️ 相关的 concepts

我在这里描述的问题并非 banks 和 fintech 独有。任何依赖 integrations 的公司，都会为 maintaining 这些 integrations 的细微差异、让它们保持 updated 等事情而苦恼。我工作过的几乎每家公司都是如此。

如果像 Venmo 这样的 apps 有整支 engineers 团队，只专注于 maintaining 与 banking providers 的 [integrations](https://technically.dev/universe/integration)，我一点也不会惊讶（再说一次，这是在 Plaid 出现之前）。他们必须不断 monitor 这些 integrations。

### 3) Data 在频繁 moving around

Financial data 是我们拥有的最 sensitive 的 data 之一。如果你把自己的 username、password、account number 等 inputting 到 Venmo 的 systems 中，以便 connect to Bank of America，那就给他们带来一项_极其_重要的责任：steward 那些 data，确保它们是 encrypted，handle re-authentication，等等。_每当_ data 在你的 banking provider 与 Venmo 之间 moves 时，都会牵出一大堆麻烦。

#### 🔍 深入看看

将 credentials 和 basic data storage 进行 Outsourcing，对较小的 clients 更有意义。较大的 clients 通常无论如何都会 store 这些 data，因为他们还需要将其用于其他事情。

\---

从更大的角度来看——核心意思是，financial applications 如果想要 connect to banks programmatically，就会面临一个令人望而生畏的问题。而过去几年里，这类 apps 开始_大量_出现，涵盖 stock trading、credit cards，乃至 moving money around。这正是 Plaid 发挥作用的地方。

## Plaid product 的基础知识

Plaid 提供了一种将与 banking providers 的 integrations 进行 **outsource** 的方式——他们为你提供 smooth APIs，用于 connecting to 和 integrating with banks，这样你的 engineering team 就不必自己做了。Plaid product 有 2 个主要 user groups——developers 和 end users——下面我们分别看看。

### 1) 开发者（Developers）

Developers 使用 Plaid 来 connect 他们的 applications 与 financial institutions，并 work with 那些 accounts（view balances、transaction history 等）。如果你是在 Venmo 工作的 developer，你就会将自己的 app hook up 到 Plaid，让你的 users 能够 connect 他们的 Bank of America accounts，并把 money 放进 Venmo。

Plaid 为 developers 提供了[一套很棒的 documentation](https://plaid.com/docs/)。有两个关键 concepts 需要掌握：

-   [**Links**](https://plaid.com/docs/link/) – 将你的 app connecting 到某位 user 的 bank account 的 process
-   [**API**](https://plaid.com/docs/api/) – 对那个 bank account 进行操作的 process，例如 viewing balances

这正是 Plaid 真正出彩的地方——尽管每家 bank 用于 moving money around 的 APIs 都完全不同，Plaid 提供的 layer of abstraction 却让你可以完全忽略这些差异。如果你想 check 某位 user 的 account 的 balance，就可以使用 Plaid 的 [accounts API](https://plaid.com/docs/api/products/#accountsbalanceget)——一个 single [endpoint](https://technically.dev/universe/endpoint)，_适用于每家 bank_。他们负责完成其中的艰苦工作，将“给我 account balance” translating 成每家 bank 所 requires 的 specific language 和 structure。

### 2) End users（像你我这样的人）

Plaid 并不_只是_一组 APIs——他们还提供一个用于 connecting 银行的 user interface。如果你是 Venmo 的 user，想把你的 account connect 到 Bank of America，你很可能会看到一个类似这样的 screen：

![bank of america](<media/eb9c596db0ab90b3981375d38e4002c858ea5103-368x524.png>)

这个 page _并不是_由 Venmo developed 的——它来自 Plaid。对于他们的大多数 customers，他们负责**整个 integration process**，而不只是 [backend](https://technically.dev/universe/backend)。这一点很重要，因为这让他们能够 _own the data flow_，并通过 encrypting 以及让你的 credentials 保持 secure 来提供 value。

![plaid banking comparison](<media/bc4a2519928919ebe02d6fe849d2a9d03d92b150-1863x1187.jpg>)

再补充两点：

### Plaid 的 product expansion strategy

过去几年里，Plaid 一直努力将业务 expand 到 banking 之外，成为一个更全面的 financial **platform**。举几个 examples：

-   [Investing](https://plaid.com/docs/api/products/#investmentsholdingsget)——你的 investment history 和 holdings
-   [Payroll](https://plaid.com/blog/payroll-data-access/)——你的 pay day history 
-   [Liabilities](https://plaid.com/docs/api/products/#liabilitiesget)——你的 credit card 和 loan history

Plaid 一直在努力为所有这些 data 提供 support，并 adding 新的 API endpoints，让 application developers 能够使用这些 data。你很容易就能想象，在未来，像 [Better Mortgage](https://better.com/) 这样的 company 可以使用 Plaid，即时获取你的 account transfers 和 liabilities 的 history，并在几分钟内给出 loan decision（他们其实已经算是在这样做了）。

### Plaid 并不是 payment processor

尽管他们的 marketing 可能没有把这一点讲得特别清楚，但 Plaid 实际上并不 process 或 facilitate payments（至少在 UK 之外是这样）。他们负责 connecting 你的 bank accounts，以及基本的 read-only data（account balances 等），但他们自己实际上并不会 move money around——他们通常依靠像 [Stripe](https://fin.plaid.com/articles/inside-ach-payments-with-stripe-and-plaid/) 或 [Wells Fargo](https://www.wellsfargo.com/biz/merchant/) 这样的 third party provider 来完成这件事。

[documentation 中有一节](https://plaid.com/docs/api/products/#payment_initiationpaymentcreate)介绍 initiating payments，但它还处于 beta，而且[似乎仅限于 UK](https://plaid.com/uk/products/payment-initiation/)（那里有自己的一套 complex open banking standards）。

## 整个 Visa 风波

Plaid 最近频频出现在新闻中。2020 年的 January，[消息传出](https://techcrunch.com/2020/01/13/visa-is-acquiring-plaid-for-5-3-billion-2x-its-final-private-valuation/)，Visa 正计划以 $5.3B acquiring Plaid。当时，这家 startup 已 raised 略多于 $300M，而 acquisition price 是上一 round 的 valuation 的 2x；换句话说，对所有相关的人来说，这都是一次不错的胜利。但由于 Visa 是一家大 company，而且双方的 businesses 大量 overlap，Department of Justice 开始调查这起 merger。他们担心的是 **anti trust**——Visa acquiring Plaid 会不会让他们获得 unfair advantage，并开始呈现出 monopolistic practices 的样子？

将近整整一年之后，到了 November，DOJ 终于认定，这起巨无霸 merger 不太妙，于是 [filed a lawsuit](https://www.cnbc.com/2020/11/05/doj-files-antitrust-lawsuit-to-block-visas-plaid-acquisition-.html)，试图阻止它。当时，Visa 和 Plaid 面临一个抉择——是尝试 fight 这场 lawsuit，还是干脆放弃？

说起来，我可不是 lawyer。有人会说，我还跟法律有过冲突。但有一点要记住：在 2020 年期间，financing landscape 彻底爆发了——startup 的战场上，到处都是高得离谱的 valuations 和 multiples。“圈内人”毫不怀疑，到 2020 年底，Plaid 作为一家 independent company，其价值会远远超过 $5B。CEO 最终于 January [在 Twitter 上宣布](https://twitter.com/zachperret/status/1349158558634565635?s=20)，Plaid 将 calling off 这起 acquisition，并保持 independent。

如果你想知道这是不是明智之举，我也不知道，去看看 Twitter 什么的吧。

## 延伸阅读

-   [An explainer on ISOs](https://fattmerchant.com/blog/what-is-an-iso/#:~:text=Simply%20speaking%2C%20an%20ISO%20%E2%80%93%20or,handle%20merchant%20accounts%20for%20businesses.), the world of third party payment providers
-   [An interesting discussion](https://security.stackexchange.com/questions/198005/is-plaid-a-service-which-collects-user-s-banking-login-information-safe-to-use) on Security Exchange about Plaid’s security practices

> _Thanks to Charley Ma for edits and corrections ✍️_