# session replay 如何 work？

product analytics 的 qualitative 一面背后的奥妙。

读者中的 software PMs、designers 和 engineers，你们很可能已经熟悉 **session replay**。它的作用大致如其名称所示：让你能够 replay 你的 product 中的一次 user session。

![checkout form](<media/d374199f2a08703f9221daadfe64c6182f4d933d-2048x1152.png>)

当你尝试 improve 自己的 software product 时，Session replay 非常有价值。它能让你（几乎）确切地看到一个 user 做了什么：他们走过什么 path 或 journey、与哪些 UI elements 进行了 interacted，以及可能遇到了哪些 bugs 或 issues。它让你在 quantitative 的世界中获得 granular、qualitative 的观察。我工作过的几乎每家公司都曾以某种形式使用它。

[在 YouTube 观看视频](https://www.youtube.com/watch?v=92P8Yvn4jOg)

session replay 真正强大的时候，是你将它与 [product analytics](https://technically.dev/posts/how-do-product-analytics-work) tool 中获得的 quantitative data _combine_ 起来的时候。这样，你就能看到 users 正在经历的 aggregate journeys，_还_能 drill in，对任何一次特定 session 进行 qualitative 观察。

![purchase funnel chart](<media/1d284d3a4059875a955e4d42c84fbc79b2067c70-2048x2048.png>)

但这究竟如何 work？单凭肉眼看，它可能像是 user 的 session 确实被 screen grabber _recorded_ 了——这种方法会引发 privacy 和 ethical concerns 方面的警觉。所幸实际并非如此；它其实要酷得多。

## 从概念上理解 session replay 如何 works

session replay 并不是在 session 期间直接 recording 你的 screen，而是通过 reconstructing 那些 represents 你正在使用的 app 的 **code** 所发生的 changes 来 works。让我解释一下。

### 关于 DOM

当你在 browser 中使用一个 app——比如 Google Drive——时，你实际看到的[是一堆 code](https://technically.dev/posts/whats-a-web-app)。这是一个 Drive home page：

![google drive folders](<media/798c9bebbc860c3d609306852be89075eec0b0b8-1456x744.png>)

它在幕后由 3 类 code 构成：

-   **HTML**：page 上 elements 的 text 和 structure（一个 header、一个 paragraph、一个 table）
-   **CSS**：你的 [HTML](https://technically.dev/universe/html) 中 words 和 structures 的 styling
-   **JS**（[JavaScript](https://technically.dev/universe/javascript)）：你的 HTML 的 interactivity

developers 通常将所有这些东西合起来称为 **DOM**，或 [Document Object Model](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)。DOM 是构成一个 web page 的全部 data。

每当你与一个 web page 进行 interact——通过 clicking 一个 element、dragging 进一个 file upload，或四处 scrolling——你所做的就是_对 DOM 进行 making changes_。如果你……

-   **对一个 Drive file 进行 Click** → 将你带到一个新的 page，其中有新的 HTML/[CSS](https://technically.dev/universe/css)/JS
-   **向下 Scroll** → updates DOM 中关于你所处 vertically 位置的 record
-   **对一个 file 进行 Upload** → 弹出一个新的“file upload” modal，其中有新的 HTML elements

其实，我们看事情的方式是倒过来的。我们在 web page 上看到的，是 developer 为 create 它而写下的 code 的一个经过精美 [rendered](https://technically.dev/universe/render)、styled 的 version。但真正发生 changing 并与你 interacting 的，是_那个 code_——screen 只是内部所发生之事的一幅画。

### 汽车引擎的类比

我找到的最有助于理解这一点的类比，是把它想成一辆汽车。当你踩下油门，汽车就会加速。但并不是踏板让汽车加速。它向引擎提供了更多燃油（或电力），引擎因此产生更多动力，而_这_才让你的汽车加速。

![user input mechanical](<media/1ca9f4b2bd778b85bb5555d86a3ae14329c75945-2048x982.jpg>)

假如你现在回顾一次公路旅行，想弄清什么时候堵车、什么时候不堵车，当然可以只看汽车的速度，以及它什么时候低、什么时候高。但你_也_可以看引擎获得了多少燃油，这就是汽车速度_背后_的机械过程。而 session replay 就是这样 works 的。

![digital process](<media/7a59b701ef17bdd6c8ad7127ffa5aabeaeabeb4d-2048x973.jpg>)

### 对 view 进行 Reconstructing

知道 DOM 发生了哪些 changes，只是其中一部分。要 build session replay，你需要知道那些 changes——以及 DOM 本身——在最初进行这些 changes 的 user 看来，实际_是什么样子_。否则，你得到的就只是一条由难以理解的 code changes 组成的 timeline，对任何人都没有用，更不用说 non-engineer 了。

实现这一点的方式，是将 CSS——也就是 styles 一个 web page 的 code——重新 re-applying 到 HTML 上，以 rebuild 一个时间胶囊，保存 app 在那个特定时刻呈现给 user 的样子。最终结果是一段 video，_看起来像_一个 user 的 screen recording，但实际上是一次 code-generated rebuilding，重建他们的 HTML、CSS 和 JS 在 session 当时的样子。这相当巧妙。

## 剖析一个真实的 session replay product

如果上面的内容听起来 build 很复杂，那是因为确实如此！许多现代 session replay products——比如 Mixpanel's——之所以能够存在，要归功于一个相对鲜为人知的 [open source software](https://technically.dev/posts/whats-open-source)，名叫 [rrweb](https://www.rrweb.io/)。

### rrweb：开源会话回放（open source session replay）

正在 building session replay products 的 Teams 使用 rrweb 来 record DOM 的 changes，将它们 store 为 efficient formats 以便 sending 到 [server](https://technically.dev/posts/whats-cloud)，将它们 rebuild 成看起来像你的 app 的东西，甚至在某些情况下为最终 product 提供 play、pause 等 functionality。rrweb 有一个[很巧妙的 demo](https://www.rrweb.io/demo/checkout-form/)，你可以在那里看到他们的 session replay 如何 works：你与一个 page 进行 interact，click Replay，然后它就会，嗯，replay。

### 其他一切：外围 UI

不过，在 rrweb _之外_还有很多东西需要 build。回到 Mixpanel 的 session replay [UI](https://technically.dev/universe/ui)：

![avilon welcome page](<media/fcd468e45f8691e5095136107d147dc0e3ac5f31-2048x1285.png>)

core replay functionality 之外的所有东西，比如 tracking 各项内容 correspond to 哪些 user events、对 replays 进行 sorting 和 filtering，以及与队友 sharing，都不是 rrweb 的一部分：每家公司都需要自己 build 这些东西。

### Privacy controls（隐私控制）

Session replay _必须_对 user privacy 保持敏感。除了对 personally identifiable information (PII) 进行 scrubbing 这类显而易见的事情之外，像 Mixpanel 这样的现代 session replay products 还允许你[相当 granularly 地 configure](https://docs.mixpanel.com/docs/session-replay/session-replay-web#configuring-privacy-controls) 你想要和不想要 record 的内容。By default，Mixpanel 会 disables 对 inputs（user 在 form 中 types 的内容）、page 上所有 text，以及任何 images 或 videos 的 recording。你也可以通过用 code 来 specifying page 上的任意单个 element，block 对它的 recording。