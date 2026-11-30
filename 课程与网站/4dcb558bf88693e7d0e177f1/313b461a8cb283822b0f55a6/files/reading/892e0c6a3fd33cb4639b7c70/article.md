# GPT-3 是什么？

GPT-3 是一个会 generates text 的 Machine Learning model。

## 简而言之

GPT-3 是一个会 generates text 的 Machine Learning model。你给它一点与你想要 generate 的内容有关的 text，它就会完成剩下的工作。

-   Machine Learning models 让你能够根据过去的 data 来 make predictions，而 **generation**（creating text）是 predicting 事物的一个 special case
-   OpenAI 是一个 non-profit research group，多年来一直在研究这个 model——这是继 [GPT](https://openai.com/blog/language-unsupervised/) 和（倒吸一口气）[GPT-2](https://openai.com/blog/better-language-models/) 之后，第三个名副其实的 version
-   GPT-3 model 通过 **few shot learning** 来 trained，这是一种 experimental method，似乎正在 language models 中展现出 promising results
-   GPT-3 因为**表现有多好**而引起了热议——它可以 generate [整篇 published articles](https://maraoz.com/2020/07/18/openai-gpt3/)、[poetry 和 creative writing](https://www.gwern.net/GPT-3)，[甚至 code](https://twitter.com/hturan/status/1282261783147958272)

OpenAI 研究 language models 已经有一段时间了，每次 iteration 都会成为新闻。不过，GPT-3 似乎代表着一个转折点——怎么说呢，好得让人害怕。

## Text generation 与 ML models：文本生成与机器学习模型

GPT-3 是一个 **language generation model**。说起来，我大学主修 Data Science，却仍然会对这件事感到困惑，所以值得从基础重新温习一下。[Machine Learning](https://technically.dev/universe/machine-learning) 无非就是弄清楚 _relationships_——某件事对另一件事有什么 impact？当你处理 structured problems 时，这很容易理解——比如根据 bedrooms 的 number 来 predicting housing pricing——但当你进入 language 和 text 的领域时，就有点令人困惑了。ML models 在 generate text 时到底在 _doing_ 什么？这究竟是如何 work 的？

理解 text generation 最简单的方法，就是想想你的一位好朋友（假设你有的话）。如果你们相处得足够多，到某个时候，你就会很熟悉对方的举止、措辞和偏爱的聊天话题——熟悉到你或许能够 reliably **predict 他们接下来会说什么**（“接着说完彼此的话”）。这正是 GPT-3 和其他类似的 models 的工作方式——它们 learn 大量关于 text 的东西（我是说，真的非常多），然后根据它们到目前为止见过的内容，predict 接下来会出现什么。

language models 实际的 internals 显然非常吓人，也非常复杂——大多数重大进展都来自满是博士的大型研究团队，这并非没有原因。

#### 🔍 深入看看

对于偏爱 statistics 的读者来说，大多数 language models 的工作方式，是 building 其 training data 的一个 basic probability distribution（哪些 words 以什么 frequency 出现），并用它来 predict 接下来会出现什么。Advanced models 则更进一步：remembering longer term dependencies，using 像 sentence length 这样的 metadata，以及最重要的，用他妈海量的 data 来 getting trained。

GPT-3 真正的 innovation——以及开启这一切的[那篇在 May published 的 paper](https://arxiv.org/abs/2005.14165) 的 innovation——是一种叫作 **few shot learning** 的 [training](https://technically.dev/universe/training) method。

## Big training 与 few shot learning：大规模训练与少样本学习

一般来说，如今 ML 的 cutting edge 与能否获得**大量 training data**，以及用来 run 这些 training jobs 的 powerful compute 密切相关。GPT-3 也不例外——OpenAI 团队用 175 billion parameters 来 trained 它，据他们说，这“比以往任何 non-sparse language model 都多 10x”。他们 used 了一个由 plaintext words 组成的 45TB dataset（45,000 GB），将其 filtered 到区区 570GB，并 used 了 50 petaflops/day 的 compute（1020 operations per second，再 times 50）。简而言之——这是一项规模庞大、极其昂贵的工作。

不过，转折在于，为 language models 使用 big training sets 并不是什么新想法——尽管 GPT-3 _确实_用创纪录数量的 data 来 trained，但这只是拼图的一部分。OpenAI 宣称，这里真正的杀手锏是 [**few shot learning**](https://arxiv.org/abs/1904.05046)——也就是 model 能够 use 它已经 learned 的 general knowledge，并将其 apply 到 specific tasks 的能力。基本想法是，你给已经 trained 的 model 几个你想要 produce 的内容的小 examples，它就会将这些 knowledge 与它已有的“天才”**combines** 起来，从而 produce 真正 specific to 你需求的东西。

为了说得更具体一些，让我们看看一个曾小范围走红的 GPT-3 examples：这个 model 能够 write [一篇关于 Bitcoin forums 的 entirely coherent article](https://maraoz.com/2020/07/18/openai-gpt3/)。作者给了 GPT-3 一些介绍他的背景和网站的 basic text，作为“few shots”，它就能够 produce 听起来正常得令人惊讶的东西。下面是一小段：

![are you being](<media/c6ffcca768afe6e4d45676ea1cbd322dc1b4a802-1826x1034.png>)

Few shot learning（以及与它相近的 one shot learning）并不是什么新 concept——但魔鬼藏在细节里，而 GPT-3 或许是最有效地展示如何拿捏其中分寸的 demonstration。微妙之处在于，你如何 connect 通过庞大的 training process acquired 的“general knowledge”，与通过那些 domain specific examples 的“few shots” acquired 的“specific knowledge”。

## 这意味着什么

如果你在网上仔细搜寻，就会发现人们对 GPT-3 基本上有两种反应：

1.  这也太酷了！看看我能用它做什么！
2.  末日就要到了

![tech world apocalypse](<media/2b7b594a2127f1d761011d95f4216d0d86583656-500x500.png>)

GPT-3 不会伤害你，但它确实很重要——让公众能够接触到 NLP 的重大 advancements 是件好事，而在 ML research 中建立 transparency，也是 OpenAI [最初成立](https://openai.com/charter/)的主要原因之一。如果你有机会亲自玩一玩，就会发现，媒体着重强调的是 GPT-3 这类 models 所 produce 的那些_好_东西，但总的来说，它们 generate 的很多都是无害的胡言乱语。

但让 GPT-3 _真正_有趣的是，OpenAI 正在[通过 beta API 向有限数量的人 releasing 它](https://beta.openai.com/?app=creative-gen)。你将能够向 [API](https://technically.dev/universe/api) pass 一小段 text（也就是“few shots”），并 programmatically 获取返回的 generated text。

#### 🧠 唤醒你的记忆

APIs 让你能够通过 web，以 programmatically 的方式 access data 或 functionality。

这是一种非常有趣的 expose model 的方式——因为 training 是如此 intensive，你无法在自己的 laptop 上 train 它，甚至在 [cloud](https://technically.dev/universe/cloud) 中也不行（除非你富得惊人）。[APIs](https://technically.dev/posts/whats-an-api) 让人们能够 _use_ 这个 model，而不必 _building_ 它——至少我本人很期待看到 users 会想出什么。

## 延伸阅读

-   [The OpenAI paper on GPT-3](https://arxiv.org/abs/2005.14165)
-   [An article generated (mostly) by GPT-3](https://maraoz.com/2020/07/18/openai-gpt3/)
-   [Creative writing and fiction via GPT-3](https://www.gwern.net/GPT-3)
-   [More about the OpenAI charter and timeline](https://openai.com/about/)