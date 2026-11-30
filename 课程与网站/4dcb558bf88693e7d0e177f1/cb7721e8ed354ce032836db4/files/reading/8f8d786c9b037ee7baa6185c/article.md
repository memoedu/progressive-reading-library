# Developers 讨厌这件事（关于 code reviews 的一切）

深入探讨为什么 code reviews 耗时如此之久，CodeRabbit 这样的 AI tools 如何让它们 speeding them up，以及优秀的 teams 如何确保 clean code。

**你遇到过这种事吗？** 你的 developers 说，build 一个 feature 只需要一周，但现在已经到了第 3 周，它却还没准备好？而且他们一直说 code 已经 written，只是在等待对它进行 review？！

![Lawyer-style ad for Mitch Bryant with a phone number.](<media/9c02c8a07e7d99efdf5c868d70d4eaf42595b087-700x396.png>)

欢迎来到 code reviews 这个古怪而疯狂的世界。这篇文章将深入探讨 code reviews 是什么、为什么它们很重要，以及为什么它们似乎比应有的时间更耗时。

## 我们最初为什么需要 code reviews

Code reviews 很重要，因为**人并不完美**。

虽然 10x engineer 的神话仍在流传，但大多数 commercial projects 都由 developers 组成的一个 **team** 来 built，大家在一个 **shared** codebase 上 collaborating。你正在使用的那个 app——无论是 Gmail、Twitter、Candy Crush 还是 Instagram——都由大量 developers 来 built 和 maintained，至少有数百人，很可能有数千人。公司越大，屏幕背后的 developers 就越多。

让_那么多_人在同一个 project 上工作非常、非常困难，这大概不会让你感到意外。而其中许多人分处不同的时区，有着不同的背景，在 writing code 时形成了不同的个人风格，这些事实又让问题更加复杂。更糟的是，他们当中有些人可能还是欧洲人。

在这些混乱的条件下，你如何确保每个人正在 writing 的 code 是……good 的？你如何确保它 runs fast、follows [codebase 的 general standards](https://google.github.io/eng-practices/review/reviewer/standard.html)、不会 waste 任何 resources，并为你今后的 build 奠定 good foundation？如果 developers 正在 writing 的 code 虽然能完成任务，却 hard to use、hard to read，而且 brittle，那么你以后就会遇到问题。

你大概已经想到一个答案：**testing**。你的公司为 code quality 制定的一些 standards 是 _objective_ 的，因此也是 _testable_ 的。例如：

-   这个 code 能否在没有任何 errors 的情况下 run？
-   这个 code 是否 run fast？
-   这个 code 的 syntax（spaces、indentation、semi colons）是否符合 specification？
-   你是否为你的新 feature include 了 documentation？

这就是 CI 的核心所在。每当一个 developer 尝试 merge in 新 code 时，它都会针对上述所有方面接受 automatically tested，而且只有 tests pass，它才会进入 live app version。

但 technical leaders 看重的一些事情并没有那么界限分明。它们要更……subjective 一些。你如何 test 一个 code 是否 _clean_？你如何 test 一个 code 是否为未来的 features 奠定了 sound technical foundation？

#### 🔍 更深入地看看

你经常会听到 Code Quality：它关乎 code 有多么“efficient、readable 和 usable”。build 一个 feature 有 100 种不同的方法，但它们并不全都一样好。这就像写作：你可以用 100 种方式传达同一个想法，但其中一些比另一些更简洁、更易懂，也更优雅。

简单的答案是，在 code 被 merged in 之前，请一个人 **review 你的 code**。而这恰恰就是 code reviews 的核心：由一个人来 [checking 你的 code](https://news.ycombinator.com/item?id=33198880)，并确保它是 good 的——姑且这么说吧。简单吗？是的，在一般人看来或许如此。但在这平静的水面之下，却潜藏着险恶的谜团……

## code reviews 如何进行，以及为什么如此缓慢

进行 code review 的方法有无数种。但它们都可以归入 [2 个 groups](https://about.gitlab.com/topics/version-control/what-is-code-review/)：

### (1) Retroactive（事后审查；over the shoulder / pass around）

（这些名字是某个 NFL 球员起的吗？）第一种 review 是 **retroactive** 的：在你 write 了自己的 code 之后，由你 team 中的其他人来 manually reviewed。这可以是 async 的：一位 engineer 同事 reads through 你的 code，并在一个 [Pull Request](https://technically.dev/universe/pull-request) 上留下几条 comments。但它也可以是 synchronous 的：你与 reviewer 见面，向对方讲解你的 code，以及你为什么这样 wrote。他们大概会提出一些 changes 建议。

你可能还会听到 tool assisted reviews 这个说法——它们就是常规的 retroactive reviews，但会使用 🤯[Gerrit](https://www.gerritcodereview.com/) 这样的 tools，帮助 reviewers 更快、更 efficiently 地工作。

### (2) Proactive（主动审查；pair programming）

很多人不喜欢 retroactive code reviews：reviewer 通常缺少这个 feature 的 context，而且这种安排本身可能就是 uncollaborative 的。想象一下，你有那么一个同事，总要求你做出你并不认同的 changes。而且不知道为什么，他身上还有股大蒜味？

另一种选择是采取 **proactive** 的方式：让 reviewer 真正_与_ developer 一起 build 这个 feature，结对来 program。developer writes 这个 code，而 reviewer 则实时 discusses 和 critiques 它。这比 async reviews 耗时长得多，但通常更 collaborative，也让 reviewer 获得更多 context，了解 developer _为什么_ wrote 出这样的 code。

![Meme of two devs pair programming at one computer.](<media/11cdba31425810a8ac45c71cb0ca47c6a7b6d434-640x512.png>)

无论这些 sessions 是 proactive 还是 reactive，reviewers 通常都在寻找同样的东西：clean 且 high quality 的 code。在规模较小的公司，这可能主要就是一种 vibe check。reviewer 经验丰富，知道 high quality code 是什么样的，并运用她自己的 judgement。或者，你懂的，她只是太忙了，于是说一句“我看没问题！”（LGTM）。

但在规模较大的公司，reviewer standards 往往会被明确 codified。这里有一个例子，展示了 [Google 在 code reviews 中看重什么](https://google.github.io/eng-practices/review/reviewer/looking-for.html)。这不再是 vibe check，而是一个相当 rigorous 的 test，通常会涉及好几个人。reviewers 寻找的是具体且已达成共识的 standards of quality；要 pass 这些 standards，需要更多时间和精力，而且你更可能需要对自己的第一个 version 做出 revisions。

### code reviews 的主要问题：它们耗时太长

所有这些类型的 code review 都有一个主要问题：**它们实在太慢太慢了**。有大量 code 需要 review，尤其是当你想认真投入足够的时间，做一个能帮上忙的同事时。要获得准确 judge 别人的 code 所需的 context，需要时间，而这些 code 可能属于 codebase 中你从未见过的某个部分。你还需要在 reviewing 与_你自己_的 engineering work 之间取得 balance，而这些工作也将由_别人_来 review。

如今的 Code review 如此缓慢，以至于它花费的时间往往比实际 build 这个 feature 本身还长。这常常让 PMs 感到沮丧：为什么本该花一周 build 的 feature，过了 3 周还没准备好？你的 engineers 会告诉你，他们早已 submitted code 供 review，却已经等了好几天的 comments。与此同时，他们的 Instagram stories 却显示，星期二下午 3PM，他们正在攀岩馆里。“在等 code review 呢！”

如果这还不够糟，那么 AI generated code 就要让这一切彻底失控了。[几乎所有 developers](https://github.blog/news-insights/research/survey-reveals-ais-impact-on-the-developer-experience/#:~:text=Almost%20all%20developers%20are%20already,and%20during%20their%20personal%20time.) 都在以某种方式使用 AI tools 来 generate code。如今，已经很少有 developer 坐下来亲自 writing 自己 100% 的 code 了。相反，他们使用 [Cursor](https://www.cursor.com/) 和 [GitHub Copilot](https://github.com/features/copilot) 这样的 tools，替自己 write code。他们正在以比以往更快的速度 shipping 更多 code，同时却也比以往更与自己的 code _detached_。当 authoring developer 几乎都没有亲自 wrote 这些 code 时，你该如何进行 code review？

## AI 正在进军 code reviews（不过这是好事）

如果你既能获得 [CI](https://technically.dev/universe/continuous-integration-ci) 的好处——quick、automated tests 和 reviews——又仍然能够针对 code quality 这类更 subjective 的方面进行 test，那会怎样？

在 automating code reviews 方面，AI 是多年来最有希望的事物。它可以运用 human-like subjective judgement，却不必付出 Human Tax™，让 developers 能够快得多地 write 好的、clean code。你不必等上几天，让 peer 来 review 你的 code，而是可以使用 AI model 来 critique 它并 suggest changes。

但这比看起来棘手得多。如果你只是把自己的 code paste 到 [ChatGPT](https://technically.dev/universe/chatgpt) 或 Claude 这样的 foundation model 中，并让它针对 code quality 进行 critique，那么你很可能只会得到 generic results。

![Funny AI response calling bad code unusable.](<media/3148824e88cb63142ca225970a08e7aef42a87b9-2048x1510.png>)

这些 models 不知道你的 codebase、你所在组织的 standards、你为什么做出这次 change，也不了解任何那些重要的 _context_。而这些都是你的人类同事掌握的。理论上，你可以尝试亲自把这些内容加进去：对 model 进行 prompt，让它寻找 high code quality（无论你的 standards 是什么），然后把你刚 wrote 的 code paste 进去。

不过，我看到越来越多的 developers 转而使用专用的 AI code review tools，例如本文慷慨的赞助商 [**CodeRabbit**](https://coderabbit.ai/)。CodeRabbit 使用 AI 为你进行 code reviews。它为各种 models 配备它们做出好的 critiques 所需的 context（稍后会详细介绍），并将它们直接 integrates 到你的 workflow 中。然后，当你 open 一个 PR 时（或任何时候），CodeRabbit 就会 reviews 你的 code、suggest changes，甚至为你 implement 这些 changes。

![CodeRabbit suggests using a wildcard import.](<media/d4aaacc38f53114a7185a448d8d6c38d78443722-1149x982.png>)

_来自 Tom Smykowski 的一个例子_

CodeRabbit 及同类 tools 为你带来的重要内容之一就是 **context**：例如，过去哪些与这个 file _相似_的 files 曾被 changed，authoring developer 所 opened 的 Pull Request 的 description，以及哪些 open tickets 与这段 code 是 related 的。CodeRabbit 总共使用 20+ 个 contextual inputs。

他们还收集了 code quality 的 universal standards，并将其 applied 到自己的 models 上；此外，还允许你 input _你所在_组织针对 code quality 的 guidelines。更多 context = model 对 code quality 做出更好的 judgements。你还可以随时 correct CodeRabbit，告诉它下次应当怎样做得不同：

![CodeRabbit bot learns a team’s new import rule.](<media/af19198e98e186b111ffee8877861049fa313acc-1059x1064.png>)

如果你想从 developer 的视角了解这如何 changes 他们的 workflow，我强烈推荐 Tom Smykowski 的 [walkthrough 文章](https://tomaszs2.medium.com/ai-code-review-tool-coderabbit-replaces-me-and-i-like-it-b1350a9cda58)。

因为 AI-based code reviews 会立即 run，它们能让 developers 保持在 flow state 中。当你立即获得有关自己 code 的 feedback 时，你就可以始终专注于自己在 codebase 中所处的位置，不必在花几天处理其他事情后，再 context switch _回来_处理这个 feature。你节省的不只是 code review 本身的时间；你也能节省_因为_ code review 而需要做出的任何 changes 所花费的时间。

展望未来，我不认为 CodeRabbit 这样的 code review tools 会完全 replace code review 中的人类因素——但它们会带来很大帮助。如果我们能够减少 code 等待 review 的时间，我们就都能更快地让 features live，让 PMs 开心。

与此同时，你可以免费试用 CodeRabbit（而且对于 public repositories，它永久免费）。无论你使用什么 source control（GitHub、Gitlab 等），它都能与之 integrates，价格可以[低至](https://www.coderabbit.ai/pricing)每月 $12。试试看吧！