# “computer use” agents 是如何 work 的？

为什么让 LLM 为你 use a computer 会出人意料地困难。

你可能听说过这些在你的 computer 上 run 24/7 的“autonomous” agents。

它们 use 你的 computer 来做些事情，比如点一个美式压扁汉堡，或预订飞往坎昆的航班（人生只有一次）。你甚至可能此刻就有一个正在一台新的 Mac Mini 上 running。

‘computer use agent’ 这个术语被用来指三种不同的东西。前两种是真正的 computer use agent 的 components：

1.  一个 **vision-language model** (VLM) 会 looks at 你的 screen，并 decides 要做什么（clicks + keystrokes）。
2.  一个 **browser agent** 会 operates websites。
3.  一个 **computer use agent** 会 controls 整个 [operating system](https://technically.dev/universe/operating-system)。

[OSWorld benchmark](https://os-world.github.io/) confirms，computer use 才是困难的部分，任何尝试让 computer use agent 在 Excel 中 open a file 的人都能证明这一点。

![](<media/39829d3493e06c0426bb5a683104313c68309ba9-1942x968.png>)

*OSWorld 的结果表明，跨应用任务和可控的运行环境是 AI 操作计算机时的难点之一。*

让我们深入看看为什么会这样，以及我们在哪些方面取得了进展。

## “computer use agent” 是什么意思？

computer use agent 是一个由 [LLM](https://technically.dev/universe/llm)\-powered 的 agent，能够 operates 一台完整的 computer。

它通过与人类相同的 interfaces 来做到这一点：filesystem、[terminal](https://technically.dev/universe/terminal)、browser，以及无聊时玩的 Minesweeper 等 applications。

Computer use agents 会 click buttons、fill in forms、create files，并同时在多个 Git repositories 之间 work。

最重要的是，computer use agents 会 retain 关于历史 sessions + context 的 memory，以及所有已 installed 的 software，以便从上次停下的地方继续。

interface 是相同的，但 agents 在 computer 上 work 的方式与人类显著不同。我们以为自己能够 multi-task，但 computer use agents 确实可以：它们通过 spinning up 多个 sub-agents，让它们对更小的 tasks 进行 work in parallel。

大多数人会说，computer use agents 是在 October 2024 [由 Anthropic introduced](https://www.anthropic.com/news/3-5-models-and-computer-use) 的，当时实际上是一种 model capability，而非完整的 agent，而且最初的效果并不好。

短短几年后，如今已有十多个选项：

OpenAI 赋予了 [Codex operate 你的 Mac 或 Windows desktop 的 ability](https://openai.com/index/codex-for-almost-everything/)，[Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) 是 Anthropic 最受赞誉的 products 之一，Google [将 Project Mariner 并入 Gemini Agent](https://www.androidauthority.com/google-project-mariner-shutdown-3664323/)，Factory 提供 persistent 的 [Droid Computers](https://factory.ai/news/droid-computers)，Perplexity 推出了自己的 [Computer](https://www.perplexity.ai/products/computer)，而 [OpenClaw](https://github.com/openclaw/openclaw) 和 [Hermes](https://github.com/NousResearch/hermes-agent) 等 open-source agents 已广泛走红。

## AI agent 如何 uses a computer

Agents “seeing” screen 并 moving 你的 cursor，带有某种魔法般的感觉，但这些魔法并不都一样。有几种 technical approaches：

**1\. Screenshot-based vision + click coordinates（基于截图的视觉与点击坐标）**

这是 Anthropic 的 Computer Use (2024) 和 OpenAI 为 [Operator](https://openai.com/index/introducing-operator/) (2025) 提供能力的 CUA 早期采用的 approach。

agent 会 takes a screenshot，将其 feeds 给 vision-language model (VLM)，后者随后 decides 是“click at pixel (432, 187)”还是“type 'hello'”。它会 executes 这个 action，再 takes 一张新的 screenshot，然后 repeats 这个 loop。agent 会 controls mouse、keyboard 和 applications。

这种 approach 是 expensive 的，而且 screenshot → model [inference](https://technically.dev/ai-reference/inference) → action 这一 workflow 具有 high latency（不过，[Moondream](https://moondream.ai/blog/photon-real-time-vision-ai-is-finally-here) 等公司正在解决这个问题）。它也很 fragile，而在 interacting with UI elements、low contrast 或 dense layouts 时，errors 会 compound。

Moving 或 scaling UI elements，或从 light 改为 dark mode，都可能导致 agent 出问题。

![](<media/a7379ed43db7612d531d30a6d6d2bf85a5074018-2048x1285.png>)

*早期的计算机操作智能体尝试在浏览器里解数独，最终没解出来。*

**2\. Accessibility tree / DOM parsing（无障碍树／DOM 解析）**

上述困难正是我们也依赖 structured approaches 的原因。每个 operating system 和每个 browser 都会 exposes 一个由 UI elements（buttons、text fields、labels）构成的 structured tree，其中包含它们的 positions、roles 和 states。

agent 可以将这个 tree 作为 text 来 read，这比将它作为 images 来 reading 要 cheaper 和 faster 数个 orders of magnitude。

这究竟是什么意思？当你 visit 一个 website 时，你的 browser 会 builds 两个 internal data structures：

首先是 **DOM** (Document Object Model)，即由 page 上每个 [HTML](https://technically.dev/universe/html) element 构成的 tree。

其次，在 DOM 之上，browser 会 builds 一个 **accessibility tree**，这是一个 simplified version，会 strips away decorative elements，只 keeps 你可以 interact with 的内容：buttons、links、form fields、headings。每个 element 都会获得一个 role（“button”、“link”）、一个 name（“Submit”、“Search”）和一个 state（“disabled”、“checked”）。

![](<media/2d3601aefbd28d7e1f94abbff59c073f91035cbf-1920x1986.png>)

*DOM 模型示例。*

一个常见的 accessibility-tree tool 是 Microsoft 的 [Playwright MCP](https://github.com/microsoft/playwright-mcp)，它也能帮助 coding agents review 自己在 app 的 UI 上的工作。

但即便是 structured input，也有实实在在的局限。在最初的 [WebVoyager benchmark](https://arxiv.org/abs/2401.13919) 中，只 reading accessibility tree 的 text-only agent 得分为 40.1%，而同一个具有 vision 的 agent 得分为 59.1%。

[Booking.com](http://booking.com/) 和 Google Flights 这类 Dynamic、JavaScript-heavy sites 属于最困难的 categories，因为 DOM 会变得混乱。

### 3\. Hybrid（2026 年的共识）

Hybrid 可以有两种不同的含义：

1.  它意味着 defaulting to cheap、structured signal（DOM 或 accessibility tree），并且仅在 structure 无法继续提供帮助时，才 falling back to screenshots (VLM)。
2.  将每个 task 进行 Routing，交给适合当前 computer use problem 的 method。

在 Factory（我工作的地方），我们的 computer-use agents 采用第二种方式。它们根据 task，在四种 [backends](https://technically.dev/universe/backend) 之间 route：

-   **Accessibility-tree snapshots** 会 drive native desktop apps，让 agent 按 element 而非按 pixel 来 operate Finder 或 Slack。
-   **Chrome DevTools Protocol** 会 drives web 和 Electron apps，直接 reading page 的 structure，并且仅在必要时才 screenshotting。
-   一个 **virtual pseudoterminal (PTY)** 会将 terminals 作为 _pure text_ 来 reads，consuming character stream，并通过 typing keystrokes 进行回应。这就是 agent 如何 runs git 或 installs a package 的。
-   一个 **terminal emulator** 会 captures 实际的 pixels，用于 text stream 无法 express 的内容：对于具有 full-screen terminal UI (TUI) 的 apps，其中可能包含 progress bars + colored outputs 之类的 elements。

四者中只有一个（terminal emulator）主要基于 pixels 来 works。

其余的都 read text 或 structure，因为 structured signal（如果存在）是 cheaper 且 steadier 的。

## Computer use agents stack：computer use agents 的技术栈

每个被称为“computer use agent”的 product，都是三个 layers 的某种 combination：

-   **model**（LLM 或 vision-language model），负责 decides 接下来做什么
-   **[harness](https://technically.dev/posts/whats-harness-engineering)**（wrapped around model 的 agent software）。这一层 contains loops、tools 或 sub-agent orchestration。在我看来，harnesses 和 models 正在略微 converging。
-   **computer**，即 agent 实际工作的 environment。以前，有些人使用 [containers](https://technically.dev/posts/whats-docker-and-what-are-containers)，但如今的共识是使用 [microVMs](https://technically.dev/posts/what-are-code-sandboxes)。

关于什么才“算作”computer use 的大多数争论，都源于混淆了这些 layers。

Anthropic 最初的 computer use 是一种 model capability。有些 agents 是你 install 在自己 computer 上的 harnesses。另一些则将 harness 和 computer 一起出售，并在 models 之间进行 automatic routing。

![](<media/4de8aa6374327a53a7be9f18ae7e3f1910a6fe29-2048x701.png>)

*Anthropic 最初的计算机操作功能允许用户自备虚拟机，并提醒用户留意相关安全问题。*

## computer use agent 需要什么

### Computer environment（local 或 cloud）：计算机环境（本地或云端）

agent 需要自己的 work environment。它可以拥有一台真正属于自己的 computer（你的 Mac Mini），也可以拥有一个 secure [cloud](https://technically.dev/universe/cloud) environment，例如 [E2B](https://e2b.dev/) sandbox。

### Persistence 与 long-running sessions：持久性与长时间运行的会话

真正的 computer use 意味着 agent 与 machine 之间存在 persistent relationship——它不会先分手，飞去 Cancun，之后再复合。

一个贯穿真实 engineering workflow 工作的 agent（opening 一个 [pull request](https://technically.dev/universe/pull-request)、waiting on CI、responding to 一次 [code review](https://technically.dev/posts/what-are-code-reviews)、pushing 一个后续 commit），需要从停止的地方 resume。

### Memory 与 state：记忆与状态

LLM 在 sessions 之间什么都不记得，因此那些 state 必须保存在 prompt 之外的某个地方。

你可能经常在网上听到人们提起“state”，它可能指几种东西：

-   **Files**。Memory 和 instructions 以 Markdown files 的形式 stored 在 folders 中。在 OpenClaw 中，HEARTBEAT.md 是 task list；而 Hermes 会将已完成的 workflows saves 为 reusable [SKILL.md](http://skill.md/) files。
-   **environment**。Git repos、[package dependencies](https://technically.dev/posts/whats-a-package-manager) 和 test results 都留在原处，因此 agent 能从上次停下的地方 resumes。
-   **External memory stores**。Vector databases 或 Mem0、Letta、Zep 之类的 services 会 hold agent 学到的内容，并能在之后 retrieve 它们。

### Parallelism：并行性

agent 可以 spin up sub-agents，以便 run tasks in parallel。

例如，在 Factory 中，worker agents 会 work in sequence，但每个都可以在 workflow 期间 spawn specialized sub-agents。

### Action space：动作空间

人会根据 task 的需要，选择 mouse、keyboard、terminal 或 browser tab。

agent 也需要同样的 flexibility，并将其 expressed 为一组 defined primitives：click、type、scroll、run a shell command、read 或 write 一个 file、call 一个 [API](https://technically.dev/universe/api)。

action space 是一个存在实际 tradeoffs 的 design decision：过于 narrow，agent 就无法 complete 超出其范围的 tasks；过于 broad，就会更难 audit agent 实际做了什么以及为什么这样做。

大多数 [production](https://technically.dev/universe/production) systems 都通过 explicit confirmation steps 来 restrict irreversible actions（file deletion、form submission、outbound messages）。

### Tool integration：工具集成

只要 external service 有 API，agent 就应该 call 它，而不是通过 navigate 一个 UI 来获得相同的 result。这正是 [MCP (Model Context Protocol)](https://technically.dev/posts/what-is-mcp) 变得重要的地方。

它是一种 standardized protocol，让 agents 能够跨 calendars、codebases、databases 和 communication apps 来 discover 和 call tools，而不需要为每种 combination 进行 custom wiring。

随着更多 services expose APIs，更多 MCP [servers](https://technically.dev/universe/server) 被 built，需要 agent 真正“see”一个 screen 的工作比例正在不断缩小。

### Verification 与 error recovery：验证与错误恢复

人会注意到哪里出了问题：form 没有 submit，build failed，page 没有 load。agent 则需要在每个 step 都 explicitly check 这些情况，并 [validate 输出是否确实 works](https://factory.ai/news/missions-architecture)，而不只是看起来 code 写得不错。

![](<media/6b028782672ca6b2f469f04b0f887752fbe71054-1394x800.png>)

*验证智能体如何根据验证约定，在虚拟计算机上逐个点击界面元素，检查功能。*

## 为什么 computer use agents 现在开始走向主流？

不久之前，AI models 还无法足够好地 reason，因而无法 drive 一个 computer use agent。

专为 agents 打造的 Sandbox environments 当时才刚开始 built。agents 还没有 standard way 来 connect 到 tools。而且 context windows 太 small，以至于你的 agent 在执行一个三步 task 到一半时，就忘了自己正在做什么。

这一切几乎同时发生了变化。在 [OSWorld](https://osworld-v1.xlang.ai/) 上，agents 从 benchmark 于 2024 推出时的大约 12%，提升到了 mid-2026 的 80 多分区间的较低至中间水平。estimated human baseline 为 ~72%；如果 task 是使用 Microsoft Teams，这个数字似乎有些高。

## computer use products 的 Comparison

所有 computer use agent products 表面上看起来都差不多，但底层的工作方式却大不相同。下面是这个领域的简要概览，内容截至发表时仍然有效，但变化很快：

![](<media/942578792202b51753fc1d7b7328a19f69ff2740-1038x1618.png>)

Manus 最初在一个全新的 cloud sandbox 中 ran 每个 task，但现在也提供 Cloud Computer（于 April 30, 2026 推出），这是一个 persistent Ubuntu VM，用于 24/7 bots、databases 和 scheduled automations。standard Sandbox 仍会在 7 days（免费）或 21 days（付费）后 recycles。

### OpenClaw

OpenClaw 是让“一个生活在你 machine 上的 agent”成为主流想法的 project。它是一个生活在你提供的 machine（VPS、Mac Mini、你的 laptop）上的 agent，而不是一个 full OS-automation engine，不过它可以通过 MCP servers 来 reach desktop tools 和 services。

### Hermes Agent

从架构上看，Hermes 与 OpenClaw 属于同一家族：一个 self-hosted、persistent 的 agent，生活在你的 server 或 PC 上，可以通过 Telegram、Discord、Slack 或 WhatsApp 联系。它的 defining feature 是 self-improvement loop：persistent cross-session memory，加上一个 skills system，其中 agent 会记下自己如何 solved 一个 task，并在下次 reuses 那个 skill。

### Factory Droid Computers（Factory 的 Droid 计算机）

_（利益披露：我在 Factory 工作。）_

Factory runs 的是 persistent cloud machines，它们在 idle 时 pause，并凭借 full filesystem 和 memory snapshots 来 resume。你可以 [Bring Your Own Machine](https://docs.factory.ai/cli/features/droid-computers)，或者使用 virtual computers。

Factory 的 observation layer 是 hybrid。它的 [Droid Control](https://docs.factory.ai/cli/features/droid-control) tooling 会针对 target picks 合适的 backend：用于 web apps 和 Electron apps、具有 Chrome DevTools Protocol support 的 Playwright-backed automation，用于 native desktop apps、具有 ref-based element selection 的 accessibility-tree snapshots，用于 driving 真正的 TUI apps 的 virtual-terminal automation，以及对 agent 所做操作的 video recording。

### OpenAI Codex 的 computer use

从 2026 年起，Codex 有了自己的 virtual cursor，可以在你 Mac 上的所有 apps 中 see、click 和 type。[Windows support 随后于 2026 年 5 月推出](https://developers.openai.com/codex/app/computer-use)。这是一种 vision-driven approach——screenshots 加上 simulated input——但有一个重要的不同之处：如果某个 app 有 plugin 或 [integration](https://technically.dev/universe/integration)，Codex 会优先选择 structured path，只有在不得已时才 falls back 到 pixels。

![](<media/a23660f15fbd19da26ebc4611e15fc54b424dd5c-2048x1356.png>)

*Codex 操作计算机的演示。智能体在编写代码，同时使用 Google Workspace、浏览器等工具。*

### Claude Cowork（Claude 的协作产品）

Claude Cowork 现在默认 runs [remote](https://technically.dev/universe/remote) persistent sessions（beta，于 2026 年逐步推出）。agent loop 和 code execution 在 Anthropic 的 servers 上 run，而 sessions 会跨 desktop、web 和 mobile persist。对于 local desktop control，Claude Cowork 也可以通过 Claude Desktop app 使用 Computer Use。

### Perplexity Computer（Perplexity 的计算机产品）

Perplexity Computer 与上述所有产品都有根本区别：在 cloud form 下，它完全不 control 你的 screen，而是完全在 Perplexity 的 cloud 中、在 isolated VMs 内 running，将 20+ 个 AI models 作为 sub-agents 进行 orchestrating。可以把它看作一个 task orchestration layer。

2026 年 4 月，Perplexity 推出了 Personal Computer，这是一个 Mac app，可在 Mac 或 Mac mini 上 locally runs Perplexity Computer。Personal Computer 可以 control local files、native Mac apps、Comet browser，以及 Perplexity 的 cloud sandbox。截至 2026 年 5 月，所有 Mac users 都可以使用它。

### Devin（Devin 产品）

每个 Devin session 都在自己的 isolated [Linux](https://technically.dev/universe/linux) VM 中 runs，其中具有 full desktop environment、browser、terminal 和 filesystem。从 2.2 起，Devin 可以 launch 和 test desktop applications、take screenshots 来 visually verify 自己的工作，并发回 screen recordings 供人 review。2026 年，Devin 有了自己的 [Windows VMs](https://cognition.com/blog/devin-is-getting-a-windows-pc)，以及用于 managing 成群 agents 的 desktop command center。

### Zo Computer（Zo 的计算机产品）

Zo 最贴合本文 definition 的字面含义来做 implementation——agent 和你 share 一台具有真正 filesystem 的 persistent machine——面向那些希望 personal software 在自己 control 的 [infrastructure](https://technically.dev/universe/infrastructure) 上 running，而不是想要 enterprise SDLC 的人。每位 Zo user 都会获得一台 persistent Linux server，其中具有真正的 file storage、hosting、scheduled automations，以及一个 always-on agent，你可以通过 iMessage、SMS、Telegram 或 email 给它发文字消息。

### 是 Infrastructure，而不是 agents

值得单独区分的是：E2B（Firecracker microVMs）、OpenComputer（具有 hibernate/wake 和 checkpoints 的 persistent full VMs），以及 [Orgo](https://www.orgo.ai/)（供 agents 使用的 headless cloud VMs）这类 providers，提供的是 agents 在其上 run 的 machines，而不是 agent 本身。

## 对于 computer use agents，哪些仍然是挑战

PC 以前已经被 redefined 过一次，从 terminal 变为 GUI。它如今又在被 redefined，从你使用的 computer 变为会使用自身的 computer（有时会有人参与）。

我仍然认为，这三种 computer use approaches（screenshot-based、accessibility tree 和 hybrid）是拼接在人类 software 上的 interim solution，而不是 agent-first solution。

在 agent 这一侧，还有其他具体的挑战。

CAPTCHAs 当初确实就是为了 block non-human users 而 designed 的，但现在，我们可能需要将它与面向 agents 的 CAPTCHAs distinguish 开来。

![](<media/a282468299f8072b11e934ad5124f9c32e992866-1636x536.png>)

*Browser Use 的“证明你是机器人”真的是一道反向验证码。对智能体很简单，人却几乎看不懂。*

[Authentication](https://technically.dev/universe/authentication) 仍然一团糟，我相信 Technically 很快就会报道这一点：agents 需要的是具有 limited permissions 的 scoped tokens，而不是你的 username 和 password。

更多这类挑战可以概括为：“web 并不是为 agents 而 built 的，这一点显而易见。”

在人类这一侧，我们需要决定 agents 在 organizations 中扮演什么 role。它们是 autonomous AI employees，还是仅仅是一些 software？应该给予它们 high autonomy，还是更频繁地让 humans in the loop？它们应该在多大程度上是 specialized，又在多大程度上是 general？

无论如何，我们正走向一个令人兴奋的未来，agents 和人类将在那里共同 collaborate。