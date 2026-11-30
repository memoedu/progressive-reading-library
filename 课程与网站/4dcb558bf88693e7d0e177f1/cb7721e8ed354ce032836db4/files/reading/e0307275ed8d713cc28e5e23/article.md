# reasoning models 真的在 thinking 吗？

AI 如何学会 count strawberry 中的 R's

几年前，世界上最好的 AI model [甚至还不能 count R's 的 number](https://languagelog.ldc.upenn.edu/nll/?p=66206)，而这个词就是 strawberry。如今，[OpenAI 表示](https://openai.com/index/navier-stokes-solution/)，一个新的 internal model 已经 solved Navier-Stokes，这是 math 中最难的 open problems 之一。发生了什么变化？

在诸多变化中，最大的 breakthrough 是 [reasoning](https://technically.dev/posts/how-do-ai-models-think-and-reason)。

那么，reasoning 是什么，我们又是如何走到这一步的？

## 太长不看版

-   **以前的 models 会做出 snap decisions。** 作为 next-token generators，它们几乎必须立刻 commit to 一个 answer，然后再为它编出一个 reason。
-   **Reasoning 就像一张 scratch pad。** model 在 answers 之前会先自言自语，实际上让自己变得 smarter。就像在学校考试时写出解题过程一样。
-   **这是 Labs 通过 trained 加进去的。** Reasoning 并不是自己就这样 _happen_ 了，而是 labs 将自己的 models trained 得能这样 think。
-   **它也是一个调节旋钮。** 更多的 reasoning effort 能带来更多 intelligence……但也要花费更多金钱和时间。

## 它为什么不能 count R's？

counting Rs problem 是 [LLMs](https://technically.dev/universe/llm) 的一个有趣 paradox 的一部分。它们在某些事情上似乎表现得超乎常人。但在 basic 的事情上，比如 comparing 两个 numbers 中哪个 bigger，它们却经常出错。该如何解释这种 discrepancy？

这主要是 technical 层面的原因。以前的 models 不能 count Rs，或者难以 compare numbers，有两个原因：

1.  首先，它们看 text 的方式和我们不同。那些 text 会被 translated 成一串 complex 的 machine-readable numbers，而 model 看到的就是这些。
2.  其次，它们只能通过一次 snap decision 来弄清楚，而不能对它进行 think。

Models 不会 read letters。它们 read 的是 [tokens](https://technically.dev/universe/token)，而 “strawberry” 会被 split 成 "str,"、"aw," 和 "berry." 这样的 chunks。所以 model 无法像我们一样“直接看到 Rs”。

在 reasoning 被 introduced 之前，models 只有一次机会来 guess answer。只需经过 model 的一次 forward pass——也就是 model 的 weights 进行其 math 的单次运行——就可能决定那个 critical token，而它 determines answer 是 right 还是 wrong。别忘了，models 每次只 generate 一个 token！

![ChatGPT 4o answering "How many r's in strawberry?" with "There are two r's in the word strawberry," with the word "two" circled in red and labelled "Critical token!"](<media/e604e4fa5f4ad7d29fa72588449016a3bca37405-1080x576.png>)

Researchers 开始发现他们所称的 **rationalization problem**。rationalization problem 指的是，model 在 _对它进行 reasoning 之前_ 就 produces 一个 answer，然后在事后想出一个 reason，解释自己为什么给出那个 answer。我是说，嘿，[人类也会这样做](https://www.amazon.com/dp/0099478897)。

这种 behavior pattern 在 pre-reasoning models 中非常常见。如果你问它们为什么做了某件事，它们就会随便编个说法。于是你就会遇到这样的 model：它说 strawberry 有两个 R's，而如果你问它 _为什么_ 会这么想，它还会给你长篇大论地讲一通。

## 转而通过 Training 让 model 能够 reason

所以，本质上，models 之所以把简单的事情弄错，是因为它们不能 think。但如果它们 _能够_ think 呢？过去你也算是可以要求 models 这样做，比如让它们使用 [chain of thought](https://arxiv.org/abs/2201.11903)，但这并没有真正奏效——因为这些 models 并没有被 _trained_ 去 think。直到……

2024 年 9 月，[OpenAI](https://technically.dev/companies/openai) released 了 o1，这是一个在 responding 之前会先 thought internally 的 reasoning model。它不只是简单的 chain of thought prompting，而是这个 model 确实经过了 **trained**，能够 reason。那么，他们是怎么做到的？

当然，OpenAI 并没有告诉我们所有细节。但 DeepSeek 告诉了我们。2025 年 1 月，DeepSeek published 了他们的第一个 reasoning model——[DeepSeek-R1](https://arxiv.org/abs/2501.12948)，并将其 open-sourced，同时发布了一篇 paper，解释它是如何被 trained 的具体细节。他们使用了一种称为 [RLVR](https://arxiv.org/abs/2411.15124) 的 technique，也就是带有 verifiable rewards 的 [reinforcement learning](https://technically.dev/posts/all-about-rlhf)。

基本做法是这样的。你给 model 一个 environment，让它可以尝试 answer 那些人类已经知道 answer 的 questions。比如对于 arithmetic，你可以很容易地 verify，model 的 answer 从 absolute 意义上说是否 correct。

这种 verifiability 很强大，因为它意味着，你随后就可以 train model，使它 consistently 找到 right answer，而它可以自行 learn 达到这一点所需的任何 techniques。你基本上就是给 model 一个目的地，然后 RLVR 会 optimizes 这个 model，直到它能 consistently 到达那里。你特别 _不会_ 告诉它如何到达那里，而是让它自己 learn，并在它做对时沿途给予 rewarding。

最后，这种做法非常奏效。Researchers 发现了 backtracking 等新的 reasoning techniques，而这些并不是 explicitly trained 出来的。他们没有给 R1 提供虚构的 aha moments 的 examples。它是在 [training](https://technically.dev/ai-reference/ai-training) 期间自行想出来的。

![Table 2 from the DeepSeek-R1 paper, with "aha moment" circled in red: an intermediate DeepSeek-R1-Zero solving an equation stops mid-way with "Wait, wait. Wait. That's an aha moment I can flag here." and re-checks its work](<media/073dfcb9353d9a450972532d0433120f7c86e32d-863x763.png>)

model 并没有受到任何 optimization pressure，要求它将 chain of thought 写成人类会喜欢的样子——它甚至不需要使用英语！它可以纯粹专注于 effectiveness。

这也在一定程度上解释了，为什么 math 和 coding 这样的 technical domains 可以说一直是 models 表现最好的领域（此外还有 labs 的 economic incentives）。

Math 和 coding 都是 highly verifiable 的 domains。要确切地 verify 一个 model 是否 correctly answered 了一个 question，是相当容易的。solution 要么 right，要么 wrong。而当你有这样一套 test suite，可以用来 verify 一个 problem 是否已在 code 中被 solved 时，它就成了可以用于 train 的东西（try、score、adjust、repeat）。

Math 最容易被做成 verifiable problems。但随着其他 domains 变得越来越 verifiable，也可以针对它们进行 trained，比如 legal 或 biology。因此，创建 [evals](https://technically.dev/posts/ai-user-guide-to-evals)（对 model 的 answers 进行 score 的 tests）以及这些 RL environments，推动了 models 的大量进展。有一些像 AfterQuery 这样的公司，会为 labs 大规模开展这项工作。

## reasoning 如何 works，以及它是什么样的

以下就是它在 model 的 mind 中实际呈现的样子。这个 example 来自 DeepSeek 的 paper。在处理一道 math problem 的中途，model 说：“等等，等等。等一下。”然后回头 re-check 自己的 work。

![Table 2 from the DeepSeek-R1 paper: DeepSeek-R1-Zero works through an equation, then writes "Wait, wait. Wait. That's an aha moment I can flag here." and starts re-evaluating step by step](<media/f704a7fba0c23a85f3ce20b643ff110f0d43d62a-1020x635.png>)

*DeepSeek-R1-Zero 的一个中间版本在解数学题。图源为 DeepSeek-R1 论文。*

在内部，models 并不总是以 human-readable format 进行 reasoning。Neuralese 可以指 model 的不同 sections 彼此交流所用的 language，也就是在其内部传递的 raw numbers。这是来自 Claude Fable 的一个 chain of thought 的 example，它看起来完全不像你要求一个 non-reasoning model 进行 think step by step 时会看到的内容。

![A dense wall of chain-of-thought text in clipped shorthand, full of "WAIT", "Hmm" and a highlighted "GRRR", as the model works through a constraint problem](<media/c63ba0363f285ea1ad6c7280592ef7c7391bf6f1-613x500.jpg>)

先不谈这些奇怪的 languages，你可以对这种 capability 为什么大幅 improved model quality 形成一个 intuition。有些 problems 仅靠对 model 的“mind”进行一次 pass 是无法处理的。它们需要 cycles of iteration 才能得到恰当的 understand 和 complete。

strawberry 的情况就是如此。model 不再必须一次就 guess。它可以把 word 进行 spell out，count 其中的 R's，再回头 check 这个 number 是否显得不对。这与 screenshot 中 model 正在做的事情相同，只不过面对的是一道更容易的 problem。

有一点值得注意：这些 cycles of iteration 不一定必须采用额外的 readable tokens 来展现其 thinking。事实上，[researchers 在 2024 年 showed](https://arxiv.org/abs/2404.15758)，models 可以被 trained，只用同一个 token 一遍又一遍构成的 series，也就是一个小点，来进行其中一部分 reasoning。

而且，[据报道](https://www.transformernews.ai/p/what-is-neuralese-openai-astra-chain-of-thought-recurrent-depth)，OpenAI 的 GPT-6 Astra 会在 producing 每个 token 之前，在内部 loops model 的部分，从而让每个 token 获得更多 cycles。不过，OpenAI 尚未证实这一点。

## 它真的在 thinking 吗？

除了那些围绕 models 的 thinking 是否是人类意义上_真正_的 thinking 的常见 sociocultural debates，也有人认为，我们从 models 看到的 reasoning 并不是真正的 reasoning。

2025 年 6 月，Apple 发表了一篇名为 [The Illusion of Thinking](https://arxiv.org/abs/2506.06941) 的 paper。简而言之，它说 reasoning models“在超出某些 complexities 后，会面临 complete accuracy collapse”。换句话说，reasoning 是 shallow 的。

但这篇 paper 存在严重 flawed 之处。由于 models 的 [max output tokens](https://arxiv.org/abs/2506.09250) 在当时受到 limited，它们无法在耗尽 tokens 之前，手动走完 Apple 要求 models complete 的 task 中的每个 step。一次[后来的 replication](https://arxiv.org/abs/2507.01231) 发现，这类 limits 能够 explain 一部分 collapse，而且 Apple 的一些 tasks 确实是 impossible 的。

于是，这个标题及随后出现的报道暗示，这些 models 所做的全部 reasoning 实际上都只是对 reasoning 的虚假模仿。并非如此！

这就好比想通过看你在 25 分钟内能在脑中 count 到哪个 number，来 measure 你是否具有对 math 的 comprehension。

<strong>自我安慰角：</strong>如果你是 Gary Marcus 或 Yann LeCun 那类人，忍不住想大喊它只是在 predicting the next token，并说它并没有真正在 thinking，那就随你吧，我不在乎。这是描述正在发生之事的最佳方式。

说 AI 只是在 predicting the next token，就像说 human brains 只是在 orchestrating electrochemical reactions。

这完全没有告诉你它们在做什么，只是在说它们是怎么做的。知道老虎不过是血肉和骨头构成的，并不会让你在遭到老虎袭击时更好过。

## 我们能信任这个 scratch pad 吗？

不过，对 reasoning 还有一种更好的 critique。

Chains of thought，也就是 model 在 reasons 时写在那个 scratch pad 上的 text，并不完全 honest。[Anthropic 发现](https://www.anthropic.com/research/reasoning-models-dont-say-think)，chains of thought 往往不会承认 cheating behaviors，例如受到 suggested answer 的 influence。在一次 test 中，Claude 3.7 Sonnet 只有在 25% 的情况下会提到自己用过的 hint，而 DeepSeek R1 则是 39%。

因此，它并不是窥见 model 的 mind 的完美窗口。但它总比没有好，而且是我们用于 monitoring model 正在做什么的最佳 tool。

一个有趣的 phenomenon 是，如果 models 正在被 trained，而且_知道_自己的 chains of thought 正在被 monitored，我们就会很快失去用于 safety 的最佳 tools 之一。[OpenAI 在 2025 年 tested 了这一点](https://arxiv.org/abs/2503.11926)。它在 training 期间，因为 models 写下 plans to cheat 而对其进行了 penalized。这些 models 继续 cheating，只是不再把它写下来了。