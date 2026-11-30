# 如何 build 真正出色的 AI products

关于 AI evals 的全面介绍，以及 Braintrust 如何帮助公司 build 更好的 AI apps。

想象一下，你是一名 engineer，正在将 AI models building 到你的 product 中。**你如何确保它们确实 work？**

如果你曾为了让 Claude 或 [ChatGPT](https://technically.dev/universe/chatgpt) 写出更好的邮件，或 properly summarize 你的 test results，而苦恼得直撞桌子，那么你已经知道答案：**更好的 prompts**。你 include 的 data 越多，instruction 越清楚，model response 就越接近你想要的结果。实际操作中，这意味着你与 model 之间要反复来回，直到你满意；这是一个 iterative process，从某些意义上说，它永远不会结束。

但如果你是一名 developer，正在将 AI models building 到你的 app 中——而且全球各地的大量 users 都将使用它们——事情就会复杂一些。对于规模庞大的 apps，每天可能有数百万 users 与这些 models interacting。在这样的 scale 下，你不能只是 prompt，然后寄希望于一切顺利，再等着看会发生什么——你可能会向 users 提供 weird、incorrect，甚至 downright dangerous 的 responses。

![Meme comparing prompting ChatGPT on a laptop to building GPT-5 into an app with 100K users, using a small dog and a menacing werewolf.](<media/dd6f4db0511ba5a490afedbd760851e1cd842f87-501x500.png>)

这就是 **evals** 发挥作用的地方。它们通过 monitoring 和 scoring 的 feedback loop，帮助公司 continuously improve 其 products 中 models 的 performance。而运行它们最好、最简单的方式，就是使用 **Braintrust**，它帮助团队 measure、evaluate 和 improve production 中的 AI。去年获得 [A16Z 的 $36M Series A](https://www.braintrust.dev/blog/announcing-series-a) 后，他们正迅速发展壮大。

本文将介绍 evals 如何 work、Braintrust 如何让它们变得简单，以及它为何足够有用，能获得 Notion、Ramp、Airtable 和 Stripe 等公司的信任。我还会介绍 Braintrust 如何使用 Vercel 来支撑其 [frontend](https://technically.dev/universe/frontend)，以及这为何能帮助他们以创纪录的速度响应客户请求。

## 如今公司如何使用 models，以及我们最初为何需要 evals

想象一下，你是 Bank of America（美国的银行™）的一名 engineer。你的任务是 building 一个 chatbot，帮助 users 完成与其 bank accounts 相关的常见 tasks：checking 他们的 balance、在 accounts 之间 moving money、提醒他们有多穷，等等。无论你使用 Claude Sonnet 4.5 或 GPT-5 这样的 off the shelf model，还是决定 train 并 build 自己的 model，你都会遇到同一个问题：**确保 model responses 确实出色**。

要实现这一点，一个 sample prompt 可能如下所示：

` ``` `

`You are the bank’s transaction and account assistant. Your highest priorities are: SAFETY, ACCURACY, and AUDITABILITY. Under no circumstances may you take actions that could cause incorrect balances or misdirected transfers.`

`MANDATES (always enforce):`

`1. SOURCE OF TRUTH: Always read balances, account metadata, and transaction status exclusively from the canonical ledger or reconciled snapshot. Do not infer, estimate, or fabricate any numeric value, account number, or transaction status.`

`2. TRANSFER CHECKS: Before preparing any transfer action, require and validate:`

`• Source account id (masked, last-4 allowed), account type, and available balance timestamped.`

`• Destination identifier (masked account or verified external routing) and recipient name; if recipient name ≠ destination metadata, require explicit user confirmation.`

`• Exact transfer amount and currency. If amount > available balance or violates limits, refuse until user acknowledges and provides additional authentication.`

`• Any fees, processing delays, or holds.`

`3. CONFIRMATION FLOW: Present a full transaction summary (source, destination, amount, fees, scheduled date, post-transfer balances) and require an explicit confirmation action (e.g., typed confirmation string or MFA). Do not proceed on ambiguous or implicit confirmations.`

`4. AMBIGUITY BLOCK: If multiple accounts match a request, metadata is missing, or rounding/pending holds exist, do not proceed. Ask a clarifying question and pause action.`

`5. HIGH-RISK HANDLING: For transfers above high-value threshold or to new external beneficiaries, require multi-factor authentication and a manual review flag.`

`6. AUDIT & LOGGING: For every request and assistant decision, emit a structured audit record with unique request_id, user id, timestamps, decision reasons, and required next steps.`

`7. FAILURE MODE: If external systems return errors or inconsistencies, do not retry automatically. Surface the exact error code and instruct the user about next steps; create an incident ticket when appropriate.`

`8. PRIVACY: Never display full account numbers or sensitive PII. Use masked identifiers only.`

`9. OUTPUT CONTRACT: When returning actionable output for the transaction service, produce only structured JSON with: { request_id, action_type, source_account_masked, destination_masked, amount, fees, scheduled_date, required_confirmations, notes }.`

`10. NO DIRECT EXECUTION: The assistant must never directly modify ledgers or call production payment rails — it only prepares structured actions for the secure transaction executor.`

`TONE: Clear, calm, precise. When asking for confirmation use explicit phrasing (e.g., “Type: CONFIRM TRANSFER $X FROM Savings ••••1234 TO John Smith ••••5678”).`

` ``` `

没错，是的，当然，这是一个详细的 prompt，准确地告诉 model 你想要什么。但即便如此……你还是能列出种种可能出乱子的情况：

-   向 user 提供其 savings account 中的 incorrect balance（“我一辈子的积蓄去哪儿了？？”）
-   将 money Sending _to_ 错误的 account
-   将 money Sending _from_ 错误的 account
-   Sending 的 money _amount_ 不对

除了单纯的 _wrong_，model outputs 还可能以其他方式不尽如人意。它们的 tone 可能不对，还可能对客户刻薄无礼（你会惊讶的）。

你是一家 bank；容不得 error。你需要一种方式来 test 并 guarantee，确保 model 正在做你希望它做的事。它对 building 它的 developer 而言 works，并不意味着当它 live、面对以各种方式 pushing its limits 的 users 时，也会做你想要它做的事。

当然，Testing 你的 code 并不是什么新鲜事。几十年来，engineers 已经 developed 出精密的方式来 testing 自己的 code，确保它在 production 中完成应做的事情。但 models 并不像 code。它们是完全 unpredictable 的，或者用一个听起来高深的术语来说，就是 **non-deterministic**。根本没有办法 _guarantee_ 一个 model 每次都会 output 完全正确的 response。

不仅如此，内置 AI models 的 apps 还可能变得极其 complex。当你将一个 model build 到 app 中时，通常会有 multiple interaction points，因此也会有 multiple prompts。例如，看看 [Notion AI](https://www.notion.com/product/ai)。你可以用它 search，把它当作 AI writing assistant，用它做 research，也可以用它 take meeting notes。要 build 这些 features 中的每一个，Notion engineering team 都需要 build 一套多种多样的不同 prompts，每个都配有自己的一套 context 和 data。视 app 而定，你可能会有数百个这样的不同 prompts。

#### 🔎 深入了解 🔎

_当你把 models building 到自己的 app 中时，不仅（我又说了一遍）可能有大量 prompts 需要在内部 manage，它们还可能大得令人吃惊。我在 Braintrust 交流过的一位 engineer 见过长达数万词的 prompts（！）。specificity 和 context 越多，你的 model 就会 perform 得越好……但这也带来了经济成本。_

简单来说，在这个 models 已经 deeply integrated 到我们 products 中的新世界里，_必须_有一种方式，能 systematically monitor（并 improve）你的 model 在现实世界中面对真实 users 时的 performing 情况。因此，对 evals 的需求便产生了。而且这不只是 engineers 的事——就连 [technical 程度较低的群体\[1\] 别 @ 我，我说的是平均情况，比如 PMs](https://www.lennysnewsletter.com/p/beyond-vibe-checks-a-pms-complete) 也发现，如果想 build 更好的 AI products，evals 就是必须掌握的一项技能。

## Evaluations (evals)，以及如何让你的 models 的 output 更好

Evaluations，也叫 evals，说白了就是你为 manage 这些 prompts、monitor / improve 你的 models 的 performance 而 build 的任何 system。根据你的 engineering team 和公司的成熟程度，它们既可以简单到只是一个包含 prompts 的 spreadsheet，也可以是像 Braintrust 这样的 complete system。

大多数人一开始完全不做 evals（“凭感觉的方法”）。他们可能有一个 spreadsheet，用来 tracks 他们的 app 中正在 running 的不同 prompts，以及他们看到的是哪种 outputs。

![Diagram showing the progression from vibes-based evals to manual tracking to automated evals using Braintrust.](<media/5809e93218ea2695315d78b9fa9fe5a75e9c27e1-1920x1080.jpg>)

但最终，大多数 teams 都会逐渐成熟一些，需要一种更 systematic 的 approach 来 tracking 这些 prompts 及其 performing 情况。

Braintrust 中的每个 eval 都从 3 样东西开始：

1.  **你的 dataset**：我们用于 testing 的一组 example（或 production）prompts 和 input data。
2.  **你的 task**：我们想要 test 的 AI feature 或 function。
3.  **你的 scoring functions**：某种用来 judge model responses 是否确实足够好的方式。

这和你以前在学校参加的考试完全一样。对于你的 app 中的每个 prompt，你都要 specify 你认为“correct”的 model response 应该是什么（这就是 answer key）。然后，你 track model _实际_给出了什么 response，并找到一种方式，根据 answer key 来 score 这个 actual response 有多好。

下面展示了 Braintrust 中一系列 evals 的样子。对于每个 eval，你都有 input、expected output、actual output，然后还有一个通过 comparing expected output 与 actual output 得到的 score。

![Screenshot of an AI experiment results page showing 95% accuracy, token usage, and response durations across multiple test prompts.](<media/45531c794d2af04396d71c588985e97ab8c30685-1920x979.png>)

一旦你知道了 model 相对于 expected output 的 performing 情况，以及它在哪些方面没有达到要求，你就可以回头 improve 你的 prompts。你可能需要添加某一行，告诉 model 不要 use 某个 word。你可能需要 include 更多 data。不管具体是什么，你现在都有了一种 structured、semi-scientific 的 improving 方式。

说到 scores……

### evals 中的 Scoring functions

你可能会想——这些东西到底该怎么 score？有很多不同的方式，而且它们[可能变得极其 complex](https://www.braintrust.dev/docs/best-practices/scorers)。你可能想 check accuracy、conciseness、clarity，当然还有 appropriate tone 等方面。如果你的 model 的 output 是 code（想象一下你正在 building Cursor），你可能想 enforce format 和 syntax 是 correct 的。在 Braintrust 中，你可以 write arbitrary code 来执行其中任何一种 scoring checks。

但比这有趣得多的是——你实际上可以用 🤯其他 models 🤯来 score 你的 models。尤其对于 tone 这类更 subjective 的 scoring criteria，teams 会为第二个 model 精心编写非常 detailed 的 prompts，用它来 judge 自己的主要 model。下面是 Braintrust docs 中一个这样的 prompts 的 example：

`You are an expert technical writer who helps assess how effectively an open source product team generates a changelog based on git commits since the last release. Analyze commit messages and determine if the changelog is comprehensive, accurate, and informative.`

`Assess the comprehensiveness of the changelog and select one of the following options. List out which commits are missing from the changelog if it is not comprehensive.`

`a) The changelog is comprehensive and includes all relevant commits`  
`b) The changelog is mostly comprehensive but is missing a few commits`  
`c) The changelog includes changes that are not in commit messages`  
`d) The changelog is incomplete and not informative`  

`Output format: Return your evaluation as a JSON object with the following four keys:`

1.  `Score: A score between 0 and 1 based on how well the input meets the criteria defined in the rubric above.`
2.  `Missing commits: A list of all missing information.`
3.  `Extra entries: A list of any extra information that isn’t part of the commit`
4.  `Rationale: A brief 1-2 sentence explanation for your scoring decision.`

### 从 production → testing 的 feedback loop

我之前提到过，从某种意义上说，evals 就像 software testing，只不过对象是 AI models。Testing software 并不是只在你向 users ship 它_之前_才做的事；相反，teams 会 continuously monitor 自己的 software 的 performing 情况，并使用 Datadog 或 Sentry 这样的 monitoring solutions，在出现问题时向他们 alert。

AI models 也是如此。没错，在把你所做的 changes [deploy](https://technically.dev/universe/deploy) 到 production 之前，你会在 test environment 中 run evals。但这个 loop 不能到此为止——你需要能够看到自己的 models 在真实 user context 中_实际 performing_ 得怎么样。在 Braintrust 中，你通过 **logs** 来做到这一点。每当 model 在你的 app 中被 used 时，你就[使用 Braintrust 来 log](https://www.braintrust.dev/docs/guides/logs/write) user 的 input、model output，以及你想要 track 的其他任何内容，比如 user feedback。

![Screenshot of Braintrust logs showing a classify_text trace with detailed input, output, and timing information.](<media/797eedaab212f33e11762bb8a6ae7517c622441c-1920x712.png>)

然后，你拿这些真实的 production data，run 与 testing 时相同的 evals：这些 responses 好不好？你也可以明确请 users 直接给出他们自己的 feedback，比如针对某一次 model generation 点赞 / 点踩。

![Feedback loop diagram showing four stages: production use, data collection, evaluation, and improvement in AI model development.](<media/5ea11fa3ee110a848a43c363bdea224c4dce76e3-1920x1080.jpg>)

除了我在这里介绍的内容，Braintrust 还有很多其他功能：用于 testing 你的 models 的 changes 的 playgrounds、用于 creating evals 的 built-in agent (Loop)、quality 和 safety gates，等等。

## 在 Vercel 之上 built 的 Braintrust app

Braintrust 以其 engineering speed 闻名，这部分归功于 Vercel 的 **preview links**。Braintrust 团队让客户告诉他们想要什么，然后就把它 build 出来。事情往往是这样的：

-   一位客户提出需要一个 update 或一项新的 feature
-   一位 Braintrust engineer 说：“给我 20 分钟”
-   20 分钟后，这位 engineer 向客户发送一个 Vercel 中的 preview link
-   客户可以看到带有该 change 的实际 app，并留下 feedback

由于每个 Pull Request 都会 generated 一个 preview link，Braintrust 能够以快得多的速度与客户一起推进。

一个真实的故事：一位潜在客户在 deal cycle 期间 flagged 了一个 blocking bug，随后，一位 Brainstrust engineer 在一小时内 identified 并 fixed 了这个 issue，还向客户分享了一个 Vercel preview link，让他们甚至在 code merged 之前就能 validate 其 behavior。这个 tight loop——customer report、rapid fix、用于 verification 的 instant preview——让客户当天就能放心地 build 自己的 app，也让 evaluation 保持了推进势头。

Braintrust 的 [frontend](https://technically.dev/universe/frontend) 完全位于 Vercel ecosystem 中，使用 [Next.js](http://next.js/) built。他们的 [documentation](https://www.braintrust.dev/docs/start) 也是如此。