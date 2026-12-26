如果你在过去一周（2015 年 5 月 24 日所在的那一周）关注过任何 tech news aggregator，那么你很可能已经看到那则报道：[SourceForge](https://plus.google.com/+gimp/posts/cxhB1PScFpe) 正在 taking over 现有 projects 的 admin accounts，并在 GIMP 之类 packages 的 installers 中 injecting adware。对于没有关注这则报道的人来说，SourceForge 提供 adware laden installers 已经有很长的历史，但它们过去是 opt-in 的。现在看来，这一 process 对许多 projects 已经是 mandatory 的了。

自从 SourceForge 添加了一项允许 projects 对 adware bundling 进行 opt-in 的 feature 以来，人们就一直对它心存戒备，但你至少还可以说，projects 是自愿这样做的。然而，如今 SourceForge 显然是在 malicious 地行事，它已经把十六年来经营积累的 user trust 全部毁掉了。任何明白事理的人都不会再从 SourceForge download 任何东西。如果 search engines 开始因为 SourceForge distributing adware 而对它进行 penalizing，它甚至连那些没有看过这则报道的人带来的 traffic 都得不到，基本上也就毁掉了自身的全部 value。

每当听到这样的报道，我都会惊讶于 user trust 竟然可以如此迅速地被 destroy，以及 destroy 一个 brand 比 create 一个 brand 容易得多。说到这里，看到 Slashdot（它和 SourceForge 属于同一家公司）也在试图 destroy 自己的 brand，实在有些好笑。它是唯一没有报道此事的主要 tech news aggregator，而原因就在于，凡是有人 submits 的报道，它们都[一一压了下去](http://www.reddit.com/r/programming/comments/37xbzt/goodbye_sourceforge/crqpnzo)。这促使人们开始在其他报道下面 submitting 关于此事的 comments。

![Slashdot 上一条关于 SourceForge、获得大量赞同票的 highly upvoted comment](https://danluu.com/images/slashdot-sourceforge/slashdot_sourceforge.webp)

我觉得这实在难以置信。怎么会有人在某个地方认为，在 Slashdot 上 censoring SourceForge 的 adware bundling，对同时拥有 Slashdot 和 SourceForge 的 holding company Slashdot Media 而言是一种 net positive？在 Google 或 Google News 上做一次简单的 search 就能发现，许多主要 tech publications 都已经报道了此事，这意味着即使在 best case 下，suppressing 这则报道的 value 也几乎是 zero。而在 worst case 下，这种 censorship 会造成另一次 [Digg moment](http://yro.slashdot.org/story/06/04/20/1538256/growing-censorship-concerns-at-digg)[1](https://danluu.com/slashdot-sourceforge/#fn:1)：读者不再 trusting moderators，转而前往那些没有受到如此严重 censored 的 sites。这里基本没有 upside，却有相当大的 downside risk。

我能理解，拥有 Slashdot Media 的 holding company DHI 为什么会想做点什么。他们上一份 earnings report 表明，Slashdot Media 的情况并不好，而他们最不需要的，就是 bad publicity 把人们从 Slashdot 赶走：

> 在截至 March 31, 2015 的 quarter，Corporate & Other segment 的 revenues decreased 6%，至 $4.5 million，反映出 Slashdot Media 的某些 revenue streams 出现了 decline。

将这个结果与他们在 Q4 2012 的 post-acquisition revenue 进行 Compare；那是 DHI purchased Slashdot Media 后的第一个 quarter：

> Revenues totaled $52.7 . . . 其中包括来自 Slashdot Media acquisition 的 $4.7 million

“Corporate & Other”似乎不只包括 Slashdot Media。然而，即便如此，即便他们已经竭尽所能地从 SourceForge 榨取 short-term revenue，整个“Corporate & Other”的表现仍然不如 2012 年单独一个 Slashdot Media 的表现[2](https://danluu.com/slashdot-sourceforge/#fn:2)。他们最初公开宣布的 SourceForge 和 Slashdot 计划是[“让它们基本保持原样，\[因为我们\]非常在意不要 disrupting users use 它们的方式 . . .”](http://www.theverge.com/2012/9/18/3351970/dice-holdings-geeknet-slashdot-careers-news)，但没过多久，他们就意识到这行不通；以下是他们 2013 年 earnings report 中的一段：

> advertising revenue 在过去一年中已经 declined，而且预计 Slashdot Media 的 underlying advertising business 在未来 financial performance 方面不会有 improvement。因此，与 Slashdot Media 相关的 $7.2 million 的 intangible assets 和 $6.3 million 的 goodwill 被 reduced to zero。

我想，就是在那之后不久，SourceForge 开始为那些 opted in 的 projects 试用 adware/malware bundlers，结果不知怎么就走到了今天这一步。

我能理解想做点什么来帮助 Slashdot Media 的愿望，但很难看出，permanently damaging Slashdot 的 reputation 会有什么帮助。据我所见，他们已经退回到了这个经典的 syllogism：“我们必须做点什么。这就是点什么。我们必须做这件事。”

_更新：_ Sourceforge/GIMP 的报道现在已经登上了 Slashdot，比其他地方晚了一周，也比本文写成晚了一天。报道附带了一则说明，说 editor 刚过完周末回来，就发现人们“因为我们在‘压下’这则报道而惊慌失措”，试图淡化此事，让人觉得如果不是周末，这篇报道早就 posted 了。但这个借口并不怎么令人信服，因为自从 Sourceforge/GIMP 的消息在上周三传出以来，各位 editors 已经 posted 了几十篇报道，其中也包括最后发布 Sourceforge/GIMP post 的那个人。“周末”这个借口尤其站不住脚，因为当 Sourceforge/nmap 的消息在下一个周三传出，而 Slashdot 正因先前的延误受到严格审视时，他们几乎立刻就在当天 publish 了那则报道，尽管上一次消息在周三传出时，那一天却已经被当作“周末”的开始。此外，Slashdot 的报道还[非常小心](http://www.reddit.com/r/programming/comments/386c75/sourceforge_locked_in_projects_of_fleeing_users/crstuof)地使用“modified binary”和“present third party offers”这样的 terms，而不是“malware”或“adware”。

当然，这一切也可能只是一场无心的误会，而且我怀疑，我们永远都不会有足够的信息来确定究竟是哪一种情况。但 Slashdot posted 的借口，显然并不能让人增添多少信心。

* * *

1.  讽刺的是，如果你打开那个 link，就会发现 Slashdot 的 founder CmdrTaco 反对“因为对 sponsors 持批评态度而让 content getting removed”。这并不是说当年的 Slashdot 没有 biased；Slashdot 曾经因其 pro-Linux pro-open source anti-MS anti-commercial bias 而臭名昭著。如果你读完那个 link 里的 comments，就会看到，许多人在 upvoting 了与 Slashdot 固有 bias 相悖的观点后，失去了 voting abilities。但正是 Slashdot 的 bias，让它对这则报道的遗漏显得格外引人注目。这恰恰就是 Slashdot 的读者和 moderators 平时会大做文章的那种事情。然而，CmdrTaco 已经离开多年，过去的那个 Slashdot 也早已不在了。[\[返回\]](https://danluu.com/slashdot-sourceforge/#fnref:1)
2.  如果你想 compare YoY results，Slashdot Media 在 Q1 2013 获得了 $4M。[\[返回\]](https://danluu.com/slashdot-sourceforge/#fnref:2)