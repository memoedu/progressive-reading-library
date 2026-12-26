我尽量避免作出 predictions[1](https://danluu.com/yegge-predictions/#fn:1)。这是件怎么做都讨不了好的事：如果你说对了，[hindsight bias](https://en.wikipedia.org/wiki/Hindsight_bias) 就会让你看起来只是在指出显而易见的事。而且，大多数 predictions 都是错的。每隔一阵子，就会有人回顾那些评论人士的 predictions，结果几乎总是发现，他们出错的程度至少不亚于 random chance 所能让你预期的程度，而 hindsight bias 又会让每一个 prediction 都显得错得可笑。

不过，偶尔也会碰到一些人，作出的 non-obvious predictions 相当靠谱。我最近重读了 Steve Yegge 以前写的一些东西，发现他就是这样的人。

他最有名的 prediction 大概是 [JavaScript 的崛起](http://steve-yegge.blogspot.com/2007/02/next-big-language.html)。如今回头看，这似乎再明显不过了，以至于 Gary Bernhardt 的 [JavaScript 的诞生与消亡](https://www.destroyallsoftware.com/talks/the-birth-and-death-of-javascript) 所描绘的未来，都显得至少有几分可信。不过，读一读 Steve 的 blog 上的 comments，以及 HN、reddit 和其他那些老地方的 comments，就能看出他的 prediction 在当时有多么 non-obvious。

Steve 还大胆到了近乎疯狂的地步，在 2004 年[发布了关于未来的十个 predictions](https://sites.google.com/site/steveyegge2/ten-predictions)。他说：“其中大多数可能都是错的。这番练习的意义在于练习本身，而不在于得出什么结果。”不过，这些 predictions 实际上相当合理。

#### Prediction #1：到 2011 年，XML databases 的 popularity 将 surpass relational databases

2011 可能稍微早了一点，JSON 也不完全是 XML，不过 NoSQL databases 确实发展得很好，原因基本上就是这条 prediction 所说的：“没人喜欢做 O/R mapping；大家只想要一个 solution。”当然，[Mongo 可能会 lose 你的 data，但它很容易 set up 和 use](https://www.mongodb.com/presentations/theres-monster-my-closet-architecture-mongodb-powered-event-processing-system)。

#### Prediction #2：会有人通过 hosting open-source web applications 赚到很多钱

这取决于你说的“很多”是多少，不过这条看来基本正确。

> 我们正在迅速进入 hosted web services 的时代，大公司正在利用自己的 scalable infrastructure，为没有这方面专长的公司 host data 和 computing。

如今回头看，原因实在令人费解：Amazon 远早于任何主要竞争对手就明白了这一点，因此得以远远领先其他所有人。Azure 直到 2009 年才起步，而 Google 真正认真对待 public cloud hosting，甚至还要更晚。

如今，大家都意识到了 Steve 在 2004 年 predicted 的事情，似乎每家公司都在尝试 spin up 一项 public cloud offering，但 market 的竞争十分激烈，hiring 也变得极其困难。尽管 Alibaba 发出了大量薪酬比 market rates 高出 integer multiple 的 offers，却仍未能组建起一支能够 assemble 出 competitive public cloud 的 team；那些现在才想入场、又没有 Alibaba 那么多钱可烧的公司，日子就更难过了。

> 无论是 bug databases 还是 source-control systems，将它们 outsourcing 的障碍都是 trust。我想，大多数公司都会很乐意不用再花钱雇人 administer Bugzilla、Subversion、Twiki 等东西。说真的，他们大概也希望有人把自己的 email 一并 outsource 了。

许多公司已经将 issue tracking 和 source-control 都 moved 到 GitHub 或它的某个竞争对手那里；如果只算 source-control，已经 moved 的公司就更多了。除了那些最疑神疑鬼的人（或最深陷 legal compliance issues 的人），自己 Hosting email 也已经是过去的事了。

#### Prediction #3：到 2012 年，Multi-threaded programming 将不再受青睐

很难说这条究竟对不对，得看你问谁。不过，对于不需要绝对最佳 performance 水平的 applications 来说，这条似乎基本正确。

> 自从他们 invented threads 以来，在过去的——嗯——20 年里，已经出现了许多新的、更 safer 的 models。由于 98% 的 programmers 都觉得 safety 不够有男子气概，这些 alternative models（例如 CSP、fork/join tasks 和 lightweight threads、coroutines、Erlang-style message-passing，以及其他 event-based programming models）基本上都被大众忽视了，包括我在内。

对于真正 high performance 的 programs，Shared memory concurrency 仍然是王道，不过 Go 已经让 CSP 普及开来；actors 和 futures 在 JVM 上也都很“popular”；诸如此类。

我不认为这在 2010 年是对的，甚至现在也不对，尽管我们正在朝正确的方向前进。这里存在着数量庞大的 dark matter——那些做 business logic，却不写 blog、也不作演讲的 programmers——使得这条 prediction 在近期不太可能成真。

要 accurately measure market share 是不可能的，不过你能找到的几乎所有 language ranking，都会把 [Java 排在 top 3，而 Scala 和 Clojure 甚至进不了 top 10](http://redmonk.com/sogrady/2015/07/01/language-rankings-6-15/)。考虑到 measured language usage 呈现近乎 power-law distribution，Java 的 share 肯定仍在 90% 以上（而这很可能还是严重的 underestimate）。

#### Prediction #5：到 2010 年，Lisp 将跻身最 popular 的 programming languages 中的 top 10

差得远呢。取决于你如何 measure，Clojure 或许能进入 top 20（如果你相信 Redmonk rankings，那它确实在其中），但很难想象它能在这个十年里进入 top 10。与前一条 prediction 一样，这里的 inertia 实在太大了。进入 top 10 意味着加入 Java、JS、PHP、Python、Ruby、C、C++ 和 C# 的行列。Clojure 就是不够无聊。C# 靠着装作无聊的样子混了进去，但 Clojure 根本没希望这么做，而且眼下也确实看不到另一个 Dylan。

#### Prediction #6：一个新的 internet community-hangout 将会出现。一个你我都会常去的地方

这条看来基本正确，至少对“你”的大多数 values 来说是这样。

> Wikis、newsgroups、mailing lists、bulletin boards、forums、commentable blogs——全都是狗屁。Home pages 也是狗屁。人们想要 socialize、create content、在不同事情上彼此小小地较量一下、学点东西、找点乐子：所有这些都要在同一个地方完成，而且全都不用离开自家的沙发。谁能 solves 这个问题——也就是说，谁能为真正的人 creates 一个 AOL，或者不管这玩意儿最后到底会是什么——谁就会变得非常、非常有钱。

Facebook 就是在这段话写下的那一年成立的。Zuckerberg 的确非常、非常有钱。

#### Prediction #7：mobile/wireless/handheld market 至少还要再等 5 年

Steve 作出 prediction 的五年后就是 2009 年。尽管 iPhone 于 2007 年 released，但 sales 真正起飞还是过了一段时间。在 2009 年，大多数 phones 都是 feature phones，而 Android 才刚刚起步。

![Symbian 一直处于领先地位，直到 Q4 2010！](https://danluu.com/images/yegge-predictions/phone_sales.jpeg)

请注意，这张 graph 只到 2013 年；如果你用 linear scale 把情况 graph 到 [2015 年](https://en.wikipedia.org/wiki/Mobile_operating_system)，2009 年的 sales 会低得让你基本看不清当时是什么情况。

#### Prediction #8：总有一天，我会自愿付费使用 Google 的某项 services

很难判断这是否 correct（Steve，欢迎[告诉我](https://twitter.com/danluu)），但它的基本意思似乎是对的。Google 收费的 services 越来越多，他们甚至在尝试[让人们付费以避免看到 ads](https://www.google.com/contributor/welcome/)。

#### Prediction #9：到 2010 年，Apple 的 laptop sales 将 exceed HP/Compaq、IBM、Dell 和 Gateway 的总和

如果把 tablets 也 include 在内，Apple 到 2010 年已经在 market 中达到 #1，但我不认为它比那些老牌主力加起来还强。这似乎又一次 underestimate 了 dark matter 的 effect；这里指的是那些出于无聊理由购买 laptops 的人，例如 corporate buyers，以及想买低于 Apple 的 price range 的产品的普通人。

#### Prediction #10：五年后，大多数 programmers 仍然会是 average

这与其说是 prediction，不如说是随口的一句俏皮话，不过确实如此。

对于 2004 年而言，这是一组相当不错的 predictions。除了关于 Lisp 的那一条之外，所有 predictions 似乎都在方向上是 correct；那些未中的 predictions，大多是因为 underestimating 了一种年轻的／新的 solution 要接管局面所需克服的 inertia 之巨大。

Steve 还有一些早在 2004 年就写下的文章，虽然并不明确以 predictions 为主题，却对今天的情况作出了相当扎实的 predictions。其中有 [它不是 Software](https://sites.google.com/site/steveyegge2/its-not-software)，它在以下问题上的见解领先于时代好几年：人们如何 write “software”，writing server apps 与 writing shrinkwrap software 究竟有何不同，以至于会使许多此前可靠的建议 obsoletes，例如 Joel 反对 rewrites 的格言，以及 service oriented architectures 是什么样的；[Delphi 的 Google](https://sites.google.com/site/steveyegge2/google-at-delphi)（同样写于 2004 年）correctly predicts 了 ML 和 AI 的 importance，以及 Google 在 ML 上的巨额 investment；还有一篇[他在其中作出 predicts 的早年访谈](https://web.archive.org/web/20060814161212/http://sztywny.titaniumhosting.com/2006/07/23/stiff-asks-great-programmers-answers/)：“web application programming 将逐渐成为最重要的 client-side programming。我认为它将在很大程度上 obsolete 所有其他 client-side toolkits：GTK、Java Swing/SWT、Qt，当然还有所有 platform-specific 的那些，例如 Cocoa 和 Win32/MFC/”；等等。Steve 在 Google 内部的一些博客文章也作出了有趣的 predictions，但据我所知，那些都是保密的。当然，这一切事后看来都显而易见，但那不过是 Steve 冒充普通人计划的一部分。

在[一篇相对较近的文章](https://plus.google.com/110981030061712822816/posts/AaygmbzVeRq)中，Steve 把 Jeff Bezos 推了出去，揭露他是那些“对人类事务略有兴趣的超高智商外星人”之一。当众人的注意力都集中在 Jeff 身上时，Steve 就能从后门偷偷溜走。但我们已经识破你了，Steve。

感谢 Leah Hanson、Chris Ball、Mindy Preston 和 Paul Gross 提供意见与更正。

* * *

1.  当被问及自己过去的一项 prediction 时，Peter Thiel 评论说，写作很危险，并提到曾有一位教授告诉他，写一本书比生一个孩子更危险——你总可以不认一个孩子，但对于一本书，你却没有办法与它撇清关系。

    我能想起自己公开作出的唯一 prediction，就是至少五年来，我一直[公开](https://news.ycombinator.com/item?id=3164452)[表示](https://news.ycombinator.com/item?id=4954170)，尽管炒作甚嚣尘上，ARM 在不久的将来并不会彻底 crush Intel，但这似乎显而易见到甚至不值得称为 prediction。不过，直到相当近的时候，这仍然是一种少数派观点，所以它也许并没有那么显而易见。

    我也曾 correctly predicted 一些 chip startups 的 failure，但既然绝大多数 startups 都会 fail，这也在意料之中。Predicting successes 要有意思得多，而我在这方面的记录显然是有对有错。纯粹根据参与者是谁，我当时认为 SiByte、Alchemy 和 PA Semi 都值得押注。其中，SiByte 取得了扎实的 success，Alchemy 没能成功，而 PA Semi 也许是 break-even。

    [\[返回\]](https://danluu.com/yegge-predictions/#fnref:1)