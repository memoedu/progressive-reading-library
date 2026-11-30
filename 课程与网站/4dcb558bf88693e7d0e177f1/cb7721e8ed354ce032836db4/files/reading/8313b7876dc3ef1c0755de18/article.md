# 深入探讨 MCP 及其 associated servers

FastMCP 如何让 ship 一个 MCP server 变得轻松。

> _“所有人都只想议论我”_

> – Eminem，大概是在说 MCP servers

自从几个月前我们[介绍了 MCP 的 basics](https://technically.dev/posts/what-is-mcp)以来，感觉事情只变得_更加_混乱了。Adoption 一直在稳步增长，似乎每周都有越来越多的公司 release MCP [servers](https://technically.dev/universe/server)，而且（或许最重要的是）OpenAI 和 Google 都宣布将 support 这个 standard。我愈发强烈地觉得，是时候深入探讨 AI 世界的这个小角落了。那就开始吧。

_感谢 [Prefect Technologies](https://prefect.io/) 赞助本文_。

## 回顾：MCP 是什么，以及你为什么应该关心它

MCP solves 一个简单的问题：它让 AI models 能够以 standardized 的方式与 external systems 和 tools 进行 communicate。我第一篇文章的 TL;DR 是：

> _Model Context Protocol 帮助 Claude 这样的 models 以 standardized 的方式与 external systems 进行 talk 和 work。_

-   > _如今，AI models 要从你每天使用的 tools 中 **accessing external data**，仍然十分吃力_

-   > _Model Context Protocol 是一种 standardized 的方式，让 AI models 能够 **talk to external systems**，例如 databases、Google Maps 等_

-   > _通过 MCP，models 可以从这些 systems 中 **pull data**，甚至在其中 **take action**（例如 sending an email）_

-   > _Providers 需要 build **MCP servers**，让 models 能够与它们的 systems 进行 integrate_

除了新的 OpenAI 和 Google models 开始 coming online 之外，整体而言，自 MCP released 以来，这里面的“[client](https://technically.dev/universe/client)”部分——也就是能够 hook into MCP 的 models——并没有什么变化。最活跃的是 **server side**：各种规模的公司都在 building 和 releasing [它们自己的 MCP servers](https://mcpmarket.com/server)。它们这样做，是因为希望更多使用 AI models 的人能够通过这些 AI models 使用它们的 tools。

事实上，MCP 最初就是这样诞生的。它并不是什么公司级宏大战略的一部分。[MCP 的 creators](https://www.latent.space/p/mcp)——David Parra 和 Justin Spahr-Summers（两人没有亲属关系）——当时是 Anthropic 的 engineers，负责 internal developer tooling，他们开始围绕一个想法展开讨论，希望让 Claude 对自己的团队更有用。每个人都从 Claude 中获得了大量价值，但它有点像个 closed system；它无法与他们的任何其他 tools 进行“talk”。

如今，developers 使用的许多 tools 都会与其 ecosystem 的其他部分进行 integrate deeply。想想 IDE（integrated development environment）就知道了，developers 在那里 write 自己的 code。最受欢迎的一个——Microsoft 的 VSCode——拥有极其丰富的 plugin ecosystem。你基本上可以把它与_任何东西_进行 integrate，从你的 stack 中的任何其他 tools 里 pulling in data，并在其中 triggering action。

但 Claude 并非如此。如果你想把 data 放进去，就必须将它 include 在你的 prompt 中。而且，它当然也不能直接在 GitHub 或 Linear 这样的另一个 tool 中_做些什么_。于是，他们想出了这个点子：为 models 提供一种 **standard** 的方式，让它们能够与 external tools 进行 communicate。最终成为 MCP 的东西，是 Anthropic 内部一个类似“业余项目”的 internal developer tool，而不是什么领导团队的战略妙招。

这段小小的历史极其重要，因为它恰好解释了为什么 MCP standard 最终如此难以用于 build，也解释了为什么直到今天，Anthropic 仍然只有一个小小的 4-5 人团队在 supporting 它；尽管它已经如此流行、如此重要。它从来就没打算成为一个 universal、widely adopted 的 standard。它只是个周末项目！

## 为什么如今 build 一个 MCP server 如此困难

单看每周 releasing 和 improving 自己的 MCP servers 的公司数量，你会以为这件事轻而易举。但你想错了！

如今，Building 一个 MCP server 非常困难，因为 specification 是 highly complex 的，而且 reinvents 了许多大多数 engineers 以为早已确立的东西。它刚问世时，许多东西仍是 experimental 和 unresolved 的；仅举一例，在 release 时，你无法在 [cloud](https://technically.dev/universe/cloud) 中 use 一个 MCP server。你必须将它 download 到自己的 local machine，并在那里 run 它（这带来了极大的 security risk）。

MCP 难以使用的最重要原因，是它被 designed 得非常 **low level**，这通常是 software engineering 中的一个重要理念。它基本上意味着，你必须做很多事——也许多得过头——才能让一个 basic server 达到 up and running 的状态。

为了更好地理解 software 是 low level 意味着什么，我翻遍了自己丰富的比喻库，想出了几个点子。希望你会喜欢。

-   如果你做的菜需要他妈的一大[公吨](https://technically.dev/universe/metric)大蒜，你可能会选择去商店买已经剥好的蒜瓣。你_可以_自己剥，但那会很烦。
-   如今，大多数 cars 都配有 automatic transmissions。你\[1\] 假设你出生于 1990 年之前。_可以_自己 shift，但那会很烦。
-   我很喜欢我的 [Unimatic U-4](https://www.unimaticwatches.com/u4-bty/?srsltid=AfmBOopeVJm5EblI4YLD3TdWOLABubrppkOQEklNT-noCLWOnk2ztJOt)。造出它的那些疯狂意大利人_可以_制造\[2\] 这里的比喻还可以再深入一层。他们并不是 watchmakers，以他们目前的 expertise，大概无法 build 一个 custom movement（很少有人能做到）。因此，他们必须先学会如何去做，而这需要很多年，也会让人十分头疼。我相信，有许多公司没有 release MCP servers，是因为所需的 expertise 过于 specialized，而且要求太高。他们自己的 automatic movement，但那会很烦。所以，他们改为采购了一个 Seiko NH35A。

![Unimatic Watch – BAIT - Launch](<media/4d300dd93949a929e55a344d796814273ef29696-533x533.jpg>)

MCP protocol 的情况基本上就是这样。我说它是 _low level_，意思是它是 barebones 的。它不会替你完成任何工作。你需要完全从零开始 build 自己的 server，从 coding 每一小段 logic，到对你从 model 得到的每一份 data 进行 manually parsing。而最要命的是，大部分工作在不同公司之间都是 identical 的；你完全没有充分的_理由_非得从零开始做。

我提过，某个东西是 low level 还是 high level，是 software 中的一个普遍 concept，而这个理念适用的另一个领域是 **building web servers**。如今，几乎所有人都会使用 web [framework](https://technically.dev/universe/framework)——例如 [NextJS](https://nextjs.org/)、[Django](https://www.djangoproject.com/) 或 [Rails](https://rubyonrails.org/)——来 build 你在 web 上访问的 apps。framework 会替你处理所有这些 low level 的事情，比如 handling [API](https://technically.dev/universe/api) requests、creating 不同的 pages，诸如此类。这样，developers 就可以专注于 writing 专属于自己 app 的 code，而不是那些对所有人来说大同小异的常规工作。

![Steps of how a browser loads a webpage](<media/caf193054126becaf880197d553b6c3807edfca2-1600x1000.jpg>)

*输入网址后发生的这些事，有了 Web 框架，工程师就不用逐一处理。*

然而，用 MCP 时，你却必须自己完成所有这些事……尽管并没有什么特别充分的理由。

我确实应该指出，采用 low level 并不是一个_错误_的 design decision。许多最关键、最受喜爱的 developer frameworks 都极其 low level。这完全取决于 context，以及这个 tool 所适用的 workflow。有时，对于某些 tasks，你_需要_它们是 low level 的，这样才能 customize 它们。但对 MCP 而言，这主要只是让人陷入 writing server code 的泥潭，而不是去做那些对 model 及其 app 真正重要的事情。

\[我在 [Knock](https://knock.app/) 的朋友所在的公司，是最早 release MCP server 的公司之一。他们遇到了其中几个问题：\]

## FastMCP 的故事

Jeremiah Lowin（engineer、[Prefect](https://www.prefect.io/) 的 CEO，大家亲切地称他为“J-lo”）基本上在 MCP 刚推出时就试用了它，那天是星期四。他很快发现，尽管自己非常期待使用它，却因为 spec 太过 arcane 和 low level 而举步维艰；他花了几个小时，仍然几乎摸不着头绪。

于是，一部分是为了让自己弄明白 low level server components 如何 worked，加上隐约预感到未来人们可能会想要这样的东西，他利用周末 built 了 **FastMCP** 的第一个 version。想法很简单：它会_替你_完成所有 low level 工作。FastMCP\[3\] 这个名字是在向 FastAPI 致敬，后者过去和现在所做的事情与 FastMCP 完全相同，只不过是用于 building 你自己的 APIs。会包办 MCP 没有处理的所有常规 boilerplate 工作——这样你就能专注于 writing 对你的 MCP server 真正重要的 business logic。

总之，Jeremiah 在 building FastMCP 上花了太多时间，以至于没空 build 一个真正的 MCP server，于是搁置了这个项目，回归了自己的生活。不过，两周后，他接到了 built MCP 的 Anthropic engineers 打来的电话。他们发现了 FastMCP，立刻就喜欢上了它，并想弄清楚如何将它 integrate 到 OG MCP 中，让它成为 stack 的 default 部分（！）。如今，它已是 Anthropic 的 MCP SDK 的官方组成部分（可以在[这里](https://modelcontextprotocol.io/quickstart/server)看看他们的 quickstart）。

![Code snippet showing FastMCP server setup in Python](<media/68a690fa53d28d815280d5905dc66b4f2a7778d1-1600x1056.png>)

此后，Anthropic 投入了大量时间 maintaining lower level SDK（OG MCP），这为 complementary、higher-level tooling 创造了更多机会。因此，Jeremiah 决定 release [FastMCP 2.0](https://gofastmcp.com/getting-started/welcome)，这个 version 经过显著改进，依据是与 building MCP servers 的人进行的数十次交流，以及他们的需求。它已经拥有 [17K GitHub](https://github.com/jlowin/fastmcp) stars，还有一个活跃的 engineers community 在 maintaining 和 building 它。

## FastMCP 101 入门

那么，FastMCP 究竟是什么样的？你不必 write 所有这些 low level server 内容，只需 write 你希望 models 能够 call 的 functions，再用 FastMCP language 来“decorate”它们。假设你是 Gmail，正在 building 一个 MCP server。你希望 user 能通过 model 来 **search**；他们给出类似“给我看看去年所有的 emails”的 prompt，然后得到的，嗯，就是他们去年所有的 emails。

你的 [backend](https://technically.dev/universe/backend) 上已经有一个 API，会根据 keyword、dates、times 等来 searches emails。你想将它 connect 到一个 model，并确保当 user 用“帮我 search”之类的话 prompts 这个 model 时，model 知道应该专门使用这个 API（而不是，比如说，你用于 deleting 一个 email 的 API。Models 很笨）。你的 function 可能大致如下：

```
def searchEmail(date_range):
  
```

```
    emails = search(date_range)
  
```

```
    return emails
```

有了 FastMCP，你只需用这个小小的 `@mcp.tool` 将它 wrap 起来：

```
@mcp.tool
```

```
def searchEmail(date_range):
  
```

```
    emails = search(date_range)
  
```

```
    return emails
```

然后，你还可以选择告诉 model 何时使用它：

```
mcp_with_instructions = FastMCP(
    
```

```
    name="GmailAssistant",
    
```

```
    instructions="""
        
```

```
        This server provides the ability to interact with email.
        
```

```
        Call searchEmail() to search through emails.
    
```

```
    """,
```

```

)
```

不需要 boilerplate。

这是能给出的最 simple 的 example。确实，许多 MCP servers 都非常 simple；它们只是一个 wrapper，将一家公司的 APIs exposes 给一些 models。不过，未来这些东西会变得更加 interactive 和 complex，而且是朝好的方向发展。使用 FastMCP，你还能做很多事情：

-   从一个 prompt 中[Extract structured data](https://gofastmcp.com/servers/tools#decorator-arguments)，再将它 pass 到你的 internal APIs 中
-   [Add logging](https://gofastmcp.com/servers/logging) 和 observability，让你知道到底发生了什么
-   [Handle](https://gofastmcp.com/servers/auth/authentication) [authentication](https://technically.dev/universe/authentication)，这样你就不必 build 自己的了

这里更长远的愿景，是让你与 [LLM](https://technically.dev/universe/llm) 的 conversation 变成 interactive 的，而不只是单方面地要求“从这个 server 给我取来 data”。

开始使用 FastMCP 最快的方式（抱歉），也就是 build 一个 MCP server 最快的方式，是使用刚刚 released 的 [FastMCP Cloud](https://fastmcp.cloud/)，它由 Prefect 的团队 built 并 maintained。它会替你处理 MCP server 的全部 [infrastructure](https://technically.dev/universe/infrastructure)，以及 authentication、[scaling](https://technically.dev/universe/scaling)、[analytics](https://technically.dev/universe/analytics) 等其他实用功能。你只需 write 自己的 business logic，其余的交给他们。你可以[在这里免费开始使用](https://fastmcp.cloud/pricing)。