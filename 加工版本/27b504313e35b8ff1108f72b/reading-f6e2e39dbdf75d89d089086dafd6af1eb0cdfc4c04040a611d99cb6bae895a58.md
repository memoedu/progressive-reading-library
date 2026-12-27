# 阅读引文比大多数人想象的更容易｜Reading citations is easier than most people think

---

## 正文

经常能看到有人声称，某个 meme 得到了“studies”或“science”的支持。但当我查看实际的 studies 时，通常会发现 data 与那个 claim 相悖。下面是我最近遇到的几个例子。

## Dunning-Kruger（邓宁—克鲁格效应）

Dunning-Kruger 的一种 pop-sci 版本，也是我最常看到被 cited 的版本，是说一个人对某个 subject 知道得越少，就越觉得自己知道得多。另一种 pop-sci 版本则是说，对某件事知之甚少的人会 overestimate 自己的 expertise，因为他们的 lack of knowledge 让他们误以为自己知道得比实际更多。Dunning 和 Kruger 实际提出的 claim 比第一个 pop-sci claim 弱得多，而且在我看来，evidence 也不足以支持第二个 claim。原始 paper 并不比大多数对它的错误 pop-sci 解读长多少，而我们只要看看 paper 中的四幅 figures，就能相当清楚地了解其中的 claims。在下面的 graphs 中，“perceived ability”是 subjective self rating，而“actual ability”是 test 的 result。

![Dunning-Kruger 的 graph](https://danluu.com/images/dunning-kruger/dunning_1.webp) ![Dunning-Kruger 的 graph](https://danluu.com/images/dunning-kruger/dunning_2.webp) ![Dunning-Kruger 的 graph](https://danluu.com/images/dunning-kruger/dunning_3.webp) ![Dunning-Kruger 的 graph](https://danluu.com/images/dunning-kruger/dunning_4.webp)

在四种 cases 中，有两种的 perceived skill 与 actual skill 之间存在明显的 positive correlation，这与我们讨论过的第一种 Dunning-Kruger 的 pop-sci conception 正好相反。至于第二种，我们可以看到，处于 top end 的人也没有 correctly rate 自己，因此，用那些对某个 subject 知之甚少的人来解释 Dunning-Kruger 的 results（考虑到这项 study 的标题是 Unskilled 且对此 Unaware：Recognizing 自己的 Incompetence 时的 Difficulties 如何 Lead to Inflated Self-Assessments，很容易产生这种 interpretation）是不充分的，因为它并没有 explain，为什么 charts 顶端的人对自己的 skill level 也作出了看起来是 symmetrically incorrect 的 guess，至少在这项 study 的 conditions 下如此。有人可能会 argue，存在一种完全不同的 effect，恰好在 perceived ability 上造成了相同的、roughly linear 的 slope，与那些“unskilled 且对此 unaware”的人所呈现的一样。但如果存在任何 plausible 且更简单的 explanation，那么在没有额外 evidence 的情况下，这种 explanation 就显得过于复杂了（即使存在这样的 evidence，paper 中也没有提供）[1](https://danluu.com/dunning-kruger/#fn:D)。

对于 perceived skill 为什么会被 compressed，尤其是在 low end，一种 plausible explanation 是，很少有人愿意把自己 rate 为 below average 或 absolute best，这就 shrinking 了 scale，但仍保持了 roughly linear fit。两个 scales 的 crossing point 位于 median 之上，indicating 人们 on average 会 overestimate 自己，不过，考虑到被 tested 的 population，这并不令人意外（后面再谈）。在另外两种 cases 中，correlation 非常 close to zero。可能是不同 tasks 的 effect 不同，也可能只是 sample size 很小，不同 tasks 之间的 differences 是 noise。也可能是这个 effect 来自被 sampled 的特定 population（Cornell 的 students，他们在许多方面可能确实是 above average）。如果你在 Wikipedia 上查找 Dunning-Kruger，它会声称，对 East Asians 进行的 Dunning-Kruger replication 显示了相反的 result（perceived skill 比 actual skill 更低，而且 skill 越大，difference 越大），并且这个 effect 可能只是 American culture 的 artifact，但那条 citation 实际上是指向一篇 editorial 的 link，其中提到了一项关于 East Asian confidence 的 meta analysis，因此这可能又是一个 false citation 的例子。也可能只是 link 指向了错误的 source。无论如何，这个 effect 肯定不是说，人们知道得越多，就越觉得自己知道得少。

## Income 与 Happiness

money 不会让人 happy，这已经成了常识。截至撰写本文时，在 Google 上 search `happiness income`，会返回一张 knowledge card，称收入超过 $75k/year 对 happiness 没有 impact。其他排名靠前的 search results 则声称，happiness ceiling 出现在 $10k/year、$30k/year、$40k/year 和 $75k/year。

![Google 的 knowledge card 称，$75k 对任何人来说都应该足够了](https://danluu.com/images/dunning-kruger/google_happiness.webp)

这不仅是错的，而且这种错误[在每一个被 studied 的 country 中也都是 robust 的](https://web.archive.org/web/20160610202901/http://www.brookings.edu/~/media/research/files/papers/2013/04/subjective%20well%20being%20income/subjective%20well%20being%20income.pdf)。

![income 更多的人更 happier](https://danluu.com/images/dunning-kruger/happiness_within_country.webp)

happiness 与 income 之间存在 correlated 关系，这并不是通过 cherry picking 一项 study 得出的。这个 result 在五轮 World Values Survey（1981-1984、1989-1993、1994-1999、2000-2004 和 2005-2009）、三轮 Pew Global Attitudes Survey（2002、2007、2010）、五轮 International Social Survey Program（1991、1998、2001、2007、2008），以及一项 large scale Gallup survey 中都 holds。

上面的 graph 将 income 放在 log scale 上；如果你选一个 country，用 linear scale 将 results 进行 graph，就会得到[类似这样的结果](https://gravityandlevity.wordpress.com/2013/05/06/how-we-measure-our-happiness/)。

![happiness 与 income 之间的 Best fit log（最佳对数拟合）](https://danluu.com/images/dunning-kruger/happiness_income_linear.webp)

与所有 log function 的 graphs 一样，这幅 graph 看起来似乎即将 level off，于是就出现了下面这样的 interpretations：

![被 Distorted 的 log graph](https://danluu.com/images/dunning-kruger/bad_log_1.webp)

这确实是一篇声称 income 不会让人 happy 的文章中的 graph。这些隐约呈 log-like、随后又 level off 的 graphs 非常常见。如果你想多看一些，可以试试[对“happiness income”进行 image search](https://duckduckgo.com/?q=happiness+income&iax=1&ia=images)。我最喜欢的是其中一幅：赚到足够 money 的人，真的就碰到了 scale 的顶端。看来，存在某个 dollar value，不仅能让你 happy，还能让你达到人类所能达到的最 happy 的程度。

与 Dunning-Kruger 一样，你可以看看 papers 中的 graphs，了解究竟是怎么回事。在这里，稍微更容易理解人们为什么会传播错误的说法，因为当 data 被 plotted 在 linear scale 上时，很容易遭到 misinterpret；但只要看一眼实际的 studies，仍然很容易明白究竟是怎么回事。

## Hedonic Adaptation & Happiness（享乐适应与幸福）

在人们读到 [Daniel Gilbert 在一本通俗读物中谈及这一观点](http://www.amazon.com/gp/product/1400077427/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=1400077427&linkCode=as2&tag=abroaview-20&linkId=3ERCGEMU57L2FDF7)之后，人会从 setbacks（以及 positive events）中 bounce back，并 return 到 fixed level 的 happiness 这一观点，进入了大众意识。

但即使不去看关于 adaptation to adverse events 的 literature，前面关于 wealth 的一节也应该让人对此产生一些怀疑。如果人们会从 bad events 和 good 中 rebound，那么为什么 making more money 会 causes 人们变得 happier？

事实证明，人们会 adapt 到 negative events 并 return 到之前的 set-point 这一观点，是一个 myth。尽管具体的 effects 会随着 bad event 而 vary，disability[2](https://danluu.com/dunning-kruger/#fn:1)、divorce[3](https://danluu.com/dunning-kruger/#fn:2)、loss of a partner[4](https://danluu.com/dunning-kruger/#fn:3) 和 unemployment[5](https://danluu.com/dunning-kruger/#fn:4) 都会对 happiness 产生 long-term negative effects。Unemployment 是其中相对容易被 undone 的一个 event，但即使在人们 become reemployed 之后，其 effects 仍然 persist。我在这里只 citing 了 four studies，但[对 literature 的一项 meta analysis](http://www.ncbi.nlm.nih.gov/pmc/articles/PMC3289759/) shows，这些 results 在现有 studies 中都是 robust 的。

同样的情况也 applies 到 positive events。虽然 winning the lottery 不会让人变得 happier 已是“常识”，但[事实证明，这也不是真的](http://www.nytimes.com/2014/05/27/science/how-to-win-the-lottery-happily.html)。

在这两种情况下，早期的 cross-sectional results 都 indicated，像 winning the lottery 或 becoming disabled 这样的 extreme events 不会对 happiness 产生 long term effects，这种可能性是 plausible 的。但那些随着 events 发生而 follow individuals，并随时间 measure 同一个人的 happiness 的 longitudinal studies，却 show 了 opposite result -- events 事实上确实会 affect happiness。这些大多不是新的 results（最初的一些 results 比 Daniel Gilbert 的书还早），但那些基于 less rigorous studies 的较早 results，传播速度仍然快于对它们的纠正。

## Chess position memorization（国际象棋局面记忆）

我经常看到一些 citations 声称，虽然 experts 比 non-experts 更能 memorize chess positions，但当 positions 被 randomized 时，这种 advantage 就会 completely goes away。当人们提及具体的 citation 时，通常指的是 Chase 和 Simon 在 1973 年发表的 paper Perception in Chess；这篇“经典”在 literature 中被 cited 了惊人的 7449 次，其中写道：

> 然而，De Groat 确实在他的 short-term memory experiments 中，发现 masters 与 weaker players 之间存在一个耐人寻味的 difference。Masters 在仅仅 viewing 一个 chess position 5 sec 之后，就 showed 出几乎 perfectly reconstruct 它的 remarkable ability。对于 below the master level 的 players，这种 ability 存在 sharp dropoff。这一 result 不能 attributed 到 masters 的 generally superior memory ability，因为当 chess positions 是通过在 board 上 randomly placing 相同 numbers 的 pieces 来 constructed 时，masters 在 reconstructing 它们方面就无法比 weaker players 做得更好。因此，masters 似乎也和其他所有人一样，被同样 severe 的 short-term memory limits 所 constrained ( Miller, 1956)，而他们在 "meaningful" positions 上的 superior performance，必定源于他们能够 perceive 这些 positions 中的 structure，并将其 encode 为 chunks。具体来说，如果一位 chess master 能够 remember board 上 20 或更多 pieces 的 location，但 short-term memory 中只有大约 five chunks 的 space，那么每个 chunk 就必须由 four 或 five pieces 所 composed，并 organized 在一个 single relational structure 中。

这篇 paper 随后 runs 了一个 experiment，“proves”了 master-level players 在 memorizing random mid-game positions 时，实际上比 beginners 做得更差，尽管他们在 memorizing real mid-game positions 时做得好得多（而在 end-game positions 中，当 positions 被 randomized 时，他们与 beginners 的表现大致相同）。遗憾的是，这篇 paper 使用了小得离谱的 sample size，每个 skill level 只有 one chess player。

简单搜索一下就会发现，这一 result 在 larger sample sizes 下并不 reproduce。例如，Gobet 和 Simon 在“对快速呈现的随机国际象棋局面的回忆是技能的函数”（"Recall of rapidly presented random chess positions is a function of skill"）中写道：

> 一个被广泛 cited 的 result asserts，当 experts 面对 random material 时，他们在 recalling 自己 domain of expertise 中的 meaningful material 方面相较于 novices 的 superiority 就会 vanishes。然而，对近期以 random positions 作为 control material（presentation time 在 3 到 10 sec 之间）的 chess experiments 所做的一项 review shows，即使面对 random positions，strong players 通常仍会 maintain 一定的、相较于 weak players 的 superiority，尽管 skill levels 之间的 relative difference 比面对 game positions 时小得多。文中讨论了这一 finding 对 chess 中 expertise 的 implications，并提出了其他 domains 中 recall of random material 的问题。

他们 find，这会随着 skill level 而 scales；例如，对于 "real" positions，2350+ ELO players 所 memorized 的 correct pieces 的 number，是 1600-2000 ELO players 的 ~2.2x，但对于 random positions，这个 difference 是 ~1.6x（这些 ratios 是通过目测一张 graph 得到的，可能有些偏差）。1.6x 是 smaller than 2.2x，但它肯定不是所声称的 1.0。

我也见过有人 cite 这一 result，声称它 applies 到其他 fields；但简单搜索一下将这一 result applying 到其他 fields 的情况，就会发现 results 要么 show 类似的情况（在 randomized positions 上存在 smaller 但仍 observable 的 difference），要么并不 reproduce。例如，McKeithen 对 programmers 做了这件事，并 found，在尝试 memorize programs 时，对于 "normal" program，experts 在 first trial 上比 beginners 好 ~2.5x，到 6th trial 时则好 3x；而对于 "scrambled" program，experts 在 first trial 上好 3x，到 6th trial 时则变成仅好 ~1.5x。尽管这一 result 与 Chase 和 Simon 相 contradicting，我仍见过有人 cite 这一 result，提出与 Chase 和 Simon 相同的主张；想来这些人并没有读过 McKeithen 实际写了什么。

## Type Systems（类型系统）

遗憾的是，关于 studies 和 evidence 的 false claims 并不局限于 pop-sci memes；它们在 software 和 hardware development 中都无处不在。例如，看看这位 Scala/FP“思想领袖”的评论：

![一条 Tweet，声称对 type systems 是否 helpful 的任何怀疑都 equivalent to 做一个 anti-vaxxer](https://danluu.com/images/empirical-pl/pl_godwin.webp)

我每周至少会看到一次这样的说法。我挑选这个例子，不是因为它格外恶劣，而是因为它很典型。如果你在 twitter 上关注几位大名鼎鼎的 FP proponents，就会经常看到这样的 claims：有非常 strong empirical evidence 和 extensive studies 在 backing up type systems 的 effectiveness。

然而，[对 empirical evidence 的一项 review](https://danluu.com/empirical-pl/) shows，这些 evidence 大多是 incomplete，而那些并非 incomplete 的部分又是 equivocal。在所有 false memes 中，我觉得这一个最难理解。在其他情况下，我能看出 results 可能被 misinterpreted 的 plausible mechanism。“Relationship 比预期 weaker”可能变成“relationship 是预期的 opposite”，log 看起来可能很像一个 asymptotic function，而使用 inferior methods 的 preliminary results 可能比开展得更好的 follow-up studies 传播得更快。但在这个例子中，我不确定 evidence 与 beliefs 之间的 connection 是什么。

## 这种情况可以避免吗？

我能理解为什么 false memes 可能传播得很快，即便它们直接 contradict reliable sources。阅读 papers 听起来很费力。有时确实如此。但往往并非如此。阅读一篇 pure math paper 通常很费力。阅读一篇 empirical paper，以 determine 其 methodology 是否 sound，可能很费力。例如，biostatistics 和 econometrics papers 往往 apply 完全 different methods，而要充分熟悉某个特定 field 所用的那组 methods，从而准确理解它们何时 applicable、又有哪些 holes，需要花很多功夫。但阅读 empirical papers，只是为了看看它们提出了什么 claims，通常相当容易。

如果你阅读 abstract 和 conclusion，然后略读 paper，寻找有趣的部分（graphs、tables、methodology 中明显的 flaws 等），在大多数情况下，这就足以判断流行的关于该 paper 的 claims 是否 true。在我理想的世界里，你只需阅读 abstract 就能了解这些，但 papers 在 abstract 中提出的 claims 远比其 body 中的 claims 更 strong，这种情况并不少见，因此你至少需要略读 paper。

也许我在这里有些天真，但我认为 false memes 背后的一个主要原因是，checking sources 听起来比实际情况困难得多，也更令人望而却步。一个鲜明的例子是，Quartz 发表了一篇文章，说 tech salaries 中不存在 gender gap，[但它 cited 的多个 sources 却 showed 恰好 opposite 的情况](https://danluu.com/gender-gap/)。Twitter 上到处都有人宣称 gender gap 已经消失。当我发表了[一篇除了 quote 实际 cited studies 之外什么也没做的文章](https://danluu.com/gender-gap/)后，其中许多人又宣称，他们原先的说法是错的。他们愿意发 tweet 作出 correction[6](https://danluu.com/dunning-kruger/#fn:L)，这很好，但据我所知，实际上没有人去阅读 source data，尽管 graphs 和 tables 让人一眼就能看出，原先那篇 Quartz 文章的作者是在推行某种议程，甚至用的都不是 cherry picked citations，而是 showed 其 thesis 的 opposite 的 citations。

遗憾的是，对于那些确实会阅读 studies、却并非出于利他目的的人来说，让阅读 studies 显得困难，最符合他们的利益。例如，我曾与一个广受使用的 pay-walled site 的创始人交谈，该网站 reviews 关于 supplements 和 nutrition 的 evidence。他声称，认为“普通人”能够 correctly interpret studies 是荒谬的，必须由 experts 为大众阅读和 summarize studies。但他不过是个 serial entrepreneur，意识到了阅读 studies 并 summarizing results 可以赚很多钱！一个更普遍的例子是，人们有时会说，你需要具备某些 credentials 或声望标志，才能真正阅读或 interpret studies，以此维持一种权威姿态。

确实有些 fields 需要一定的 background 才能 properly interpret 一项 study，但即便如此，一个 degree 所包含的 knowledge 也相当少，任何人都能学会。例如，不算 lab work（其中没有任何对 interpreting results 至关重要的 knowledge），我在学校里每个 credit hour 所花的时间，与一个小时只相差一个小的 constact factor。按这个 conversion rate，我母校的一个 engineering degree 只需花费略多于 100 小时，而几乎所有 non-engineering degrees 都不到 40 小时；它们之间还有大量 overlap，因为许多 degrees 都要求修读相同的 classes（例如 calculus）。既然一个人花上一周的时间就能获得一个 degree 提供的 knowledge，那么根据一个人是否拥有 degree 之类的 credential，来 Gatekeeping 其阅读和 interpreting 一项 study 的资格，就是荒谬的。

**如果你喜欢这篇文章，你可能也会喜欢[这篇关于奇特的 discontinuities 的文章](https://danluu.com/discontinuities/)、[这篇讲述 markets 对 discrimination 的 effect 比通常所说的更 nuanced 的文章](https://danluu.com/tech-discrimination/)，以及[另一篇讨论一些常见 misconceptions 的文章](https://danluu.com/percentile-latency/)。**

### 2021 年更新

回过头来看，我认为“type systems”例子中的谜团很简单：它是一种与其他例子不同的 fake citation。在前三个例子中，一个巧妙、反常识、但实际上错误的想法被四处传播。这是可以理解的，因为人们喜欢巧妙、反常识的想法，却不太在意它们是否错误，因此，相对于它们的 correctness，这些巧妙、反常识的想法相当频繁地成为热门。

至于 type systems 的例子，情况不过是，人们经常 fabricate evidence，然后 appeal to authority 来支持自己的立场。在这篇文章中，我感到困惑，因为我无法理解，怎么会有人看过 evidence 后，还提出 type system advocates 那样的 claims。但在读过数千场由那些为自己钟爱的 tool/language/practice 辩护的人展开的讨论后，我意识到，以为这些 advocates 竟然会考虑寻找 evidence，而不是根本没找过就假装 evidence 存在，是我太天真了。

感谢 Leah Hanson、Lindsey Kuper、Jay Weisskopf、Joe Wilder、Scott Feeney、Noah Ennis、Myk Pono、Heath Borders、Nate Clark 和 Mateusz Konieczny 提供评论、更正和讨论。

顺便说一句，如果你打算给我发消息，告诉我我显然错了，请先确认我确实错了。总体而言，我收到的反馈很好，也从这些反馈中学到了很多，但这篇文章收到的反馈却异乎寻常地差。许多人表示，我 referenced 的 studies 已经被某项我显然没读过的其他 study debunked，但到目前为止，每一次我都已经读过那项其他 study。

* * *

1.  Dunning 和 Kruger claim，这是因为 perform well 的人 overestimate 了其他人 perform 得有多好，但他们没有提供我认为算得上 strong evidence 的东西。虽然这可能是 true，但也可以说，对那些“unskilled”的人的 explanation 是，他们 underestimate 了其他人 perform 得有多好。“Phase 2”试图 establish 情况并非如此，但出于多种原因，我不觉得这个 argument convincing。举一个例子，在该 section 的末尾，他们说：“尽管看到了 peers 的 superior performances，bottom-quartile participants 仍然抱着 mistaken impression，认为自己 performed 得还不错。”但我们并不知道 participants 相信自己 performed 得不错，我们只知道他们的 perceived percentile 是多少。你完全可能相信自己 peforming poorly，同时又处于一个 high percentile（[而对于那些我没有认真 practiced 或 studied 的 activties，我经常有这种想法](https://danluu.com/p95-skill/)；对于 Dunning-Kruger study 中在 tasks 上 scored poorly 的 participants 来说，他们对那些 tassks 的看法似乎也很可能如此）。[\[返回\]](https://danluu.com/dunning-kruger/#fnref:D)
2.  [Long-term disability is associated with lasting changes in subjective well-being: evidence from two nationally representative longitudinal studies.](http://www.ncbi.nlm.nih.gov/pubmed/17469954)

    > Hedonic adaptation 指的是 individuals 在 life circumstances 发生 change 后，return 到 happiness 的 baseline levels 的 process。研究使用了两项 nationally representative panel studies（Study 1: N = 39,987; Study 2: N = 27,406），以 investigate 在 long-term disability 的 onset 之后发生的 adaptation 的 extent。在 Study 1 中，679 名 acquired a disability 的 participants 在 disability 的 onset 之前平均被 followed 了 7.18 years，在其后平均被 followed 了 7.39 years。在 Study 2 中，272 名 participants 在 onset 之前平均被 followed 了 3.48 years，在其后平均被 followed 了 5.31 years。Disability 与 happiness 的 moderate to large drops 存在 associated 关系（effect sizes 的 ranged from 0.40 to 1.27 standard deviations），此后随着时间推移，adaptation 很少。

    [\[返回\]](https://danluu.com/dunning-kruger/#fnref:1)
3.  [Time does not heal all wounds](http://www.ncbi.nlm.nih.gov/pubmed/16313658)

    > Cross-sectional studies show，divorced 的人 report 的 life satisfaction levels 比 married 的人 lower。然而，这类 studies 无法 determine，satisfaction 是否确实会在 divorce 后 changes。在当前的 study 中，来自一项针对超过 30,000 名 Germans、历时 18-year 的 panel study 的 data，被用来 examine 对 divorce 的 reaction 和 adaptation。Results show，随着 divorce 临近，satisfaction 会 drops，随后又随着时间推移 gradually rebounds。然而，return to baseline 并不是 complete。此外，prospective analyses show，即便在任一 group gets married 之前，将来会 divorce 的人也比那些 stay married 的人 less happy。因此，divorce 与 life satisfaction 之间的 association，既是由于 preexisting differences，也是由于该 event 之后的 lasting changes。

    [\[返回\]](https://danluu.com/dunning-kruger/#fnref:2)
4.  [Reexamining adaptation and the set point model of happiness: Reactions to changes in marital status.](http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.119.9139&rep=rep1&type=pdf)

    > 根据 adaptation theory，individuals 会对 events 作出 react，但会 quickly adapt back 到 subjective well-being 的 baseline levels。为了 test 这一想法，作者使用了一项针对超过 24,000 名 individuals、历时 15-year 的 longitudinal study 的 data，以 examine marital transitions 对 life satisfaction 的 effects。On average，individuals 对 events 作出 reacted，然后朝 baseline levels 的方向 adapted back。然而，这种 tendency 存在 substantial individual differences。起初 reacted strongly 的 Individuals，多年后仍然远离 baseline，而许多人 exhibited 的 trajectories，其 direction 与 adaptation theory 所 predicted 的恰好 opposite。因此，marital transitions 可能与 satisfaction 的 long-lasting changes 存在 associated 关系，但当只 examined average trends 时，这些 changes 可能被 overlooked。

    [\[返回\]](https://danluu.com/dunning-kruger/#fnref:3)
5.  [Unemployment Alters the Set-Point for Life Satisfaction](https://ideas.repec.org/p/bru/bruedp/02-16.html)

    > 根据 subjective well-being 的 set-point theories，人们会对 events 作出 react，但随后会随着时间的推移 return to baseline levels 的 happiness 和 satisfaction。我们通过在一项针对居住在德国的超过 24,000 名 individuals 的 15-year longitudinal study 中 examining 对 unemployment 的 reaction 和 adaptation，tested 了这一想法。与 set-point theories 一致，individuals 对 unemployment 作出了 reacted strongly，随后 shifted back toward 他们的 life satisfaction 的 baseline levels。然而，on average，individuals 并未 completely return 到先前的 satisfaction levels，即使在他们 became reemployed 之后也是如此。此外，与 adaptation theories 的 expectations 相反，过去 experienced unemployment 的人对新一轮 unemployment 的 react，并不比此前未曾 unemployed 的人 less negatively。这些 results suggest，尽管 life satisfaction 随着时间的推移是 moderately stable，life events 仍可能对 subjective well-being 的 long-term levels 产生 strong influence。

    [\[返回\]](https://danluu.com/dunning-kruger/#fnref:4)
6.  我觉得有一件事值得留意：对于那些不愿透露真实看法的人，你可以从他们分享哪些链接看出他们的看法。例如，Scott Alexander 和 Tyler Cowen 都把那篇虚假的 gender gap 文章作为值得一读的内容分享了链接，而且他们往往会链接到持有相同观点的内容。

    如果你不加怀疑地阅读他们的文字，看起来他们仿佛是在公正地考察关于世界如何运作的 evidence，然后与人分享。但当你观察到，他们经常分享 supports 某一种 narrative 的 evidence，不论其质量如何，却不分享 supports 相反 narrative 的 evidence，就会觉得他们对这个问题有强烈的看法，并通过他们所链接的内容流露出来。

    [\[返回\]](https://danluu.com/dunning-kruger/#fnref:L)

---

## 原文

It's really common to see claims that some meme is backed by “studies” or “science”. But when I look at the actual studies, it usually turns out that the data are opposed to the claim. Here are the last few instances of this that I've run across.

## Dunning-Kruger

A pop-sci version of Dunning-Kruger, the most common one I see cited, is that, the less someone knows about a subject, the more they think they know. Another pop-sci version is that people who know little about something overestimate their expertise because their lack of knowledge fools them into thinking that they know more than they do. The actual claim Dunning and Kruger make is much weaker than the first pop-sci claim and, IMO, the evidence is weaker than the second claim. The original paper isn't much longer than most of the incorrect pop-sci treatments of the paper, and we can get pretty good idea of the claims by looking at the four figures included in the paper. In the graphs below, “perceived ability” is a subjective self rating, and “actual ability” is the result of a test.

![Dunning-Kruger graph](https://danluu.com/images/dunning-kruger/dunning_1.webp) ![Dunning-Kruger graph](https://danluu.com/images/dunning-kruger/dunning_2.webp) ![Dunning-Kruger graph](https://danluu.com/images/dunning-kruger/dunning_3.webp) ![Dunning-Kruger graph](https://danluu.com/images/dunning-kruger/dunning_4.webp)

In two of the four cases, there's an obvious positive correlation between perceived skill and actual skill, which is the opposite of the first pop-sci conception of Dunning-Kruger that we discussed. As for the second, we can see that people at the top end also don't rate themselves correctly, so the explanation for Dunning-Kruger's results is that people who don't know much about a subject (an easy interpretation to have of the study, given its title, Unskilled and Unaware of It: How Difficulties in Recognizing One's Own Incompetence Lead to Inflated Self-Assessments) is insufficient because that doesn't explain why people at the top of the charts have what appears to be, at least under the conditions of the study, a symmetrically incorrect guess about their skill level. One could argue that there's a completely different effect that just happens to cause the same, roughly linear, slope in perceived ability that people who are "unskilled and unaware of it" have. But, if there's any plausible simpler explanation, then that explanation seems overly complicated without additional evidence (which, if any exists, is not provided in the paper)[1](https://danluu.com/dunning-kruger/#fn:D).

A plausible explanation of why perceived skill is compressed, especially at the low end, is that few people want to rate themselves as below average or as the absolute best, shrinking the scale but keeping a roughly linear fit. The crossing point of the scales is above the median, indicating that people, on average, overestimate themselves, but that's not surprising given the population tested (more on this later). In the other two cases, the correlation is very close to zero. It could be that the effect is different for different tasks, or it could be just that the sample size is small and that the differences between the different tasks is noise. It could also be that the effect comes from the specific population sampled (students at Cornell, who are probably actually above average in many respects). If you look up Dunning-Kruger on Wikipedia, it claims that a replication of Dunning-Kruger on East Asians shows the opposite result (perceived skill is lower than actual skill, and the greater the skill, the greater the difference), and that the effect is possibly just an artifact of American culture, but the citation is actually a link to an editorial which mentions a meta analysis on East Asian confidence, so that might be another example of a false citation. Or maybe it's just a link to the wrong source. In any case, the effect certainly isn't that the more people know, the less they think they know.

## Income & Happiness

It's become common knowledge that money doesn't make people happy. As of this writing, a Google search for `happiness income` returns a knowledge card that making more than $75k/year has no impact on happiness. Other top search results claim the happiness ceiling occurs at $10k/year, $30k/year, $40k/year and $75k/year.

![Google knowledge card says that $75k should be enough for anyone](https://danluu.com/images/dunning-kruger/google_happiness.webp)

Not only is that wrong, the wrongness [is robust across every country studied, too](https://web.archive.org/web/20160610202901/http://www.brookings.edu/~/media/research/files/papers/2013/04/subjective%20well%20being%20income/subjective%20well%20being%20income.pdf).

![People with more income are happier](https://danluu.com/images/dunning-kruger/happiness_within_country.webp)

That happiness is correlated with income doesn't come from cherry picking one study. That result holds across five iterations of the World Values Survey (1981-1984, 1989-1993, 1994-1999, 2000-2004, and 2005-2009), three iterations of the Pew Global Attitudes Survey (2002, 2007, 2010), five iterations of the International Social Survey Program (1991, 1998, 2001, 2007, 2008), and a large scale Gallup survey.

The graph above has income on a log scale, if you pick a country and graph the results on a linear scale, you get [something like this](https://gravityandlevity.wordpress.com/2013/05/06/how-we-measure-our-happiness/).

![Best fit log to happiness vs. income](https://danluu.com/images/dunning-kruger/happiness_income_linear.webp)

As with all graphs of a log function, it looks like the graph is about to level off, which results in interpretations like the following:

![Distorted log graph](https://danluu.com/images/dunning-kruger/bad_log_1.webp)

That's an actual graph from an article that claims that income doesn't make people happy. These vaguely log-like graphs that level off are really common. If you want to see more of these, try an [image search for “happiness income”](https://duckduckgo.com/?q=happiness+income&iax=1&ia=images). My favorite is the one where people who make enough money literally hit the top of the scale. Apparently, there's a dollar value which not only makes you happy, it makes you as happy as it is possible for humans to be.

As with Dunning-Kruger, you can look at the graphs in the papers to see what's going on. It's a little easier to see why people would pass along the wrong story here, since it's easy to misinterpret the data when it's plotted against a linear scale, but it's still pretty easy to see what's going on by taking a peek at the actual studies.

## Hedonic Adaptation & Happiness

The idea that people bounce back from setbacks (as well as positive events) and return to a fixed level of happiness entered the popular consciousness after [Daniel Gilbert wrote about it in a popular book](http://www.amazon.com/gp/product/1400077427/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=1400077427&linkCode=as2&tag=abroaview-20&linkId=3ERCGEMU57L2FDF7).

But even without looking at the literature on adaptation to adverse events, the previous section on wealth should cast some doubt on this. If people rebound from both bad events and good, how is it that making more money causes people to be happier?

Turns out, the idea that people adapt to negative events and return to their previous set-point is a myth. Although the exact effects vary depending on the bad event, disability[2](https://danluu.com/dunning-kruger/#fn:1), divorce[3](https://danluu.com/dunning-kruger/#fn:2), loss of a partner[4](https://danluu.com/dunning-kruger/#fn:3), and unemployment[5](https://danluu.com/dunning-kruger/#fn:4) all have long-term negative effects on happiness. Unemployment is the one event that can be undone relatively easily, but the effects persist even after people become reemployed. I'm only citing four studies here, but [a meta analysis of the literature](http://www.ncbi.nlm.nih.gov/pmc/articles/PMC3289759/) shows that the results are robust across existing studies.

The same thing applies to positive events. While it's “common knowledge” that winning the lottery doesn't make people happier, [it turns out that isn't true, either](http://www.nytimes.com/2014/05/27/science/how-to-win-the-lottery-happily.html).

In both cases, early cross-sectional results indicated that it's plausible that extreme events, like winning the lottery or becoming disabled, don't have long term effects on happiness. But the longitudinal studies that follow individuals and measure the happiness of the same person over time as events happen show the opposite result -- events do, in fact, affect happiness. For the most part, these aren't new results (some of the initial results predate Daniel Gilbert's book), but the older results based on less rigorous studies continue to propagate faster than the corrections.

## Chess position memorization

I frequently see citations claiming that, while experts can memorize chess positions better than non-experts, the advantage completely goes away when positions are randomized. When people refer to a specific citation, it's generally Chase and Simon's 1973 paper Perception in Chess, a "classic" which has been cited a whopping 7449 times in the literature, which says:

> De Groat did, however, find an intriguing difference between masters and weaker players in his short-term memory experiments. Masters showed a remarkable ability to reconstruct a chess position almost perfectly after viewing it for only 5 sec. There was a sharp dropoff in this ability for players below the master level. This result could not be attributed to the masters’ generally superior memory ability, for when chess positions were constructed by placing the same numbers of pieces randomly on the board, the masters could then do no better in reconstructing them than weaker players, Hence, the masters appear to be constrained by the same severe short-term memory limits as everyone else ( Miller, 1956), and their superior performance with "meaningful" positions must lie in their ability to perceive structure in such positions and encode them in chunks. Specifically, if a chess master can remember the location of 20 or more pieces on the board, but has space for only about five chunks in short-term memory, then each chunk must be composed of four or five pieces, organized in a single relational structure.

The paper then runs an experiment which "proves" that master-level players actually do worse than beginners when memorizing random mid-game positions even though they do much better memorizing real mid-game positions (and, in end-game positions, they do the about the same as beginners when positions are randomized). Unfortunately, the paper used an absurdly small sample size of one chess player at each skill level.

A quick search indicates that this result does not reproduce with larger sample sizes, e.g., Gobet and Simon, in "Recall of rapidly presented random chess positions is a function of skill", say

> A widely cited result asserts that experts’ superiority over novices in recalling meaningful material from their domain of expertise vanishes when they are confronted with random material. A review of recent chess experiments in which random positions served as control material (presentation time between 3 and 10 sec) shows, however, that strong players generally maintain some superiority over weak players even with random positions, although the relative difference between skill levels is much smaller than with game positions. The implications of this finding for expertise in chess are discussed and the question of the recall of random material in other domains is raised.

They find this scales with skill level and, e.g., for "real" positions, 2350+ ELO players memorized ~2.2x the number of correct pieces that 1600-2000 ELO players did, but the difference was ~1.6x for random positions (these ratios are from eyeballing a graph and may be a bit off). 1.6x is smaller than 2.2x, but it's certainly not the claimed 1.0.

I've also seen this result cited to claim that it applies to other fields, but in a quick search of applying this result to other fields, results either show something similar (a smaller but still observable difference on randomized positions) or don't reproduce, e.g., McKeithen did this for programmers and found that, on trying to memorize programs, on "normal" program experts were ~2.5x better than beginners on the first trial and 3x better by the 6th trial, whereas on the "scrambled" program, experts were 3x better on the first trial and progressed to being only ~1.5x better by the 6th trial. Despite this result contradicting Chase and Simon, I've seen people cite this result to claim the same thing as Chase and Simon, presumably from people who didn't read what McKeithen actually wrote.

## Type Systems

Unfortunately, false claims about studies and evidence aren't limited to pop-sci memes; they're everywhere in both software and hardware development. For example, see this comment from a Scala/FP "thought leader":

![Tweet claiming that any doubt that type systems are helpful is equivalent to being an anti-vaxxer](https://danluu.com/images/empirical-pl/pl_godwin.webp)

I see something like this at least once a week. I'm picking this example not because it's particularly egregious, but because it's typical. If you follow a few of the big time FP proponents on twitter, you'll see regularly claims that there's very strong empirical evidence and extensive studies backing up the effectiveness of type systems.

However, [a review of the empirical evidence](https://danluu.com/empirical-pl/) shows that the evidence is mostly incomplete, and that it's equivocal where it's not incomplete. Of all the false memes, I find this one to be the hardest to understand. In the other cases, I can see a plausible mechanism by which results could be misinterpreted. “Relationship is weaker than expected” can turn into “relationship is opposite of expected”, log can look a lot like an asymptotic function, and preliminary results using inferior methods can spread faster than better conducted follow-up studies. But I'm not sure what the connection between the evidence and beliefs are in this case.

## Is this preventable?

I can see why false memes might spread quickly, even when they directly contradict reliable sources. Reading papers sounds like a lot of work. It sometimes is. But it's often not. Reading a pure math paper is usually a lot of work. Reading an empirical paper to determine if the methodology is sound can be a lot of work. For example, biostatistics and econometrics papers tend to apply completely different methods, and it's a lot of work to get familiar enough with the set of methods used in any particular field to understand precisely when they're applicable and what holes they have. But reading empirical papers just to see what claims they make is usually pretty easy.

If you read the abstract and conclusion, and then skim the paper for interesting bits (graphs, tables, telling flaws in the methodology, etc.), that's enough to see if popular claims about the paper are true in most cases. In my ideal world, you could get that out of just reading the abstract, but it's not uncommon for papers to make claims in the abstract that are much stronger than the claims made in the body of the paper, so you need to at least skim the paper.

Maybe I'm being naive here, but I think a major reason behind false memes is that checking sources sounds much harder and more intimidating than it actually is. A striking example of this is when Quartz published its article on how there isn't a gender gap in tech salaries, [which cited multiple sources that showed the exact opposite](https://danluu.com/gender-gap/). Twitter was abuzz with people proclaiming that the gender gap has disappeared. When I published [a post which did nothing but quote the actual cited studies](https://danluu.com/gender-gap/), many of the same people then proclaimed that their original proclamation was mistaken. It's great that they were willing to tweet a correction[6](https://danluu.com/dunning-kruger/#fn:L), but as far as I can tell no one actually went and read the source data, even though the graphs and tables make it immediately obvious that the author of the original Quartz article was pushing an agenda, not even with cherry picked citations, but citations that showed the opposite of their thesis.

Unfortunately, it's in the best interests of non-altruistic people who do read studies to make it seem like reading studies is difficult. For example, when I talked to the founder of a widely used pay-walled site that reviews evidence on supplements and nutrition, he claimed that it was ridiculous to think that "normal people" could interpret studies correctly and that experts are needed to read and summarize studies for the masses. But he's just a serial entrepreneur who realized that you can make a lot of money by reading studies and summarizing the results! A more general example is how people sometimes try to maintain an authoritative air by saying that you need certain credentials or markers of prestige to really read or interpret studies.

There are certainly fields where you need some background to properly interpret a study, but even then, the amount of knowledge that a degree contains is quite small and can be picked up by anyone. For example, excluding lab work (none of which contained critical knowledge for interpreting results), I was within a small constact factor of spending one hour of time per credit hour in school. At the conversion rate, an engineering degree from my alma mater costs a bit more than 100 hours and almost all non-engineering degrees land at less than 40 hours, with a large amount of overlap between them because a lot of degrees will require the same classes (e.g., calculus). Gatekeeping reading and interpreting a study on whether or not someone has a credential like a degree is absurd when someone can spend a week's worth of time gaining the knowledge that a degree offers.

**If you liked this post, you'll probably enjoy [this post on odd discontinuities](https://danluu.com/discontinuities/), [this post how the effect of markets on discrimination is more nuanced than it's usually made out to be](https://danluu.com/tech-discrimination/) and [this other post discussing some common misconceptions](https://danluu.com/percentile-latency/).**

### 2021 update

In retrospect, I think the mystery of the "type systems" example is simple: it's a different kind of fake citation than the others. In the first three examples, a clever, contrarian, but actually wrong idea got passed around. This makes sense because people love clever, contrarian, ideas and don't care very much if they're wrong, so clever, contarian, relatively frequently become viral relative to their correctness.

For the type systems example, it's just that people commonly fabricate evidence and then appeal to authority to support their position. In the post, I was confused because I couldn't see how anyone could look at the evidence and then make the claims that type system advocates do but, after reading thousands of discussions from people advocating for their pet tool/language/practice, I can see that it was naive of me to think that these advocates would even consider looking for evidence as opposed to just pretending that evidence exists without ever having looked.

Thanks to Leah Hanson, Lindsey Kuper, Jay Weisskopf, Joe Wilder, Scott Feeney, Noah Ennis, Myk Pono, Heath Borders, Nate Clark, and Mateusz Konieczny for comments/corrections/discussion.

BTW, if you're going to send me a note to tell me that I'm obviously wrong, please make sure that I'm actually wrong. In general, I get great feedback and I've learned a lot from the feedback that I've gotten, but the feedback I've gotten on this post has been unusually poor. Many people have suggested that the studies I've referenced have been debunked by some other study I clearly haven't read, but in every case so far, I've already read the other study.

* * *

1.  Dunning and Kruger claim, without what I'd consider strong evidence, that this is because people who perform well overestimate how well other people perform. While that may be true, one could also say that the explanation for people who are "unskilled" is that they underestimate how well other people perform. "Phase 2" attempts to establish that's not the case, but I don't find the argument convincing for a number of reasons. To pick one example, at the end of the section, they say "Despite seeing the superior performances of their peers, bottom-quartile participants continued to hold the mistaken impression that they had performed just fine.", but we don't know that the participants believed that they performed fine, we just know what their perceived percentile is. It's possible to believe that you're peforming poorly while also being in a high percentile ([and I frequently have this belief for activties I haven't seriously practiced or studied](https://danluu.com/p95-skill/), which seems likely to be the case for the participants of the Dunning-Kruger study who scored poorly on tasks with respect to those tassks). [\[return\]](https://danluu.com/dunning-kruger/#fnref:D)
2.  [Long-term disability is associated with lasting changes in subjective well-being: evidence from two nationally representative longitudinal studies.](http://www.ncbi.nlm.nih.gov/pubmed/17469954)

    > Hedonic adaptation refers to the process by which individuals return to baseline levels of happiness following a change in life circumstances. Two nationally representative panel studies (Study 1: N = 39,987; Study 2: N = 27,406) were used to investigate the extent of adaptation that occurs following the onset of a long-term disability. In Study 1, 679 participants who acquired a disability were followed for an average of 7.18 years before and 7.39 years after onset of the disability. In Study 2, 272 participants were followed for an average of 3.48 years before and 5.31 years after onset. Disability was associated with moderate to large drops in happiness (effect sizes ranged from 0.40 to 1.27 standard deviations), followed by little adaptation over time.

    [\[return\]](https://danluu.com/dunning-kruger/#fnref:1)
3.  [Time does not heal all wounds](http://www.ncbi.nlm.nih.gov/pubmed/16313658)

    > Cross-sectional studies show that divorced people report lower levels of life satisfaction than do married people. However, such studies cannot determine whether satisfaction actually changes following divorce. In the current study, data from an 18-year panel study of more than 30,000 Germans were used to examine reaction and adaptation to divorce. Results show that satisfaction drops as one approaches divorce and then gradually rebounds over time. However, the return to baseline is not complete. In addition, prospective analyses show that people who will divorce are less happy than those who stay married, even before either group gets married. Thus, the association between divorce and life satisfaction is due to both preexisting differences and lasting changes following the event.

    [\[return\]](https://danluu.com/dunning-kruger/#fnref:2)
4.  [Reexamining adaptation and the set point model of happiness: Reactions to changes in marital status.](http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.119.9139&rep=rep1&type=pdf)

    > According to adaptation theory, individuals react to events but quickly adapt back to baseline levels of subjective well-being. To test this idea, the authors used data from a 15-year longitudinal study of over 24,000 individuals to examine the effects of marital transitions on life satisfaction. On average, individuals reacted to events and then adapted back toward baseline levels. However, there were substantial individual differences in this tendency. Individuals who initially reacted strongly were still far from baseline years later, and many people exhibited trajectories that were in the opposite direction to that predicted by adaptation theory. Thus, marital transitions can be associated with long-lasting changes in satisfaction, but these changes can be overlooked when only average trends are examined.

    [\[return\]](https://danluu.com/dunning-kruger/#fnref:3)
5.  [Unemployment Alters the Set-Point for Life Satisfaction](https://ideas.repec.org/p/bru/bruedp/02-16.html)

    > According to set-point theories of subjective well-being, people react to events but then return to baseline levels of happiness and satisfaction over time. We tested this idea by examining reaction and adaptation to unemployment in a 15-year longitudinal study of more than 24,000 individuals living in Germany. In accordance with set-point theories, individuals reacted strongly to unemployment and then shifted back toward their baseline levels of life satisfaction. However, on average, individuals did not completely return to their former levels of satisfaction, even after they became reemployed. Furthermore, contrary to expectations from adaptation theories, people who had experienced unemployment in the past did not react any less negatively to a new bout of unemployment than did people who had not been previously unemployed. These results suggest that although life satisfaction is moderately stable over time, life events can have a strong influence on long-term levels of subjective well-being.

    [\[return\]](https://danluu.com/dunning-kruger/#fnref:4)
6.  One thing I think it's interesting to look at is how you can see the opinions of people who are cagey about revealing their true opinions in which links they share. For example, Scott Alexander and Tyler Cowen both linked to the bogus gender gap article as something interesting to read and tend to link to things that have the same view.

    If you naively read their writing, it appears as if they're impartially looking at evidence about how the world works, which they then share with people. But when you observe that they regularly share evidence that supports one narrative, regardless of quality, and don't share evidence that supports the opposite narrative, it would appear that they have a strong opinion on the issue that they reveal via what they link to.

    [\[return\]](https://danluu.com/dunning-kruger/#fnref:L)