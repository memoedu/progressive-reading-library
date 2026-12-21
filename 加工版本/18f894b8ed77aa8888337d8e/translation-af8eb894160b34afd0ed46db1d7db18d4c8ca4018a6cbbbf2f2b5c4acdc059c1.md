大约每个月，我经常使用的某个 app 都会以一种 breaks muscle memory 的方式 change 它的 UI，基本上是在诱使 user 做他们不想做的事。

### Zulip（Zulip 的例子）

在我最近的记忆中，Zulip（一个 slack competitor）changed 了它的 newline behavior，让 `ctrl + enter` 会 sends a message，而不是 inserting a new line。这次 change 之后，我 sent 了好几条还没想好的 messages，看起来其他一些人也一样。

差不多就在他们做出那次 change 的时候，他们还做了另一次 change：原本会让你向某个人 send a private message 的一连串 clicks，现在却会让你向当时 online 的、alphabetically first 的那个人 send a private message。大多数人没注意到这是一项 change，但当我提到过去几周里自己遇到过几次这种情况时，好几个人立刻说，他们也遇到了完全相同的事。还有些人提到，navigation shortcut keys 的 behavior 也被 changed 了，而且这种方式可能会让人 broadcast a message，而不是 sending a private message。在这两种情况下，有些人都责怪自己，不知道为什么自己突然开始犯错，把 messages send 到错误的地方。

### Doors（门）

前阵子，我在 Black Seed Bagel，那里有一扇门，[从两边看都有 75% 像一扇“push” door](https://www.google.com/search?tbm=isch&source=hp&biw=1739&bih=1689&ei=ADIFWq7SLcTPmwH8g6y4Dg&q=black+seed+bagel&oq=black+se&gs_l=img.3.0.35i39k1l2j0l8.761.2250.0.3272.9.9.0.0.0.0.165.806.4j4.8.0....0...1.1.64.img..1.8.805.0...0.cicb-SDN7SU#imgrc=zwf_w60g8r1uWM:)，但实际上，它从外面看是 push door，从里面看却是 pull door。另一个让它从里面看更像一扇 "push" door 的 clue 是，大多数商家都有 outward opening doors（在 U.S.，当 room occupancy 超过 50 时，exit doors 必须如此；许多空间较小的商家也自愿遵循同样的 convention）。在一个小时的交谈过程中，我看见许多人进进出出，我估计有十个人在出去时，第一次尝试用这扇门都失败了。当人们结伴或成群经过时，走在前面的人常常会说“我真笨。我们一分钟前才刚用过这扇门”之类的话。但事实上，这些人并没有犯傻。如果真有什么愚蠢的地方，那就是把 doors designing 成这样，让 users 必须 memorize 哪些 doors 像“normal” doors 那样运作，哪些 doors 的 cues 则是 reversed。

如果你对 physical world 感兴趣，[The Design of Everyday Things](https://www.amazon.com/gp/product/0465050654/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&tag=abroaview-20&camp=1789&creative=9325&linkCode=as2&creativeASIN=0465050654&linkId=671c3ae6f7143212c71afe93c7c66951) 提供了许多 real-world examples，其中 users 都在不知不觉间被 nudged 去做错误的事。它还讨论了 general principles，讲述方式能让你理解 general idea，并在 designing software 时加以 apply，避免同样的 issues。

### Facebook（Facebook 的例子）

上周，FB changed 了它的 interface，让我平常用来 hide a story 的 sequence of clicks 变成 saves 那条 story，而不是 hiding 它。Saving 几乎就是 hiding 的 opposite！无论从 user 的角度看，还是作为传给 feed ranker 的 ranking signal，它都是 opposite。这种 change 真正“妙”的地方在于，如果你用 clicks 的数量来 measure 新 feature 的“engagement”，它的 A/B tests 表现就会好得惊人，因为许多 users 本来想 hide a story，却会不小心 save 它。今年早些时候，twitter 也做过类似的事，把“moments”和“notifications”的 location 对调了。

即使做出 change 的人并不是为了抬高 engagement numbers 才做出这种 tricky interface，这种 change 仍然是 problematic 的，因为它会 poisons analytics data。虽然从技术上说，可以 build a model 来 separate out accidental clicks 与 purposeful clicks，但这种情况相当少见（我不知道有任何 A/B tests 这样做过）；而且，即使明知 users 会 accidentally trigger an action，我仍然看到 devs 和 PMs 因为某项 feature 在 [DAU](https://en.wikipedia.org/wiki/Daily_active_users)/MAU 这类 naive statistics 上表现出色，就为它 justify。

### API backwards compatibility（API 的向后兼容性）

说到 software APIs，有一种观点认为，对于某些类的 widely used software，你永远不应该 break backwards compatibility。一个著名的例子是 [Linus Torvalds](http://lkml.iu.edu/hypermail/linux/kernel/1710.3/02487.html)：

> 人们基本上应该始终觉得，自己可以 update 他们的 kernel，而根本不必为此担心。
> 
> 我拒绝 introduce “只有同时 update 另一个 program，你才能 update kernel”这样的 limitations。如果 kernel 以前能为你 work，那么规则就是它会继续为你 work。… 我见过、也能指出许多 projects，它们会说“为了取得进展，我们需要 break 那个 use case”，或者“你 relied on undocumented behavior，算你倒霉”，或者“你想做的事有一种更好的做法，而你必须改用那种更好的新做法”；我就是不认为这些说辞是可以接受的，除非是在非常早期的 alpha releases 中，面对的是那些知道自己选择了什么的 experimental users。过去二十年来，kernel 一直不处于那种情况。... 我们一直都在 kernel 的 _inside_ 做 API breakage。我们会通过说“你现在需要做 XYZ”来 fix internal problems，但那涉及的是 internal kernel API's，而做这些事的人显然也必须 fix up 那个 API 的所有 in-kernel users。没有人可以说“我现在 broke 了你使用的 API，现在需要 _你_ 来 fix it up”。谁 broke 了什么，谁就得把它 fix 好。... 而且，我们就是不会 break user space。

[Raymond Chen 引述 Colen](https://blogs.msdn.microsoft.com/oldnewthing/20031223-00/?p=41373)：

> 从 customer 的立场来看这个 scenario。你买了 programs X、Y 和 Z。然后你 upgraded 到了 Windows XP。现在你的 computer 会 crashes randomly，而 program Z 完全不能 work。你会告诉朋友：“别 upgrade 到 Windows XP。它会 crashes randomly，而且它与 program Z 不 compatible。”你会去 debug 自己的 system，以 determine 是 program X 导致了 crashes，而 program Z 不能 work 是因为它正在 using undocumented window messages 吗？当然不会。你会把 Windows XP 盒装产品退回去，要求退款。（你是在几个月前买的 programs X、Y 和 Z。30-day 退货政策已经不再适用于它们。你唯一能退的就是 Windows XP。）

虽然持这种观点的人是少数，但他们是声音响亮、影响力很大的少数。为 UI backwards compatibility 提出这种论证的声音就少见得多。你可能会说，这没什么——如今人们被迫 upgrade，所以即使东西 breaks 了也无所谓。但即使 users 无处可逃，这仍然是糟糕的 user experience。

对这种观点的 counterargument 是，maintaining compatibility 会 creates technical debt。这是真的！仅举一例，由于“不要 break user space”这条准则，Linux 中充斥着从略显古怪到相当古怪的 APIs。一个例子是 [`int recvmmsg(int sockfd, struct mmsghdr *msgvec, unsigned int vlen, unsigned int flags, struct timespec *timeout);`](http://man7.org/linux/man-pages/man2/recvmmsg.2.html) 。你可能会预期，如果你没有 receive a packet，timeout 就会 fire，但 manpage 是这样写的：

> 这个 _timeout_ argument 会 points to 一个 _struct timespec_（见 clock\_gettime(2)），它为 receive operation defining 一个 timeout（seconds 加上 nanoseconds）（_但请参见 BUGS！_）。

BUGS section 是这样写的：

> 这个 _timeout_ argument 并不按预期 work。只有在每个 datagram 的 receipt 之后，timeout 才会被 checked，因此，如果在 timeout expires 之前 received 了至多 _vlen-1_ 个 datagrams，但此后不再有 datagrams 被 received，那么这个 call 就会永远 block。

可以说，这甚至还不是 `recvmmsg` 最糟糕的 mis-feature，[它会把一个 `ssize_t` returns 到 size 为 `int` 的 field 中](http://www.openwall.com/lists/musl/2014/06/07/5)。

如果你有“我们就是不会 break user space”这样的 policy，这种 technical debt 就会永远留下来。但在我看来，世界上使用最广泛的 desktop、laptop 和 server operating systems 都竭尽全力 maintain backwards compatibility，这并不是巧合。

可以说，支持 UI backwards compatability 的论据比支持 API backwards compatability 的论据更强，因为 breaking API changes 可以被 mechanically fixed，而且[在适当的 environment 中](https://danluu.com/monorepo/)，所有 callers 都可以在 API changes 的同时被 fixed。我们却没有相应的方法，可以伸进人们的脑袋里 change user habits，因此，一次 breaking UI change 必然会给某些 users 带来痛苦。

可以说，支持支持 UI backwards compatibility 的论据比支持 API backwards compatibility 的论据更弱，因为 API backwards compatibility 的 cost 更低——如果某个 API 是 problematic 的，你可以做一个新的 API，然后 document 旧 API，说明它不应该再被使用（如果你看看 Linux syscalls，就会看到许多这样的例子）。这对 GUIs 并不怎么行得通，因为 UI elements 会彼此争夺有限的 screen real-estate。我认为有一种 argument 被低估了，那就是 changing UIs 并不像大多数公司似乎以为的那么好——那些看起来非常过时、没有为了跟上潮流而 refreshed 的 UIs，也可以取得成功（例如 plentyoffish 和 craigslist）。公司甚至可以在没有任何显著 UI updates 的情况下取得巨大成功，更不用说 UI redesigns 了——linkedin 的 rocketship growth 有很大一部分发生在 UI 基本上 frozen 的时期。有人告诉我，freezing UI 并不是刻意的 design decision；相反，这是严重 technical debt 的 side effect，而一旦某次 re-write 让人们能够有信心地 change UI，UI 就立刻被 unfrozen 了。自从 unfroze 了 front-end，Linkedin 已经设法[add 了许多 dark patterns](https://darkpatterns.org/)，但从 growth 来看，以前的 UI 似乎也运作得很好。

尽管不少并不总是 updated 以追随最新潮流的 UIs 都取得了成功，但在大多数公司，想要论证不应在没有 adding functionality 的情况下 arbitrarily changed UIs，基本上是不可能的，更不用说论证 UIs 不应该用新的 functionality 挤掉旧的 functionality 了。

### UI deprecation（UI 弃用）

一个或许更容易成立的论点是，shortcuts 和 shortcut-like UI elements 可以在 removal 之前被 deprecated，类似于不断演进的 APIs 会在进行 breaking changes 之前添加 deprecation warnings 的做法。与其经常 changing UIs，让 users 的 muscle memory 反过来妨碍他们，导致 users 做出与其意愿相反的事情，不如改变 UIs，让执行此前训练过的那组 actions 不产生任何结果。例如，FB 本可以把“hide post”向下移动，并在原来的 location 插入一个 no-op item，等人们习惯了不再为了“hide post”而 clicking 原来“hide post”的 location 之后，再把“save post”放到原来“hide post”的 location。

Zulip 本可以采取类似的做法，让过去可以使你向目标对象 send a private message 的那一系列 actions 不再导致任何 message 被 sent，而不是向 `online` list 中 alphabetically first 的人 sending a private message。

这些 solutions 并不 ideal，因为 user 仍然必须针对新东西 retrain 自己的 muscle memory，但这仍然比目前的情况好得多：许多 UIs 经常 introduce 看起来随意的 changes，造成困惑和混乱。

在某些情况下（例如 no-op menu item），这会向新 users 呈现一个相当奇怪的 interface。Users 不会期待看到一个什么也不做的 menu item，还带着一个 arrow，提示他们改为 click menu 上的其他地方。可以只向经常 use 旧 shortcut 或 shortcut-like path 的 users rolling out deprecation “warnings”，以此 fixed 这个问题。如果有多个 changes 正在被 deprecated，就会导致各种可能性的 combinatorial explosion，但如果你经常 deprecating 多个 independent items，那就相当极端了，无论如何处理，users 很可能都会困惑。考虑到[为避免 user hostile changes 而付出的努力](https://twitter.com/danluu/status/891508449414197248)，以及“move fast and break things”这种心态占据的主导地位，仅仅为了避免给 users 带来糟糕的 experience 而添加这类 complexity 的论点，在大多数公司恐怕都站不住脚，但这至少在原则上似乎是可行的。

对于 FB 这样的 app，Breaking 现有 user workflows 或许无关紧要，因为它在自身领域的主导地位使其相对 sticky，但大多数 applications 更像 Zulip，而不是 FB。当年 Zulip 和 Slack 都还处于早期时，Zulip messages 不能被 edited 或 deleted。这是有意为之的 -- messages 是 immutable 的，而我认识的所有建议允许 edits 的人都遭到了否决，因为 mutable messages 不符合 immutable model。当时，如果某个 UI change 或 bug 导致 users 意外地 send a public message 而不是 private message，那基本上就是 permanent 的。我看到人们意外 send public messages 的情况足够频繁，以至于我养成了把 private message conversations 转移到另一种 medium 的习惯。这并没有让我太困扰，因为我已经习惯了 [quirky software](https://danluu.com/everything-is-broken/)，但我认识一些当年试过 Zulip 的人，直到今天仍因为当年遇到的 UI issues 而拒绝 use Zulip。这是个有点极端的例子，但 users 往往会避开那些反复让他们感到痛苦的 apps，这个总体看法并不牵强。

关于 user retention 的 studies 似乎表明，额外 500ms 的 page-load latency 会对 retention 产生负面 impacts。如果确实如此，那么把 UI 改来改去，以至于 user 必须花 5s undoing 一个 action，或者以无法被 undone 的方式 publicly broadcasts 一条 private message，似乎应该会对 retention 产生明显 impact，尽管我不知道有任何公开的 studies 考察过这一点。

### 结论

如果我从事 UI 工作，我或许会有一些建议，或发出行动倡议。但作为一个局外人，我对提出实际建议持谨慎态度 -- programmers 似乎特别容易闯入自己不熟悉的领域，告诉专家应该如何解决他们的问题。虽然这偶尔能奏效，但最可能的结果是，局外人要么 re-invents 了某个几十年前就已为人所知的东西，要么完全忽略了问题中最重要的部分。

如果 shortcuts 不会如此频繁地 break，以至于我有意识地阻止自己 using shortcuts 所花的时间，与实际 using app 的时间一样多，那当然就太好了。但这件事难以 test/enforce，恐怕也有其原因。为了进行 robust UI testing 而需要被 tested 的 platforms 数量极多，即使不添加这种额外的 test，也已经使 testing 很困难。而且，即使我们讨论的是 functional correctness 问题，“move fast and break things”也比“尽量 break 相对较少的东西”时髦得多。由于 UI “correctness”的 priority 往往比 functional correctness 还低，因此很难看出怎样才能成功说服人们在这上面投入更多精力。

另一方面，尽管有上述种种保留，Google 有时确实会做这篇文章所描述的事情。Chrome 最近移除了用于 go backwards 的 `backspace`；如果你按下 `backspace`，就会看到一条提示，告诉你改用 `alt+left`，而 maps 前阵子移动一些 items 时，也放入了 no-op placeholders，把人们引向新的 location。这并不意味着 Google 总能做好这件事 -- 在 2016 年愚人节，gmail 将 `send and archive` 替换成了 `send and attach a gif that's offensive in some contexts` -- 但这些例子表明，在重大 changes 中 maintaining backwards compatibility 并不只是一个假想的主意，它可以做到，而且已经有人做到了。

_感谢 Leah Hanson、Allie Jones、Randall Koutnik、Kevin Lynagh、David Turner、Christian Ternus、Ted Unangst、Michael Bryc、Tony Finch、Stephen Tigner、Steven McCarthy、Julia Evans、@BaudDev，以及一位出于道德理由反对公开致谢的匿名人士，感谢他们提供的评论、指正和讨论。_

如果你好奇为什么“anon”反对致谢，那是因为他们最初是在 Paul Graham 的文章中看到这种做法的，而他的致谢名单有点像 SV 的名人录。anon 认为，这类名单起着某种 signalling 的作用。我不会说这种看法是错的，但我的写作得到了很多帮助，既来自阅读草稿的人，也来自偶尔出现的有帮助的公开互联网评论。我认为，有必要明确说明这并非一个人的努力，以对抗 [Bunnie Huang 所说的“the idol effect”](https://www.bunniestudios.com/blog/?p=5046)。

在以后的文章中，我们会考察关于 line length 如何 affects readability 的 empirical work。我已经读过所有能找到的 study，但可能仍有遗漏。如果你知道某个不错的 study，觉得我应该将其纳入，[请告诉我](https://twitter.com/danluu/)。