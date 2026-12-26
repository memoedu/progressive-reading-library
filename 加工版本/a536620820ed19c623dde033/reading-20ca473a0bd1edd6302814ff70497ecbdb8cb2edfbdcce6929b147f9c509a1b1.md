# Steve Yegge 的预测记录｜Steve Yegge's prediction record

---

## 正文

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

---

## 原文

I try to avoid making predictions[1](https://danluu.com/yegge-predictions/#fn:1). It's a no-win proposition: if you're right, [hindsight bias](https://en.wikipedia.org/wiki/Hindsight_bias) makes it look like you're pointing out the obvious. And most predictions are wrong. Every once in a while when someone does a review of predictions from pundits, they're almost always wrong at least as much as you'd expect from random chance, and then hindsight bias makes each prediction look hilariously bad.

But, occasionally, you run into someone who makes pretty solid non-obvious predictions. I was re-reading some of Steve Yegge's old stuff and it turns out that he's one of those people.

His most famous prediction is probably [the rise of JavaScript](http://steve-yegge.blogspot.com/2007/02/next-big-language.html). This now seems incredibly obvious in hindsight, so much so that the future laid out in Gary Bernhardt's [Birth and Death of JavaScript](https://www.destroyallsoftware.com/talks/the-birth-and-death-of-javascript) seems at least a little plausible. But you can see how non-obvious Steve's prediction was at the time by reading both the comments on his blog, and comments from HN, reddit, and the other usual suspects.

Steve was also crazy-brave enough to [post ten predictions about the future](https://sites.google.com/site/steveyegge2/ten-predictions) in 2004. He says “Most of them are probably wrong. The point of the exercise is the exercise itself, not in what results.”, but the predictions are actually pretty reasonable.

#### Prediction #1: XML databases will surpass relational databases in popularity by 2011

2011 might have been slightly too early and JSON isn't exactly XML, but NoSQL databases have done really well for pretty much the reason given in the prediction, “Nobody likes to do O/R mapping; everyone just wants a solution.”. Sure, [Mongo may lose your data, but it's easy to set up and use](https://www.mongodb.com/presentations/theres-monster-my-closet-architecture-mongodb-powered-event-processing-system).

#### Prediction #2: Someone will make a lot of money by hosting open-source web applications

This depends on what you mean by “a lot”, but this seems basically correct.

> We're rapidly entering the age of hosted web services, and big companies are taking advantage of their scalable infrastructure to host data and computing for companies without that expertise.

For reasons that seem baffling in retrospect, Amazon understood this long before any of its major competitors and was able to get a huge head start on everybody else. Azure didn't get started until 2009, and Google didn't get serious about public cloud hosting until even later.

Now that everyone's realized what Steve predicted in 2004, it seems like every company is trying to spin up a public cloud offering, but the market is really competitive and hiring has become extremely difficult. Despite giving out a large number of offers an integer multiple above market rates, Alibaba still hasn't managed to put together a team that's been able to assemble a competitive public cloud, and companies that are trying to get into the game now without as much cash to burn as Alibaba are having an even harder time.

> For both bug databases and source-control systems, the obstacle to outsourcing them is trust. I think most companies would love it if they didn't have to pay someone to administer Bugzilla, Subversion, Twiki, etc. Heck, they'd probably like someone to outsource their email, too.

A lot of companies have moved both issue tracking and source-control to GitHub or one of its competitors, and even more have moved if you just count source-control. Hosting your own email is also a thing of the past for all but the most paranoid (or most bogged down in legal compliance issues).

#### Prediction #3: Multi-threaded programming will fall out of favor by 2012

Hard to say if this is right or not. Depends on who you ask. This seems basically right for applications that don't need the absolute best levels for performance, though.

> In the past, oh, 20 years since they invented threads, lots of new, safer models have arrived on the scene. Since 98% of programmers consider safety to be unmanly, the alternative models (e.g. CSP, fork/join tasks and lightweight threads, coroutines, Erlang-style message-passing, and other event-based programming models) have largely been ignored by the masses, including me.

Shared memory concurrency is still where it's at for really high performance programs, but Go has popularized CSP; actors and futures are both “popular” on the JVM; etc.

I don't think this was right in 2010, or even now, although we're moving in the right direction. There's a massive amount of dark matter -- programmers who do business logic and don't blog or give talks -- that makes this prediction unlikely to come true in the near future.

It's impossible to accurately measure market share, but basically every language ranking you can find will put [Java in the top 3, with Scala and Clojure not even in the top 10](http://redmonk.com/sogrady/2015/07/01/language-rankings-6-15/). Given the near power-law distribution of measured language usage, Java must still be above 90% share (and that's probably a gross underestimate).

#### Prediction #5: Lisp will be in the top 10 most popular programming languages by 2010

Not even close. Depending on how you measure this, Clojure might be in the top 20 (it is if you believe the Redmonk rankings), but it's hard to see it making it into the top 10 in this decade. As with the previous prediction, there's just way too much inertia here. Breaking into the top 10 means joining the ranks of Java, JS, PHP, Python, Ruby, C, C++, and C#. Clojure just isn't boring enough. C# was able to sneak in by pretending to boring, but Clojure's got no hope of doing that and there isn't really another Dylan on the horizon.

#### Prediction #6: A new internet community-hangout will appear. One that you and I will frequent

This seems basically right, at least for most values of “you”.

> Wikis, newsgroups, mailing lists, bulletin boards, forums, commentable blogs — they're all bullshit. Home pages are bullshit. People want to socialize, and create content, and compete lightly with each other at different things, and learn things, and be entertained: all in the same place, all from their couch. Whoever solves this — i.e. whoever creates AOL for real people, or whatever the heck this thing turns out to be — is going to be really, really rich.

Facebook was founded the year that was written. Zuckerberg is indeed really, really, rich.

#### Prediction #7: The mobile/wireless/handheld market is still at least 5 years out

Five years from Steve's prediction would have been 2009. Although the iPhone was released in 2007, it was a while before sales really took off. In 2009, the majority of phones were feature phones, and Android was barely off the ground.

![Symbian is in the lead until Q4 2010!](https://danluu.com/images/yegge-predictions/phone_sales.jpeg)

Note that this graph only runs until 2013; if you graph things [up to 2015](https://en.wikipedia.org/wiki/Mobile_operating_system) on a linear scale, sales are so low in 2009 that you basically can't even see what's going on.

#### Prediction #8: Someday I will voluntarily pay Google for one of their services

It's hard to tell if this is correct (Steve, feel free to [let me know](https://twitter.com/danluu)), but it seems true in spirit. Google has more and more services that they charge for, and they're even experimenting with [letting people pay to avoid seeing ads](https://www.google.com/contributor/welcome/).

#### Prediction #9: Apple's laptop sales will exceed those of HP/Compaq, IBM, Dell and Gateway combined by 2010

If you include tablets, Apple hit #1 in the market by 2010, but I don't think they do better than all of the old workhorses combined. Again, this seems to underestimate the effect of dark matter, in this case, people buying laptops for boring reasons, e.g., corporate buyers and normal folks who want something under Apple's price range.

#### Prediction #10: In five years' time, most programmers will still be average

More of a throwaway witticism than a prediction, but sure.

That's a pretty good set of predictions for 2004. With the exception of the bit about Lisp, all of the predictions seem directionally correct; the misses are mostly caused by underestimating the sheer about of inertia it takes for a young/new solution to take over.

Steve also has a number of posts that aren't explicitly about predictions that, nevertheless, make pretty solid predictions about how things are today, written way back in 2004. There's [It's Not Software](https://sites.google.com/site/steveyegge2/its-not-software), which was years ahead of its time about how people write “software”, how writing server apps is really different from writing shrinkwrap software in a way that obsoletes a lot of previously solid advice, like Joel's dictum against rewrites, as well as how service oriented architectures look; [the Google at Delphi](https://sites.google.com/site/steveyegge2/google-at-delphi) (again from 2004) correctly predicts the importance of ML and AI as well as Google's very heavy investment in ML; an [old interview where he predicts](https://web.archive.org/web/20060814161212/http://sztywny.titaniumhosting.com/2006/07/23/stiff-asks-great-programmers-answers/) "web application programming is gradually going to become the most important client-side programming out there. I think it will mostly obsolete all other client-side toolkits: GTK, Java Swing/SWT, Qt, and of course all the platform-specific ones like Cocoa and Win32/MFC/"; etc. A number of Steve's internal Google blog posts also make interesting predictions, but AFAIK those are confidential. Of course these all these things seem obvious in retrospect, but that's just part of Steve's plan to pass as a normal human being.

In [a relatively recent post](https://plus.google.com/110981030061712822816/posts/AaygmbzVeRq), Steve throws Jeff Bezos under the bus, exposing him as one of a number of “hyper-intelligent aliens with a tangential interest in human affairs”. While the crowd focuses on Jeff, Steve is able to sneak out the back. But we're onto you, Steve.

Thanks to Leah Hanson, Chris Ball, Mindy Preston, and Paul Gross for comments/corrections.

* * *

1.  When asked about a past prediction of his, Peter Thiel commented that writing is dangerous and mentioned that a professor once told him that writing a book is more dangerous than having a child -- you can always disown a child, but there's nothing you can do to disown a book.

    The only prediction I can recall publicly making is that I've been on [the](https://news.ycombinator.com/item?id=3164452) [record](https://news.ycombinator.com/item?id=4954170) for at least five years saying that, despite the hype, ARM isn't going completely crush Intel in the near future, but that seems so obvious that it's not even worth calling it a prediction. Then again, this was a minority opinion up until pretty recently, so maybe it's not that obvious.

    I've also correctly predicted the failure of a number of chip startups, but since the vast majority of startups fail, that's expected. Predicting successes is much more interesting, and my record there is decidedly mixed. Based purely on who was involved, I thought that SiByte, Alchemy, and PA Semi were good bets. Of those, SiByte was a solid success, Alchemy didn't work out, and PA Semi was maybe break-even.

    [\[return\]](https://danluu.com/yegge-predictions/#fnref:1)