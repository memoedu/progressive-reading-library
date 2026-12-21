我的一个熟人，姑且叫他 Mike，在 Microsoft 的 contract role 被 laid off 后，正在找工作；我认识的许多人都有过这样的遭遇。和我一样，Mike 在 industry 已有 11 年。和我不同的是，他在时髦的 companies 里没多少熟人，于是我把他的 resume 转给了一些我认识的 engineers，他们所在的 companies 都在急切地 hiring。我的 engineering 朋友们觉得 Mike 的 resume 没问题，但大多数 recruiters 在 resume screening phase 就 rejected 了他。

我问他为什么被 rejected 时，通常得到的回答是：

1.  Tech experience 属于 irrelevant tech
2.  "Experience 太 random，涉及 payments、mobile、data analytics 和 UX。"
3.  Contractors 通常在 technically 方面不是最强的

这个回答来自一位 recruiter，由一位 engineer 转述给我；那位 engineer 对 recruiter 的回答感到难以置信。为了方便称呼，姑且把这家 company 叫作 TrendCo。数以千计的 companies 声称自己拥有 world class engineers、只 hire 最优秀的人，等等，它就是其中之一。这里说的是某一家具体的 company，但它代表了一大类 companies，也代表了 Mike 得到的那些回答。

总之，(1) 的潜台词是：“Mike 是个 .NET dev，而我们不喜欢有 Windows experience 的人”。

我熟悉 TrendCo 的 tech stack，好几位 employees 都告诉过我，那是“一场灾难”。他们的 core systems 在不到 1k QPS 时就 top out，这曾导致它们在 load 下 go down。Mike 曾参与的 systems 能够 handle 高出 multiple orders of magnitude 的 load，但显然，他的 experience 是 irrelevant。

(2) 很难理解。我去 TrendCo 参加过 interviewed，他们的一个卖点就是：这是一家 startup，你可以在这里做许多不同的事情。TrendCo 几乎只 hires generalists，但显然，Mike 对他们来说太 general 了。

把 (3) 和 (1) 放在一起，就能看出 TrendCo 对 Mike 真正的不满是什么。他不是他们喜欢的类型。TrendCo 的 median employee 是刚从大概五所“top” schools 之一毕业、拥有 0-2 年 experience 的人。他们也有一些 experienced hires，但不多，而且他们大多数 experienced hires 的 resume 上都有一些时髦的经历，而不是像 Microsoft 这样乏味的老 company。

无论你是否认为，偏爱某种类型并 rejecting 不属于这种类型的人有什么不妥，正如 [Thomas Ptacek 所指出的](https://news.ycombinator.com/item?id=11290662)，如果你偏爱的类型与其他所有人争抢的类型相同，那么“你就是在和 market 上最富有（或 funding 最过剩）的 tech companies competing for talent”。

如果[你看看 new grad hiring data](https://docs.google.com/spreadsheets/u/1/d/1UnLz40Our1Ids-O0sz26uPNCF6cQjwosrZQY4VLdflU/htmlview?pli=1&sle=true#)，就会发现，FB 似乎在向没有任何 experience 的人提供 > $100k/ 的 salary、$100k 的 signing bonus，以及 $150k 的 RSUs，amortized total comp 为 > $160k/yr，其中第一年为 $240k。Google 的 package 包含 > $100k 的 salary、在 $10k 左右浮动的 variable signing bonus，以及 $187k 的 RSUs。这比 FB 略低，但远高于大多数声称只 hire 最优秀者的 companies 愿意为 new grad 支付的金额。请记住，[对于 contested candidates，compensation 可能高得多](https://danluu.com/startup-tradeoffs/#fn:C)，而且[如果你不是见识过如今 competitive offers 是什么样的 hiring manager，那么 experienced candidates 的 compensation 很可能比你想象的更高](https://news.ycombinator.com/item?id=11314449)。

由于追逐拥有最抢手 qualifications 的人，TrendCo 把自己的选择缩小到了两种：要么为 employees 支付高得离谱的价钱，要么提供 non-competitive compensation packages。TrendCo 选择了后者，这在一定程度上解释了为什么他们的 senior devs 在比例上如此之少 -- 随着你变得更 senior，compensation delta 也会 increases；当你提供的金额比 competition 少 $150k/yr 时，你必须拿出极有说服力的 pitch，才能让某个人选择 TrendCo。而随着人们积累更多 experience，他们就越不容易相信 pitch 中解释 stock options 值多少钱的那部分。

先说清楚，我对有时髦 backgrounds 的人没有任何意见。我认识许多这样的人，他们有无可挑剔的 interviewing skills，上次找工作时拿到了 5-10 个 strong offers。我和这样一个人共事过：他刚出校门，total comp package 就超过了 $200k/yr，而且他值得每一分钱。但请稍微想一想。他有来自六家不同 companies 的 strong offers，而他最多只会 accept 其中一个。把午餐和 phone screens 算在内，这些 companies 每家平均花了八个小时 interviewing 他。而且，因为实在太想 hire 他，那些真正认真的 companies 每家又平均投入了五个小时的 engineer time，试图说服他接受自己的 offer。由于这些 companies 平均只有 ⅙ 的 chance 能 hiring 到这个人，它们至少得花费 expected (8+5) \* 6 = 78 小时的 engineer time[1](https://danluu.com/programmer-moneyball/#fn:T)。有出色 backgrounds 的人，平均而言确实很出色，但他们真的很难 hire。hire 那些被 underrated 的人要容易得多，尤其是当你支付的并不是 market rates 时。

我从桌子的两边都见识过这种对 hiring 时髦 backgrounds 人选的过度执着，而从哪一边看，它都很荒谬。

在 hiring 中负责 referring 的一边，我曾试图让自己所在的一家 startup 去 hire 我见过的最有趣、最有创造力的 programmer。他因为大学时的 low GPA，多年来一直处于令人惋惜的 underemployed 状态。我们拒绝了 hire 他，而我得到的解释是，他的 low GPA 意味着他不可能很聪明。多年后，Google 决定给他一个机会，此后他一直干得极其出色。实际上，是他说服我加入了 Google，而[在 Google，我曾试图 hire 一位我认识的最 productive 的 programmers，他却很快因为不够 technical 而被一位 recruiter rejected](https://danluu.com/tech-discrimination/)。

在 hiring 中作为 candidate 的一边，我既经历过备受追捧，也经历过几乎 unhireable。我的 undergrad 是在 Wisconsin 读的，它是那 25 所自称 top 10 cs/engineering school 的 schools 之一，所以我毕业时，recruiters 几乎踏破了我的门槛。但这很荒唐 -- 我上过 Wisconsin，并不能说明我这个人有什么特别；我只是碰巧在 Wisconsin 州长大。如果我在 Utah 长大，我大概最后就会去 Utah 上学。我和上过 Utah、Boise State 这类 schools 的人交流过，他们接受的 education 和我的基本一样。Wisconsin 作为 engineering school 的 rank，来自那里有做出出色 research 的 professors，而这充其量也只是与[实际 teaching undergrads 的 effectiveness](https://danluu.com/teach-debugging/) weakly correlated。尽管我得到的 engineering education 和你在其他数百所 schools 都能得到的一样，我却非常轻松地拿到了 interviews，并找到了一份很棒的工作。

我在 [Centaur](https://www.amazon.com/gp/product/B01FSZU6FK/ref=as_li_qf_asin_il_tl?ie=UTF8&tag=abroaview-20&creative=9325&linkCode=as2&creativeASIN=B01FSZU6FK&linkId=d15e514c6ecefa224be8f05d4d5837e3) 的那份好工作上一干就是 7.5 年。在 Austin 那些已有些年头的 hardware companies 中，Centaur 的声誉相当好，我在当地的 hardware companies 找工作也很容易。但我不知道有哪个 software 圈的人听说过 Centaur，因此，我在大多数 software companies 连 interview 都拿不到。甚至有几次，我有非常有力的 internal referrals，recruiters 却仍然不愿和我谈；我觉得这很好笑，我的朋友们则觉得很沮丧。

即使能拿到 interviews，过程也往往不顺利。典型的 rejection reason 大致是：“我们这里每天 process 数百万笔 transactions，确实需要一位拥有更多 relevant experience、无需 ramping up 就能 handle 这些事情的人”。后来 Google 决定给我一个机会，我成了一个 project 中第二个开始认真钻研 deep learning performance 的人；直到我加入前不久，它还只是一个 20%-time project。[我们 built 了世界上最快的 deep learning system](https://www.google.com/patents/US20160342889)。据我所知，他们现在已经做到了那个 project 的 Nth generation，但即便是我们 built 的 first generation，在之后好几年里，per-rack performance 和 performance per dollar 都比外面任何其他 production system 更好（当然，不包括那个 project 的 follow-ons）。

在 Google 时，总有 recruiters 联系我，向我介绍 job opportunities。现在我到了乏味的老 Microsoft，主动联系我的 recruiters 就远没有那么多了。我一直在考虑找工作[2](https://danluu.com/programmer-moneyball/#fn:P)，也想知道，真去找的话，我会有多时髦。irrelevant tech 方面的 Experience？符合！Random experience？符合！Contractor？这个倒不是。不过三条里占了两条，也算不错。

我这里想说的，并不是我个人怎么样。而是有这么一个人[3](https://danluu.com/programmer-moneyball/#fn:M)，在不同时期对 employers 的 attractiveness 有天壤之别，主要原因却是一些与实际 productivity 没多大关系的 superficial factors。在最终进入 Google 的人中，这种故事非常常见。如果你在他们去 Google 工作之前就 hired 了他们，你或许能捡到大便宜！但没有人（除了 Google）愿意冒这个险。多花钱换来一个 known quantity，确实有它的道理，但像 TrendCo 这样不愿多花钱的 company，却只盯着有时髦 resumes 的人，从而 cripples 自己的 hiring pipeline。如果你在一个人去 Google 工作之前不愿 hire 他，之后却愿意，那么你主要知道的，无非是这个人在 whiteboard algorithms quizzes 上 above average（或者某天运气不错）。

我并不是要专门针对 TrendCo 这样的 startups。乏味的老 companies 也有自己那一套对时髦 background 的定义。我有一位急切想 hire 人的朋友，却无法处理我转给他的一些 resumes，因为他的 group 不被允许 hire 没有 degree 的人。我认识的另一个人也面临类似处境，因为他的 group 有一条 bright-line rule，导致他们 reject 目前没有 employed 的人。

这些 decisions 对 companies 而言不仅是 non-optimal，还在 employment outcomes 中造成了 path dependence，使个别好（或坏）的 events 伴随人们数十年。在各种 fields 关于 career earnings 的 literature 中，你都能看到类似的 effects[4](https://danluu.com/programmer-moneyball/#fn:C)。

[Thomas Ptacek 有这么一段精彩的话](https://news.ycombinator.com/item?id=7260087)：“我们 interview 的一些人，此前唯一的 work experience 是 "Line of Business .NET Developer"，结果他们却向我们展示如何为 elliptic curve partial nonce bias attacks write exploits，其中涉及 Fourier transforms，以及需要 run 6 小时的 BKZ lattice reduction steps。”如果你所在的 company 不会因为人不够时髦就不假思索地 reject，你就会听到许多这样的故事。我共事过的一些最优秀的人，上过你从未听说的 schools，也在你从未听说的 companies 工作过，后来才进入 Google。有些人至今仍在你从未听说的 companies。

如果你读过 [Zach Holman](https://zachholman.com/talk/firing-people) 的文章，或许还记得，当他说自己被 fired 时，有人回应道：“如果 employer 已经决定 fire 你，那么你不仅在工作上失败了，作为一个人，你也失败了。”许多人把 employment status 和 credentials 当作衡量个人 inherent worth 的 measures。但这些 success 标志的很大一部分，更不用说 success 本身，其实都来自运气。

### Solutions（解决办法）？

我能理解为什么会这样。在 individual level，我们很容易犯 [fundamental attribution error](https://en.wikipedia.org/wiki/Fundamental_attribution_error)。在 organizational level，fast growing organizations 把很大一部分时间耗在 interviews 上，而减少 interviewing 所花时间的显而易见的办法，就是只 interview 那些 qualifications “好”的人。遗憾的是，当你和其他所有人都在追逐同一个极小的人群时，这样做是 counterproductive 的。

下面是一些初步想法。我欢迎更好的建议！

#### Moneyball（魔球）

Billy Beane 和 Paul Depodesta 接手了 Oakland A's，这支 baseball franchise 的 budget 远不及 top teams。他们寻找那些相对于其 price 而言被 statistically underrated 的 players，并“hiring”他们，由此打造出了一支可以说是 baseball 中最好的 team。我觉得这件事真正令人惊讶的地方在于，他们公开谈论了自己的做法，随后 Michael Lewis 还为此写了一本名为 [Moneyball](https://www.amazon.com/gp/product/0393324818/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0393324818&linkId=65d86d3a72b4c1ba73e8d3d52796eae1) 的书。尽管如此广为人知，仍然过了好几年，才有足够多的 competitors 充分领会其中的门道，使得 A's 的 strategy 不再为他们带来巨大的 edge。

在 software hiring 中，你能看到一模一样的情况。Thomas Ptacek 至少有五年、甚至更长时间，一直在谈论他们如何在 Matasano hired 那些 unusually effective 的人。Google 的大人物经常谈论他们掌握的 hiring data，以及哪些做法没有奏效。我记得他们多年前就谈过，专注于 top schools 并不 effective，也没有找来 performance 更好的 employees，但这并没有阻止 TrendCo 将 hiring efforts 集中在 top schools 上。

#### Training / mentorship（培训 / 导师指导）

你会看到很多关于 moneyball 的讨论，但不知为什么，人们对……trainingball？Practiceball？就没那么热衷了。随你怎么称呼这种做法：找来那些不是“最好的”的人，再教他们如何成为“最好的”。

这又是一件很容易从 sports 的角度看出 impact 的事，因为有大量优质的 performance data。既然正值 basketball season，不妨以 college basketball 为例，我们可以 identify 出少数几个 programs，它们经常接收平平无奇的 inputs，却 produce 出好的 outputs。而且，它们面对的是这样一群 competitors：每支 team 都理应 coach 和 train 自己的 players。

至于 tech companies，大部分 competition 甚至根本没有尝试。在 median large company，你会参加几天的“orientation”，内容主要是些 legal 的官样文章和 paperwork，偶尔还会有“training”，通常就是一组 videos 和一组 multiple-choice questions，提供这些是出于 compliance 的原因，而不是为了教会任何人什么。你还会被 assigned 一位 mentor，而此人很可能不会提供任何实际的 mentorship。Startups 往往还要更糟！要做得比这好并不难。

考虑到 companies 为 [hiring 和 retaining](https://news.ycombinator.com/item?id=11314449) “最好的”人花了多少钱，你会以为它们至少会拿出其中一部分（non-zero）用于 training。同样奇怪的是，companies 在试图 recruit 时，也不更多地重视 training 和 mentorship。我在特定 roles 中学到的特定东西，对我而言极其宝贵，但几乎每次都不是一次幸运的巧合，就是我特意争取来的。大多数 companies 并不重视这些。当然，recruiters 会告诉你：“你在这里学到的东西会比在 Google 多得多，这会让你更有价值”，暗示这值得你接受 $150k/yr 的 pay cut；但如果你问他们，具体做了什么来营造比 Google 更好的 learning environment，他们从来都给不出好答案。

#### Process / tools / culture（流程 / 工具 / 文化）

我曾在两家 companies 工作，它们都有实际上近乎 infinite 的 resources 可以投入 tooling。其中一家，我们姑且叫它 ToolCo，对 tooling 非常认真，并在 tools 上投入巨大。人们描述那里的 tooling 时，会说“神奇”“我见过最好的”，以及“我不敢相信这竟然能做到”。我能理解为什么。比如，如果你想 build 一个有数百万 lines of code 的 project，它们的 build system 能让这个过程耗时介于 5s 和 20s 之间（假设你没有 enable [LTO](https://en.wikipedia.org/wiki/Interprocedural_optimization)，或其他任何不能被 parallelized 的东西）[5](https://danluu.com/programmer-moneyball/#fn:B)。在平常一天的工作中，你会用到多个看起来很神奇的 tools，因为它们远远领先于外界能用到的东西。

另一家 company，我们姑且叫它 ProdCo，[对 tooling 只是嘴上说说，并不真正重视它](http://yosefk.com/blog/people-can-read-their-managers-mind.html)。人们描述 ProdCo 的 tools 时，会说“world class 的糟糕 software”“我的 productive 程度比以前在其他任何地方都低了 2x”，以及“我不敢相信这竟然能做到”。ProdCo 有一篇关于一个新的 build system 的 paper；其中宣称的 parallelization/caching 所带来的 speedup、onboarding time，以及 reliability 的 numbers，比 ToolCo 对应的 numbers 至少差 two orders of magnitude。而且，根据我的经验，实际 numbers 比 paper 中宣称的还要差。在 ProdCo 工作的一天里，你会使用多个 tools，它们在多个 dimensions 上都比 ToolCo 对应的 tools 差 multiple orders of magnitude。这类事情积累起来，很容易就产生比“只 hiring 最好的人”更大的影响。

Processes 和 culture 也很重要。我曾在一个既不 use version control、也没有 bug tracker 的 team 工作。[Joel test](http://www.joelonsoftware.com/articles/fog0000000043.html) 中每一个不假思索就该做对的 item，都有一些 teams 会作出错误的选择。

虽然我只在一个完全 failed Joel test 的 team 工作过（它们的得分是 12 分中的 1 分），但我工作过的每个 team 都有明显的 deficiencies，从 technically 来说，fix 它们都很 trivial（但有时从 culturally 来说却很 difficult）。在 Google 时，我们 team 分处不同 locations 的两半之间有非常严重的 communication problems。我的 fix 简单得不能再简单：我开始为我们所有的 local meetings 和 discussions 打出 meeting notes，并接受 remote team 就 notes 中令他们意外的事情提出的 questions。这是任何人都能做的事，却为整个 team 带来了巨大的 productivity improvement。我真的从来没有遇到过这样的 environment：你无法用如此 trivial 的事情来 massively improve productivity。有时人们并不同意（例如，让那个不 use version control 的 team 开始 use version control 就花了好几个月），不过那是另一篇文章的话题了。

在大多数 companies，Programmers 都被严重 underutilized 了。[hiring “最好的人”，然后又束缚他们](https://danluu.com/wat/)，有什么意义呢？你可以 hiring 那些并不起眼的人，并为他们创造 success 的条件，从而取得更好的 results，而且[这样便宜得多](https://twitter.com/patio11/status/706884144538648576)。

### Conclusion（结论）

刚开始 programming 时，我经常听人说 programmers 很接地气，不像那些穿着西装、打着领带，仿佛有统一制服的精英主义者。你甚至可以穿 T 恤上班！但如果你觉得 programmers 不搞精英主义，不妨哪天穿着西装、打着领带去参加 interview 试试。你得格外努力，才能证明自己不是一个糟糕的 cultural fit。我们总觉得，自己和那些以貌取人的行业不一样，但我们做的其实是同一件事，只不过我们不说别人因为不打领带而是 bad fit，而说他们因为打领带而是 bad fit；我们也不说别人因为没有合适的 pedigree，所以不够聪明……等等，这不完全一样吗？

**另见：[developer hiring 与 market for lemons](https://danluu.com/hiring-lemons/)**

感谢 Kelley Eskridge、Laura Lindzey、John Hergenroeder、Kamal Marhubi、Julia Evans、Steven McCarthy、Lindsey Kuper、Leah Hanson、Darius Bacon、Pierre-Yves Baccou、Kyle Littler、Jorge Montero、Sierra Rotimi-Williams 和 Mark Dominus 参与讨论、提出意见并指正错误。

* * *

1.  这个 estimate 是 conservative。只有在你 assume 自己从未 incorrectly reject 过 trendy candidate，而且不必 interview 那些你“correctly”未能认定为 good candidates 的 candidates 时，这个 math 才会得出 78 hours。如果把这些额外时间也算进去，那个 number 就大得多了。而如果你是 TrendCo，连 senior ICs 都不愿给 $200k/yr，更不用说 new grads，那么你很可能需要把那个 number 至少 multiply 一个 factor of 10，以计入这种 reduced probability：一个很抢手的人会接受大幅 pay cut，来为你工作。

    顺便说一句，如果你做一些类似的 math，就能看出人们常说的“no false positives”根本站不住脚。要把 false positive 的 risk reduce 到 zero，唯一的办法就是不 hire 任何人。只要你 hire 了人，你就是在 firing 一个 bad hire 的 cost 与花费 engineering hours 进行 interviewing 的 cost 之间进行 trading off。

    [\[返回\]](https://danluu.com/programmer-moneyball/#fnref:T)
2.  我认为这通常是个好习惯，至少对像我这样 careers 还处于较早阶段的人来说是如此。知道自己有哪些选择总是好的，即使你并不采取行动。我在 [Centaur](https://www.amazon.com/gp/product/B01FSZU6FK/ref=as_li_qf_asin_il_tl?ie=UTF8&tag=abroaview-20&creative=9325&linkCode=as2&creativeASIN=B01FSZU6FK&linkId=d15e514c6ecefa224be8f05d4d5837e3) 时，大约每年都会参加一轮 interviews，而这些 interviews 让我非常清楚，能在 Centaur 工作是我的幸运。在那里，我得到的 responsibility 比在别处可能得到的多得多，work 的种类也更丰富；我不必应付那么多乱七八糟的事，而且 pay 也相当不错。不过，我仍然偶尔参加 interview，你也应该如此！如果你担心浪费 hiring company 的时间，我在抱着试探心态参加 interviewing 时，总会明确说明，我对当前的 job 很满意，不太可能 change jobs；大多数 companies 都能接受，而且仍然希望继续 interviewing。 [\[返回\]](https://danluu.com/programmer-moneyball/#fnref:P)
3.  这真的不是专门在说我。就在没有任何 company 愿意跟我谈谈的那段时间，我的一位朋友——一个比我优秀得多的 programmer——花了六个月全职找工作。他最终在 Cloudflare 找到了 job，是 wrote 其 DNS 的 team 中的两人之一，如今已是世界上为没有 infinite resources 的 companies 提供 DDoS mitigation 的顶尖 experts 之一。他加入 Cloudflare 之前，甚至都不是做 networking 的。他是个才华横溢的 generalist，created 的东西从广泛使用的 JavaScript library，到我见过最酷的 toy systems projects 之一，无所不包。不管你正在为什么 problem domain 苦苦挣扎，他很可能都能接手，并做得极其出色。哦，而且凭借他写的 blog posts 和发表的 talks，他还是 Cloudflare 最有效的 recruiters 之一。

    再比如 Aphyr，他是世界上最受尊敬的 distributed systems verification engineers 之一，但[在不到十年前从大学毕业时，他所有的 job applications 都未能得到回复](https://twitter.com/aphyr/status/762042095330877440)。

    [\[返回\]](https://danluu.com/programmer-moneyball/#fnref:M)
4.  我不打算做 literature review，因为将 career earnings 与 external shocks 联系起来的 studies 实在太多了，不过我会 cite 一个我觉得有趣的 result，即 [Lisa Kahn 的 2010 年 Labour Economics paper](http://citec.repec.org/d/eee/labeco/v_17_y_2010_i_2_p_303-316.html)。

    已经有很多 studies 表明，对于某些特定的 negative shock（比如 recession），在这种 negative shock 期间毕业会 reduces lifetime earnings。但其中大多数 studies 表明，随着时间推移，这种 effect 会变小。Kahn 将 national unemployment 作为 economy 状况的 proxy 来考察时，也发现了同样的情况。但当 Kahn 考察 _state level unemployment_ 时，她发现这种 effect 实际上会随时间 compounded。

    关于长期会发生什么，整体 evidence 并不明确。如果你深入查找，会发现一些 studies 中，earnings 在“仅仅”15 年后才 normalizes，造成了很大、但实际上是 one-off 的 earnings loss；另一些 studies 则表明，这种 effect 会随时间恶化。这些 results 大多在 technically 上并不 contradictory，因为它们考察的是人们获得第一份 job 时 economic distress 的不同 causes，而且 results 的 differences 也可能是因为不同 circumstances 无法 generalize。但所谓“好”的 result，也不过是经历一次糟糕的挫折后，需要 15 年才能让 earnings normalize。即使用非常乐观的眼光阅读这些 literature，也能看出 external events 可以、而且确实会对人们的 careers 产生非常大的 effects。如果你想对“坏”情形的 bound 有个 estimate，不妨看看这篇 [Guiso、Sapienza 和 Zingales 的 paper，它声称能将一个 city 今天的 productivity 与该 city 在 1000 年时是否有 bishop 联系起来](http://www.nber.org/papers/w14278)。

    [\[返回\]](https://danluu.com/programmer-moneyball/#fnref:C)
5.  在 orientation 期间，build system 的 back end 处于 down 状态，于是我尝试在自己的 local machine 上 building 一个 starter tutorials 中的项目。一个小时后，build 才 complete 了 2%，我便放弃了。我认识一个人，曾趁一个长周末，在自己的 local machine 上尝试 build 一个真正的、large scale 的 production codebase；等他回来时，距离完成还差得远。 [\[返回\]](https://danluu.com/programmer-moneyball/#fnref:B)