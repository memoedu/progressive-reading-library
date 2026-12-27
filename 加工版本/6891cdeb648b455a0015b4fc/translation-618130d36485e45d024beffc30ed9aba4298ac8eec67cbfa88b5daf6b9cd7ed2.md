为什么如今人们如此关注 hardware power consumption？这个问题的一些常见回答是，[power 对 phones、tablets 和 laptops 至关重要](http://www.vox.com/2015/3/9/8178213/apple-macbook-all-batteries)，以及[我们能在一个 modern chip 上放入的 silicon 比我们能够 effectively use 的还多](ftp://ftp.cs.utexas.edu/pub/dburger/papers/ISCA11.pdf)。2001 年，[Patrick Gelsinger 观察到，如果 scaling 继续保持当时的 rates](http://ieeexplore.ieee.org/xpl/login.jsp?tp=&arnumber=912412&url=http%3A%2F%2Fieeexplore.ieee.org%2Fxpls%2Fabs_all.jsp%3Farnumber%3D912412)，chips 的 power density 到 2005 年就会达到 nuclear reactor 的水平，到 2010 年达到 rocket nozzle 的水平，到 2015 年达到太阳表面的水平，这意味着 power density 不可能沿着当时的路径继续发展。尽管这在当时已经相当明显，但如今已是 2015 年，我们可以更加确信，power density 并没有继续以 unbounded rates 增长。无论如何，portables 的重要性和 scaling limits 都是成立且重要的原因，但既然人们已经广泛讨论过它们，我想谈一个被低估的原因。

人们经常关注 portable market，因为它正在 cannibalizing desktop market，但那并不是唯一的 growth market——servers 也变得比 desktops 更重要，而且 power 对 servers 确实非常重要。为了理解 power 为什么对 servers 很重要，我们来看看 [Hennessy & Patterson](http://www.amazon.com/gp/product/012383872X/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=012383872X&linkCode=as2&tag=abroaview-20&linkId=Y6Z2OBCUCR72ALEB) 中关于 run 一个 datacenter 需要多少 cost 的一些 calculations。

其中一个问题是，你要为 power 多次付费。一部分 power 在 substation 处 lost，尽管我们可能不必直接为此付费。接着，在 UPS 中 storing energy 时，我们又 lose 了更多。下方的 figure 标明是 6%，但 smaller scale datacenters 很容易 lose 两倍于此的量。之后，在将 power stepping down 到 server 能够 accept 的 voltage 时，我们又 lose 了更多 power。对于一个相当 efficient 的 setup 来说，这已经是超过 10% 的 loss。

之后，在 server 的 power supply 中，我们将 voltage stepping down 到 computer 内部有用的 levels，又 lose 了更多 power，这通常又是约 10% 的 loss（下方的 figure 中没有画出）。

![来自 Hennessy & Patterson 的 Power conversion figure，他们从 Hamilton 处转载了这张 figure](https://danluu.com/images/datacenter-power/power_conversion.webp)

然后，一旦我们将 power 送入 servers，它就会 turned into waste heat。为了防止 servers melting，我们还得为用于 cool 它们的 power 付费。[Barroso and Holzle](http://www.morganclaypool.com/doi/abs/10.2200/S00193ED1V01Y200905CAC006) estimated，一个 datacenter 所 drawn 的 power 中，30%-50% 用于 chillers，另外 10%-20% 用于 [CRAC](http://www.dchuddle.com/2011/crac-v-crah/)（air circulation）。这意味着，server 中每使用一 watt 的 power，我们就要额外支付 1-2 watts 的 support power 的费用。

而要真正获得所有这些 power，我们还得为将 power 送入 datacenter 并输送到其各处所需的 infrastructure 付费。Hennessy & Patterson estimate，某个示例 datacenter 的 $90M cost（仅包括 facilities——不包括 servers）中，82% 与 power 和 cooling 有关[1](https://danluu.com/datacenter-power/#fn:E)。该 datacenter 中的 servers 估计仅 cost $70M。直接 compare 这些 numbers 并不公平，因为 servers 需要 replaced 的频率高于 datacenters；一旦考虑 datacenter 整个 lifetime 内的 cost，在 servers 的 lifetime 为 3 年、infrastructure 的 lifetime 为 10-15 年时，power 和 cooling 的 amortized cost 就占 total cost 的 33%。

如果我们考察所有 costs，其 breakdown 如下：

| category | % |
| --- | --- |
| server machines | 53 |
| power & cooling infra | 20 |
| power use | 13 |
| networking | 8 |
| other infra | 4 |
| humans | 2 |

Power use 和人员是 operating datacenter 的 cost（OPEX），而 server machines、networking、power & cooling infra 和其他 infra 则是 capital expenditures，需要在 datacenter 的 lifetime 内 amortized（CAPEX）。

Computation 会 uses 大量 power。[我们过去在廉价的 sources of power 附近建造 steel mills](http://www.datacenterknowledge.com/archives/2010/05/19/microsoft-building-new-data-center-in-quincy/)，但[如今我们在那里建造 datacenters](http://www.datacenterknowledge.com/archives/2010/05/19/microsoft-building-new-data-center-in-quincy/)。随着公司开始考虑 applications 的 full cost，我们看到越来越多的 power optimized solutions[2](https://danluu.com/datacenter-power/#fn:1)。遗憾的是，这确实很难。在 software 方面，除了 toy microbenchmark examples 之外，[人们仍然没有充分理解 writing power efficient code 的 best practices](http://arcade.cs.columbia.edu/energy-oopsla14.pdf)。在 hardware 方面，Intel 最近发布了新一代 chips，其 performance per watt 有 significantly improved，但 absolute performance 并没有比上一代好多少。在 hardware accelerator 方面，一些大公司正在为 specific computations 构建 dedicated power-efficient hardware。但使用现有 tools 时，hardware accelerators 的成本高昂，以至于 dedicated hardware 只有对最大的公司才有意义。这个问题没有简单的答案。

如果你喜欢这篇文章，你可能也会喜欢 [Hennessy & Patterson](http://www.amazon.com/gp/product/012383872X/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=012383872X&linkCode=as2&tag=abroaview-20&linkId=Y6Z2OBCUCR72ALEB) 的第 6 章，其中不仅逐步介绍了 power 的 cost，还介绍了若干与 datacenter performance 和 cost 有关的 back of the envelope calculations。

这篇文章写得仓促，还请见谅。我在为一次面试签署 NDA 前不久匆匆写下了这些内容。我预计会在面试中了解到一些相关信息，因此希望确保在有任何可能受到 NDA 所涵盖信息影响之前，就把自己的想法写下来。

感谢 Justin Blank 的评论、指正和讨论。

* * *

1.  尽管这个 figure 被广泛 cited，但我不确定它的 original source。这可能是整篇文章中最可疑的 figure。Hennessy & Patterson cite 了“Hamilton 2010”，这似乎是指[这个 presentation](http://mvdirona.com/jrh/TalksAndPapers/JamesHamilton_GenomicsCloud20100608.pdf)。那个 presentation 并没有明确交代这个 number 的 source，尽管 [Hamilton 的这篇文章确实为那个 figure cite 了一个 reference](http://perspectives.mvdirona.com/2008/11/cost-of-power-in-large-scale-data-centers/)，但该 citation 指向[这篇文章](http://blogs.msdn.com/b/the_power_of_software/archive/2008/09/19/intense-computing-or-in-tents-computing.aspx)，而它似乎谈的是将 datacenters 放进帐篷，而不是 infrastructure 中 dedicated to power 和 cooling 的 fraction。

    其他一些 works，[例如这篇](http://science.energy.gov/~/media/ascr/ascac/pdf/meetings/mar09/Reed.pdf)，cite 了[这篇文章](http://www.electronics-cooling.com/2007/02/in-the-data-center-power-and-cooling-costs-more-than-the-it-equipment-it-supports/)。然而，那篇文章并没有在任何地方直接给出 82%，而且其中有若干 estimates，作者也承认它们非常 rough，并使用了这样的限定语：“尽管作者确实指出，这个 equation 周围存在 large error band，但它对于 capturing infrastructure cost 的 magnitude 非常有用。”

    [\[返回\]](https://danluu.com/datacenter-power/#fnref:E)
2.  话虽如此，power 并不是一切——Reddi et al. 考察了针对一个 real workload（MS Bing），用 low-power chips replacing conventional chips，并发现，尽管 power use per query 得到了 improvement，tail latency 却 increased significantly，尤其是在 servers heavily loaded 时。由于 Bing 有一种 mechanism，会在 latency thresholds 被 hit 时使 query-related computations terminate early，结果就是 latency 更高，同时 search quality degraded。[\[返回\]](https://danluu.com/datacenter-power/#fnref:1)