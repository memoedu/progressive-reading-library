Review（回顾）

_这是一个系列的第 2 篇文章，介绍我用于开展和思考 research 的 framework。_[_从这里开始_](https://www.alignmentforum.org/s/5GT3yoYM9gRmMEKqL/p/hjMy4ZxS5ogA9cTYK)_。_

在详细介绍 research process 的每个 stage 具体该做什么之前，值得先思考贯穿整个 process、至关重要的那些关键 mindsets，以及它们在每个 stage 应当如何体现。

我认为最重要的 mindsets 是：

-   _**Truth-seeking**_：通常，许多 research insights 都会是 false——找到 truth 很难。仅仅知道这一点还不够，**你必须主动投入努力，保持 skeptical 并 resist bias**，否则你的 research 就可能毫无价值。
-   _**Prioritisation**_：你的时间有限，而可能采取的 actions _非常多_。**你的 project 的成败将取决于你能否选出好的 actions。**
-   _**Moving fast**_：你的时间有限，要做的事却很多。这不只是指“逼自己再快一点”——**有很多方法可以 eliminate inefficiency，而不 sacrificing quality**。
    -   尤其是，你必须**学会在不知道下一步怎样才“correct”的情况下采取行动**，并避免 analysis paralysis。

**提醒**：在这些 mindsets 中，哪怕只在一个方面接近完美都极其困难，更不用说三个方面了。我试图描述一种值得追求的理想，但你应该现实地看待自己会犯多少错误——我在其中任何一个方面都远远没有达到理想！**请把这篇文章理解为一份值得追求的理想清单，而不是因为没能做到就责备自己的理由。**

## Truth Seeking（求真）

我们开展 research 的最终 goal，是揭示 domain of interest 中实际发生的事情背后的 truth。无论我喜欢与否，truth 都存在；成为一名好的 researcher，就意味着无论如何都要 understanding 它。

-   这_听起来_很显然。谁不喜欢 truth 呢？读到这一节时，很容易觉得它显而易见，于是略过，继续往下读。但在实践中，这极难做到。
    -   我们有[许多 biases](https://en.wikipedia.org/wiki/List_of_cognitive_biases)，它们妨碍我们找到 truth
    -   从自身的感受来看，Insufficient skepticism 并不_觉得_像是 insufficient skepticism。它只让人觉得自己正在开展 research。
-   这意味着，**你必须不断主动投入努力，确保你的 results 是 robust**。这**必须被 integrated 为你的 research process 的一部分**——如果你没有这样做，你的 results 就很可能是胡扯。
    -   “[只要更努力地保持 skeptical](https://www.neelnanda.io/blog/mini-blog-post-6-stop-pressing-the-try-harder-button)”在 empirically 看来是一种相当 ineffective 的 strategy
    -   我否定一篇 paper 最常见的原因之一，是我发现作者的 observations 有一个 simple 而平淡无奇的 explanation，但他们没有对此进行 test——这往往使 results 基本上毫无价值。
        -   我估计，至少 50% 的 papers 因为 insufficient skepticism 而基本上毫无用处

**主动投入努力究竟意味着什么**？

这在不同的 stages 会有不同的表现形式：

-   对于 exploration，关键的 failure mode 是**思考 hypotheses 时不够 creative**，执着于一两个 ideas，从而错过实际发生的事情。
    -   不要一有 plausible hypothesis 就急着进入 understanding stage——还有没有 unexplained anomalies？能否先做更多 experiments，以 gain 更多 surface area？还有哪些 hypotheses 能 explain 你的 results？诸如此类
    -   standard hypothesis testing framework 在这里可能是 misleading，因为它有一个 implicit frame，即能够列出所有 hypotheses。但实际上，**你的 probability mass 通常大部分都应该放在“我还没想到的某件事”上**
        -   你应该定期跳出来，从更广的视角为你的 observations 寻找 alternative hypotheses。向另一位 researcher，尤其是 mentor 请教，是获取视角的好办法；向 LLMs 请教的成本很低，也可能很 effective。
        -   话虽如此，我仍然经常觉得，在开展 research 时以 Bayesian 方式思考很有帮助——如果我有两个 hypotheses，那么某项 evidence 在各自的 hypothesis 下有多 likely，我又应该如何 update？Exploration 经常会找到零散的 inconclusive evidence，而将它们妥善 integrating 起来是一项需要掌握的技能。
    -   **如果你最后在一小段时间里相信了 false 的东西，也不算太糟**，关键是 move fast，并 reflexively 尝试 falsify 你形成的任何 beliefs，以免陷入基于 false premises 的死胡同。这意味着，investigate case studies 和 qualitative data 完全没有问题，例如深入探究一个 single prompt。
        -   如果你在 per unit time 内获得大量（diverse）information，你就会注意到任何问题。
    -   **如果你**_**过于**_ **skeptical**，不让自己 explore 那些 promising 但 unproven 的 hypotheses 的 implications，**这也会是个问题**，因为这对于 designing 好的 experiments 至关重要
-   对于 understanding，你需要 careful 且 precise 地看待**你的 experiments** _**实际上**_ **向你 show 了什么**、你的 results 的 **alternative explanations**、你的 **experiments 在 conceptual level 上是否 make sense**，等等。
    -   在这里，Bayesian frame 往往很有帮助。通常没必要为一切都赋予 explicit numbers，但它提醒我问：“**这个 observation 在 hypothesis A 还是 B 下**_**更**_ **likely**”，而不只是问它是否被我最喜欢的 hypothesis 所 predicted
    -   在 exploration 中，稍微偏向 qualitative 和 case study focused 是可以的，但在这里，你需要更加 quantitative。如果你必须做 **qualitative case studies**，就对 **randomly sampled 的东西**做（或者，如果你的 sampling space 很 small，至少用几个 examples） )因为不自觉地 cherry-pick 实在是_太_容易了
        -   唯一的例外是，你的 hypothesis 是“there exists at least one example of phenomenon X”，例如“[我们 found multidimensional SAE latents](https://arxiv.org/abs/2405.14860)”。
-   对于 distillation，除了上述各点，重要的是**避免受到诱惑，去 choosing 一个看起来好看的 narrative**，而不是用最好的方式 communicate truth。
    -   例如，[**publishing**](https://arxiv.org/abs/2502.16681) [**negative**](https://arxiv.org/abs/2410.19278) [**results**](https://www.alignmentforum.org/posts/4uXCAJNuPKtKBsi28/negative-results-for-saes-on-downstream-tasks)（发表负面结果）
        -   尽管向_自己_承认我的 results 是 negative，在情感上可能很难，但 mechanistic interpretability 有一种健康的文化，而且**我 publishing negative results 后收到的全都是 positive feedback**。
    -   例如，**exaggerating results**，或陈述一个 **overconfident narrative**，让它显得更 publishable。
        -   我觉得，一篇 paper 是否在这样做相当容易看出来——通常，你应该更在意给一个 field 中更有经验的 researchers 留下好印象，而他们恰恰最不可能被这种做法蒙骗！所以，我甚至不认为这是一种好的自利 strategy。
    -   例如，**不 acknowledging 和 discussing 关键 limitations。**
        -   如果我注意到一篇 paper 中有一个它既没有 addressed、也没有 acknowledged 的关键 limitation，我对这篇 paper 的评价就会低得多。
        -   如果一篇 paper 会 discusses limitations，并 provides 一个 nuanced partial rebuttal，我就会对它有好评价。

## Prioritisation（优先级排序）

归根结底，时间是有限的。在做 research 时，你可以采取的 actions 所构成的 space 很广，而且是 open ended 的，其中一些远比另一些更有价值。**一个 failed research project 与一个出色的 research project 之间的 difference，往往在于 prioritisation skill。** 改善 prioritisation，是我作为 mentor 所提供的价值的关键来源之一

-   从根本上说，**good prioritisation 就是心中有一个 clear goal（north star）。**
    -   你需要对不同 actions 能在多大程度上 achieve 这个 goal 有 **good judgement**
        -   你需要**真正腾出时间**，思考 actions 能在多大程度上 achieve 这个 goal！
    -   必要时，你需要对 dropping 那些 less promising directions **毫不留情**。
        -   但要 **beware switching costs**——如果你一直 switch，却没有好好 exploring 任何东西，你就什么也学不到！
-   每个 stage 的 goals 是：
    -   _Ideation:_ **Choose 一个 fruitful problem**
    -   _Exploration_：**Gain 关于这个 problem 的 information 和 surface area**
    -   _Understanding_：**Find 足够的 evidence，让** _**你**_ **对一些 key hypotheses 信服**
    -   _Distillation_：**将你的 research Distill 成 concise、well-supported truth，并将其 communicate 给全世界。**
-   要擅长 prioritisation 相当困难，而且需要 good research taste，而培养它需要很多时间。但**只要你愿意尝试，往往就能找到可以改进的 basic mistakes 和 low-hanging fruit。**
    -   第一步只是腾出时间，停下来问自己：“**我认可自己正在做的事吗？我是否可以做更好的事**？”
        -   这个建议可能显得显而易见，但付诸实践却比看起来难得多！你需要定期的提醒。 **往往很容易就能想到一个更好的 idea，但默认情况下，没有什么会提醒你去思考。**
    -   我喜欢**明确写下 goals，并定期检查**它们是否正在 achieved——这听起来显而易见，但问问人们，他们是否正在做最有利于 project goals 的事，其效果会让你吃惊。我按 3 个 tiers 来思考 goals：
        -   Goal：这个 project 的整体 north star 是什么？（通常以 months 衡量）
        -   Sub-goal：我目前负责的这部分 project 正在朝什么方向努力（以 weeks 衡量）
        -   Objective：我眼下想要达到的 concrete short-term outcome 是什么（以 days 衡量，例如 1 week）
    -   我建议**真正写一份 plan**，并 **estimate 每个 step 需要多长时间**，至少要为你当前所处的 research stage 这样做。
        -   你不必过分认真地对待它，而且你完全会有大量偏离。
        -   但**它会迫使你想透这个 project**，注意到可以向别人请教的 uncertainties，并质疑其中一些部分是否真的有必要用来 achieve 你的 goals。
        -   这对 understanding 和 distillation 最重要，不过对 exploration 也_可能_有用
        -   **如果你觉得卡住了，**[**设一个 5 minute timer**](https://www.neelnanda.io/blog/post-28-on-creativity-the-joys-of-5-minute-timers)，然后 brainstorm 你可以做的事情！
        -   我通常不会在这上面花超过几个小时
            -   除非你有一位能提供 high quality feedback 的 mentor——那这就是征求其建议的绝佳方式！
            -   但即便如此，也尽管偏离——mentors 通常有 good research _priors_，但你对自己这个 specific problem 的了解比他们多得多，这可能就足以让你作出比一位资历很深的 researcher 还要好的 decisions
-   **你需要在许多不同的 layers of abstraction 上 prioritise**，从决定何时结束一个 experiment 并继续前进，到决定先 test 哪个 hypothesis，再到决定何时放弃 testing 一个 hypothesis，转而 pivot 到其他事情上（或者直接回到 exploration）
-   **Prioritising 和 executing 是不同的 mental modes，不应同时进行**。把它们分开，既腾出时间定期 reflect，也腾出时间专注下来 execute 一份 plan，而不必为它是否是最好的 plan 而焦虑
    -   具体建议：按一个 schedule 工作，定期（理想情况下每天至少一次，每周至少一次进行较长时间的 reflection）退后一步，从整体上 check 你正在做的是否是你的 highest priority。例如，用 pomodoros 来工作
    -   **进行** [**weekly review**](https://www.neelnanda.io/blog/39-reflection) **可能极其有用**——在这个时候，你退后一步，从整体上检查事情的进展、当前存在的问题等。一些有用的提示问题是：
        -   我眼下的 goal 是什么？
        -   我朝这个 goal 取得了什么 progress？
        -   最近什么事情耗费的时间最多？
        -   什么 blocked 了我？
        -   我犯了什么 mistakes？我可以怎样 systematically change 自己的 approach，让它以后不再发生？
        -   我目前对什么感到 confused？
        -   我是不是遗漏了什么？
-   参见 Jacob Steinhardt [关于 research prioritisation 的精彩 blog post](https://cs.stanford.edu/~jsteinhardt/ResearchasaStochasticDecisionProcess.html)。
-   **提醒**：不同的人需要听到不同的建议！（这是撰写公开建议时永远存在的问题……）有些人陷在 rabbit holes 里，需要更善于放下并继续前进。另一些人则陷入 analysis paralysis，从不做_任何事_，因为他们一直在等待那个（并不存在的）完美机会。
    -   **真正的 prioritisation 在于谨慎地 balance exploration 与 exploitation**。
    -   你大概知道自己更倾向于哪种 failure mode。**请关注与你相关的建议，忽略其余部分**！

## Moving Fast（快速推进）

一般而言，采取行动的一个核心方面就是能够 move fast。Researchers 在 productive output 的 rate 上差别很大，而最优秀的人能达到很高的水平——这是我在 potential hires 身上非常看重的一点。

这不只是长时间工作或偷工减料的问题——**拥有 fast feedback loops**、在适当的时候 **noticing 和 fixing inefficiency**，以及**能够在适当的时候采取行动或 reflect**，都需要很多 skill。从某些方面说，这只是审视 prioritisation 的另一个视角。

-   **Tight feedback loops 至关重要**：做 research 时，需要 track 的一个关键事项就是你的 feedback loops。
    -   **Definition**：一个 **feedback loop** 是从产生 experiment idea 到获得 results 的过程。Tight feedback loops 指的是这一过程所需时间很短。
    -   如果你能让自己的 feedback loops 尽可能 tight，就会对你的 research velocity 产生巨大的影响，而且**这是一个很重要的 priority**。
        -   这是因为，你通常在开始一个 project 时感到 confused，而**你需要反复从 reality 获得 feedback，才能 understand 究竟发生了什么**。这本身就需要一系列无法 parallelised 的 feedback loops，因此你希望它们尽可能短。
        -   这是 mech interp 相对于 ML 其他 fields 的一大优势——我们能够拥有短得多的 feedback loops。
    -   我经常觉得有帮助的一种 mindset，是一种根深蒂固的急切感，以及**觉得某件事应该可以做得更快的感觉**。有时我只是需要接受它确实要花一段时间，但往往存在更好的办法，或者至少有办法缩减一些事情。
    -   **在 notebook 中 Coding 真是救星**（例如 Jupyter、VS Code Interactive Mode 或 Colab）
    -   在 mech interp 中实现 tight feedback loops 的一些技巧：
        -   把你的 data 放在 data frame 中，而不是放在像 Weights and Biases 这样 rigid 的 plotting framework 中，可以让你迅速尝试 arbitrary visualizations。
        -   在你能用的 smallest model 上进行 De-risking，例如先 writing code 并在 small model 上 testing，然后再在你真正感兴趣的 model 上 testing。
        -   用相当少量的 data 来 Train，只为 verify 你是否看到了 signs of life。
        -   有时确实存在 irreducible length，例如你需要 train 一个 model/SAE，而这要花一段时间，但你通常仍可以做些事情——用更少的 data 来 train，设置能让你 fail fast 的 evals，等等。
-   **Good tooling 能 accelerates 一切**。所有 stages 都受益于 **flexible exploration tools**（例如 interactive notebooks、TransformerLens 或 nnsight 这样的 libraries）、用于 running experiments 的 efficient infrastructure，以及有帮助的 utilities（例如 plotting functions、data loaders）。
    -   Flexible tooling 通过缩短从任意一个 creative experiment idea 到 results 之间的时间，来 tightens feedback loops，即便它对于任何一个给定 idea 而言可能 less efficient。
    -   这种 balance 会变化：早期需要更多 flexibility，后期更多 optimization/robustness 则可能有用，例如在 distillation stage，write 一个 library，让某种经常发生的 specific fine-tuning run 变得非常容易执行，就可能是合理的
-   由此得到的一个 corollary 是：**你应该（经常）先做 fast experiments**。做一个 quick and dirty experiment，以获得一些 preliminary signs of life，远比做一个极其漫长而 expensive、虽然能 produce conclusive data 却要等上几周工作的 experiment 要好。
    -   现实地说，你应该按 information gain per unit time 来 prioritising。
    -   这在 exploration 中尤其重要，因为此时很难清楚判断哪些 experiments 最有用，而 estimating 它们的 tractability 则相当容易。在 distilling 时，你可能已经知道得足够多，可以放心 implementing 一个 long running 但 conclusive 的 experiment。
-   **Audit 你的时间**。谈论 speed 和 moving fast 的重要性当然很好，但你究竟如何在实践中做到呢？一个可能有帮助的办法，是 log 你如何使用时间，然后对此进行 reflect，并思考下次可以怎样更快。
    -   例如，你可以使用 [Toggl](https://toggl.com/) 这样的 tool，粗略 track 自己每天在做什么，然后回顾每件事花了多长时间，问自己：“**我本来可以怎样更快地完成这件事**？这样使用我的时间合适吗？”
        -   往往 fix inefficiencies 很容易，困难的是 noticing 它们——例如，为常见而烦琐的 task 制作一个 util function，或者注意到哪些事情可以由 LLM 来 automate。
    -   注意：回头看时，因为浪费时间而深感内疚，_并不_ productive。**没有人是完美的，你也总会浪费时间**。我所提倡的是保持这样一种 mindset：**乐观地相信自己下次能够做得更好**。
-   **Fail fast**。最大的 time sinks 之一，就是**向一个 failed research direction 投入数周到数月的努力**。因此，你要问自己的一个关键问题是：如果这个 direction 注定行不通，我怎样才能尽人所能地最快 discover 这一点？
    -   我经常尝试想透：在 understanding stage，我关心的一个 hypothesis 会作出什么样的 confident predictions；或者在 exploration stage，究竟是什么 fundamental assumptions 让我认为自己的 domain 有意思；然后想出我能想到的 quickest and dirtiest experiments，来 test 这些。
        -   做几个 quick and dirty experiments，从不同 angles 入手，让自己有机会 fail fast，往往远比把大量努力投入一个 experiment 要好。
-   **你是不是 moving 得** _**太**_ **fast 了？** 这是对“努力 move fast”这一建议很自然的反驳。例如，人很容易以 speed 为名而马虎行事，引入许多 bugs，从长远来看反而耗费时间。
    -   这很难 balance，我主要建议你先 exploring，看看情况如何。但除了“当下更努力地逼自己加把劲”之外，往往_确实_还有些办法能让你更快，又没有这些 trade-offs，例如选择合适的 experiments 来 run。
    -   **确保你仍然定期花时间思考和 reflect，而不是觉得自己必须不断 produce results**

### 在 uncertainty 下 Taking action

尝试 move fast 时，一个值得强调的困难是，做 research 时可能的下一步有_很多_。而且，要 predict 它们会如何发展相当困难。Prioritisation 仍然至关重要，但这意味着它也很难，而且**你会对最佳下一步高度 uncertain**。一个至关重要的 mindset 是，**即使如此 uncertain，也依然能够采取行动。**

-   作为一名前 pure mathematician，我在这方面颇为挣扎——我怀念以 pure、universal truth 为基础做事的感觉！但这是可以学会的
-   归根结底，你只需要在情感上接受，你无法知道下一步该做什么的“正确”答案——**实际上，根本不存在所谓的正确答案**。
    -   理想的做法是，努力仔细 evaluate 极其 noisy 的 evidence，对下一步该做什么作出 best guess，并据此行动，同时也要有足够的自我觉察，能在它似乎不再是最佳行动时注意到这一点。这种 balance 很难实现，但如果你能做到，就会非常有用。
-   尤其是在你刚起步时，这件事的风险可以很低：**你做任何事情的 value 都由 learning value 所 dominated**！如果你作出糟糕的 decisions，你就会从中学习，下次可以做得更好，所以很难真的得到糟糕的 outcome。

_接下来：_[_本系列第 3 篇_](https://www.alignmentforum.org/posts/Ldrss6o3tiKT6NdMm/my-research-process-understanding-and-cultivating-research)_，讨论如何 understanding 和 cultivating research taste_