# 这从来都不是 LLM performance 的问题

警惕 benchmark。

![rick and morty](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/dd47be80f23721649c6f78edaf6d52736e6cf948-590x350.png>)

LLM community 痴迷于 benchmarking model performance。我写这篇文章时，Mistral 刚刚 [released](https://mistral.ai/news/mistral-large/) 了他们新的“flagship” model，并立即将讨论集中在它相对于其他 models 在“commonly used benchmarks”上如何 performs：

![gpt4 ai benchmark](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/6a0da3483a17e35ea8034e98ffef5ba08619165e-957x485.png>)

整篇博文（我建议读一读）只是在逐项介绍这个 model 在 benchmarks 上如何 performs，以及它 _relative to other models_ 的情况，涉及从 math 和 coding 到 multilingual capabilities 的各个方面。

![mistral performance comparison](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/2f759b8ad5e4136cf96a363222a45d14e43483d2-1202x280.png>)

不只是 Mistral 将其 offering 的 value 建立在 benchmark accuracy 上。HuggingFace 广受欢迎的 [OpenLLM leaderboard](https://huggingface.co/spaces/HuggingFaceH4/open_llm_leaderboard) 也沿着类似思路 compares [open source](https://technically.dev/universe/open-source) LLMs。Anthropic 在 released Claude 3 时，整个 [marketing push](https://www.anthropic.com/news/claude-3-family) 都围绕 benchmarks 展开：

![claude 3 benchmarks](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/b7bc9dc916e8a024156172469611bfa01b576aa6-1190x1722.png>)

这种紧盯 benchmarks 的倾向可以理解——目前，这基本上是 measure 这些 models 相互表现如何的唯一 semi-objective 方式。但它很危险，因为它**没有抓住重点**，没有看清整个 AI 领域的发展方向，而且是教科书式的 product marketing antipattern。

我们在 developer tooling 中已经数百次见过这种趋势：再过几年，underlying LLM 就不会那么重要了。Large Language Model performance 已经高度 commoditized，而且还会继续朝这个方向发展。真正重要的将只有**你在这些 models 之上 build 的 experience**，以及这为你的 customers 带来了什么能力。

## ChatGPT 的很大一部分价值在于 Chat，而不是 GPT

我用过所有主要的 [LLMs](https://technically.dev/universe/llm)，也用过它们随附的所有可用 interfaces（例如 Mistral 新推出的“Le Chat”）。除了 Gemini 的部分体验之外，[ChatGPT](https://technically.dev/universe/chatgpt) 提供的 experience 遥遥领先。为什么？

我们来看看 ChatGPT interface。这是我一直用于 testing 的一个常见 prompt，要求 model 将 external link 的 contents summarize 成一个 tweet thread。顺便说一句，无论使用哪个主要 LLM，这个 prompt 得到的 responses 几乎完全相同。

![chatgpt microservices thread](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/78af9b0fcce569de31d5215127eaea3fb4553d2c-1941x1073.png>)

这个 interface 的哪些部分属于 underlying model——这里是 GPT-4——哪些部分则是 OpenAI 在 underlying model _之上_ build 的 **experience**？

![chatgpt microservices thread](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/78af9b0fcce569de31d5215127eaea3fb4553d2c-1941x1073.png>)

去掉所有 formatting 后的 text response，就是 model 所 generated 的内容。但以下这些：

-   model 从 web page 中 access 并 [scrape](https://technically.dev/universe/scrape) content 的 Ability
-   prompt 的 Context，包括将 system 设为 helpful assistant
-   对 response 进行 Formatting，例如将 numbers 改成 gray
-   用于 typing prompt 的 [UI](https://technically.dev/universe/ui)
-   用于向 prompt attaching media 的 Filepicker
-   Prompt history（提示历史）
-   Model switcher / picker（这个是 meta 的）
-   persist 和 share model responses 的 Ability
-   ……以及这里没有展示的更多内容

全都 _不是_ GPT-4，而是 OpenAI 在 GPT-4 之上 build 的 features，用于 create 一种有帮助、值得付费的 _experience_。其中有些比其他的更难 build——OpenAI 的独门秘诀显然不是那个让你 scrolls down 到 response 底部的小箭头。没有 GPT-4，ChatGPT 将一无是处——但反过来也可能如此！

对这条 [reasoning](https://technically.dev/ai-reference/reasoning) 的反驳是，这些 chat interfaces 主要面向 non-technical users，而这些 model providers 真正的 _收入来源_ 是 **developer use cases**，也就是将 LLMs build 到 user-facing applications 中。我曾与一家主要的 model compute providers 密切合作，所以对此并不陌生。但 experience 对 developers 同样重要！

OpenAI 已投入大量资源来 building seamless developer experience，而不只是提供“model 的 docs”。这是他们用于 prompting GPT models 的 playground——你可以 adjust temperature 和 penalties 等 parameters，也可以将 system prompt change 成其他任何风格。

![openai playground](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/936ee684ade06b0ba18b55905d090980ab65ebce-2048x1059.png>)

针对用你的 data 对 models 进行 [fine tuning](https://technically.dev/ai-reference/fine-tuning)，他们也提供了类似的专门 experiences：

![fine tuning ui](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/9556f4cdf52241317a379fe98a5c9d0d217ed6d0-2048x1059.png>)

此外还有 handling [API](https://technically.dev/universe/api) keys、storage，等等。

说这些不是为了夸 OpenAI 有多棒（尽管这是个合理的结论），而是说，这场 open source 与 closed source 讨论的 **framing** 没有抓住重点。

## 这种区别对 open source 有重大影响

对于 OpenAI 这样的 closed source model provider，区分什么是 model、什么是 experience，只是理论上的问题——你付费购买的是两者。它们是一体的。但这种区别**真正重要的地方在于 open source**。如果使用某个 open source 的 _experience_ 很糟糕，那么 open source performance 向 closed source performance 的 convergence，真的重要吗？

这就是为什么 Mistral 推出的“Le Chat”——他们为前述 Mistral Large model 提供的 chat interface——在我看来没有切中要害。乍看之下，它的 UI 与 ChatGPT 很相似，或者更准确地说，与 LLMs 的 standard chat interface 很相似。

但问题在于：Mistral _并没有_ scrape prompt 中所提供 link 的 capability。这是一种他们尚未 built 的 extra-model experience。但 model 没有像 ChatGPT 在 built 这项 functionality 之前那样告诉我这一点，而是 hallucinated，编造了一份关于 [microservices](https://technically.dev/universe/microservices) 的信息的 summary，这些信息来自它的 [training](https://technically.dev/universe/training) set。

![turn microservices thread](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/d422794ecbfd6a46477404aad6064266725d6cb3-2048x1057.png>)

在这个风险不高的情境下，这个错误还算无伤大雅，但它很容易造成严重得多的后果。

颇具讽刺意味的是（这取决于你怎么看），尽管 Mistral Large 的 response 是 hallucinated 出来的，它仍与 ChatGPT 的 response _相当_ 相似。这就引出了 open source 面临的重要问题：underlying models 正变得越来越接近。那么，这些公司将靠什么彼此 differentiate？

open source 讨论过于执着于与 OpenAI models 达到 performance parity。这只是整个问题的一小部分。对于希望用这些 open source models 来 build applications 的 developers，尤其是在 pro-sumer chat use case 中，users 需要考虑 model providers 提供的 holistic experience。将 LLMs Integrating 到你的 app 中，几乎不可能是你在 marketing sites 上看到的那种“drop in” experience——我担心的是，“open source 正在 approaching parity with OpenAI！”这一说法，实际上并没有在有实际意义的层面上成立。

在 AI 领域工作的人，可以参考 developer tools 中此前出现过的类似现象，从中获得启发：

-   **production relational databases** 的 Underlying performance 正在变得 commoditized，而 vendors 则对 developer experience [投入了更多关注](https://planetscale.com/blog/nonesql-all-the-devex)
-   Linus Torvalds created 了 [Linux](https://technically.dev/universe/linux) [Kernel](https://technically.dev/universe/kernel)，但直到 Google（好吧，其实并不是 Google）出手，才将它变成 **Android**，并让它 run 在十亿台 devices 上
-   ??

顺便说一句，我非常喜欢 LMSYS 的 [Chatbot Arena](https://lmsys.org/blog/2023-05-03-arena/)。它尝试 evaluate LLMs，不是依赖那些与 real world performance 关系存疑的 system [benchmarks](https://technically.dev/universe/benchmark)，而是向真实 users 征集他们对 prompt responses 的真实 feedback。[original paper](https://arxiv.org/abs/2306.05685) 则 evaluates 了实际使用 LLMs 来 evaluate LLMs 的做法，值得一读。![lmsys chatbot leaderboard](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/e9b1d686313b82b1f2e67988/media/ebdfc5ac710526ec832d434f7c4a934e89e6e384-2048x1097.png>)