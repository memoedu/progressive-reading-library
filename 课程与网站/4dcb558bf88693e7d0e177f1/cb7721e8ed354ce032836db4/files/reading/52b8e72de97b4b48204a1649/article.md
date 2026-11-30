# 公司都在如何 using AI？

surveys 和企业的空泛说辞已经够多了。让我们看看一家 AI compute provider 的 usage data，来回答这个问题。

## 公司都在如何 using AI？

人们喜欢谈论自己的宠物、天气、最近的一次度假。但还有一件事，是人们更 _喜欢_ 谈论的：他们都在用 AI 做什么。

-   我用了 [ChatGPT](https://technically.dev/universe/chatgpt)，为我 build 一份 workout plan
-   我 vibe coded 了一个受 NYT cooking 启发的 recipe generator
-   我让 AI 为我 write 了一首关于 Python 3.14 release notes 的歌

如今不只是个人在 using AI；企业也想 vibe code 一个 ~recipe app~ customer support platform。根据 Menlo Ventures 的《2025：Enterprise 中 Generative AI 的现状》，2025 年的 AI spend 为 [$37 billion](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/)，是前一年的 3.2x。其中 $18 billion 的 spend 用在了所谓的 **AI [infrastructure](https://technically.dev/universe/infrastructure)。**

### AI infrastructure spend（AI 基础设施支出）

我恰好就在其中一家名叫 Modal 的 providers 工作。好在我们可以深入挖掘自己的 data，做到 industry report 做不到的事：

-   company level 上随时间变化的 Actual（而非 self-reported）spend
-   我们可以从 customer conversations 和 sales notes 中 infer 详细的 use cases

本着[不让 AI replace 我](https://read.technically.dev/p/ai-will-replace-you-at-your-job-if)的精神，我逐一查看了我们排名前 100 左右的 customers，并将他们 bucketed 到以下某个 use cases 中：

-   **[LLM](https://technically.dev/universe/llm) [inference](https://technically.dev/ai-reference/inference)**：running custom 或 open-source LLMs，以 build chatbots、进行 document parsing，或进行 low-latency code generation
-   **Computational biology:** predicting molecular structures 或 protein folding（至此，我储备的所有 comp bio buzzwords 就用完了，非常感谢）
-   **Audio inference**：包括 transcription、text-to-speech、generative music
-   **Image / video inference**：running custom 或 [open source](https://technically.dev/universe/open-source) models，以 generate 你自己的 ghibli images，以及诸如此类的东西
-   **Coding agents**：对 apps 和 tools 进行 vibe-coding

这种 methodology 需要 human judgment，也并不完美。它没有考虑具有多个 use cases 的 customers。我也自行作了一些取舍，excluding 了一些会以无益的方式 skew data 的 outlier customers。以下是我的发现……

## Coding agents（看来）确实得到了恰当的评价

Menlo 的 report 将 coding 描述为 AI 的第一个“killer use case”，我们也不得不认同。我们看到，Cognition 和 [Lovable](https://www.linkedin.com/posts/fabian-hedin-2377b0144_lovable-is-running-30k-sandboxes-concurrently-activity-7414406842652782593-xb-T?utm_source=share&utm_medium=member_desktop&rcm=ACoAACXQE34BFT1HXpLThcz0iY5M2zwGh9UX8BE) 这样的 coding agent 公司，spend growth 最快。

我们还看到，其他 customers 也在 reinforcement learning 等新的 use cases 中，使用为 coding agents 提供动力的同一种 technology（[sandboxes](https://modal.com/docs/guide/sandboxes)）。我们预计，这个 category 将继续增长。

## LLM inference 越来越多地采用 self-hosted 方式

在 Modal，我们将 LLM inference 看作[三种不同类型的 workloads](https://modal.com/llm-almanac/workloads)：

-   **Offline** - 具有 batch、analytical processing、asynchronous 特征
-   **Online** \- 具有 interactive、low-latency、synchronous 特征
-   **Semi-online** \- 是上述两者的 mix

选择 OpenAI 或另一家 closed source provider，就像选择一辆 Toyota Camry；这是一个中规中矩的选择，你可能不想太费心思考 mpg、top speed 或 acceleration。你只是想把事情做得还不错。

但如果你正在创办一家企业，对你的 offline / online / semi-online workload 的 performance 进行 customizing，就会越来越重要。这些公司可能会选择“OS stack”：将 Qwen 这样的 open-source 与 vLLM 这样的 open-source inference engine 进行 pairing，从而获得这种程度的 customization。

如上所示，我们看到，使用 OS stack 的 LLM inference 公司的 spend，在过去 6 个月里急剧攀升。Reducto 正在 at scale 地 solving [PDF extraction problem](https://modal.com/blog/reducto-case-study)（他们还 [parsed 了 Epstein files](https://www.linkedin.com/posts/aditabraham_in-the-last-3-days-millions-of-people-activity-7409349225618128896-bCxy)）。Decagon 则在其 core AI customer service product 中使用 [online、low-latency voice chat](https://modal.com/blog/decagon-case-study)。

## Science 依然充满活力

美国可能很快就不再是一个 [measles-free country](https://www.bbc.com/news/articles/clyezjke80jo)，但 computational biology startups 并没有因此气馁。我们的 spend 中，有一小部分用于 [drug discovery](https://modal.com/blog/seamless-computational-bio-at-chai-discovery) 等 science use cases，而且这一占比正在稳步增长。想想看，我一直以为 running reproducible experiments 只与 e-commerce 有关（在 tech 领域做了 10 年 data scientist，就会变成这样）。

## B2B 强势回归了（尽管它从未离开）

尽管 Modal 有数千名 paying customers，我们也只是 AI infrastructure 这块大蛋糕中的一小块。不过，按上述 categories 对 spend 进行 slicing，仍然能让我们以独特而细致的视角，看到一些增长最快的 AI 公司如何花费那令人垂涎的 AI 资金。

总体而言，AI market 已经 matured。它已经从 generating AI spongebob memes，发展到 writing [一家价值 $32 billion dollar 的公司的 30% code](https://builders.ramp.com/post/why-we-built-our-background-agent)。如果说 2025 是 AI 在大学里四处尝试的阶段，那么 2026 就将是它开始找工作的一年。我有种预感，它会在面试中大放异彩。