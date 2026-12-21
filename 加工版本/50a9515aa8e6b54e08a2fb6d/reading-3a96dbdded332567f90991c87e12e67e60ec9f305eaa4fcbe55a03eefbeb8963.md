# 编程书籍推荐与避雷｜Programming book recommendations and anti-recommendations

---

## 正文

到处都能看到许多“每个 programmer 都必须读的 12 本 CS 书”之类的书单。这完全是胡说。这个领域太广，几乎没有哪个主题应该成为所有 programmers 的必读内容；即使某个主题确实那么重要，人们的学习偏好也相差太大，不可能有哪一本关于该主题的书对所有人来说都是这个主题最好的书。

这份清单列出了一些主题和书籍：[其中的书我都读过](https://twitter.com/danluu/status/1574819407058325505)，我对相应主题也足够熟悉，能够说说进一步学习它可能让你获得什么，而且我还读过其他书，能够说明为什么你可能会想读这一本，而不是另一本。

### Algorithms / Data Structures / Complexity（算法 / 数据结构 / 复杂度）

你为什么要关心这些？嗯，有个现实的理由：即使你工作中从来不用这些东西，薪酬最高的那些公司大多也会在面试中考你这些内容。撇开这些扯淡的事情，我觉得 algorithms 有用，就像我觉得 math 有用一样。某个特定 algorithm 对某个特定 problem 有用的 probability 很低，但大致了解哪些 problems 属于 solved problems、哪些 problems 是 intractable，以及 approximations 什么时候会 effective，往往很有用。

#### McDowell; [Cracking the Coding Interview](https://www.amazon.com/gp/product/0984782850/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0984782850&linkId=a34501f41a8ccd1ba8d604198c026551)

书里有一些 problems 和 solutions，也有 explanations，难度与 Google、Facebook、Microsoft 等公司的入门岗位面试题相当。我通常会把这本书推荐给那些想通过面试、却并不真想学习 algorithms 的人。它的内容刚好够你应付过去，却并不会真正教你任何东西背后的_为什么_。如果你想真正学习 algorithms 和 data structures，请往下看。

#### Dasgupta, Papadimitriou, and Vazirani; [Algorithms](https://www.amazon.com/gp/product/0073523402/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0073523402&linkId=51557d68c39707af447ec02339249dd1)

在我看来，这本书各方面都很完美。它把 algorithms 划分为不同的 classes（例如 divide and conquer 或 greedy），并教你如何 recognize 应该用哪一类 algorithm 来 solve 某个特定 problem。作为入门书，它的选题很好，篇幅也恰好适合花几个周末读完，里面的 exercises 对入门书来说也很合适。此外，它在各章中间穿插了 sub-questions，让你反思那些 non-obvious 的 ideas，确保你没有遗漏什么。

我知道有些人不喜欢它，因为它相对更 math-y，也更侧重 proof。如果你也是这样，那你大概会更喜欢 Skiena。

#### Skiena; [The Algorithm Design Manual](https://www.amazon.com/gp/product/1848000693/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1848000693&linkId=59bca0c3da96693a0c5384c97f6e59bb)

相当于 Dasgupta 的加长版：更 comprehensive、更 practical，也没那么 math-y。它的相似之处在于，也试图教你如何 identify problems、use 正确的 algorithm，并对 algorithm 给出清晰的 explanation。书中用一些“实战故事”很好地说明了学习这些内容的理由，展示了 algorithms 对 real world programming 的影响。

#### CLRS; [Introduction to Algorithms](https://www.amazon.com/gp/product/0262033844/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0262033844&linkId=f7dc38d160a69e72427774682d9c0bc6)

这本书不知怎么就进了半数“所有 programmers 都必须读的 N 本书”之类的书单，尽管它如此 comprehensive、如此 rigorous，以至于几乎没有 practitioners 真正把它从头到尾读完。作为 algorithms 课程的 textbook，它非常好，因为课程会从中选取一部分主题。作为课程 textbook，它还有个不错的额外优点：其中 exercises 的难度足以用于 graduate level 课程（我那门 grad level algorithms 课的 exercises 大约有一半出自 CLRS，另一半出自 Kleinberg & Tardos），但对大多数人而言，把它当作独立的入门读物实在太不切实际。

举个例子，里面有整整一章讲 Van Emde Boas trees。它们确实很精妙 -- 一个 balanced-tree-like structure 居然能够具有 `O(lg lg n)` 的 insert、delete，以及 find、successor 和 predecessor，这多少有点令人惊讶，但第一次入门 algorithms 不应该包含 Van Emde Boas trees。

#### Kleinberg & Tardos; [Algorithm Design](https://www.amazon.com/gp/product/9332518645/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=9332518645&linkId=284dc1e6677bb43997fac393456bbc70)

我的评价与对 CLRS 的评价相同 -- 它被广泛推荐为入门书，尽管把它当作入门书并不合理。就我个人而言，Kleinberg 的 exposition 比 CLRS 容易理解得多，但也有很多人的感觉正好相反。

#### Demaine; [Advanced Data Structures](http://courses.csail.mit.edu/6.851/spring14/)

这是一套讲座和笔记，并不是一本书，但如果你想要一套连贯的 data structures 资料，讲的是大多数本科课程不太会涉及的内容，而且又没有 comprehensive 到让人难以应付的地步，那么它非常好。这些笔记并不是为独立阅读而设计的，所以如果你还没学过这些内容，最好观看视频。

#### Okasaki; [Purely Functional Data Structures](https://www.amazon.com/gp/product/0521663504/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0521663504&linkId=2638d1c24b973d9ddf71f9968a309fea)

跟着学下来很有意思，但与其他 algorithms 和 data structures 书不同，我至今还没能把这本书里的任何内容 apply 到一个 performance 真正重要的 problem domain 中。

读完这本书后的几年里，每当有人告诉我，对 purely functional lazy data structures 的 performance 进行 reason 并没有那么难，我就会问他们书中某个把我难住的 proof 的一部分。我说的也不是什么晦涩而极难的 exercise。我说的是正文中的某个内容，作者觉得它太 obvious，因而没有解释。没有人能解释清楚。对这类事情进行 Reasoning，比人们常说的更难。

#### Dominus; [Higher Order Perl](http://hop.perl.plover.com/book/)

这是一本温和的 functional programming 入门书，碰巧使用的是 Perl。你大概也可以用 Python 或 Ruby 同样轻松地学完这本书。

如果你一直关注潮流，这本书如今可能显得有些过时，但这只是因为其中许多想法已经成为主流。如果你想知道，为什么应该关心大家一直在谈论的这个“functional programming”，而你听到的一些口号又无法打动你，甚至让你反感（types 是 propositions，它很棒，因为它是 math，等等），不妨给这本书一个机会。

#### Levitin; [Algorithms](https://www.amazon.com/gp/product/0132316811/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0132316811&linkId=26aa7611b1a13ec1c73c2ffe0512a777)

我看到这两段宣传语后，从 amazon 订购了这本书：“其他有助于学习的功能包括 chapter summaries、exercises 的 hints，以及一本详细的 solution manual。”以及“exercise hints 和 chapter summaries 进一步支持了学生的学习。”其中一段甚至就印在书上，但拿到书后，我能找到的 self-study 资源只有一些 yahoo answers 帖子，里面的人在问，到哪里才能找到 hints 或 solutions。

最后我转而读了 Dasgupta，那本书可以从一位作者的网站上免费获取。

#### Mitzenmacher & Upfal; Probability and Computing: [Randomized Algorithms and Probabilistic Analysis](https://www.amazon.com/gp/product/0521835402/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0521835402&linkId=d65b4aa027a011a1a5875776aee9b9d7)

我从这本书中得到的实际收益，大概比其他任何一本 algorithms 书都多。许多 randomized algorithms 都[可以轻而易举地 port 到其他 applications](http://danluu.com/2choices-eviction/)，而且能够大大 simplify 事情。

书中对 probability 的入门介绍已经足够，因此你不需要有任何 probability 背景。另外，其中关于 tails bounds（例如 Chernoff bounds）的内容，对许多 CS theory proofs 都很有用，而我看过的 probability 入门教材都没有涵盖这些内容。

#### Sipser; [Introduction to the Theory of Computation](https://www.amazon.com/gp/product/113318779X/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=113318779X&linkId=aaee0c6fd8df18a1372efdb8295bb426)

这是 theory of computation 的经典入门书。内容包括 Turing machines 等。Proofs 通常以 intuitive 的、“proof sketch”式的详细程度给出。许多重要的 results（例如 Rice's Theorem）被放进了 exercises，因此你确实必须做那些关键的 exercises。可惜，大多数关键的 exercises 都没有 solutions，所以你无法检查自己的作答。

如果想找一本选题更符合当下的书，或许可以看看 [Aurora & Barak](http://theory.cs.princeton.edu/complexity/)。

#### Bernhardt; [Computation](https://www.destroyallsoftware.com/screencasts/catalog/introduction-to-computation)

它 Covers 了 theory of computation 中几个精彩的部分。讲解令人愉悦，有些视频我看了不止一遍，就只是为了看 Bernhardt 讲解。它面向没有 CS 背景的一般 programmer 读者。

#### Kearns & Vazirani; [An Introduction to Computational Learning Theory](https://www.amazon.com/gp/product/0262111934/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0262111934&linkId=373c1d6780793c4552728116254da17c)

这是一本经典著作，但已经过时，而且错误百出，也找不到 errata。当时我想学这些内容，最后只好把两门课的 notes 拼凑起来，一门由 [Klivans](http://www.cs.utexas.edu/~klivans/cl.html) 讲授，另一门由 [Blum](https://www.cs.cmu.edu/~avrim/ML14/) 讲授。

### Operating Systems（操作系统）

你为什么应该关心？对 operating systems 有一点了解，可以节省几天甚至一周的 debugging 时间。这是 [Julia Evans 的博客](http://jvns.ca/)经常谈到的主题，而我自己的经历也印证了这一点。我很难想到，有谁 builds practical systems、对 operating systems 略有了解，却不觉得自己的 operating systems 知识节省了时间。不过，阅读 operating systems 书籍的人本身就存在 bias——他们往往从事相关工作！如果你做的事情确实很 high-level，读这些书可能不会有同样的收获。

#### Silberchatz, Galvin, and Gagne; [Operating System Concepts](https://www.amazon.com/gp/product/1118063333/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1118063333&linkId=c60719f7dd6b3355d7f8535a25d74f07)

在 [comet 那本书](http://pages.cs.wisc.edu/~remzi/OSTEP/)成为标准教材之前，我们在 Wisconsin 用的就是这本。我觉得它还行。它在 high level 上介绍 concepts，也涉及了主要要点，但缺少 technical depth、事物如何 work 的细节、advanced topics，以及清晰的讲解。

#### Cox, Kasshoek, and Morris; [xv6](https://pdos.csail.mit.edu/6.828/2014/xv6/book-rev8.pdf)

这本书很棒！它解释了如何在 real system 中真正 implement 各种东西，而且[随书附带了自己的 OS implementation，你可以拿来动手试试](https://en.wikipedia.org/wiki/Xv6)。作者有意偏重 simple implementations，而不是 optimized 的那些，因此其中使用的 algorithms 和 data structures，往往与你在 production systems 中看到的很不一样。

这本书适合搭配一本讲解更现代的 operating systems 如何 work 的书来读，例如 Love 的 Linux Kernel Development 或 Russinovich 的 Windows Internals。

#### Arpaci-Dusseau and Arpaci-Dusseau; [Operating Systems: Three Easy Pieces](https://www.amazon.com/gp/product/B0722MJYCB/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=B0722MJYCB&linkId=ed01591ad6b853092462c17fb987f11e)

它对各种 OS 主题的讲解都很好。介绍得比我所知道的其他任何 OS 入门书都详细得多。例如，关于 file systems 的章节 describe 了多个 real filessytems 的细节，并 discusses 了 `ext4` 的主要 implementation features。如果说我对这本书有什么批评，那就是它非常侧重 \*nix。书中描述的许多东西，只是 \*nix 中的做法，并不是 inherent 的，但正文大多没有说明，什么时候某件事是 inherent 的，什么时候它只是一个 \*nix implementation detail。

#### Love; [Linux Kernel Development](https://www.amazon.com/gp/product/0672329468/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0672329468&linkId=e20733e35b36d9e4fb51b5db3b74058d)

书名可能有点误导——这基本上是一本讲 Linux kernel 如何 works 的书：各部分如何 fit together，使用了哪些 algorithms 和 data structures，等等。我读的是第 2 版，现在已经相当过时了。第 3 版有一些更新，但也[引入了一些 errors 和 inconsistencies](https://lwn.net/Articles/419855/)，而且仍然过时（它出版于 2010，涵盖的是 2.6.34）。即便如此，要了解一个相对现代的 operating system 如何 works，它仍是一本不错的入门书。

这本书的另一个缺点是，作者每逢比较 Linux 和 Windows，就完全失去了客观性。基本上每次比较时，作者都会说 Linux 显然且无可争辩地做出了正确选择，而 Windows 在干蠢事。总的来说，比起 Windows，我更喜欢 Linux，但 Windows 在不少方面更出色，也有一些方面如今两者不相上下，但 Windows 曾领先多年。不过，你绝不会从这本书中了解到这些方面究竟是什么。

#### Russinovich, Solomon, and Ionescu; [Windows Internals](https://www.amazon.com/gp/product/0735648735/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0735648735&linkId=0d5e22fbe4c2130f4f19196ef2082f57)

这是讲解现代 operating system 如何 works 的最全面的一本书，只不过它恰好讲的是 Windows。我有 \*nix 背景，单是看看其中的差异，就觉得读这本书很有意思。

这绝对不是一本入门书，你在阅读之前应该具备一些 operating systems 知识。如果你打算买这本书的纸质版，不妨等到第 7 版出版（2017 年初）。

#### Downey; [The Little Book of Semaphores](http://greenteapress.com/wp/semaphores/)

它把 operating systems 教科书中通常只占一两节的一个主题，写成了一本独立的 300 页的书。全书由一系列 exercises 组成，有点像 The Little Schemer，但 exposition 更多。它先解释 semaphore 是什么，接着通过一系列 exercises 逐步构建 higher level concurrency primitives。

我刚开始 write threading/concurrency code 时，这本书帮了很大的忙。我认同 [Butler Lampson school of concurrency](http://danluu.com/butler-lampson-1999/)，也就是说，我更喜欢把所有 concurrency-related code 都塞进别人写的 black box 里。但有时候，你不得不自己 write 这个 black box；遇到这种情况，这本书很好地介绍了 write 那种也许、可能、不算完全错误的 concurrent code 所需的思考方式。

我希望有人能按这种风格写一本书，但同时涵盖 lower level 和 higher level 的内容。我很想看到这样的 exercises，不过起点不是 semaphores，而是几种具有不同 memory models 的不同 architectures（比如 x86 和 Alpha）的 instruction-level primitives。如果我如今要 write 棘手的 low-level threading code，极有可能会使用 `c++11` threading primitives，所以我想要一本使用它们而非 semaphores 的书；如果我是针对 `Win32` API 来 write threading code，倒可能会使用 semaphores。不过，既然那样的书并不存在，这本书看起来就是退而求其次的最佳选择了。

听说 Doug Lea 的 [Concurrent Programming in Java](https://www.amazon.com/gp/product/0201310090/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201310090&linkId=72b21afe79c9b254cd4383310cff1e42) 也相当不错，但我只粗略翻过。

### Computer architecture（计算机体系结构）

你为什么应该关心这个？你学到的具体知识和零碎细节，在进行 low-level performance optimizations 时会有用，但真正的价值在于学会如何 reason about performance 与其他因素之间的 tradeoffs，无论那些因素是 power、cost、size、weight，还是别的什么。

理论上，无论 specialization 是什么，都应该教授这种 reasoning，但我的经验是，comp arch 领域的人更有可能“领会”这种 reasoning，并进行 back of the envelope calculations，从而避免自己毫无缘由地损失 2x 或 10x（乃至 100x）的 performance。这听起来显而易见，但我能想到大公司中好几个 production systems，它们白白损失了 10x 到 100x 的 performance，而以其运行的 scale，哪怕 performance 只相差 2x，省下来的钱就足以支付一位 VP 的薪水——这一切仅仅是因为人们没有想透自己的 design 对 performance 的影响。

#### Hennessy & Patterson; Computer Architecture: A Quantitative Approach

这本书教你如何在 multiple constraints（例如 performance、TCO 和 power）下进行 systems design，以及如何 reason about tradeoffs。它只不过主要使用 microprocessors 和 supercomputers 作为例子来讲这些内容。

这本书的新版都有实质性的增补，你确实应该找最新版本。例如，最新版本增加的内容包括一个讲 data center design 的章节，它会回答这样的问题：[有多少 opex/capex 花在 power、power distribution 和 cooling 上，又有多少花在 support staff 和 machines 上](https://danluu.com/datacenter-power/)；使用 lower power machines 对 tail latency 和 result quality 有什么影响（以 bing search results 为例）；以及在 designing 一个 data center 时，还应该考虑哪些其他因素。

本书假定读者具备一些背景知识，不过 appendices 中也介绍了这些背景知识（这些 appendices 可在线免费获取）。

#### Shen & Lipasti: [Modern Processor Design](https://www.amazon.com/gp/product/1478607831/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1478607831&linkId=415aef1c0fccd4f6b5f931dbd63a1852)

它介绍了要 architect 一个 Pentium Pro (1995) 时代的 high performance microprocessor 所需了解的大部分内容。考虑到这种 processor 涉及的 complexity，这绝非易事。此外，它还介绍了一些更 advanced 的思路，以及从各种 workloads 中能 extracted 出多少 parallelism 的 bounds（还有你可以如何进行这样的 calculation）。书中有一个篇幅异乎寻常地大的章节讲 [value prediction](http://pharm.ece.wisc.edu/mikko/oldpapers/asplos7.pdf)，因为这个 concept 是作者们 invented 的，而且在第 1 版出版时仍然很热门。

单论 CPU architecture，这可能是目前能找到的最好的书。

#### Hill, Jouppi, and Sohi, [Readings in Computer Architecture](https://www.amazon.com/gp/product/1558605398/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1558605398&linkId=c066a06415728c60470dbee9a41c79fa)

可以出于历史兴趣来读，也可以看看我们如今把事情解释清楚的能力提高了多少。例如，可以比较 Amdahl 关于 Amdahl's law 的 paper（两页，只给出一个并不直观的 graph，而且没有 formulas），与现代 textbook 中的讲解（一个段落、一个 formula，或许再用一个 graph 来说明，不过通常已经足够清楚，不需要额外的 graph）。

似乎越往前追溯，这个问题就越严重；由于 comp arch 是一个相对年轻的 field，这里的内容其实都不难理解。如果你想看一个鲜明的例子，了解我们把事情解释清楚的能力有了多大进步，可以比较 Maxwell 关于 Maxwell's equations 的原始 paper 与现代对相同内容的讲解。如果你喜欢历史，读起来会很有趣；但如果你只是想学点东西，就有些费劲了。

### Algorithmic game theory / auction theory / mechanism design（算法博弈论 / 拍卖理论 / 机制设计）

你为什么应该关心？世界上一些最大的 tech companies 依靠 ad revenue 运转，而这些 ads 是通过 auctions 售出的。这个 field 解释了它们如何运作，以及为什么这样运作。此外，只要你在琢磨如何 design 能够 allocate resources effectively 的 systems，这些内容就会有用。[1](https://danluu.com/programming-books/#fn:B)

尤其是 incentive compatible mechanism design（大致来说，就是如何 create 这样的 systems：当人们按照自己的 selfish best interest 行事时，它们仍能 provide globally optimal outcomes），应该成为所有在公司里 designs internal incentive systems 的人的必读内容。如果你曾分别在一家“懂得”这一点的大公司和一家不懂的大公司工作过，就会发现，不懂这一点的公司基本上是在把大堆的钱付之一炬，因为那些 set up incentives 的人 created 了极其浪费的 systems。这个 field 为你提供 background，让你理解什么样的 mechanisms 会带来什么样的 outcomes；阅读 case studies 则会让你看到一份很长（而且很有趣）的错误清单，其中的错误可能造成数百万甚至数十亿美元的损失。

#### Krishna; [Auction Theory](https://www.amazon.com/gp/product/0123745071/ref=as_li_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=0123745071&linkCode=as2&tag=abroaview-20&linkId=cc4354c8796c223d9612f5dc12e7afd8)

我上次查看时，如果想找一本 comprehensive、modern 的 auction theory 入门书，这还是唯一的选择。它在第一章介绍经典的 [second price auction result](https://en.wikipedia.org/wiki/Vickrey_auction)，随后继续介绍 risk aversion、bidding rings、interdependent values、multiple auctions、asymmetrical information，以及其他现实中的问题。

相对枯燥。除非你已经对这个主题感兴趣，否则它不太可能激发你的兴趣。需要理解 basic probability 和 calculus。

#### Steighlitz; [Snipers, Shills, and Sharks: eBay and Human Behavior](https://www.amazon.com/gp/product/0691127131/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0691127131&linkId=a0ed27b464ee65f5551f60e3a796cf26)

看起来是为外行设计的一本有趣的 auction theory 入门书。不需要 mathematical background，并且把 math 放到了小字部分。它介绍的内容大概只有 Krishna 的 1/10th，甚至可能还不到。读起来很有趣。

#### Crampton, Shoham, and Steinberg; [Combinatorial Auctions](ftp://cramton.umd.edu/ca-book/cramton-shoham-steinberg-combinatorial-auctions.pdf)

讨论了诸如 FCC spectrum auctions 如何演变成如今的样子，以及 mechanism design 中的“bugs”如何让数亿乃至数十亿美元的收益白白流失。这是那种每章由不同作者撰写的书。尽管如此，它仍然保持了连贯性，我也不介意从头到尾读完。它足够 self-contained，你大概可以不先读 Krishna 就直接读这本，不过我不建议这样做。

#### Shoham and Leyton-Brown; [Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations](http://www.masfoundations.org/)

书名是这本书最糟糕的地方。除此之外，这是一本很不错的 algorithmic game theory 入门书。它介绍了 basic game theory、auction theory，以及其他 CS 从业者可能还不熟悉的经典主题，然后介绍 CS 与这些主题的 intersection。不要求读者在这个主题上具备特定的 background。

#### Nisan, Roughgarden, Tardos, and Vazirani; [Algorithmic Game Theory](https://www.amazon.com/gp/product/0521872820/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0521872820&linkId=7caf296d20541c2fc320dd423ecff19a)

这是对 algorithmic game theory 中各种 results 的 survey。需要相当多的 background（可以考虑先读 Shoham and Leyton-Brown）。例如，第五章基本上就是 Devanur、Papadimitriou、Saberi 和 Vazirani 的 JACM paper，_Market Equilibrium via a Primal-Dual Algorithm for a Convex Program_，只是增加了一些 motivation，并加入了一些 related problems。讲解很好，result 也很有趣（如果你喜欢这类东西的话），但如果你想从头到尾读完一本书，借此入门这个 field，它未必是你想要的。

### 杂项

#### Beyer, Jones, Petoff, and Murphy; [Site Reliability Engineering](https://www.amazon.com/gp/product/149192912X/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=149192912X&linkId=3bfad60d002c35ba1809816e159efd77)

这本书介绍 Google 如何 handles operations。它带有典型的 Google 口吻，令许多有“传统”ops background 的人反感，而且它假定许多事情只有采用 SRE model 才能做到，而实际上，即使不全面采用 SRE，也能做到。

如果想看详细得多的介绍，可以[看看这份关于 Google 的 SRE 书籍的 22 页笔记](https://danluu.com/google-sre-book/)。

#### Fowler, Beck, Brant, Opdyke, and Roberts; [Refactoring](https://www.amazon.com/gp/product/0201485672/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201485672&linkId=72ba04417a765056c7e41111361dcfba)

当年读这本书时，光是关于 code smells 的 section 就让我觉得值回书价。但这本书实在太成功了，以至于 refactoring 和 code smells 的 ideas 都已成为主流。

Steve Yegge 曾[非常精彩地推荐过这本书](https://sites.google.com/site/steveyegge2/ten-great-books)：

> 2003 年 10 月，我第一次读这本书时，感到一阵可怕的寒意，就像你突然意识到，自己这 5 年来每天都是裤子褪到脚踝去上班一样。第二天，我装作若无其事地四处问人：“对了，呃，你当然读过那本，嗯，Refactoring，对吧？哈哈，我之所以问，只是因为我很久以前就读过了，当然不是刚刚才读。”我问了 20 个人，只有 1 个人读过。谢天谢地，原来大家都没提裤子，不是只有我一个人。
> 
> ...
> 
> 如果你是一位相当有经验的 engineer，就会认出书中 80% 或更多的 techniques：这些都是你已经自己摸索出来，并且开始习惯性使用的东西。但它给这些 techniques 都起了名字，并客观地讨论它们的 pros and cons，我觉得这非常有用。而且，它还驳倒了两三种我从刚当 programmer 时起就一直奉为圭臬的 practices。不对你的 code 进行 comment？Local variables 是万恶之源？这家伙是疯子吗？读一读，自己判断吧！

#### Demarco & Lister, [Peopleware](https://www.amazon.com/gp/product/0321934113/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0321934113&linkId=37e2eb92615c6926852e31fa057c3df5)

大学时读这本书，我觉得它很有说服力。它甚至有[各种 studies](https://danluu.com/dunning-kruger/)来支持书中的说法。没有 deadlines 比有 deadlines 更好。Offices 比 cubicles 更好。我聊过的 devs 基本上都赞同这些说法。

但几乎每一家成功的 company 都以相反的方式 run。就连 Microsoft 都在改造办公楼，把 individual offices 改成 open plan layouts。会不会这些东西根本就没那么重要？如果它们真的那么重要，为什么像 Fog Creek 这样深信不疑的 companies，并没有把 competitors 打得落花流水？

这本书迎合了我的 biases，我也很希望它是对的，但 meta evidence 让我想带着 critical eye 重新读一遍，并查阅 primary sources。

#### Drummond; [Renegades of the Empire](https://www.amazon.com/gp/product/0609604163/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0609604163&linkId=367bcc7edf76352c97b6050c04af4aaa)

这本书解释了 Microsoft 的 aggressive culture 是如何变成今天这样的。引言写道：

> 与其说 Microsoft 一定要 hire Gates 的翻版（尽管公司园区里确实有不少这样的人），不如说它要 recruiter 那些与 Gates 有着某些共同的突出 traits 的人——arrogance、aggressiveness 和 high intelligence。
> 
> …
> 
> Gates 因嘲讽别人的 idea 是“愚蠢的”，甚至更糟，是“莫名其妙的”而臭名昭著，他只是想看看对方如何 defends a position。这种 hostile managerial technique 总会沿着 chain of command 蔓延，形成一种 culture of conflict。
> 
> …
> 
> Microsoft 滋养着一种 Darwinian order，在其中，resources 经常为了 power、wealth 和 prestige 而被掠夺和囤积。一位 manager 休假回来，可能会发现自己的地盘已被 rival 洗劫，自己的 project 被划归别人指挥，或者干脆被 canceled

关于在 Microsoft 的 interviewing：

> “你喜欢 Microsoft 的什么？”“Bill 太他妈厉害了，”St. John 说，“我也喜欢大杀四方。我享受干掉 competitors、dominating markets 的感觉。”
> 
> …
> 
> 他不确定自己表现如何，觉得当被问到自己是否“善于与人打交道”时，他搞砸了。“不，我觉得大多数人都是白痴，”St. John 回答。

这些回答正是 Microsoft 想要的。他因此拿到了一份优厚的 offer，对方还展开了猛烈的招揽攻势。

关于 Microsoft 的 developer evangalism：

> 曾经，Microsoft 的 evangelists 通常还被赋予 disrupting competitors 的任务，方式包括出现在对方的 conferences 上，设法进入 standards commitees 后再从中搅局，以及试图 influence the media。
> 
> …
> 
> “我们是 Microsoft 里专门负责操翻 Microsoft 的 competitors 的那帮人”

如果你在考虑去 Microsoft 工作，就读读这本书。尽管书中描述的事情已经过去很久，你今天仍然能在 Microsoft 看到这种 culture 的痕迹。

#### Bilton; [Hatching Twitter](https://www.amazon.com/gp/product/1591847087/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1591847087&linkId=19754f59bce55c3f588419feffb68c87)

这是一本读起来很有趣的书，讲述了 Twitter 早期的 backstabbing、mismangement 和随意的 firings。我说随意，是指据称曾有 critical engineers 被 fired，仅仅是为了让那位“拍板者”向其他重要人物表明，current management 仍然掌着权。

我不认识当时在 Twitter 的人，但我认识很多在下一代 startups 早期就加入的人，有几家 companies 里的人有着相似得令人发毛的经历。如果你正考虑去一家时髦的 startup 工作，就读读这本书。

#### Galenson; [Old Masters and Young Geniuses](https://www.amazon.com/gp/product/0691133808/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0691133808&linkId=9c6bc8a67b097a8f79bc4b10e0243fa0)

这本书讲的是 art，以及 productivity 如何随 age 变化，但如果它的 thesis 是 valid，它可能也 applies to programming。Galenson applies statistics 来 determine art 的“伟大程度”，然后据此 draw conclusions，讨论 artists 的 productivty 如何随着他们 age 的增长而 change。我没有时间详细审视这些 data，所以在有更多空闲之前，我只能对此保持怀疑，不过我觉得，即使对一个怀疑者来说，它也读起来很有趣。

### Math（数学）

你为什么应该关心？单从 ROI 的角度来看，我怀疑对于当下 99% 的工作而言，学习 math 是否“值得”。据我所知，我使用 math 的频率比大多数 programmers 都高，但我也并不经常用它。不过，具备合适的 math background 有时确实能派上用场，而且我真的很喜欢学习 math。你的情况可能不同。

#### Bertsekas; [Introduction to Probability](https://www.amazon.com/gp/product/188652923X/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=188652923X&linkId=31f59f124c2c8a7ee7917b01c7fbed52)

这是一本 Introductory undergrad 教材，相比 epsilon-delta rigor，它更倾向于 intuitive explanations。如果你想做更 rigorous derivations，书末有一些 exercises，会涉及更多细节。

书中有许多 exercises，并且有 solutions 可供查阅，因此是一本适合 self-study 的好教材。

#### Ross; [A First Course in Probability](https://www.amazon.com/gp/product/013603313X/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=013603313X&linkId=ba9a3635504a6aadc9f40d3faf3c8785)

这又是那类定期赶出新版、让学生掏钱买新书的书之一（目前在 Amazon 上的标价高达 $174）[2](https://danluu.com/programming-books/#fn:C)。我在 Wisconsin 修读 probability 时，用的就是这本标准教材，而我真的想不出有哪怕一个人觉得它有帮助。别买。

#### Brualdi; [Introductory Combinatorics](https://www.amazon.com/gp/product/0136020402/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0136020402&linkId=9910ad28e52b0c86afa82f449644458a)

Brualdi 是一位出色的讲师，是我本科期间遇到的最好的讲师之一，但这本书错误百出，讲解也不怎么清楚。自从我用过这本书以来，它已经出了两个新版，但根据 Amazon 上的评论，书里仍然有很多错误。

如果想找一本可替代的 introductory 教材，我听说 [Camina & Lewis 的书](https://www.amazon.com/gp/product/B00F5QU8W4/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=B00F5QU8W4&linkId=77558d398300005cc19a20780da38822)很不错，但我自己没读过。另外，[Lovasz](http://www.amazon.com/Combinatorial-Problems-Exercises-Chelsea-Publishing/dp/0821842625) 是一本很棒的 combinatorics 书，不过算不上 introductory。

#### Apostol; [Calculus](https://www.amazon.com/gp/product/0471000051/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0471000051&linkId=cf7635e3dcc9e368a8ca72ee7a8af3a0)

第 1 卷涵盖了你预期会在 calculus I + calculus II 教材中看到的内容。第 2 卷涵盖 linear algebra 和 multivariable calculus。它先讲 linear algebra，再讲 multivariable calculus，这让 multi-variable calculus 容易理解得多。

从 programming 的角度来看，这也很有道理，因为 calculus 对我的很大一部分价值在于它对 approximations 等的 applications，而按这个顺序来教，这些内容就清楚得多。

如果没有教授或 TA 从旁帮助，用这本书来入门可能会比较吃力。Spring SUMS 系列通常很适合作为各个领域的 self-study 入门读物，但我实际上没有读过他们的 calculus 入门书，所以也没法真心推荐。

#### Stewart; [Calculus](https://www.amazon.com/gp/product/0538497815/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0538497815&linkId=e25774196137c043bb638fdf39bcf473)

这又是那种只做些微不足道的改动，就赶出新版来赚钱的书。我在 Wisconsin 时，这是 non-honors calculus 的标准教材，结果就是，我教了很多人用 Apostol 中讲到的 methods 来做 complex integrals；对许多人来说，这些 methods 要 intuitive 得多。

这本书采取的 approach 是：对于某一 type 的 problem，你应该从许多可能的 formulas 中 pattern match 到一个，然后 apply 这个 formula。Apostol 则更侧重于教你一些技巧和 intuition，让你能把它们 apply 于各种各样的 problems。除非某门课要求买，否则我不明白你为什么要买这本书。

### Hardware basics（硬件基础）

你为什么应该关心？人们经常声称，[要成为一个好的 programmer，你就必须理解自己使用的每一个 abstraction](https://news.ycombinator.com/item?id=12095869)。这纯属胡说。Modern computing 太复杂了，没有任何人能对其中发生的一切真正具备 full-stack understanding。事实上，modern computing 能取得如今这些成果，原因之一正是：即便对你所处 level 以下的大部分 stack 没有 deep understanding，你仍然可以富有成效地工作。

话虽如此，如果你对 software 之下的东西感到好奇，下面这几本书可以带你入门。

#### Nisan & Shocken; [nand2tetris](http://www.nand2tetris.org/)

如果你只想读一份材料，那大概就应该选它。这是一份“101”级别的入门材料，一直深入到 gates 和 Boolean logic。正如名字所暗示的，它会带你从 [NAND gates](https://en.wikipedia.org/wiki/NAND_gate) 一路走到一个能运行的 tetris program。

#### Roth; [Fundamentals of Logic Design](https://www.amazon.com/gp/product/0534378048/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0534378048&linkId=c60cb3be0ffa6e190224ffce81ece8f8)

它对 gates 和 logic design 的介绍，比你在 nand2tetris 中看到的详细得多。书里有大量 exercises，看起来是为 self-study 而设计的。注意，上面的链接指向第 5 版。还有更新、更贵的版本，但它们似乎没有多少改进，新增内容中有很多错误，而且价格贵得多。

#### Weste; Harris, and Bannerjee; [CMOS VLSI Design](https://www.amazon.com/gp/product/0321547748/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0321547748&linkId=6019b50b8c3474e0939bd14e6eabf6bb)

再往 Boolean gates 下面走一个 level，就到了 VLSI，这是一个历史悠久的 acronym（very large scale integration），如今其实已经没什么意义了。

相比其他选择，这本书涉及的内容更广、更深，而且 exposition 清楚。它会 Explores 这个 design space（例如，讲 adders 的部分并不只是以 ad hoc 的方式提及几个不同的 types，而是会 explores 你能做出的所有 tradeoffs。另外，它既有 problems，也有 solutions，因此很适合 self study。

#### Kang & Leblebici; CMOS Digital Integrated Circuits

很久以前，这是 Wisconsin 的标准教材。它难懂到 TA 基本上把 projects 和 exams 所需的几乎所有内容都重新讲解了一遍。我觉得它作为 reference 还可以，但并不是一本适合用来学习的好书。

与 West et al. 相比，Weste 花了更多心思讨论 design 中的 tradeoffs（例如，在 creating 一个 parallel prefix tree adder 时，处于 design space 中某个特定的 point 究竟意味着什么？）。

#### Pierret; [Semiconductor Device Fundamentals](https://www.amazon.com/gp/product/0201543931/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201543931&linkId=bb2f39f1f5776a37b62a2c7e5841d065)

在 VLSI 再往下一个 level，就是 transistors 究竟如何 work。

对 solid state devices 的讲解实在精彩。书中准确把握了你真正理解这些内容所需知道的 fundamentals（例如 band diagrams），然后结合这些 fundamentals 和清晰的讲解，让你对不同 types 的 junctions 和 devices 如何 work 建立良好的 mental model。

它涵盖的内容与 Pierret 相同，但似乎用 mathematical formulas 代替了 Pierret 所追求的 intuitive understanding。

#### Ida; [Engineering Electromagnetics](https://www.amazon.com/gp/product/3319078054/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=3319078054&linkId=700743f63b21bf95abcaa8b4f80dee0d)

在 transistors 再往下一个 level，就是 electromagnetics。

它的厚度是其他入门教材的两到三倍，因为它有更多 worked examples 和 diagrams。它把内容拆成不同 types 的 problems 和 subproblems，让人很容易跟上。对于自学来说，它比 Griffiths 或 Purcell 更适合作为循序渐进的入门书。

#### Shanley; [Pentium Pro and Pentium II System Architecture](https://www.amazon.com/gp/product/0201309734/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201309734&linkId=60d8203080d940d21a7191d5195513a7)

与本节其他书不同，这本书讲的是 practice，而不是 theory。它有点像 Windows Internals，因为它深入介绍了一个真实、正在 working 的 system 的细节。Topics 包括 hardware bus protocols、I/O 究竟如何 works（例如 [APIC](https://en.wikipedia.org/wiki/Advanced_Programmable_Interrupt_Controller)）等。

practical 入门书的问题在于，自 8080 以来，complexity 一直在 exponential increase。越往前追溯，就越容易理解 system 中最重要的组成部分，但这些知识也越不再适用。这本书似乎做出了还不错的折中，因为其中的 bus 和 I/O protocols 必须 handle multiprocessors，而 modern systems 中的许多 elements 在这些 systems 中已经存在，只是 form 更 simpler。

### 未涵盖的内容

在我喜欢的书中，我觉得这里最多只收录了 software 书籍的 25% 和 hardware 书籍的 5%。总体而言，没有列入清单的书更 specialized。这份清单也缺少许多完整的 topic areas，例如 PL、关于如何学习 languages 的 practical 书籍、networking 等。

没有列入某些 topic areas 的原因各不相同；我没有列出任何 PL 书籍，是因为我不读 PL 书籍。我没有列出任何 networking 书籍，是因为虽然读过几本，但我对这个领域了解得还不够，无法真正评价这些书有多大用处。绝大多数 hardware 书籍没有收录，是因为它们涵盖的内容，除非你是 specialist，否则不会关心（例如 [Skew-Tolerant Circuit Design](https://www.amazon.com/gp/product/155860636X/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=155860636X&linkId=495e99808323168df92ec8d4b0b31fca) 或 [Ultrafast Optics](https://www.amazon.com/gp/product/0471415391/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0471415391&linkId=8087c8c45edba5ee615b4043388c9adf)）。math 和 CS theory 等领域也是如此，我没有列出其中一些我认为很棒、但在我日常 programming 生活中有用的 probability 基本为 zero 的书，例如 [Extremal Combinatorics](http://www.thi.informatik.uni-frankfurt.de/~jukna/EC_Book_2nd/index.html)。我也没有收录那些没读完全部或大部分内容的书，除非我停下来是因为书实在太糟糕。这意味着，我没有列出 SICP 和 The Little Schemer 这样尚未读完的经典，因为这些书看起来不错，我只是出于这样或那样的原因没有读完。

这份清单也没有收录许多关于历史和文化的书，例如 Inside Intel 或 Masters of Doom。我可能会在某个时候再补充一些，但我最近一直在做一个尝试，试着更像 Julia Evans 那样写作（意识流，少打草稿或不打草稿）。要写出有意义的评论，我得回头重读那些 10+ 年前读过的书，而这与这次尝试并不十分相符。说到这里，由于这份清单是凭记忆写的，而且几年前我处理掉了几乎所有的书，我大概忘记了不少原本打算加入的书。

\_如果你喜欢这篇文章，你可能也会喜欢 Thomas Ptacek 的 [Application Security Reading List](https://www.amazon.com/gp/richpub/listmania/fullview/R2EN4JTQOCHNBA/ref=cm_lm_pthnk_view?ie=UTF8&lm_bb=)，或[这份 programming blogs 清单](https://danluu.com/programming-blogs/)，后者的写作风格与本文相似\_

\_感谢 @tytr_dev 的评论、更正与讨论。_

* * *

1.  另外，如果你玩 board games，auction theory 能解释为什么通过 auction mechanism 来 fixing game imbalance 是 non-trivial 的，而且往往会让游戏变得更糟。[\[返回\]](https://danluu.com/programming-books/#fnref:B)
2.  我和这些书中某一本的作者聊过。他抱怨说，二手书市场会在几年后毁掉教材的收入，而作者拿到的版税又不多，所以必须定很高的价格，并且每隔几年不断推出新版才能赚钱。如果一位新作者接手的是别人最初写下的经典书籍，这种抱怨就更加严重，因为原作者即使没有为后续版本做任何工作，拿到的版税份额也往往远高于新作者。[\[返回\]](https://danluu.com/programming-books/#fnref:C)

---

## 原文

There are a lot of “12 CS books every programmer must read” lists floating around out there. That's nonsense. The field is too broad for almost any topic to be required reading for all programmers, and even if a topic is that important, people's learning preferences differ too much for any book on that topic to be the best book on the topic for all people.

This is a list of topics and books [where I've read the book](https://twitter.com/danluu/status/1574819407058325505), am familiar enough with the topic to say what you might get out of learning more about the topic, and have read other books and can say why you'd want to read one book over another.

### Algorithms / Data Structures / Complexity

Why should you care? Well, there's the pragmatic argument: even if you never use this stuff in your job, most of the best paying companies will quiz you on this stuff in interviews. On the non-bullshit side of things, I find algorithms to be useful in the same way I find math to be useful. The probability of any particular algorithm being useful for any particular problem is low, but having a general picture of what kinds of problems are solved problems, what kinds of problems are intractable, and when approximations will be effective, is often useful.

#### McDowell; [Cracking the Coding Interview](https://www.amazon.com/gp/product/0984782850/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0984782850&linkId=a34501f41a8ccd1ba8d604198c026551)

Some problems and solutions, with explanations, matching the level of questions you see in entry-level interviews at Google, Facebook, Microsoft, etc. I usually recommend this book to people who want to pass interviews but not really learn about algorithms. It has just enough to get by, but doesn't really teach you the _why_ behind anything. If you want to actually learn about algorithms and data structures, see below.

#### Dasgupta, Papadimitriou, and Vazirani; [Algorithms](https://www.amazon.com/gp/product/0073523402/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0073523402&linkId=51557d68c39707af447ec02339249dd1)

Everything about this book seems perfect to me. It breaks up algorithms into classes (e.g., divide and conquer or greedy), and teaches you how to recognize what kind of algorithm should be used to solve a particular problem. It has a good selection of topics for an intro book, it's the right length to read over a few weekends, and it has exercises that are appropriate for an intro book. Additionally, it has sub-questions in the middle of chapters to make you reflect on non-obvious ideas to make sure you don't miss anything.

I know some folks don't like it because it's relatively math-y/proof focused. If that's you, you'll probably prefer Skiena.

#### Skiena; [The Algorithm Design Manual](https://www.amazon.com/gp/product/1848000693/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1848000693&linkId=59bca0c3da96693a0c5384c97f6e59bb)

The longer, more comprehensive, more practical, less math-y version of Dasgupta. It's similar in that it attempts to teach you how to identify problems, use the correct algorithm, and give a clear explanation of the algorithm. Book is well motivated with “war stories” that show the impact of algorithms in real world programming.

#### CLRS; [Introduction to Algorithms](https://www.amazon.com/gp/product/0262033844/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0262033844&linkId=f7dc38d160a69e72427774682d9c0bc6)

This book somehow manages to make it into half of these “N books all programmers must read” lists despite being so comprehensive and rigorous that almost no practitioners actually read the entire thing. It's great as a textbook for an algorithms class, where you get a selection of topics. As a class textbook, it's nice bonus that it has exercises that are hard enough that they can be used for graduate level classes (about half the exercises from my grad level algorithms class were pulled from CLRS, and the other half were from Kleinberg & Tardos), but this is wildly impractical as a standalone introduction for most people.

Just for example, there's an entire chapter on Van Emde Boas trees. They're really neat -- it's a little surprising that a balanced-tree-like structure with `O(lg lg n)` insert, delete, as well as find, successor, and predecessor is possible, but a first introduction to algorithms shouldn't include Van Emde Boas trees.

#### Kleinberg & Tardos; [Algorithm Design](https://www.amazon.com/gp/product/9332518645/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=9332518645&linkId=284dc1e6677bb43997fac393456bbc70)

Same comments as for CLRS -- it's widely recommended as an introductory book even though it doesn't make sense as an introductory book. Personally, I found the exposition in Kleinberg to be much easier to follow than in CLRS, but plenty of people find the opposite.

#### Demaine; [Advanced Data Structures](http://courses.csail.mit.edu/6.851/spring14/)

This is a set of lectures and notes and not a book, but if you want a coherent (but not intractably comprehensive) set of material on data structures that you're unlikely to see in most undergraduate courses, this is great. The notes aren't designed to be standalone, so you'll want to watch the videos if you haven't already seen this material.

#### Okasaki; [Purely Functional Data Structures](https://www.amazon.com/gp/product/0521663504/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0521663504&linkId=2638d1c24b973d9ddf71f9968a309fea)

Fun to work through, but, unlike the other algorithms and data structures books, I've yet to be able to apply anything from this book to a problem domain where performance really matters.

For a couple years after I read this, when someone would tell me that it's not that hard to reason about the performance of purely functional lazy data structures, I'd ask them about part of a proof that stumped me in this book. I'm not talking about some obscure super hard exercise, either. I'm talking about something that's in the main body of the text that was considered too obvious to the author to explain. No one could explain it. Reasoning about this kind of thing is harder than people often claim.

#### Dominus; [Higher Order Perl](http://hop.perl.plover.com/book/)

A gentle introduction to functional programming that happens to use Perl. You could probably work through this book just as easily in Python or Ruby.

If you keep up with what's trendy, this book might seem a bit dated today, but only because so many of the ideas have become mainstream. If you're wondering why you should care about this "functional programming" thing people keep talking about, and some of the slogans you hear don't speak to you or are even off-putting (types are propositions, it's great because it's math, etc.), give this book a chance.

#### Levitin; [Algorithms](https://www.amazon.com/gp/product/0132316811/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0132316811&linkId=26aa7611b1a13ec1c73c2ffe0512a777)

I ordered this off amazon after seeing these two blurbs: “Other learning-enhancement features include chapter summaries, hints to the exercises, and a detailed solution manual.” and “Student learning is further supported by exercise hints and chapter summaries.” One of these blurbs is even printed on the book itself, but after getting the book, the only self-study resources I could find were some yahoo answers posts asking where you could find hints or solutions.

I ended up picking up Dasgupta instead, which was available off an author's website for free.

#### Mitzenmacher & Upfal; Probability and Computing: [Randomized Algorithms and Probabilistic Analysis](https://www.amazon.com/gp/product/0521835402/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0521835402&linkId=d65b4aa027a011a1a5875776aee9b9d7)

I've probably gotten more mileage out of this than out of any other algorithms book. A lot of randomized algorithms are [trivial to port to other applications](http://danluu.com/2choices-eviction/) and can simplify things a lot.

The text has enough of an intro to probability that you don't need to have any probability background. Also, the material on tails bounds (e.g., Chernoff bounds) is useful for a lot of CS theory proofs and isn't covered in the intro probability texts I've seen.

#### Sipser; [Introduction to the Theory of Computation](https://www.amazon.com/gp/product/113318779X/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=113318779X&linkId=aaee0c6fd8df18a1372efdb8295bb426)

Classic intro to theory of computation. Turing machines, etc. Proofs are often given at an intuitive, “proof sketch”, level of detail. A lot of important results (e.g, Rice's Theorem) are pushed into the exercises, so you really have to do the key exercises. Unfortunately, most of the key exercises don't have solutions, so you can't check your work.

For something with a more modern topic selection, maybe see [Aurora & Barak](http://theory.cs.princeton.edu/complexity/).

#### Bernhardt; [Computation](https://www.destroyallsoftware.com/screencasts/catalog/introduction-to-computation)

Covers a few theory of computation highlights. The explanations are delightful and I've watched some of the videos more than once just to watch Bernhardt explain things. Targeted at a general programmer audience with no background in CS.

#### Kearns & Vazirani; [An Introduction to Computational Learning Theory](https://www.amazon.com/gp/product/0262111934/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0262111934&linkId=373c1d6780793c4552728116254da17c)

Classic, but dated and riddled with errors, with no errata available. When I wanted to learn this material, I ended up cobbling together notes from a couple of courses, one by [Klivans](http://www.cs.utexas.edu/~klivans/cl.html) and one by [Blum](https://www.cs.cmu.edu/~avrim/ML14/).

### Operating Systems

Why should you care? Having a bit of knowledge about operating systems can save days or week of debugging time. This is a regular theme on [Julia Evans's blog](http://jvns.ca/), and I've found the same thing to be true of my experience. I'm hard pressed to think of anyone who builds practical systems and knows a bit about operating systems who hasn't found their operating systems knowledge to be a time saver. However, there's a bias in who reads operating systems books -- it tends to be people who do related work! It's possible you won't get the same thing out of reading these if you do really high-level stuff.

#### Silberchatz, Galvin, and Gagne; [Operating System Concepts](https://www.amazon.com/gp/product/1118063333/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1118063333&linkId=c60719f7dd6b3355d7f8535a25d74f07)

This was what we used at Wisconsin before [the comet book](http://pages.cs.wisc.edu/~remzi/OSTEP/) became standard. I guess it's ok. It covers concepts at a high level and hits the major points, but it's lacking in technical depth, details on how things work, advanced topics, and clear exposition.

#### Cox, Kasshoek, and Morris; [xv6](https://pdos.csail.mit.edu/6.828/2014/xv6/book-rev8.pdf)

This book is great! It explains how you can actually implement things in a real system, and it [comes with its own implementation of an OS that you can play with](https://en.wikipedia.org/wiki/Xv6). By design, the authors favor simple implementations over optimized ones, so the algorithms and data structures used are often quite different than what you see in production systems.

This book goes well when paired with a book that talks about how more modern operating systems work, like Love's Linux Kernel Development or Russinovich's Windows Internals.

#### Arpaci-Dusseau and Arpaci-Dusseau; [Operating Systems: Three Easy Pieces](https://www.amazon.com/gp/product/B0722MJYCB/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=B0722MJYCB&linkId=ed01591ad6b853092462c17fb987f11e)

Nice explanation of a variety of OS topics. Goes into much more detail than any other intro OS book I know of. For example, the chapters on file systems describe the details of multiple, real, filessytems, and discusses the major implementation features of `ext4`. If I have one criticism about the book, it's that it's very \*nix focused. Many things that are described are simply how things are done in \*nix and not inherent, but the text mostly doesn't say when something is inherent vs. when it's a \*nix implementation detail.

#### Love; [Linux Kernel Development](https://www.amazon.com/gp/product/0672329468/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0672329468&linkId=e20733e35b36d9e4fb51b5db3b74058d)

The title can be a bit misleading -- this is basically a book about how the Linux kernel works: how things fit together, what algorithms and data structures are used, etc. I read the 2nd edition, which is now quite dated. The 3rd edition has some updates, but [introduced some errors and inconsistencies](https://lwn.net/Articles/419855/), and is still dated (it was published in 2010, and covers 2.6.34). Even so, it's a nice introduction into how a relatively modern operating system works.

The other downside of this book is that the author loses all objectivity any time Linux and Windows are compared. Basically every time they're compared, the author says that Linux has clearly and incontrovertibly made the right choice and that Windows is doing something stupid. On balance, I prefer Linux to Windows, but there are a number of areas where Windows is superior, as well as areas where there's parity but Windows was ahead for years. You'll never find out what they are from this book, though.

#### Russinovich, Solomon, and Ionescu; [Windows Internals](https://www.amazon.com/gp/product/0735648735/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0735648735&linkId=0d5e22fbe4c2130f4f19196ef2082f57)

The most comprehensive book about how a modern operating system works. It just happens to be about Windows. Coming from a \*nix background, I found this interesting to read just to see the differences.

This is definitely not an intro book, and you should have some knowledge of operating systems before reading this. If you're going to buy a physical copy of this book, you might want to wait until the 7th edition is released (early in 2017).

#### Downey; [The Little Book of Semaphores](http://greenteapress.com/wp/semaphores/)

Takes a topic that's normally one or two sections in an operating systems textbook and turns it into its own 300 page book. The book is a series of exercises, a bit like The Little Schemer, but with more exposition. It starts by explaining what semaphore is, and then has a series of exercises that builds up higher level concurrency primitives.

This book was very helpful when I first started to write threading/concurrency code. I subscribe to the [Butler Lampson school of concurrency](http://danluu.com/butler-lampson-1999/), which is to say that I prefer to have all the concurrency-related code stuffed into a black box that someone else writes. But sometimes you're stuck writing the black box, and if so, this book has a nice introduction to the style of thinking required to write maybe possibly not totally wrong concurrent code.

I wish someone would write a book in this style, but both lower level and higher level. I'd love to see exercises like this, but starting with instruction-level primitives for a couple different architectures with different memory models (say, x86 and Alpha) instead of semaphores. If I'm writing grungy low-level threading code today, I'm overwhelmingly likely to be using `c++11` threading primitives, so I'd like something that uses those instead of semaphores, which I might have used if I was writing threading code against the `Win32` API. But since that book doesn't exist, this seems like the next best thing.

I've heard that Doug Lea's [Concurrent Programming in Java](https://www.amazon.com/gp/product/0201310090/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201310090&linkId=72b21afe79c9b254cd4383310cff1e42) is also quite good, but I've only taken a quick look at it.

### Computer architecture

Why should you care? The specific facts and trivia you'll learn will be useful when you're doing low-level performance optimizations, but the real value is learning how to reason about tradeoffs between performance and other factors, whether that's power, cost, size, weight, or something else.

In theory, that kind of reasoning should be taught regardless of specialization, but my experience is that comp arch folks are much more likely to “get” that kind of reasoning and do back of the envelope calculations that will save them from throwing away a 2x or 10x (or 100x) factor in performance for no reason. This sounds obvious, but I can think of multiple production systems at large companies that are giving up 10x to 100x in performance which are operating at a scale where even a 2x difference in performance could pay a VP's salary -- all because people didn't think through the performance implications of their design.

#### Hennessy & Patterson; Computer Architecture: A Quantitative Approach

This book teaches you how to do systems design with multiple constraints (e.g., performance, TCO, and power) and how to reason about tradeoffs. It happens to mostly do so using microprocessors and supercomputers as examples.

New editions of this book have substantive additions and you really want the latest version. For example, the latest version added, among other things, a chapter on data center design, and it answers questions like, [how much opex/capex is spent on power, power distribution, and cooling, and how much is spent on support staff and machines](https://danluu.com/datacenter-power/), what's the effect of using lower power machines on tail latency and result quality (bing search results are used as an example), and what other factors should you consider when designing a data center.

Assumes some background, but that background is presented in the appendices (which are available online for free).

#### Shen & Lipasti: [Modern Processor Design](https://www.amazon.com/gp/product/1478607831/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1478607831&linkId=415aef1c0fccd4f6b5f931dbd63a1852)

Presents most of what you need to know to architect a high performance Pentium Pro (1995) era microprocessor. That's no mean feat, considering the complexity involved in such a processor. Additionally, presents some more advanced ideas and bounds on how much parallelism can be extracted from various workloads (and how you might go about doing such a calculation). Has an unusually large section on [value prediction](http://pharm.ece.wisc.edu/mikko/oldpapers/asplos7.pdf), because the authors invented the concept and it was still hot when the first edition was published.

For pure CPU architecture, this is probably the best book available.

#### Hill, Jouppi, and Sohi, [Readings in Computer Architecture](https://www.amazon.com/gp/product/1558605398/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1558605398&linkId=c066a06415728c60470dbee9a41c79fa)

Read for historical reasons and to see how much better we've gotten at explaining things. For example, compare Amdahl's paper on Amdahl's law (two pages, with a single non-obvious graph presented, and no formulas), vs. the presentation in a modern textbook (one paragraph, one formula, and maybe one graph to clarify, although it's usually clear enough that no extra graph is needed).

This seems to be worse the further back you go; since comp arch is a relatively young field, nothing here is really hard to understand. If you want to see a dramatic example of how we've gotten better at explaining things, compare Maxwell's original paper on Maxwell's equations to a modern treatment of the same material. Fun if you like history, but a bit of slog if you're just trying to learn something.

### Algorithmic game theory / auction theory / mechanism design

Why should you care? Some of the world's biggest tech companies run on ad revenue, and those ads are sold through auctions. This field explains how and why they work. Additionally, this material is useful any time you're trying to figure out how to design systems that allocate resources effectively.[1](https://danluu.com/programming-books/#fn:B)

In particular, incentive compatible mechanism design (roughly, how to create systems that provide globally optimal outcomes when people behave in their own selfish best interest) should be required reading for anyone who designs internal incentive systems at companies. If you've ever worked at a large company that "gets" this and one that doesn't, you'll see that the company that doesn't get it has giant piles of money that are basically being lit on fire because the people who set up incentives created systems that are hugely wasteful. This field gives you the background to understand what sorts of mechanisms give you what sorts of outcomes; reading case studies gives you a very long (and entertaining) list of mistakes that can cost millions or even billions of dollars.

#### Krishna; [Auction Theory](https://www.amazon.com/gp/product/0123745071/ref=as_li_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=0123745071&linkCode=as2&tag=abroaview-20&linkId=cc4354c8796c223d9612f5dc12e7afd8)

The last time I looked, this was the only game in town for a comprehensive, modern, introduction to auction theory. Covers the classic [second price auction result](https://en.wikipedia.org/wiki/Vickrey_auction) in the first chapter, and then moves on to cover risk aversion, bidding rings, interdependent values, multiple auctions, asymmetrical information, and other real-world issues.

Relatively dry. Unlikely to be motivating unless you're already interested in the topic. Requires an understanding of basic probability and calculus.

#### Steighlitz; [Snipers, Shills, and Sharks: eBay and Human Behavior](https://www.amazon.com/gp/product/0691127131/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0691127131&linkId=a0ed27b464ee65f5551f60e3a796cf26)

Seems designed as an entertaining introduction to auction theory for the layperson. Requires no mathematical background and relegates math to the small print. Covers maybe, 1/10th of the material of Krishna, if that. Fun read.

#### Crampton, Shoham, and Steinberg; [Combinatorial Auctions](ftp://cramton.umd.edu/ca-book/cramton-shoham-steinberg-combinatorial-auctions.pdf)

Discusses things like how FCC spectrum auctions got to be the way they are and how “bugs” in mechanism design can leave hundreds of millions or billions of dollars on the table. This is one of those books where each chapter is by a different author. Despite that, it still manages to be coherent and I didn't mind reading it straight through. It's self-contained enough that you could probably read this without reading Krishna first, but I wouldn't recommend it.

#### Shoham and Leyton-Brown; [Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations](http://www.masfoundations.org/)

The title is the worst thing about this book. Otherwise, it's a nice introduction to algorithmic game theory. The book covers basic game theory, auction theory, and other classic topics that CS folks might not already know, and then covers the intersection of CS with these topics. Assumes no particular background in the topic.

#### Nisan, Roughgarden, Tardos, and Vazirani; [Algorithmic Game Theory](https://www.amazon.com/gp/product/0521872820/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0521872820&linkId=7caf296d20541c2fc320dd423ecff19a)

A survey of various results in algorithmic game theory. Requires a fair amount of background (consider reading Shoham and Leyton-Brown first). For example, chapter five is basically Devanur, Papadimitriou, Saberi, and Vazirani's JACM paper, _Market Equilibrium via a Primal-Dual Algorithm for a Convex Program_, with a bit more motivation and some related problems thrown in. The exposition is good and the result is interesting (if you're into that kind of thing), but it's not necessarily what you want if you want to read a book straight through and get an introduction to the field.

### Misc

#### Beyer, Jones, Petoff, and Murphy; [Site Reliability Engineering](https://www.amazon.com/gp/product/149192912X/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=149192912X&linkId=3bfad60d002c35ba1809816e159efd77)

A description of how Google handles operations. Has the typical Google tone, which is off-putting to a lot of folks with a “traditional” ops background, and assumes that many things can only be done with the SRE model when they can, in fact, be done without going full SRE.

For a much longer description, [see this 22 page set of notes on Google's SRE book](https://danluu.com/google-sre-book/).

#### Fowler, Beck, Brant, Opdyke, and Roberts; [Refactoring](https://www.amazon.com/gp/product/0201485672/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201485672&linkId=72ba04417a765056c7e41111361dcfba)

At the time I read it, it was worth the price of admission for the section on code smells alone. But this book has been so successful that the ideas of refactoring and code smells have become mainstream.

Steve Yegge has [a great pitch for this book](https://sites.google.com/site/steveyegge2/ten-great-books):

> When I read this book for the first time, in October 2003, I felt this horrid cold feeling, the way you might feel if you just realized you've been coming to work for 5 years with your pants down around your ankles. I asked around casually the next day: "Yeah, uh, you've read that, um, Refactoring book, of course, right? Ha, ha, I only ask because I read it a very long time ago, not just now, of course." Only 1 person of 20 I surveyed had read it. Thank goodness all of us had our pants down, not just me.
> 
> ...
> 
> If you're a relatively experienced engineer, you'll recognize 80% or more of the techniques in the book as things you've already figured out and started doing out of habit. But it gives them all names and discusses their pros and cons objectively, which I found very useful. And it debunked two or three practices that I had cherished since my earliest days as a programmer. Don't comment your code? Local variables are the root of all evil? Is this guy a madman? Read it and decide for yourself!

#### Demarco & Lister, [Peopleware](https://www.amazon.com/gp/product/0321934113/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0321934113&linkId=37e2eb92615c6926852e31fa057c3df5)

This book seemed convincing when I read it in college. It even had [all sorts of studies](https://danluu.com/dunning-kruger/) backing up what they said. No deadlines is better than having deadlines. Offices are better than cubicles. Basically all devs I talk to agree with this stuff.

But virtually every successful company is run the opposite way. Even Microsoft is remodeling buildings from individual offices to open plan layouts. Could it be that all of this stuff just doesn't matter that much? If it really is that important, how come companies that are true believers, like Fog Creek, aren't running roughshod over their competitors?

This book agrees with my biases and I'd love for this book to be right, but the meta evidence makes me want to re-read this with a critical eye and look up primary sources.

#### Drummond; [Renegades of the Empire](https://www.amazon.com/gp/product/0609604163/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0609604163&linkId=367bcc7edf76352c97b6050c04af4aaa)

This book explains how Microsoft's aggressive culture got to be the way it is today. The intro reads:

> Microsoft didn't necessarily hire clones of Gates (although there were plenty on the corporate campus) so much as recruiter those who shared some of Gates's more notable traits -- arrogance, aggressiveness, and high intelligence.
> 
> …
> 
> Gates is infamous for ridiculing someone's idea as “stupid”, or worse, “random”, just to see how he or she defends a position. This hostile managerial technique invariably spread through the chain of command and created a culture of conflict.
> 
> …
> 
> Microsoft nurtures a Darwinian order where resources are often plundered and hoarded for power, wealth, and prestige. A manager who leaves on vacation might return to find his turf raided by a rival and his project put under a different command or canceled altogether

On interviewing at Microsoft:

> “What do you like about Microsoft?” “Bill kicks ass”, St. John said. “I like kicking ass. I enjoy the feeling of killing competitors and dominating markets”.
> 
> …
> 
> He was unsure how he was doing and thought he stumbled then asked if he was a "people person". "No, I think most people are idiots", St. John replied.

These answers were exactly what Microsoft was looking for. They resulted in a strong offer and an aggresive courtship.

On developer evangalism at Microsoft:

> At one time, Microsoft evangelists were also usually chartered with disrupting competitors by showing up at their conferences, securing positions on and then tangling standards commitees, and trying to influence the media.
> 
> …
> 
> "We're the group at Microsoft whose job is to fuck Microsoft's competitors"

Read this book if you're considering a job at Microsoft. Although it's been a long time since the events described in this book, you can still see strains of this culture in Microsoft today.

#### Bilton; [Hatching Twitter](https://www.amazon.com/gp/product/1591847087/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=1591847087&linkId=19754f59bce55c3f588419feffb68c87)

An entertaining book about the backstabbing, mismangement, and random firings that happened in Twitter's early days. When I say random, I mean that there were instances where critical engineers were allegedly fired so that the "decider" could show other important people that current management was still in charge.

I don't know folks who were at Twitter back then, but I know plenty of folks who were at the next generation of startups in their early days and there are a couple of companies where people had eerily similar experiences. Read this book if you're considering a job at a trendy startup.

#### Galenson; [Old Masters and Young Geniuses](https://www.amazon.com/gp/product/0691133808/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0691133808&linkId=9c6bc8a67b097a8f79bc4b10e0243fa0)

This book is about art and how productivity changes with age, but if its thesis is valid, it probably also applies to programming. Galenson applies statistics to determine the "greatness" of art and then uses that to draw conclusions about how the productivty of artists change as they age. I don't have time to go over the data in detail, so I'll have to remain skeptical of this until I have more free time, but I think it's interesting reading even for a skeptic.

### Math

Why should you care? From a pure ROI perspective, I doubt learning math is “worth it” for 99% of jobs out there. AFAICT, I use math more often than most programmers, and I don't use it all that often. But having the right math background sometimes comes in handy and I really enjoy learning math. YMMV.

#### Bertsekas; [Introduction to Probability](https://www.amazon.com/gp/product/188652923X/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=188652923X&linkId=31f59f124c2c8a7ee7917b01c7fbed52)

Introductory undergrad text that tends towards intuitive explanations over epsilon-delta rigor. For anyone who cares to do more rigorous derivations, there are some exercises at the back of the book that go into more detail.

Has many exercises with available solutions, making this a good text for self-study.

#### Ross; [A First Course in Probability](https://www.amazon.com/gp/product/013603313X/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=013603313X&linkId=ba9a3635504a6aadc9f40d3faf3c8785)

This is one of those books where they regularly crank out new editions to make students pay for new copies of the book (this is presently priced at a whopping $174 on Amazon)[2](https://danluu.com/programming-books/#fn:C). This was the standard text when I took probability at Wisconsin, and I literally cannot think of a single person who found it helpful. Avoid.

#### Brualdi; [Introductory Combinatorics](https://www.amazon.com/gp/product/0136020402/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0136020402&linkId=9910ad28e52b0c86afa82f449644458a)

Brualdi is a great lecturer, one of the best I had in undergrad, but this book was full of errors and not particularly clear. There have been two new editions since I used this book, but according to the Amazon reviews the book still has a lot of errors.

For an alternate introductory text, I've heard good things about [Camina & Lewis's book](https://www.amazon.com/gp/product/B00F5QU8W4/ref=as_li_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=B00F5QU8W4&linkId=77558d398300005cc19a20780da38822), but I haven't read it myself. Also, [Lovasz](http://www.amazon.com/Combinatorial-Problems-Exercises-Chelsea-Publishing/dp/0821842625) is a great book on combinatorics, but it's not exactly introductory.

#### Apostol; [Calculus](https://www.amazon.com/gp/product/0471000051/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0471000051&linkId=cf7635e3dcc9e368a8ca72ee7a8af3a0)

Volume 1 covers what you'd expect in a calculus I + calculus II book. Volume 2 covers linear algebra and multivariable calculus. It covers linear algebra before multivariable calculus, which makes multi-variable calculus a lot easier to understand.

It also makes a lot of sense from a programming standpoint, since a lot of the value I get out of calculus is its applications to approximations, etc., and that's a lot clearer when taught in this sequence.

This book is probably a rough intro if you don't have a professor or TA to help you along. The Spring SUMS series tends to be pretty good for self-study introductions to various areas, but I haven't actually read their intro calculus book so I can't actually recommend it.

#### Stewart; [Calculus](https://www.amazon.com/gp/product/0538497815/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0538497815&linkId=e25774196137c043bb638fdf39bcf473)

Another one of those books where they crank out new editions with trivial changes to make money. This was the standard text for non-honors calculus at Wisconsin, and the result of that was I taught a lot of people to do complex integrals with the methods covered in Apostol, which are much more intuitive to many folks.

This book takes the approach that, for a type of problem, you should pattern match to one of many possible formulas and then apply the formula. Apostol is more about teaching you a few tricks and some intuition that you can apply to a wide variety of problems. I'm not sure why you'd buy this unless you were required to for some class.

### Hardware basics

Why should you care? People often claim that, [to be a good programmer, you have to understand every abstraction you use](https://news.ycombinator.com/item?id=12095869). That's nonsense. Modern computing is too complicated for any human to have a real full-stack understanding of what's going on. In fact, one reason modern computing can accomplish what it does is that it's possible to be productive without having a deep understanding of much of the stack that sits below the level you're operating at.

That being said, if you're curious about what sits below software, here are a few books that will get you started.

#### Nisan & Shocken; [nand2tetris](http://www.nand2tetris.org/)

If you only want to read one single thing, this should probably be it. It's a “101” level intro that goes down to gates and Boolean logic. As implied by the name, it takes you from [NAND gates](https://en.wikipedia.org/wiki/NAND_gate) to a working tetris program.

#### Roth; [Fundamentals of Logic Design](https://www.amazon.com/gp/product/0534378048/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0534378048&linkId=c60cb3be0ffa6e190224ffce81ece8f8)

Much more detail on gates and logic design than you'll see in nand2tetris. The book is full of exercises and appears to be designed to work for self-study. Note that the link above is to the 5th edition. There are newer, more expensive, editions, but they don't seem to be much improved, have a lot of errors in the new material, and are much more expensive.

#### Weste; Harris, and Bannerjee; [CMOS VLSI Design](https://www.amazon.com/gp/product/0321547748/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0321547748&linkId=6019b50b8c3474e0939bd14e6eabf6bb)

One level below Boolean gates, you get to VLSI, a historical acronym (very large scale integration) that doesn't really have any meaning today.

Broader and deeper than the alternatives, with clear exposition. Explores the design space (e.g., the section on adders doesn't just mention a few different types in an ad hoc way, it explores all the tradeoffs you can make. Also, has both problems and solutions, which makes it great for self study.

#### Kang & Leblebici; CMOS Digital Integrated Circuits

This was the standard text at Wisconsin way back in the day. It was hard enough to follow that the TA basically re-explained pretty much everything necessary for the projects and the exams. I find that it's ok as a reference, but it wasn't a great book to learn from.

Compared to West et al., Weste spends a lot more effort talking about tradeoffs in design (e.g., when creating a parallel prefix tree adder, what does it really mean to be at some particular point in the design space?).

#### Pierret; [Semiconductor Device Fundamentals](https://www.amazon.com/gp/product/0201543931/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201543931&linkId=bb2f39f1f5776a37b62a2c7e5841d065)

One level below VLSI, you have how transistors actually work.

Really beautiful explanation of solid state devices. The text nails the fundamentals of what you need to know to really understand this stuff (e.g., band diagrams), and then uses those fundamentals along with clear explanations to give you a good mental model of how different types of junctions and devices work.

Covers the same material as Pierret, but seems to substitute mathematical formulas for the intuitive understanding that Pierret goes for.

#### Ida; [Engineering Electromagnetics](https://www.amazon.com/gp/product/3319078054/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=3319078054&linkId=700743f63b21bf95abcaa8b4f80dee0d)

One level below transistors, you have electromagnetics.

Two to three times thicker than other intro texts because it has more worked examples and diagrams. Breaks things down into types of problems and subproblems, making things easy to follow. For self-study, A much gentler introduction than Griffiths or Purcell.

#### Shanley; [Pentium Pro and Pentium II System Architecture](https://www.amazon.com/gp/product/0201309734/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0201309734&linkId=60d8203080d940d21a7191d5195513a7)

Unlike the other books in this section, this book is about practice instead of theory. It's a bit like Windows Internals, in that it goes into the details of a real, working, system. Topics include hardware bus protocols, how I/O actually works (e.g., [APIC](https://en.wikipedia.org/wiki/Advanced_Programmable_Interrupt_Controller)), etc.

The problem with a practical introduction is that there's been an exponential increase in complexity ever since the 8080. The further back you go, the easier it is to understand the most important moving parts in the system, and the more irrelevant the knowledge. This book seems like an ok compromise in that the bus and I/O protocols had to handle multiprocessors, and many of the elements that are in modern systems were in these systems, just in a simpler form.

### Not covered

Of the books that I've liked, I'd say this captures at most 25% of the software books and 5% of the hardware books. On average, the books that have been left off the list are more specialized. This list is also missing many entire topic areas, like PL, practical books on how to learn languages, networking, etc.

The reasons for leaving off topic areas vary; I don't have any PL books listed because I don't read PL books. I don't have any networking books because, although I've read a couple, I don't know enough about the area to really say how useful the books are. The vast majority of hardware books aren't included because they cover material that you wouldn't care about unless you were a specialist (e.g., [Skew-Tolerant Circuit Design](https://www.amazon.com/gp/product/155860636X/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=155860636X&linkId=495e99808323168df92ec8d4b0b31fca) or [Ultrafast Optics](https://www.amazon.com/gp/product/0471415391/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0471415391&linkId=8087c8c45edba5ee615b4043388c9adf)). The same goes for areas like math and CS theory, where I left off a number of books that I think are great but have basically zero probability of being useful in my day-to-day programming life, e.g., [Extremal Combinatorics](http://www.thi.informatik.uni-frankfurt.de/~jukna/EC_Book_2nd/index.html). I also didn't include books I didn't read all or most of, unless I stopped because the book was atrocious. This means that I don't list classics I haven't finished like SICP and The Little Schemer, since those book seem fine and I just didn't finish them for one reason or another.

This list also doesn't include many books on history and culture, like Inside Intel or Masters of Doom. I'll probably add more at some point, but I've been trying an experiment where I try to write more like Julia Evans (stream of consciousness, fewer or no drafts). I'd have to go back and re-read the books I read 10+ years ago to write meaningful comments, which doesn't exactly fit with the experiment. On that note, since this list is from memory and I got rid of almost all of my books a couple years ago, I'm probably forgetting a lot of books that I meant to add.

\_If you liked this, you might also like Thomas Ptacek's [Application Security Reading List](https://www.amazon.com/gp/richpub/listmania/fullview/R2EN4JTQOCHNBA/ref=cm_lm_pthnk_view?ie=UTF8&lm_bb=) or [this list of programming blogs](https://danluu.com/programming-blogs/), which is written in a similar style\_

\_Thanks to @tytr_dev for comments/corrections/discussion._

* * *

1.  Also, if you play board games, auction theory explains why fixing game imbalance via an auction mechanism is non-trivial and often makes the game worse. [\[return\]](https://danluu.com/programming-books/#fnref:B)
2.  I talked to the author of one of these books. He griped that the used book market destroys revenue from textbooks after a couple years, and that authors don't get much in royalties, so you have to charge a lot of money and keep producing new editions every couple of years to make money. That griping goes double in cases where a new author picks up a book classic book that someone else originally wrote, since the original author often has a much larger share of the royalties than the new author, despite doing no work no the later editions. [\[return\]](https://danluu.com/programming-books/#fnref:C)