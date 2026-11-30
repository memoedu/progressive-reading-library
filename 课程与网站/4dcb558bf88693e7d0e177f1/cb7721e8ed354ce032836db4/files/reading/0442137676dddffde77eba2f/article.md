# 如果你任由 AI 这样做，它就会 replace 你，接手你的 job

看看明智地 using AI 与亲手给自己写解雇通知之间的那条细线。

和你一样，我也极其厌倦那些反复出现的、关于“AI replacing workforce”的头条；写这些文章的人几乎全都既对 AI 一无所知，又从未成为上述 workforce 的一员。真讽刺。

首先，我想说，我 _并不_ 认为 AI 会让大批人失业。但要让这一点成立，我们就必须保持明智、adaptive，并 embrace 这些新 tools，让我们所有人都更 productive、更 creative。问题在于，有太多懒人完全不加小心地 using AI，oversight 少得可怜，实际上等于在亲手给自己写解雇通知。

**如果你不加小心地把自己 job 的核心与灵魂 offload 给 AI，那么当有人认定 AI 可以代替你 do 它时，你就不该感到惊讶。**

如果你是一名 software engineer，如今由 Cursor writes 你所有的 code，而你几乎不提供 oversight 或 creative input，这很糟糕。如果你是一名 marketer，用 vanilla Claude prompts 来 generating 整篇 blog posts 和 page sites，这很糟糕。如果你是一名 SDR，让 [ChatGPT](https://technically.dev/universe/chatgpt) write 你所有的 outbound emails，完全不做 customization，这很糟糕。

迟早，你的老板会意识到，是 AI 在 doing 你的 job，而不是你。

## junior talent 与 financial modeling 中的 brain drain

我在比较 junior 的人身上最常看到这种 pattern。他们正处于 careers 中 experience 很少的阶段，也许更重要的是，taste 也很少。在这里，overusing AI 的 risk 非常大，因为如果不亲自走过这些过程，不 developing 那种通过实践获得的、对自己工作 mechanics 的 intuition，你就永远不会 develop 那种 taste。在我看来，到了最高 levels，你获得报酬恰恰就是因为这一点。

我曾和朋友 CJ 聊过这种现象如何在 finance 中体现；他来自很棒的 [Mostly Metrics newsletter](https://www.mostlymetrics.com/)。startups 的 finance teams 所做的很多事情都是 build financial models，正如读者中的任何 investment bankers 都能告诉你的那样，这其中有大量 manual、repetitive work；理论上很适合让 AI 提供一些帮助。没错，_一些_ 帮助。但 CJ 告诉我，他看到比较 junior 的 talent 正在把 _整个 financial model building process_ offloading 给 AI，不再从零开始 building 其中的任何部分。

_（我承认，这里使用“model”这个词有点令人困惑。）_

这可不好。要深入了解某件事如何 works，并对它 develop intuition，你就 _必须亲自做这项工作_。在这里，就是从零开始 build model，逐渐理解哪些是 sensitive variables，而且也许最重要的是，能够向别人 explain 它。

> _“也许我就像一个对着风车大喊大叫的老头，仅仅因为我曾在一线花了至少 10 年，从零开始做这些事。但他们正在跳过第一、第二、第三步，直接跳到第四步。”_

对一个 AI model 进行 Prompting，让它为你 build 整个 forecast，当然能让你很快得到答案。但它不是你 build 的，所以你不 understand 它。当 model 中内置的 assumptions change 时，会发生什么？

这一点在 _非常多不同的 disciplines_ 中都成立。想想 vibe coding 的爆发吧。在 [Replit](https://replit.com/) 中，一个 prompt 就能给你一个 working app，这确实很了不起。但如果你完全不 understand [app 中发生了什么](https://technically.dev/posts/vibe-coders-guide-to-software-engineering)，也不尝试 refine 和 improve 它……你到底 created 了什么？又有什么能阻止别人比你做得更好？

_反正就是 Icarus 飞得离那些 overheating GPUs 太近之类的故事。_

## 用 AI 来 augment 你的工作，而不是 replace 它：facked vs. cracked framework

说到 using AI，最好的 work products 是那些 **把你独有的 insight 和 creativity 与 models 的 automation 火力 combine 起来** 的成果。如果你正在 creating 的 work product 没有以某种方式真正体现你自己，或者无法清楚看出是你亲手做出来的，那么你就是向 AI 让出了太多，而这对你的长期 career prospects 并不是好兆头。

根据我与那些尝试在工作中 use AI 的 teams 的交流，再加上我自己的一些经验，下面是几个 facked vs. cracked 的 AI uses 的 examples。换句话说，就是找到那个恰到好处的位置：AI 在帮助你，却没有替你 doing 整份 job。

### **Finance（财务）**

-   **Facked**：对 AI model 进行 prompt，让它为你 build 整个 financial model。
-   **Cracked**：亲自 build financial model 的骨架，用 AI 来 automate repetitive spreadsheets copying and pasting，和/或 test 新的 scenarios。

### **Marketing（营销）**

好的 marketers 正在 using AI，帮助自己更快地 generate 更好的 content，而不是把 content creation 全部 offload 出去……毕竟，谁他妈想读那种东西。

-   **Facked**：使用 vanilla prompts 来 generate 一整篇已经完成、满是 slop 的 blog post。
-   **Cracked**：将 style guide add 到 context 中，用 AI 来 generate 一个起始 template，再从那里开始 write 和 edit。

### **Software engineering（软件工程）**

在你说“好吧，但这是个 straw man”之前，我先说：不是。人们确实就在这样做。

-   **Facked**：在没有 supervision 的情况下，把大型 features 和你 codebase 的部分 offload 给 AI。
-   **Cracked**：采用 tabbed auto-complete、带有明确 guardrails 的 heavily customized agents，以及 testing 和 code review。

### **Sales（销售，嗯，这一点还有争议）**

SDRs 也许是这里最应该受到指责的一群人。如果说有什么事情特别适合用 ChatGPT 来做，那就是 hyper-personalization at scale……然而，又有谁在这样做呢。

-   **Facked**：使用 vanilla prompts 来 generate 最低限度的 personalization，比如“我注意到，你刚刚在 Meta 度过了令人印象深刻的 3 年。”
-   **Cracked**：用 models 对 prospects 做 standardized deep research，将 data store 在 Clay 中，再用第二个 highly customized prompt，根据 research 来 personalize。

去 Use models，别让它们利用你！

一个很好的起点是 [**从小处开始**](https://technically.dev/posts/start-small-with-ai)：挑选一个 recurring、manual process 来 automate，而不是试图一口气处理整个 function 或 workflow。当你给 AI models 提供 narrow scope、清楚的 context，以及 tight feedback loop 时，它们会 work 得更好。找一件你每周都要做的具体烦心事，比如 summarizing meeting notes 或 categorizing customer feedback，然后尝试 automate 它。