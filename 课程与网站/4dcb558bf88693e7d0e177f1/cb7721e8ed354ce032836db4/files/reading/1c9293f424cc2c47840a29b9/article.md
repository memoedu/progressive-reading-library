# Vercel 的更新文章：AI cloud

Vercel 如何从 deploying apps 走向重新定义我们 build 它们的方式。

几年前，我在 Technically 写过一篇文章，介绍我最喜欢的 software products 之一 Vercel。当时他们只专注于一件事，而且做得非常出色：让 engineers 能够轻松地 [deploy](https://technically.dev/universe/deploy) 自己的 **frontends**，也就是 applications 中的 user-facing parts。事实上，那个获奖的\[1\] 并没有获奖。Technically website 就 runs on Vercel。

但从那以后，很多事情都变了。世界已经被 AI 占领了（如果有未来的人正在读这篇文章，这里只是打个比方）。人们 build 自己的 apps 的方式，与短短几年前已经截然不同。为了跟上这种变化，Vercel 已经 built 了一批非常有意思的新 products，而且正在迅速获得关注。这篇文章将介绍这些 products、它们为什么有意思，以及你为什么应该关心它们。因为我就很关心！

## building AI apps 与 building app apps 有什么不同

如果你在 5 年前问一位 developer，“把 AI build 到你的 app 中”是什么意思，他可能会用奇怪的眼神看着你。在最前沿，确实有人使用我们当时称为 [Machine Learning](https://technically.dev/universe/machine-learning) 的东西，来 personalize 一些 product experiences，或提供一些 basic data-related suggestions。但总的来说，大多数人并没有把这件事放在心上。

如今，_每个人_都在思考如何把 AI build 到自己的 apps 中。Models 已经变得如此出色，如今确实能够 power 全新的 product experiences——横跨 legal、healthcare 等 verticals，你能想到的都有。事实上，我倒想请你找出一位如今_没有_在自己的 apps 中 experimenting with LLMs 的 developer。但把 AI build 到你的 app 中，到底_意味着_什么？

说白了，基本上就是使用一个 AI model，在你的 app 中做些事情：summarizing text、generating 一个 [SQL](https://technically.dev/universe/sql) [query](https://technically.dev/universe/query)，或者 processing 一个 document，等等。表面上看，这似乎很简单……只要 prompt 那个 model 就行了，对吧？先别急，老兄。developers 正遇到一些障碍：曾带我们走到_这里_的 tools，却没法带我们走到_那里_。

### 使用 AI models 时的实际安排

我们先从 models 本身说起。要有意义地把 AI building 到你的 product experience 中，并不像 pasting 一些 [API](https://technically.dev/universe/api) keys 那么简单（别信你在 X 上读到的那些话）。下面是一些你必须面对的问题：

-   你使用什么 model？OpenAI、Anthropic，还是某个由你自己 host 的 [open source](https://technically.dev/universe/open-source) 东西？如果你想使用多个呢？
-   出了问题时，你如何处理？如果一个 model 花了太长时间才 respond 呢？如果 response 不好呢？
-   你如何把 application 中的 relevant data pass 给 model，让 responses 变得 customized？
-   当你想试一个新的 model 时，如何快速、利落地 change out models？

说起来容易，做起来难。

### 运行不受信任的代码（Running untrusted code）

AI models 的巨大潜力，很大程度上在于它们能替我们 write code。你可能会 prompt 一个 model，让它替你 build 一个新 feature，而它会 generates 1,000 lines of code 来 build 它。你真会逐行读完并理解每一行吗？如果你回答“会”，为什么要撒谎？

Developers 用 **untrusted code** 这个术语来指那些他们，嗯，不 trust 的 code。这意味着这些 code 尚未经过 manually reviewed，也没有被 verified 为不存在 vulnerabilities 和 security risks。一般来说，running untrusted code 是绝对不该做的事——hackers 可以往里面 inject 大量特殊的 trap doors，来 steal passwords、break applications，甚至 shut down [servers](https://technically.dev/universe/server)。

![Meme showing repeated texts saying ‘Run untrusted code tonite 👀,’ humorously referencing unsafe coding practices.](<media/c4f81a52a4356d27d048cf5b74006f85e4a684bf-626x500.png>)

说到 AI，基本上_所有 code_ 都是 untrusted。你该如何、又在哪里 run 它，才能不让自己的 computer、servers 或 [infrastructure](https://technically.dev/universe/infrastructure) 面临风险？

### 采用 Streaming，而不是 request / response

如果你用过 [ChatGPT](https://technically.dev/universe/chatgpt) 或 Claude，可能已经注意到，models 有一种可以称为意识 **stream** 的东西。它们一点一点地 generate 自己的 responses，用餐厅的话来说，就是做好一道菜就上一道菜。这是因为 LLMs [在底层](https://technically.dev/posts/deep-dive-how-do-large-language-models-work) 基本上是在逐词 guessing。有时，较长的 responses 可能需要几分钟。

这很酷，但有一个问题：internet 的管道完全不是这样 built 的。我们所熟知的 web——以及 developers 用来 build 那些你熟悉又喜爱的 apps 的所有 frameworks——都是 built on **request / response model** 的。你向一个 API 索取一些 data，它就把那些 data 返回给你……一次性全部返回。它要么 works，要么不 works。

还有一件事——request / response model 没什么耐心。APIs 应该在几_秒_内给你 answers，而不是几分钟。许多 web frameworks，甚至像 AWS Lambda 这样的 [serverless](https://technically.dev/universe/serverless) infrastructure，都有 maximum **timeouts**——也就是它们会等待的秒数——而且不会超过一分钟。与此同时，AI models 可能需要好几分钟才能给你想要的东西……而在等待它们的时候，你仍然在为自己的 infrastructure 付费。

顺便说一句，刚才这两个问题——running untrusted code 和 long executing [API calls](https://technically.dev/universe/api-calls)——并不新鲜。在 AI 之外的场景中，它们已经困扰 developers 多年。但如今，它们已经成为 building AI apps 绕不开的一部分，因此人们又开始_重新关注_它们了。

## 是 AI cloud，而不只是 frontend cloud

所以，长话短说，我们 build apps 的方式正在改变。Vercel 最初是 build 你的 app 中 user-facing part 的最佳方式，我们几年前就写过这一点。从那以后，他们从几个角度着手应对这个“AI app building problem”。

### Vercel 的 AI SDK

[AI SDK](https://ai-sdk.dev/) 名副其实，能帮助你用 AI 来 build apps。它能解答上面所有那些问题……还不止这些。它可以帮助你：

-   使用来自 OpenAI 和 Anthropic 等不同 providers 的大量不同 models，而无需（大幅）change 你的 code
-   用几行简单的 code，完成 generating text 或 transcribing audio 等常见 model-related tasks
-   把 application 中的 structured data Add 到 model prompts 中，让 responses 更好

OpenAI 和 Anthropic 的情况是这样的：他们彼此竞争。他们的 engineering teams 不会聚在一起吃烧烤，商量好各自将如何 build 东西。所以，如果你想通过 API 使用他们的 models 来 build 你的 app，就得像诺亚一样，每样都学两套。别这么做。改用 AI SDK，你就能 write 出简单到连一个（早慧的）孩子都能读懂的 code：

`import { openai } from ‘@ai-sdk/openai’;   import { generateText } from ‘ai’;      const { text } = await generateText({   model: openai(’gpt-4o’),   prompt: ‘Invent a new holiday and describe its traditions.’,   });`

`console.log(text);`

AI SDK 还能让 build **chat interfaces** 变得容易。不管是好是坏，似乎所有人都在围绕 chat 进行 standardizing——通过与 AI models _交谈_，让它们做事。AI SDK 会处理其中许多棘手的 backend-y parts，比如 streaming data，以及 keeping track of 你的 conversation。你可以把这些 building blocks assemble 成任何你想要的 chat app，比如给你那家立志干掉 Excel 的 startup 添加一个有用的 assistant（现在正在融资）。

### Vercel 的 AI Gateway

我前面谈过，要 switch out 你的 application 正在使用的特定 AI model，可能有多困难。如果你属于那种怎么也用不够最新 models 的人——你就是团队里的 [Simon Willison](https://simonwillison.net/)——那么你想 experiment 的愿望，大概正在耗费你大量 engineering 时间。AI SDK 让 switch out models 变得容易，而 [**AI Gateway**](https://vercel.com/docs/ai-gateway) 则让这件事几乎_完全_不费力。你可以把它看作你的 app 与通常的 AI model providers 之间的一个 layer，充当某种门卫：它让你能够轻松 switch models、设定 spend limits 以免破产，并同时向_多个_ providers distribute traffic；想象一下，有些 users 得到 Anthropic model，有些则得到 OpenAI 的。

顺便说一句，v0——从想法到 app 最容易的途径，我几个月前[写过它](https://technically.dev/posts/how-to-build-apps-with-ai)——实际上就是 built on top of 这些东西的。

## 既然都做到了这一步……再做些 backend 方面的东西

Vercel 在 building AI SDK 时——也就是总体上在琢磨如何让你更容易把 AI build 到 app 中时——又 developed 了两个 features，它们的用处_不止_限于 AI。对于我之前提到的那两个恼人的问题，即 running untrusted AI-generated code 和 streaming long-running AI model responses，它们就是答案。

### Vercel Fluid Compute：用于 streaming model responses，以及其他事情

[Fluid Compute](https://vercel.com/fluid) 值得单独写一篇文章，因为它是一种很有意思的 technology——本质上是介于 serverless（你不 manage 任何 servers）与 server-like（你 manage 一些 servers）之间的 hybrid model。它给你 serverless 的所有好处——没有需要 manage 的 infrastructure——同时也带来传统 servers 在 cost 和 performance 方面的部分好处。它就是 serverless-ful-less™。

![Comparison table from Vercel showing how Fluid bridges servers and serverless with efficient auto-scaling, cold start prevention, and optimized CPU efficiency.](<media/83022bbdc550cd04752aa9f50e5e01a0f7c41b6b-1866x1618.png>)

Vercel 早在今年的 February 就 [released Fluid Compute](https://vercel.com/resources/fluid-a-new-compute-model-for-modern-workloads)，引来了一些热议和讨论。不过，就本文而言……Fluid Compute 的一大好处，是它如何帮助你 build AI apps。

### Vercel Sandboxes：用于 running untrusted code

[Sandbox](https://vercel.com/docs/vercel-sandbox) 名副其实，让你能够 run untrusted code——哪怕是世界上最邪恶的 code——而不用担心它破坏东西。它的工作方式本质上是 **intense isolation**。code 在一个完全 locked down、如同单独禁闭一般的 server（非常小的一个）中 runs，在那里，它实际上无法对附近的 programs 或 servers 造成什么 damage。

## build AI apps 的最佳去处

所以，总的来说，Vercel 在过去两年 released 了不少东西，让你更容易把 AI building 到 apps 中：

-   **AI SDK**——让你更容易 use 不同的 models，并 build chat interfaces
-   **AI Gateway**——帮助你快速 switch out + use 一组协同的 AI models
-   **Fluid Compute**——一种 server/serverless hybrid，让 infrastructure 对 AI 而言更加 efficient，+ 让你能够 handle long running AI model requests
-   **Sandboxes**——让你能够 run untrusted AI-generated code，而不 breaking 你的 app

这些东西你都可以免费使用 \[等等，等等。\]