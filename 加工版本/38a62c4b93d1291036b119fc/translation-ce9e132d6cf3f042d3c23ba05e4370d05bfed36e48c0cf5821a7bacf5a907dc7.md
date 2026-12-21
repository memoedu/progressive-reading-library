Joel Spolsky 有一篇关于「寻找 Great Developers」的经典 blog post，他在其中推广了 great developers 不可能找到这一 meme，其 corollary 是：如果你能找到某个人，那他就不是 great。Joel 写道：

> 那些 great software developers，事实上，每个 field 中最出色的人，根本从不在 market 上。
> 
> 一个 average great software developer 在整个 career 中，总共可能只会 apply for 四份 jobs。
> 
> ...
> 
> 如果你幸运，如果你真的非常幸运，他们会在 open job market 上出现一次，比如说，他们的配偶决定接受 Anchorage 的一个 medical internship，而他们真的把自己的 resume 发给了 Anchorage 那几个他们觉得自己愿意去工作的地方。
> 
> 但大多数时候，great developers（而这几乎是一个 tautology）就是，呃，great（好吧，这就是一个 tautology），而且 prospective employers 通常会很快 recognize 他们的 greatness，这基本上意味着，他们想去哪里工作就能去哪里，所以他们确实不会发送很多 resumes，也不会 apply for 很多 jobs。
> 
> 这听起来像是你想 hire 的那种人吗？应该是的。那条 rule——great 的人从不在 market 上这条 rule——的 corollary 就是，那些 bad 的人——那些 seriously unqualified 的人——经常在 market 上。他们总是 get fired，因为他们无法 do their job。他们的 companies 会 fail——有时是因为任何愿意 hire 他们的 company，大概也会 hire 很多 unqualified programmers，于是这一切累积起来就导致 failure——但有时是因为他们实在太 unqualified，以至于毁掉了 company。没错，这确实会发生。
> 
> 幸好，这些 morbidly unqualified 的人很少 get jobs，但他们确实一直在 applying，而当他们 apply 时，就会去 Monster.com，一次勾选 300 或 1000 份 jobs，试图中彩票。
> 
> 我想，敏锐的读者会指出，我还漏掉了最大的那个 group，也就是 solid、competent 的人。他们在 market 上出现的频率比 great 的人高，但比 incompetent 的人低，总的来说，他们会少量出现在你的那堆 1000 份 resume 中。不过，大多数情况下，此刻 Palo Alto 几乎每位桌上放着 1000 份 resumes 的 hiring manager，拿到的都是完全相同的一组 970 份 resumes，来自同一小群 970 个 incompetent 的人；这些人正在 apply for Palo Alto 的每一份 job，而且可能一辈子都会如此。只有 30 份 resumes 甚至值得考虑，其中也许，极少数时候，会有一个 great programmer。好吧，也许连一个都没有。

Joel 的 claim 基本上是，与 "bad" developers 相比，"great" developers 不会有那么多 jobs，因为 companies 会努力留住 "great" developers。Joel 还 posits，companies 能够轻易 recognize 潜在的 "great" developers。但这两个 statements 很难 reconcile。如果 identify 潜在的 "great" developers 如此容易，为什么不试着 recruit 他们？你同样可以轻易提出这样的论点："great" developers 在 market 上是 overrepresented，因为他们有更好的 opportunities，而紧抓着自己的 jobs 不放的恰恰是 "bad" developers。这种 adverse selection 在正在 declining 的 companies 中很常见；我在 IBM 的 intern cohort 中，以及其他地方，都见过这种情况[1](https://danluu.com/hiring-lemons/#fn:I)。

"good" developers 在 market 上应该是 overrepresented，还是 underrepresented？如果听听那些关于 hiring 的 anecdotal 抱怨，我们或许会问，developers 的 market 是不是一个 market for lemons。这个想法可以追溯到 Akerlof 获得 Nobel prize 的 1970 年 paper，「[The Market for 'Lemons': Quality Uncertainty and the Market Mechanism](http://www.econ.yale.edu/~dirkb/teach/pdf/akerlof/themarketforlemons.pdf)」。Akerlof 以 used car sales 为例，把 market 分为 good used cars 和 bad used cars（bad cars 被称为 "lemons"）。如果无法 distinguish between good cars and lemons，那么 good cars 和 lemons 就会以相同的 price sell。由于 buyers 无法 distinguish between good cars and bad cars，他们愿意 pay 的 price 就 based on market 中 average 的 quality。由于 owners 知道自己的 car 是不是 lemon，non-lemons 的 owners 就不会 sell，因为 lemons 的存在会使 average price 被 driven down。这会产生一个 feedback loop，导致可供选择的只剩下 lemons。

这个 model 显然与 Joel 的 model 不同。Joel 的 model assumes，"great" developers 是 sticky 的——也就是说，他们会在每份 job 上待很长时间。这来自两个 assumptions：第一，prospective employers 很容易 identify 谁是 "great"；第二，一旦某人被 identified 为 "great"，其当前 employer 就会竭尽所能留住他（就像 market for lemons 中那样）。但仅第一个 assumption，就足以阻止 developer job market 成为 market for lemons。如果你能判断一个 _potential_ employee 是 great，你完全可以直接向他 offer 当前收入两倍的报酬（我确实见过这样的事）。要 create 一个 market for lemons，你需要 information asymmetry，而 Joel posits 的却是不存在 information asymmetry。

如果我们暂且放下 Joel 的 argument，看看 job market，就会发现其中存在 incomplete information，但当前和潜在的 employers 都有 incomplete information，而且谁的 information 更好，差异非常大。事实上，prospective employers 拥有比当前 employers 更好的 information，是相当常见的！

举个例子，我曾与一个人共事，姑且叫他 Bob，他通过完成那些防止 project 彻底崩溃所必需的 grunt work，挽救了两个不同的 projects。这两个 projects 都被宣布为 successes，有人获得了 promotions，他们还开展了[一场大规模 PR blitz，其中包括向那些常见的媒体投放文章；Wired、Fortune](http://www.paulgraham.com/submarine.html)，诸如此类。这对那些善于抢功的人来说，结果非常好，但对 Bob 而言，结果就没那么好了。事实上，最近另一位曾与我共事的人提起，management 一直在问他，为什么 Bob 做 simple tasks 要花那么长时间。答案是，Bob 正忙着确保自己负责的 services 在 launch 时不会发生 global outages，但在 Bob 的 org 中，这类事情并不会让你获得认可。结果就是，Bob 有一个知道他是 great 的 network，因此他很容易在其他地方以 market rate 获得 job。但他的 management chain 对此一无所知，而根据我如今看到的 offers，他们给他的报酬大约只有他在别处能拿到的一半。company 内部的 information transfer 糟糕到 external management 比 internal management 更了解某人的 productivity，这样的案例并不少见。我脑中有一个具体例子，但如果只考虑 Bob 这个 archetype，不假思索，我就知道四个目前处境类似的人。我目前所在的 company 恰好因这种 dysfunctional 而臭名昭著，这确实让我更容易见到这类情况，但这种事到处都在发生。我在一家 small company 工作时，我们经常从 big companies hire great engineers，因为那些 big companies 太糊涂，根本不知道自己拥有什么样的 talent。

"great" developers 是 sticky 的这一想法还有另一个问题：它 assumes，companies 能够随时 creating 出 developers 愿意为之工作的 groups。通常并非如此。举个例子，我曾加入一个 team，那里的 TL 非常强烈地反对 using version control，也反对拥有 tests。由于这些以及其他 practices，五个 devs 花了一年时间，才为一个 straightforward problem produce 了 10k lines 勉强能 working 的 code。此外，那里的环境像高压锅一样，要求大家每周投入 80+ 小时，PM 还会用羞辱的方式迫使大家工作更长时间。不到一年，我加入时 team 中的七个人已有三人离开，其中两人去了不同的 companies。company 并不想失去那两个人，但它没有能力 creating 出能留住他们的 environment。

大约就在我加入那个 team 时，我的一位朋友加入了一个非常 great 的 team。他们所做的工作对世界有实质影响，他们有发挥 freedom 和 creativity 的空间，jobs 中很大一部分涉及 learning 新鲜有趣的东西，诸如此类。每当听说有人在找工作，我都会向他们推荐那个 team。如今，在可预见的未来，那个 team 都已经满员，因为 network 中包含那个 team 的每个人，都在向那个 team 推荐人。但如果你看看那个一年内七人走了三人的 team，他们还在 hiring，而且在大量 hiring。这种 dynamic 的结果是，作为一个 dev，如果你加入一个 random team，那么你极有可能加入一个有大量 churn 的 team。此外，如果你知道一个 good team，它很可能已经满员了。

Joel 的 model implicitly assumes，按比例而言，dysfunctional developers 远多于 dysfunctional work environments。

在我上次参加的 conference 上，我向遇到的大多数人问了两个问题：

1.  你知道有哪些 companies 不是 highly dysfunctional 吗？
2.  你知道哪些具体的 teams 既是 great，又正在 hiring 吗？

没有一个人告诉我，他们的 company 符合 (1) 中的 criteria。有几个人提出，也许 Dropbox 还行，或者也许 Jane Street 还行，但他们的回答是「我认识那里的几个人，还没听说过什么可怕的糟心事，而且有时候也会听到一些好事」，而不是「那家 company 是 great，你绝对应该去那里工作」。大多数人说，他们不知道有哪家 companies 不是[一团糟](https://danluu.com/wat/)。

有几个人对 (2) 提出了一些建议，但最常见的回答大概是「哈哈，没有，要是我知道，我自己就去那里工作了」。第二常见的回答则是「我认识 Google Brain team 的一些人，听起来很 great」。有几个 teams 以极好的工作环境而闻名，但事实上，它们如此稀少、如此难遇，以至于基本不可能在其中某个 team 获得 job。有几个人确实知道正在 hiring、而且他们会强烈推荐的 teams，但这种情况很少见，远比找到一个我愿意与之共事、且愿意考虑换工作的 developer 更少见。如果我反过来问，他们是否知道有正在找工作的 good developers，答案通常是「有」[2](https://danluu.com/hiring-lemons/#fn:L)。

认为 "great" developers 不可能找到，因为他们加入 companies 后就会一直留下，这个想法还有另一个问题：developers（以及 companies）并不是 immutable 的。因为我足够幸运，曾在能让人真正成长的 environments 中工作，我见过许多人从平平无奇变得出类拔萃。由于大多数 companies 在帮助人成长方面几乎没有投入，你无需投入太多精力，就能在这方面做得非常好。

另一方面，我也见过整个 teams 的 devs 因为 environment 改变而进入 market。举个例子，我曾认识 _很多_ 在 company X、在 [Marc Yun](https://www.linkedin.com/in/marcyun) 手下工作的人。那里属于那种因为人们真心喜欢在那里工作，所以 attrition 很低的地方。后来 Marc 离开了。在随后的两年里，我认识的在那里工作的每一个人，真的全都离开了。这一个变化，既在 searching-for-a-team job market 中制造了一个 lemon，也让一批 good developers 进入了 market。这类事情一直都在发生，而且由于如今 acquisition-heavy 的 environment，现在比过去发生得还要频繁。

developer hiring 是一个 market for lemons 吗？嗯，这取决于你指的是什么。developers 和 hiring managers 都有 incomplete information。在一个 direction 存在 market for lemons，会让另一个 direction 变得 better 还是 worse，这并不 obvious。joining 一个新 team 是 uncertain 的，这使 developers 更不容易 leave 现有的 teams，从而使 hire developers 更难。但 developers 经常 join 他们不喜欢的 teams，这又使 hire developers 更容易。这其中的 net effect 是什么？我不知道。

在我看来，find 一个 good manager/team 似乎真的很难，而且我不知道有什么 replicable strategy 能做到这一点；我很同情那些找不到 good fit 的人，因为我明白这有多难。但我确实见过用于 hiring 的 replicable strategies，所以，对于那些抱怨 hiring "great" developers 是 impossible 的 hiring managers，我就远没有那么同情了。

当一个 hiring manager 抱怨 hiring 时，在我至今见过的每一个 case 中，这个 hiring manager 都存在以下 problems 之一：

1.  他们 pay 得太少。上次我找工作时，我发现可能 hire 我的 companies 之间，compensation 存在 6x difference，而且还是 _在同一 geographic region_。基本上所有 companies 都认为自己是 competitive 的，即使它们处在 range 的 bottom end。我不知道这是怎么回事，但 companies 似乎总觉得自己 pay 得好，即使它们离合适的 range 都还差得很远。几乎每个和我交谈的人都告诉我，他们的 pay 不低于任何一家 _合理的_ company。当然，有些 companies 的 pay 是稍微高一点，但那是它们在 overpaying！如果你读 Joel 的文章，实际上就能看到这一点——他写我上面引用的那篇文章时，谈过 Fog Creek 的 paid 有多好。几年后，他抱怨 Google 在为没有 experience 的大学生 overpaying，而更近一些时候，[他几乎已经说，你不会想在那些 pay 得好的 companies 工作](https://twitter.com/danluu/status/784929052519837696)。

2.  他们 pass on good 甚至 "great" developers[3](https://danluu.com/hiring-lemons/#fn:H)。前面我说过，我认识许多正在找工作的 good developers。你可能会问，既然有这么多 good developers 在找工作，为什么 find 他们这么难？Joel 声称，在 1000 份 resumes 中，可能有 30 人是 "solid"，970 人是 "incompetent"。在我看来，更像是有 400 人是 solid，20 人是非常 good。只是几乎所有人都使用同样的 filters，所以最后所有人都在争抢他们认为是 solid 的那 30 人。当人们针对究竟是什么导致 resumes 被 filtered out 进行 randomized trials 时，结果往往表明，与 job performance 只有 tangentially related 或 unrelated 的 traits 会造成巨大的 differences。例如，[在这项关于 law firm recruiting 的 study 中](http://www-2.rotman.utoronto.ca/facbios/file/RiveraTilcsik.pdf)，authors 发现，在没有其他 changes 的情况下，male 身份与 resume 上的 "high-class" signifiers（sailing、polo 和 classical music，而不是 track and field、pick-up soccer 和 country music）相结合，会使 interview invites 出现 4x increase。

    我工作的第一家 company，[Centaur](https://www.amazon.com/gp/product/B01FSZU6FK/ref=as_li_qf_asin_il_tl?ie=UTF8&tag=abroaview-20&creative=9325&linkCode=as2&creativeASIN=B01FSZU6FK&linkId=d15e514c6ecefa224be8f05d4d5837e3)，其 onsite interview process 的 stringent 程度低于 Google 和 Facebook 这类地方的 phone screen。如果你听 Joel 这类人的说法，你会以为 Centaur 到处都是蠢货，但在 industry 待了十多年之后（包括在 Google 的那段时间），我发现，在我工作过的所有地方中，Centaur 的 developer productivity 的 mean 和 median level 是最好的。

    Matasano 通过使用一套不同的 filters、招到一批不同的人，解决了自己的 hiring problem，这件事很有名。尽管他们的 strategy 取得了巨大的 success，几乎所有人仍坚持 standard strategy：picking 有 brand name pedigrees 的人，并且 running 与其他人基本相同的 interview process，[对那些 trendy 的人 bidding up the price，却 ignoring 其他所有人](http://danluu.com/programmer-moneyball/)。

    看看我认识的、如今处于 high-demand 的 developers，其中很大一部分都经历过长达数年的时期，那时他们处于 underemployed 状态，几乎是在恳求能有有趣的工作。只要你能 find 他们，这些人就非常容易 hire。

3.  他们试图针对某种 rare skills 的 combination 来 hire。目前，如果你想 hire 一个有 deep learning 的 experience，而且，嗯，还兼有任何其他 experience 的人，你就有苦头吃了。

4.  他们比自己意识到的要 dysfunctional 得多。我认识一个 hiring manager，他总抱怨 hire 有多难。他没有意识到，他的 team 里真的每个人都极其不开心，而且他的 team 中有相当大一部分人会向朋友提供 anti-referrals，告诉他们离这里远一点。

    那是一个 extreme case，但很常见的情况是，employees 认为一个地方 mediocre 甚至 bad，VP 或 founder 却对 hiring 为什么这么难感到困惑。

在这些 problems 中，(1)，low pay，既是最常见的，也是最容易 fix 的。

过去几年里，Oracle 和 Alibaba 在 Seattle 建立了新的 cloud computing groups。这是一个相对 competitive 的地区，而两家 companies 的 reputations 都对它们的 hiring 不利[4](https://danluu.com/hiring-lemons/#fn:O)。如果你相信那些关于 hire 有多难的抱怨，你就不会觉得有一家 company 能在 Seattle 建立完整的 cloud teams，更不用说两家了。两家 companies 都通过 paying 远高于 competitors 为拥有 similar experience 的人所提供的水平，解决了这个 problem。Alibaba 的 offers generous 到出了名，以至于我在 negotiating Microsoft 的 offer 时，MS 告诉我，除了 Alibaba，它们愿意 match 任何 company 的 offer。我相信 Oracle 和 Alibaba 在过去几年里已经 hired 了数百名 engineers。

大多数 companies 需要 hire 的人数远不到数百人；它们可以 pay competitively，而不必 hiring 多到足以让整个 market moves upwards 的 developers，但它们仍拒绝这样做，同时还抱怨 hire 有多难。

(2)，filtering out good potential employees，似乎是“从来没有人因为 hiring IBM 而被 fired”的现代版。如果你 hire 一个有 trendy background、擅长 traditional coding interviews 的人，而这个人最终不合适，谁能责怪你？也不会有人注意到你错过的所有人。和 (1) 一样，几乎所有人都认为自己在这方面做得好，而且他们会说这样的话：“要 hire 更多人，我们就得 lower our bar，而没人希望那样。”但我从来没有在哪个地方工作过，而那里不会 filter out 许多最终在别处做出 great work 的人。我试过让 underrated programmers[5](https://danluu.com/hiring-lemons/#fn:U) 在我工作过的地方被 hired，但我真的一次也没有成功过。有一次，一个我没能帮忙让其被 hired 的人，在 underemployed 了大约四年之后，终于在 Google 找到了一份工作（而且在那里是个 star）。后来，那个人又让我被 Google hired。没有 hiring 那个人，让他们失去的不只是我那位 brilliant 朋友，最终也让他们失去了我！

顺便说一句，这说明了 Joel 关于 "great" devs 从不 apply for jobs 的想法存在一个 problem。一个 "great" dev 往往会经历很长一段时间，在那段时间里，即使通过知道他们很 great 的 network，他们 getting hired 也极其困难，因为他们看起来不像人们想象中的 "great" developers。此外，Google 对哪些 hiring channels 能带来 good results 进行了大量研究，却发现 referrals 和 internal recommendations 实际上并不会 generate 多少 signal。人们会 refer "great" devs，但也会 refer terrible 的人。大多数 companies 建立的 referral bonus scheme 会 skews incentives，使 referrals 比你可能预期的更糟。因为这个及其他 problems，许多 companies 并不会特别重地 weight referrals，而 "great" developers 仍然要和其他所有人一样，经历 normal hiring process。

(3)，需要一种奇怪的 skills 的 combination，可以通过 hiring 只有所需 expertise 的一半或三分之一的人，再 training 他们来解决。在这一点上，人们似乎不太需要说服，而且我经常看到这种事发生。

(4)，dysfunction [似乎很难 fix](https://danluu.com/learning-to-program/#fixing-totally-broken-danluu-com-wat-situations)。如果我知道怎么做，我就会是 manager 了。

作为一个 dev，在我看来，我知道的那些确实有 good environments、而且 pay 得好的 teams，在 hiring 上没有 problems；而那些在 hiring 上有困难的 teams，也能相当容易地 solve 那个 problem。但我是 biased 的。我不是 hiring manager。大概有某个 hiring manager 正在想：“我认识的每个抱怨难以 find 一个 good team 的 developer，都有这四个 obvious problems 中的一个；要是我的 problems 也这么容易 solve 就好了！”

感谢 Leah Hanson、David Turner、Tim Abbott、Vaibhav Sagar、Victor Felder、Ezekiel Smithburg、Juliano Bortolozzo Solanho、Stephen Tu、Pierre-Yves Baccou、Jorge Montero、Alkin Kaz、Ben Kuhn 和 Lindsey Kuper 提出的意见与纠正。

如果你喜欢这篇文章，你大概也会喜欢[另一篇讨论“tech hiring 中不可能存在 discrimination”这类 claims 有多荒谬的文章](http://danluu.com/tech-discrimination/)。

* * *

1.  留下来的人描述说，那里的 environment 基本缺少他们想一起工作的 mid-level people。有些 lifers 在那里待了很久，而且会一直待到 retirement；也有些 new grads 偶然来到那里。但与 competitors 相比，那里拥有 5-15 年 experience 的人相对很少。我认识的、坚持最久的那个人待到了第 8 年，但当他发现 team 里另一个 competent 的人正在 interviewing 时，他也开始 interviewing，打算离开；两人都不想成为 team 里唯一干活的人，所以争着先走。 [\[返回\]](https://danluu.com/hiring-lemons/#fnref:I)
2.  这一节听起来有点像我正在找工作。我没有在找工作，不过，如果我的伴侣在 Seattle 以外的地方接受一份工作，我最终可能会被迫开始找。 [\[返回\]](https://danluu.com/hiring-lemons/#fnref:L)
3.  [Moishe Lettvin 有一个我很喜欢的演讲](https://www.youtube.com/watch?v=r8RxkpUvxK0)，他在其中谈到，有一次他是 hiring committee 的一员，他们 rejected 了所有提交上来的 candidate，最后却发现，这些 "candidates" 实际上是他们自己的 interviews 的 anonymized versions！

    关于他刚开始在 Microsoft interviewing 的那部分，MS 的人听起来应该会很熟悉。和常见的情况一样，他没有得到任何预先通知，也没有任何准备，就被扔进了 interview。他不知道该做什么，因此写出的 interview feedback 并不 great。他的 manager “以典型的 Microsoft 风格”，把 interview feedback 转发给整个 team，并说“不要这样做”。“以典型的 Microsoft 风格”是 Moishe 的原话，不过我也观察到了同样的事情。我想谈谈我们为什么倾向于做 _extremely blameful_ postmortems，以及这如何 warps incentives，不过那大概值得另写一篇文章。

    好吧，我来讲一个故事，以此纪念一个最近离开我以前所在的 team、去了 Google 的人。那家伙 joined 后不久，有个周末他在办公室里（这在他的 team 中很常见）。另一个 team 的一位 manager 通过 chat 联系他，请他对那个 team 的一些 code 进行 sign off。这个新人想帮忙，就对这些 code 进行了 signed off。周一，这个新人与自己的 mentor 聊了聊，他的 mentor 建议他不要这样帮助其他 teams。后来，发生了一次与这些 code 有关的 outage。按照典型的 Microsoft style，另一个 team 的那位 manager 成功地把这次 outage 的 blame 从自己的 team 推给了这个新人。

    请注意，这个人没有 included 在我的 3/7 stat 中，因为他是在我之后不久 joined 的，而且我并不是想 cherry pick 一个 attrition 尽可能 highest 的 window。

    [\[返回\]](https://danluu.com/hiring-lemons/#fnref:H)
4.  有一段时间，Oracle 声称 Seattle office 的 culture 与 mainline-Oracle culture 完全不同，但据我所闻，他们还是忍不住对 Seattle group 进行了 Oracle-ifying，因此 pitch 的那一部分已经不再令人信服了。 [\[返回\]](https://danluu.com/hiring-lemons/#fnref:O)
5.  这个 footnote 是对 Ben Kuhn 的回应，他问我：哪些 types 的 devs 是 underrated，又该如何找到他们？我认为，这个 group 足够 diverse，因此没有一种简单的方法能找到他们。有些人像 "Bob" 一样，做着 critical work，却根本不为人注意。还有些人就是很不擅长 interviewing，比如 [Jeshua Smith](https://www.linkedin.com/in/jeshua-smith-1a873858)。据我所知，他只有一次得到的 performance review 不是 excellent（那个学期，他的 manager 说自己只能给出一个 top rating，而只给他的两个 top performers 中的一个并不公平，所以他给了他们两人 average ratings）。在他工作过的每个地方，大家都知道，遇到 hard problems 或 questions 时可以去找他，ranking 比他高得多的 engineers 也经常找他帮忙。我曾试着让他在我工作过的两家不同 companies 获得 hired，但他两次 interviews 都 failed 了。他实在不擅长 interviews。据我了解，他的 interview performance 差点让他没能得到目前这份 job，但他的 references 数量如此之多、力度如此之强，以至于他现在的 company 还是决定冒险试着录用他。不过，他之所以有那些 references，只是因为他以前的 org 一直在 disintegrating。他的新 company 从他以前的 company 招来了_很多_人，所以新 company 里有很多人认识他。在几乎任何其他地方，都根本没人愿意理会他。另一个我试图帮忙却未能让其获得 hired 的人，我姑且叫她 Ashley。她在 Google 的 recruiter screening phase 就因为不够 technical 而遭到 rejected，尽管我的 internal recommendation 明确说，她是我认识的最强的 programmers 之一。但她有着 "nontraditional" background，不符合那位 recruiter 对 programmer 应有模样的想象，所以事情就这样结束了。Nontraditional 是个有趣的 term，因为似乎大多数 programmers 都有 "nontraditional" background，不过你知道我的意思。

    这里的 variety 足够多，因此不存在一种能找到所有这些人的方法。采用一种更像 Matasano 的、而不像 Google、Microsoft、Facebook，以及几乎任何你叫得出名字的 YC startup 等所采用的 filtering process，或许是个不错的开始。

    [\[返回\]](https://danluu.com/hiring-lemons/#fnref:U)