# OpenAI 是做什么的？

OpenAI 是最受欢迎的 generative AI models provider，提供 GPT-4 等 models。

## 简而言之（TL;DR）

OpenAI researches 并 builds Machine Learning models，并 sells 对它们的 access。

-   对于没有 specialized expertise 的 companies 来说，自行 Building ML models 以供日常使用是**非常困难的**
-   多年来，大型 companies（Google、AWS 等）以及规模较小的 startups，也一直通过**selling access** 到它们的 **home grown models** 来 built businesses
-   OpenAI 做的也是同样的事：对 [GPT](https://openai.com/product/gpt-4) 和 [DALL-E](https://openai.com/product/dall-e-2) 这样的 **powerful ML models** 进行 researches、builds，并 sells access
-   这家 company 有点奇怪：它是 **non-profit 和 for-profit** corporation 的结合体

显然，过去几年 OpenAI 频频出现在新闻中，而且它可能是当今世界上最重要的 companies 之一。

## 买卖 ML models 的 business

虽然 OpenAI _确实_是一个独特的 company case study，但大多数人忘记了（或者不知道），它的 business model 并没有特别新颖。Companies 已经 selling access 到 ML models 有一段时间了（可能有 5+ 年？），其中既有你熟悉的大型 company，也有规模较小、更加 specialized 的 startups。

![frequently bought together](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/e329d9a6fbdde89c75fe56ed264947c1b3103b22-819x541.png>)

想象一下，你是一家 e-commerce company 的 software engineer，想 build 一个 basic recommendation engine，在有人买东西后 recommend relevant products。你有哪些选择？

-   **你可以针对每个 product 手动完成**。这在早期可以奏效，但实际上无法 scale。
-   **你可以尝试自己 build 它**，但你没有 Data Science 背景。你或许能在几周内\_大概\_学会？但这样一来，你就没法做团队需要的其他工作了。
-   **你可以 hire 一位 Data Scientist**，但那要花多少钱？需要多长时间？你可能至少得等 6 个月，才能看到准备好可以 test 的东西。

许多团队_确实_会选择其中一种方案。但你最直接的办法是向别人 **buy** 一个 model，而不是自己 building。即使是 recommendation system 这样 specific 的东西，market 上也有几个选择：

-   [Algolia Recommend](https://www.algolia.com/products/recommendations/)
-   [Recombee](https://www.recombee.com/)
-   [Shopify Recommendations](https://shopify.dev/docs/themes/product-merchandising/recommendations#recommendation-intents)

那么，你在这里实际上是在\_buying\_什么？

当你 buy 一个 ML model 时，你并没有真正得到 model 本身——provider 需要让它保持 proprietary，才能 (a) 靠它赚钱，以及 (b) 持续 improve 它。你_真正_得到的是**对那个 model 的 access**，通常通过一个 [API interface](https://technically.substack.com/p/whats-an-api)。使用 Algolia 的 Recommend [API](https://technically.dev/universe/api) 大致是这样的：

1.  你需要[用你的 data 来 train 这个 model](https://www.algolia.com/doc/guides/algolia-recommend/overview/#events-requirements-for-the-models)。Algolia 会给你 guidelines，说明它们需要什么；基本上就是你所有的 order events，以及过去人们一起 bought 了哪些 products。
2.  你选择想使用哪种 type 的 algorithm：它们提供几个不同的选择，每个都针对不同的 use case 进行了 optimized。
3.  你 preview 这些 results，并确认它们看起来还算像样。
4.  你将这个 model integrate 到你的 app 中。

#### 🚨 容易混淆的地方

如果你是在 buying 这个 model，为什么还需要 train 它？这不就违背初衷了吗？问得好。Algolia 已经 trained 这个 model，让它擅长 recommending 东西，但它需要知道_你的_ sales history，才能 recommend _你的_ items。换句话说，你付费购买的是基于其他东西来 recommend 东西的 core ability，但具体是哪些东西，仍需要被 inputted 到 model 中。

这个 process 的最终 result 是一系列 API endpoints，你在 app 中使用它们来 display recommended products。在有人往 cart 中 adds 了东西之后——或者也许只是在 viewing 某个 item 时——你可能会向 Recommend API\[^1\] make a request，大致如下：

```
GET [https://api.algolia.com/recommend/v2](https://api.algolia.com/recommend/v2){# the product the user is currently viewingproduct_id: “23o8hri3u2tr8721yg”}
```

而你可能会收到类似这样的内容：

```
{recommended_product_ids: [2,45,68,211]}
```

然后，你会拿着那些 product IDs，获取它们的必要 information（name、pictures、price 等），并将它们 display 在“你应该看看这些”的 section 中。如果你好奇，[pricing](https://www.algolia.com/pricing/) 大约是每 1,000 次 requests 收取 $0.60。

这就是 buying 一个 ML model 的基本情况。除了 recommendation systems，你还可以 buy 用于 computer vision、natural language processing 以及许多其他用途的 models。

## 作为 ML selling business 的 OpenAI

OpenAI sells ML models，就像 [Google](https://cloud.google.com/automl)、[Algolia](https://www.algolia.com/)、[AssemblyAI](https://www.assemblyai.com/)，或这个领域中其他许多 startups 一样。非常简单！主要的 difference（除了 research 那部分——见下文）是，OpenAI 的 models 真的、真的非常好。它们宣传的“大” models 有 3 个，但深入阅读 documentation 后，你会发现还有更多可用的 models。

### OpenAI 的 GPT

你很可能[听说过这一个](https://technically.substack.com/p/whats-gpt-3)。GPT 是一个 text generation model——你给它一个 prompt，它就返回一个 sentence、paragraph、essay，或任何你要求的东西。最近的 version 是几周前 released 的 [GPT-4](https://openai.com/product/gpt-4)。

![rihanna superbowl performance](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/af6f524f26f93ec8ed4b2ba4bb6d5b3bd4d07902-1440x934.png>)

你可以通过 OpenAI 的 [ChatGPT interface](https://chat.openai.com/) 使用 GPT-4——你在那里 write 一个 prompt，几乎就像给 model 发短信一样——也可以[通过 API](https://platform.openai.com/docs/guides/chat) 使用。

### OpenAI 的 DALL-E

DALL-E 不做 generating text，而是 generates images。和 GPT 一样，你对它 prompt，它就以相应形式 responds。

![astronaut riding horse](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/02d802e527eecdcce108ab71a350ab84a3cee9ab-1308x1534.png>)

同样和 GPT 一样，DALL-E 既可以通过 OpenAI 提供的简单 UI 使用，也可以通过[供 developers 使用的 API](https://openai.com/blog/dall-e-api-now-available-in-public-beta) 使用。我让 DALL-E 为 Technically generate 一个新的 logo……不怎么样。

![technically dev logos](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/1fd2d43d7038e2c34f35791ce38761bb8b2eaf78-2048x983.png>)

### OpenAI 的 Whisper

[Whisper](https://openai.com/research/whisper) 是 OpenAI 向公众提供的第三个、也是最后一个 model——它专为 **transcribing audio to text** 而 built。它适用于许多不同的 languages，甚至可以将 English 以外的 language transcribe _成_ English。Whisper 似乎远没有 GPT 或 DALL-E 那么受欢迎——我甚至在 Whisper UI 中注意到了某种 GPT 的“广告”：

![text davinci playground](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/984b49e3f7ca7548a41d5103069354f93cffac2a-2048x1207.png>)

Whisper 是唯一一个 [open source](https://technically.substack.com/p/whats-open-source) 的主要 OpenAI model。你可以[查看](https://github.com/openai/whisper)[它的 GitHub](https://github.com/openai/whisper)，[就在这里](https://github.com/openai/whisper)。

### 其他 OpenAI models

除了他们在 homepage 上宣传的那 3 个主要 models，你还可以通过 API 使用另外几个 OpenAI models：

-   [Embeddings](https://platform.openai.com/docs/models/embeddings) – 一种“middleware” model，用来将 text convert 成可以在其他 models 中使用的 numbers。
-   [Moderation](https://platform.openai.com/docs/models/moderation) – 一组 models，用来 detect text 是否是 threatening、sexual 等。
-   [Codex](https://platform.openai.com/docs/models/gpt-3) – 一个如今已 deprecated（也就是说：已经老旧，而且 unsupported）的 model，用于为 software engineers 进行 generating code。如今已是 GPT 的一部分。

OpenAI 还将一批 models 进行了 open sourced，供任何人使用，包括前面提到的 Whisper。

## 作为 research company 的 OpenAI

我得承认：到目前为止，我对 OpenAI 的描述有一点失真。因为，尽管他们至少从严格意义上说_确实_是一家靠 selling ML models 来赚钱的 company，但事情远不止这么简单。看看 OpenAI 是如何描述自己的：

![openai mission statement](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/de92b4ed884ec4fed1974c15d14d25742e82af28-1302x260.png>)

或者看看 [Wikipedia](https://en.wikipedia.org/wiki/OpenAI) 对 OpenAI 的描述：

![openai description](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/22b24f41ee0912444ad251ca3274816793a08da3-1346x212.png>)

先说一点历史：早在 2015，一群 researchers、entrepreneurs，以及 AWS 这样的 companies，共同 formed 了一个名为 OpenAI 的 non-profit，目标是开展 **AI research**。这群人承诺提供 $1B 的 donations；这是当时的 [原始博文](https://openai.com/blog/introducing-openai)。从那以后，他们基本上专注于 recruiting 尽可能优秀的 AI research 人才，与 [Google Brain](https://research.google/teams/brain/)、[The Allen Institute](https://en.wikipedia.org/wiki/Allen_Institute_for_AI) 和 [Deepmind](https://www.deepmind.com/)（现在也是 Google 的一部分）等其他 labs 展开 competing。有句流传很广的话说，AI researchers 比 NFL quarterbacks 还贵（我无法从 statistically 的角度 verify 这一点）。

每隔几个月，OpenAI 就会 release 某种免费的 playground，让人们试用他们正在开展的 research，比如早在 2016 就推出、用于 reinforcement learning 的 [OpenAI Gym](https://openai.com/research/openai-gym-beta)。Gym 的 GIFs 经常疯传，因为里面是一个滑稽的火柴人，常常看起来像是在时空中飞驰：

![every months openai](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/7b94db791f42514a174c20b3/media/47b78647bc4012885160af3aa60783ab3308da97-545x469.gif>)

他们的主要 cost 开始变成 compute power：这些 state of the art models 的 train 实在贵得惊人。仅在 2017，他们就在 [training](https://technically.dev/universe/training) 上花了 $8M！任何在那段时间接触过 AI 圈子的人都能告诉你，“OpenAI 的氛围”非常独特：tech 领域确实还没怎么见过资金如此充裕、又吸引了这么多顶尖人才的 research lab。也许自 Bell Labs 以来就没有过？

到了 2019，随着几件事情的发生，情况开始改变：

-   Microsoft 宣布他们正在向 OpenAI investing $1B（！）
-   OpenAI 从 non-profit transitioned 成了一种叫作“capped-profit company”的组织
-   他们宣布将开始 commercializing 他们的 models

换句话说，他们开始从一家 research company transitioning——或者至少是 expanding——成一家正儿八经的 company。这个 capped profit 的安排基本上 stipulates，投向 OpenAI 的 investments 只有在已经_为_ OpenAI generated 了 100x returns 之后，才能开始让你赚钱。换句话说，如果你 invest $1M，只有当这 $1M 为 OpenAI 赚到 $100M 之后，你_才_能开始从这 $1M 上 earning returns。这是一种不寻常的 structure，但它让 OpenAI 得以开始 raising 多得多的 money。

与 Microsoft 的 relationship 至关重要，因为它让 OpenAI 能够 manage 自己的 compute spend。我们不知道具体 figures，但通常的 assumption 是，他们在使用 Microsoft 的 [cloud](https://technically.dev/universe/cloud) platform Azure 时享有极大的 discounts。今年 1 月，又有一项_非常_重大的公告：Microsoft 正在向 OpenAI [investing 多得多的 money](https://www.theverge.com/2023/1/23/23567448/microsoft-openai-partnership-extension-ai)（也许是 $10B，没人能确定），其中很大一部分以 Azure credits 的形式提供，使 OpenAI 能够继续在 training 上投入巨额资金。

如今，OpenAI 的大多数新 releases 都不是 [open source](https://technically.dev/universe/open-source)，而且明显侧重于 commercialization。[Pricing](https://openai.com/pricing) 通常以 per use 为基础，他们甚至还有一个专门展示 [customer case studies](https://openai.com/customer-stories) 的页面。哦，顺便再说一句，如果这些还不够有趣的话：Elon Musk 曾是 board 的成员。

所以，OpenAI 到底是做什么的？嗯，它有点像一家 research company，有点像一个 ML model provider，同时也做一些其他事情。