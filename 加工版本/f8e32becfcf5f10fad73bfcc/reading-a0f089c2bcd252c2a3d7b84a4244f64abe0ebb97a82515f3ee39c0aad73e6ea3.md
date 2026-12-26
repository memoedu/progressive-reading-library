# 终端延迟｜Terminal latency

---

## 正文

有[一个很棒的 2012 年 MSR demo，展示了 latency 对使用 tablet 的体验的影响](https://www.youtube.com/watch?v=vOvQCPLkPt4)。如果你不想看那段三分钟的视频，简单来说，他们制作了一个 device，能够 simulate arbitrary latencies，最低可达一 millisecond 的几分之一。在 consumer tablets 常见的 100ms（1/10 秒）下，体验很糟糕。在 10ms（1/100 秒）下，latency 是 noticeable 的，但体验还可以；而在 < 1ms 下，体验很好，与纸笔一样好。如果你想亲自体验一下简化版的对比，可以随便找一台配有 stylus 的 Android tablet，与配有 Apple stylus 的当代 iPad Pro 试着比较一下。Apple device 的 end-to-end latency 远高于 10ms，但差别依然相当明显 -- 已经足以让我确实愿意用新的 iPad Pro 记笔记或 draw diagrams，而我觉得 Android tablets 作为纸笔的替代品实在令人难以忍受。

如果你试用具有不同 latencies 的 VR headsets，也能体会到类似的情况。[20ms 感觉不错，50ms 感觉 laggy，而 150ms 感觉令人难以忍受](http://oculusrift-blog.com/john-carmacks-message-of-latency/682/)。

奇怪的是，我很少听到有人抱怨 keyboard 和 mouse input 很 slow。一个原因可能是 keyboard 和 mouse input 很 quick，而且 inputs 几乎能 instantaneously 被 reflected，但我不认为事实如此。人们经常告诉我事实如此，但我认为恰恰相反。认为 computers 对 input 的 respond 很 quickly，快到人类无法察觉 latency，这是我从 professional programmers 那里听到的最常见的 performance-related fallacy。

当人们在普通的 computer setups 上 measure games 的实际 end-to-end latency 时，通常会发现 latencies 处于 [100ms](http://renderingpipeline.com/2013/09/measuring-input-latency/) 的 [range](https://www.youtube.com/watch?v=GxaEJY-zd_4&index=5&list=PLfOoCUS0PSkXVGjhB63KMDTOT5sJ0vWy8&t=187s)。

如果我们看看 [Robert Menzel 对一个 game 的 end-to-end pipeline 所作的 breakdown](http://renderingpipeline.com/2013/09/measuring-input-latency/)，就不难理解为什么我们预期会看到 100+ ms 的 latency：

-   ~2 msec（mouse）
-   8 msec（我们等待 input 被 game 进行 processed 的 average time）
-   16.6（game simulation）
-   16.6（rendering code）
-   16.6（GPU 正在 rendering 前一个 frame，current frame 处于 cached 状态）
-   16.6（GPU rendering）
-   8（missing 该 vsync 的 average）
-   16.6（display 内部的 frame caching）
-   16.6（对 frame 进行 redrawing）
-   5（pixel switching）

注意，这里 assumes 使用 gaming mouse 和相当不错的 LCD；mouse 和 pixel switching 的 latency 明显更 slow 的情况很常见。

可以通过 tune 使其进入 40ms 的 range，但绝大多数 users 不会做这种 tuning；即使做了，距离 10ms 到 20ms 的 range 仍然很远，而 tablets 和 VR 到了这个 range 才开始让人真正感觉“对劲”。

Keypress-to-display measurements 大多是在 games 中进行的，因为 gamers 比大多数人更在意 latency，但我不认为大多数 applications 在 latency 方面与 games 有多大不同。虽然 games 每个 frame 所做的 work 往往比“典型的” applications 多得多，但它们也比“典型的” applications 得到了好得多的 optimized。Menzel 为 game 所作的 budgets 是 33ms，一半用于 game logic，一半用于 rendering。non-game applications 需要多少时间呢？Pavel Fatin 针对 text editors 进行了 measured，发现 latencies 的范围从[几 milliseconds 到几百 milliseconds](https://pavelfatin.com/typing-with-pleasure/) 不等；他是[用自己编写的一个 app 完成这项工作的，我们也可以用它来 measure 其他 applications 的 latency](https://github.com/pavelfatin/typometer)，它使用 [java.awt.Robot](https://docs.oracle.com/javase/7/docs/api/java/awt/Robot.html) 来 generate keypresses 并进行 screen captures。

就我个人而言，我想看看不同 terminals 和 shells 的 latency，原因有几个。首先，我的大部分时间都在 terminal 中度过，通常也在 terminal 中进行 editing，所以我感受到的 latency 至少包含 terminal 的 latency。其次，我看到被引用得最多的 terminal benchmark（至少多出 two orders of magnitude）是 terminal 能够 display output 的 rate，通常通过对一个 large file 进行 running `cat` 来 measured。这差不多是我能想到的最没用的 benchmark 了。我已经记不起上一次做的什么 task 会受限于我在 terminal 上将一个 file 进行 `cat` 到 `stdout` 的 speed（好吧，除非我在 emacs 中使用 eshell），也想不出这个 sub-measurement 对什么 task 有用。与之最接近而我又在意的，是我能对一个 command 进行 `^C` 的 speed，具体是在我不小心向 `stdout` 进行了过多 output 时；但正如稍后查看实际 measurements 时会看到的，terminal 将大量 input 进行 absorb 到 `stdout` 的能力，与它对 `^C` 的 responsiveness 只有 weakly related 的关系。我能将整整一页进行 scroll up 或 down 的 speed 听起来与之有关，但在实际 measurements 中，两者并不是 highly correlated 的（例如，emacs-eshell 在 scrolling 时很 quick，但在 sinking `stdout` 时 extremely slow）。我在意的另一件事是 latency，但知道某个 terminal 有很 high 的 `stdout` throughput，几乎不能告诉我任何有关其 latency 的信息。

让我们看看一些不同的 terminals，看看是否有 terminals 添加的 latency 足以让我们预期这种差别会是 noticeable 的。如果在我的 laptop 上 measure 从 keypress 到 internal screen capture 的 latency，就会看到不同 terminals 的以下 latencies

![terminal tail latency 的图](https://danluu.com/images/term-latency/idle-terminal-latency.svg) ![terminal tail latency 的图](https://danluu.com/images/term-latency/loaded-terminal-latency.svg)

这些 graphs 展示了每个 terminal 的 latencies 的 distribution。y-axis 表示以 milliseconds 为单位的 latency。x-axis 是 percentile（例如，50 意思是代表 50%-ile keypress，也就是 median keypress）。除非另有说明，Measurements 都是在 macOS 上进行的。左边的 graph 对应 machine 处于 idle 时的情况，右边的 graph 对应 under load 时的情况。如果只看 median latencies，有些 setups 看起来还不算太糟 -- terminal.app 和 emacs-eshell 在 unloaded 时大约为 5ms，小到许多人不会察觉。但大多数 terminals（st、alacritty、hyper 和 iterm2）即使在 machine 处于 idle 时，也已经处在[你可能预期人们会](https://pdfs.semanticscholar.org/386a/15fd85c162b8e4ebb6023acdce9df2bd43ee.pdf)[察觉 additional latency](http://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf) 的 range 中。如果看看 machine 处于 idle 时的 tail，比如 99.9%-ile latency，那么按照有关 user interaction 的 studies，每个 terminal 都进入了 additional latency 应该是 perceptible 的 range。作为参考，有些 terminals 从 internally generated keypress 到 GPU memory 的过程，比[从 Boston 向 Seattle send 一个 packet _再返回_所需的时间](http://ipnetwork.bgtmo.ip.att.net/pws/network_delay.html)还要 slow，后者约为 70ms。

所有 measurements 都是在每次仅有一个 terminal 接收 input、电池满电且使用 A/C power 的情况下进行的。loaded measurements 是在 compiling Rust 时进行的（与之前一样，电池满电且使用 A/C power；为了使 measurements 具有 reproducible 的性质，在 downloading 所有 dependencies 后，每次 measurement 都在 Rust 的 clean build 开始 15s 后开始，各次 runs 之间留出足够时间，以避免各次 runs 之间的 thermal throttling interference）。

如果看看 median loaded latencies，除了 emacs-term，大多数 terminals 相比 idle 时并没有差很多。但当我们查看 tail measurements，例如 90%-ile 或 99.9%-ile measurements 时，每个 terminal 都会变得 slow 得多。在 macOS 和 Linux 之间进行 Switching 会带来一些差别，但不同 terminals 的差别各不相同。

这些 measurements 远远不是 worst case（如果在电池电量低时使用电池供电，并等到 compile 进行了 10 分钟，以加剧 thermal throttling，就很容易看到数百 ms 的 latencies），但即便如此，每个 terminal 都有应该能被 observable 的 tail latency。另外，别忘了，这仅仅是 total end-to-end latency 的一部分。

为什么人们不像抱怨 stylus-to-display latency 或 VR latency 那样抱怨 keyboard-to-display latency 呢？我的 theory 是，对于 VR 和 tablets，人们都有大量使用低得多的 latency 的 application 的经验。对于 tablets，这个“application”就是纸笔；对于 VR，这个“application”就是不戴 VR headset 时转动头部。但所有 application 的 input-to-display latency 都如此糟糕，以至于大多数人本来就预期会有糟糕的 latency。

另一种 theory 可能是，keyboard 和 mouse input 与 tablet input 存在 fundamentally different 的特性，使得 latency 较不 noticeable。即使没有任何 data，我也会觉得这种说法难以置信，因为当我以增加几十 milliseconds 的 extra latency 的方式 access 一个 remote terminal 时，我会觉得 typing 明显是 laggy 的。而事实证明，当对 extra latency 进行 A/B tested 时，[人们能够而且确实会察觉我们这里讨论的 range 内的 latency](http://forums.blurbusters.com/viewtopic.php?f=10&t=1134)。

为了能够将最常用的 benchmark（stdout 的 throughput）与 latency 作 compare，让我们 measure 不同 terminals 能多快地 sink stdout 上的 input：

| terminal（终端） | stdout  
(MB/s) | idle50  
(ms) | load50  
(ms) | idle99.9  
(ms) | load99.9  
(ms) | mem  
(MB) | ^C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| alacritty | 39 | 31 | 28 | 36 | 56 | 18 | ok |
| terminal.app | 20 | 6 | 13 | 25 | 30 | 45 | ok |
| st | 14 | 25 | 27 | 63 | 111 | 2 | ok |
| alacritty tmux | 14 |
| terminal.app tmux | 13 |
| iterm2 | 11 | 44 | 45 | 60 | 81 | 24 | ok |
| hyper | 11 | 32 | 31 | 49 | 53 | 178 | fail |
| emacs-eshell | 0.05 | 5 | 13 | 17 | 32 | 30 | fail |
| emacs-term | 0.03 | 13 | 30 | 28 | 49 | 30 | ok |

terminal 能够 sink `stdout` 的 rate 与其 latency 之间的 relationship 是 non-obvious 的。就此而言，terminal 能够 sink `stdout` 的 rate 与它看起来有多快之间的 relationship 也是 non-obvious 的。在这次 test 中，terminal.app 看起来很 slow。不断 scrolls 过去的 text 跳动得很厉害，就像 screen 很少进行 updating 一样。此外，hyper 和 emacs-term 在这次 test 中都出现了问题。Emacs-term 实在跟不上 output，test 完成后，display 还需要几秒钟才能完成 updating（显示已 output 多少 lines 的 status bar 看起来是最新的，所以在 test 结束前它就已经完成了 incrementing）。Hyper 落后得更远，在 flickering 几次后，几乎就不再 update screen 了。`Hyper Helper` process 被固定在 100% CPU 大约两分钟，而且这整段时间内 terminal 都完全处于 unresponsive 状态。

Alacritty 是配合 tmux 进行 tested 的，因为 alacritty 不支持 scrolling back up，而且 docs 指出，如果你希望能够 scroll up，就应该使用 tmux。为了多一个参考，terminal.app 也配合 tmux 进行了 tested。对于大多数 terminals，tmux 似乎不会 reduce `stdout` speed，但 alacritty 和 terminal.app 足够 fast，实际上会受限于 tmux 的 speed。

严格来说，Emacs-eshell 不是 terminal，但我也 tested 了 eshell，因为对于某些 use cases，它可以用作 terminal alternative。Emacs 无论配合 eshell 还是 term，实际上都 slow 到了让我在意它能够 sink `stdout` 的 speed 的程度。过去使用 eshell 或 term 时，我发现，如果 run 一个向 `stdout` 或 `stderr` 进行 verbose logging 的 command，有时就得等待几千 lines 的 text 进行 scroll 过去。由于这种情况很少发生，对我来说其实不是什么大事，除非它 slow 到让我在这种情况发生时最终要等半秒或一秒，而其他 terminal 都没有 slow 到让这一点变得重要的程度。

相反，我 type individual characters 的频率足够高，因此我会注意到 tail latency。假设我以 120wpm 的速度 type，由此产生每分钟 600 characters，也就是每秒 10 characters 的 input。那么，我预计每 100 秒就会遇到一次 99.9% tail（1000 次中的 1 次）！

不管怎样，我更在意的 `cat` “benchmark”是：当我意外 run 了一个向 screen outputs 数百万 lines 而非数千 lines 的 command 时，我能否对一个 process 进行 `^C`。对于这个 benchmark，除了 hyper 和 emacs-eshell，每个 terminal 都表现良好；这两者都 hung 了至少十分钟（十分钟后，我 killed 了每个 process，而没有继续等待 terminal 赶上）。

table 中也列出了 startup 时的 Memory usage，供参考，因为这是我看到人们用来 benchmark terminals 的另一项 measurement。虽然我觉得 terminals 在 startup 时能 use 40MB 有点荒唐，但就连我正在用的那台别人转给我的、已有三年机龄的 laptop，也有 16GB 的 RAM，因此把这 40MB 压缩到 2MB，并不会对 user experience 产生任何可察觉的影响。嘿，就连我们最近买的那台 \$300 的 chromebook，都有 16GB 的 RAM。

### 结论（Conclusion）

大多数 terminals 的 latency 已经高到这样的程度：如果 terminals 更多地关注 latency，少一些关注其他 features 或 performance 的其他方面，user experience 就能够得到 improved。然而，当我搜索 terminal benchmarks 时，我发现 terminal authors 即使做 benchmark，也是在 [benchmark 其 speed](https://github.com/jwilm/alacritty/issues/289)，即 [sinking stdout](https://github.com/jwilm/alacritty/issues/205) 的 speed，或者 startup 时的 memory usage。这很遗憾，因为大多数“low performance”的 terminals 已经能以超过人类跟得上的速度许多 orders of magnitude 的速度 sink `stdout`，因此，进一步 optimizing `stdout` throughput 对大多数 users 的实际 user experience 影响相对较小。reducing memory usage 也是如此，毕竟一个 idle terminal 所 use 的 memory，仅占我那台老旧、如今已相当 low-end 的 laptop 的 memory 的 0.01%。

如果你参与 terminal 的开发，或许可以考虑相对多做一些 latency 和 interactivity（例如，对 `^C` 的 responsiveness）optimization，相对少做一些 throughput 和 idle memory usage optimization。

_更新：作为对这篇文章的回应，[alacritty 的作者 explains 了 alacritty 的 latency 来自哪里，并 describes 了 alacritty 可以如何 reduce 它的 latency](https://github.com/jwilm/alacritty/issues/673)_

### 附录：negative results

Tmux 与 latency：我尝试了 tmux 和各种 terminals，发现 differences 都在 measurement noise 的 range 内。

Shells 与 latency：我尝试了多个 shells，发现即使在 quickest terminal 中，shells 之间的 difference 也在 measurement noise 的 range 内。用我当时的 setup 来 test Powershell 有些麻烦，因为它不能正确地 handle colors（第一个 typed character 会以 terminal 所 specified 的 color 显示，但其他 characters 无论 setting 如何都是 yellow，[这似乎是一个 open issue](https://github.com/lzybkr/PSReadLine/issues/472)），这干扰了我所使用的 image recognition setup。[Powershell 也不能 consistently 将 cursor 放在它应该在的位置](https://www.youtube.com/watch?v=cz5Hczlzvio)——它会在一条 line 内随机跳动，这也干扰了我所使用的 image recognition setup。然而，尽管 powershell 存在其他问题，它的 performance 与其他 shells 相当。

Shells 与 stdout throughput：与上面一样，不同 shells 之间的 speed difference 在 measurement noise 的 range 内。

Single-line 与 multiline text 及 throughput：虽然有些 text editors 遇到 extremely long lines 会 bog down，但当我把一个 large file 塞进 terminal 时，无论这个 file 全部只有一条 line，还是每 80 characters 就 line broken，throughput 都差不多。

Head of line blocking / coordinated omission：我以每秒 10.3 characters 的 input rate ran 了这些 tests。但事实证明，这并不十分重要；在人类能够达到的 input rates 下，latencies 与每 10.3 秒进行一次 input 时相当接近。确实可能 overwhelm 一个 terminal，而在 high input rates 下，hyper 最先开始 falling over，但要使 tail latency 恶化，所需的 speed 已经超过了我所知的任何人能够 type 的 rate。

### 附录：experimental setup

所有 tests 都是在一台 dual core 2.6GHz 13” Mid-2014 Macbook pro 上完成的。这台 machine 有 16GB 的 RAM 和一个 2560x1600 screen。OS X version 为 10.12.5。部分 tests 在 Linux（Lubuntu 16.04）中完成，以比较 macOS 与 Linux。每次 latency measurements 都用了 10k keypresses。

Latency measurements 使用 `.` key 完成，而 throughput 使用 default `base32` output 测得，这些 output 全是 plain ASCII text。George King 指出，不同种类的 text 可以改变 output speed：

> 我注意到，Terminal.app 在 outputting non-latin unicode ranges 时会 slows dramatically。我知道有三件事可能导致这一点：必须 load 不同的 font pages，必须 parse BMP 之外的 code points，以及 wide characters。
> 
> 第一件事大概归结为一个非常复杂的混合：font glyphs 的 lazy loading、font fallback calculations，以及 glyph pages 的 caching，或者不管它具体是如何运作的。
> 
> 第二件事有些推测成分，但我敢打赌，Terminal.app uses Cocoa 的 UTF16-based NSString，而当 code points 在 BMP 之上时，由于 surrogate pairs，它几乎肯定会 hits a slow path。

在 running tests 之前，Terminals 都被 fullscreened。这会 affects test results，而 resizing terminal windows 确实能够且实际会 significantly change performance（例如，在其他一切保持 constant 的情况下，通过 changing window size，就可能让 hyper 比 iterm2 更 slower）。macOS 上的 st 作为 X client 在 XQuartz 下 running。为了看看 XQuartz 是否 inherently slow，我尝试了 [runes](https://github.com/doy/runes/)，这是另一个 uses XQuartz 的“native” Linux terminal；runes 的 tail latency 比 st 和 iterm2 好得多。

“idle” latency tests 是在刚刚 rebooted 的 machine 上完成的。所有 terminals 都在 running，但每次只向一个 terminal fed input。

“loaded” latency tests 是在 rust 于 background 中 compiling 时完成的，时间为 compilation 开始后的 15s。

Terminal bandwidth tests 的做法是，先用以下内容 creating 一个 large、pseudo-random 的 text file

```
timeout 64 sh -c 'cat /dev/urandom | base32 > junk.txt'
```

然后 running

```
timeout 8 sh -c 'cat junk.txt | tee junk.term_name'
```

我没有 test Terminator 和 urxvt，因为在 mac 上 install 它们并非完全轻而易举，而我不想为了让它们 work 而折腾。Terminator 很容易 build from source，但它在 startup 时 hung 了，没能到达 shell prompt。Urxvt 通过 brew installed，但它的一个 dependencies（也是通过 brew installed 的）version 不对，导致它无法 starting。

感谢 Kamal Marhubi、Leah Hanson、Wesley Aptekar-Cassels、David Albert、Vaibhav Sagar、Indradhanush Gupta、Rudi Chen、Laura Lindzey、Ahmad Jarara、George King、Tim Dierks、Nikith Naide、Veit Heller 和 Nick Bergson-Shilcock 提供的评论、指正与讨论。

---

## 原文

There’s [a great MSR demo from 2012 that shows the effect of latency on the experience of using a tablet](https://www.youtube.com/watch?v=vOvQCPLkPt4). If you don’t want to watch the three minute video, they basically created a device which could simulate arbitrary latencies down to a fraction of a millisecond. At 100ms (1/10th of a second), which is typical of consumer tablets, the experience is terrible. At 10ms (1/100th of a second), the latency is noticeable, but the experience is ok, and at < 1ms the experience is great, as good as pen and paper. If you want to see a mini version of this for yourself, you can try a random Android tablet with a stylus vs. the current generation iPad Pro with the Apple stylus. The Apple device has well above 10ms end-to-end latency, but the difference is still quite dramatic -- it’s enough that I’ll actually use the new iPad Pro to take notes or draw diagrams, whereas I find Android tablets unbearable as a pen-and-paper replacement.

You can also see something similar if you try VR headsets with different latencies. [20ms feels fine, 50ms feels laggy, and 150ms feels unbearable](http://oculusrift-blog.com/john-carmacks-message-of-latency/682/).

Curiously, I rarely hear complaints about keyboard and mouse input being slow. One reason might be that keyboard and mouse input are quick and that inputs are reflected nearly instantaneously, but I don’t think that’s true. People often tell me that’s true, but I think it’s just the opposite. The idea that computers respond quickly to input, so quickly that humans can’t notice the latency, is the most common performance-related fallacy I hear from professional programmers.

When people measure actual end-to-end latency for games on normal computer setups, they usually find latencies in the [100ms](http://renderingpipeline.com/2013/09/measuring-input-latency/) [range](https://www.youtube.com/watch?v=GxaEJY-zd_4&index=5&list=PLfOoCUS0PSkXVGjhB63KMDTOT5sJ0vWy8&t=187s).

If we look at [Robert Menzel’s breakdown of the the end-to-end pipeline for a game](http://renderingpipeline.com/2013/09/measuring-input-latency/), it’s not hard to see why we expect to see 100+ ms of latency:

-   ~2 msec (mouse)
-   8 msec (average time we wait for the input to be processed by the game)
-   16.6 (game simulation)
-   16.6 (rendering code)
-   16.6 (GPU is rendering the previous frame, current frame is cached)
-   16.6 (GPU rendering)
-   8 (average for missing the vsync)
-   16.6 (frame caching inside of the display)
-   16.6 (redrawing the frame)
-   5 (pixel switching)

Note that this assumes a gaming mouse and a pretty decent LCD; it’s common to see substantially slower latency for the mouse and for pixel switching.

It’s possible to tune things to get into the 40ms range, but the vast majority of users don’t do that kind of tuning, and even if they do, that’s still quite far from the 10ms to 20ms range, where tablets and VR start to feel really “right”.

Keypress-to-display measurements are mostly done in games because gamers care more about latency than most people, but I don’t think that most applications are all that different from games in terms of latency. While games often do much more work per frame than “typical” applications, they’re also much better optimized than “typical” applications. Menzel budgets 33ms to the game, half for game logic and half for rendering. How much time do non-game applications take? Pavel Fatin measured this for text editors and found latencies ranging from [a few milliseconds to hundreds of milliseconds](https://pavelfatin.com/typing-with-pleasure/) and he did this [with an app he wrote that we can use to measure the latency of other applications](https://github.com/pavelfatin/typometer) that uses [java.awt.Robot](https://docs.oracle.com/javase/7/docs/api/java/awt/Robot.html) to generate keypresses and do screen captures.

Personally, I’d like to see the latency of different terminals and shells for a couple of reasons. First, I spend most of my time in a terminal and usually do editing in a terminal, so the latency I see is at least the latency of the terminal. Second, the most common terminal benchmark I see cited (by at least two orders of magnitude) is the rate at which a terminal can display output, often measured by running `cat` on a large file. This is pretty much as useless a benchmark as I can think of. I can’t recall the last task I did which was limited by the speed at which I can `cat` a file to `stdout` on my terminal (well, unless I’m using eshell in emacs), nor can I think of any task for which that sub-measurement is useful. The closest thing that I care about is the speed at which I can `^C` a command when I’ve accidentally output too much to `stdout`, but as we’ll see when we look at actual measurements, a terminal’s ability to absorb a lot of input to `stdout` is only weakly related to its responsiveness to `^C`. The speed at which I can scroll up or down an entire page sounds related, but in actual measurements the two are not highly correlated (e.g., emacs-eshell is quick at scrolling but extremely slow at sinking `stdout`). Another thing I care about is latency, but knowing that a particular terminal has high `stdout` throughput tells me little to nothing about its latency.

Let’s look at some different terminals to see if any terminals add enough latency that we’d expect the difference to be noticeable. If we measure the latency from keypress to internal screen capture on my laptop, we see the following latencies for different terminals

![Plot of terminal tail latency](https://danluu.com/images/term-latency/idle-terminal-latency.svg) ![Plot of terminal tail latency](https://danluu.com/images/term-latency/loaded-terminal-latency.svg)

These graphs show the distribution of latencies for each terminal. The y-axis has the latency in milliseconds. The x-axis is the percentile (e.g., 50 means represents 50%-ile keypress i.e., the median keypress). Measurements are with macOS unless otherwise stated. The graph on the left is when the machine is idle, and the graph on the right is under load. If we just look at median latencies, some setups don’t look too bad -- terminal.app and emacs-eshell are at roughly 5ms unloaded, small enough that many people wouldn’t notice. But most terminals (st, alacritty, hyper, and iterm2) are in the range [where you might expect people](https://pdfs.semanticscholar.org/386a/15fd85c162b8e4ebb6023acdce9df2bd43ee.pdf) to [notice the additional latency](http://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf) even when the machine is idle. If we look at the tail when the machine is idle, say the 99.9%-ile latency, every terminal gets into the range where the additional latency ought to be perceptible, according to studies on user interaction. For reference, the internally generated keypress to GPU memory trip for some terminals is slower than [the time it takes to send a packet from Boston to Seattle _and back_](http://ipnetwork.bgtmo.ip.att.net/pws/network_delay.html), about 70ms.

All measurements were done with input only happening on one terminal at a time, with full battery and running off of A/C power. The loaded measurements were done while compiling Rust (as before, with full battery and running off of A/C power, and in order to make the measurements reproducible, each measurement started 15s after a clean build of Rust after downloading all dependencies, with enough time between runs to avoid thermal throttling interference across runs).

If we look at median loaded latencies, other than emacs-term, most terminals don’t do much worse than at idle. But as we look at tail measurements, like 90%-ile or 99.9%-ile measurements, every terminal gets much slower. Switching between macOS and Linux makes some difference, but the difference is different for different terminals.

These measurements aren't anywhere near the worst case (if we run off of battery when the battery is low, and wait 10 minutes into the compile in order to exacerbate thermal throttling, it’s easy to see latencies that are multiple hundreds of ms) but even so, every terminal has tail latency that should be observable. Also, recall that this is only a fraction of the total end-to-end latency.

Why don’t people complain about keyboard-to-display latency the way they complain stylus-to-display latency or VR latency? My theory is that, for both VR and tablets, people have a lot of experience with a much lower latency application. For tablets, the “application” is pen-and-paper, and for VR, the “application” is turning your head without a VR headset on. But input-to-display latency is so bad for every application that most people just expect terrible latency.

An alternate theory might be that keyboard and mouse input are fundamentally different from tablet input in a way that makes latency less noticeable. Even without any data, I’d find that implausible because, when I access a remote terminal in a way that adds tens of milliseconds of extra latency, I find typing to be noticeably laggy. And it turns out that when extra latency is A/B tested, [people can and do notice latency in the range we’re discussing here](http://forums.blurbusters.com/viewtopic.php?f=10&t=1134).

Just so we can compare the most commonly used benchmark (throughput of stdout) to latency, let’s measure how quickly different terminals can sink input on stdout:

| terminal | stdout  
(MB/s) | idle50  
(ms) | load50  
(ms) | idle99.9  
(ms) | load99.9  
(ms) | mem  
(MB) | ^C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| alacritty | 39 | 31 | 28 | 36 | 56 | 18 | ok |
| terminal.app | 20 | 6 | 13 | 25 | 30 | 45 | ok |
| st | 14 | 25 | 27 | 63 | 111 | 2 | ok |
| alacritty tmux | 14 |
| terminal.app tmux | 13 |
| iterm2 | 11 | 44 | 45 | 60 | 81 | 24 | ok |
| hyper | 11 | 32 | 31 | 49 | 53 | 178 | fail |
| emacs-eshell | 0.05 | 5 | 13 | 17 | 32 | 30 | fail |
| emacs-term | 0.03 | 13 | 30 | 28 | 49 | 30 | ok |

The relationship between the rate that a terminal can sink `stdout` and its latency is non-obvious. For the matter, the relationship between the rate at which a terminal can sink `stdout` and how fast it looks is non-obvious. During this test, terminal.app looked very slow. The text that scrolls by jumps a lot, as if the screen is rarely updating. Also, hyper and emacs-term both had problems with this test. Emacs-term can’t really keep up with the output and it takes a few seconds for the display to finish updating after the test is complete (the status bar that shows how many lines have been output appears to be up to date, so it finishes incrementing before the test finishes). Hyper falls further behind and pretty much doesn’t update the screen after a flickering a couple of times. The `Hyper Helper` process gets pegged at 100% CPU for about two minutes and the terminal is totally unresponsive for that entire time.

Alacritty was tested with tmux because alacritty doesn’t support scrolling back up, and the docs indicate that you should use tmux if you want to be able to scroll up. Just to have another reference, terminal.app was also tested with tmux. For most terminals, tmux doesn’t appear to reduce `stdout` speed, but alacritty and terminal.app are fast enough that they’re actually limited by the speed of tmux.

Emacs-eshell is technically not a terminal, but I also tested eshell because it can be used as a terminal alternative for some use cases. Emacs, with both eshell and term, is actually slow enough that I care about the speed at which it can sink `stdout`. When I’ve used eshell or term in the past, I find that I sometimes have to wait for a few thousand lines of text to scroll by if I run a command with verbose logging to `stdout` or `stderr`. Since that happens very rarely, it’s not really a big deal to me unless it’s so slow that I end up waiting half a second or a second when it happens, and no other terminal is slow enough for that to matter.

Conversely, I type individual characters often enough that I’ll notice tail latency. Say I type at 120wpm and that results in 600 characters per minute, or 10 characters per second of input. Then I’d expect to see the 99.9% tail (1 in 1000) every 100 seconds!

Anyway, the `cat` “benchmark” that I care about more is whether or not I can `^C` a process when I’ve accidentally run a command that outputs millions of lines to the screen instead of thousands of lines. For that benchmark, every terminal is fine except for hyper and emacs-eshell, both of which hung for at least ten minutes (I killed each process after ten minutes, rather than waiting for the terminal to catch up).

Memory usage at startup is also included in the table for reference because that's the other measurement I see people benchmark terminals with. While I think that it's a bit absurd that terminals can use 40MB at startup, even the three year old hand-me-down laptop I'm using has 16GB of RAM, so squeezing that 40MB down to 2MB doesn't have any appreciable affect on user experience. Heck, even the $300 chromebook we recently got has 16GB of RAM.

### Conclusion

Most terminals have enough latency that the user experience could be improved if the terminals concentrated more on latency and less on other features or other aspects of performance. However, when I search for terminal benchmarks, I find that terminal authors, if they benchmark anything, [benchmark the speed of](https://github.com/jwilm/alacritty/issues/289) [sinking stdout](https://github.com/jwilm/alacritty/issues/205) or memory usage at startup. This is unfortunate because most “low performance” terminals can already sink `stdout` many orders of magnitude faster than humans can keep up with, so further optimizing `stdout` throughput has a relatively small impact on actual user experience for most users. Likewise for reducing memory usage when an idle terminal uses 0.01% of the memory on my old and now quite low-end laptop.

If you work on a terminal, perhaps consider relatively more latency and interactivity (e.g., responsiveness to `^C`) optimization and relatively less throughput and idle memory usage optimization.

_Update: In response to this post, [the author of alacritty explains where alacritty's latency comes from and describes how alacritty could reduce its latency](https://github.com/jwilm/alacritty/issues/673)_

### Appendix: negative results

Tmux and latency: I tried tmux and various terminals and found that the the differences were within the range of measurement noise.

Shells and latency: I tried a number of shells and found that, even in the quickest terminal, the difference between shells was within the range of measurement noise. Powershell was somewhat problematic to test with the setup I was using because it doesn’t handle colors correctly (the first character typed shows up with the color specified by the terminal, but other characters are yellow regardless of setting, [which appears to be an open issue](https://github.com/lzybkr/PSReadLine/issues/472)), which confused the image recognition setup I used. [Powershell also doesn’t consistently put the cursor where it should be](https://www.youtube.com/watch?v=cz5Hczlzvio) -- it jumps around randomly within a line, which also confused the image recognition setup I used. However, despite its other problems, powershell had comparable performance to other shells.

Shells and stdout throughput: As above, the speed difference between different shells was within the range of measurement noise.

Single-line vs. multiline text and throughput: Although some text editors bog down with extremely long lines, throughput was similar when I shoved a large file into a terminal whether the file was all one line or was line broken every 80 characters.

Head of line blocking / coordinated omission: I ran these tests with input at a rate of 10.3 characters per second. But it turns out this doesn't matter much and input rates that humans are capapable of and the latencies are quite similar to doing input once every 10.3 seconds. It's possible to overwhelm a terminal, and hyper is the first to start falling over at high input rates, but the speed necessary to make the tail latency worse is beyond the rate at which any human I know of can type.

### Appendix: experimental setup

All tests were done on a dual core 2.6GHz 13” Mid-2014 Macbook pro. The machine has 16GB of RAM and a 2560x1600 screen. The OS X version was 10.12.5. Some tests were done in Linux (Lubuntu 16.04) to get a comparison between macOS and Linux. 10k keypresses were for each latency measurements.

Latency measurements were done with the `.` key and throughput was done with default `base32` output, which is all plain ASCII text. George King notes that different kinds of text can change output speed:

> I’ve noticed that Terminal.app slows dramatically when outputting non-latin unicode ranges. I’m aware of three things that might cause this: having to load different font pages, and having to parse code points outside of the BMP, and wide characters.
> 
> The first probably boils down to a very complicated mix of lazy loading of font glyphs, font fallback calculations, and caching of the glyph pages or however that works.
> 
> The second is a bit speculative, but I would bet that Terminal.app uses Cocoa’s UTF16-based NSString, which almost certainly hits a slow path when code points are above the BMP due to surrogate pairs.

Terminals were fullscreened before running tests. This affects test results, and resizing the terminal windows can and does significantly change performance (e.g., it’s possible to get hyper to be slower than iterm2 by changing the window size while holding everything else constant). st on macOS was running as an X client under XQuartz. To see if XQuartz is inherently slow, I tried [runes](https://github.com/doy/runes/), another "native" Linux terminal that uses XQuartz; runes had much better tail latency than st and iterm2.

The “idle” latency tests were done on a freshly rebooted machine. All terminals were running, but input was only fed to one terminal at a time.

The “loaded” latency tests were done with rust compiling in the background, 15s after the compilation started.

Terminal bandwidth tests were done by creating a large, pseudo-random, text file with

```
timeout 64 sh -c 'cat /dev/urandom | base32 > junk.txt'
```

and then running

```
timeout 8 sh -c 'cat junk.txt | tee junk.term_name'
```

Terminator and urxvt weren’t tested because they weren’t completely trivial to install on mac and I didn’t want to futz around to make them work. Terminator was easy to build from source, but it hung on startup and didn’t get to a shell prompt. Urxvt installed through brew, but one of its dependencies (also installed through brew) was the wrong version, which prevented it from starting.

Thanks to Kamal Marhubi, Leah Hanson, Wesley Aptekar-Cassels, David Albert, Vaibhav Sagar, Indradhanush Gupta, Rudi Chen, Laura Lindzey, Ahmad Jarara, George King, Tim Dierks, Nikith Naide, Veit Heller, and Nick Bergson-Shilcock for comments/corrections/discussion.