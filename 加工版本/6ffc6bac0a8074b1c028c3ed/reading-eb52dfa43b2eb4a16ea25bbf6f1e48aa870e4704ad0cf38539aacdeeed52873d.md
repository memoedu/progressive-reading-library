# HN 评论被低估了｜HN comments are underrated

---

## 正文

[HN](https://twitter.com/danluu/status/1433297087362486272) 的 [comments](https://twitter.com/altluu/status/1449285906360266754) [真是](https://twitter.com/altluu/status/1452707802921652224) [糟糕透顶](https://twitter.com/danluu/status/1584260625920032768)。[对于](https://twitter.com/altluu/status/1586623057019699200) [任何](https://twitter.com/danluu/status/1346392037365436418) [话题](https://twitter.com/danluu/status/1280651255275110400)，[我](https://twitter.com/danluu/status/1498343295545581568) [有所了解](https://twitter.com/danluu/status/1512835522002972680) [的那些](https://twitter.com/danluu/status/1298477505272147968)，[其中](https://twitter.com/danluu/status/1277222715456282625) [绝大](https://twitter.com/danluu/status/872676217350172673) [多数](https://twitter.com/danluu/status/1484268111687663620) [的](https://twitter.com/danluu/status/1449113998293491716) [comments](https://twitter.com/danluu/status/1344219344985677824) [都](https://twitter.com/danluu/status/1135308282334023680) [相当](https://twitter.com/altluu/status/1572989465504915458) [明显地](https://twitter.com/danluu/status/1271392053314781184) [错了](https://twitter.com/danluu/status/1311217788720001024)。[大多数](https://twitter.com/danluu/status/1449113998293491716)时候，根本没有任何了解这个话题的人留下 comments，而 top comment 听起来合情合理，却完全不对。此外，许多 comments 都刻薄得毫无必要。你经常会听到有人用这样的话来为刻薄的 comments 辩护：“这总比另一种情况好，那种情况下，大家只会用‘这太棒了’之类的 comments 互相吹捧”，仿佛当个混蛋就能成为抵御空洞套话的某种护身符。我见过有人反驳这种说法；被追问时，人们往往会说，不刻薄就不可能教会别人，或者教起来效率低下，仿佛告诉别人他们很蠢，就能以某种方式帮助他们学习。这就好像人们是看着 Simon Cowell 学会解释事情的，根本无法理解不夹杂人身侮辱的解释是什么样。Paul Graham 说过：“[哦，你写的任何东西，都绝对不要去读 Hacker News 上相关的 comments](https://news.ycombinator.com/item?id=5937839)。”你听到的关于 HN comments 的负面说法，大多都是真的。

然而，我还没有找到哪个 public internet forum 有更好的 technical commentary。在我熟悉的话题上，一个 thread 里哪怕只有一条见多识广的 comment 都很少见，但当这样的 comments 出现时，它们通常会浮到最上面。在其他 forums，见多识广的 comments 要么根本不存在，要么一出现就被那些听起来合情合理、实际上完全错误的 comments 埋没，而且它们出现的频率比在 HN 上还低。

按数量算，comments 里有趣的 technical “posts” 可能比 links 里的还多。当然，这取决于你觉得什么有趣，但就我的兴趣而言，确实如此。如果我看到 nkurz 的一条关于 low-level optimization 的 comment、patio11 的一条关于 business 的 comment，或者 nostrademons 的一条关于 companies 如何 operate 的 comment，我几乎可以肯定，接下来会读到一条有趣的 comment。我能想到大概 20 到 30 个人，他们不怎么写 blog，却在 HN 上写出很棒的 comments，而我怀疑，所有在 HN 上写出很棒的 comments 的人，我知道的恐怕连一半都不到[1](https://danluu.com/hn-comments/#fn:B)。

我整理了一份非常简短的清单，列出我喜欢的 comments，因为 comments 似乎总会遗失。如果你写一篇 blog post，多年后仍会有人提及它，但 comments 大多会消失。我觉得这很可惜 -- HN 上有很多很棒的内容（没错，不那么棒的内容还要更多）。

#### [MS Word 的 file format 到底是怎么回事](https://news.ycombinator.com/item?id=12472505)？

> 基本上，Word file format 就是 memory 的 binary dump。我可没开玩笑。他们只是把 memory 里的所有东西拿出来，wrote 到 disk 上。我们可以试着推想原因（也许这样 faster，也许这样能让 code smaller），但我认为最主要的原因是，当初的 developers 不知道还有更好的办法。
> 
> 后来，当他们试图 add features 时，就不得不设法让它 backward compatible。大量 complexity 就出在这里。如果允许自己 redesign 这个 file format，很多事情本来会很 simple，却被弄出了各种疯狂的 workarounds。很明显，这是 management 强制要求的，因为没有哪个 software developer 会无缘无故地让自己遭这种罪。
> 
> 后来，他们 added 了一个 fast-save feature（我忘了它实际叫什么）。它会把 changes 进行 appends 到 file，而不 changing 原来的 file。他们 implemented 它的方式确实很巧妙，但也极大地 complicates 了 file structure。
> 
> 有一件事我觉得必须指出（我记得这篇文章最初发布时，我在 slashdot 上发过一大篇东西），那就是，对 word processors 来说，2 way file conversion 几乎是不可能的。这是因为 file formats 不 contain 足够的 information 来 format 这个 document。最容易看出这一点的地方就是 pagination。file format 不会说明应该在哪里对 text flow 进行 paginate（除非它是由 user explicitly entered 的）。它依赖 formatter 来完成这件事。每个 word processor 进行 formats text 的方式都完全不同。例如，Word 对 footnotes 进行 paginates incorrectly，是出了名的。不过，他们不能 change 它，因为那会 break backwards compatibility。这也是 Word Perfect 至今仍能存活的仅有的几个原因之一 -- 它是唯一能够按 US Department of Justice 的要求对 legal documents 进行 paginates 的 word processor。
> 
> 只考虑 pagination 这个问题，你就能看出症结所在。在 reading 一个 Word document 时，你必须像 Word 那样对它进行 paginate -- 只是 file format 并不会告诉你那究竟是什么样。然后，如果有人 modifies 了这个 document，而你需要 resave 它，你就得设法 mark 它应该像 Word 那样被 paginated（即使它现在可能已经有了 Word 中没有的 features）。如果只是 pagination，你也许还能做到，但实际上，几乎所有事情都是如此。
> 
> 对于感兴趣的人，我建议读一读 XML Word file format（读一点就行）。你会看到大量用于诸如“像 Word 95 那样 Format”之类事情的 flags。这个 format 并没有说明那究竟是什么 -- 因为很明显，file format 的作者们也不知道。它已经淹没在一团无可救药的 legacy code 乱麻里，如今没有人能弄清它到底在做什么。

#### [NULL 的趣事](https://news.ycombinator.com/item?id=12007286)

> 下面是这个精妙 feature 的另一个 example：

```
  #include <stdio.h>
  #include <string.h>
  #include <stdlib.h>
  #define LENGTH 128

  int main(int argc, char **argv) {
      char *string = NULL;
      int length = 0;
      if (argc > 1) {
          string = argv[1];
          length = strlen(string);
          if (length >= LENGTH) exit(1);
      }

      char buffer[LENGTH];
      memcpy(buffer, string, length);
      buffer[length] = 0;

      if (string == NULL) {
          printf("String is null, so cancel the launch.\n");
      } else {
          printf("String is not null, so launch the missiles!\n");
      }

      printf("string: %s\n", string);  // undefined for null but works in practice

      #if SEGFAULT_ON_NULL
      printf("%s\n", string);          // segfaults on null when bare "%s\n"
      #endif

      return 0;
  }

  nate@skylake:~/src$ clang-3.8 -Wall -O3 null_check.c -o null_check
  nate@skylake:~/src$ null_check
  String is null, so cancel the launch.
  string: (null)

  nate@skylake:~/src$ icc-17 -Wall -O3 null_check.c -o null_check
  nate@skylake:~/src$ null_check
  String is null, so cancel the launch.
  string: (null)

  nate@skylake:~/src$ gcc-5 -Wall -O3 null_check.c -o null_check
  nate@skylake:~/src$ null_check
  String is not null, so launch the missiles!
  string: (null)
```

> 看来 Intel 的 ICC 和 Clang 仍然没有赶上 GCC 的 optimizations。如果你正指望那个 optimization 来获得所需的 performance，那可就惨了！不过，在过多指责 GCC 之前，想想这三个 compilers 都会在 string 是 NULL 时，对 printf("string: "); printf("%s\\n", string) 发生 segfault，尽管把 printf("string: %s\\n", string) 作为一个 single statement 时完全没有问题。你能看出为什么使用两个 separate statements 会 cause a segfault 吗？如果不能，可以在这里看看提示：[https://gcc.gnu.org/bugzilla/show\_bug.cgi?id=25609](https://gcc.gnu.org/bugzilla/show_bug.cgi?id=25609)

#### [你如何确保 autopilot backup 正在保持注意](https://news.ycombinator.com/item?id=11017034)？

> 好的 engineering 会尽可能 eliminates users 做错事的可能性。. . . 你不该 design 一个会 invites misuse 的 feature，然后再用 instructions 试图 prevent 那种 misuse。
> 
> Australia 曾发生一起叫作 Waterfall derailment 的 derailment \[1\]。它是因为 driver 发生 heart attack 而发生的，并造成了 7 人死亡（说真的，人数这么少简直是奇迹）。其 root cause 是 dead-man's switch 的 failure。
> 
> 在 Waterfall 的案例中，driver 有 2 个可以使用的 dead-man switches——1) 必须让 throttle handle 保持一个 small rotation，以抵抗 spring；或者 2) 可以将地板上的一根 bar depressed。你必须完成其中的 1 项，其想法是通过让 driver 在两者之间 alternate，来 prevent wrist 或 foot cramping。两项都没有做到就会 triggers an emergency brake。
> 
> 结果，这位 driver 太胖了，以至于在他发生 heart attack 时，他的 leg 仍能将 pedal depress 到足以让 emergency system 保持关闭的程度。因此，尽管 driver's seat 上坐着这么大一个死人，dead-man's system 却始终没有 triggered。
> 
> 我记不太清 Waterfall 那个 system 的具体情况了，不过，应对这种情况的一种 method，是要求 pedal 保持在 released 和 fully depressed 的中间位置。其想法是，失去活动能力的 leg 会 fully depress 那个 pedal，从而 trigger a brake，而 fully released pedal 也会 trigger a brake。我不知道他们是否采用了那个 system，但这确实是 rail 中使用的一种 approach。
> 
> 无论如何，这个问题在 cars 中同样可能发生。如果你 lose consciousness，foot 变得无力，那么只要 leg 足够重，就可能让 pedal 保持略微踩下的状态，具体取决于它相对于 pedal 的位置，以及它在地板上所具有的 leverage。
> 
> 我熟悉的另一个主要 system，用来确保 drivers 在驾驶位置上还活着，叫作 'vigilance'。它的运作方式是，dash 上的一盏 light 会 periodically 开始 flashing，而 driver 必须 acknowledge。如果他们没有这样做，buzzer alarm 就会开始鸣响。如果他们仍然不 acknowledge，train brakes 就会 apply，并假定 driver 已经 incapacitated。让我讲几个我参与其中的故事。
> 
> 我们刚开始时，用的是一个简单的 vigi system。driver 大约每隔 30 seconds（举例而言）就要 press a button。好，挺不错。只是后来，drivers 对每隔 30 seconds pressing the button 这件事形成了根深蒂固的习惯，以至于我们遇到了 drivers 已经睡着／打盹，却仍然每隔 30 seconds 准时 pressing the button 的情况，因为这个动作已经根深蒂固到了完全成为 subconscious action 的程度。
> 
> 于是，我们 introduced random-timing vigilance，其中的 time 会在 30-60 seconds 之间 varies（举例而言），而且只有在 light 开始 flashing 后的一小段时间内才能 acknowledge。结果，drivers 又开始在睡着／半睡半醒时，每次只要 alarm 一响就按下它，无一例外。
> 
> 于是，我们 introduced random-timing, task-linked vigilance，这才终于解决了问题。现在，driver 必须 press a button，或者 turn a knob，或者完成若干不同 activities 中的一项，而且必须在一个 randomly-chosen time 完成那个 randomly-chosen activity，才能 acknowledge 他们的 consciousness。直到那时，我们才终于彻底解决了 driver alertness 的问题。

[另见](https://news.ycombinator.com/item?id=12013713)。

#### [Prestige（声望）](https://news.ycombinator.com/item?id=11833832)

> 很好奇，他为什么需要换到一个更 prestigious 的 position？大多数人到了 30 多岁就会意识到，prestige 是一场傻瓜才玩的游戏；它通过让那些你其实并不在乎的人对你大加赞赏，诱使你去做那些没多少乐趣、你自己其实也不想做的事情。

#### [为什么 FedEx 的总部设在 Mephis](https://news.ycombinator.com/item?id=9282104)？

> . . . 我们注意到，我们还需要：  
> (1) hub location 有一个合适的、现有的 airport。  
> (2) hub location 的 weather 良好，例如 snow、fog 或 rain 相对较少。  
> (3) 能使用良好的 ramp space，也就是可以 park 和 service 那些 airplanes，以及 sort 那些 packages 的地方。  
> (4) 良好的 labor supply，例如供 sort center 使用。  
> (5) 相对较低的 cost of living，以压低 prices。  
> (6) 友好的 regulatory environment。  
> (7) Candidate airport 不能太繁忙，例如，不希望 arriving planes 必须长时间 circle 才能 land。  
> (8) Airport 的 cross winds 相对较少，而且有不止一条 runway 可供选择，以应对 winds。  
> (9) Runway altitude 不能太高，例如，不能高到 restrict maximum total gross take off weight 的程度，也就是说，要 rule out Denver。  
> (10) runways 的 ends 附近没有高大的 obstacles，例如 mountains。  
> (11) jet fuel 的 supplies 充足。  
> (12) 便于通达供 18 wheel trucks 行驶的 roads，以便在 trucks 和 planes 之间 exchange packages，例如，这样就可以将一些 parts 用 trucks 运到 hub 并 stored 在那里，再直接通过 planes shipped 给 customers；这些 customers 可以晚至比如 11 PM 才 place orders，而仍能在 10 AM 之前 delivery。  
> 所以，大约有三个 candidate locations：Memphis，以及我记得的 Cincinnati 和 Kansas City。  
> Memphis airport 的 runway 旁边有一些旧的 WWII hangers，FedEx 可以将其用作 sort center、aircraft maintenance 和 HQ office space。就这么定了——选 Memphis。

#### [为什么 etherpad joined Wave，以及为什么结果不如预期](https://news.ycombinator.com/item?id=2320172)

> sell to Google 的 decision，是我和我的 cofounders 一生中最难做出的 decisions 之一。我们为 Wave 的 vision 感到兴奋，尽管我们看到了 product 中的 flaws。Wave team 告诉我们，他们希望我们帮助他们让 wave 更 simpler、更像 etherpad，我们也觉得自己能帮上忙，尽管最终我们没能让 wave 更 simpler。我们害怕作为 competitor 的 Google：他们为这个 project 投入了更多 engineers 和更多资金，但他们 running 它的方式，更像一家 independent startup，而不是普通的 big-company department。Wave 的办公室在澳大利亚，几乎拥有完全的 autonomy。最后，在 AppJet 濒临 failure 的边缘度过 1.5 年之后，能够宣布我们的事业取得 success，并为所有冒险向我们投入资金的 investors 提供一份不错的 return，实在很有诱惑力。
> 
> 最终，我们 join Wave 的 decision 并没有带来我们希望的结果。最大的教训是，为一个 project 投入更多 engineers 和资金，实际上可能弊大于利，因此，我们因为这个原因而害怕作为 competitor 的 Wave，是错的。事后看来这似乎显而易见，但当时并非如此。其次，我完全低估了在 Wave codebase 上 iterate 会有多难。我已经习惯于熬一个通宵就 rewriting software 的主要部分。由于 Wave 所采用的 software development process，要在 product 上 iterate 几乎是不可能的。我本应对他们具体的 software engineering processes 做更多 diligence，但我却想当然地认为，既然他们看起来像 startup 那样 operating，就也能够像 startup 那样 iterate。整个 Wave team 都知道许多 product problems，但一个建立在糟糕 technical choices 之上的 large complex codebase，以及一个阻碍 fast iteration 的 cumbersome engineering process，让我们寸步难行。

#### [tech news 的 accuracy](https://news.ycombinator.com/item?id=12345365)

> 当我掌握某件事的 inside information，而它后来又被 tech press 报道出来时，article 的 readers 对它的理解与我亲身经历的情况之间的差异，总让我震惊。在我参与过的 startups 和 major feature launches 中，我见过：executives 斩钉截铁地说他们没有在做某个 product category，尽管已经有一整个 department 为此投入了一年；startups 的 founded 时间比 Crunchbase/Wikipedia 列出的日期早了 1.5 年；reporters 因为 company 拒绝公布相关信息，就数一数自己走访时见到的人数，并把它当作“team size”来报道；从未见诸 press 的 funding rounds；被报道为“for an undisclosed sum”的 acquisitions，实际金额却比 founders 如果在那家 company 从事一份 salaried job 所能挣到的还少；所谓的 project start dates，其实是 project 的人员配置达到当前规模的时间，而此前一个 small team 花在这个 problem 上的一年左右时间被忽略了（或者其他 small teams 花在这个 problem 上的 3-4 年）；还有被广泛报道为 company success 核心的 algorithms 或其他 technologies，实际上 company 根本就没有使用。

#### [Dell 的 Self-destructing speakers](https://news.ycombinator.com/item?id=7205875)

> 作为 VLC 的 main developer，我们很早就知道这件事了，这不过是 Dell 把垃圾 components 装进自己的 machine，然后怪罪别人。跟他们根本没法讨论。所以让我稍微解释一下……
> 
> 在这个情况下，VLC 只是 uses Windows APIs (DirectSound)，并向 Windows Kernel 进行 sends signed integers of 16bits (s16)。
> 
> VLC 允许对 INPUT 进行 amplification，使其高于经过 decoded 的 sound。这就像 replay gain、broken codecs、badly recorded files 或 post-amplification 一样，可能导致 saturation。
> 
> 但如果你让 mp3 file 经过 Audacity，对它进行 increase，再用 WMP 进行 play，或者在 codec output 之后放一个会 amplifies volume 的 DirectShow filter，情况也完全相同。例如，很长一段时间里，VLC ac3 和 mp3 codecs 相对于 reference output 都太 low (-6dB)。
> 
> 最坏也不过是会 reduce dynamics，并产生大量 saturate，但这不会 break 你的 hardware。
> 
> VLC 不会（也不能）通过 modify OUTPUT volume 来 destroy speakers。VLC 是一个 using OFFICIAL platforms APIs 的 Software。
> 
> 这里的 issue 在于，Dell sound cards 所 output 的 power（可以用 amplitude 的 quadratic 的一个 factor 来近似），是 Dell speakers 无法 handle 的。简单说，sound card 的 outputs 最高为 10W，而 speakers 只能 take 6W in，而且它们的 BIOS 和 drivers 都没有 block 这种情况。
> 
> 而由于很多 machines 上都有 VLC，怪罪 VLC 就很容易了。“Correlation does not mean causation”这个道理，对廉价的 Dell support 来说似乎太 complex 了……

#### [在工作中 Learning，startups 与 big companies 的比较](https://news.ycombinator.com/item?id=8278533)

> 为别人的 startup 工作时，我学会了如何 quickly cobble solutions together。我了解了 uncertainty，也学会了不管自己是否确定能行，都要 picking a direction。我了解到，大多数 startups 都会 fail，而当它们 fail 时，最终过得不错的，是那些一直在照顾自身 interests 的人。我学到了许多 basic technical skills，学会了如何 write code quickly、learn 新的 APIs quickly，以及 deploy software 到 multiple machines。我了解到，scaling a development team 的 problems 会多么快地冒出来，以及你应当多么早地开始 investing in automation。
> 
> 为 Google 工作时，我学会了如何一劳永逸地 fix problems，并把这种 culture 建立到 organization 之中。我了解到，即使在 successful companies 中，一切也都是暂时的，而出色的 products 通常是许多人辛勤工作的成果，而非源于某个了不起的顿悟。我学会了如何 architect systems for scale，也学到了许多用于 robust、high-availability、frequently-deployed systems 的 practices。我认识到了 research 的价值，以及在一个重要 problem 上投入大量时间的价值：许多 startups 采用 scattershot approach，一次又一次尝试 weekend hackathon，却发现没有人想要其中任何一个成果；而很多时候，有些 opportunities 之所以无人解决，只是因为没有人愿意付出努力。我学会了如何在 teams 中工作，并尝试理解其他人想要什么。我了解到，哪些 problems 对 big organizations 来说是真正的痛点。我学会了如何 rigorously research the market，以及 use data to make product decisions，而不是根据某一个人觉得什么最好来 making decisions。

#### [我们辜负了这个人，接下来我们要做出什么不同的改变](https://news.ycombinator.com/item?id=4324615)？

> 我参加过公司的 leadership meetings，会上只是用一个简单的 'regret yes/no' flag 来记录 departures。我的经验是，没有任何一次单独的 departure 产生过影响。Mass departures 有影响，trends 有影响，但一个人从来没有，哪怕那个人是 founder。
> 
> 那些 rationalizations 总是把问题推回 departing employee 身上：“他们 burned out 了”“他们已经失去了 effective 的能力”“他们已经另谋发展了”“他们只是没有跟着公司一起 grown”，从来不会说：“我们辜负了这个人，接下来我们要做出什么不同的改变？”

#### [AWS 的起源故事](https://news.ycombinator.com/item?id=3102129)

> 总之，我在那里的时候，SOA 工作正开展得如火如荼。那很痛苦，也是一团乱麻，因为每个 team 的做法都不同，每个 API 都不同，基于不同的 assumptions，而且是用不同的 language written 的。
> 
> 但我想纠正一种误解：这导致了 AWS 的诞生。并没有。S3 是由它自己的 team 从零开始 written 的。当时我在 Amazon，从事 retail site 的工作，Amazon.com 没有任何部分在 running on AWS。我知道，当 AWS 大张旗鼓地 announced 时，他们说过：“为 Amazon.com 提供支持的 services，现在也能为你的 business 提供支持了！”或者类似的话。这是彻头彻尾的谎言。它们唯一 shared 的就是 data centers 和一个 standard hardware configuration。即使到了我离开的时候，AWS 已经全速发展（而且可能已经在 running Reddit），Amazon.com 也没有任何部分在 running on AWS，只有少数几个 small、experimental 而且相对较新的 projects 例外。我相信现在已经有更多部分 adopted 它了，但 AWS 一直都是一个 separate team（而且据我所见，也是一个 managed 得更好的 team。）

#### [Windows 为什么这么 slow](https://news.ycombinator.com/item?id=3368867)？

> 我（以及其他人）为让 Linux Chrome build 变得 fast 付出了大量努力。一些例子包括 build system 的多个新 implementations（[http://neugierig.org/software/chromium/notes/2011/02/ninja.h..](http://neugierig.org/software/chromium/notes/2011/02/ninja.h..). ）、对 gold linker 进行 experimentation（例如 measuring 和 adjusting 那些仍然 off-by-default 的 thread flags [https://groups.google.com/a/chromium.org/group/chromium-dev/..](https://groups.google.com/a/chromium.org/group/). ），以及深入研究其中的 bugs，还有其他 underdocumented 的东西，比如 'thin' ar archives。
> 
> 但同样不可否认的是，参与过 Chrome 的 Windows build 的人，他们作为 Windows 高手的水平，远高于我作为 Linux 学徒的水平。如果你问我最初的那个问题，我会说，根本问题在于，在 Windows 上，你拥有的只有 Microsoft 给你的东西，而且你通常无法做得比那更好。例如，让 Chrome build 从 Visual Studio 上 migrating 出去会是一项庞大的工程，庞大到几乎不会有人考虑它。（换一种说法，这就是 IDE 问题：要么得到整个 IDE，要么什么都没有。）
> 
> 在应对 Windows 的 poor performance 时，人们首先去买了 SSDs，这种事我甚至从没想过（“你的 system 有足够的 RAM，所以 file system 的 kernel cache 无论如何都应该在 memory 中啊！”）。但不管出于什么原因，在 Linux 这边，一些 Googlers 觉得应该 rewrite Linux linker，让它 twice as fast（这项工作比 Chrome 还早），现在所有 Linux developers 都能从中受益。也许区别在于，人们为 Windows 或 Mac write 出很棒的 tools 时，会试着把它们卖掉，而不是免费送出去。

#### [Windows 为什么这么 slow：一位内部人士的看法](http://blog.zorinaq.com/i-contribute-to-the-windows-kernel-we-are-slower-than-other-oper/)

> 我是 Windows 的一名 developer，并为 NT kernel 做 contribute。（Proof：\[编辑：filename 已隐去\] 的 revision #102 的 SHA1 hash 是 \[编辑：hash 已隐去\]。）出于显而易见的原因，我通过 Tor 发帖。
> 
> Windows 在许多 scenarios 中确实比其他 operating systems 更 slower，而且差距还在扩大。这个问题的原因在于人的因素。你在 Linux 世界里看到的那种纯粹为了 improvement 本身、为了荣耀而做的 improvement，在这里几乎不存在。
> 
> 诚然，偶尔也会看到一些天真的人试图让事情变好。这些人几乎总是失败。对于那些有能力 allocate resources 的人认为会 impact business goals 的 specific scenarios，我们能够、也确实会 improve performance，但这项工作就像西西弗斯推石上山。没有任何正式或非正式的 systemic performance improvement 计划。我们开始关心 security，是因为 pre-SP3 Windows XP 对 business 构成了生存威胁。我们的 low performance 并没有对 business 构成生存威胁。
> 
> 你看，component owners 通常公开敌视外来的 patches：如果你是 dev，accepting 一个外来的 patch 会让你的 lead 生气（因为需要 maintain 这个 patch，还得在 shiproom 为这个计划外的 design change 作辩解），让 test 生气（因为 test 得负责确保这个 change 不会 break 任何东西，而你刚刚给他们增加了工作），PM 也会生气（因为 code churn 对 schedule 有影响）。根本没有什么 incentive 让你 accept 自己 team 之外的 changes。你总能找到理由说“不”，却几乎没有 incentive 说“是”。

#### [按 city 来看，successful exit 的 probability 是多少？](https://news.ycombinator.com/item?id=11987223)

巨大的 table 请见链接 :-)。

#### [招聘困境：hiring crunch](https://news.ycombinator.com/item?id=7260087)

> 老生常谈：startups 很可能也在 rejecting 大量 engineering candidates，而这些人的 perform 水平本来可以达到、甚至超过其现有 team 中的任何人，因为 tech industry 的 hiring processes 依靠传闻惯例，而且 irrational。
> 
> 我共同管理着一家 consultancy。我们在硅谷 operate。我们所处的是一个非常 specialized 的 niche，对 software development skills 的要求尤其高。我们的 skills 需求也会 track market，因为我们必须在 clients 的地盘上开展工作。处于 steady state 的 Consultancies，其 recruiting 与 revenue 之间有着格外 direct 的 relationship。
> 
> 几年前，我们发现自己陷入了困境。我们尝试调整各种不同的办法来解决这个问题。有一段时间，Hacker News 是我们 #1 的 recruiting vehicle。我们投放了 ads。我们参加学校的 events。我们充分动用了自己和 team 的人脉（采取的办法包括提供越来越高的 recruiting bonuses）。
> 
> 此后，我们已经解决了这个问题。我现在的看法是，无论在哪个 market，我们新增 slots 时，要 filling 它们都没什么困难 --- 我们在 Chicago（那里 recruit 极其容易）、SFBA（更难）和 NYC（最难）都有业务。我们在 recruiting 上已经轻松了将近一年（也就是一个典型 startup 的 lifetime 的一半左右）。
> 
> 我把我们的成功归因于几件事：
> 
> -   我们创建了长期开展的 outreach events（Watsi-pledging crypto challenges、与 Square 联合举办的 MSP CTF），这些活动经过 graded，让大量的人都能参与并从中获得价值，而对它们特别感兴趣的人，则可以通过 self-select，逐步走到和我们讨论工作的阶段。值得一提的是：crypto challenges 目前遥遥领先，是我们最成功的 recruiting vehicle（其次是 Stripe 的 CTF #2），但它们其实只是一系列由我们发送的 emails；本质上，它们就是一篇被我们当作武器使用、而没有浪费在 blog 上的 blog post。
>     
> -   我们彻底改革了 interview process，有三个主要 goals：(1) 在开始对 candidates 进行 selective 之前，我们就充分 over-communicate 并 sell 我们的 roles；(2) 我们把 quantifiable work-sample tests 作为 selecting candidates 时最重要的 weighted component；(3) 我们 standardize interviews，以便 track 哪些因素对 success 是 predictive，哪些不是。
>     
> 
> 这两种 approaches 都取得了回报，但 improving interviews 是两者中更重要的。比较一下 Matasano 的 lifetime 中前 2/3rds 和后 1/3rd。我们最近 hired 的典型 candidate，在早期的 Matasano 绝不会得到 hired，因为 (a) 他们不会有符合要求的 resume，而且 (b) 我们对 intangibles 赋予了过高的权重，比如 candidates 在 face-to-face interviews 中有多 convincing。但我们最近 hired 的 candidates，与我们早期的 teams 相比表现极其出色！这实际上有点神奇：我们 interview 的人，此前唯一的工作经验是“Line of Business .NET Developer”，最后他们却向我们展示如何为 elliptic curve partial nonce bias attacks write exploits，其中涉及 Fourier transforms，以及需要运行 6 hours 的 BKZ lattice reduction steps。
> 
> 怎么做到的？通过开展一个能 attracts 对 crypto 感兴趣的人的 outreach program，以及建立一个不在乎你的 resume 写了什么、也不在乎你在 interview 中有多圆滑的 interview process。
> 
> 就叫它“Moneyball” strategy 吧。

#### [你应该离开一份糟糕的工作吗？](https://news.ycombinator.com/item?id=7789438)

> 我是一名 42 岁、非常成功的 programmer，迄今为止，我在职业生涯中经历过很多状况，其中许多都极其令人丧失干劲。而我能给你的最好建议，就是离开你现在做的事情。真的。尽管你说自己没有条件这样做，但你其实有。没关系的。你是自由的。好吧，你在帮助男朋友的 startup，但为此付出多大代价才合适？如果他知道这正在摧毁你的灵魂，他还会让你这样做吗？
> 
> 我不是随随便便就用“摧毁你的灵魂”这个说法的。当这种事情像这些情形中一样缓慢发生时，你很难看清它究竟有多严重。但这是非常严峻的状况，如果放任不管，它可能损害你在余生中做好工作的潜力。
> 
> 那些提醒你警惕 burnout 的评论者是对的。Burnout 是非常严峻的状况。如果你严重地 burn yourself out，那么今后无论做什么工作，你都很难有所成效，哪怕那看起来是一份非常棒的工作。要像对待 physical injury 一样对待 burnout。我曾经 burned myself out，之后至少花了 12 年才 regain full productivity。别这样做。
> 
> -   更广泛地说，最好、最有创造力的工作，根植于快乐和兴奋。如果你失去了对 programming-related 事物感到快乐和兴奋的能力，就无法做出最好的工作。这个问题与 burnout 是 separate from and parallel to 的！如果你已经 burned out，你或许仍能在一个 project/idea 刚开始时短暂地感到快乐和兴奋，但随着日常工作的现实逐渐显现，这些感受很快就会消退。反过来，如果你没有 burned out，却也没有好奇与惊叹之心，那么你很可能根本不会让自己开始做那些出色的工作。
>     
> -   你现在越处于职业生涯的早期，这段时间对你的成长就越重要。Programmers 是通过实践来学习的。如果你把自己置于一个不断受到挑战、始终在自己能力的 top threshold 上工作的环境中，那么几年之后，你的 skills 就会有巨大的提升。这就像花几年时间 intensively learn kung fu，或者参加 Navy SEAL training 之类的。但这并不只是一次性的 constant increase。你完成事情越快，做得越 thorough、越 error-free，你能 execute on 的 ideas 就越多，这意味着你今后也会学得更快。从长远来看，programming skill 就像 compound interest。现在多一些，以后就会多得多。现在少一些，以后就会少得多。
>     
> 
> 所以，如果你把自己放在一个没有多少挑战、日复一日让人沮丧、做起事来又很慢的位置上，你就不只是眼下进展缓慢而已。你正在拉低余下整个职业生涯的 compound interest curve。这是一个严重的问题。如果我能回到职业生涯早期，我会毫不留情地排除掉自己做过的所有烂工作（而且这样的工作还真不少）。

#### [在政治上不受欢迎时促成 change](https://news.ycombinator.com/item?id=5541517)

> 讲个小故事。一位熟人讲起了修理自家后院的“drainage”的经历。他们试着种一些对 excessive moisture 很 sensitive 的 plants，但那些 plants 正在枯死。不 watering，或者只 watering 一点，似乎都没有什么改变。它们还是死了。一位 professional gardner 提出，他们的问题是 drainage。于是他们向下挖了大约 3'（那里的 soil 非常非常 wet），试图改善 drainage。因为他们住在山坡上，所以没有考虑 water table 问题。结果发现，他们的“问题”在于：为他们家和山上其他房屋供水的 water main，在他们这块地上的 pressure 太高了（因为它还得在山顶维持 pressure），以至于 pipe seams 出现 leaking，不断将数 gallons 的 water 泵入他们地块下方的 ground。问题不在他们的花园，而在于 city water supply 的 designed 很糟糕。
> 
> 虽然我从没在电话里被问过自己是不是 engineer，但在会议中以及提出建议时，我经历过与 Rachel 类似的事情。Co-workers 会在心里对你的 value 作出 assessment，然后根据这个 assessment 作出回应。如果他们已经认定你不行，就会无视你；如果你在公开场合证明他们的 assessment 是错的，他们就会攻击你。这些都是 management 问题，而这些故事中恰恰严重缺乏这方面的处理。
> 
> 如果你是一场会议的“owner”，而有人正努力让自己的声音被听见，却没有成功。那么让他们被听见，就是你义不容辞的责任。凭借你作为“老板”的 position power，你完全可以自然地打断讨论，从其他成员那里 collect 更多 data。问一问“有人有什么顾虑吗？”这样的问题也很重要，这能鼓励那些有 valid input、却过于胆怯而不敢分享的人开口。
> 
> 在一个 highly political environment 中，有两种促成 change 的方式：一种是通过 overt manipulation，也就是将 political power 集中到自己手中，然后运用它来 enact change；另一种是 covert manipulation，也就是以足够不露痕迹的方式 enact change，让 political organism 不会作出反应。（有时称为“triggering the antibodies”）。
> 
> 后者的问题是，如果你在不惹恼任何人的情况下帮助促成了 positive change，没有人会把功劳归于你（这对 change agent 是件好事，因为如果他们知道了，anti-bodies 就会作出反应；但如果你的 manager 没有意识到这一点，就不是好事了）。我问我的 manager，他希望什么 change 能成为“现实”，但他自己（或其他人）一直没能做到。他给了我一个，18 个月后，那个 change 就落实了。他不相信促成那个 change 的人是我。我建议他挑一个自己希望发生的 change，但不要告诉我，然后过 18 个月，我们再看看那个 change 有没有发生 :-) 。不过，他对 organizational dynamics 的理解也不够深入，甚至不知道，促成 change 而不让这个 change 的源头指向自己，是完全可能的。

#### [如何从 Google 获得 tech support](https://news.ycombinator.com/item?id=6837249)

> 你是否严重依赖 Google product？ ✓  
> 你是否在 Google 的 customer service 那里碰了壁？ ✓  
> 你是否已经拥有可以借助其力量、引起某个 Google employee 注意的 audience？ ✓  
> 你是否登上了 Hacker News 的 front page？ ✓  
> 好消息！你的问题应该会在 2-5 business days 内得到解决。我们其余这些依赖 google services 的傻瓜，就只能无助地盯着 inboxes，等待 support ticket 的回复（而回复永远不会来）。我觉得如今严重依赖某项 Google service，结果出了问题却被晾在一边，几乎已经成了一种成人\[仪式\]。

#### [接受 funding](https://news.ycombinator.com/item?id=7462112)

> 如果我没记错，PayPal 的情况也很相似——它以 $1.5B 被 sold，但 Max Levchin 的 share 只有大约 $30M，而 Elon Musk 的也只有大约 $100M。相比之下，许多早期的 Web 2.0 宠儿（Del.icio.us、Blogger、Flickr）虽然只 sold 了 $20-40M，但它们的 founders 只接受过小额 seed rounds，因此 purchase price 的绝大部分都归了 founders。$40M acquisition 的 75% = $1B acquisition 的 3%。
> 
> 这是 founders 在接受 funding 时值得思考的事情。如果你看看那些巨额的 tech fortunes——Gates、Page/Brin、Omidyar、Bezos、Zuckerburg、Hewlett/Packard——它们通常来自这样一家公司：在寻求 investment 时，它已经 profitable，或者已经沿着 hockey-stick user growth curve 走了很远，并且有清晰的 monetization 路径。那些为了 customers 拼尽全力、并且需要大量 outside capital 才能做到这一点的 Companies，通常会有差得多的 financial outcomes。

#### [StackOverflow 与 Experts-Exchange 的对比](https://news.ycombinator.com/item?id=3656581)

> 很多以某种方式参与过 Experts-Exchange 的人并不理解 Stack Overflow。
> 
> EE 的 basic value flow 是：“experts”为有 questions 的 novices 提供有价值的“answers”。在这个 equation 中，有一个人在 asking a question，还有一个人在 writing an answer。
> 
> Stack Overflow 认识到，每有一个人 asks a question，就会有 100 - 10,000 人把同一个 question 输入 Google，找到一个已经写好的 answer。在我们的 equation 中，我们是一个由 writing answers 的人组成的 community，而这些 answers 将被几百或几千人阅读。我们的 project 更像 wikipedia——共同为整个 Internet 创建一项 resource。
> 
> 因为那项 resource 是由 community 提供的，所以它属于 community。这就是我们的 data 可以 freely available，并且 licensed under creative commons 的原因。我们之所以特意这样做，是因为我们曾有过糟糕的经历：EE 拿走了 community-generated resource，然后决定给它套上 paywall。
> 
> 很多 EE contributors 的态度，比如 Greg Young 算出自己免费“工作”了半年，并不是每月在 SO 上 write answers 的 60,000 人所持有的态度。与他们交谈，你就会意识到，在 Stack Overflow 上，answering questions 是为了 learning。是为了 creating a permanent artifact，让 Internet 变得更好。是为了帮助别人用五分钟 solve a problem，而他们独自 solve 可能需要几个小时。这不是在免费工作。
> 
> EE 一引入 money 这个概念，就迫使每个人把自己在 EE 上的工作仅仅看作工作。

#### [从 amazon bots 身上赚钱](https://news.ycombinator.com/item?id=2475986)

> 我看到自己的一本旧教材能卖个好价钱，于是也把它挂了出来，和另外两本二手书一起出售。我给它的定价是 \$1 cheaper than the lowest price offered, but within an hour both sellers had changed their prices to $.01 和 $.02，比我的更便宜。我又降了两次价，每次降 $1，而他们每次都比我便宜一两美分。于是，我有一天每小时都把自己的价格调低几美元，直到所有人的价格都低于 $5。然后我买下他们的书，把自己的价格改了回去。

#### [经营 business 是什么样的](https://news.ycombinator.com/item?id=4060229)

> 虽然我喜欢这里表达的想法，但我认为危险在于，engineers 可能会得出一个错误结论：制作披萨是经营一家成功的披萨店的 primary limiting reagent。经营一家成功的披萨店，更多的是辛苦跑到当地酒店，留下 50 份菜单让他们摆在前台；雇用能够及时送达披萨、不会侵吞你那（razor-thin）profits，而且雇用成本又几乎可以忽略不计的司机；把厨房维持得足够井然有序，以通过当地 health inspector 的年度检查（还得处理与之相关的 47 份不同文件）；能够权衡各种 priorities，比如“我是否应该申请 bank loan，建一个能让披萨更好吃的新砖炉，明知这意味着接下来 3 年每个月都要占用我 \$3,000 的 cash flow，还是应该多雇一名厨师？”；采购食材，确保每天都能以相当稳定的价格获得数量和质量有保障的供应；制定价格，让它们对于你选定的 clientele 而言在当地具有 competitive 优势，同时又能为 business 带来健康的 gross margin；理解为什么健康的 gross margin 实际上并不 imply 健康的 net margin，而且房租仍然得付；做好足够完善的 records，让你能在无力 make payroll 之前知道自己的 business 是否正在走向死亡，并且每年都能向 taxation authorities 提供相当准确的 accounts 情况；在中号披萨 50% off 的 promotions 与不想 cannibalize 常客 business 的愿望之间取得平衡，等等等等。顺便说一句，番茄酱应该味道浓郁但不能酸，奶酪应该融化，表面只带着极薄的一层焦壳。
> 
> 你想靠 write software 谋生吗？Google 正在 hiring。你想 run a software business 吗？祝你好运。Software 现在只占你工作生活的 10%。

#### [如何应对 mismanagement？](https://news.ycombinator.com/item?id=7179946)

> 我更愿意这样看：保护别人（尤其是 senior management），让他们不必承担自己 decisions 的后果，并不是你的职责。按照你自己的 best interest 作出 decisions；确保你的 interest 与他们的 interest aligns，是 organization 的责任。
> 
> Google 过去有一个严重的问题：code refactoring & maintenance 在 performance reviews 中得不到奖励，而 launches 却备受重视，结果就是每个人都想尽可能快地 launch 东西，却没有人收拾留下的烂摊子。最后，launches 开始变慢，Larry 开始问：“为什么我们就不能有些好东西？”大家都回答：“因为你一直在付钱让我们 rack up technical debt。”因此，专门以 code health & maintenance 为目标的 teams 成立了，原本就在为这些目标努力的 teams 获得了更多 visibility，refactoring contributions 也开始在 perf 中算数了。此外，许多受够了这种状况的 ex-Googlers 去了 Facebook，而且我听说，他们在那里建立了一种 culture，让那些脏活累活般的 engineering maintenance 得到 peers 的重视。
> 
> 如果人们只是英勇地自我牺牲，为了做没人关心的工作而 burnt out，这一切都不会发生。有时候，只有后果变得十分显眼，那些有 decision-making power 的人才会意识到存在问题，并开始纠正它。如果这些后果始终没有出现，他们就会一直相信这不是问题，也不会多加关注。

#### [immutability 的一些弊端](https://news.ycombinator.com/item?id=9145197)

#### [承担责任](https://news.ycombinator.com/item?id=8082029)

> 祖父教给我的是，你余生都要与自己作出的所有决定相伴。当你作出的决定让别人面临风险时，你也承担了一种风险：你会让某个人的生活变得更艰难，甚至可能艰难得多。或许更重要的是，无论说多少句“我真的很抱歉做了那件事……”，都无法挽回。有时是小事，比如以为大家都吃过了，就拿走最后一份食物；有时是大事，比如认定家已经足够近，自己也足够清醒，可以安全到家。这些都是我们每天会作出的决定。随着年纪增长，那些我希望当初能作出不同选择的决定，分量丝毫没有减轻。你可以对自己的选择自欺欺人，为它们寻找借口，但这同样改变不了它们。
> 
> 年轻时，我完全不懂这些。

#### [那些不完全是在说谎的人](https://news.ycombinator.com/item?id=2819426)

> 我花了太长时间才明白这一点。有些人确实真诚而热切地相信他们对你说的话，但现实中，他们个人并没有能力让它实现，所以你不能真的指望那个“承诺”。
> 
> 我以前以为那些人是在说谎，好从中占便宜，但随着年纪增长，我逐渐认识到，这些满口“没问题”的人经常获得 promoted。而且，其中有些人真的相信自己说的话。
> 
> 作为一名 engineer，我发现，一旦我能对某个人的 'yes-ness' 进行 'calibrate'，我就能与他们共事，因为我明白，他们作出的只是 'wishful' commitments，而不是 'reasoned' commitments。
> 
> 所以，当 Steve Jobs 这样的人说“我们要把它做成一个 open standard！”时，我的第一个问题就是：“太好了，我有了你对把它做成 open standard 的支持，那么，当人们联合起来反对这项工作时，我可以指望你运用自己的 position influence 来帮助我，对吧？”如果这个问题的答案是否定的，那他们就是在说谎。
> 
> 当然，这个区别很微妙，但很重要。Steve 显然不会去参加 standards meetings、vote 等等，但假如 Manager Bob 因为要派 5 个人去参加致力于把 Facetime protocol 推为 open standard 的 Open Video Chat Working Group，而被 accounting 质疑会超出 travel budget，那么 Manager Bob 就会去找 Steve，说：“这里我需要你的帮助，这 5 个人必须去为这个 standard 据理力争，免得它被 Google 将要出席的那 5 个人搞成一坨屎。”接着 Steve 飞快地给 accounting 发了一句：“别再为难这家伙，我们需要这么做。”那就一切都好。反过来，如果他说：“我们得省钱，派一个人去。”那么在这种情况下，我就更认同他在含糊其辞、搪塞敷衍的指控了。

#### [是什么让 engineers 变得 productive](https://news.ycombinator.com/item?id=5496914)？

> 对于在 Google 内部工作的人来说，非常值得看看 Jeff & Sanjay 的 commit history 和 code review dashboard。就 code written 而言，他们实际上并不比一个熟悉自己 codebase、水平不错的 SWE3 更加 productive 多少。
> 
> 他们之所以有 rockstars 的名声，是因为他们能把这种 productivity 用在真正重要的事情上；他们能够找出问题中真正重要的部分，然后把精力集中在那里，因此最终结果的影响力会远远超过那个 SWE3 写出的东西。那个 SWE3 可能会把时间花在 writing 一堆 unit tests 上，去 catch 那些本来就不会出现的 bugs；或者花在从一个 system migrating 到另一个实际上并没有多大 improvement 的 system 上；又或者走进一个 architectural dead end，最后只能在以后 rewritten。Jeff 或 Sanjay（或其他达到那个水平的人）则会把时间花在把 proposed API 拿给 clients 过目、确保它 meets their needs 上，或者 measuring subsystems 的 performance，以便充分理解自己的 building blocks，又或者在 building system 之前，先在脑中 simulating 它的 operation，从而 rapidly test out alternatives。他们实际上并不比 junior developer write 更多 code（往往还会 write 得更少），但他们确实 write 的 code 会给他们带来更多 information，这让他们能够确保自己 write 的是 rightcode。
> 
> 我觉得，这一点需要比现在得到多得多的强调，因为围绕 10x developers 已经形成了一整套神话，却并没有多大帮助。尤其需要认识到，如果你不让这些 developers 自己作出 architectural choices，他们很快就会变成 1x developers（甚至更差）——他们之所以出色，首先就是因为他们知道如何判断某些工作是否会毫无用处，并从一开始就避免去做。如果你硬要他们照做，他们就会和其他任何 developer 一样 slow。

#### [把活干完，当个英雄](https://news.ycombinator.com/item?id=2682645)

> 我也曾听过一次那套英雄论调。如果再有人提起“英勇”这个词，而现场又没有大楼着火，我就会立刻开始找新工作。在我们这个行业里，它似乎普遍都是这样一番话的暗语：“我们要开始剥削你了，因为这个 project 是 understaffed，而且在时间上也是 under budgeted，而这完全就是我们事先计划好的，所以你最好拿出点硬汉气概来。”
> 
> 如果你是在 writing Quake，情况也许有所不同，但我敢保证，那一年 best selling 排名第 43 的 game 里的 programmers，也听过那些 death march 结束后荣耀就在前方的故事，被这样“鼓励着继续前进”。

#### [通过看电影学习 English](https://news.ycombinator.com/item?id=7333625)

> 有一次，我在这里用 English 和一位好朋友说话。  
> “想不想出去吃烤鸡肉串？”  
> “去你妈的！”  
> “……改用 Japanese 我最近是不是做了什么特别过分的事，得罪你了？”  
> “没有，当然没有。”  
> “哦，那就好，我刚才有点担心。所以，那句话只有在你极度恼火、特别想冒犯我的时候才会说；或者，我想朋友之间也可以拿它开玩笑，但你我平时都不这么说话。”  
> “我是从一部电影里学来的。我以为它的意思是‘不。’”

#### [聪明，而且能把事情做成](https://news.ycombinator.com/item?id=2838149)

> 真实故事：我去听过一位“engineering elders”的 talk（这些人是 Emp# 很低的 engineers，被认为相当成功，是员工应当效仿的对象 :-) 这个人说，自己来到 Google 工作时，被安排去做 XYZ system（遗憾的是，我不能透露实际的 system）。他们说，自己花了几天时间查看那个 complicated、老态龙钟的 system，没能弄明白，于是就 wrote 了一个新的 system。没错，而且他们还 committed 了它。这人简直就是 coding 之神，不是吗？（讽刺）我问那个旧 system 后来怎么样了（我知道答案，但想听听他们的看法），他们说它还在，因为还有一些东西在 used 它，不过（说起来颇为自豪）其他几乎所有东西都已经 moved 到他们的新 system 上了。
> 
> 所以，如果你读得仔细，就会发现，这个人 created 了一个新 system，来“replace”一个自己并不理解的 existing system，并让几乎所有人都 move 到了新 system。这让他们成了大牛，因为他们有了一项可以写进 internal resume 的大成果，而一大堆人不得不 write 新 code，才能从旧 system adapt 到这个新 system。这个新 system imperfectly recreated 了旧 system（别忘了，他们并不理解原来的那个），以至于 system 中那些 relied on 更 obscure 的部分的部分，至今仍未 converted（因为显然没有人弄懂 dependent code 或那个旧 system）。
> 
> 这个人聪明吗？在一些同事看来，简直聪明得耀眼。他们把事情做成了吗？那他妈当然了，他们一个人就从零开始 wrote 了 XYZ system 的 replacement！一个人！你能想象吗？我会 hire 他们吗？除非他们是我的候选人里最后一个 qualified 的人，而且我已经没时间了。
> 
> 这则轶事概括了那些聪明又能把事情做成的人危险的一面。

#### [Public speaking 技巧](https://news.ycombinator.com/item?id=6199544)

> 有些孩子是踢着 football 长大的。我是练着 public speaking 长大的（实际上，这是针对 speech impediment 的 behavioral therapy）。如果你想在短时间内大幅进步：
> 
> 1) 如果你发现自己在 output 时 buffering，与其发出 hesitation noises，不如干脆 pause。人们会把这理解为深思熟虑和聪明。比起花同样多的时间说“嗯”“啊”“就是”等等，这样做的效果好得惊人。练习什么也不说。很多时候，什么也不说就是最好的表达。（一个很适合什么也不说的时机：掌声或笑声响起时。）
> 
> 2) 人们对 voice 的记忆远比对 content 的记忆深刻。不是 vocal voice，而是你的 authorial voice，也就是 English 老师教你从 written documents 中辨识的那种东西。找到一种适合你自己和你通常面对的 audiences 的 voice 后，你就可以把它发挥到极致。
> 
> 我开始 speeches 的方式基本只有一种：讲一个 self-deprecating joke。它几乎总能逗笑听众，而当大家和我一起笑时，我就紧张不起来，所以这有助于打破僵局，让我们热起场来，进入 main topic。
> 
> 3) Posture hacks：如果你面对的听众多到一张餐桌坐不下，就在听众的左边、中间和右边各选一个人。这三个人就是你新交的最好的朋友，他们是来听你讲话的，但不知为什么，周围却挤着一大群与这场 speech 无关的哺乳动物。真有意思。讲话时，以你觉得自然的节奏，在这三位最好的朋友之间轮流进行 eye contact。（如果你不知道怎样才算自然，对我来说，先按大约每两句话换一个人就行。）
> 
> 所有 audience——无论是你的朋友，还是那些无关的哺乳动物——都会觉得，在 speech 中你直视他们的时间足够让他们受宠若惊，却又没长到令人发毛。
> 
> 4) Podiums 是某个憎恨 introverts 的虐待狂发明的。别让他得逞。要站在听众能看见你全身的位置 Speak。
> 
> 5) Hands：插口袋，不行；拿笔，不行；fidgeting，不行。Gestures，可以。如果你的 gross motor control 还不足以让你同时讲话和 gesture（没开玩笑，这曾经是我的一个问题），那么把双手放在身体前方的 neutral position 就很好。
> 
> 6) 对于需要多少 preparation 或 memorization，很多人有不同的看法。一般来说，牢牢掌控 speech 的 narrative structure，同时又不拘泥于 sentences 的确切 ordering，对大多数人而言是个不错的平衡。（讲到 conclusion 时，你自己不应该感到意外。）
> 
> 7) 如果你站上去之后，关于 microtactical phrasing 的其他东西都忘了，那就记住：大多数人在 speaking informally 时，并不会自然而然地使用足够的 transition words，这往往会让 speeches 失去 narrative cohesion。比你平时觉得需要的再多加几个。（“这方面的另一个例子是……”“这就是为什么……”“此外……”，等等。）

#### [company 可能是 bad fit 的一个原因](https://news.ycombinator.com/item?id=3018643)

> 我能理解这一点，但我也能理解这个问题的另一面。有时问题不在我，而在你。假设一个能把事情做成的人，到了你的 organization 里却突然无法 delivering。问题可能在他们，但也可能在你。
> 
> 我在 Google 工作时就有过这种经历。在那里，想做成任何事情都让我苦不堪言。我花了一些时间 evaluating 这件事，因为在此前的职业生涯里，我从未遇到过无法推动事情进展的情况，而我真的很想弄明白原因。简而言之，Google 培养出了一批人，他们即使不是把全部时间，也把很大一部分时间花在 preventing change 上。我花了好一阵子才弄明白，是什么让一个人变得 anti-change。
> 
> 他们担心的是 risk 和 safety。人员经常调动，于是一些人负责着并非由自己 build 的 systems，对其中所有 moving parts 也并不了解，而一旦这些 systems 出了问题，他们就很可能得到 poor rating。面对这种处境的人，你要么 educate 他们，带着他们一起走，要么直接碾压过去。Education 需要时间，而在这段时间里，那位“老师”做不成任何事情。从 evolutionarily 的角度看，这就有利于碾压别人的做法 :-)
> 
> 所以，你可以 hire 一个能做成事情的人，但如果在你的 organization 里，做成事情要求他们必须当个混蛋，而他们又不愿意这样做，那么，他们就远远无法像你希望的那样 successful。

#### [在 Google 工作是什么样的](https://news.ycombinator.com/item?id=3473117)

> 我看得出这是一个外人写的，因为它着眼于 perks，又重复了几个流传进 popular media、却并不那么准确的陈词滥调。
> 
> 大多数 Googlers 都会告诉你，在那里工作最棒的地方，是能够和非常聪明的 coworkers 一起，带着大量可供支配的 resources，研究真正困难的 problems。我记得曾问 interviewer，如果我有一个很酷的 20% idea，能不能使用 Google 的 index 之类的东西。他说：“当然。我们鼓励这样做。我经常直接拿来 4000 台左右的 machines，然后 run 一个 MapReduce，来 test out 某个 hypothesis。”我问那位 phone screener 在那里工作是什么感觉时，他说：“这是一个真正聪明的人去了以后会变得 average 的地方。”事实证明，这话不仅是真的，而且说实话，这也是在那里工作带给我的最好的收获之一。

#### [NSA 与 Black Hat 的较量](https://news.ycombinator.com/item?id=6136338)

> 这整场活动都是一场精心安排的 press op。Keith Alexander 是一位在 SIGINT、electronic warfare 和 intelligence 领域有着 ~30 year 资历的老手，也是一位 Four-Star US Army General --- 这个身份的重要程度可能比你想象的还要高。他是一个真正意义上的 spy chief，也是一位老练的 politician。谁要是以为，他走进 Caesars 那个 conference hall 时，没有对 speech 的 outcome 作出近乎完美的 forecast，那就是在自欺欺人。
> 
> 对 Alexander 起哄，恰恰正中他的 strategy。这给了他一个机会，让他显得比 detractors 更 reasonable；而从更广泛的意义上说，也让 NSA 显得比 NSA surveillance 的 opponents 更 reasonable，这令人警惕。他得以利用 audience reactions 来“split the vote”，让那些很可能对 NSA programs 怀有严重疑虑的人，也为他平静、优雅地应对高声辱骂而鼓掌；其中很多人鼓掌，可能只是为了抗议那些起哄者，毕竟后者让他们更难听清 Alexander 想说什么。
> 
> 这场 keynote 根本没有提供严肃的 Q&A。questions 都经过了 pre-screened；attendees 能做的只有对它们 vote。这场 speech 不可能产生任何其他结果，只会成为一场实际上无人质疑、为 NSA 的 programs 高声辩护的演说。

#### [deadlines 是必要的吗](https://news.ycombinator.com/item?id=2507946)?

> 有趣的是，我在 Google 工作时，最让我惊讶的一件事，就是那里几乎完全无法理解 'deadline' 这个 concept。多年来，这家 company 的 shipped 方式，就是把它 committing 到 release branch，再让 code 在几个星期内 deploy 到 'fleet'。
> 
> 当然，那里也有一些 'processes'，比如“先在某个 cluster 里对它进行 Canary，观察几周 results，再把它推向全世界。”不过，完全 vertically integrated 确实是一种独特的处境。

#### [Windows 与 Linux 上的 Debugging 对比](https://news.ycombinator.com/item?id=5125078)

> 作为一个非常有经验、曾尝试 switch 到 Linux 的 game developer，我以前就发帖谈过这件事（还遭到了顽固守旧的 Linux 人士猛烈的抨击）。
> 
> 主要原因是，Linux 上的 debugging 糟透了。gdb 就是不好用，而所有那些试图与 gdb 进行 interface、以“improve”它的 IDEs，也都做得很糟糕（主要是因为 gdb 本身就不擅长被 interfaced with）。需要有人从轨道上把这个地方炸平，再从头 build 一个新的 debugger，并 provide 一个 library-style API，让 IDEs 可以用丰富而细致的方式 inspect executables。
> 
> Productivity 至关重要。如果缺少一个合理的 debugging environment，哪怕只损失我 5% 的 productivity，也已经太多了，因为制作 games 需要投入如此多的工作。到了 project 的末尾，我根本就没有剩下的 5% 精力了。它需要你倾尽所有。（但目前 Linux 的情况造成的 productivity drain 远远不止 5%。我不知道确切是多少，但如果要猜，我会说大概是 20%。）

#### [当你变得有钱时会发生什么](https://news.ycombinator.com/item?id=7528556)?

> 有趣的是，人们甚至直到变得“有钱”之后，才知道自己对钱怀有一种 complex。我见过很多人，也许有一百个，从“为了付账单而工作”，变成“天哪，我现在的钱足以支付眼下、甚至可能是今后的所有账单”。这还不包括曾住在我们 neighborhood、某一年中了 CA lottery 的那个人。
> 
> 它对人的影响往往出乎他们的意料。如果来得突然（比如 lottery winning 或突如其来的 IPO surge），可能很难消化。但重要的是，要意识到自己正在消化一件非同寻常的事。就像亲人去世，或配偶突然与你离婚一样。
> 
> 并不是每个人都觉得“内疚”，也不是每个人都觉得“得意”。Bay Area 的许多 millionaires 和 billionaires，外表看起来没有变化。但归根结底，这种 emotion 来自 values 与 reality 之间的 cognitive dissonance。你 value 的是什么？reality 是什么？
> 
> 我在 Google 认识的一位女性，刚开始在 Google 工作时，内心极其矛盾。她一直觉得，如果自己的钱多到超出所需，就会帮助那些她看到的无家可归的人。等到她变得有钱之后（靠的是 Google stock value），她却发现，自己想把钱存下来，留给未来孩子的 education 和 needs。她是个坏人吗？以前是吗？后来是吗？如果你把原本供孩子上大学的钱捐给当地 foodbank，你的孩子会恨你吗？如果你有能力填补 foodbank 目前的 food gap，却没有这样做，你的 peers 会恨你吗？

#### [Microsoft 的 Skype acquisition](https://news.ycombinator.com/item?id=2531332)

> 这是 Microsoft 的 ICQ 时刻。在一家公司的 core competency 正变成 commodity 的时候，为它 Overpaying。有人对 Skype 有哪怕一丁点 loyalty 吗？当然没有。他们会用自己的 SmartPhone、tablet、computer 等设备里 built into 的任何 video chat。他们会用 FaceBook 将来推出的 video chat service，或 Google 提供的某个东西。既然已经有这么多 alternatives，而且它们都已 deeply integrated 到人们正在使用的 products/services 中，就不会有人再主动去找 Skype。当然，也不会有人仅仅因为某个 Microsoft product 有 Skype integration 就买它。谁在乎那是 FaceTime、FaceBook Video Chat 还是 Google Video Chat？对 user 来说都一样。
> 
> 有 $7B，他们本该搞一场声势浩大的 PR stunt，直接送出大约 15 million 部 Windows Mobile phones。它并不是糟糕的 product——他们只是需要让人们知道它存在。如果他们想把钱冲进马桶，那还不如在这个过程中让 users 参与进来，对吧？

#### [Google Fiber 怎么了](https://news.ycombinator.com/item?id=12793300)？

> 在 Fiber team 还很年轻的时候，我曾短暂在那里工作过（基本上就是 launch 前 2 weeks 到 launch 后 2 weeks——我从 Search 借调过去，就是为了让他们能达到 launch goals）。我在的时候，bottleneck 是 local government regulations，事实上，之所以选 Kansas City，就是因为它有统一的 city/county/utility regulatory authority，而且对 Google 非常友好。要 lay fiber to the home，你要么需要 utility poles 上的 right-of-ways（这些 utility poles 属于 Google 的 competitors），要么需要挖开街道的 permission（这需要从 city government 获得一大堆 permitting）。无论哪种情况，cable & phone companies 都与 local regulators 关系极其密切，因此，你面对的是心怀敌意、而你又非得拿到其 approval 不可的 gatekeepers。
> 
> technology 很棒（1G Internet 和 HDTV！），software 也都运作得非常好，而 hiring contractors 来 lay fiber 本身的 economics 实际上也算得过来。大问题是 regulatory capture。
> 
> 事后回看 Uber 和 AirBnB 的 success，我会说，打开 ISP business 的办法，就是给你的 customers 提供能让他们集体违法的 tools。比如，你可以想象一家 ISP startup 基本上这么说：“这里有个 box、一根 wire，还有一张标着其他 customers 的 locations 的 map。Plug into 他们的 jack；如果你能说服其他人也 plug into 你的，我们就根据你 sign up 的人数，给你的 monthly bill 打个 discount。”但 Google 总体上不愿违法——他们会一直走到法律允许的边界，但如果 regulatory agency 说“不，你不能这么做”，他们就不会做，而不是去和 agency 抗争。
> 
> 事实上，Fiber 正在被逐步淘汰，转而采用 Google acquisition 的 WebPass；它做的基本上就是这回事，只不过用的是 wireless，而不是 fiber。WebPass 只需要 building owner 的 consent，不必让 city 参与。

#### [在 Microsoft 的 TechEd 演讲是什么体验](https://news.ycombinator.com/item?id=6100368)

> 我在 US 和 Europe 的 TechEds 上都演讲过，并且两次在 attendee feedback 中排进 top 10。
> 
> 我再也不会去 TechEd 演讲了，我也把同样的话、同样的理由告诉了 Microsoft。活动工作人员要求过多，而且不尊重演讲者的时间。他们反复拉我参加强制性的 virtual 和 in-person meetings，讨论那些本该通过 email 交代的无聊细节。他们甚至规定演讲者穿什么颜色的裤子。简直是荒唐的 micromanaged。

#### [为什么 Hertz 突然变得这么不靠谱](https://news.ycombinator.com/item?id=12855236)？

> Hertz 今年早些时候 laid off 了几乎所有普通 IT staff。
> 
> 为了拿到 severance，我们被迫 train 那些在 India、来自 IBM 的 replacements。Hertz 采用 IBM 和 Austerity 的 strategy，是新 SMT 针对一塌糊涂的 balance sheet 提出的 solution，但他们却给自己发了奖赏，让 executive compensation 比上一年增加了 35%，其中包括给 CIO 的 \$6 million bonus。
> 
> 我个人进了一家 Alphabet company，拿到了大幅 raise，现在能做非常棒的事情，所以我过得不错。但直到今天，想到我们曾经那么出色的 Hertz team——里面都是非常聪明的人，由我遇到过的最好的老板带领，而且真正推动着 Hertz 的 innovation——就这样像昨天的垃圾一样被扔掉，我还是很难过。

#### [在 startups 把禁止 sales 的 clauses 写进 contracts 之前，它们有时会通过 backchannel communications 阻止 sales](https://news.ycombinator.com/item?id=10705646)

> 别指望自己一定能靠 sell stock 来 finance taxes。我在工作 seven years 后离开，自认为当时与公司的关系非常好，但当我准备 sell 时，deal 被叫停了 \[1\]。幸运的是，我有 backup plan，所以没出事 \[2\]。
> 
> \[1\] 我与公司的一位 investor 达成了 handshake deal，随后这位 investor 就不再回复我了。我追问时，他说这笔 deal “实在太小了”。我向公司求助，他们说，其实是他们让他不要从我这里 buy。如果他们不是出于某种原因决定告诉我，我永远都不会知道。这里的教训是，private company stock 的 markets 往往很小，而 buyers 更在乎自己与公司的 relationships，而不是拿到你的 shares。即使 stock terms 允许他们 buy，他们也可能不会买。

#### [Amazon 一项旨在 reduce interviewing cost 的 pilot program](https://news.ycombinator.com/item?id=13076821)

> 我和 OP 一样参加了第一场 test，其中 logical reasoning 的部分对我来说似乎有点不相干，也浪费时间。但和第二场 online test 比起来，那根本不算什么。
> 
> 第二场 test 的 environment 就像 Black Mirror 里的场景。他们不仅要求全程开着 webcam 和 microphone，我还必须 install 他们的 custom software，好让 proctors 能 monitor 我的 screen，并 control 我的 computer。他们打开 macOS system preferences，disable 所有用来 take screenshots 的 shortcuts，还 manually closed 了我正在 running 的所有 background services（连 f.lux 都不放过！）。
> 
> 接着，他们让我拿起 laptop，用 webcam 带他们看一遍我的房间。他们特别要求看看我桌上的东西，以及房间的墙壁和天花板。出于显而易见的原因，我在桌上放了铅笔和纸，准备用作 scratch paper，他们却告诉我不允许这样做。这显然让我有点不快，因为我会用它来 sketch out examples 和 concepts。他们还看到了我桌上的手机，让我把它放到伸手够不到的地方。
> 
> 之后，他们告诉我，在 test 进行到一半、允许有 5 minute bathroom break 之前，我都不能离开房间。我忘了告诉室友我在参加这场 test，他正在线上玩 L4D2，闹出了不小的动静（显然有点让人分心）。我问 proctor，能不能暂时离开房间，请他安静一点。他们说，bathroom break 之前我不能离开，所以我什么也做不了。后来，我正忙着思考一道题，调整了一下在椅子上的坐姿，脸稍微移出了 camera 的 view。proctor 又发消息给我，让我挪一挪，好让他们看到我的整张脸。

#### [Amazon interviews，第 2 部分](https://news.ycombinator.com/item?id=13077230)

> interview 的第一部分和链接里描述的经历完全一样。没有 coding questions，只有 reasoning。第二部分我得使用 ProctorU，而不是 Proctorio。我个人觉得这段经历非常古怪，但也可以理解，稍后我会说到这一点：全程都有人通过我的 webcam 看着我，我的 microphone 也一直开着。他们需要在 test 前检查我的身份证件。他们要求我向他们展示我所在的整个房间（也就是我的卧室）。我的 desktop computer 在 laptop 后面开着，所以我把 computer 关了（我不记得是我主动提出的，还是他们要求的），但他们还要求我拿东西把 monitors 盖起来；我觉得既然已经关了，再这么做就有些可笑，于是拿毛巾盖住了它们。然后，他们使用 LogMeIn 来 remote into 我的 machine，以便 check running programs。我 quit 了所有个人 chat programs，基本上只让 Chrome window 保持 running。
> 
> ...
> 
> 直到 received an offer，我才和真正就职于 Amazon 的真人交谈过（通过 email 或 webcam）。

#### [被 Oracle acquired 是什么体验](https://news.ycombinator.com/item?id=13199717)？

> 我的 company 被 Oracle acquired 了。我们以为一切都会没事。起初什么都没变。随后，他们逐渐开始收紧螺丝。laptop replacement policy 是 5 年一换。你拿到的是 corporate standard laptop，而且你还得喜欢它。Sales 呢？哦，那帮人每两年就能买新的 Macs，想要什么就有什么。这时你就明白了 Software Engineers 在 company hierarchy 中的 rank。对于同样 size 的 deals，Oracle 把我们 product 的 average price 从 $100k 提到了 \$5 million。我们的 sales 从 $5-7m 增长到超过 $40m，engineering headcount 却没有增加（team 共 15 人）。可到了发 bonus 的时候，这些都不算数，我们全都被 stack-ranked，有些人一无所获。我作为 top performer，拿到了一点 options，可能值 $5k。
> 
> Oracle 存在的目的，就是从 Fortune 1000 身上 extract 尽可能多的钱。其他所有人都可以滚蛋。你在 internet 上无能狂怒毫无意义。只要没有惹怒 $X 的 CTO，就无所谓。如果能让那个 CTO 开出更大金额的支票，那就会得到极其热情的拥护。
> 
> 这种 culture 会消磨掉许多（但不是所有）优秀的人，他们随后便会离开。留下的是大量平庸之辈和 architecture astronauts。product 越 complex 越好——这意味着更多 consulting 收入！
> 
> 我的亲戚在一家依赖 Micros 的 business 工作。Oracle announced the acquisition 时，我告诉他们立刻着手准备 backup plan，因为 Oracle 迟早会坑他们。几年过去，这正在成为现实：Oracle 正逐步把 Micros dealers 和 ISVs 排除在外，一边吞下所有 revenue，一边 hiking prices。

#### [怎样避免 hiring 那些做 negative work 的 developers](https://news.ycombinator.com/item?id=13209317)？

> 在实践中，我们必须面对这样一个事实：我们一味追求更 stringent 的 hiring standards，并不真的是在 selecting 最优秀的人，而只是在 selecting 更少的人；所用的方式可能与能否胜任工作有关，也可能毫无关系。来看看我职业生涯中的几个 examples：
> 
> 有个人是我见过最 prolific 的 developer：他一个周末就能 rewrite 整个 subsystems。问题在于，那些 susbsytems 并不一定比原来更好，不过是 trading bugs for bugs，而任何想参与其中的人，都得重新熟悉那个 programmer 这周又冒出来的独特习惯。在 4 个月里，他轻轻松松就让自己的 project 损失了 12 man/months 的工作量；management 花了这么久才意识到，必须让他走人。
> 
> 一家 company 的大型 UI framework 相当 broken，一位新来的 developer 把它 fixed 了。很棒，对吧？随后，他得到了对 framework 的 changes 行使 code review veto 的权力，而他的 standards 和待人态度让大家尝试两三次后，就不再 contributing 了。实际上，大家觉得这个 framework 已经 antiquated，它也就死掉了，于是大家决定 build 一个新的：好嘛，负责 building 新 framwork 的还是同一个 developer，而且 200+ 位 developers 都被强制要求使用它。Total contribution 显然是 negative。
> 
> 一位非常 fast、能 wrote working code 的 developer，一直 managing 一个相当大的 500K line codebase，后来得到了一些 developers 来帮忙。他不认同 internal documentation，也不认同 keeping interfaces stable。他同样不认同 writing 不 brittle 的 code，也不认同 unit tests：新 developers 的 Code changes 经常 broke things，而这位老手会赶来，在紧急关头 fix everything，显得无比出色，其他所有 developers 在 management 看来却像是无能之辈。然而他们并不是：调到其他 teams 后，他们表现相当成功。只不过原来那位 developer 确保了其他人什么都碰不了。最终，原来的 developer 被派去做其他事情后，这个 experiment 又试了一次。虽然花了几个月，但新的 replacement team 成功 modularize the code，新人也确实能够 modify the codebase productively 了。
> 
> 所有这些 negative value developers，在非常 specific conditions 下可能都很有价值，而且在一场严苛的 job interview 中也会表现得不错。但他们仍然是糟糕的 hires。根据我的经验，真要说有什么效果，那种要求人在 interview 中显得更聪明或 work faster 的更严格 process，产生的反而是与我期望相反的效果：最终 selecting for 的是那些想得更少、做得更快、building debt faster 的人。
> 
> 我最欣赏的 developers，在典型的 stringent Silicon Valley intervew 中全都表现不佳。他们 work slower，想得更多，并且把自己写下的每一 line of code 都视为 technical debt。他们不会 memorized 一百万种 algorithms：更多时候，他们会去查 sources，还会花大量时间写 tests，那些 tests 几乎也可以充当 documentation。这些 traits 中很少有哪项会在 interview 中被视为 positive，但我认为它们对于 creating good teams 至关重要，只是几乎没人会 select for 它们。

#### [Linux 与 Solaris 的 demise](https://news.ycombinator.com/item?id=13081465)

> 我在 Solaris 上 worked 了十多年，有一段时间，它通常是比 Linux 更好的选择，尤其是因为 price/performance（其中包括 run 一个给定的 workload 需要多少 instances）。它值得为之奋斗，而我也确实奋力争取过。但 Linux 如今几乎在所有方面都已经 technically 更好。无论是 Out-of-box performance、tuned performance、observability tools、reliability（在 patched LTS 上）、scheduling、networking（包括 TCP feature support）、driver support、application support、processor support、debuggers、syscall features，等等，都是如此。上次我查看时，ZFS 在 Solaris 上比在 Linux 上 worked 得更好，但这也是 Linux 一直在迎头赶上的一个领域。我对 Solaris 将来能赶上 Linux 几乎不抱希望，对 illumos 的希望就更小了：Linux 现在每月有大约 1,000 名 contributors，而 illumos 只有大约 15 名。
> 
> 除了 technology advantages，Linux 还有大出 orders of magnitude 的 community 和 workforce，已经投入精力掌握 skills 的 staff（re-education 是 TCO calculation 的一部分），已经投入 infrastructure 的 companies（rewriting automation scripts 也是 TCO 的一部分），以及好得多的未来 employment prospects（这是一个可能影响人们是否愿意到你的 company 从事那个 OS 相关工作的 factor）。即使我拥有相当丰富且广为人知的 Solaris expertise，与 Solaris 相关的 employment prospects 仍然黯淡，而且一年比一年差。凭借我的 Linux skills，我可以在 Netflix（我非常推荐）、Facebook、Google、SpaceX 等很棒的 companies 工作。
> 
> Netflix、Facebook 和 Google 这样的大型 technology-focused companies，拥有作出 technology-based OS decision 所需的 expertise 和意愿。我们有专门负责 OS 和 kernel 的 teams，具备深厚的 expertise。Netflix 的 OS team 中有三名 staff 以前在 Sun Microsystems 工作，他们的 Solaris expertise 比 Linux expertise 更丰富，我相信你在 Facebook 和 Google 也会找到类似的人。而我们正在选择 Linux。
> 
> 选择一个 OS 涉及许多 factors。如果出现了一个更好的 OS，我们会先开展彻底的 internal investigation，涉及 microbenchmarks（包括我写的一套 automated suite）、macrobenchmarks（取决于 expected gains），以及使用 canaries 的 production testing。我们能够根据 price/performance，对 cost savings 作出 rough estimate。我们的多数 microservices 的 run hot 部分在 user-level applications 中（可以想成 99% user time），而不在 kernel 中，因此很难从 OS 或 kernel 获得 large gains。Gains 更有可能来自 off-CPU activities，例如 task scheduling 和 TCP congestion，以及 indirect 的方面，例如 NUMA memory placement：这些都是 Linux 处于领先地位的领域。通过把 kernel 从 Linux 换成其他东西来获得 large gain，会非常困难。仅从 CPU cycles 来看，最应该受到关注的 target 是 Java，而不是 OS。但假设我们真的以某种方式找到了一个 gain 足够 significant 的 OS：接下来我们会考察 switch 的 cost，包括 retraining staff、rewriting automation software，以及 issues 出现时，我们能多快找到帮助来 resolve issues。Linux 的使用如此广泛，很有可能其他人已经遇到过某个 issue，在某个 version 中将它 fixed，或者 documented 一个 workaround。
> 
> Solaris/SmartOS/illumos 还在哪些方面更好？1. 对 features 和人员的 marketing 更多。Linux develops 出色的 technologies，也有一些 highly skilled kernel engineers，但我没见过什么认真 market 这些的努力。Linux 为什么需要这么做呢？还有 2. Enterprise support。这里说的是那些不以 technology 为重点的大型 enterprise companies（例如一家早餐麦片 company），它们想把这些 decisions outsource 给 Oracle 和 IBM 这样的 companies。Oracle 仍然提供 Solaris enterprise support，我认为与 Linux offerings 相比，它非常有 competitive 优势。~

#### [为什么 RethinkDB 没有更 sucessful](https://news.ycombinator.com/item?id=12902689)？

> 我认为，RethinkDB 栽在了一个你没有列出的 step 上：“Understand 这个 problem 的 context”；理想情况下，你应该先做这件事，再弄清它对多少人来说是个 problem。他们最初的想法是一个用于 SSDs 的 MySQL storage engine——当时的 environmental change 是 SSD prices 正在迅速下降，SSDs 的 performance characteristics 与 disk 截然不同，因此他们觉得有机会赶上下一波浪潮。唯一的 problem 是，SSDs 最大的 corporate buyers 是拥有大量 proprietary software 的巨型 tech companies（例如 Google、Amazon），所以一个 generic MySQL storage engine 无论如何都不会对它们有用。
> 
> 不幸的是，等他们发现这一点时，已经 taken funding、built 一个 team，并且 written 了大量 code；一旦有了这样的 ecosystem，能够 pivot 的余地就很有限了。

#### [关于 programmers 对 X 所相信的 falsehoods](https://news.ycombinator.com/item?id=13260082)

> 不幸的是，这遵循了那个名为“programmers 对 X 所相信的 Falsehood”的 genre 的 conventions：...
> 
> 说实话，我认为这种 genre 糟糕透顶，而且 counterproductive，尽管作者的本意是好的。它不给 examples，不给 explanations，也不给 proper implementations 的 guidelines——只有一份居高临下的 gotchas 清单，炫耀作者高人一等的 intellect 和 perception。

#### [如果一家 company 因为你尝试 negotiate 就 rescinds 一个 offer，这意味着什么](https://news.ycombinator.com/item?id=13189972)？

> 这种事有时会发生。通常是因为以下两种 situations 之一：
> 
> 1) 那家 company 本来就在要不要你这件事上犹豫不决，而 negotiating 让你从“也许有那么一点想一起工作”的那一堆，变成了“不想一起工作”的那一堆。
> 
> 2) 那家 company 在寻找不会 question authority、也不会维护自身 interests 的人。
> 
> 这两种情况都是 red flags。这其实不是 ethics 的问题——它们完全有权出于任何理由 withdraw 一个 offer——而是“你真的会想在那里工作吗？”的问题。无论对 corporations 还是 individuals，如果身边只有真正重视自己的人，生活通常都会顺遂一些。

> 我觉得，HN 上每次关于“rates——逗号——提高它们”的 discussion 都是这样：居心不良地试图说服网站上的读者，让他们相信 high rates 其实不可能实现，因为如果可能，那个告诉你可以实现的人早就富得超乎任何贪婪者的想象了。再说一次：Patrick 只是把我和 Matasano 的朋友们给他的 advice，整理成了一个更 refined、更 savvy 的版本，而我们的 outcomes 是一家相当大的 public company 的 record 的一部分。
> 
> 顺便说一句，这就是我永远不会写这种年终 wrap-up post 的原因（也是我除非万不得已，否则永远不会 open source code 的原因）。这也是我为 Starfighter 的 wrap-up post 努力理清的一大部分问题。我们创办 Starfighter 时，每个人都说：“你在 HN 上有这么多 credibility，接下来一定会特别开心。”但几乎每次 Starfighter 真正在 HN 上被提起时，我都只想躲到石头底下。即使这个网站上的人彬彬有礼，它仍然执意要磨掉你的所有喜悦，无论那是来自做成某件事，还是仅仅来自分享你学到的有趣东西。对于那种返祖般的冲动——把一个人分享的愉快或令人印象深刻的有趣经历贬得一文不值——你多少还能理解。Morrissey 有首烂歌唱的就是这个。但看看，当你分享一个显然包含了许多不愉快经历、并且坦诚交代自身局限的有趣故事时，会发生什么：一个巨大的 thread，里面全是蜂拥而来质疑你的动机和人生选择的人。你怎么都赢不了。

#### [论 Quartz 的 journalistic integrity](https://news.ycombinator.com/item?id=13339723)

> 我是第一个接受这位 journalist（Michael Thomas @curious\_founder）interview 的人。他在 Twitter 上联系我，询问有关 digital nomad 和 remote work 生活的问题（因为我 founded 了 Nomad List，而且多年来一直过着这样的生活）。
> 
> 我告诉他，如果能看到更多 honest depictions 就好了，因为大多数 articles 都被过度 idealized，把一切说得无比美好，但实际并不一定如此。这种生活有起有落（其实就跟普通生活一样）。
> 
> 接下来发生的事可能会让你吃惊。他写了一篇针对我的 hit piece，把我在 Skype 上告诉他的整个故事改成了一篇 clickbait article，说 digital nomadism 行不通，甚至连一个已经这样生活了一段时间的主要践行者（公开如此生活的人）都已经定居下来，彻底放弃了。
> 
> 我并没有定居下来。我只是在 Amsterdam 过了个夏天。因为，你知道，那是个好地方！但为了写出一篇带有特定 angle、制造 polarized 对立的 hit piece，他需要这样说。而那篇文章 became viral。结果我不得不每天告诉别人我没有定居下来，还挨了许多骂。你应该能理解，如果你的整个 startup 都围绕着某件事，而一位 journalist 却写了一篇 viral piece，说连你自己都不再相信那件事了，这可不是什么好事。我联系了那位 journalist 和 Quartz，但他们什么也没改。
> 
> 这成了他在 journalistic 事业上的 breakthrough，固然很好，但在这个过程中受伤害的是我。
> 
> 我认为，这样的 journalists 正是我们如今所有问题的症结。他们写的 articles 不可能 balanced，因为他们需要 pageviews。每一次原本有机会写出有意思的东西的尝试，都很快变成了 clickbait。这让我再也不想接受 interview 了。在 Hacker News 或 Reddit 的 comment sections 发言，自己做 PR，似乎是个更好的主意（也可以看看 Elon Musk 是怎么做的，他做的正是这件事，看起来更聪明）。

#### [Click 和 Clack 是怎么总能 solve the problem 的](https://news.ycombinator.com/item?id=13348944)？

> 希望这不会破坏你对节目的好感，但我认识一个人，她的问题曾在节目里出现过。她打电话过去，接通的是 answering machine。有人给她回了电话，对问题进行了 qualified 核实。然后兄弟俩中的一人给她打了电话，和她聊了一会儿。再过了几个星期（中间可能还打过几次电话，我不知道），兄弟俩一起给她打了电话，和她聊了一会儿。最后那通电话中她说的话被 edited 进了 radio show，于是听起来就像是她打电话过去，他们当场就想出了答案。

#### [为什么这么多人不看好 blockchain](https://news.ycombinator.com/item?id=13420777)？

> Blockchain 是世界上最糟糕的 database，它被 created 出来，完全是为了维护那些 venture capital firms 的 reputations；这些 firms 向一项 technology 投入了数亿美元，而这项 technology 的 core defining insight 是：“你可以通过让 Ponzi scam 变得 self-organizing 和 distributed 来 improve on 它；这样能获得多得多的 distribution，reduces 那个 single point of failure，并使它成为 censorship-resistant。”
> 
> 这番话比我平常在 HN 上的措辞更强硬，不过这可是你问的。稍微详细说说：
> 
> Databases 是很棒的东西。我们有不少 databases 确实在各种 institutions 的 production 中 employed。它们 run 着这个世界。有意义的 applications run on top of Postgres、MySQL、Oracle 等等。
> 
> 没有任何有意义的 applications run on top of “blockchain”，因为它是个 marketing term。你不能 install blockchain，就像你不能 install database 一样。（不加定冠词时，Database 听起来也酷多了。）如果你挑选某个 blockchain-style database 的具体 instantiation，那它就是一个糟糕透顶的 database。
> 
> 我能拿 Bitcoin 开刀吗？那就让我拿 Bitcoin 开刀吧。Bitcoin 被 claimed 为一个 global financial network，而且现在就已经 ready for production。Bitcoin 在 worldwide 范围内连 5 transactions per second 都无法 sustain。
> 
> 如果你出于某种原因想 use Bitcoin，那么关心 Bitcoin governance 是合情合理的。Bitcoin 是个 software artifact；由谁对它 makes changes，以及通过什么 process 进行，对 users 来说很重要。（Bitcoin 是个 software artifact，而不是 protocol，尽管 Bitcoin community 会告诉你另一套说法。真正重要的只有一个 C++ codebase。如果不连同 bugs 在内一起 replicating 那个 codebase，基本不可能与 Bitcoin interoperate。）Bitcoin governance 被大约 ~5 个人 captured。这是一个强有力的 claim，需要 extraordinary evidence。
> 
> Ordinary evidence 可能是笼统地向你指出，围绕 raising the block size 存在多么深的敌意；而这样做本可以让 Bitcoin scale 到 worldwide 范围内 10，甚至不，100 transactions per second 的惊人高度。
> 
> Extraordinary evidence 则可能是向你指出，曾有一次，整个 Bitcoin network 根据一个 IRC channel 中 N 个人的 consensus，被 de-facto shut down 了。参见 [https://news.ycombinator.com/item?id=9320989](https://news.ycombinator.com/item?id=9320989) 那是在 2013。长话短说：一次 software update 出了岔子，于是他们让关键的两个人在 Skype 通话中同意，把 global state rolled back 了几个小时。
> 
> 不过，还是回头讨论那个唯一的 technical artifact 吧。Bitcoin 的 cost-to-value ratio 比几乎任何能想到的 technology 都高；迄今为止的 cost 就是 Bitcoin 的 market capitalization。因为 Bitcoin 是通过一种 seigniorage mechanism 进入的，所以现存的每一个 Bitcoin 都是作为“security the integrity of the blockchain”的 compensation 而 minted 出来的（通过做 computationally expensive makework）。
> 
> 这个 cost 很高。今天，Bitcoin network 的 routine maintenance 将使整个 network 花费大约 \$1.5 million。按 maximum committed capacity 计算，每次 write 的 cost 约为 $3。明天还要再花 \$1.5 million，具体取决于 exchange rate。
> 
> （Bitcoin 已成功地将 operating 其 database 的大部分 cost 转移给 speculators，而非那些实际 use Bitcoin 进行 transaction processing 的人。这场抢椅子游戏已经持续了一段时间。）
> 
> Bitcoin 有些 properties，是人们不会与许多 databases 联系在一起的。其中一个是，write acknowledgments 的 average 为 5 minutes。另一个是，它们可能 non-deterministically 地 stop，每次超过一小时，而且在 worldwide 范围内对所有 users simultaneously 发生。这种 behavior 是 by design。

#### [proprietary database market 有多大](https://news.ycombinator.com/item?id=13442042)?

> 1.  database market 并不是 closed。事实上，我们正处于 database boom 之中。自 2009（RethinkDB founded 的那一年）以来，已有超过 100 个 production grade databases 在 market 上 released。它们涵盖 document stores、Key/Value、time series、MPP、relational、in-memory，以及越来越多的 "multi model databases。"
>     
> 2.  自 2009 以来，已有超过 \$600 MILLION dollars（公开宣布的数额）被 invested 于这些 database companies（RethinkDB 占 12.2M，约为 2%）。这还不包括 invested 于那些规模更大、已经站稳脚跟的 databases 的钱。
>     
> 3.  在这段时期内 raised funding 的 companies，几乎全都从以下一个或多个领域 generate revenue：
>     
> 
> a) exclusive hosting（意思是 AWS 等并不 offer 这个 product） b) multi-node/cluster support c) product enhancements c) enterprise support
> 
> 看看 RethinkDB 对上述各条 revenue paths 的实际执行情况：
> 
> a) RethinkDB 从未 offered 过 hosted solution。Compose 在 2014 年 October offered 了 hosted solution。 b) RethinkDB 直到 2015 年 August 的 2.1 release 才 support 真正的 high availability。它以 open source 形式 released，而且据我所知并未 monetized。 c/d) 我听说 RethinkDB 在接近尾声时 offered 了 enterprise version。从 empirically 的角度看，Enterprise Support 对于 venture backed company 而言是个糟糕的 approach。我不知道 RethinkDB 是否曾认真对待过这条路。如果我错了，请纠正我。
> 
> 有一种 model 在近来的 databases 中并不流行，却在 traditional databases 中很流行，那就是 standard licensing model（例如 Oracle、Microsoft SQL Server）。即使这些也随着 A 的出现而越来越少见，但绝不要低估 licensing market。
> 
> 再说一次，这完全是 conjecture，但我认为 RethinkDB failed 有几个原因：
> 
> 1) 没有足够早地 pursuing 上述 revenue models 中的某一种。这会严重影响 feature enhancements 的顺序（例如，2015 年 released 的 HA 本可以更早 released，并收取 premium，或者用来帮助促成 hosted solution）。
> 
> 2) enhancements 的 priority 是 incorrect 的：
> 
> 2a) general database performance 从未达到所需水平。直到 2015 年已经过去相当一段时间，RethinkDB 的 write 和 read performance 仍然存在困难。与同期 released 的许多侧重 write 或 read 的 databases 相比，它在这一领域没有明确的 value add。
> 
> 2b) 缺少（proper）High Availability 的时间太长。
> 
> 2c) ReQL 并非 necessary——大多数 developers 在与 SQL interacting 时 use ORMs。当你涉及 analytical queries 时，我们实际上似乎会花很大力气来 provide SQL：看看有多少 projects 或 companies 专门致力于将 SQL 带到不 support 它的 databases 和 filesystems 上（Hive、Pig、Slam Data 等）。
> 
> 2d) push notifications。这尚未被 demonstrated 为明确的 market need。有少数 companies 正围绕它推广 development stacks，但没有 database company 在做同样的事。
> 
> 2e) 缺乏 focus。RethinkDB 到底擅长什么？它一开始 push ReQL 和 joins，却直到 2015 才有 HA，到了 2015 年仍难以应对 high write or read loads。随后它又开始 focus 于 real time notifications。再说一次，确实没有多少 databases 在 focusing 于这些领域。
> 
> 我最后的想法是，RethinkDB 没有 raise 足够的 capital。这也许是前面几点造成的，但没有 capital，上述问题就无法 corrected。实际上，在这段时期、这个领域里，RethinkDB raised 的钱比基本上任何其他 venture backed company 都少得多。
> 
> 再说一次，我从未 run 过 database company，所以我的想法只是一个局外人的看法。不过，我是一家 provides database integration products 的 company 的 founder，因此我像鹰一样紧盯着这个 industry。我就是不同意 database market 已经被 "captured" 了的说法。
> 
> 我预计，未来 databases 将出现更大的 growth。我很乐意分享自己的想法，谈谈哪些 types 的 databases 正在奏效，以及 market 在哪些地方需要 solutions。此外，对于过去自己 captured 的 data，companies 正越来越依赖 third part cloud services。从 payment processes、order fulfillment 到 traffic analytics 等等，现在都在由别人 handled。

#### [一位 Google Maps employee 对 Google Maps pricing change 的看法](https://news.ycombinator.com/item?id=32403665)

> 在 API 自焚的那段时间，我是一名从事 Google maps 工作的 googler。
> 
> 内部对 price changes 有很强烈的抱怨。显然，大家都不敢相信正在筹划的事情，还有无数 spreadsheets、reports 和 SQL queries 表明，这会怎样把许多 customers 坑惨，而我们肯定会把他们拱手让给 competitor。
> 
> Management 根本他妈的不在乎。
> 
> 除了某种关于 "charging for value" 的含糊说辞，我不知道背后的 rationale 是什么。许多 API 的 users 显然基本都在 free limits 以下，或者在 API usage 上 spending 不到 100 USD，所以我多少能理解这种思路，但我仍然觉得他们做得太过火了。
> 
> 我不知道这个 plan 的 architects 后来怎么样了。我猜是 promo 了。
> 
> Edit：我应该补充一下，这不是一时冲动，也不是某个 exec 有一天醒来，突然想起梦里的一个点子。这是一次有计划的 change，花了好几个月来 plan 和 prepare，期间有无休无止的准备、reporting 等等。

#### [对一种 PL-centric 的、关于 Protobufs 有何问题的看法的回应](https://news.ycombinator.com/item?id=21873418)

> 大家好。我没有 invent Protocol Buffers，但我确实 write 了 version 2，并负责将它 open sourcing。我相信，footnote 中提到的、题为 "required considered harmful" 的那篇“manifesto”的 author 就是我。请注意，自从我在 2013 年初离开 Google 后，我基本上就没有碰过 Protobufs，不过此后我 created 了 Cap'n Proto，我想这位仁兄也会以类似的方式批评它。
> 
> 这篇 article 看起来出自一位 programming language design theorist，可惜他并不理解（或者，也许并不重视）practical software engineering。思考 Type theory 很有趣，但从 type theory 的角度来看是 simple 和 elegant，并不一定就能在 real systems 中带来 real value。尽管 Protobuf 的确有大量瑕疵，但它无疑已经 empirically proven 了自己在 real systems 中的 real value。
> 
> 这篇 article 的 author 似乎没有理解的主要一点——而且，确实也是许多 PL theorists 似乎忽略的一点——是：real-world software engineering 的主要 challenge 不是 writing code，而是在 code 已经 written 和 deployed 之后 changing code。一般来说，在 changing code 这件事上，type systems 既可能是 helpful，也可能是 harmful——对于 detecting 由 change 引入的 problems，type systems 是 invaluable 的；但如果一个 overly-rigid type system 使常见的 changes 难以进行，它就可能成为阻碍。
> 
> 对于 protocols 尤其如此，因为在 distributed system 中，你不能 simultaneously update 一个 protocol 的 both sides。我发现，type theorists 往往推崇 "version negotiation" schemes，让双方 agree on 一个 rigid protocol 来遵循，但这在实践中极其痛苦：你最终不得不 maintain parallel code paths，导致 code 既 ugly 又 hard-to-test。不可避免地，为了 avoid protocol changes，developers 被逼着采用 hacks，让情况变得更糟。
> 
> 我没有时间逐一回应 author 的所有观点，所以就选几个我认为能代表这种误解的观点。
> 
> > 将一个 message 中的所有 fields 都设为 required。这会使 messages 成为 product types。
> > 
> > 将 oneof fields 改为 Promote 成 standalone data types。这些就是 coproduct types。
> 
> 这似乎没有抓住 optional fields 的要点。Optional fields 主要关乎的不是 nullability，而是 compatibility。Protobuf 最重要的单一 feature，就是能够随着时间推移 add 新的 fields，同时 maintaining compatibility。事实已经证明——是在真实实践中，而不是在 theory 中——这是允许 protocol evolution 的一种极其 powerful 的方式。它使 developers 能以 minimal work 来 build 新的 features。
> 
> Real-world practice 也表明，相当多时候，最初看起来是 "required" 的 fields，随着时间推移却发现是 optional 的，这便是 "required considered harmful" manifesto 的由来。在实践中，你会希望将所有 fields 都 declare 为 optional，以便为 change 留出 maximum flexibility。
> 
> author 在后文对这一点不以为然：
> 
> > protobuffers 的特点就是 permissive。它们在 receiving 来自过去或未来的 messages 时能够不搞砸，是因为它们对你的 data 会是什么样子完全不作任何 promises。一切都是 optional！但如果你无论如何都需要它，protobuffers 也会欣然拼凑出某个能 typechecks 的东西交给你，不管它是否 meaningful。
> 
> 在 real world practice 中，Protocol Buffers 的 permissiveness 已经证明，是允许 protocols 随时间 change 的一种 powerful 方式。
> 
> 也许存在某个令人惊叹的 type system idea，会比这更好，但我不知道那是什么。当然，我通常看到的 proposals 似乎都是在倒退。我很乐意被证明是错的，但依据不该是感知到的 elegance 和 simplicity，而应该是 real-world use。
> 
> > oneof fields 不能是 repeated。
> 
> （背景：一个 "oneof" 本质上是一个 tagged union——在 type theorists 看来就是一个 "sum type"。一个 "repeated field" 是一个 array。）
> 
> 有两点：
> 
> 1.  之所以如此，是因为 "oneof" pattern 出现的时间远早于 "oneof" language construct。一个 "oneof" 实际上是一组 "optional" fields 的 syntax sugar，其中预期 exactly one 会被 filled in。在我把 "oneof" 加入 language 之前，许多 protocols 就已经 used 这种 pattern，而我希望这些 protocols 能够 upgrade 到新的 construct，而不 breaking compatibility。
> 
> 你可能会说，这是一个 system 随时间 evolving、而非被 designed 出来的 side-effect，你说得没错。然而，并不存在一种 successful system，是事先就被 designed 得 perfectly 的。所有 successful systems 都是通过 evolving 而走向 successful 的，因此，在任何运作良好的东西中，你总会看到这样的瑕疵。你应该希望一个 system 在 creating 新 features 时考虑它的现有 users，因为一旦你 adopt 它，你也就成了一个现有 user。
> 
> 1.  你实际上并不希望一个 oneof field 是 repeated！
> 
> 问题在这里：假设你的 repeated "oneof" 正在 representing 一个由 values 构成的 array，其中每个 value 都可以是 10 种不同 types 之一。举个具体例子，假设你正在 writing 一个 parser，而它们 represent 的是 tokens（number、identifier、string、operator 等）。
> 
> 现在，在后来某个时候，你意识到自己想给每个 element 都 attach 一些额外的 data。在我们的例子里，可能是你现在想 record 这个 token 出现时的原始 source location（line 和 column number）。
> 
> 你要如何在不 breaking compatibility 的情况下进行这个 change？现在你会希望，当初已将自己的 array defined 为一个由 messages 构成的 array，每个 message 都 containing 一个 oneof，这样你就能向那个 message add 一个新的 field。但因为你没有这样做，你大概只能 creating 一个 parallel array 来 store 你的新 field。这太糟糕了。
> 
> 在你可能想要一个 repeated oneof 的每一种情况下，你其实总会希望将它 wrap 在一个 message（product type）中，然后 repeat 那个 message。这恰恰是现有 design 允许你做的事。
> 
> author 对其他几个 features 的抱怨，背后也有类似的故事。
> 
> > 这里一种可能的论点是，protobuffers 会保留一个 message 中它们不理解的任何 information。原则上，这意味着，将一个 message route 经过一个不理解其这一 version 的 schema 的 intermediary，是 nondestructive 的。这当然是件好事，不是吗？
> > 
> > 诚然，在纸面上，这是一个很酷的 feature。但我从未见过一个 application 会真正 preserve 那个 property。
> 
> 好吧，我在三家不同的公司参与过许多 systems 的工作，而对这些 systems 来说，这个 feature 都是 essential 的。

关于最后这一点，有些 comments 指出：“我想知道 author 是否 uses Chrome，它的 Sync feature 非常依赖这一点”，“我在 Chrome Sync 工作时，我们花了一些时间，确保 unknown fields 被 preserved properly。很高兴有人注意到了，干杯！”，“是的，大多数大型 Google services——包括 Search——都非常依赖 unknown field retention。早在任何人说出 "microservice" 这个词的十年前，Google 就已经在用 microservices 来 building large services 了。当一个 service 被 updated，以 emit 一个新的 field，而另一个 service 被 updated，以 consume 它时，重要的是，这个 feature 随后就能 work，而无须 updating 所有 middlemen。”等等。

#### [为什么人们被 Flock cameras tagged 后，仍不断被 incorrectly pulled over？](https://news.ycombinator.com/item?id=49262735)

> 这正是我们拆除附近 Chicagoland 的 Oak Park 的 cameras 的原因。
> 
> 人们在网上谈论这件事时，仿佛这是个 Flock technology issue，但它只在边缘意义上如此。核心 problem 是，各州 set up 的 hotlist systems 从来就不是为 real-time enforcement 而设的；其中存在大量 imprecision，这在 human-scale enforcement 中往往无关紧要，但当 enforcement 是 automated 时，就至关重要。
> 
> 这个 distinction 很重要，因为 Flock 对此基本上做不了多少。关于哪些 cars 应该被 curbed 的 source of truth 不属于 Flock，也不可能属于 Flock；它是属于州、并由州负责的 core law enforcement data。像 Flock 这样的 companies 大概可以拼凑出 Rube Goldberg devices 来 double-check 和 cross-check hotlist data，但它们的 goals 存在 tension：它们只有几分钟的 window 来 detect 和 interdict 一辆 car。我们的 police department 承诺对这些 hits 进行 voice confirmations，而大家都知道那行不通。
> 
> 在我们的具体 case 中，我们 curbed 的 innocent vehicles 比 stolen ones 还多（不过并没有用枪指着人）。在每个 bogus case 中，Illinois LEADS 都在一辆 car 已被 "recovered" 数周后，仍将它 recorded 为 "stolen"；"recovered" 用了 scare-quotes，是因为这些 cars 中有很多（大多数？）从一开始就没有被 stolen，而是被某个亲戚未经告知就开走了。这又补充了为什么这些 data sources 不适合 real-time enforcement 的 context！
> 
> 不幸的是，这个国家每一次 law enforcement ALPR deployment 都是针对所有 curb-able offenses 的 dragnet，从 stolen cars 到 failure-to-appear warrants 都包括在内（后者占我们 system 下 arrests 的最大部分，使我们的 police force 变成了替邻近 suburbs 工作的 municipal debt collectors）。mitigating 这个 problem 的 starting point，应当是大幅 reduce 你会 alert 的 offenses 的 set --- 而这很棘手，因为你的本能是将它们 reduce 到最 serious offenses，但你真正需要的是最不可能 result in false positives 的 offenses 的 set。在彻底放弃这项尝试之前，我们最终选定了 "stolen license plate"（不存在 innocent explanation）。

### ???

HN 是怎么拥有如今这样的 commenter base 的？如果你阅读 HN，那么在任意一周，好的、有实质内容的 comments 至少和 posts 一样多。这与我能找到的其他所有 modern public news aggregator 都不同，而我确实不知道，究竟是哪些因素让 HN 如此成功。

过去这几年（大概吧？），moderation regime 一直非常积极地尝试让 front page 上的 stories 有良好的搭配，并压制那些无端刻薄的 comments。但也曾有那么几年，moderation 可以说是稀少、随意而又反复无常；虽然现在“坏” comments 更少了，但好的 moderation 似乎并没有真正 generates 更多“好” comments。

ranking scheme 似乎会 penalize 那些有大量 comments 的 posts，其依据是 flamebait topics 会吸引大量 comments。这有时会过早地 buries 那些有良好 discussion 的 stories，但更多时候，它 buries 的是那些引发无意义 flamewars 的 stories。如果你只阅读 HN，就很难看出这种 effect，但如果你看看那些将 comments 用作 ranking 中的 positive factor 的 forums，差别就很显著了 -- 那些 boost 拥有大量 comments 的 topics 的其他 forums（大概是认为热烈的 discussion 应当被 highlighted），往往会让毫无内容的 flame wars 长时间 pinned 在顶部。

HN 还有一件与大多数 forums 不同的事，就是 user flags 被 weighted 得非常重。在 reddit 上，一个 downvote 只能 cancels out 一个 upvote，这意味着像“platform X 就是毒瘤”“Y 正在干某件可怕的事”这样吸引大量 upvotes 的 flamebait topics，经常会在 r/programming 顶部 pinned 整整一天，因为不想看到这些东西的人数，被那些给耸人听闻的 stories upvote 的人数淹没了。如果你阅读 r/programming 上某篇“X 就是毒瘤”的 posts 下的 comments，top comment 几乎必然会说，那篇 post 没有内容，post 的作者是个从来不 posts 任何有内容的东西的 troll，而且如果 r/programming 顶部少一些这个作者的 flamebait，我们会过得更好。但会给 outrage porn upvote 的人比会给它 downvote 的人更多，所以这类东西 dominates 那些使用 raw votes 进行 ranking 的 aggregators。让 flamebait 迅速从 front page 消失很重要，但这似乎不足以解释，为什么 HN 上 well-informed comments 会比其他 traffic 大致相近的 forums 多那么多。

也许答案是，人们来到 HN 的原因与人们来到 Silicon Valley 的原因相同 -- 尽管存在种种缺点，那里仍 relatively 集中了大量来自各种 CS-related disciplines 的 experts。如果真是这样，而且这是 path dependence 与 network effects 共同作用的结果，那就相当令人沮丧，因为这无法 replicable。

_如果你喜欢这份精选 comments 清单，你大概也会喜欢[这份书单](https://danluu.com/programming-books/)和[这份 blogs 清单](https://danluu.com/programming-blogs/)。_

这是一次 experiment 的一部分，我快速写下想法，不做 proofing 或 editing。如果这篇文章不如平常的 post 清楚，还请见谅。这大概会是暂时最后一篇这样的 post，因为每当我有能快速写出来的东西，就迅速写成一篇 post，这让我积压了越来越多 post ideas，而这些想法需要重新阅读某个领域的 literature，或者 running experiments。

附言：[请推荐其他好的 comments](https://twitter.com/danluu)！由于 HN comments 本身的特点，它们远不如 stories 那么 discoverable，所以还有很多很棒的 coments 我没有看过。

* * *

1.  如果你就是那些人中的一位，你大概已经想过这件事，但也许可以考虑稍微多写一点 blog，少在 HN 上 commenting？因为写这篇 post，我翻看了自己以前的 HN comments，注意到我[三年前写过这条 comment](https://news.ycombinator.com/item?id=6315483)，它其实是[我最近写的这篇 post 后半部分](https://danluu.com/bimodal-compensation/#appendix-b-wtf)的另一种说法。比较两者，我觉得那条 HN comment 写得明显更好。但和大多数 HN comments 一样，它在 story 还新鲜时获得了一些 traffic，如今却已被 buried，而且 AFAICT，那条 comment 实际上没有带来什么结果。那篇 blog post 尽管“更差”，却让一些人私下联系了我，因此我与他们就那个以及其他 topics 进行了一些很好的 discussions。此外，偶尔也有人因为我以前写的 posts 联系我；因为多年前写过那些 posts，我的 inbox 至今仍不断收到有趣的东西。把你的 comment 写成 blog post，几乎肯定会给你带来更多 value；而如果它被 posted 到 HN，它给 HN 带来的 value 大概也不会更少。

    Steve Yegge 有[一份很不错的清单，列出了你为什么应该写 blog](https://sites.google.com/site/steveyegge2/you-should-write-blogs)，我就不在这里复述了。而且，如果你正在 HN 上写有实质内容的 comments，那么写 blog 所需做的事，你基本上已经都做了，只不过你把 text 放进了 HN 的一个小框里，而不是 static site generator 或某个 hosted blogging service。顺便说一句，我说这些不只是为了你好：我写下这番呼吁的自私原因是，我真的很想读 Nathan Kurz 关于 low-level optimizations 的 blog，以及 Jonathan Tang 关于在 startups 与 big companies 工作是什么体验的 blog，等等。

    [\[返回\]](https://danluu.com/hn-comments/#fnref:B)

---

## 原文

[HN](https://twitter.com/danluu/status/1433297087362486272) [comments](https://twitter.com/altluu/status/1449285906360266754) [are](https://twitter.com/altluu/status/1452707802921652224) [terrible](https://twitter.com/danluu/status/1584260625920032768). [On](https://twitter.com/altluu/status/1586623057019699200) [any](https://twitter.com/danluu/status/1346392037365436418) [topic](https://twitter.com/danluu/status/1280651255275110400) [I’m](https://twitter.com/danluu/status/1498343295545581568) [informed](https://twitter.com/danluu/status/1512835522002972680) [about](https://twitter.com/danluu/status/1298477505272147968), [the](https://twitter.com/danluu/status/1277222715456282625) [vast](https://twitter.com/danluu/status/872676217350172673) [majority](https://twitter.com/danluu/status/1484268111687663620) [of](https://twitter.com/danluu/status/1449113998293491716) [comments](https://twitter.com/danluu/status/1344219344985677824) [are](https://twitter.com/danluu/status/1135308282334023680) [pretty](https://twitter.com/altluu/status/1572989465504915458) [clearly](https://twitter.com/danluu/status/1271392053314781184) [wrong](https://twitter.com/danluu/status/1311217788720001024). [Most](https://twitter.com/danluu/status/1449113998293491716) of the time, there are zero comments from people who know anything about the topic and the top comment is reasonable sounding but totally incorrect. Additionally, many comments are gratuitously mean. You'll often hear mean comments backed up with something like "this is better than the other possibility, where everyone just pats each other on the back with comments like 'this is great'", as if being an asshole is some sort of talisman against empty platitudes. I've seen people push back against that; when pressed, people often say that it’s either impossible or inefficient to teach someone without being mean, as if telling someone that they're stupid somehow helps them learn. It's as if people learned how to explain things by watching Simon Cowell and can't comprehend the concept of an explanation that isn't littered with personal insults. Paul Graham has said, "[Oh, you should never read Hacker News comments about anything you write](https://news.ycombinator.com/item?id=5937839)”. Most of the negative things you hear about HN comments are true.

And yet, I haven’t found a public internet forum with better technical commentary. On topics I'm familiar with, while it's rare that a thread will have even a single comment that's well-informed, when those comments appear, they usually float to the top. On other forums, well-informed comments are either non-existent or get buried by reasonable sounding but totally wrong comments when they appear, and they appear even more rarely than on HN.

By volume, there are probably more interesting technical “posts” in comments than in links. Well, that depends on what you find interesting, but that’s true for my interests. If I see a low-level optimization comment from nkurz, a comment on business from patio11, a comment on how companies operate by nostrademons, I almost certainly know that I’m going to read an interesting comment. There are maybe 20 to 30 people I can think of who don’t blog much, but write great comments on HN and I doubt I even know of half the people who are writing great comments on HN[1](https://danluu.com/hn-comments/#fn:B).

I compiled a very abbreviated list of comments I like because comments seem to get lost. If you write a blog post, people will refer it years later, but comments mostly disappear. I think that’s sad -- there’s a lot of great material on HN (and yes, even more not-so-great material).

#### [What’s the deal with MS Word’s file format](https://news.ycombinator.com/item?id=12472505)?

> Basically, the Word file format is a binary dump of memory. I kid you not. They just took whatever was in memory and wrote it out to disk. We can try to reason why (maybe it was faster, maybe it made the code smaller), but I think the overriding reason is that the original developers didn't know any better.
> 
> Later as they tried to add features they had to try to make it backward compatible. This is where a lot of the complexity lies. There are lots of crazy workarounds for things that would be simple if you allowed yourself to redesign the file format. It's pretty clear that this was mandated by management, because no software developer would put themselves through that hell for no reason.
> 
> Later they added a fast-save feature (I forget what it is actually called). This appends changes to the file without changing the original file. The way they implemented this was really ingenious, but complicates the file structure a lot.
> 
> One thing I feel I must point out (I remember posting a huge thing on slashdot when this article was originally posted) is that 2 way file conversion is next to impossible for word processors. That's because the file formats do not contain enough information to format the document. The most obvious place to see this is pagination. The file format does not say where to paginate a text flow (unless it is explicitly entered by the user). It relies of the formatter to do it. Each word processor formats text completely differently. Word, for example famously paginates footnotes incorrectly. They can't change it, though, because it will break backwards compatibility. This is one of the only reasons that Word Perfect survives today -- it is the only word processor that paginates legal documents the way the US Department of Justice requires.
> 
> Just considering the pagination issue, you can see what the problem is. When reading a Word document, you have to paginate it like Word -- only the file format doesn't tell you what that is. Then if someone modifies the document and you need to resave it, you need to somehow mark that it should be paginated like Word (even though it might now have features that are not in Word). If it was only pagination, you might be able to do it, but practically everything is like that.
> 
> I recommend reading (a bit of) the XML Word file format for those who are interested. You will see large numbers of flags for things like "Format like Word 95". The format doesn't say what that is -- because it's pretty obvious that the authors of the file format don't know. It's lost in a hopeless mess of legacy code and nobody can figure out what it does now.

#### [Fun with NULL](https://news.ycombinator.com/item?id=12007286)

> Here's another example of this fine feature:

```
  #include <stdio.h>
  #include <string.h>
  #include <stdlib.h>
  #define LENGTH 128

  int main(int argc, char **argv) {
      char *string = NULL;
      int length = 0;
      if (argc > 1) {
          string = argv[1];
          length = strlen(string);
          if (length >= LENGTH) exit(1);
      }

      char buffer[LENGTH];
      memcpy(buffer, string, length);
      buffer[length] = 0;

      if (string == NULL) {
          printf("String is null, so cancel the launch.\n");
      } else {
          printf("String is not null, so launch the missiles!\n");
      }

      printf("string: %s\n", string);  // undefined for null but works in practice

      #if SEGFAULT_ON_NULL
      printf("%s\n", string);          // segfaults on null when bare "%s\n"
      #endif

      return 0;
  }

  nate@skylake:~/src$ clang-3.8 -Wall -O3 null_check.c -o null_check
  nate@skylake:~/src$ null_check
  String is null, so cancel the launch.
  string: (null)

  nate@skylake:~/src$ icc-17 -Wall -O3 null_check.c -o null_check
  nate@skylake:~/src$ null_check
  String is null, so cancel the launch.
  string: (null)

  nate@skylake:~/src$ gcc-5 -Wall -O3 null_check.c -o null_check
  nate@skylake:~/src$ null_check
  String is not null, so launch the missiles!
  string: (null)
```

> It appear that Intel's ICC and Clang still haven't caught up with GCC's optimizations. Ouch if you were depending on that optimization to get the performance you need! But before picking on GCC too much, consider that all three of those compilers segfault on printf("string: "); printf("%s\\n", string) when string is NULL, despite having no problem with printf("string: %s\\n", string) as a single statement. Can you see why using two separate statements would cause a segfault? If not, see here for a hint: [https://gcc.gnu.org/bugzilla/show\_bug.cgi?id=25609](https://gcc.gnu.org/bugzilla/show_bug.cgi?id=25609)

#### [How do you make sure the autopilot backup is paying attention](https://news.ycombinator.com/item?id=11017034)?

> Good engineering eliminates users being able to do the wrong thing as much as possible. . . . You don't design a feature that invites misuse and then use instructions to try to prevent that misuse.
> 
> There was a derailment in Australia called the Waterfall derailment \[1\]. It occurred because the driver had a heart attack and was responsible for 7 deaths (a miracle it was so low, honestly). The root cause was the failure of the dead-man's switch.
> 
> In the case of Waterfall, the driver had 2 dead-man switches he could use - 1) the throttle handle had to be held against a spring at a small rotation, or 2) a bar on the floor could be depressed. You had to do 1 of these things, the idea being that you prevent wrist or foot cramping by allowing the driver to alternate between the two. Failure to do either triggers an emergency brake.
> 
> It turns out that this driver was fat enough that when he had a heart attack, his leg was able to depress the pedal enough to hold the emergency system off. Thus, the dead-man's system never triggered with a whole lot of dead man in the driver's seat.
> 
> I can't quite remember the specifics of the system at Waterfall, but one method to combat this is to require the pedal to be held halfway between released and fully depressed. The idea being that a dead leg would fully depress the pedal so that would trigger a brake, and a fully released pedal would also trigger a brake. I don't know if they had that system but certainly that's one approach used in rail.
> 
> Either way, the problem is equally possible in cars. If you lose consciousness and your foot goes limp, a heavy enough leg will be able to hold the pedal down a bit depending on where it's positioned relative to the pedal and the leverage it has on the floor.
> 
> The other major system I'm familiar with for ensuring drivers are alive at the helm is called 'vigilance'. The way it works is that periodically, a light starts flashing on the dash and the driver has to acknowledge that. If they do not, a buzzer alarm starts sounding. If they still don't acknowledge it, the train brakes apply and the driver is assumed incapacitated. Let me tell you some stories of my involvement in it.
> 
> When we first started, we had a simple vigi system. Every 30 seconds or so (for example), the driver would press a button. Ok cool. Except that then drivers became so hard-wired to pressing the button every 30 seconds that we were having instances of drivers falling asleep/dozing off and still pressing the button right on every 30 seconds because it was so ingrained into them that it was literally a subconscious action.
> 
> So we introduced random-timing vigilance, where the time varies 30-60 seconds (for example) and you could only acknowledge it within a small period of time once the light started flashing. Again, drivers started falling asleep/semi asleep and would hit it as soon as the alarm buzzed, each and every time.
> 
> So we introduced random-timing, task-linked vigilance and that finally broke the back of the problem. Now, the driver has to press a button, or turn a knob, or do a number of different activities and they must do that randomly-chosen activity, at a randomly-chosen time, for them to acknowledge their consciousness. It was only at that point that we finally nailed out driver alertness.

[See also](https://news.ycombinator.com/item?id=12013713).

#### [Prestige](https://news.ycombinator.com/item?id=11833832)

> Curious why he would need to move to a more prestigious position? Most people realize by their 30s that prestige is a sucker's game; it's a way of inducing people to do things that aren't much fun and they wouldn't really want to do on their own, by lauding them with accolades from people they don't really care about.

#### [Why is FedEx based in Mephis](https://news.ycombinator.com/item?id=9282104)?

> . . . we noticed that we also needed:  
> (1) A suitable, existing airport at the hub location.  
> (2) Good weather at the hub location, e.g., relatively little snow, fog, or rain.  
> (3) Access to good ramp space, that is, where to park and service the airplanes and sort the packages.  
> (4) Good labor supply, e.g., for the sort center.  
> (5) Relatively low cost of living to keep down prices.  
> (6) Friendly regulatory environment.  
> (7) Candidate airport not too busy, e.g., don't want arriving planes to have to circle a long time before being able to land.  
> (8) Airport with relatively little in cross winds and with more than one runway to pick from in case of winds.  
> (9) Runway altitude not too high, e.g., not high enough to restrict maximum total gross take off weight, e.g., rule out Denver.  
> (10) No tall obstacles, e.g., mountains, near the ends of the runways.  
> (11) Good supplies of jet fuel.  
> (12) Good access to roads for 18 wheel trucks for exchange of packages between trucks and planes, e.g., so that some parts could be trucked to the hub and stored there and shipped directly via the planes to customers that place orders, say, as late as 11 PM for delivery before 10 AM.  
> So, there were about three candidate locations, Memphis and, as I recall, Cincinnati and Kansas City.  
> The Memphis airport had some old WWII hangers next to the runway that FedEx could use for the sort center, aircraft maintenance, and HQ office space. Deal done -- it was Memphis.  

#### [Why etherpad joined Wave, and why it didn’t work out as expected](https://news.ycombinator.com/item?id=2320172)

> The decision to sell to Google was one of the toughest decisions I and my cofounders ever had to wrestle with in our lives. We were excited by the Wave vision though we saw the flaws in the product. The Wave team told us about how they wanted our help making wave simpler and more like etherpad, and we thought we could help with that, though in the end we were unsuccessful at making wave simpler. We were scared of Google as a competitor: they had more engineers and more money behind this project, yet they were running it much more like an independent startup than a normal big-company department. The Wave office was in Australia and had almost total autonomy. And finally, after 1.5 years of being on the brink of failure with AppJet, it was tempting to be able to declare our endeavor a success and provide a decent return to all our investors who had risked their money on us.
> 
> In the end, our decision to join Wave did not work out as we had hoped. The biggest lessons learned were that having more engineers and money behind a project can actually be more harmful than helpful, so we were wrong to be scared of Wave as a competitor for this reason. It seems obvious in hindsight, but at the time it wasn't. Second, I totally underestimated how hard it would be to iterate on the Wave codebase. I was used to rewriting major portions of software in a single all-nighter. Because of the software development process Wave was using, it was practically impossible to iterate on the product. I should have done more diligence on their specific software engineering processes, but instead I assumed because they seemed to be operating like a startup, that they would be able to iterate like a startup. A lot of the product problems were known to the whole Wave team, but we were crippled by a large complex codebase built on poor technical choices and a cumbersome engineering process that prevented fast iteration.

#### [The accuracy of tech news](https://news.ycombinator.com/item?id=12345365)

> When I've had inside information about a story that later breaks in the tech press, I'm always shocked at how differently it's perceived by readers of the article vs. how I experienced it. Among startups & major feature launches I've been party to, I've seen: executives that flat-out say that they're not working on a product category when there's been a whole department devoted to it for a year; startups that were founded 1.5 years before the dates listed in Crunchbase/Wikipedia; reporters that count the number of people they meet in a visit and report that as a the "team size", because the company refuses to release that info; funding rounds that never make it to the press; acquisitions that are reported as "for an undisclosed sum" but actually are less than the founders would've made if they'd taken a salaried job at the company; project start dates that are actually when the project was staffed up to its current size and ignore the year or so that a small team spent working on the problem (or the 3-4 years that other small teams spent working on the problem); and algorithms or other technologies that are widely reported as being the core of the company's success, but actually aren't even used by the company.

#### [Self-destructing speakers from Dell](https://news.ycombinator.com/item?id=7205875)

> As the main developer of VLC, we know about this story since a long time, and this is just Dell putting crap components on their machine and blaming others. Any discussion was impossible with them. So let me explain a bit...
> 
> In this case, VLC just uses the Windows APIs (DirectSound), and sends signed integers of 16bits (s16) to the Windows Kernel.
> 
> VLC allows amplification of the INPUT above the sound that was decoded. This is just like replay gain, broken codecs, badly recorded files or post-amplification and can lead to saturation.
> 
> But this is exactly the same if you put your mp3 file through Audacity and increase it and play with WMP, or if you put a DirectShow filter that amplifies the volume after your codec output. For example, for a long time, VLC ac3 and mp3 codecs were too low (-6dB) compared to the reference output.
> 
> At worse, this will reduce the dynamics and saturate a lot, but this is not going to break your hardware.
> 
> VLC does not (and cannot) modify the OUTPUT volume to destroy the speakers. VLC is a Software using the OFFICIAL platforms APIs.
> 
> The issue here is that Dell sound cards output power (that can be approached by a factor of the quadratic of the amplitude) that Dell speakers cannot handle. Simply said, the sound card outputs at max 10W, and the speakers only can take 6W in, and neither their BIOS or drivers block this.
> 
> And as VLC is present on a lot of machines, it's simple to blame VLC. "Correlation does not mean causation" is something that seems too complex for cheap Dell support…

#### [Learning on the job, startups vs. big companies](https://news.ycombinator.com/item?id=8278533)

> Working for someone else's startup, I learned how to quickly cobble solutions together. I learned about uncertainty and picking a direction regardless of whether you're sure it'll work. I learned that most startups fail, and that when they fail, the people who end up doing well are the ones who were looking out for their own interests all along. I learned a lot of basic technical skills, how to write code quickly and learn new APIs quickly and deploy software to multiple machines. I learned how quickly problems of scaling a development team crop up, and how early you should start investing in automation.
> 
> Working for Google, I learned how to fix problems once and for all and build that culture into the organization. I learned that even in successful companies, everything is temporary, and that great products are usually built through a lot of hard work by many people rather than great ah-ha insights. I learned how to architect systems for scale, and a lot of practices used for robust, high-availability, frequently-deployed systems. I learned the value of research and of spending a lot of time on a single important problem: many startups take a scattershot approach, trying one weekend hackathon after another and finding nobody wants any of them, while oftentimes there are opportunities that nobody has solved because nobody wants to put in the work. I learned how to work in teams and try to understand what other people want. I learned what problems are really painful for big organizations. I learned how to rigorously research the market and use data to make product decisions, rather than making decisions based on what seems best to one person.

#### [We failed this person, what are we going to do differently](https://news.ycombinator.com/item?id=4324615)?

> Having been in on the company's leadership meetings where departures were noted with a simple 'regret yes/no' flag it was my experience that no single departure had any effect. Mass departures did, trends did, but one person never did, even when that person was a founder.
> 
> The rationalizations always put the issue back on the departing employee, "They were burned out", "They had lost their ability to be effective", "They have moved on", "They just haven't grown with the company" never was it "We failed this person, what are we going to do differently?"

#### [AWS’s origin story](https://news.ycombinator.com/item?id=3102129)

> Anyway, the SOA effort was in full swing when I was there. It was a pain, and it was a mess because every team did things differently and every API was different and based on different assumptions and written in a different language.
> 
> But I want to correct the misperception that this lead to AWS. It didn't. S3 was written by its own team, from scratch. At the time I was at Amazon, working on the retail site, none of Amazon.com was running on AWS. I know, when AWS was announced, with great fanfare, they said "the services that power Amazon.com can now power your business!" or words to that effect. This was a flat out lie. The only thing they shared was data centers and a standard hardware configuration. Even by the time I left, when AWS was running full steam ahead (and probably running Reddit already), none of Amazon.com was running on AWS, except for a few, small, experimental and relatively new projects. I'm sure more of it has been adopted now, but AWS was always a separate team (and a better managed one, from what I could see.)

#### [Why is Windows so slow](https://news.ycombinator.com/item?id=3368867)?

> I (and others) have put a lot of effort into making the Linux Chrome build fast. Some examples are multiple new implementations of the build system ([http://neugierig.org/software/chromium/notes/2011/02/ninja.h..](http://neugierig.org/software/chromium/notes/2011/02/ninja.h..). ), experimentation with the gold linker (e.g. measuring and adjusting the still off-by-default thread flags [https://groups.google.com/a/chromium.org/group/chromium-dev/..](https://groups.google.com/a/chromium.org/group/). ) as well as digging into bugs in it, and other underdocumented things like 'thin' ar archives.
> 
> But it's also true that people who are more of Windows wizards than I am a Linux apprentice have worked on Chrome's Windows build. If you asked me the original question, I'd say the underlying problem is that on Windows all you have is what Microsoft gives you and you can't typically do better than that. For example, migrating the Chrome build off of Visual Studio would be a large undertaking, large enough that it's rarely considered. (Another way of phrasing this is it's the IDE problem: you get all of the IDE or you get nothing.)
> 
> When addressing the poor Windows performance people first bought SSDs, something that never even occurred to me ("your system has enough RAM that the kernel cache of the file system should be in memory anyway!"). But for whatever reason on the Linux side some Googlers saw it fit to rewrite the Linux linker to make it twice as fast (this effort predated Chrome), and all Linux developers now get to benefit from that. Perhaps the difference is that when people write awesome tools for Windows or Mac they try to sell them rather than give them away.

#### [Why is Windows so slow, an insider view](http://blog.zorinaq.com/i-contribute-to-the-windows-kernel-we-are-slower-than-other-oper/)

> I'm a developer in Windows and contribute to the NT kernel. (Proof: the SHA1 hash of revision #102 of \[Edit: filename redacted\] is \[Edit: hash redacted\].) I'm posting through Tor for obvious reasons.
> 
> Windows is indeed slower than other operating systems in many scenarios, and the gap is worsening. The cause of the problem is social. There's almost none of the improvement for its own sake, for the sake of glory, that you see in the Linux world.
> 
> Granted, occasionally one sees naive people try to make things better. These people almost always fail. We can and do improve performance for specific scenarios that people with the ability to allocate resources believe impact business goals, but this work is Sisyphean. There's no formal or informal program of systemic performance improvement. We started caring about security because pre-SP3 Windows XP was an existential threat to the business. Our low performance is not an existential threat to the business.
> 
> See, component owners are generally openly hostile to outside patches: if you're a dev, accepting an outside patch makes your lead angry (due to the need to maintain this patch and to justify in in shiproom the unplanned design change), makes test angry (because test is on the hook for making sure the change doesn't break anything, and you just made work for them), and PM is angry (due to the schedule implications of code churn). There's just no incentive to accept changes from outside your own team. You can always find a reason to say "no", and you have very little incentive to say "yes".

#### [What’s the probability of a successful exit by city?](https://news.ycombinator.com/item?id=11987223)

See link for giant table :-).

#### [The hiring crunch](https://news.ycombinator.com/item?id=7260087)

> Broken record: startups are also probably rejecting a lot of engineering candidates that would perform as well or better than anyone on their existing team, because tech industry hiring processes are folkloric and irrational.
> 
> I co-manage a consultancy. We operate in the valley. We're in a very specialized niche that is especially demanding of software development skills. Our skills needs also track the market, because we have to play on our clients turf. Consultancies running in steady state have an especially direct relationship between recruiting and revenue.
> 
> A few years ago, we found ourselves crunched. We turned a lot of different knobs to try to solve the problem. For a while, Hacker News was our #1 recruiting vehicle. We ran ads. We went to events at schools. We shook down our networks and those of our team (by offering larger and larger recruiting bonuses, among other things).
> 
> We have since resolved this problem. My current perspective is that we have little trouble filling slots as we add them, in any market --- we operate in Chicago (where it is trivially easy to recruit), SFBA (harder), and NYC (hardest). We've been in a comfortable place with recruiting for almost a year now (ie, about half the lifetime of a typical startup).
> 
> I attribute our success to just a few things:
> 
> -   We created long-running outreach events (the Watsi-pledging crypto challenges, the joint Square MSP CTF) that are graded so that large numbers of people can engage and get value from them, but people who are especially interested in them can self-select their way to talking to us about a job. Worth mentioning: the crypto challenges, which are currently by far our most successful recruiting vehicle (followed by Stripe's CTF #2) are just a series of emails we send; they're essentially a blog post that we weaponized instead of wasting on a blog.
>     
> -   We totally overhauled our interview process, with three main goals: (1) we over-communicate and sell our roles before we ever get selective with candidates, (2) we use quantifiable work-sample tests as the most important weighted component in selecting candidates, and (3) we standardize interviews so we can track what is and isn't predictive of success.
>     
> 
> Both of these approaches have paid off, but improving interviews has been the more important of the two. Compare the first 2/3rds of Matasano's lifetime to the last 1/3rd. The typical candidate we've hired lately would never have gotten hired at early Matasano, because (a) they wouldn't have had the resume for it, and (b) we over-weighted intangibles like how convincing candidates were in face-to-face interviews. But the candidates we've hired lately compare extremely well to our earlier teams! It's actually kind of magical: we interview people whose only prior work experience is "Line of Business .NET Developer", and they end up showing us how to write exploits for elliptic curve partial nonce bias attacks that involve Fourier transforms and BKZ lattice reduction steps that take 6 hours to run.
> 
> How? By running an outreach program that attracts people who are interested in crypto, and building an interview process that doesn't care what your resume says or how slick you are in an interview.
> 
> Call it the "Moneyball" strategy.

#### [Should you leave a bad job?](https://news.ycombinator.com/item?id=7789438)

> I am 42-year-old very successful programmer who has been through a lot of situations in my career so far, many of them highly demotivating. And the best advice I have for you is to get out of what you are doing. Really. Even though you state that you are not in a position to do that, you really are. It is okay. You are free. Okay, you are helping your boyfriend's startup but what is the appropriate cost for this? Would he have you do it if he knew it was crushing your soul?
> 
> I don't use the phrase "crushing your soul" lightly. When it happens slowly, as it does in these cases, it is hard to see the scale of what is happening. But this is a very serious situation and if left unchecked it may damage the potential for you to do good work for the rest of your life.
> 
> The commenters who are warning about burnout are right. Burnout is a very serious situation. If you burn yourself out hard, it will be difficult to be effective at any future job you go to, even if it is ostensibly a wonderful job. Treat burnout like a physical injury. I burned myself out once and it took at least 12 years to regain full productivity. Don't do it.
> 
> -   More broadly, the best and most creative work comes from a root of joy and excitement. If you lose your ability to feel joy and excitement about programming-related things, you'll be unable to do the best work. That this issue is separate from and parallel to burnout! If you are burned out, you might still be able to feel the joy and excitement briefly at the start of a project/idea, but they will fade quickly as the reality of day-to-day work sets in. Alternatively, if you are not burned out but also do not have a sense of wonder, it is likely you will never get yourself started on the good work.
>     
> -   The earlier in your career it is now, the more important this time is for your development. Programmers learn by doing. If you put yourself into an environment where you are constantly challenged and are working at the top threshold of your ability, then after a few years have gone by, your skills will have increased tremendously. It is like going to intensively learn kung fu for a few years, or going into Navy SEAL training or something. But this isn't just a one-time constant increase. The faster you get things done, and the more thorough and error-free they are, the more ideas you can execute on, which means you will learn faster in the future too. Over the long term, programming skill is like compound interest. More now means a LOT more later. Less now means a LOT less later.
>     
> 
> So if you are putting yourself into a position that is not really challenging, that is a bummer day in and day out, and you get things done slowly, you aren't just having a slow time now. You are bringing down that compound interest curve for the rest of your career. It is a serious problem. If I could go back to my early career I would mercilessly cut out all the shitty jobs I did (and there were many of them).

#### [Creating change when politically unpopular](https://news.ycombinator.com/item?id=5541517)

> A small anecdote. An acquaintance related a story of fixing the 'drainage' in their back yard. They were trying to grow some plants that were sensitive to excessive moisture, and the plants were dying. Not watering them, watering them a little, didn't seem to change. They died. A professional gardner suggested that their problem was drainage. So they dug down about 3' (where the soil was very very wet) and tried to build in better drainage. As they were on the side of a hill, water table issues were not considered. It turned out their "problem" was that the water main that fed their house and the houses up the hill, was so pressurized at their property (because it had maintain pressure at the top of the hill too) that the pipe seams were leaking and it was pumping gallons of water into the ground underneath their property. The problem wasn't their garden, the problem was that the city water supply was poorly designed.
> 
> While I have never been asked if I was an engineer on the phone, I have experienced similar things to Rachel in meetings and with regard to suggestions. Co-workers will create an internal assessment of your value and then respond based on that assessment. If they have written you off they will ignore you, if you prove their assessment wrong in a public forum they will attack you. These are management issues, and something which was sorely lacking in the stories.
> 
> If you are the "owner" of a meeting, and someone is trying to be heard and isn't. It is incumbent on you to let them be heard. By your position power as "the boss" you can naturally interrupt a discussion to collect more data from other members. Its also important to ask questions like "does anyone have any concerns?" to draw out people who have valid input but are too timid to share it.
> 
> In a highly political environment there are two ways to create change, one is through overt manipulation, which is to collect political power to yourself and then exert it to enact change, and the other is covert manipulation, which is to enact change subtly enough that the political organism doesn't react. (sometimes called "triggering the antibodies").
> 
> The problem with the latter is that if you help make positive change while keeping everyone not pissed off, no one attributes it to you (which is good for the change agent because if they knew the anti-bodies would react, but bad if your manager doesn't recognize it). I asked my manager what change he wanted to be 'true' yet he (or others) had been unsuccessful making true, he gave me one, and 18 months later that change was in place. He didn't believe that I was the one who had made the change. I suggested he pick a change he wanted to happen and not tell me, then in 18 months we could see if that one happened :-). But he also didn't understand enough about organizational dynamics to know that making change without having the source of that change point back at you was even possible.

#### [How to get tech support from Google](https://news.ycombinator.com/item?id=6837249)

> Heavily relying on Google product? ✓  
> Hitting a dead-end with Google's customer service? ✓  
> Have an existing audience you can leverage to get some random Google employee's attention? ✓  
> Reach front page of Hacker News? ✓  
> Good news! You should have your problem fixed in 2-5 business days. The rest of us suckers relying on google services get to stare at our inboxes helplessly, waiting for a response to our support ticket (which will never come). I feel like it's almost a \[rite\] of passage these days to rely heavily on a Google service, only to have something go wrong and be left out in the cold.

#### [Taking funding](https://news.ycombinator.com/item?id=7462112)

> IIRC PayPal was very similar - it was sold for $1.5B, but Max Levchin's share was only about $30M, and Elon Musk's was only about $100M. By comparison, many early Web 2.0 darlings (Del.icio.us, Blogger, Flickr) sold for only $20-40M, but their founders had only taken small seed rounds, and so the vast majority of the purchase price went to the founders. 75% of a $40M acquisition = 3% of a $1B acquisition.
> 
> Something for founders to think about when they're taking funding. If you look at the gigantic tech fortunes - Gates, Page/Brin, Omidyar, Bezos, Zuckerburg, Hewlett/Packard - they usually came from having a company that was already profitable or was already well down the hockey-stick user growth curve and had a clear path to monetization by the time they sought investment. Companies that fight tooth & nail for customers and need lots of outside capital to do it usually have much worse financial outcomes.

#### [StackOverflow vs. Experts-Exchange](https://news.ycombinator.com/item?id=3656581)

> A lot of the people who were involved in some way in Experts-Exchange don't understand Stack Overflow.
> 
> The basic value flow of EE is that "experts" provide valuable "answers" for novices with questions. In that equation there's one person asking a question and one person writing an answer.
> 
> Stack Overflow recognizes that for every person who asks a question, 100 - 10,000 people will type that same question into Google and find an answer that has already been written. In our equation, we are a community of people writing answers that will be read by hundreds or thousands of people. Ours is a project more like wikipedia -- collaboratively creating a resource for the Internet at large.
> 
> Because that resource is provided by the community, it belongs to the community. That's why our data is freely available and licensed under creative commons. We did this specifically because of the negative experience we had with EE taking a community-generated resource and deciding to slap a paywall around it.
> 
> The attitude of many EE contributors, like Greg Young who calculates that he "worked" for half a year for free, is not shared by the 60,000 people who write answers on SO every month. When you talk to them you realize that on Stack Overflow, answering questions is about learning. It's about creating a permanent artifact to make the Internet better. It's about helping someone solve a problem in five minutes that would have taken them hours to solve on their own. It's not about working for free.
> 
> As soon as EE introduced the concept of money they forced everybody to think of their work on EE as just that -- work.

#### [Making money from amazon bots](https://news.ycombinator.com/item?id=2475986)

> I saw that one of my old textbooks was selling for a nice price, so I listed it along with two other used copies. I priced it $1 cheaper than the lowest price offered, but within an hour both sellers had changed their prices to $.01 and $.02 cheaper than mine. I reduced it two times more by $1, and each time they beat my price by a cent or two. So what I did was reduce my price by a few dollars every hour for one day until everybody was priced under $5. Then I bought their books and changed my price back.

#### [What running a business is like](https://news.ycombinator.com/item?id=4060229)

> While I like the sentiment here, I think the danger is that engineers might come to the mistaken conclusion that making pizzas is the primary limiting reagent to running a successful pizzeria. Running a successful pizzeria is more about schlepping to local hotels and leaving them 50 copies of your menu to put at the front desk, hiring drivers who will both deliver pizzas in a timely fashion and not embezzle your (razor-thin) profits while also costing next-to-nothing to employ, maintaining a kitchen in sufficient order to pass your local health inspector's annual visit (and dealing with 47 different pieces of paper related to that), being able to juggle priorities like "Do I take out a bank loan to build a new brick-oven, which will make the pizza taste better, in the knowledge that this will commit $3,000 of my cash flow every month for the next 3 years, or do I hire an extra cook?", sourcing ingredients such that they're available in quantity and quality every day for a fairly consistent price, setting prices such that they're locally competitive for your chosen clientele but generate a healthy gross margin for the business, understanding why a healthy gross margin really doesn't imply a healthy net margin and that the rent still needs to get paid, keeping good-enough records such that you know whether your business is dying before you can't make payroll and such that you can provide a reasonably accurate picture of accounts for the taxation authorities every year, balancing 50% off medium pizza promotions with the desire to not cannibalize the business of your regulars, etc etc, and by the way tomato sauce should be tangy but not sour and cheese should melt with just the faintest whisp of a crust on it.
> 
> Do you want to write software for a living? Google is hiring. Do you want to run a software business? Godspeed. Software is now 10% of your working life.

#### [How to handle mismanagement?](https://news.ycombinator.com/item?id=7179946)

> The way I prefer to think of it is: it is not your job to protect people (particularly senior management) from the consequences of their decisions. Make your decisions in your own best interest; it is up to the organization to make sure that your interest aligns with theirs.
> 
> Google used to have a severe problem where code refactoring & maintenance was not rewarded in performance reviews while launches were highly regarded, which led to the effect of everybody trying to launch things as fast as possible and nobody cleaning up the messes left behind. Eventually launches started getting slowed down, Larry started asking "Why can't we have nice things?", and everybody responded "Because you've been paying us to rack up technical debt." As a result, teams were formed with the express purpose of code health & maintenance, those teams that were already working on those goals got more visibility, and refactoring contributions started counting for something in perf. Moreover, many ex-Googlers who were fed up with the situation went to Facebook and, I've heard, instituted a culture there where grungy engineering maintenance is valued by your peers.
> 
> None of this would've happened if people had just heroically fallen on their own sword and burnt out doing work nobody cared about. Sometimes it takes highly visible consequences before people with decision-making power realize there's a problem and start correcting it. If those consequences never happen, they'll keep believing it's not a problem and won't pay much attention to it.

#### [Some downsides of immutability](https://news.ycombinator.com/item?id=9145197)

#### [Taking responsibility](https://news.ycombinator.com/item?id=8082029)

> The thing my grandfather taught me was that you live with all of your decisions for the rest of your life. When you make decisions which put other people at risk, you take on the risk that you are going to make someones life harder, possibly much harder. What is perhaps even more important is that no amount of "I'm so sorry I did that ..." will ever undo it. Sometimes its little things, like taking the last serving because you thought everyone had eaten, sometimes its big things like deciding that home is close enough that and you're sober enough to get there safely. They are all decisions we make every day. And as I've gotten older the weight of ones I wish I had made differently doesn't get any lighter. You can lie to yourself about your choices, rationalize them, but that doesn't change them either.
> 
> I didn't understand any of that when I was younger.

#### [People who aren’t exactly lying](https://news.ycombinator.com/item?id=2819426)

> It took me too long to figure this out. There are some people to truly, and passionately, believe something they say to you, and realistically they personally can't make it happen so you can't really bank on that 'promise.'
> 
> I used to think those people were lying to take advantage, but as I've gotten older I have come to recognize that these 'yes' people get promoted a lot. And for some of them, they really do believe what they are saying.
> 
> As an engineer I've found that once I can 'calibrate' someone's 'yes-ness' I can then work with them, understanding that they only make 'wishful' commitments rather than 'reasoned' commitments.
> 
> So when someone, like Steve Jobs, says "we're going to make it an open standard!", my first question then is "Great, I've got your support in making this an open standard so I can count on you to wield your position influence to aid me when folks line up against that effort, right?" If the answer that that question is no, then they were lying.
> 
> The difference is subtle of course but important. Steve clearly doesn't go to standards meetings and vote etc, but if Manager Bob gets push back from accounting that he's going to exceed his travel budget by sending 5 guys to the Open Video Chat Working Group which is championing the Facetime protocol as an open standard, then Manager Bob goes to Steve and says "I need your help here, these 5 guys are needed to argue this standard and keep it from being turned into a turd by the 5 guys from Google who are going to attend." and then Steve whips off a one liner to accounting that says "Get off this guy's back we need this." Then its all good. If on the other hand he says "We gotta save money, send one guy." well in that case I'm more sympathetic to the accusation of prevarication.

#### [What makes engineers productive](https://news.ycombinator.com/item?id=5496914)?

> For those who work inside Google, it's well worth it to look at Jeff & Sanjay's commit history and code review dashboard. They aren't actually all that much more productive in terms of code written than a decent SWE3 who knows his codebase.
> 
> The reason they have a reputation as rockstars is that they can apply this productivity to things that really matter; they're able to pick out the really important parts of the problem and then focus their efforts there, so that the end result ends up being much more impactful than what the SWE3 wrote. The SWE3 may spend his time writing a bunch of unit tests that catch bugs that wouldn't really have happened anyway, or migrating from one system to another that isn't really a large improvement, or going down an architectural dead end that'll just have to be rewritten later. Jeff or Sanjay (or any of the other folks operating at that level) will spend their time running a proposed API by clients to ensure it meets their needs, or measuring the performance of subsystems so they fully understand their building blocks, or mentally simulating the operation of the system before building it so they rapidly test out alternatives. They don't actually write more code than a junior developer (oftentimes, they write less), but the code they do write gives them more information, which makes them ensure that they write the rightcode.
> 
> I feel like this point needs to be stressed a whole lot more than it is, as there's a whole mythology that's grown up around 10x developers that's not all that helpful. In particular, people need to realize that these developers rapidly become 1x developers (or worse) if you don't let them make their own architectural choices - the reason they're excellent in the first place is because they know how to determine if certain work is going to be useless and avoid doing it in the first place. If you dictate that they do it anyway, they're going to be just as slow as any other developer

#### [Do the work, be a hero](https://news.ycombinator.com/item?id=2682645)

> I got the hero speech too, once. If anyone ever mentions the word "heroic" again and there isn't a burning building involved, I will start looking for new employment immediately. It seems that in our industry it is universally a code word for "We're about to exploit you because the project is understaffed and under budgeted for time and that is exactly as we planned it so you'd better cowboy up."
> 
> Maybe it is different if you're writing Quake, but I guarantee you the 43rd best selling game that year also had programmers "encouraged onwards" by tales of the glory that awaited after the death march.

#### [Learning English from watching movies](https://news.ycombinator.com/item?id=7333625)

> I was once speaking to a good friend of mine here, in English.  
> "Do you want to go out for yakitori?"  
> "Go fuck yourself!"  
> "... switches to Japanese Have I recently done anything very major to offend you?"  
> "No, of course not."  
> "Oh, OK, I was worried. So that phrase, that's something you would only say under extreme distress when you had maximal desire to offend me, or I suppose you could use it jokingly between friends, but neither you nor I generally talk that way."  
> "I learned it from a movie. I thought it meant ‘No.’"  

#### [Being smart and getting things done](https://news.ycombinator.com/item?id=2838149)

> True story: I went to a talk given by one of the 'engineering elders' (these were low Emp# engineers who were considered quite successful and were to be emulated by the workers :-) This person stated when they came to work at Google they were given the XYZ system to work on (sadly I'm prevented from disclosing the actual system). They remarked how they spent a couple of days looking over the system which was complicated and creaky, they couldn't figure it out so they wrote a new system. Yup, and they committed that. This person is a coding God are they not? (sarcasm) I asked what happened to the old system (I knew but was interested on their perspective) and they said it was still around because a few things still used it, but (quite proudly) nearly everything else had moved to their new system.
> 
> So if you were reading carefully, this person created a new system to 'replace' an existing system which they didn't understand and got nearly everyone to move to the new system. That made them uber because they got something big to put on their internal resume, and a whole crapload of folks had to write new code to adapt from the old system to this new system, which imperfectly recreated the old system (remember they didn't understand the original), such that those parts of the system that relied on the more obscure bits had yet to be converted (because nobody undersood either the dependent code or the old system apparently).
> 
> Was this person smart? Blindingly brilliant according to some of their peers. Did they get things done? Hell yes, they wrote the replacement for the XYZ system from scratch! One person? Can you imagine? Would I hire them? Not unless they were the last qualified person in my pool and I was out of time.
> 
> That anecdote encapsulates the dangerous side of smart people who get things done.

#### [Public speaking tips](https://news.ycombinator.com/item?id=6199544)

> Some kids grow up on football. I grew up on public speaking (as behavioral therapy for a speech impediment, actually). If you want to get radically better in a hurry:
> 
> 1) If you ever find yourself buffering on output, rather than making hesitation noises, just pause. People will read that as considered deliberation and intelligence. It's outrageously more effective than the equivalent amount of emm, aww, like, etc. Practice saying nothing. Nothing is often the best possible thing to say. (A great time to say nothing: during applause or laughter.)
> 
> 2) People remember voice a heck of a lot more than they remember content. Not vocal voice, but your authorial voice, the sort of thing English teachers teach you to detect in written documents. After you have found a voice which works for you and your typical audiences, you can exploit it to the hilt.
> 
> I have basically one way to start speeches: with a self-deprecating joke. It almost always gets a laugh out of the crowd, and I can't be nervous when people are laughing with me, so that helps break the ice and warm us into the main topic.
> 
> 3) Posture hacks: if you're addressing any group of people larger than a dinner table, pick three people in the left, middle, and right of the crowd. Those three people are your new best friends, who have come to hear you talk but for some strange reason are surrounded by great masses of mammals who are uninvolved in the speech. Funny that. Rotate eye contact over your three best friends as you talk, at whatever a natural pace would be for you. (If you don't know what a natural pace is, two sentences or so works for me to a first approximation.)
> 
> Everyone in the audience -- both your friends and the uninvolved mammals -- will perceive that you are looking directly at them for enough of the speech to feel flattered but not quite enough to feel creepy.
> 
> 4) Podiums were invented by some sadist who hates introverts. Don't give him the satisfaction. Speak from a vantage point where the crowd can see your entire body.
> 
> 5) Hands: pockets, no, pens, no, fidgeting, no. Gestures, yes. If you don't have enough gross motor control to talk and gesture at the same time (no joke, this was once a problem for me) then having them in a neutral position in front of your body works well.
> 
> 6) Many people have different thoughts on the level of preparation or memorization which is required. In general, having strong control of the narrative structure of your speech without being wedded to the exact ordering of sentences is a good balance for most people. (The fact that you're coming to the conclusion shouldn't surprise you.)
> 
> 7) If you remember nothing else on microtactical phrasing when you're up there, remember that most people do not naturally include enough transition words when speaking informally, which tends to make speeches loose narrative cohesion. Throw in a few more than you would ordinarily think to do. ("Another example of this...", "This is why...", "Furthermore...", etc etc.)

#### [A reason a company can be a bad fit](https://news.ycombinator.com/item?id=3018643)

> I can relate to this, but I can also relate to the other side of the question. Sometimes it isn't me, its you. Take someone who gets things done and suddenly in your organization they aren't delivering. Could be them, but it could also be you.
> 
> I had this experience working at Google. I had a horrible time getting anything done there. Now I spent a bit of time evaluating that since it had never been the case in my career, up to that point, where I was unable to move the ball forward and I really wanted to understand that. The short answer was that Google had developed a number of people who spent much, if not all, of their time preventing change. It took me a while to figure out what motivated someone to be anti-change.
> 
> The fear was risk and safety. Folks moved around a lot and so you had people in charge of systems they didn't build, didn't understand all the moving parts of, and were apt to get a poor rating if they broke. When dealing with people in that situation one could either educate them and bring them along, or steam roll over them. Education takes time, and during that time the 'teacher' doesn't get anything done. This favors steamrolling evolutionarily :-)
> 
> So you can hire someone who gets stuff done, but if getting stuff done in your organization requires them to be an asshole, and they aren't up for that, well they aren't going to be nearly as successful as you would like them to be.

#### [What working at Google is like](https://news.ycombinator.com/item?id=3473117)

> I can tell that this was written by an outsider, because it focuses on the perks and rehashes several cliches that have made their way into the popular media but aren't all that accurate.
> 
> Most Googlers will tell you that the best thing about working there is having the ability to work on really hard problems, with really smart coworkers, and lots of resources at your disposal. I remember asking my interviewer whether I could use things like Google's index if I had a cool 20% idea, and he was like "Sure. That's encouraged. Oftentimes I'll just grab 4000 or so machines and run a MapReduce to test out some hypothesis." My phone screener, when I asked him what it was like to work there, said "It's a place where really smart people go to be average," which has turned out to be both true and honestly one of the best things that I've gained from working there.

#### [NSA vs. Black Hat](https://news.ycombinator.com/item?id=6136338)

> This entire event was a staged press op. Keith Alexander is a ~30 year veteran of SIGINT, electronic warfare, and intelligence, and a Four-Star US Army General --- which is a bigger deal than you probably think it is. He's a spy chief in the truest sense and a master politician. Anyone who thinks he walked into that conference hall in Caesars without a near perfect forecast of the outcome of the speech is kidding themselves.
> 
> Heckling Alexander played right into the strategy. It gave him an opportunity to look reasonable compared to his detractors, and, more generally (and alarmingly), to have the NSA look more reasonable compared to opponents of NSA surveillance. It allowed him to "split the vote" with audience reactions, getting people who probably have serious misgivings about NSA programs to applaud his calm and graceful handling of shouted insults; many of those people probably applauded simply to protest the hecklers, who after all were making it harder for them to follow what Alexander was trying to say.
> 
> There was no serious Q&A on offer at the keynote. The questions were pre-screened; all attendees could do was vote on them. There was no possibility that anything would come of this speech other than an effectively unchallenged full-throated defense of the NSA's programs.

#### [Are deadlines necessary](https://news.ycombinator.com/item?id=2507946)?

> Interestingly one of the things that I found most amazing when I was working for Google was a nearly total inability to grasp the concept of 'deadline.' For so many years the company just shipped it by committing it to the release branch and having the code deploy over the course of a small number of weeks to the 'fleet'.
> 
> Sure there were 'processes', like "Canary it in some cluster and watch the results for a few weeks before turning it loose on the world." but being completely vertically integrated is a unique sort of situation.

#### [Debugging on Windows vs. Linux](https://news.ycombinator.com/item?id=5125078)

> Being a very experienced game developer who tried to switch to Linux, I have posted about this before (and gotten flamed heavily by reactionary Linux people).
> 
> The main reason is that debugging is terrible on Linux. gdb is just bad to use, and all these IDEs that try to interface with gdb to "improve" it do it badly (mainly because gdb itself is not good at being interfaced with). Someone needs to nuke this site from orbit and build a new debugger from scratch, and provide a library-style API that IDEs can use to inspect executables in rich and subtle ways.
> 
> Productivity is crucial. If the lack of a reasonable debugging environment costs me even 5% of my productivity, that is too much, because games take so much work to make. At the end of a project, I just don't have 5% effort left any more. It requires everything. (But the current Linux situation is way more than a 5% productivity drain. I don't know exactly what it is, but if I were to guess, I would say it is something like 20%.)

#### [What happens when you become rich](https://news.ycombinator.com/item?id=7528556)?

> What is interesting is that people don't even know they have a complex about money until they get "rich." I've watched many people, perhaps a hundred, go from "working to pay the bills" to "holy crap I can pay all my current and possibly my future bills with the money I now have." That doesn't include the guy who lived in our neighborhood and won the CA lottery one year.
> 
> It affects people in ways they don't expect. If its sudden (like lottery winning or sudden IPO surge) it can be difficult to process. But it is an important thing to realize that one is processing an exceptional event. Like having a loved one die or a spouse suddenly divorcing you.
> 
> Not everyone feels "guilty", not everyone feels "smug." A lot of millionaires and billionaires in the Bay Area are outwardly unchanged. But the bottom line is that the emotion comes from the cognitive dissonance between values and reality. What do you value? What is reality?
> 
> One woman I knew at Google was massively conflicted when she started work at Google. She always felt that she would help the homeless folks she saw, if she had more money than she needed. Upon becoming rich (on Google stock value), now she found that she wanted to save the money she had for her future kids education and needs. Was she a bad person? Before? After? Do your kids hate you if you give away their college education to the local foodbank? Do your peers hate you because you could close the current food gap at the foodbank and you don't?

#### [Microsoft’s Skype acquisition](https://news.ycombinator.com/item?id=2531332)

> This is Microsoft's ICQ moment. Overpaying for a company at the moment when its core competency is becoming a commodity. Does anyone have the slightest bit of loyalty to Skype? Of course not. They're going to use whichever video chat comes built into their SmartPhone, tablet, computer, etc. They're going to use FaceBook's eventual video chat service or something Google offers. No one is going to actively seek out Skype when so many alternatives exist and are deeply integrated into the products/services they already use. Certainly no one is going to buy a Microsoft product simply because it has Skype integration. Who cares if it's FaceTime, FaceBook Video Chat, Google Video Chat? It's all the same to the user.
> 
> With $7B they should have just given away about 15 million Windows Mobile phones in the form of an epic PR stunt. It's not a bad product -- they just need to make people realize it exists. If they want to flush money down the toilet they might as well engage users in the process right?

#### [What happened to Google Fiber](https://news.ycombinator.com/item?id=12793300)?

> I worked briefly on the Fiber team when it was very young (basically from 2 weeks before to 2 weeks after launch - I was on loan from Search specifically so that they could hit their launch goals). The bottleneck when I was there were local government regulations, and in fact Kansas City was chosen because it had a unified city/county/utility regulatory authority that was very favorable to Google. To lay fiber to the home, you either need right-of-ways on the utility poles (which are owned by Google's competitors) or you need permission to dig up streets (which requires a mess of permitting from the city government). In either case, the cable & phone companies were in very tight with local regulators, and so you had hostile gatekeepers whose approval you absolutely needed.
> 
> The technology was awesome (1G Internet and HDTV!), the software all worked great, and the economics of hiring contractors to lay the fiber itself actually worked out. The big problem was regulatory capture.
> 
> With Uber & AirBnB's success in hindsight, I'd say that the way to crack the ISP business is to provide your customers with the tools to break the law en masse. For example, you could imagine an ISP startup that basically says "Here's a box, a wire, and a map of other customers' locations. Plug into their jack, and if you can convince others to plug into yours, we'll give you a discount on your monthly bill based on how many you sign up." But Google in general is not willing to break laws - they'll go right up to the boundary of what the law allows, but if a regulatory agency says "No, you can't do that", they won't do it rather than fight the agency.
> 
> Indeed, Fiber is being phased out in favor of Google's acquisition of WebPass, which does basically exactly that but with wireless instead of fiber. WebPass only requires the building owner's consent, and leaves the city out of it.

#### [What it's like to talk at Microsoft's TechEd](https://news.ycombinator.com/item?id=6100368)

> I've spoken at TechEds in the US and Europe, and been in the top 10 for attendee feedback twice.
> 
> I'd never speak at TechEd again, and I told Microsoft the same thing, same reasons. The event staff is overly demanding and inconsiderate of speaker time. They repeatedly dragged me into mandatory virtual and in-person meetings to cover inane details that should have been covered via email. They mandated the color of pants speakers wore. Just ridiculously micromanaged.

#### [Why did Hertz suddenly become so flaky](https://news.ycombinator.com/item?id=12855236)?

> Hertz laid off nearly the entirety of their rank and file IT staff earlier this year.
> 
> In order to receive our severance, we were forced to train our IBM replacements, who were in India. Hertz's strategy of IBM and Austerity is the new SMT's solution for a balance sheet that's in shambles, yet they have rewarded themselves by increasing executive compensation 35% over the prior year, including a $6 million bonus to the CIO.
> 
> I personally landed in an Alphabet company, received a giant raise, and now I get to work on really amazing stuff, so I'm doing fine. But to this day I'm sad to think how our once-amazing Hertz team, staffed with really smart people, led by the best boss I ever had, and were really driving the innovation at Hertz, was just thrown away like yesterday's garbage.

#### [Before startups put clauses in contracts forbidden, they sometimes blocked sales via backchannel communications](https://news.ycombinator.com/item?id=10705646)

> Don't count on definitely being able to sell the stock to finance the taxes. I left after seven years in very good standing (I believed) but when I went to sell the deal was shut down \[1\]. Luckily I had a backup plan and I was ok \[2\].
> 
> \[1\] Had a handshake deal with an investor in the company, then the investor went silent on me. When I followed up he said the deal was "just much too small." I reached out to the company for help, and they said they'd actually told him not to buy from me. I never would have known if they hadn't decided to tell me for some reason. The takeaway is that the markets for private company stock tend to be small, and the buyers care more about their relationships with the company than they do about having your shares. Even if the stock terms allow them to buy, and they might not.

#### [An Amazon pilot program designed to reduce the cost of interviewing](https://news.ycombinator.com/item?id=13076821)

> I took the first test just like the OP, the logical reasoning part seemed kind of irrelevant and a waste of time for me. That was nothing compared to the second online test.
> 
> The environment of the second test was like a scenario out of Black Mirror. Not only did they want to have the webcam and microphone on the entire time, I also had to install their custom software so the proctors could monitor my screen and control my computer. They opened up the macOS system preferences so they could disable all shortcuts to take screenshots, and they also manually closed all the background services I had running (even f.lux!).
> 
> Then they asked me to pick up my laptop and show them around my room with the webcam. They specifically asked to see the contents of my desk and the walls and ceiling of my room. I had some pencil and paper on my desk to use as scratch paper for the obvious reasons and they told me that wasn't allowed. Obviously that made me a little upset because I use it to sketch out examples and concepts. They also saw my phone on the desk and asked me to put it out of arm's reach.
> 
> After that they told me I couldn't leave the room until the 5 minute bathroom break allowed half-way through the test. I had forgotten to tell my roommate I was taking this test and he was making a bit of a ruckus playing L4D2 online (obviously a bit distracting). I asked the proctor if I could briefly leave the room to ask him to quiet down. They said I couldn't leave until the bathroom break so there was nothing I could do. Later on, I was busy thinking about a problem and had adjusted how I was sitting in my chair and moved my face slightly out of the camera's view. The proctor messaged me again telling me to move so they could see my entire face.

#### [Amazon interviews, part 2](https://news.ycombinator.com/item?id=13077230)

> The first part of the interview was exactly like the linked experience. No coding questions just reasoning. The second part I had to use ProctorU instead of Proctorio. Personally I thought the experience was super weird but understandable, I'll get to that later, somebody watched me through my webcam the entire time with my microphone on. They needed to check my ID before the test. They needed me to show them the entire room I was in (which was my bedroom). My desktop computer was on behind my laptop so I turned off my computer (I don't remember if I offered to or if they asked me to) but they also asked me to cover my monitors up with something which I thought was silly after I turned them off so I covered them with a towel. They then used LogMeIn to remote into my machine so they could check running programs. I quit all my personal chat programs and pretty much only had the Chrome window running.
> 
> ...
> 
> I didn't talk a real person who actually worked at Amazon (by email or through webcam) until I received an offer.

#### [What's getting acquired by Oracle like](https://news.ycombinator.com/item?id=13199717)?

> \[M\]y company got acquired by Oracle. We thought things would be OK. Nothing changed immediately. Slowly but surely they turned the screws. 5 year laptop replacement policy. You get the corporate standard laptop and you'll like it. Sales? Oh those guys can buy new Macs every two years, they get whatever they want. Then you understand where Software Engineers rank in the company hierarchy. Oracle took the average price of our product from $100k to $5 million for the same size deals. Our sales went from $5-7m to more than $40m with no increasing in engineering headcount (team of 15). Didn't matter when bonus time came, we all got stack-ranked and some people got nothing. As a top performer I got a few options, worth maybe $5k.
> 
> Oracle exists to extract the maximum amount of money possible from the Fortune 1000. Everyone else can fuck off. Your impotent internet rage is meaningless. If it doesn't piss off the CTO of $X then it doesn't matter. If it gets that CTO to cut a bigger check then it will be embraced with extreme enthusiasm.
> 
> The culture wears down a lot (but not all) of the good people, who then leave. What's left is a lot of mediocrity and architecture astronauts. The more complex the product the better - it means extra consulting dollars!
> 
> My relative works at a business dependent on Micros. When Oracle announced the acquisition I told them to start on the backup plan immediately because Oracle was going to screw them sooner or later. A few years on and that is proving true: Oracle is slowly excising the Micros dealers and ISVs out of the picture, gobbling up all the revenue while hiking prices.

#### [How do you avoid hiring developers who do negative work](https://news.ycombinator.com/item?id=13209317)?

> In practice, we have to face that all that our quest for more stringent hiring standards is not really selecting the best, but just selecting fewer people, in ways that might, or might not, have anything to do with being good at a job. Let's go through a few examples in my career:
> 
> A guy that was the most prolific developer I have ever seen: He'd rewrite entire subsystems over a weekend. The problem is that said susbsytems were not necessarily better than they started, trading bugs for bugs, and anyone that wanted to work on them would have to relearn that programmer's idiosyncrasies of the week. He easily cost his project 12 man/months of work in 4 months, the length of time it took for management to realize that he had to be let go.
> 
> A company's big UI framework was quite broken, and a new developer came in and fixed it. Great, right? Well, he was handed code review veto to changes into the framework, and his standards and his demeanor made people stop contributing after two or three attempts. In practice, the framework died as people found it antiquated, and they decided to build a new one: Well, the same developer was tasked with building new framwork, which was made mandatory for 200+ developers to use. Total contribution was clearly negative.
> 
> A developer that was very fast, and wrote working code, had been managing a rather large 500K line codebase, and received some developers as help. He didn't believe in internal documentation or on keeping interfaces stable. He also didn't believe in writing code that wasn't brittle, or in unit tests: Code changes from the new developers often broke things, the veteran would come in, fix everything in the middle of the emergency, and look absolutely great, while all the other developers looked to management as if they were incompetent. They were not, however: they were quite successful when moved to other teams. It just happens that the original developer made sure nobody else could touch anything. Eventually, the experiment was retried after the original developer was sent to do other things. It took a few months, but the new replacement team managed to modularize the code, and new people could actually modify the codebase productively.
> 
> All of those negative value developers could probably be very valuable in very specific conditions, and they'd look just fine in a tough job interview. They were still terrible hires. In my experience, if anything, a harder process that demands people to appear smarter or work faster in an interview have the opposite effect of what I'd want: They end up selecting for people that think less and do more quickly, building debt faster.
> 
> My favorite developers ever all do badly in your typical stringent Silicon Valley intervew. They work slower, do more thinking, and consider every line of code they write technical debt. They won't have a million algorithms memorized: They'll go look at sources more often than not, and will spend a lot of time on tests that might as well be documentation. Very few of those traits are positive in an interview, but I think they are vital in creating good teams, but few select for them at all.

#### [Linux and the demise of Solaris](https://news.ycombinator.com/item?id=13081465)

> I worked on Solaris for over a decade, and for a while it was usually a better choice than Linux, especially due to price/performance (which includes how many instances it takes to run a given workload). It was worth fighting for, and I fought hard. But Linux has now become technically better in just about every way. Out-of-box performance, tuned performance, observability tools, reliability (on patched LTS), scheduling, networking (including TCP feature support), driver support, application support, processor support, debuggers, syscall features, etc. Last I checked, ZFS worked better on Solaris than Linux, but it's an area where Linux has been catching up. I have little hope that Solaris will ever catch up to Linux, and I have even less hope for illumos: Linux now has around 1,000 monthly contributors, whereas illumos has about 15.
> 
> In addition to technology advantages, Linux has a community and workforce that's orders of magnitude larger, staff with invested skills (re-education is part of a TCO calculation), companies with invested infrastructure (rewriting automation scripts is also part of TCO), and also much better future employment prospects (a factor than can influence people wanting to work at your company on that OS). Even with my considerable and well-known Solaris expertise, the employment prospects with Solaris are bleak and getting worse every year. With my Linux skills, I can work at awesome companies like Netflix (which I highly recommend), Facebook, Google, SpaceX, etc.
> 
> Large technology-focused companies, like Netflix, Facebook, and Google, have the expertise and appetite to make a technology-based OS decision. We have dedicated teams for the OS and kernel with deep expertise. On Netflix's OS team, there are three staff who previously worked at Sun Microsystems and have more Solaris expertise than they do Linux expertise, and I believe you'll find similar people at Facebook and Google as well. And we are choosing Linux.
> 
> The choice of an OS includes many factors. If an OS came along that was better, we'd start with a thorough internal investigation, involving microbenchmarks (including an automated suite I wrote), macrobenchmarks (depending on the expected gains), and production testing using canaries. We'd be able to come up with a rough estimate of the cost savings based on price/performance. Most microservices we have run hot in user-level applications (think 99% user time), not the kernel, so it's difficult to find large gains from the OS or kernel. Gains are more likely to come from off-CPU activities, like task scheduling and TCP congestion, and indirect, like NUMA memory placement: all areas where Linux is leading. It would be very difficult to find a large gain by changing the kernel from Linux to something else. Just based on CPU cycles, the target that should have the most attention is Java, not the OS. But let's say that somehow we did find an OS with a significant enough gain: we'd then look at the cost to switch, including retraining staff, rewriting automation software, and how quickly we could find help to resolve issues as they came up. Linux is so widely used that there's a good chance someone else has found an issue, had it fixed in a certain version or documented a workaround.
> 
> What's left where Solaris/SmartOS/illumos is better? 1. There's more marketing of the features and people. Linux develops great technologies and has some highly skilled kernel engineers, but I haven't seen any serious effort to market these. Why does Linux need to? And 2. Enterprise support. Large enterprise companies where technology is not their focus (eg, a breakfast cereal company) and who want to outsource these decisions to companies like Oracle and IBM. Oracle still has Solaris enterprise support that I believe is very competitive compared to Linux offerings.~

#### [Why wasn't RethinkDB more sucessful](https://news.ycombinator.com/item?id=12902689)?

> I'd argue that where RethinkDB fell down is on a step you don't list, "Understand the context of the problem", which you'd ideally do before figuring out how many people it's a problem for. Their initial idea was a MySQL storage engine for SSDs - the environmental change was that SSD prices were falling rapidly, SSDs have wildly different performance characteristics from disk, and so they figured there was an opportunity to catch the next wave. Only problem is that the biggest corporate buyers of SSDs are gigantic tech companies (eg. Google, Amazon) with large amounts of proprietary software, and so a generic MySQL storage engine isn't going to be useful to them anyway.
> 
> Unfortunately they'd already taken funding, built a team, and written a lot of code by the time they found that out, and there's only so far you can pivot when you have an ecosystem like that.

#### [On falsehoods programmers believe about X](https://news.ycombinator.com/item?id=13260082)

> This unfortunately follows the conventions of the genre called "Falsehood programmers believe about X": ...
> 
> I honestly think this genre is horrible and counterproductive, even though the writer's intentions are good. It gives no examples, no explanations, no guidelines for proper implementations - just a list of condescending gotchas, showing off the superior intellect and perception of the author.

#### [What does it mean if a company rescinds an offer because you tried to negotiate](https://news.ycombinator.com/item?id=13189972)?

> It happens sometimes. Usually it's because of one of two situations:
> 
> 1) The company was on the fence about wanting you anyway, and negotiating takes you from the "maybe kinda sorta want to work with" to the "don't want to work with" pile.
> 
> 2) The company is looking for people who don't question authority and don't stick up for their own interests.
> 
> Both of these are red flags. It's not really a matter of ethics - they're completely within their rights to withdraw an offer for any reason - but it's a matter of "Would you really want to work there anyway?" For both corporations and individuals, it usually leads to a smoother life if you only surround yourself with people who really value you.

> I feel like this is every HN discussion about "rates---comma---raising them": a mean-spirited attempt to convince the audience on the site that high rates aren't really possible, because if they were, the person telling you they're possible would be wealthy beyond the dreams of avarice. Once again: Patrick is just offering a more refined and savvy version of advice me and my Matasano friends gave him, and our outcomes are part of the record of a reasonable large public company.
> 
> This, by the way, is why I'll never write this kind of end-of-year wrap-up post (and, for the same reasons, why I'll never open source code unless I absolutely have to). It's also a big part of what I'm trying to get my hands around for the Starfighter wrap-up post. When we started Starfighter, everyone said "you're going to have such an amazing time because of all the HN credibility you have". But pretty much every time Starfighter actually came up on HN, I just wanted to hide under a rock. Even when the site is civil, it's still committed to grind away any joy you take either in accomplishing something near or even in just sharing something interesting you learned . You could sort of understand an atavistic urge to shit all over someone sharing an interesting experience that was pleasant or impressive. There's a bad Morrissey song about that. But look what happens when you share an interesting story that obviously involved significant unpleasantness and an honest accounting of one's limitations: a giant thread full of people piling on to question your motives and life choices. You can't win.

#### [On the journalistic integrity of Quartz](https://news.ycombinator.com/item?id=13339723)

> I was the first person to be interviewed by this journalist (Michael Thomas @curious\_founder). He approached me on Twitter to ask questions about digital nomad and remote work life (as I founded Nomad List and have been doing it for years).
> 
> I told him it'd be great to see more honest depictions as most articles are heavily idealized making it sound all great, when it's not necessarily. It's ups and downs (just like regular life really).
> 
> What happened next may surprise you. He wrote a hit piece on me changing my entire story that I told him over Skype into a clickbait article of how digital nomadism doesn't work and one of the main people doing it for awhile (en public) even settled down and gave up altogether.
> 
> I didn't settle down. I spent the summer in Amsterdam. Cause you know, it's a nice place! But he needed to say this to make a polarized hit piece with an angle. And that piece became viral. Resulting in me having to tell people daily that I didn't and getting lots of flack. You may understand it doesn't help if your entire startup is about something and a journalist writes a viral piece how you yourself don't even believe in that anymore. I contacted the journalist and Quartz but they didn't change a thing.
> 
> It's great this meant his journalistic breakthrough but it hurt me in the process.
> 
> I'd argue journalists like this are the whole problem we have these days. The articles they write can't be balanced because they need to get pageviews. Every potential to write something interesting quickly turns into clickbait. It turned me off from being interviewed ever again. Doing my own PR by posting comment sections of Hacker News or Reddit seems like a better idea (also see how Elon Musk does exactly this, seems smarter).

#### [How did Click and Clack always manage to solve the problem](https://news.ycombinator.com/item?id=13348944)?

> Hope this doesn't ruin it for you, but I knew someone who had a problem presented on the show. She called in and reached an answering machine. Someone called her and qualified the problem. Then one of the brothers called and talked to her for a while. Then a few weeks later (there might have been some more calls, I don't know) both brothers called her and talked to her for a while. Her parts of that last call was edited into the radio show so it sounded like she had called and they just figured out the answer on the spot.

#### [Why are so many people down on blockchain](https://news.ycombinator.com/item?id=13420777)?

> Blockchain is the world's worst database, created entirely to maintain the reputations of venture capital firms who injected hundreds of millions of dollars into a technology whose core defining insight was "You can improve on a Ponzi scam by making it self-organizing and distributed; that gets vastly more distribution, reduces the single point of failure, and makes it censorship-resistant."
> 
> That's more robust than I usually phrase things on HN, but you did ask. In slightly more detail:
> 
> Databases are wonderful things. We have a number which are actually employed in production, at a variety of institutions. They run the world. Meaningful applications run on top of Postgres, MySQL, Oracle, etc etc.
> 
> No meaningful applications run on top of "blockchain", because it is a marketing term. You cannot install blockchain just like you cannot install database. (Database sounds much cooler without the definitive article, too.) If you pick a particular instantiation of a blockchain-style database, it is a horrible, horrible database.
> 
> Can I pick on Bitcoin? Let me pick on Bitcoin. Bitcoin is claimed to be a global financial network and ready for production right now. Bitcoin cannot sustain 5 transactions per second, worldwide.
> 
> You might be sensibly interested in Bitcoin governance if, for some reason, you wanted to use Bitcoin. Bitcoin is a software artifact; it matters to users who makes changes to it and by what process. (Bitcoin is a software artifact, not a protocol, even though the Bitcoin community will tell you differently. There is a single C++ codebase which matters. It is essentially impossible to interoperate with Bitcoin without bugs-and-all replicating that codebase.) Bitcoin governance is captured by approximately ~5 people. This is a robust claim and requires extraordinary evidence.
> 
> Ordinary evidence would be pointing you, in a handwavy fashion, about the depth of acrimony with regards to raising the block size, which would let Bitcoin scale to the commanding heights of 10 or, nay, 100 transactions per second worldwide.
> 
> Extraordinary evidence might be pointing you to the time where the entire Bitcoin network was de-facto shut down based on the consensus of N people in an IRC channel. c.f. [https://news.ycombinator.com/item?id=9320989](https://news.ycombinator.com/item?id=9320989) This was back in 2013. Long story short: a software update went awry so they rolled back global state by a few hours by getting the right two people to agree to it on a Skype call.
> 
> But let's get back to discussing that sole technical artifact. Bitcoin has a higher cost-to-value ratio than almost any technology conceivable; the cost to date is the market capitalization of Bitcoin. Because Bitcoin enters through a seigniorage mechanism, every Bitcoin existing was minted as compensation for "security the integrity of the blockchain" (by doing computationally expensive makework).
> 
> This cost is high. Today, routine maintenance of the Bitcoin network will cost the network approximately $1.5 million. That's on the order of $3 per write on a maximum committed capacity basis. It will cost another $1.5 million tomorrow, exchange rate depending.
> 
> (Bitcoin has successfully shifted much of the cost of operating its database to speculators rather than people who actually use Bitcoin for transaction processing. That game of musical chairs has gone on for a while.)
> 
> Bitcoin has some properties which one does not associate with many databases. One is that write acknowledgments average 5 minutes. Another is that they can stop, non-deterministically, for more than an hour at a time, worldwide, for all users simultaneously. This behavior is by design.

#### [How big is the proprietary database market](https://news.ycombinator.com/item?id=13442042)?

> 1.  The database market is NOT closed. In fact, we are in a database boom. Since 2009 (the year RethinkDB was founded), there have been over 100 production grade databases released in the market. These span document stores, Key/Value, time series, MPP, relational, in-memory, and the ever increasing "multi model databases."
>     
> 2.  Since 2009, over $600 MILLION dollars (publicly announced) has been invested in these database companies (RethinkDB represents 12.2M or about 2%). That's aside from money invested in the bigger established databases.
>     
> 3.  Almost all of the companies that have raised funding in this period generate revenue from one of more of the following areas:
>     
> 
> a) exclusive hosting (meaning AWS et al. do not offer this product) b) multi-node/cluster support c) product enhancements c) enterprise support
> 
> Looking at each of the above revenue paths as executed by RethinkDB:
> 
> a) RethinkDB never offered a hosted solution. Compose offered a hosted solution in October of 2014. b) RethinkDB didn't support true high availability until the 2.1 release in August 2015. It was released as open source and to my knowledge was not monetized. c/d) I've heard that an enterprise version of RethinkDB was offered near the end. Enterprise Support is, empirically, a bad approach for a venture backed company. I don't know that RethinkDB ever took this avenue seriously. Correct me if I am wrong.
> 
> A model that is not popular among RECENT databases but is popular among traditional databases is a standard licensing model (e.g. Oracle, Microsoft SQL Server). Even these are becoming more rare with the advent of A, but never underestimate the licensing market.
> 
> Again, this is complete conjecture, but I believe RethinkDB failed for a few reasons:
> 
> 1) not pursuing one of the above revenue models early enough. This has serious affects on the order of the feature enhancements (for instance, the HA released in 2015 could have been released earlier at a premium or to help facilitate a hosted solution).
> 
> 2) incorrect priority of enhancements:
> 
> 2a) general database performance never reached the point it needed to. RethinkDB struggled with both write and read performance well into 2015. There was no clear value add in this area compared to many write or read focused databases released around this time.
> 
> 2b) lack of (proper) High Availability for too long.
> 
> 2c) ReQL was not necessary - most developers use ORMs when interacting with SQL. When you venture into analytical queries, we actually seem to make great effort to provide SQL: look at the number of projects or companies that exist to bring SQL to databases and filesystems that don't support it (Hive, Pig, Slam Data, etc).
> 
> 2d) push notifications. This has not been demonstrated to be a clear market need yet. There are a small handful of companies that promoting development stacks around this, but no database company is doing the same.
> 
> 2e) lack of focus. What was RethinkDB REALLY good at? It push ReQL and joins at first, but it lacked HA until 2015, struggled with high write or read loads into 2015. It then started to focus on real time notifications. Again, there just aren't many databases focusing on these areas.
> 
> My final thought is that RethinkDB didn't raise enough capital. Perhaps this is because of previous points, but without capital, the above can't be corrected. RethinkDB actually raised far less money than basically any other venture backed company in this space during this time.
> 
> Again, I've never run a database company so my thoughts are just from an outsider. However, I am the founder of a company that provides database integration products so I monitor this industry like I hawk. I simply don't agree that the database market has been "captured."
> 
> I expect to see even bigger growth in databases in the future. I'm happy to share my thoughts about what types of databases are working and where the market needs solutions. Additionally, companies are increasingly relying on third part cloud services for data they previously captured themselves. Anything from payment processes, order fulfillment, traffic analytics etc is now being handled by someone else.

#### [A Google Maps employee's opinion on the Google Maps pricing change](https://news.ycombinator.com/item?id=32403665)

> I was a googler working on Google maps at the time of the API self immolation.
> 
> There were strong complaints from within about the price changes. Obviously everyone couldn't believe what was being planned, and there were countless spreadsheets and reports and SQL queries showing how this was going to shit all over a lot of customers that we'd be guaranteed to lose to a competitor.
> 
> Management didn't give a shit.
> 
> I don't know what the rationale was apart from some vague claim about "charging for value". A lot of users of the API apparently were basically under the free limits or only spending less than 100 USD on API usage so I can kind of understand the line of thought, but I still.thibk they went way too far.
> 
> I don't know what happened to the architects of the plan. I presume promo.
> 
> Edit: I should add that this was not a knee-jerk thing or some exec just woke up one day with an idea in their dreams. It was a planned change that took many months to plan and prepare for with endless preparations and reporting and so on.

#### [A response to a PL-centric view of what's wrong with Protobufs](https://news.ycombinator.com/item?id=21873418)

> Hello. I didn't invent Protocol Buffers, but I did write version 2 and was responsible for open sourcing it. I believe I am the author of the "manifesto" entitled "required considered harmful" mentioned in the footnote. Note that I mostly haven't touched Protobufs since I left Google in early 2013, but I have created Cap'n Proto since then, which I imagine this guy would criticize in similar ways.
> 
> This article appears to be written by a programming language design theorist who, unfortunately, does not understand (or, perhaps, does not value) practical software engineering. Type theory is a lot of fun to think about, but being simple and elegant from a type theory perspective does not necessarily translate to real value in real systems. Protobuf has undoubtedly, empirically proven its real value in real systems, despite its admittedly large number of warts.
> 
> The main thing that the author of this article does not seem to understand -- and, indeed, many PL theorists seem to miss -- is that the main challenge in real-world software engineering is not writing code but changing code once it is written and deployed. In general, type systems can be both helpful and harmful when it comes to changing code -- type systems are invaluable for detecting problems introduced by a change, but an overly-rigid type system can be a hindrance if it means common types of changes are difficult to make.
> 
> This is especially true when it comes to protocols, because in a distributed system, you cannot update both sides of a protocol simultaneously. I have found that type theorists tend to promote "version negotiation" schemes where the two sides agree on one rigid protocol to follow, but this is extremely painful in practice: you end up needing to maintain parallel code paths, leading to ugly and hard-to-test code. Inevitably, developers are pushed towards hacks in order to avoid protocol changes, which makes things worse.
> 
> I don't have time to address all the author's points, so let me choose a few that I think are representative of the misunderstanding.
> 
> > Make all fields in a message required. This makes messages product types.
> > 
> > Promote oneof fields to instead be standalone data types. These are coproduct types.
> 
> This seems to miss the point of optional fields. Optional fields are not primarily about nullability but about compatibility. Protobuf's single most important feature is the ability to add new fields over time while maintaining compatibility. This has proven -- in real practice, not in theory -- to be an extremely powerful way to allow protocol evolution. It allows developers to build new features with minimal work.
> 
> Real-world practice has also shown that quite often, fields that originally seemed to be "required" turn out to be optional over time, hence the "required considered harmful" manifesto. In practice, you want to declare all fields optional to give yourself maximum flexibility for change.
> 
> The author dismisses this later on:
> 
> > What protobuffers are is permissive. They manage to not shit the bed when receiving messages from the past or from the future because they make absolutely no promises about what your data will look like. Everything is optional! But if you need it anyway, protobuffers will happily cook up and serve you something that typechecks, regardless of whether or not it's meaningful.
> 
> In real world practice, the permissiveness of Protocol Buffers has proven to be a powerful way to allow for protocols to change over time.
> 
> Maybe there's an amazing type system idea out there that would be even better, but I don't know what it is. Certainly the usual proposals I see seem like steps backwards. I'd love to be proven wrong, but not on the basis of perceived elegance and simplicity, but rather in real-world use.
> 
> > oneof fields can't be repeated.
> 
> (background: A "oneof" is essentially a tagged union -- a "sum type" for type theorists. A "repeated field" is an array.)
> 
> Two things:
> 
> 1.  It's that way because the "oneof" pattern long-predates the "oneof" language construct. A "oneof" is actually syntax sugar for a bunch of "optional" fields where exactly one is expected to be filled in. Lots of protocols used this pattern before I added "oneof" to the language, and I wanted those protocols to be able to upgrade to the new construct without breaking compatibility.
> 
> You might argue that this is a side-effect of a system evolving over time rather than being designed, and you'd be right. However, there is no such thing as a successful system which was designed perfectly upfront. All successful systems become successful by evolving, and thus you will always see this kind of wart in anything that works well. You should want a system that thinks about its existing users when creating new features, because once you adopt it, you'll be an existing user.
> 
> 1.  You actually do not want a oneof field to be repeated!
> 
> Here's the problem: Say you have your repeated "oneof" representing an array of values where each value can be one of 10 different types. For a concrete example, let's say you're writing a parser and they represent tokens (number, identifier, string, operator, etc.).
> 
> Now, at some point later on, you realize there's some additional piece of data you want to attach to every element. In our example, it could be that you now want to record the original source location (line and column number) where the token appeared.
> 
> How do you make this change without breaking compatibility? Now you wish that you had defined your array as an array of messages, each containing a oneof, so that you could add a new field to that message. But because you didn't, you're probably stuck creating a parallel array to store your new field. That sucks.
> 
> In every single case where you might want a repeated oneof, you always want to wrap it in a message (product type), and then repeat that. That's exactly what you can do with the existing design.
> 
> The author's complaints about several other features have similar stories.
> 
> > One possible argument here is that protobuffers will hold onto any information present in a message that they don't understand. In principle this means that it's nondestructive to route a message through an intermediary that doesn't understand this version of its schema. Surely that's a win, isn't it?
> > 
> > Granted, on paper it's a cool feature. But I've never once seen an application that will actually preserve that property.
> 
> OK, well, I've worked on lots of systems -- across three different companies -- where this feature is essential.

On the last bit, some comments note "I wonder if author uses Chrome, which depends heavily on this in its Sync feature", "When I worked on Chrome Sync, we spent some time making sure that unknown fields were preserved properly. Glad to see that someone noticed, cheers!", "Yeah, most big Google services -- including Search -- rely pretty heavily on unknown field retention. Google has been building large services out of microservices since a decade before anyone ever said the word "microservice". When one service is updated to emit a new field, and another service is updated to consume it, it's important that the feature can then work, without updating all the middlemen.", etc.

#### [Why do people keep getting incorrectly pulled over after being tagged by Flock cameras?](https://news.ycombinator.com/item?id=49262735)

> This is exactly why we took our cameras down in nearby Oak Park in Chicagoland.
> 
> People talk online as if this is a Flock technology issue, but it only peripherally is. The core problem is that the hotlist systems states set up were never intended for real-time enforcement; there's a great deal of imprecision in them that tends not to matter in human-scale enforcement, but matters a great deal when enforcement is automated.
> 
> This distinction is important because there's basically not much Flock can do about it. The source of truth about which cars should be curbed isn't Flock's and can't be Flock's; it's core law enforcement data that belongs to and is the responsibility of the state. Companies like Flock can presumably rig up Rube Goldberg devices to double-check and cross-check hotlist data, but their goals are in tension: they have a window of just minutes to detect and interdict a car. Our police department pledged to do voice confirmations on these hits, and everyone knew that wasn't going to work.
> 
> In our specific case, we curbed more innocent vehicles than stolen ones (though not at gunpoint). In each bogus case, Illinois LEADS had left a car recorded "stolen" weeks after it had been "recovered"; "recovered" in scare-quotes because many (most?) of these cars were never stolen to begin with, but rather driven off by a relative without notice. More context on why these data sources are unsuited for real-time enforcement!
> 
> Unfortunately, every law enforcement ALPR deployment in the country is a dragnet for all curb-able offenses, from stolen cars to failure-to-appear warrants (the plurality of arrests under our system, which turned our police force into municipal debt collectors for neighboring suburbs). The starting point for mitigating this problem would be to drastically reduce the set of offenses you alert on --- and that's tricky, because your instinct is to reduce them to the most serious offenses, but what you really need is the set of offenses least likely to result in false positives. We settled on "stolen license plate" (no innocent explanation) before giving up on the endeavor entirely.

### ???

How did HN get get the commenter base that it has? If you read HN, on any given week, there are at least as many good, substantial, comments as there are posts. This is different from every other modern public news aggregator I can find out there, and I don’t really know what the ingredients are that make HN successful.

For the last couple years (ish?), the moderation regime has been really active in trying to get a good mix of stories on the front page and in tamping down on gratuitously mean comments. But there was a period of years where the moderation could be described as sparse, arbitrary, and capricious, and while there are fewer “bad” comments now, it doesn’t seem like good moderation actually generates more “good” comments.

The ranking scheme seems to penalize posts that have a lot of comments on the theory that flamebait topics will draw a lot of comments. That sometimes prematurely buries stories with good discussion, but much more often, it buries stories that draw pointless flamewars. If you just read HN, it’s hard to see the effect, but if you look at forums that use comments as a positive factor in ranking, the difference is dramatic -- those other forums that boost topics with many comments (presumably on theory that vigorous discussion should be highlighted) often have content-free flame wars pinned at the top for long periods of time.

Something else that HN does that’s different from most forums is that user flags are weighted very heavily. On reddit, a downvote only cancels out an upvote, which means that flamebait topics that draw a lot of upvotes like “platform X is cancer” “Y is doing some horrible thing” often get pinned to the top of r/programming for a an entire day, since the number of people who don’t want to see that is drowned out by the number of people who upvote outrageous stories. If you read the comments for one of the "X is cancer" posts on r/programming, the top comment will almost inevitably that the post has no content, that the author of the post is a troll who never posts anything with content, and that we'd be better off with less flamebait by the author at the top of r/programming. But the people who will upvote outrage porn outnumber the people who will downvote it, so that kind of stuff dominates aggregators that use raw votes for ranking. Having flamebait drop off the front page quickly is significant, but it doesn’t seem sufficient to explain why there are so many more well-informed comments on HN than on other forums with roughly similar traffic.

Maybe the answer is that people come to HN for the same reason people come to Silicon Valley -- despite all the downsides, there’s a relatively large concentration of experts there across a wide variety of CS-related disciplines. If that’s true, and it’s a combination of path dependence on network effects, that’s pretty depressing since that’s not replicable.

_If you liked this curated list of comments, you'll probably also like [this list of books](https://danluu.com/programming-books/) and [this list of blogs](https://danluu.com/programming-blogs/)._

This is part of an experiment where I write up thoughts quickly, without proofing or editing. Apologies if this is less clear than a normal post. This is probably going to be the last post like this, for now, since, by quickly writing up a post whenever I have something that can be written up quickly, I'm building up a backlog of post ideas that require re-reading the literature in an area or running experiments.

P.S. [Please suggest other good comments](https://twitter.com/danluu)! By their nature, HN comments are much less discoverable than stories, so there are a lot of great coments that I haven't seen.

* * *

1.  if you’re one of those people, you’ve probably already thought of this, but maybe consider, at the margin, blogging more and commenting on HN less? As a result of writing this post, I looked through my old HN comments and noticed that I [wrote this comment three years ago](https://news.ycombinator.com/item?id=6315483), which is another way of stating [the second half of this post I wrote recently](https://danluu.com/bimodal-compensation/#appendix-b-wtf). Comparing the two, I think the HN comment is substantially better written. But, like most HN comments, it got some traffic while the story was still current and is now buried, and AFAICT, nothing really happened as a result of the comment. The blog post, despite being “worse”, has gotten some people to contact me personally, and I’ve had some good discussions about that and other topics as a result. Additionally, people occasionally contact me about older posts I’ve written; I continue to get interesting stuff in my inbox as a result of having written posts years ago. Writing your comment up as a blog post will almost certainly provide more value to you, and if it gets posted to HN, it will probably provide no less value to HN.

    Steve Yegge has [a pretty list of reasons why you should blog](https://sites.google.com/site/steveyegge2/you-should-write-blogs) that I won’t recapitulate here. And if you’re writing substantial comments on HN, you’re already doing basically everything you’d need to do to write a blog except that you’re putting the text into a little box on HN instead of into a static site generator or some hosted blogging service. BTW, I’m not just saying this for your benefit: my selfish reason for writing this appeal is that I really want to read the Nathan Kurz blog on low-level optimizations, the Jonathan Tang blog on what it’s like to work at startups vs. big companies, etc.

    [\[return\]](https://danluu.com/hn-comments/#fnref:B)