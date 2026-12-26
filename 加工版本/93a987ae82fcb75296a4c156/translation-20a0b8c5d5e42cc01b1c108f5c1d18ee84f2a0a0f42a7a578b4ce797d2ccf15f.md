人们普遍认为，任何 software 都可能因 backdoor 而被 compromised。著名的例子包括 [Sony/BMG installer](http://en.wikipedia.org/wiki/Sony_BMG_copy_protection_rootkit_scandal)，它有 built-in backdoor，让 Sony 能阻止 users copying CD，同时也让 malicious third-parties 能 take over 任何 installed 了该 software 的 machine；[Samsung Galaxy](http://redmine.replicant.us/projects/replicant/wiki/SamsungGalaxyBackdoor)，它有一个 backdoor，让 modem 能 access device 的 filesystem，同时也让任何 running [fake base station 的人都能 access device 上的 files](https://www.youtube.com/watch?v=RXqQioV_bpo)；[Lotus Notes](http://www.cypherspace.org/adam/hacks/lotus-nsa-key.html)，它有一个 backdoor，让 encryption 能被 defeated；以及 [Lenovo laptops](https://forums.lenovo.com/t5/Lenovo-P-Y-and-Z-series/Lenovo-Pre-instaling-adware-spam-Superfish-powerd-by/td-p/1726839)，为了 push ads，它们将所有 web traffic 都 pushed 经过一个 proxy（包括 HTTPS，通过一个 trusted root certificate），这让任何持有正确 key（它被 distributed 到每一台 laptop 上）的人都能 intercept HTTPS traffic。

尽管人们已在 [FPGAs](http://www.cl.cam.ac.uk/~sps32/sec_news.html#Assurance) 和 [networking gear](https://github.com/elvanderb/TCP-32764) 中发现 backdoors，但每当有人提出 CPU backdoors 的可能性时，仍经常有人声称这是 [impossible](https://news.ycombinator.com/item?id=6147767) 的。我不会声称 CPU backdoors 存在，但我会声称，只要你拥有适当的 access，implementation 就很容易。

假设你想 make 一个 backdoor。你会怎么做？这涉及三个部分：一个 backdoored CPU 能做什么，backdoor 可以如何被 accessed，以及 install 这个 backdoor 需要什么样的 compromise？

先从第一项说起，backdoor 会做什么？可能性很多。最简单的是允许 privilege escalation：让 CPU [transition from ring3 to ring0 or SMM](http://en.wikipedia.org/wiki/Protection_ring)，赋予 running process 以 kernel-level privileges。由于执行这一操作的是 CPU，因此它可以 punch through hardware 和 software virtualization。你还可以做很多 subtler 或更 invasive 的事情，但 privilege escalation 既足够 simple，又足够 powerful，所以我不打算讨论其他选项。

既然你已经知道想让 backdoor 做什么，那么它该如何被 triggered？理想情况下，人们在寻找 backdoors 时，不会偶然遇到它，甚至通过 brute force 也不会遇到。即便有这一限制，可能的 triggers 的 state space 仍然非常 huge。

我们来看一个具体的 instruction，`fyl2x`[1](https://danluu.com/cpu-backdoors/#fn:I)。在 normal operation 下，它 takes 两个 floating point registers 作为 input，这给了你 `2*80=160` bits 来 hide 一个 trigger。如果你根据一组特定的 pair of values 来 trigger 这个 backdoor，那么它大概就不会被 random discovery 发现。如果你真的担心有人偶然发现 backdoor，或者对一个 suspected backdoor 进行 brute forcing，你可以 check 不止那两个 normal input registers（毕竟，你拥有 CPU 的 control）。

这个 trigger 很好，也很 simple，但缺点在于，hitting 这个 trigger 大概需要 executing native code，因为你不太可能让 chrome 或 Firefox emit 一个 `fyl2x` instruction。你可以尝试通过另一种方式绕过这一点：根据一个你很容易让 JavaScript engine emit 的 instruction 来 triggering（例如一个 `fadd`）。问题在于，如果你 patch 一个 add instruction，并给它添加一些 checks，它就会变得明显 slower（不过，如果你能 edit hardware，应该就能做到没有 overhead）。也许可以通过 patching 一个 [rep string](http://www.csc.depauw.edu/~bhoward/asmtut/asmtut7.html) instruction，做一些操作来 set up 适当的“key”，随后进行 block copy，或者也许进行 `idiv`，从而创建一种 hard to detect、又能通过 JavaScript triggerable 的东西。另一种办法是，如果你设法获得了一份 design，你大概可以想出办法，利用 debug logic triggers[2](https://danluu.com/cpu-backdoors/#fn:D) 或 performance counters，在某些 arbitrary JavaScript 被 run 时 set off 一个 backdoor。

好了，现在你有了一个 backdoor。你要如何 insert 这个 backdoor？在 software 中，你会 edit source 或 [binary](https://danluu.com/edit-binary/)。在 hardware 中，如果你能 access source，就可以像在 software 中一样轻松地 edit 它。hardware 中相当于 recompiling source 的操作，也就是 creating physical chips，有着极高的 fixed costs；如果你想让自己的 changes 进入 source，就需要要么 compromise design[3](https://danluu.com/cpu-backdoors/#fn:A)，在所有东西被送去 manufactured 之前 insert 你的 edits，要么 compromise manufacturing process，在最后一刻悄悄加入你的 edits[4](https://danluu.com/cpu-backdoors/#fn:E)。

如果这听起来太难，你可以尝试 compromising patch mechanism。如今大多数 CPUs 都有 built-in patch mechanism，以便事后进行 bug fixes。你正在使用的 CPU 很可能已经被 patched，也许从第一天起就是如此，也许是作为 firmware update 的一部分。你的 CPU 的 patch mechanism 的细节是严守的秘密。CPU 很可能有一个 public key 被 etched 在其中，而且它只会 accept 经过正确 private key signed 的 patch。

这真的正在发生吗？我不知道。有可能正在发生吗？绝对有。可能性有多大？嗯，主要挑战是 non-technical 的，所以这件事不适合问我。如果非要我猜，我会说没有，哪怕仅仅是因为 [subverting other equipment 很容易](https://github.com/elvanderb/TCP-32764)。

我还没有讨论如何 make 一个 hard to detect 的 backdoor，即便有人能 access 你用来 trigger backdoor 的 software，也很难 detect 它。这更难，不过，一旦 chips 开始带有 built-in [TPMs](http://en.wikipedia.org/wiki/Trusted_Platform_Module)，应该就有可能做到。

**如果你喜欢这篇文章，你大概也会喜欢[这篇关于 CPU bugs 的文章](https://danluu.com/cpu-bugs/)，也可能会对[这篇介绍过去 35 年间新的 CPU features 的文章](https://danluu.com/new-cpu-features/)感兴趣。**

#### 更新

更多讨论请参见[这条 twitter thread](https://twitter.com/danluu/status/562962211782815746)，其中一部分已在下文作 summary。

由于评论太多，我不会逐一署名，但这里汇总了 @hackerfantastic、Arrigo Triulzi、David Kanter、@solardiz、@4Dgifts、Alfredo Ortega、Marsh Ray 和 Russ Cox 的评论。当然，错误由我自己负责。

[AMD 的 K7 和 K8 的 microcode patch mechanisms 曾被 compromised](http://www.realworldtech.com/forum/?threadid=35566&curpostid=35566)，使得本文提到的那类 attacks 成为可能。原来，AMD 既没有 encrypt updates，也没有用 checksum 来 validate 它们，因此你可以轻易 modify updates，直到得到一个能实现你所需功能的 update。

[这里有一个为演示而 created 的 backdoor 的 example](http://es.slideshare.net/ortegaalfredo/deep-submicronbackdoorsortegasyscan2014slides)，作者是 Alfredo Ortega。

对于没有 hardware 背景的人，[这个关于如何用 VHDL 来 implement 一个 CPU 的演讲很不错，而且其中有一节讲述如何 implement 一个 backdoor](http://media.ccc.de/browse/congress/2013/30C3_-_5443_-_en_-_saal_g_-_201312281830_-_introduction_to_processor_design_-_byterazor.html#video)。

能否通过 providing bad random results 来 backdoor RDRAND？可以。我在本文初稿中提到过这一点，但后来删掉了，因为我的印象是，人们并不 trust RDRAND，而且会将这些 results 与其他 sources of entropy 进行 mix。这并不会使 backdoor 变得 useless，但会显著 reduces 它的 value。

能否 store 和 dump AES-NI keys？要在 chip 上偷偷加入 flash memory 而不被任何人注意到，大概是 infeasible 的，但现代 chips 具有 logic analyzer facilities，可以让你 store 和 dump data。不过，对它们的 access 要通过某种 secret mechanism，而且甚至要如何 get access to 能让你 reverse engineer 它们的 operation 的 binaries，也并不清楚。这与 K8 reverse engineering 形成鲜明对比；后者之所以可能，是因为 microcode patches 会被 included 在 firmware updates 中。

可以 check instruction prefixes 来寻找 trigger。x86 允许你在 instructions 上放置 redundant（甚至 contradictory）的 instruction prefixes。哪些 prefixes 会被 used 是 well defined 的，因此你可以按需 add 任意数量的 prefixes，而不会造成问题（最多达到 prefix length limit）。这里的问题是：用 microcode patch 来实现这一点而不 sacrificing performance，大概很困难；prefixes 的有限数量和 length limit 意味着，如果你不跨 multiple instructions 来 track state，你的 effective key size 就会 relatively small；而且你只能用 native code 来 generate 这个 trigger。

据大家所知，这一切都还是 speculative，而且没有人见过实际的 CPU backdoor 在 in the wild 被 used。

#### 致谢

感谢 Leah Hanson 提供大量评论，感谢 Aleksey Shipilev 和 Joe Wilder 提供建议与更正，也感谢上文链接的 twitter discussion 中的众多参与者。另外，感谢 Markus Siemens 注意到某些 RSS readers 中的一个 bug 正在造成问题，并提供了 workaround。这其实并不是本文特有的问题，只不过恰好在这里被提了出来。

* * *

1.  这个 instruction 的选择有些 arbitrary，但并非完全如此。你大概会希望选择一个既 slow 又 microcoded 的 instruction，以便用 microcode patch 轻松 patch 它，而不造成巨大的 performance hit。本 footnote 的其余部分讨论一个 instruction 是 microcoded 意味着什么。这部分相当长，也不在本文的 critical path 上，因此你可能想跳过它。

    microcoded instruction 与 implemented in hardware 的 instruction 之间的 distinction，本身也有些 arbitrary。CPUs 有一套它们 implement 的 instruction set，你可以把它看作 public API。在 Internally，它们可以 execute 一套不同的 instruction set，你可以把它看作 private API。

    在现代 Intel chips 上，会 turn into 四个（或更少）uops（private API calls）的 instructions，由 decoder 直接 translated 成 uops。会 result in 更多 uops（从五个到数百个，甚至可能数千个）的 Instructions，则通过 microcode engine 来 decoded；这个 engine 从 CPU 上的一小块 ROM 或 RAM 中 reads uops。为什么是四个而不是五个？这是一些 tradeoffs 的结果，而不是什么 fundamental truth。这方面的 terminology 并未 standardized，但我认识的人会说：如果一个 instruction 的 decode 由 microcode engine 来 handled，那么它就是“microcoded”；如果其 decode 由 standard decoder 来 handled，那么它就是“implemented in hardware”。microcode engine 有点像一个独立的 CPU，因为它必须能够 handle 这样的事情：从并非 architecturally visible 的 temporary registers 中 reading 和 writing；为那些需要的不只是几个 registers 的 scratch space 的 instructions，从 internal RAM 中 reading 和 writing；以及会 change microcode engine 所 fetches 和 decodes 的 microcode 的 conditional microcode branches，等等。

    Implementation details 各不相同（而且往往是 secret）。但无论 implementation 如何，你都可以把 microcode engine 看作这样一种东西：当 CPU starts up 时，它用 microcode 来 loads 一块 RAM，随后从这块 RAM 中 fetches 和 decodes microcoded instructions。通过 microcode patch 来 changing 在 boot 时 loaded 的内容，就能轻松 modify 将被 executed 的 microcode。

    为了在 debugging 时获得更快的 turnaround，Intel 也有一种 mechanism，能让他们 force non-microcoded instructions 从 microcode RAM 中 execute，以便用 microcode patch 对其进行 patched；这种说法介于 plausible 与 likely 之间。不过，即使并非如此，compromising microcode patch mechanism 并 modifying 单个 microcoded instruction，也应该足以 install 一个 backdoor。

    [\[返回\]](https://danluu.com/cpu-backdoors/#fnref:I)
2.  这些大多没有 publicly documented，但你可以从 [Intel Technology Journal, Volume 4, Issue 3](http://click.intel.com/the-tick-tock-beat-of-microprocessor-development-at-intel.html) 的第 128 页开始，获得一份 high-level overview，了解 Intel 在几代之前将哪些 debug triggers building into 其 chips。[\[返回\]](https://danluu.com/cpu-backdoors/#fnref:D)
3.  过去几年里，人们一直在争论大型企业是否已被 compromised，以及这种事究竟是否可能。在冷战期间，各方的政府机构都曾在不同层面被 compromised，而且持续了很长时间，尽管它们能采用当今任何企业都无法使用的 countermeasures（不雇用外国公民、“enhanced interrogation techniques”等）。我不确定我们是否终有一天能知道企业是否正在被 compromised，但 compromise 当今的企业，肯定比冷战期间 compromise 政府机构更容易，而后者当时完全做得到。与冷战期间做过的事情相比，将一家公司 Compromising 到足以拿到 microcode patch 的 key，实在是 trivial。[\[返回\]](https://danluu.com/cpu-backdoors/#fnref:A)
4.  这又是一条讨论细枝末节的超长 footnote！具体来说，它讨论的是 manufacturing process。你可能想跳过它！如果不跳过，可别说我没提醒你。

    原来，在 manufacturing 全部完成之前 editing chips 是 relatively easy 的，而且这是 by design。要解释原因，我们得看看 chips 是如何 made 的。

    ![Intel chip 的 Cross section，22nm process（英特尔芯片横截面，22nm 制程）](https://danluu.com/images/cpu-backdoors/intel_22nm.webp)

    当你查看一个 [chip 的 cross-section](http://www.intel.com/content/dam/www/public/us/en/documents/presentation/silicon-technology-leadership-presentation.pdf) 时，会看到 silicon gates 位于底部，forming 像 [nand gates](http://www.nand2tetris.org/) 这样的 logical primitives，上面则是一系列 metal layers（标为 M1 至 M8），forming 用来 connect 不同 gates 的 wires。manufacturing process 的一个 cartoon model 是：chips 从下往上 built，一次一层；每一 layer 都先通过 depositing 某种 material，再用 mask 将其中一部分 etching 掉而 created，这个 process 类似于 [lithographic printing](http://en.wikipedia.org/wiki/Lithography)。non-cartoon version 涉及大量 complexity——[Todd Fernendez 估计，create “M1”下方的 layers 大约需要 500 个 steps](https://www.youtube.com/watch?v=NGFhc8R_uO4)。此外，所需的 precision level 高到这样的程度：用于 etch 的 light 会给 equipment 造成足够的 wear，以致设备 wears out。你平时大概不会想到，lenses 会因为 light 从中 passing through 而 wearing out，但在 make 一个 transistor 所需的数百个 steps 中，每个 step 都要求这样的 precision level，这就是个严重的问题。如果这让你惊讶，那你并不是唯一一个。90 年代的一份 [ITRS roadmap](http://www.itrs.net/) predicted，到 2016 年，我们会在 9nm process（smaller 越好）上达到接近 30GHz（higher 越好），chips consuming 接近 300 watts。实际情况却是，5 GHz 就被认为相当 fast 了，而除了 Intel，任何厂商若能在 2016 年初之前在 14nm process 上实现 high-yield production，就算幸运了。Making chips 比任何人原先猜想的都更难。

    一个现代 chip 有足够多的 layers，以至于从头到尾 make 一个大约需要三个月。这使 bugs 成为非常糟糕的消息，因为一个需要 change 某个 bottom layers 的 bug fix，要花三个月才能 manufacture。为了 reduce bug fixes 的 turnaround time，通常会在 silicon 各处 scatter unused logic gates，以便只需 edit 靠近顶部的少数几个 layers 就能完成小规模 bug fixes。由于 chips 是通过 manufacturing line process 来 made 的，因此在任意时刻，都有一批批 partially complete chips。如果你只需 edit 顶部的某一个 metal layers，就能将这项 edit apply 到 partially finished chip 上，把 turnaround time 从数月缩短到数周。

    由于 chips 在 designed 时就允许轻松 edits，因此在 chip 被 manufactured 之前能 access 其 design 的人（例如 manufacturer），可以通过 relatively small edits 来 make major changes。我猜，如果你对一家大型 CPU 公司的任何人说这番话，他们都会告诉你，不可能在不被他们注意到的情况下做到这一点，因为这会在 characterization 中，或在他们试图 find speed paths 等类似过程中被 caught。希望如此，但[实际的 hardware devices 已经带着 backdoors shipped](http://www.cl.cam.ac.uk/~sps32/sec_news.html#Assurance)，要么没人注意到，要么他们就是同谋。

    [\[返回\]](https://danluu.com/cpu-backdoors/#fnref:E)