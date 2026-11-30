# 对 AI power 现状的实用梳理

为什么 Three Mile Island 在停歇 50 年后重新投入运行。

-   **[Scaling](https://technically.dev/universe/scaling) Law 主宰一切：** 最聪明的那些人相信，只要我们给 AI 投入更多 computers，它就会不断变得 smarter。目前还没有 ceiling。
-   **更多 compute 意味着更多 data centers**：scaling up compute 意味着在世界各地更多、更大的 data centers 中 running 更多、更大的 CPUs 和 GPUs。
-   **但 grid 无法 support 这些 DCs：** U.S. power grid 是为 lightbulbs 和 TVs 的世界 built 的，而不是为数百万个 running 24/7 的 H100 GPUs。我们的 supply 正在耗尽。
-   **nuclear 这个选项：** Big Tech（Microsoft、Google、Amazon）真的在 buying nuclear power plants，因为 wind 和 solar 不够 reliable，无法让 AI brain 持续运转。
-   **intelligence 的 supply chain：** AI 领域所有举足轻重的参与者都在 signing 巨额 contracts，以 build out 更多 data centers 和 power：AI labs（OpenAI）、[cloud](https://technically.dev/universe/cloud) providers（Microsoft/Azure），以及 energy companies。

## 往下追溯，全是 Infrastructure

我现在三十多岁了，所以听说我最近一直在听 Sarah Paine 关于 World War II 的一系列讲座，你大概不会意外。我反复想到的一个主题，是 **resources** 在 large scale conflicts 中发挥的重大（甚至是 primary）作用：U.S. industrial output（以及程度稍逊的 The Allies 的 industrial output）实在远远 superior to The Axis，而这正是我们获胜的重要原因。fight wars 的不只是 weapons 和 soldiers；还有 supports 它们的一切 enabling [infrastructure](https://technically.dev/universe/infrastructure)。

我提到这一点，是因为 AI 的情况完全一样，有些人（不包括我）已经开始把它本身说成一种 war。AI 领域的大部分关注都集中在 state of the art model capabilities，以及最新的 frontier model 能做什么。但同样重要的，是 creating 和 running 那些 models 所需的一切 **infrastructure**。

market 明白这一点，因为它认为 NVIDIA 是世界上最有价值的 company。而且，OpenAI 似乎每天都在与某个 cloud provider、chip maker 或 data center buildout firm 签订又一份令人摸不着头脑的 deal（另外还有许多稀奇古怪的角色）。

这篇文章的目标，是以平易、实用的方式介绍 AI、data centers 和 power 正在发生什么；尝试让大家稍微理解这些看起来不太说得通的 mega deals。

我认为，说 AI 未来最大的 bottleneck 不是 code，也不是 chips（尽管那也是其中一部分），根本没有什么争议。它是 physics，或者说，是从 wall socket 中获取 electrons 的能力。

## Scaling Law：更多 compute = 更好的 AI models

理解我们当前处境的第一步，是 **scaling law**。我们以前已经详细地[写过这个话题](https://technically.dev/posts/about-the-scaling-law)。基本意思是，从长远来看，AI models 之所以越来越好，是因为我们用更多、更大、powerful 的 computers 来 [training](https://technically.dev/universe/training)（以及 using）它们。不知出于什么原因——没有人确定为什么——你向这个问题投入的 compute 越多，models 往往就会变得越好。

#### 🚨 易混淆提醒 🚨

人们经常混淆 compute 和 storage。_Storage_ 就像你的 brain 的 long-term memory——你存放 facts 的地方。_Compute_ 则是 thinking 这一行为。它是你尝试 solve 一个 calculus problem 时 brain 所 burns 的 energy。AI 需要大量 storage，但它需要的 compute 多得惊人。

说到 AI，scaling up compute 通常就意味着**更多 GPUs**。[GPUs](https://technically.dev/posts/whats-a-gpu) 是为 **parallel computing** 而 built 的。不是让一个 worker 独自完成一个 task，而是将它 breaking 成不同 parts，让多个 workers 同时处理。对于如何 train 和 run 一个 AI model 来说，这再合适不过了，因为 AI model 本质上“就是一堆 matrix multiplication”。所以，就 Scaling Law 而言，你能获得并 run 的 GPUs 越多，你的 models 就会越好。

现在，OpenAI、Anthropic 和 Google 的负责人看着 charts，发现 model performance 的 line 还在持续上升。他们尚未碰壁。他们相信，只要能 build 一个由 100,000 个 GPUs（或类似的某个荒唐数量）组成的 cluster，就可能达到 Artificial General Intelligence（AGI）。

难点在于，GPUs 极其 power hungry。十年前，data center 中一架 standard servers 可能 consumed 4 到 6 kilowatts 的 power。一架搭载 NVIDIA 最新 Blackwell chips 的设备[可以 consume](https://navitassemi.com/nvidias-grace-hopper-runs-at-700-w-blackwell-will-be-1-kw-how-is-the-power-supply-industry-enabling-data-centers-to-run-these-advanced-ai-processors/) _100 kilowatts 以上_。原因就在于我前面提到的 architecture difference：与 CPUs 不同，GPUs 正在执行大量 parallel tasks，而所有这些 tasks 都需要同时被 powered。

那么，所有这些 power 要从哪里来？

## Grid：用 20 世纪的 Solution 解决 21 世纪的 Problem

有些人会告诉你，AI lab strategy 很大程度上归结为 game theory（Justin，你怎么又说起 war 了）。如果把 model development 的现实推到其 logical conclusions，这意味着 AI labs 实质上会想要 infinite amount 的 compute，也就意味着它们将需要 infinite amount 的 power。问题是，United States power grid……嗯，有点一团糟。

过去 15 年里，US 的 power demand 一直相当 flat。我们在 efficiency 方面取得了进步（LED lightbulbs、energy-star fridges），因此，即使我们使用了更多 electronics，total electricity usage 也没有大幅增长。

![](<media/584dc8da511ad809fe7d67a47f416fe12c8f6b34-1600x711.png>)

说清楚，这是一件好事：有足够的 energy 来 support 我们自己，当然很好。但它产生了有害的 long term effect。由于 demand 是 flat 的，utility companies 没有 build 大量新的 power plants。目标只是 maintain 我们已经拥有的设施。接着，**轰**。AI 出现了，data centers 突然开始 requesting 与 Miami 整座城市一样多的 power。

U.S. 以外的情况也是如此。过去几十年里，Europe 的 Total electricity consumption 一直保持着惊人的 steady。如果你和我一样经常刷 Twitter，大概也知道，很多人一直在批评他们对 Nuclear 的态度……不过那不关我的事。

![](<media/1971e21defeab2a1a51573864b8dd96114735ffe-1200x460.png>)

我在这里想说的是，如果我们要 radically scale up 所使用的 GPUs 的数量，grid 就必须发生重大改变。如果 AI labs 如愿以偿，那么几年之内，data centers 中的 GPUs 将 consuming 比所有其他 energy consumption 来源_加起来_还多的 power——多得多的 power。我们不能只是给 rig workers 增加加班时间；我们需要一场彻底的 revolution。

让这个问题更加严重的是，在 U.S.，building 新的 transmission lines 通常需要很长时间。一般要几年，有时甚至要十年。层层叠叠的 permits、regulations，还有不愿让难看的 wires 出现在自家后院的人。AI labs 显然不能等上几年，才为一个新的 data center 破土动工。它们昨天就需要 power 了。

## three way handshake 以及这些 deals 如何 structured

用一些 numbers 来说明这一点，典型的 cloud data center——无论如何衡量，都是庞大、power hungry 的 technological marvel——[consumes 的范围](https://arstechnica.com/ai/2025/09/openai-and-nvidias-100b-ai-plan-will-require-power-equal-to-10-nuclear-reactors/#:~:text=On%20Monday%2C%20OpenAI%20and%20Nvidia,and%20OpenAI%20President%20Greg%20Brockman.)从 0.1GW 到 1GW。在这个 spectrum 较大的一端，我们说的是多个 physical buildings aggregated 在一起（可以说是一个 campus）\[1\] 顺便说一下，build 1GW 的 capacity 通常需要 $50-60 BILLION。 . 不过，我们最多也就到 1GW，对吧？OpenAI 与 NVIDIA 的 deal 计划提供 **10GW** 的 capacity。十！而这还只是 OpenAI 已经 signed 的 _几项_ deals 中的 _一项_。如果把它们全部 add 起来，OpenAI 计划在不久的将来拥有 **\>25GW** 的 capacity 🤯。

不过，我确实认为，这里需要保持一些怀疑。我不是 Ed Zitron，但我不会照单全收这些计划中的 GW capacity numbers。我们显然正处于某种 bubble 中，而且除了字面意义上的 power buildout，这些 deals 还会给 AI labs 带来重要的 political benefits。但即使你想把这些 numbers 打个对折，甚至 discount 掉 90%，我们说的仍然是一场 scale 和雄心都前所未有的 buildout。

由于 grid 的进展实在太慢，连这些疯狂雄心的一小部分都无法满足，labs 正在自己动手解决问题。我们正在见证一场大规模的 power consolidation，既是字面意义上的，也是比喻意义上的。这催生了一种新的 "three-way handshake"（我的消息来源告诉我，这在身体动作上是做得到的），它 defines 了 AI economy：

1.  **大脑**：OpenAI, Anthropic, Google DeepMind。它们 design 和 build models。
2.  **肌肉**（cloud + chips）：Microsoft Azure, AWS, NVIDIA, Broadcom。它们 provide infrastructure。
3.  **燃料**（energy）：Constellation Energy, Talen, Dominion。它们 provide electricity。

那么，这些 deals 究竟是什么？当你看到“OpenAI 与 NVIDIA Announce Strategic Partnership，以 [Deploy](https://technically.dev/universe/deploy) 10 Gigawatts 的 NVIDIA Systems”这样的标题时，它实际上意味着什么？首先，它们各有各的特点。但 _一般而言_，你可以把这种 arrangement 看作一种 investment。在 OpenAI <> NVIDIA deal 中，NVIDIA 同意向 OpenAI invest $100B，作为回报，OpenAI 将 use 多得他妈离谱的 [metric](https://technically.dev/universe/metric) 数量的 NVIDIA chips，还会给 NVIDIA 更多 equity。

或者，看看 Anthropic 与 NVIDIA 和 Microsoft 的 [group deal](https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships)。NVIDIA 正在 investing $10B，Microsoft 正在 investing $5B，除此之外，细节相当少。但[我们还知道](https://www.anthropic.com/news/anthropic-invests-50-billion-in-american-ai-infrastructure)，Anthropic 不知怎么又在 investing $50B，与 Fluidstack 一起在 Texas 和 New York building data centers。它们所需的 power 将从哪里来？

不过，尽管标题会引用一个 power number——例如 10GW——这并不意味着 OpenAI 或 NVIDIA 正在进入 energy business。它们正在把这个难缠的环节 outsourcing 给 power companies，而网上几乎没有信息说明这些 suppliers 究竟是谁，对此你大概也不会意外。

我们确实知道的一点是，Nuclear 将不得不成为这里的一个 option。在 2024 年，Microsoft [signed a deal](https://arstechnica.com/ai/2024/09/re-opened-three-mile-island-will-power-ai-data-centers-under-new-deal/)，以 re-open Pennsylvania 的 Three Mile Island plant；它在 up and running 后，将 produce 略低于 1GW 的 power。Constellation Energy 正在 managing 这项 buildout，我认为可以合理地推断，它们也将在我们今天看到的其他一些 deals 中发挥重要作用。Amazon 还 bought 了 Pennsylvania 一座 nuclear plant 旁边的 data center campus，以便能够 plug directly into 那里的 reactor（字面意义上的 "behind the meter"）。

要记住，energy 是一个 stack，这很重要——非常重要。要“仅仅 procuring”巨量 electricity，就需要许许多多不同的 hardware components：例如 turbines、cables 等，而 manufacture 这些东西的许多 companies 都已经完全[排满订单，排期超过 2028 年](https://www.bloomberg.com/news/articles/2025-03-11/ge-vernova-ceo-sees-order-backlog-stretching-into-2028)。在这方面，没有人比 Dylan 更擅长[整理这些 numbers](https://newsletter.semianalysis.com/p/ai-datacenter-energy-dilemma-race)。

顺便说一下，如果你想看一段简洁的 summary，概括我前面关于 scaling law 和 power 的话，直接看看 Sam 先生本人怎么说就够了：

> _“一切都始于 compute。Compute infrastructure 将成为未来 economy 的 basis，而我们将 utilize 正在与 NVIDIA 一起 building 的东西，既 create 新的 AI breakthroughs，也用它们来 empower 人们和 businesses，做到 at scale。”_

我没有夸大其词。Altman 一门心思地专注于 securing compute，因此也就专注于 securing power。在他看来，只要时间足够长，这就是唯一重要的事。

## 回顾

-   **Scaling Law 主宰一切：** 这里最聪明的人相信，只要我们给 AI 投入更多 computers，它就会不断变得 smarter。目前还没有 ceiling。
-   **更多 compute 意味着更多 data centers**：scaling up compute 意味着在全球更多、更大的 data centers 中 running 更多、更大的 CPUs 和 GPUs。
-   **但 grid 无法 support 这些 DCs：** U.S. power grid 是为 lightbulbs 和 TVs 的世界 built 的，而不是为数百万个 running 24/7 的 H100 GPUs built 的。我们的 supply 正在耗尽。
-   **nuclear option：** Big Tech（Microsoft, Google, Amazon）真的在 buying nuclear power plants，因为 wind 和 solar 还不够 reliable，无法让 AI 这颗大脑持续运转。
-   **intelligence 的 supply chain：** AI 领域所有举足轻重的参与者都在 signing 巨额 contracts，以 build out 更多 data centers 和 power：AI labs（OpenAI）、cloud providers（Microsoft/Azure），以及 energy companies.ing.