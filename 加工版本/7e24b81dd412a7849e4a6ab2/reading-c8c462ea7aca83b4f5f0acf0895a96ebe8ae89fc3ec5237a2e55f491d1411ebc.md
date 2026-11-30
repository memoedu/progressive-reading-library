# Zapier 能做什么？

Zapier 是一种 tool，帮助 business people 在自己最喜欢的 tools 之间 make custom integrations，而不需要 write 任何 code。

## 简而言之

[Zapier](https://zapier.com/) 是一种 tool，帮助 business people 在自己最喜欢的 tools 之间 **make custom integrations**，而不需要 write 任何 code。

-   大多数 SaaS tools 都依赖某种 **integration**，把你需要的 data 放到你需要它的地方（例如，把 Salesforce data 放到 Hubspot 中）
-   对于常用的东西，Tools 有 native、built-in integrations，但为你的需求 building **custom ones** 则需要 developer 的时间
-   Zapier 让你能够 create custom integrations——用来 share data、trigger workflows 等等——而**不必 code**，也不必依赖你的 engineers
-   最近，Zapier 一直在通过一种用于 create custom forms 的 tool + 一个 no-code database 来 **expanding 他们的 product line**

Zapier 声称，Fortune 1,000 中将近 70% 都在某种程度上使用这个 tool，所以它相当受欢迎。但要理解 Zapier，首先必须理解不起眼的 integration。

## integration 是什么？

几乎每个 SaaS tool 的网站都会在某处提到自己的“[integrations](https://technically.dev/universe/integration)”——那些_究竟是_什么？

简而言之，integration 就是**一个 system 或 tool 与另一个 works with 的情形**。在 SaaS tools 的语境中，integrations 通常 fall into 以下两个 categories 之一：

### 1) Data sharing——tool #1 向 tool #2 automatically sends data

data sharing integration 的一个 simple 而常见的 example，就是 [Hubspot](https://www.hubspot.com/) 与 [Salesforce](https://www.salesforce.com/) 之间的 integration。Hubspot 是 marketing 的 system of record，Salesforce 是 sales 的 system of record——而这些 teams 经常需要 share data。Marketing 可能想针对 contracts 即将 renewals 的 existing customers 来 run a campaign；Sales 可能想知道谁与 marketing emails 的 engaged 程度最高，以便联系他们进行 upsells。因此，Hubspot data 需要在 Salesforce 中，而 Salesforce data 也需要在 Hubspot 中。

确实，Hubspot 有一个 [Salesforce integration](https://www.hubspot.com/products/salesforce)，用他们的话来说，它让你能够“将 HubSpot 与 Salesforce 进行 Sync，从而在你的两个 platforms 之间实现 fast、reliable 且 powerful 的 integration。”也就是用商业话术表达上面的意思。现在，在你的 Hubspot CRM 中，你可以看到哪些 customers 即将 renewal，并针对他们 trigger 一个 automated email campaign。

### 2) Triggers——tool #1 让某件事在 tool #2 中发生

除了 sharing data，你可能还需要根据一个 tool 中的 data，在另一个 tool 内部 _take action_。在我工作过的 startups 中，一种常见用法是：只要 marketing 或 sales 中发生重要事情，就 sending automatic Slack messages。在 Retool，我们有一个 #big-fish channel，每当一个在大公司工作的 new contact 被 added 到 Hubspot 时，就会有一条 message 被 sent 到这个 channel（仿佛在说，salespeople，去拿下他们吧）。

integrations 有意思的地方在于，它们是 **two-sided** 的——换句话说，由 Hubspot 来 build 一个 integration，把 Salesforce data 放入 Hubspot，与由 _Salesforce_ 来 build 一个 integration，把 Salesforce data 放入 Hubspot，同样合乎情理。因此，你经常会看到两套 integrations——由参与 integrating 的各家公司中各自的 engineering teams built 的不同 integrations——它们有着不同的 designs 和 priorities。

## integrations 在底层如何 work

从根本上说，当一家公司“builds”一个 integration 时，他们_真正_做的是围绕另一个 tool 的可用 [APIs](https://technically.dev/universe/api) 来 creating automation。一个 developer 完全可能自己使用那些 APIs，并 built 一个 identical integration；只不过不必这样做会更省心。换句话说，一个 tool 很少会对另一个 tool 的 data 拥有什么“secret access”。

我来证明给你看。让我们看看前面谈到的那个 Hubspot <> Salesforce integration。如果你是 developer，不用 native Hubspot integration，你会如何把 Salesforce data 放入你的 Hubspot CRM？花了几个小时翻查他们组织得乱七八糟的 API docs 后，我找到了一个 [simple query](https://developer.salesforce.com/docs/platform/graphql/guide/graphql-about.html)，可以使用 [GraphQL](https://technically.dev/posts/whats-graphql) 来 retrieve Salesforce contacts：

```
    query contacts {      uiapi {        query {          Contact {            edges {              node {                Id                Name {                  value                }              }            }          }        }      }    }
```

有了来自 Salesforce 的大量 contact data，接下来你就可以使用 Hubspot 的 [Contacts API](https://developers.hubspot.com/docs/api/crm/contacts)，针对来自 Salesforce 的每一个 contact，向 Hubspot 中 insert 一个 new contact（或 update 一个 existing contact）。你可以把这段 code 放到一个 [server](https://technically.dev/universe/server) 上，并 set 它每小时、每天 run 一次，或者采用任何你喜欢的频率。诚然，这是一种 simplification，但你应该明白大意了——integration 无非就是来自两个 tools 的 APIs 在 working in tandem。

实际上，你绝不会 write 这段 code，因为 Hubspot 有一个 **native integration** 会替你完成这些工作。native integration 就是由你正在使用的 tool built 的 integration，它会完成你需要的 integrating，而不要求你自己 write 任何 code 或 [query](https://technically.dev/universe/query) APIs。随着时间推移，这些 integrations 通常会变得越来越好，以至于除非你对 customization 有极强的需求，否则自己动手就显得很蠢。

但在很多情况下，你正在使用的 tools 根本没有那些让你能正常使用它们所需的 integrations。不过，它们_确实会_提供 APIs，让你可以在有意愿的情况下自己 build 那些 integrations。总的来说，这可能需要做大量工作，而且对你的 engineering team 而言，它的 priority 很可能不如 customer facing 的东西。那么，当 Marketer 或 Salesperson（或其他任何人）需要一个 custom integration 时，该怎么办呢？

# Zapier product：让人人都能使用 integrations

Zapier product 非常 simple——它让你无需 writing code，就能把一个 tool connect 到另一个 tool。最容易解释它的方式，就是让你看看它是什么样的。

你们很多人都知道，我们 Technically 有一个 **paid tier**。令人费解的是，出于我无法理解的原因，有时，偶尔，隔三差五，就会有 subscribers cancel 他们的 subscriptions。我想弄清楚他们_为什么_会 canceling，所以我希望向每个 cancels 的人 automatically send an email，问问他们我原本可以在哪些地方做得更好。我可以在 Zapier 中相当轻松地做到这一点。

Stripe 是我的 payment provider，因此他们掌握人们何时 cancel 的 data。而我会用 Gmail 从我的 account send emails。完成这件事非常简单，只要挑选你想 integrate 的 apps，选择你希望基于哪些 events 或 data 来 trigger，再 adding 你想执行的 steps 即可。

我首先 choosing Stripe 作为我的 trigger app（并向它进行 [authenticate](https://technically.dev/posts/how-does-authentication-work)，这里没有展示这一步），然后从 Zapier recognizes 的不同 events 的 list 中挑选。

![canceled subscription stripe](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/7e24b81dd412a7849e4a6ab2/media/81f09445833869d04a1a06eecf72e06168e82f5d-2048x1234.png>)

在下面的 screenshot 中，我正在把来自 Stripe 的 customer email field adding 到 email 的“to”中。Zapier 会负责 automatically populating 这些 fields，因此你只需要从一个 simple dropdown 中选择它们。

![select customer email](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/7e24b81dd412a7849e4a6ab2/media/b9201bcdced81374a5286dd669d8c0ae1ad106a9-1456x865.jpg>)

然后，我会填好 send 这封 email 所用的发件人、subject 和 body，就可以开始了。

![send cancellation email](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/7e24b81dd412a7849e4a6ab2/media/28ada5bd9cd560d3f08b9bd419fa58f7373bf0bd-2048x1215.png>)

这是一个从 Stripe 到 Gmail 的 simple two step workflow。但你可以根据需要 add 任意多的 steps，使用任意多的 tools。你还可以在 steps 之间 format 你的 data，并 add filters。如果我们想把这个 workflow limit 为仅针对 US 的 customers，我可以 add 一个 filter step，把 currency type limits 为 USD：

![zapier test setup](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/7e24b81dd412a7849e4a6ab2/media/54416128213aa2f1bbb2085639f4b25640846f3d-2048x1232.png>)

Zapier 上大约有 5,000 个不同的 apps，有些像 Stripe 和 Gmail 一样受欢迎且 well supported，另一些则没那么受欢迎，获得的支持也没那么好。其中一些 apps 由 Zapier 自己 built 和 maintained，另一些则由那些 apps 的 developers 以及 community created。说到这里……

有一件事如果不提，就是我的疏漏，那就是 [Zapier 的 community](https://community.zapier.com/)。他们有丰富而活跃的活动、[help forums](https://community.zapier.com/get-help-50)、[展示与分享](https://community.zapier.com/show-tell-5)，甚至还有 [learning courses](https://learn.zapier.com/)。此外，还有一个 [contractors 的 directory](https://zapier.com/experts)，可用于 outsourcing 你在 Zapier 上的使用工作。

敏锐的观察者似乎会发现，这个 automation 领域有不少 **marketing fluff**，它们不是来自 Zapier 自己，而是来自那些靠它赚钱的所谓“专家”。浏览一下 LinkedIn 和 Twitter，就会发现大把这样的人：他们声称，通过 creating simple automations 就能每周为你节省 20+ 小时，自称“10x automation 高手”，等等。我发现，关于你实际会用 Zapier 这样的 tool 做什么，以及它实际上能为你节省多少时间，存在大量夸大其词的说法——尤其是在 social media 上。有些人把这称为 Notion Effect™。

# 其他 Zapier 相关内容

与我们在 Technically 介绍过的许多公司一样，Zapier 最初是一个针对特定用途的 tool，但随着时间推移，他们将 scope expanded 到了 adjacent product areas。

### 1) Interfaces – 为你的 automations 提供 forms 和 frontends

Zapier interfaces 让你无需 writing code，就能搭建 basic forms 和 webpages，以便 gather data，供你的 zaps 使用。下面是一个简单的 lead capture form 示例，我正在他们的 form editor 中制作它：

![contact us form](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/7e24b81dd412a7849e4a6ab2/media/4488394c0c3124a680092f57961c166d78d59fa4-2048x1211.png>)

因为这个 form 是 native to Zapier 的，所以很容易将人们填入其中的 data 直接 send 到你想要的任何 automations（不过，即使你使用的是其他 form provider，create 一个 simple Zap 来完成这件事也不会难多少）。

### 2) Tables– 一种 no-code database

[Zapier Tables](https://zapier.com/tables) 让你在易于使用的 interface 中 store 来自你的 Zaps、以及供它们使用的 data。可以把它想象成一种 [database](https://technically.dev/universe/database)，但你不需要 write code 就能 view 或 edit 你的 data。如果你的任何 automations generate 了你想要 store 的新 data，或者在某些情况下，table 是最适合你所做事情的 interface（比如 CRM），它或许能派上用场。

![data table](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/7e24b81dd412a7849e4a6ab2/media/2833b65bd01ecf25fe07a8649fbd53d64ae6ad74-1340x882.png>)

在撰写本文时，这两个 products 都处于“beta”阶段，因此尚未 fully available，也还没有准备就绪。

你会注意到，interfaces 和 tables 都将 Zapier 的覆盖范围从其原本仅有的“automation”部分 expand 到了 adjacent product areas。在 interfaces 方面，他们正在与 Retool、Hubspot 的 form builder、Webflow 等 products competing。在 tables 方面，对应的则是 Airtable、Google Sheets 等。但他们的押注在于：既然你已经在 Zapier 中进行 automation，那么顺便在那里做些其他事情也会方便得多。