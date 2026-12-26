我在自己的 blog 上 run ads 合适吗？最近我一直在想这件事，因为 Carbon Ads 联系了我，想放一个 ad。这样做有哪些 pros 和 cons？这不是一个 rhetorical question。我确实[很想听听你的想法](https://twitter.com/danluu)。

### Pros（好处）

#### Money（钱）

嘿，谁会嫌钱多呢？而且这基本上就是白来的钱。嗯，除了所有那些坏处之外。

#### Data（数据）

关于 ads 对 site usage 和 behavior 的 impact，已经有很多 studies。不过，和任何 benchmarking 一样，如果你对这个 domain 没有深入理解，就很难说这些结果是否会 generalizes 到其他 sites，以及会如何 generalizes，而我对这个 domain 几乎一无所知。如果我 run 一些 ads，再做一些 A/B testing，就能看到它们对我的 site 有什么 effect，那会挺有意思的。

### Cons（坏处）

#### Money（钱）

这点钱不足以维持生计，而且永远也不会够。Carbon 联系我时，问我过去 30 天有多少 traffic。当时，Google Analytics 显示有 118k sessions、94k users、143k page views。Cloudflare 显示的 traffic 通常会高出约 20%，因为有 20% 的人会 block Google Analytics，但这 20% 的人，以及可能更多的人，也会 block ads，所以这里的 "real" numbers 没什么帮助。我把这些情况告诉了他们，但也告诉他们，这些 numbers 很不寻常，我预计 average traffic 会少得多。

这些值多少钱呢？我不知道他们给我的 CPM (cost per thousand impressions) numbers 是否属于 confidential，所以我就用目前的一个 standard figure：$1 CPM。如果我的 traffic 一直保持那个 rate，那就是 $143/month，或者 $1,700/year。好吧，这倒不算太差。

![这个 blog 上的 traffic Distribution。total 约为 500k hits。](https://danluu.com/images/blog-ads/ga_traffic.webp)

不过，我们来看看从我开设这个 blog 以来的 traffic。我是在自己的一篇文章被 HN 和 reddit 上的人转来转去之后，才 add analytics 的，所以这不是我的全部 traffic，但已经很接近了。

首先，30 天内有 143k hits 似乎只是一次偶然。我从来没有哪个 calendar month 有过这么多 traffic。只是我的 traffic distribution 恰巧让某个特定的 30 天时段里出现了一大批 traffic。

另外，如果我停止 blogging，就像我从四月到十月那样，我的 traffic level 就会 drops 到几乎 zero。即使我继续 blogging，也很难说我的 “natural” traffic level 是多少。是我暂停 blogging 之前的 level 才是 normal level，还是之后的 level？无论如何，把 $143/month 当作 upper bound，似乎是个不错的 guess。我也许会 exceed 它，但我对此表示怀疑。

要找一个 hard upper bound，我们来看看读者最多的 programming blogs 之一：Coding Horror。Jeff Atwood 很慷慨地公开了自己的 traffic stats。谢谢你，Jeff！

![Coding Horror 上的 traffic Distribution。在 peak 时，一个月有 1.7M hits。](https://danluu.com/images/blog-ads/ch_traffic.webp)

他最好的一个月有 1.7M hits，而即使在他定期 blogging 的时候，1.25M 对他而言也不算糟糕的一个月。按今天的 CPM rates 来算，他在 peak 时能有 $1.7k/month，normal month 则有 $1.25k/month。

不过，Jeff Atwood 写的是大家普遍感兴趣的 programming topics，比如 [Markdown](http://blog.codinghorror.com/the-future-of-markdown/) 和 [Ruby](http://blog.codinghorror.com/why-ruby/)，而我在 blog 里写的是一些冷门的东西，比如 [Intel 为什么可能想 add 新的 instructions 来 speed up non-volatile storage](https://danluu.com/clwb-pcommit/)，偶尔再写一篇 [literature review](https://danluu.com/empirical-pl/) 换换口味。我不可能获得与那些写更大众化话题的人一样多的 traffic；即使能达到他们的二分之一，我都会很惊讶，所以 $600/month 似乎是 sustainable income 的一个 hard、而且可能无法达到的 upper bound。

这不算差。扣掉 taxes 后，这笔钱大致能支付我住在 Austin 时的房租；如果我有室友，还能支付房租 + utilities 和其他开销。不过，在极其乐观的 success rate 下，你也不过是勉强支付房租，而与此同时，programming job market 火热到大公司的 mid-level positions 所提供的 total compensation 是美国 median income 的 8x-9x。这就不怎么样了。

更糟的是，这种情况还在随着时间推移而恶化。CPM 自 90 年代以来大约 down 了 5x，而且还在继续 decline。与此同时，使用 ad blockers 的人的 percentage 还在继续 increase。

Premium ads 能获得高出远不止一个 order of magnitude 的 CPM，而且 [sponsorships 还能 fetch 更好的 return](http://daringfireball.net/feeds/sponsors/)，所以情况也许没有我说得那么惨淡。不过，要获得 premium ads，你得吸引特定的 advertisers。对于一个主要由对 low-level shenanigans 感兴趣的 programmers 构成的 audience，哪些 advertisers 会感兴趣呢？我不知道，而且我怀疑，除非我的 traffic 能达到 Jeff Atwood 的 level，否则不值得费力去弄清楚，而我觉得达到那个 level 不太可能。

##### 关于 Alexa Rankings 的一段题外话

Alexa 是怎么回事？为什么有那么多人把它当作 gold standard？理论上，它应该显示一个 site 在过去三个月有多 popular。根据 Alexa，Coding Horror 的 ranked 是 22k，而我的是 162k。我的理解是，traffic 与 rank 的关系是 more than linear，所以你会预期 Coding Horror 的 traffic 远不止我的 7x。不过，如果把 Jeff 过去三个月（Oct 21 - Jan 21）的 stats 和我的作 compare，statcounter 声称他有 78k hits，而我有 298k hits。即使你 assume traffic 与 Alexa rank 的关系仅仅是 linear，direct measurement 与 Alexa 的 estimate 所得出的 relative traffic 之间也存在 28x 的 difference。

我并不是在 claiming，我的 blog 在任何有意义的意义上更 popular -- 如果 Jeff 在过去三个月里 posted 的频率和我一样，我确信他的 traffic 至少会比我多 10x。不过，考虑到 Jeff 现在把大部分时间都花在 blogging 以外的活动上，而且他的 traffic 是他很少 blogs 时所达到的 level，我们两个 sites 的 Alexa ranks 似乎偏得离谱。

此外，Alexa 的 sub-metrics 是 inconsistent 的，而且毫无道理。看看这张 graph，它展示了从家里、学校或工作场所使用这个 site 的 users 的 relative proportion。

![相对而言，每一项都 below average！](https://danluu.com/images/blog-ads/alexa_below_average.webp)

它在每个 category 都是 below average，对于这样的 relative ranking 来说，这应该是 impossible 的。但即使 mathematical impossibility 也阻止不了 Alexa！

#### Traffic（流量）

Ads 会 reduce traffic。具体多少，既取决于 site，也取决于 ads。我可能会在其他时候做一次 literature review，但现在只打算链接到 [Daniel G. Goldstein、Siddharth Suri、R. Preston McAfee、Matthew Ekstrand-Abueg 和 Fernando Diaz](http://www.decisionsciencenews.com/2015/01/02/annoying-animated-ads-may-cost-worth-websites/) 的这一项 result，它试图 quantify cost。

我的意思不是某项特定的 study applies to 在我的 site 上 adding 单个 ad，而是众所周知，adding ads 会 reduces traffic，并且对 long-term user behavior 有某种 effect，而这会带来一些 cost。

如果你看的是类似上文那项 study 的研究，那么 quantify cost 就相对容易；它将“annoying” ads 与“good” ads 进行 compares，看看那些“annoying” ads 的 cost 是多少。而对于 baseline benefit 是 non-monetary 的 personal blog，就更难 quantify 了。

说到底，我从这个 blog 中得到了什么？我能看到的主要 benefits 是：我结识了一些很棒的人，并经常与他们通信，否则我就不会认识他们；我的想法经常能得到很好的 feedback；而且时不时会有人因为看到了我写的一篇相关 post，就联系我，告诉我一份听起来很有意思的工作。

我怀疑自己能否 effectively estimate 我会 lose 的 traffic 的 amount；即使可以，我也怀疑自己能否弄清它与我从 blogging 中得到的 value 之间的 relationship。直觉告诉我，value 是“很多”，而 monetary payoff 大概“并不多”，但这在 at the margin 上意味着什么，并不清楚。

#### Incentives（激励）

人会受到 money 的影响，即使自己没有察觉。我也是人。我可能会为了获得更多 revenue 而做些事情，尽管 dollar amount 很小，而且我不会有意识地花很多精力去 optimizing，只为每月多赚 $5/month。

在这里，这意味着什么？也许我会写更多 blog posts？我曾试着更频繁地把 blog posts 直接写出来，少做一些 editing，得到的 feedback 一致是 positive，所以受到 incentivized 而多写一些，也许并不那么糟。但我总是担心 unconscious bias，也想知道 running ads 还可能对我产生什么其他 effects。

#### Privacy（隐私）

Ad networks 可以通过 ads 来 track 人们。我的印象是，人们主要担心的是 Google 和 Facebook 这样的大公司，它们拥有足够的 information，只要愿意，就能 deanonymize 人们；不过，有些人大概也会担心 Carbon 这样较小的 ad networks。顺便说一句，我很好奇，像 Tapad 和 MediaMath 这样试图进行大量 tracking 的公司，实际上是否比 Yahoo 和 eBay 这样更知名的公司拥有更多关于人们的 data。不过，我怀疑这类 data 是否 publicly available。

#### Paypal（支付平台）

这一点是 Carbon 特有的，但他们通过 PayPal 来 pay out，而 PayPal 可谓臭名昭著：如果你拿到的钱多到你确实想要它，就可能遭到 freezing funds，长达六个月；它还会 pseudo-randomly 地[因为 clerical errors 而 draining 你的 bank account](http://www.jacquesmattheij.com/PayPal+robbed+my+bank+account)。到目前为止，我设法避免了将我的 PayPal account 与 bank account 关联，但如果最终赚到的钱多到我想 withdraw，我就必须这样做，或者通过 intermediary 把钱取出来。

### Conclusion（结论）

running ads 值得吗？我不知道。如果非要猜，我会说不值得。不过我还是会试试，因为我很好奇 data 会是什么样子，而不做些尝试，我就看不到任何 data；但这并不意味着那些 data 能告诉我这样做到底值不值得。

充其量，我能看到我的 blog 在有 ads 和没有 ads 时，click-through rates 有什么 difference。这个 blog 主要通过 word of mouth 传播，所以我真正想看到的是，blog 被分享给其他人的 rate 有什么 difference，但我想不到什么好办法。我可以试着一次连续几个月 globally enabling 或 disabling ads，但月份之间的 variance 太高，即使做上几年，我也不知道能否从中得到好的 data。

_感谢 Anja Boskovic 提供意见、指正与讨论。_

#### Update（更新）

running 一段时间的 ads 后，看起来我的 traffic 中大约有 40% 使用 ad blocker（而我的 traffic 中约有 17% 会 blocks Google Analytics）。我不确定自己该惊讶于这个数字如此之高，还是如此之低。一方面，40% 确实很多！另一方面，尽管有人抱怨 ad blockers 会 slow down browsers，但我的经验是，使用合适的 ad blocker 来 blocking ads 时，web pages 会 load 得快得多，而且我看不出有什么理由不用 blocker。我预计自己的大部分 traffic 来自 programmers，他们都知道 ad blocking 是可以做到的。

有一种 argument 认为 ad blocking 是 piracy 和/或 stealing，但我从未听过有说服力的论证。真要说的话，我认为提出这种 argument 的一些人反而越了界，比如 ars technica 曾经 blocked 使用 ad blockers 的人，后来又退让，只是劝人们对他们的 site disable ad blocking。我想大多数人都会同意，直接劝人们 click on ads 并 commit click fraud 是 unethical 的；要求人们 disable ad blocking，区别只在 degree，而不在 kind。使用 ad blockers 的人 click on ads 的可能性要小得多，因此，让他们 disable ad blockers，以 generate 那些不太可能 convert 的 impressions，在我看来，与让对 product 不感兴趣的人 generate clicks 非常相似。

总之，他们在第一次 payment 后就没有再发来 payment，于是我最终 removing 了这个 ad。传言说，AdSense 会等到即将 payment 时才把人赶走，以便免费获取尽可能多的 impressions，但 AdSense 至少还会通知你。Carbon 却什么也没说就 stopped paying，同时仍在 running 那个 ad。我大概可以找 Carbon 或 BuySellAds 的人问问，但考虑到这个 ad 值不了多少钱，实在不值得为此折腾。

#### 更新 2

距离我说自己永远不可能获得足够的 traffic、靠 blogging 来支付生活开销，已经快两年了。结果证明，这并不是真的！我的 reasoning 是，我通常主要 blog 的是 low-level technical topics，而这些 topics 根本不可能 generate 足够的 traffic，来 generate「真正的」ad revenue。这个 reason 依然和以前一样 valid，但我现在的 blogging 大约一半是 low-level technical 内容，另一半是面向 programmers 的 general-interest topics。

![这个 blog 在 2016 年一个月的 Traffic。大约 3.1M hits。](https://danluu.com/images/blog-ads/2016-month.webp)

这是我过去 30 天的 traffic 的 graph（截至 2016 年 10 月 25 日）。由于这是 Cloudflare 的 requests 的 graph，对大多数 sites 而言，它会严重 overestimate traffic，因为每个 image 和 CSS file 都是一个 request。不过，由于我的绝大多数 traffic 都流向没有 external CSS、也没有 images 的 pages，因此它与我实际的 traffic level 相当接近。15% 的 requests 是 images，10% 是 RSS（我不会把它 count 在内，因为 RSS hits 的 rate 很难与实际读者阅读的 rate 建立 correlation）。但这意味着，75% 的 traffic 看起来是「真正的」，也就是说，这个 site 的 traffic 大约是每月 2.3M hits。按通常的 $1 ad CPM 计算，就是 $2.3k/month，足以支付我分担的家庭开销。

此外，当我观察那些确实在尝试 monetize 自己的 traffic 的 blogs 时，它们往往能以好得多的 rate 来 monetize。例如，[Slate Star Codex 对 6 个月的 ads 收费 $1250，而且似乎正在 running 8 个 ads](https://web.archive.org/web/20190220011804/https://slatestarcodex.com/advertise/)，总计 $20k/yr。作者声称每天获得「10,000 到 20,000 impressions」，也就是大约每月 450k hits。我的 traffic 大约是这个数的 5x。如果我们将其 scale linearly，那可能就是 $100k/yr，而不是 $20k/yr。我觉得有意思的一点是，Slate Star Codex 上的 ads 不会被我的 ad blocker 给 blocked。这似乎是因为作者没有加入某个庞大的 advertising program，而 ad blockers 不会特意去 block 所有 single-site custom ads。我用 Slate Star Codex 作为 example，是因为我觉得它并没有经过特别充分的 ad optimized，而我也怀疑，如果我 run ads，自己不会对 ads 做太多 optimize。

事情已经发展到似乎不 run ads 反而有点不合理的程度了（我怀疑自己从这个 blog 获得的 non-direct value 能否持续 exceed $100k/yr）。我大概「应该」run ads，但我不觉得从 AdSense 或 Carbon 这类服务获得的 revenue 真正值得，而且像 Slate Star Codex 那样 run 自己的 ad program，似乎很麻烦。因为「似乎很麻烦」就放弃 $90k/yr，看起来完全不理性，但事实就是如此。我回头给自己所有的 Amazon links 都 added 了 affiliate code，但如果我对 Amazon 的 payouts 的 estimating 是正确的，那也只会带来不到 $100/month。

我不觉得这一定比我看到的其他人的行为更不理性——我经常和一些人聊天，他们选择为 startups 而不是 large companies 工作，因此放弃了 $200k/yr 甚至更多的收入，而在我看来，这似乎是一种合理的偏好。他们赚的钱「够用」，也喜欢现在的生活。这有什么不对？那么，为什么不 running ads 就不能是一种合理的偏好呢？不过，我还是觉得这很不合理！有几个人建议过 crowdfunding，但收入最高的 programmers 的 exposure 至少比我高一个 order of magnitude，赚到的钱却比我可能从 ads 获得的收入少一个 order of magnitude（像 Casey Muratori、ESR 和 eevee 这样的人，每月收入大约是 $1000/month）。

#### 更新 3

我现在正在尝试[通过 Patreon 接受 donations](https://www.patreon.com/danluu)。我怀疑这不会奏效，但我很乐意看到自己猜错！