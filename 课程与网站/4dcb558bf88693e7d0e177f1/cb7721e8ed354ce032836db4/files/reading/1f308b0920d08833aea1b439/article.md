# AI 如何 use websites？

Browserbase 如何使用 Vercel 的 v0 和 AI SDK，在 24 hrs 内（！）built 了他们广为传播的 Open Operator demo。

#### 感谢我们的赞助商

这篇文章属于一个名为「[AI，并没有那么 Complicated](https://technically.dev/knowledge-bases/working-with-ai/)」的系列，我们在其中介绍 1) AI products 是如何 built 的，以及 2) 它们能帮你完成什么。感谢 [Vercel](https://vercel.com/) 赞助这个系列。

对大多数读者来说，browsing the internet 是一件你可以在_睡梦中_完成的事。然而，对 AI models 而言，这实际上是一项 highly complex、nuanced 的 task。没错，较新的 GenAI models 越来越擅长“thinking”和 complex [reasoning](https://technically.dev/ai-reference/reasoning)；但如果没有 navigate 和 use websites 的能力，它们在为我们 automating 工作方面几乎毫无用处。那么，一个 AI model 究竟_如何_ use the internet 呢？

[**Browserbase**](https://browserbase.com/) builds 并 maintains software，帮助 AI models 做到这一点：**browse the web**。这篇文章将逐步介绍他们的 tech 如何 works，以及它为什么重要。

我还会介绍 Browserbase 如何使用完整的 Vercel stack——包括 [v0](https://v0.dev/)（我[已经写过它](https://technically.dev/posts/how-to-build-apps-with-ai)）和 [AI SDK](https://ai-sdk.dev/)（我以后也会写到它）——来 build [Open Operator](https://operator.browserbase.com/)。这是他们广为传播的 public demo，让任何人都能使用 AI 来 browse the web。

## 我们如何走到今天：更好的 models 与 browsing the web

如果把时光机拨回几年前，来自 OpenAI 和 Anthropic 等 providers 的 [LLMs](https://technically.dev/universe/llm) 非常擅长一件特定的事：predicting 下一个 word 或 sentence（token）。因此，人们最常用它们来做 summarizing text、帮你写完段落（或俳句），以及其他需要 text generation 的事情。

快进到今天，主要得益于 [post](https://technically.dev/universe/post-training) [training](https://technically.dev/universe/training) 的进展，这些 models 已经发展出 sophisticated、有时甚至令人毛骨悚然的 capabilities，远远超出了 word predictions。它们能够“think”（虽然不是 biological 意义上的），也能做相当 complex 的事情，比如 deep research、generating 整个 codebases，以及为你 completing 完整的 workflows。也许最重要的是，_它们能够_ _use tools_。

而恰恰是这些 tools 开始成为问题所在，更准确地说，是如何让 AI models 和 tools 好好配合。对于 web search 之类的事情，情况比较简单，如今大多数主要的 AI model providers 都已 support 它：**search 是一种 [API](https://technically.dev/universe/api)**。你向它 send 一个 request，就会得到一个 deterministic response，即使这个 response 并不好。

#### 🤔 尚未解释的 term

Deterministic 只是指其中没有 randomness。你向 API 发起一个 request，就会得到一个 response。这些 responses 不会全都一样，但它们都会是 text。Non-deterministic 则意味着，API 有时 returns text，有时 returns numbers，有时却给你送回一个生日蛋糕。

但 browsing the web 却出乎意料地难！

1.  **Web browsing 是 non-deterministic**。Websites 没有 API，而且它们全都截然不同。
2.  **Websites 会随时间 change**。有时每天都变。有时每秒都变。
3.  **外面有数十亿个 websites**。没错，数十亿个！

因此，要让一个 AI model 像人一样_真正_ understand 并 use 一个 website，它需要更深层次的 understanding，而我们目前对此其实才刚刚触及表面。

接着还有实际运作上的问题：你究竟如何 _run_ 一个能供 AI model 使用的 browser？

别忘了，当你使用 Claude 这样的 model 时，那些……_就是_ Claude 本身的 code，正在某处的 [server](https://technically.dev/universe/server) 上 running。因此，要让这个 model 使用 browser，browser 也需要位于 server 上。但你不能直接把一个普通的 browser 放到 server 上：

-   细心的读者大概已经注意到，你 laptop 上的 browser 大概要 uses 1,000GB 的 memory，对 server 来说，这就_实在太——_ resource intensive 了。
-   我们需要 security measures：有什么能阻止 model downloading 一个 virus，或 clicking 那些做得很烂的 Viagra popups 呢？

简而言之，这就是 Browserbase 所做的事。他们为 AI models develop 一种 browser，它是 fast、secure 的，而且能帮助 models 真正替你完成工作。

## Browserbase 与 AI-first browser

如今，使用 Browserbase 的大多是 building AI products 的公司，它们的 product 有一部分需要从 internet reading 或 writing data。

一个很好的例子是 [Benny](https://www.bennyapp.com/)，这家 startup 帮助人们 process food stamp reimbursements。（真让人“意外”啊。）为了获得这些 reimbursements，你需要完成一套 complicated 而漫长的 form process，但使用 Benny 时，你只要 upload 你的 receipts，剩下的就由他们处理。在幕后，他们使用 AI models 和 Browserbase，为你 intelligently handle 那些 forms。

### 老牌的 web manipulation frameworks

如果有 QA engineers 正在读这篇文章，你们大概会想：“那 Selenium 呢？”已经有不少现成的（或许可以说是老派的）frameworks，developers 用它们来 automate browser 中的工作：想想 web scraping 和 product testing。

-   Puppeteer
-   Playwright
-   Selenium

但这些是为 browser _testing_ 而 designed 的。它们让你选择一个 _specific website_，然后执行这样的 automations：

-   向下 Scroll 这么多，然后 click 这个确切的 link
-   Click 这个确切的 button
-   将这份确切的 information 进行 Input，放入一个 form 的这个 field 中

当对象是_你的_ site，或者一个你很熟悉的 specific site 时，这些东西非常好用（比如你们这些 LinkedIn scrapers）。这些 tools 无法充当 AI models 的 base layer，因为它们需要有能力 browse _每一个 site_，并在其中每一个 site 上做_任何事_。不过，有时 AI models 会 _use_ 这些 tools，为特定的 sites generate [scripts](https://technically.dev/universe/script)。

## 如何 build 你自己的 Browserbase（或者说，他们是如何 built 它的）

设想你坐在发明者的位置上。你想 design 一个为 AI models 而非人类 built 的 browser。而且，它需要是你已经在用的 browsers 的一个小得多、小得多、小得多，并且经过 pared down 的 version。你会怎么做？

显然，应该重点关注的是 **GUI**，也就是 graphical user interface。Tabs、extensions、bookmarks、back buttons、reload buttons（其实就是任何 buttons）……这些全都是 GUI。而 AI models 不需要这些东西。它们也不需要 history、password managers、incognito mode、zooming in……任何与 graphics 相关的东西都不需要。

这就是所谓的 [**headless browser**](https://www.browserbase.com/blog/what-is-a-headless-browser)：它没有 [frontend](https://technically.dev/universe/frontend)。你 control 它的方式，是通过我们前面提到的那些 browser automation [frameworks](https://technically.dev/universe/framework) 中的一种，比如 Playwright 或 Selenium。你仍然可以 control the mouse、take screenshots 等等——但你是用 _code_ 来做这些，而不是由一个人来 moving a mouse。他们还把其中很大一部分以 [Stagehand](https://stageh.link/technically) 的形式 open sourced 了。

### OpenOperator（开放操作器）

今年 1 月，[OpenAI 推出了 Operator](https://openai.com/index/introducing-operator/)：让 ChatGPT 能够使用 proprietary browser 在 internet 上做事。但它是 proprietary 的，所以只适用于 OpenAI models。在那次 release 后的 24 小时内，Browserbase 就 built 了他们自己的 open version，名为 [Open Operator](https://browserbase.run/oo)。任何人都可以用它通过 AI 来 browse the web。就像这样：

而在幕后，它是 GitHub 上的一个 template，你可以用它搭配任何你想用的 AI models 来 build 自己的 version（不只是 ChatGPT）。

![browserbase's open operator](<media/ef60666109d1cff54b6d9dd98fcecde09195a1a9-1604x1154.png>)

OpenOperator 的 built 和 powered 靠的不是别人，正是 Vercel——我最喜欢的公司，也是这个系列的赞助商。从最初的 designs，到目前正在 running 并且已经 [deployed](https://technically.dev/universe/deploy) 的 app，它的 full stack 都在 Vercel 上。

![open operator in action](<media/77f4f5eb0ae3c537255be8b1bb475a84f98f6ab8-2048x1282.png>)

### 使用 v0 来 design OpenOperator 的第一个 version

OpenAI released Operator 后，Browserbase 团队想迅速拿出_点什么_来跟进。但他们是做 [backend](https://technically.dev/universe/backend) 的，design 和 frontend 并不算他们的专长。因此，他们用 v0 来 generate 一个初步的 version，展示 OpenOperator 的 [UI](https://technically.dev/universe/ui) 可能是什么样子。他们拿着 v0 的 output，再 combined with Vercel AI SDK，就在 OpenAI 宣布后的 24 小时内 release 了 OpenOperator（还不错）。

![open operator's initial design with v0](<media/6b8c33038303cbdda9ce0f48da4a643b27dd5928-2048x1281.png>)

### 使用 AI SDK，让 models 之间的 switching 变得轻松

Models（看起来）每天都在变得更好，所以每一家 building AI apps 的公司，都需要能够不断 switch 并 update 到 state of the art。

Vercel 的 [AI SDK](https://sdk.vercel.ai/docs/introduction) 帮助 developers 快速、轻松地 build AI apps：如果你听说过 LangChain 这样的 frameworks，它们就属于同一个电影宇宙。Browserbase 用 AI SDK 来 build OpenOperator，而不需要为了使用最新的 models 就不断 update 他们的 code。所以，如果你正在用 Browserbase 来 build 你的 app，你就可以选择任何你想用的 model（然后经常更换它）。

![switching models with the AI SDK](<media/e2bac1fa714b27a4f20f6b333c3483efb14c091c-2048x1260.png>)

除了 v0 和 AI SDK，Open Operator 也完全在 Vercel 上 running。在 v0 中 generated 的 code，正在 Vercel 的 [cloud](https://technically.dev/universe/cloud) 中、一个 Next.js app 里 running。它并不在 [database](https://technically.dev/universe/database) 中 holding state，而是使用 [Vercel Functions](https://vercel.com/docs/functions) 告诉 model 当前的 step 是什么（例如 scrolling down），并询问接下来该做什么。它还使用 [Vercel Firewall](https://vercel.com/docs/vercel-firewall)，确保只有 authorized 的人才能 access the code。

> _“我感觉自己现在就像一块 Vercel 广告牌”_– Paul Klein IV

我把 Paul（CEO）哄来跟我聊了一个小时，据他说，到目前为止，Open Operator 收获的反响好得出乎意料。他们已经获得了 [1.5K GitHub stars](https://github.com/browserbase/open-operator)，人们也在 YouTube 上谈论它……对于一个背后完全没有 marketing 的东西来说，还不错。还有件趣事：这里面有很大一部分，是他在前往蜜月目的地的飞机上 built 的。各位，这就是敬业。