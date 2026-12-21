这些内容存档自如今已关闭的 [su3su2u1 tumblr](http://su3su2u1.tumblr.com/)。

### 通往 Quantum Mechanics 的一条迂回之路

这是第一篇文章，我希望接下来能写成一个系列，概述 quantum mechanics 中的一些 ideas。我会尽量写得轻松一些，不塞入过多 math——这意味着我并不是真的在教你 physics。我是在让你领略 physics 的一些滋味。我原本在这里写的是“你不能指望只尝过冰淇淋就会做冰淇淋”，但我觉得更好的说法或许是“你不能指望只听别人描述过冰淇淋的味道就会做冰淇淋”。还有，请、请、请一定要提问。我已经习惯了在自己（尝试）教学时得到即时反馈，所以如果读者没有从中得到任何收获，我想停下来，或者换个方式之类的。

不过，很遗憾，我不能不先谈 classical physics 就开始讲 quantum mechanics。大多数人觉得自己懂 classical mechanics，毕竟从小就学过了，但 formulate classical physics 的方式实在太多太多，而大多数 physics 专业学生直到学过 quantum mechanics 之后，才会接触其中一些非常重要的方式（尤其是 Hamiltonian and Lagrangian mechanics）。这很荒唐，不过大学毕竟也只有 4 年。我不可能把这些庞大的 topics 全部教给你，但我需要依靠 particle 和 light 的一些 properties。而且，与入门 Newtonian mechanics 不同，我想把重点放在 paths 上。我不想问“一个 particle 在这里以某个 velocity starts，它会去哪里？”这样的问题，而想关注“一个 particle 在这里 starts，在那里 ends。它走的是哪条 path？”

所以今天我们从 light 开始，谈一个我相当喜爱的 topic。当年，在用“nerd-sniping”困住好几代 mathematicians 之前，Fermat 已经在为 optics 奠定一种优美的 formulation——

Light 总是 takes the path of least time

我听到有人反对：“那不就是 straight lines 吗？”我们必须把这个见解与另一个观念结合起来：light 在不同 materials 中以不同 speeds travels。例如，我们知道 light 在 water 中会 slows down，幅度约为一个 1.3 的 factor。

那么来看一个实际 problem：你看见一条鱼在水里游泳（先为这些 diagrams 道个歉）：

![](https://danluu.com/images/su3su2u1/image_001.jpg)

我在你的眼睛和鱼之间画了那条（不太看得清的）dotted straight line。

但 light 并不是这样走的——有一条 path 能给 light 节省一些 time。light 在 air 中比在 water 中 travels faster，因此它可以在 air 中 travel further，再沿 water 中一条 shorter route 到达鱼。

![](https://danluu.com/images/su3su2u1/image_002.jpg)

对 light 来说，这是一条更 realistic 的 path——它在碰到 water 时会 bends——它这样做，是为了在 water 中的 points 与 air 中的 points 之间走 paths of least time。给懂 mathematical 的读者一道 Exercise——仅凭 principle of least time，你就可以 quantitatively 算出这一点，并 derive Snell’s law（law of refraction）。

再来一个 realistic example：Lenses。它们是如何 work 的？

![](https://danluu.com/images/su3su2u1/image_003.jpg)

中间那一块就是 lens，我们正在看的是从 1 出发并 travel 到 2 的 light paths（我想，反过来也一样）。

lens 在中间是 thickest，所以 dotted line 会 gets slowed 得最多。Path b 是 longer，但它在 lens 中花的 time 更少——这意味着，只要仔细考虑 lens 的 shape，我们就能使 path b 的 time 与 dotted path 的 time equal。

Path a 是 longest path，而且仅仅勉强 touches lens，因此几乎完全不会被 slowed，所以也可以让它花费与 dotted path（以及 path b）相同的 time。

所以，如果我们仔细 design 我们的 lens，所有 touch lens 的 shortest-time paths 最终都会 focused 回同一个 spot。

这就是 light 的 principle of least time。等我下次再写这个话题时，我们会谈 particles。

写这类文章需要花些力气，所以请、请、请一定要告诉我，你是否从中有所收获。

补充：如果你因为文章令人困惑而没有任何收获，那就提问吧。多多提问，想问什么都可以。

### 更多关于 paths 的 classical physics

经过一番考虑，这些文章大概会按 topic 逐一展开，每次先讨论 light，再转向 matter。这或许不是最好的结构，但至少让我有个组织思路的依托。

和所有 physics 文章一样，请大家提问。我不太了解这里的读者，所以任何反馈我都很感激。另外，清楚与准确之间也存在着某种 uncertainty principle。我可以讲得非常清楚，或讲得非常准确，却无法兼得。我希望在这里找到两者之间的平衡。

上次我提到，geometric optics 可以通过一个简单 principle 来 formulated：light takes the path of least time。这与你习惯的许多 physics theories 有点不同——通常问题的表述大致是“Alice 从 position x 以 velocity v 扔出一个足球，Bob 需要在哪里才能接住这个足球？”也就是说，我们从 initial position 和 velocity 开始。基于 Path 的问题通常是“一个 particle 在 position x\_i,t\_i starts，并在 position x\_f,t\_f ends，它走的是哪条 path？”

对于 classical non-relativistic mechanics，基于 path 的 formulation 相当简单：我们 construct 一个叫作“Lagrangian”的 quantity，它被 defined 为从 kinetic energy 中 subtracting potential energy（KE - PE）。回想一下，kinetic energy 是 1/2 mv^2，其中 m 是 particle 的 mass，v 是 velocity，而 potential energy 取决于具体 problem。如果我们沿一条 path，把每个 instant 的 Lagrangian 都 add up，就得到一个叫作 action 的 quantity（不知为什么，S 是 action 通常使用的 symbol），而 particles takes the path of least action。如果你懂 calculus，我们可以把它写成

\[S = \\int KE-PE dt \]

action 的 units 是 energy\*time，这在后面的一篇文章中会很重要。

信不信由你，所有 Newton’s laws 都 contained 在这个 minimization principle 中。例如，consider 一个没有 outside influences（没有 potential energy）的 moving particle。这样的 particle 必须在它所走的 path 上 minimize 自己的 v^2。

任何偏离 straight line 的 movement 都会导致 path 的 length increase，因此 particle 必须平均 travel faster，才能到达目的地。我们想要 minimize v^2，所以立刻就能 deduce，这个 particle 会走一条 straight line path。

但它的 speed 呢？particle 是否应该先 move very slowly，在 travels 时 decrease v^2，然后快到终点时再“踩油门”？还是应该以 constant speed travel？很容易 show，minimum action 对应的是 constant speed path（试试看！）。这就让我们重新得到了 Newton’s first law。

你也可以 consider 一个球被 thrown straight up 到 air 中的情况。它应该走哪条 path？现在我们有 potential energy mgh（其中 h 是 height，g 是 gravitational constant）。但请记住，我们在 action 中 subtract potential energy——所以 particle 可以通过 climbing higher 来 lower 自己的 action。

沿着 gravitational field 中的 path of least action，particle 在 high h 处会 move slowly，以便在 low-action 处花更多 time，并随着 h decreases 而 speed up（它需要有足够大的 average velocity，才能按时到达目的地）。如果你懂 calculus of variations，就可以 calculate 所需的 relationship，你会发现自己重新得到了完全相同的 Newtonian relationship（particle 的 acceleration = g）。

为什么要费心使用这种 formulation？它会让很多 problems 更容易。有时 specifying 所有 forces 很棘手（想象一个 bead 在 metal hoop 上 sliding。hoop constrains bead 沿 circular hoop move，因此 forces 就是恰好能防止 bead 离开 hoop 所需的那些 forces。但如果使用恰当的 coordinates，就可以很容易地写出 energy）。而且在具有某些 symmetries 时，这种方式优美得多（这个 topic 留待另一篇文章再谈）。

所以，总结一下这两篇文章——light takes the path of least time，particles takes the path of least action。（一种理解方式是，light 有一个 constant 的 Lagrangian。这意味着，lower action 的唯一办法，就是找到花费 least time 的 path。）这是我之后需要用到的要点——在 classical physics 中，particles takes the path of least action。

我觉得这篇比之前的文章难懂得多，因为很难 calculate 具体 examples。如果有问题，请提出来。

### Semi classical light：半经典光

和往常一样，math 在 tumblr dash 上不会正常 render，但在博客上会。这篇文章包含了整个系列的关键，因此，尝试理解这个 argument 非常重要。

回想我在第一篇文章中写过，geometric optics 的一种特别 elegant 的 formulation 是 Fermat’s principle：

light 总是 takes the path of least time。

但是，一位年轻的 experimentalist 说（这个双关绝对是有意的！），看看当我把 light 照过 two slits 时会发生什么，我得到了这样的 pattern：

![](https://danluu.com/images/su3su2u1/image_004.jpg)

Light 一定是 wave。

“等等，等等，等等！”我仿佛听见你在说。为什么这个 two slit 的事情意味着 light 是 wave？

我们来谈谈 waves 的关键 feature——当 waves 相遇时，它们可以用不同的方式 combine：

待办：链接已失效。

所以，当 physicists 想要 represent waves 时，我们不仅需要考虑 wave 的 height，还需要考虑 wave 的 phase。wave 可以处于“full hump”或“full trough”，也可以处于两者之间的任何位置。

我们使用的 technique 叫作“phasors”（不要与 phasers 混淆）。我们把 waves represent 为小 arrows，它们沿着 circle 旋转：

待办：链接已失效。

arrow A 的 ;length 叫作 amplitude，并 represents wave 的 height。angle，(\\theta) represents wave 的 phase。（我们当中精通 mathematical 的读者会认出，这些就是 form 为 (Ae^{i\\theta}) 的 complex numbers 借助这些 arrows，我们可以 capture waves 的全部 add/subtract/partially-add features：

待办：链接已失效。

那么，我们怎样用这个来 explain double slit experiment 呢？首先，我们 assume 从同一 source 离开的所有 light 都有相同的 amplitude。而且，light 有一个 characteristic period，T。light 从“full trough”回到“full trough”需要 T seconds。

在我们的 phasor diagram 中，这意味着我们可以把 t seconds 后 light 的 phase represent 为：

\[\\theta = \\frac{2\\pi t}{T} \]

注意，这里的 angle 使用 radians。2 pi 是一个 full circle。这样，当 t = T 时，我们就转过了一个 full circle。

我们也知道，light 以 speed c travels（毕竟，c 就是“speed of light”）。所以，当 light travels 一条 length 为 L 的 path 时，它 traveled 的 time 很容易 calculated 为 (\\frac{L}{c})。

现在，我们来看看一些 possible paths：

![](https://danluu.com/images/su3su2u1/image_005.jpg)

light 从左侧的 dot moves，经过 two slits，再 arrives at point X。对于 screen 的 center 处的 point X，两条 paths 会有 equal lengths。这意味着 waves 在 arrive 时没有 phase 上的 difference，因此它们会 add together。我们 expect 在 screen 的 center 出现一个 bright spot（而且确实如此）。

现在，我们来看看 screen 上更靠上的 points：

![](https://danluu.com/images/su3su2u1/image_006.jpg)

随着我们远离 center，paths 会有不同的 lengths，而 arriving light 中就会出现 phase difference：

\[\\theta\_1 - \\theta\_2= \\frac{2\\pi }{cT} \\left(L\_1 - L\_2\\right) \]

那么会发生什么呢？随着我们沿墙向上移动，length distance 会变大，phase difference 会 increases。每当 phase difference 是 pi 的 multiple 时，就会出现 cancellation，以及一个 dark spot。每当它是 2 pi 的 multiple 时，就会出现一个 bright spot。这正是 Young’s results。

但等一下，我仿佛听见一位聪明的学生发问了（我们就叫他 Feynman，不过在这里，叫他 Huygens 更合适）。Feynman 说：“如果有 3 slits 呢？”

那么，我们就得把 3 个不同 slits 对应的 phasors add up。这需要更多 algebra，但当它们全部 line up 时，就会出现 bright spot；当它们全部 cancel 时，就会出现 dark spot，等等。甚至可能有一些地方，其中两个 cancel out，而另一个不会。

“但是，如果我再开一个 4th hole 呢？”我们就 add up 四个 phasors。“再开一个 5th 呢？”我们就 add up 5 phasors。

“如果我钻出 infinite holes 呢？那样 screen 就不复存在了！我们难道不应该 recover geometric optics 吗？”

啊！很聪明！但我们的确会 recover geometric optics。想一想，如果我们 add up infinitely many paths，会发生什么。我们实际上是在 adding up infinitely many、具有相同 amplitude 的 random phasors：

![](https://danluu.com/images/su3su2u1/image_007.jpg)

所以，我们 expect 所有这些 random paths 都会 cancel out。

但有一个极大的例外。

那些 random angles 的原因是，当我们取一条 arbitrary path 时，light 在那条 path 上花费的 time 是 random 的。

但在 minimum 附近会发生什么？如果我们 parameterize 这些 random paths，那么在 minimum 附近，time-of-travel vs parameter 的 graph 看起来是这样的：

![](https://danluu.com/images/su3su2u1/image_008.jpg)

graph 在 minimum 附近会变得 flat，因此所有那些小 Xs 都具有大致相同的 phase，这意味着所有那些 phasors 都会 add together。所以，minimum path 会 gets strongly reinforced，而所有其他 paths 都会 cancel out。

所以，现在我们有了一条关于 light 的 rule：

为了 calculate light 怎样 moves forward in time，我们把 light traveling 每一条 possible path 所 associated 的 phasors add up。

但是，当我们有非常非常多 paths 时，就可以做一个 approximation。在有非常非常多 paths 时，唯一不会 cancel out、唯一重要的，就是 path of minimum time。

### Semi-classical particles：半经典粒子

回想上一篇文章，我们已经改进了对 light 的理解。我们提出，Light 是 wave，这意味着

Light 会 takes 两个 points 之间的所有 possible paths，而 light 的 phase depends on light 所 takes 的 path 上的 time。

进一步说，这意味着：

在有非常非常多 paths 的情况下，几乎所有 paths 的 contributions 都会 cancel out。只有 path of least time 会 contributes to result。

敏锐的读者已经能看出我们要往哪里走了。我们已经知道，classical particles 会 take the path of least action，因此我们或许可以猜想一条新的 rule：

Particles 会 take 两个 points 之间的所有 possible paths，而 particle 的 phase depends on particle 所 takes 的 path 上的 action。

回想上一篇文章，我们 formalized 这一点的方式是，light 的 phase 可以用下面的 formula calculated：

\[\\theta = \\frac{2\\pi}{T} t\]

我们想为 particles 写出一个类似的 formula，但它必须 depend on action，而不是 time；那么，对于 particle 中与“period”等价的东西，我们该怎么办呢？我们能作出的最简单猜想是一个 constant。我们把这个 constant 叫作 h，即 planck’s constant（因为它本来就是）。它必须有与 action 相同的 units，也就是 energy\*time。

\[\\theta = \\frac{2\\pi}{h} \* S\]

在 physics 中，使用一个略有不同的 constant (\\hbar = \\frac{h}{2\\pi} ) 很常见，因为它出现得实在太频繁了。

\[\\theta = \\frac{S}{\\hbar}\]

所以，我们有了这个 theory——也许 particles 其实是 waves！我们只要让一个 particle 通过 double slit，就会看到和 light 一样的 pattern！

于是，我们搭好 double slit experiment，把一个 particle 扔向 screen，然后，嘀的一下。我们在另一侧只 detect 到一个 point。嗯？我还以为会得到 wave 呢。于是，我们一遍又一遍地做这个 experiment，结果如下

![](https://danluu.com/images/su3su2u1/image_009.jpg)

所以，我们确实得到了预期的 pattern，但它只会随着时间逐渐积累出来。我们该如何理解这一点呢？

有一件事似乎很明显——大量 experiments 的 outcome 与我们的 prediction 非常吻合。所以，我们可以把这条 rule 的 result interpret 为 probability，而不是传统的 fully determined prediction。但 probabilities 必须是 positive 的，因此我们就说，probability 与 amplitude 的 square 是 proportional 的。

所以，我们来重新表述这条 rule：

为了 predict 一个 particle 在 time t arrive at point x 的 probability，我们为 particle 能 take 的每一条 possible path 取一个 phasor，其 phase depending on 那条 path 上的 action，然后把它们全部 add up。对 amplitude 进行 Squaring，就给出了 probability。

信不信由你，这条 rule 与我们当中一些人熟悉而喜爱的 Schroedinger equation，以及你在 quantum 入门书里能找到的几乎所有内容，都是 exactly equivalent 的。它只是另一种 formulation。不过，你会注意到，我在标题中把它称为“semi-classical”——这是因为本科的 quantum 并不真正涉及 fully quantum systems，不过那是以后另一篇文章要讨论的事了。

如果你熟悉 Yudkowsky 关于 quantum mechanics 的系列文章，或者熟悉入门教材，你可能习惯于把 quantum mechancis 想成 configuration space 中随 time changing 的一团团 amplitude。在这个 formulation 中，我们的 amplitudes 则与穿过 spacetime 的 paths 是 associated 的。

下次我又想写东西时，我们会聊聊这条 path rule 究竟有多古怪，也许还会谈谈用 paths 来思考的一些 advantages。

### 基础 special relativity

L不需要 calculus 或 light，只用 algebra 来讲 special relativity。注意——我基本上是在这里把一些 lecture notes 打出来，所以这大体上只是个草稿。

这个 derivation 基于一条关键 principle，我相信最早是 Galileo formulated 的——

physics 的 laws 在任何 inertial frame 中都是相同的，或者说，没有办法 detect absolute motion。和所有 relativity derivations 一样，这里也会涉及一个 thought experiment。在我们的 experiment 中，有一列火车从站台的一端 moves 到另一端。与此同时，一架玩具飞机也从站台的一端 flies 到另一端（原本我在这里开了个关于《飞机、火车和汽车》的玩笑，但现在的孩子不懂这个梗……::叹气::）

这里有两个 events，event 1——所有东西都从站台左侧 starts。Event 2——所有东西都 arrives 到站台右侧。在整个过程中，从站台的 perspective 来看，火车都以 constant velocity v moving（symmetry 告诉我们，这也意味着从火车的 perspective 来看，站台以 velocity v moving。）

我们将从两个不同的 perspectives 来看这两个 events——站台的 perspective 和火车的 perspective。目标是找出一组 equations，让我们能够 relate 不同 perspectives 中的 quantities。

下面这张图画得烂透了

![](https://danluu.com/images/su3su2u1/image_010.jpg)

这个 dot 是玩具飞机，这个 box 是火车。L 是从站台自身的 perspective 来看的站台 length。l 是从火车自身的 perspective 来看的火车 length。T 是从站台的 perspective 来看，火车 cross 站台所需的 time。而 t 是从火车的 perspective 来看，站台 cross 火车所需的 time。

从站台的 perspective 来看，很容易看出火车的 length 是 l’ = L - vT。而玩具飞机的 speed 是 w = L/T。

从火车的 perspective 来看，站台的 length 是 L’ = l + vt，而玩具飞机的 speed 是 u = l/t

所以，总结一下

Observer（观察者） | events 之间经过的 Time | 火车的 Length | 飞机的 Speed

Platform（站台） | T | l’ = L-vT | w = L/T

Train（火车） | t |L’ = l+vt | u/t

现在，我们再次利用 symmetry 和我们的 Galilean principle。根据 symmetry，

l’/l = L’/L = R

现在，根据 Galilean principle，R 作为一个 function，只能 depend on v。否则，我们就能 detect absolute motion。我们也许想直接 assume R 是 1，但这样做就不够谨慎了。

所以，我们要做的是——用 u、v 和 R（它只 depends only on v）来写出 w 的 formula。这会告诉我们，如何将火车 frame 中的一个 velocity relate 到飞机 frame 中的一个 velocity。

我会跳过 algebra，不过你可以利用上面的 relations 自己算出来

w = (u+v)/(1+(1-R)u/v) = f(u,v)

这里我只是用 f 来命名那个 function。

我之后会再编辑补充，现在先发出来，免得这些已经打好的东西丢了。

### 再谈 Special Relativity 和 Paths

如果你没有读过我上一篇关于 relativity 的文章，这篇就不太容易看懂。Math 在 tumblr dash 上不会 render，请改到博客上看。

上次，我们得出了 length contraction 的 formulas（我还请你自己求一个 time dilation 的 formula）。但通常更有用的，是一个能够普遍 relating 不同 frames of reference 之间的 events 的 formula。我们的 thought experiment 有两个 events——

event 1，火车的后端、站台的后端和玩具都在同一个 place。

event 2——火车的前端、站台的前端和玩具都在同一个 place。

从玩具的 frame of reference 来看，这些 events occur 在同一个 place，所以这两个 events 之间只有一个 difference。我们把这个 difference 称为 (\\Delta\\tau) 。我们将始终用它表示“在同一个 position occur 的 events 之间的 time”（只有在一个 frame 中，events 才会 occur 在同一个 place），它叫作 proper time。

现在，玩具火车看到站台以 speed -w moves，而站台的 length 是 RL。所以这个 relationship 就是 time = distance/speed。

\[\\Delta\\tau^2 = R^2L^2/w^2 = (1-\\frac{w^2}{c^2})L^2/w^2 \]

现在，我们可以对 right hand side 进行 manipulate：注意，从站台的 perspective 来看，L^2/w^2 是这两个 events 之间的 time，而这两个 events 相隔 distance L。我们把站台 frame of reference 中 events 之间的 time 称为 (\\Delta t)，而 events 之间的 distance L，我们一般称为 (\\Delta x)。

\[\\Delta\\tau^2 = (1-\\frac{w^2}{c^2})L^2/w^2 = (\\Delta t^2 - \\Delta x^2/c^2) \]

注意，speed w 已经从 equation 的最终形式中消失了——这对任何 frame 都成立，因为 proper time 是 unique 的（每个 frame 都有不同的 time measurement，但只有一个 measures proper time），我们就有了一个 frame independent measurement。

现在，让我们把这与我之前讨论过的 paths 的想法联系起来。用 path approach 来处理 mechanics 的一个好处是，如果我们能构造一个 special relativity invariant action，那么得到的 mechanics 也是 invariant 的。因此，我们可以考虑通过 proper time 来做到这一点——（记住，S 是 action）。注意那个 negative sign——没有它，就没有 minimum，只有 maximum。

\[ S \\propto -\\int d\\tau = -C\\int d\\tau \]

现在，为了让 action 有正确的 units，C 必须有 energy 的 units。

现在，来做一些不太严谨的 physics math

\[ S = -C\\int \\sqrt(dt^2 - dx^2/c^2) = -C\\int dt \\sqrt(1-\\frac{dx^2}{dt^2}/c^2) \]

\[S = -C\\int dt \\sqrt(1-v^2/c^2) \]

所以，最后一步是注意到，如果 v much smaller than c，我们可以对 \\sqrt(1-v^2/c^2) 作出的 approximation 是 (1-1/2v^2/c^2)

因此，合起来，对于 small v

\[S = C\\int dt (\\frac{v^2}{2c^2} - 1)\]

所以，如果我们把 constant C 选为 mc^2，就得到

\[S = \\int dt (1/2 mv^2 - mc^2)\]

我们认出，first term 就是之前的 kinetic energy！second term 只是一个 constant，因此不会 effect minimum 在哪里。这让我们对 particles 的 path rule 有了新的理解——particles take the path of maximum proper time（对 mechanics 的这种理解最容易推广到 general relativity）

### Special relativity 与 free will

想象一下，就在此刻，当你还在犹豫要不要在 tumblr 上发点什么时，andromeda galaxy 里的一些外星人正围坐在会议桌旁，讨论 andromeda 的事情。

那么，此刻的你（正决定要在 tumblr 上发什么）与那些外星人之间的“space time distance”是多少？

嗯，andromeda 与我们之间的 distance 大约是 2.5 million light years。因此，（使用我们上次的 formula）这对应于 2.5 million years 的“space time distance” tau。到目前为止，一切都还好：

现在，想象一个赶着参加 andromeda 会议、快要迟到的外星人，正跑着进来。他大概以 1 meter/second 的速度奔跑。我们知道，对他而言，lengths 会 contract，而 time 会 dilate。因此，对他而言，earth 上的 time 实际上要更晚——使用

(\\Delta \\tau^2 = \\Delta t^2 - \\Delta x^2/ c^2)

再使用我们关于 length contraction 的 formula，我们可以 calculate 出：按照这位在 andromeda 奔跑的外星人的看法，Earth 上当前的 time 比今天大约晚 9 days。

因此，与委员会在 andromeda 上围坐着 simultaneous 的，是你此刻正在决定要在 tumblr 上发什么。而按照奔跑者的看法，已经是 9 days 之后了，你已经发布了眼下正在考虑的内容 + 几十条其他内容。

那么，对于自己要发布什么，你究竟拥有多少 free will？（这个 argument 最初来自 Rietdijk 和 Putnam）。

### 我们正在 calculus 里学 Taylor series，实在很无聊。你会从 physics 里补充些什么？

首先，抱歉拖了这么久才来回答这个问题。

总之，physics 里有一种 phenomenon：几乎所有东西都会被 modeled 为 spring（simple harmonic motion 无处不在！）。你可以在关于 resonances 的讨论中看到这一点。Wave motion 可以被 understood 为 coupled together 的 springs，等等，而且许多 system 都会 exhibit waves——当你说话时，微小的 air perurbations 会像 waves 一样 travel out，就像往池塘里扔一颗小石子，或抖动一根跳绳一样。这些都是非常不同的 systems，那么我们到底为什么会看到如此相似的 behavior？

为什么会这样？嗯，想一想一个处于 equilibrium 的 system，再把它轻轻推离 equilibrium 一点。如果 equilibrium 位于某个 parameter a，而我们将它轻轻推离 equilibrium 一点（因此 x-a = epsilon）

\[E(x-a)\]

现在，我们可以进行 Taylor expand——但我们注意到，在 equiilibrium 时，energy 处于 minimum，因此 Taylor expansion 中的 linear term 是 0

\[E(\\epsilon)= E(a) + \\frac{d^2E}{dx^2}1/2 \\epsilon^2 + … \]

这里，potential energy 中的 constants 并不重要，因此第一个重要的 term 是 squared potential energy，也就是 spring。

所以，Taylor series-> 一切都是 spring。

### 为什么需要 field theory？

到目前为止，我们已经从我 quantum 分类下先前的文章中了解到

1.  Classical theories 可以用 paths 来 described，其中的 rules 是 particles take the path of “least action.”

2.  我们可以让 particle take every path，从而将 classical theory 变成 quantum 的 theory；每条 path 的 phase 由沿着这条 path 的 action 给出（divided by hbar）。

我们也了解到，可以通过选择 relativistic action，让 classical theory comply with special relativity（in particle，就是 proportional to “proper time” 的 action）。

因此，要建立 special relativistic quantum theory，一个显然值得尝试的办法，就是从 special relativistic action 出发，进行我们用于 classical theory 的 sum over paths。

你可以这么做——而且几乎行得通！如果你从我们最初的 non-relativistic paths，进行通向 standard、教科书式 quantum 的 mathematical transition，你会发现自己得到了 Schroedinger equation（或者，如果你更为精通，也可以得到一个叫作 Pauli equation 的东西，没人谈论它，但它基本上就是 Schroedinger equation + electrons have spin 这个事实）。

如果你尝试从 relativistic action 出发这么做，你会得到一个叫作 Klein-Gordon equation 的 equation（或者，如果你更为精通，可以得到 Dirac equation）。不幸的是，这会遇到麻烦——可能会出现古怪的 negative probabilities，而 solutions 总体上也会有些古怪。

因此，我们有些地方做错了——答案是，仅仅让 action 成为 special relativistic invariant 还不够。

让我们看看一些 paths：

![](https://danluu.com/images/su3su2u1/image_011.jpg)

那么，这张图中的 dotted line represents light cone——也就是从该 point 向外 traveling 的 light 会以多快的速度 travel。所有 paths 最终都到达 light cone 内部，但有些 paths 会经过它的外部。这会导致非常奇怪的情形，让我们从两个 frames of reference 看看一条位于 light cone 外部的 path：

![](https://danluu.com/images/su3su2u1/image_012.jpg)

因此，我们看到，第一个 frame（左边）中的一条 normal path，在第二个 frame 中显得非常奇怪——因为 lightcone 外部的 events 的 order of events 并不是 fixed，有些 frame of references 会把这条 path 看成是在 moving back in time。

于是，我们立刻就看出了问题。当我们转向 relativistic theory 时，并没有 including 所有 paths——要真正 include 所有 paths，我们还需要 include 那些（看起来）也会 move back in time 的 paths。这非常奇怪！注意，如果我们让 time 向前运行，X’ observer 会在这条 path 上的某些 points 看到两个 particles（一个 moving back in time，另一个 moving forward）。

Feynman 的天才之处在于，他 demonstrate 了我们可以把这些 moving backward in time 的 particles 看作 moving forward in time 的 anti-particles。因此，这位 x’ observer

所以，实际上我们的 path set 看起来是这样

![](https://danluu.com/images/su3su2u1/image_013.jpg)

注意，我们不仅有 connecting 这两个 points 的 paths，还有完全无关、在相同 points start 和 end 的 loops——这些 paths 现在也是 possible 的了！

因此，要 calculate 一个 probability，我们不能只看那些 connect 着 connecting points x\_o 和 x\_1 的 paths 的 paths！可能还有从不 touch x\_o 和 x\_1、却仍然重要的古怪 loopy paths！从 Feynman 的 persepctive 来看，particle 和 anti particle pairs 可以 form，travel 一段时间，之后再 annihilate。

因此，我们引入一个 field 作为 book keeping device——在 space 中的每个 point，它都有一个 value。要 calculate 这个 field 的 action，我们不能只看 paths——而是必须 sum up space 中每个 point 上的 fields 的 values（以及一些 derivatives）。

因此，我们原来的 action 是仅针对 times 的 action 的 sum（S 是 action，L 是 lagrangian）

\[S = \\int dt L \]

我们新的 action 必须是遍及 space 和 time 的 sum。

\[S = \\int dt d^x l \]

因此，现在我们的 Lagrangian 是一个 lagrangian density。

而且，我们不能只把自己 restrict 于 paths——我们必须 add up 这个 field 的每一种 possible configuration。

所以，这就是为什么我们需要 field theory，才能将 relativity 与 quantum mechanics combine。下次谈一些 implications

### Field theory implications：场论的推论

那么，首先，如果我们采用 Feynman interpretation，我们的 field theory 就没有 fixed particle number——取决于某个 configuration 中那些奇怪的 loops，它可以有几乎 arbitrary number 的 particles。因此，对于不包括 backwards paths 所带来的问题，一种表述方式是：我们需要允许 particle number 发生 fluctuate。

另外，我知道你们有些人在想：“这些 fields 是什么？”嗯——这并没有那么奇怪。想想 electromagnetic fields。如果周围没有 charges，electromagnetic field 的 solutions 是什么？它们就是 light waves。还记得这篇文章吗？还记得某些 special paths 对 sum over all paths 来说最重要吗？同样，某些 field configurations 对 sum over configurations 来说最重要。它们就是 classical field theory 的 solutions。

所以，如果我们从没有 charges 的 EM field theory 出发，那么最重要的 solutions 就是 photons（也就是 light waves）。因此，我们可以概括出 approximation 的各个 levels

对所有 configurations 进行 Sum -> (semi classical) 沿所有 paths 进行 travel 的 photons -> (fully classical) 只沿 classical path 进行 travel 的 particles。

同样，对于任何 particle

对所有 configurations 进行 Sum -> (semi classical) 沿所有 paths 进行 travel 的 particles -> (fully classical) 只沿 classical path 进行 travel 的 particles。

这就是为什么大多数 quantum mechanics 课程实际上只讲 wave mechanics，而从来没有真正达到 fully quantum mechanical。

### Planck length/time：普朗克长度与时间

回答 somervta 的问题。Planck units 的 significance 是什么。

我们先从一个更容易、我们也有些直觉的例子开始——来 analyze 一下 simple hydrogen atom（那个最常用的 quantum mechanics problem）。不过，我们不做 physics，而只做 dimensional analysis——我们预期 hydrogen energies 会有多大？

我们从更简单的事情开始——我们预期 hydrogen atom 会有怎样的 distances？它的 radius 应该有多大？

嗯，首先——这里涉及哪些 physics？我把 hydrogen atom 进行 model，视为一个在 electric field 中 moving 的 electron，而且我预期会需要 quantum mechanics，因此我会需要 hbar（planck’s constant）、e，也就是 electron 的 charge、coulomb’s constant（叫它 k），以及 electron 的 mass。我能把这些变成一个 length 吗？

我们试试看——k\*e^2 是一个 energy times 一个 length。hbar 是一个 energy \* 一个 time，因此如果我们进行 divide，就能得到 hbar/(k\*e^2)，它的 units 是 time/length。再用另一个 hbar 进行 Multiply in，我们就得到 hbar^2/(k\*e^2)，它的 units 是 mass \* length。因此，再用 electron 的 mass 进行 divide by，我们就得到一个 quantity hbar^2/(m\*k\*e^2)。

它的 units 是 length，因此我们或许可以猜测，hydrogen atom 的重要 length scale 就是我们的这个 quantity（它的 value 约为 53 picometers，这大致就是 atomic hyrdogen 应有的 scale）。

我们也可以 estimate hydrogen atom 的 energy，只需注意到

Energy ~ k\*e^2/r，并把我们的 scale 用于 r。

Energy ~ m\*k^2\*e^4/(hbar^2) ~27 eV.

这大约是实际 ground state 的两倍，但肯定处于正确的 order of magnitude。

那么，Planck 注意到的是，如果你问：“quantum gravity 的 length scales 是什么？”你最终会得到 constants G、c 和 hbar。结果发现，你可以用它们构造出一个 length scale (sqrt (hbar\*G/c^3) )。因此，就像 hydrogen 的情况一样，我们预期它会给出一个 characteristic length，在这个尺度上，quantum effects 可能开始对 gravity 产生重要影响（或者 gravity effects 可能对 quantum mechanics 产生重要影响）。

那么，planck energy 和 planck mass 同样也是 characteristic mass 和 energy scales。

这有点像是在问：“我的 lengths 得有多小，quantum gravity 才可能变得重要？”不过，说真的，这只是个猜测。Planck energy 就是你要 probe 那种 length scale 所需的 energy（higher energies 会 probe smaller lengths），等等。

这回答了你的问题吗？

### 更多 Physics 问答

回答 bgaesop 的问题：

> 整个 dark matter/dark energy 的事情，怎么就不算是 theory of universal gravitation 错了的 proof 呢？

那么，我们先从 dark energy 开始——首先要注意，dark energy 其实并不新鲜，作为一个想法，它可以追溯到 Einstein’s cosmological constant。当人们刚开始理解 general relativity 的 cosmological implications 时，Einstein 很不喜欢它似乎意味着 universe 不可能是 stable。不过，随后他注意到，他的 field equations 并不是完全 general——他可以 add 一个 term，一个 constant。当 Hubble 最初注意到 universe 正在 expanding 时，Einstein 去掉了这个 constant，但在 fully general equation 中，它一直都在那里。从来没有一个有说服力的 argument 能说明它为什么应该是 zero（不过，当年大家都认为它是 0 时，有些 theories（例如 super symmetry）被提出的部分目的，就是要 force 这个 constant 为 0）。

Dark energy 实际上仅仅意味着那个 constant 有一个 non-zero value。现在，我们不知道它为什么应该是 non-zero。这要由一个更深层的 theory 来解释——就 GR 而言，它只是 equation 中的某个 constant。

至于 dark matter，那就更复杂了。最初的 observations 是，只靠 observable matter，你无法让 galactic rotation curves 得到正确的结果。因此，有些人说：“也许存在一种新的 non-interacting matter”，另一些人则说：“我们来 modify gravity！稍微 Changing 一下 theory，就可能 fix 那些 curves，而且 scale 这么大，你或许不会察觉 theory 的 modifications。”

于是，我们有了两个相互 competing 的 theories，需要一个好办法把它们区分开。一些聪明的 scientists 想到去观察两个发生 collided 的 galaxies——其想法是，normal matter 会撞在一起，滞留在 collision 的 center，而 dark matter 会直接穿过去。因此，你会看到两大团彼此 moving away 的 dark matter（你可以根据 heavy matter 如何 bends light，也就是 gravitational lensing，来 infer 它们的存在），以及位于它们之间的一团 visible matter。在 bullet cluster 中，我们看到的正是这种情况。

当然，你仍然可以尝试 modify gravitation 来 match 这些 results，但你得到的 theories 会开始显得相当古怪，而且我认为还没有任何 modified theory 成功做到这一点（相比之下，dark matter interpretation 就相当自然）。

### 在 standard model 中，fundamental “beables”（存在的东西）是什么，它们具有哪些种类的 properties（也就是说，不是“它们有多少 mass”，而是“它们具有 mass”）？

这个问题相当棘手，因为我认为我们并不确切知道这些“beables”究竟是什么（假定你是在 Bell 的术语意义上使用 beable）。

问题在于，field theory 是以 potentials 来 formulated 的——进入 action 的 fields 是 electromagnetic potential，而不是 electromagnetic field。在 classical electromagnetic theory 中，我们或许会说 electromagnetic field 是一个 beable（Bell 的例子），但 potential 不是。

但在 field theory 中，我们以 potentials 来 calculate 一切——并且把 potential 的某些 states 视为“photons”。

在 electron 层面，我们有一种比 wavefunction 更 general 的 field configuration——不同的 configurations represent 不同的 wavefunctions 的 combinations（一个 configuration 可能 represent 某个 3 particle wavefunction，另一个可能 represent 一个 single particle wavefunction，等等）。

在 Bohm type theories 中，beables 是实际的 particle positions，我们也可以对 field theory 采取类似做法——assume 这些 fields 只是记账工具。不过，这会遇到问题，因为那些看起来不太像 particles 的 field configurations 也是 possible 的，而且可能对你的 theory 产生影响。因此，你会想赋予这些 fields 某种 reality。

另一个问题是，field configurations 本身并不 unique——symmetries 将不同的 field configurations relate 起来，使得非常不同的 configurations imply 同一个 physical state。

这其中的许多问题，都可以追溯到这样一个事实：我们还没有 realistic axiomatic field theory。

不过，为了说得具体一些，assume 这些 fields 是“real”的，那么你就有 fermion fields，它们具有 1/2 的 spin、一个 electro-weak charge、一个 strong charge，以及与 higgs field 的 coupling。它们 represent right or left handed electrons,muons,neutrinos 等。

你还有 gauge-fields（strong field、electro-weak field），它们 represent 你的 force carrying boson（photons、W,Z bosons、gluons）。

而且你还有一个 Higgs field，它与 electroweak field 具有 coupling，并且具有在 space 中处处 non-zero 的 property，那个 constant value 就叫作它的 vacuum expectation value。

### 关于 dark matter candidates，实情究竟如何？

首先，potential dark matter 有两种类型：Hot dark matter 和 cold dark matter。dark matter 的一种显而易见的 form 会是 neutrinos——它们只会 interact weakly，而且我们知道它们存在！因此，在你真正 work it out 之前，这看起来非常显然，也很有希望。因为 neutrinos 如此 light（near massless），它们中的大多数都会以非常接近 speed of light 的速度 traveling。这是“hot” dark matter，而它并不具备所需的 properties。

所以，我们真正想要的是 cold dark matter。我想 astronomers 对 normal baryonic dark matter 有一些想法（brown dwarfs 之类）。我对那些了解得没那么多。

Particle physicists 则喜欢谈论我们所说的 thermal relics。很久以前，在 early universe 中，万物 dense 而 hot，particles 会在各种 types 之间 interconverting（electron-positrons turning into quarks，再 turning into 其他什么）。随着 universe cooled，在某个时候，electro-weak force 会 split into weak 和 electric force，而某些 weak particles 会“freeze out”。我们可以 calculate 这一过程，结果发现，hypothetical “weak force freeze out” particles 的 density 会非常接近 dark matter 的 density。这些被称为 thermal relics。因此，我们想要的是通过 weak force 来 interact 的 particles（这样 thermal relics 就有合适的 density），而且它们要比 neutrinos 更 heavier（这样它们就不会太 hot）。

#### 来自 SUSY

结果发现，create 这类 models 基本上实在太容易了。有许多不同的 super-symmetry models，但它们都会为每一种已存在的 particle produce heavy “super partners”。因此，你可以做的一件事，就是 assume super symmetry，然后再 add 一个额外的 symmetry（他们通常选择 R-parity），这个额外的 symmetry 的目标是防止 lightest super partner decaying。因此，通常 lightest partner 与 weak force 有关（一般来说，它是 Higgs、Z bosons 和 photons 的某种 combination 的 partner。由于它们都具有相同的 quantum numbers，它们会 mix into 不同的 mass states）。这些被称为 neutralinos。因为它们是 weakly interacting particles 的 superpartners，所以它们也会是 weakly interacting 的，而且 R parity 迫使它们保持 stable。于是，砰，dark matter candidate 就有了。

当然，我们从未见过任何 super-partners，所以……

#### 来自 GUTs

其他 dark matter candidates 可以来自 grand unified theories。standard model 有点奇怪——Higgs field 把两个不同的 particles ties together，以构成 fermions（left handed electron + right handed electron，等等）。这条规则的例外是 neutrinos。只有 left handed neutrinos 存在，而且它们的 mass 是 Majorana。

但有些人注意到，如果你 add 一个 right handed neutrino，就能做一些有趣的事情——首先，如果每个 generation 中都有一个 right handed neutrino，你就可以非常干净利落地把每个 generation embed 在 SO(10) 中。没有那个额外的 neutrino，你也可以 embed 在 SU(5) 中，但会稍微难看一些。这样做还有一个额外的好处：SO groups 通常没有 gauge anomalies。

另一点是，如果这个 neutrino 是 heavy 的，那么你就可以通过 see-saw mechanism 来 explain，为什么其他 fermion masses 如此 light。

现在，SO(10) predicts 这个 right handed neutrino 不通过 standard model forces 来 interact，但因为 gauge group 更 larger，我们会从 broken GUT 中得到多得多的 forces/bosons。这些额外的 bosons 几乎总会导致 proton decay 方面的麻烦，因此你必须想出某种安排方式，使 protons 保持 stable，同时仍然可以在 early universe 中 make 足够的 sterile neutrinos，以 account for dark matter。我认为有足够的 freedom 让这件事大体行得通，尽管较新的 LHC constraints 可能会让它稍微困难一些。

显然，我们还没有见过 GUT 的任何额外的 bosons，也没有见过 proton decay 等等。

#### 来自 Axions

（注：axion production 的 method 与其他 thermal relics 略有不同）

standard model QCD/SU(3) gauge theory 中存在一个真正的 puzzle。最初设计这个 theory 时，physicist 使用了与 CP symmetry 相容的最 general 的 lagrangian。但 weak force violates CP，所以 CP 显然不是一个 good symmetry。那么，为什么我们不需要在 QCD 中 include 那个 CP violating term 呢？

于是 Peccei 和 Quinn 大概是这么想的：“咦，也许那个 term 应该在那里，不过你看，我们可以 add 一个新的 field，让它 couples to 那个 CP violating term，然后再 add 一些 symmetries，迫使这个 field 接近 0。″ 这样本来没什么问题，但这个 symmetry 会有一个 associated goldstone boson，而我们应该早就发现了这样一个 massless particle。

所以，你把 global Peccei-Quinn symmetry promote 为 guage symmetry，然后 goldston boson 就 becomes massive，问题也就解决了。但你还留下了这个 massive 的 ‘axion’ particle。于是，砰，dark matter candidate 就有了。

与所有其他 dark matter candidates 一样，它也有问题。QCD 存在 instanton solutions，而它们会 break 那个 Peccei-Quinn symmetry。试图修复它，你就会破坏 gauge symmetry（于是你又回到了 global symmetry，以及一个 massless、ruled-out axion）。所以它并不是一个 exact symmetry，事情也就有些勉强了。

这些就是我随手能想到的几个大的 families。你可以 combine 不同的类型（SUSY SU(5) GUT particles，等等）。

我知道，如果没有多少背景知识，这些会很难理解，所以如果其他人感兴趣，请提出具体问题，我可以试着把具体细节讲清楚。

另外，我的 quantum 系列里有一篇关于 gauge theory 的文章，很快就会发出来。

### 如果你的 results 是 highly counterintuitive 的……

那么它们几乎肯定是错的。

有一次，那时我还是个年轻、天真的 data science，我开始了一个项目，考察各个 claims handlers 以及他们的工作成效。有多少 claims 被他们以低于 expected cost 的金额 settle？有多少 claims 得到了 properly reserved？基本上就是，risk managed 得怎么样？

结果我发现了一件惊人的事！部门里几个资历最浅的人表现极好，在所有 metrics 上都近乎完美。几个资历最深的人的 performance 却参差不齐。他们在大多数 metrics 上都 significantly below average！大部分 claims money 都花在了这些表现不佳的人身上！Big data 已经证明，一家公司里的整个部门都在荒唐地胡闹！

先别急。任何有一点 insurance 经验的人（或者有半个脑子的人，或者没有那么傲慢地抱着“physics 最厉害”心态的人），都会立刻意识到一件事——资历较浅的人 handled 的 claims，其 kinds 本来就不一样。凡是经理认为刚入行的人也能轻松 handled 的事情，都会交给新人。Simple cases，没什么麻烦，assess 那个 cost，pay 那个 cost，完事。

有很多 complications 的 Cases（也许涉及 uncertain liability、离奇的 accidents 等等）会交给资历深的人。outcomes 看起来当然更差，每个 claim 有更多 variance，会让 risk 更难 manage。蠢的是我，是我在 misinterpreting 自己的 results！

第二个 example 发生在一家 health insurance company。我手下一名员工发现，一种 standard-of-care chemo regiment 导致的 outcomes 比一种少见得多／更“lighter”的 alternative 更差，便以为自己颠覆了 medicine。吸取了第一次的教训，我和他一起深入查看 data，结果发现，只有那些 cancer 被早早发现、并在仍然 localized 时就 surgically removed 的 cases，才会使用那种较少见的 alternative。

自那次经历以来，我与想雇用我的 startups、寻求 investment 的 startups（有时也包括想被我任职的公司聘用的 big-data companies）聊过，而我一遍又一遍地看到这个错误。“看看这个惊人的 counterintuitive big data result！”

最近一次是在一本行业杂志上，一家新公司声称，一位在某个 judge 面前取得 22 次 wins 的 strip-mall lawyer，必然比在同一个 judge 面前 won 得较少的 white-shoe law firm 更好。（不过，在我任职过的大多数公司里，如果 case 居然走到了 trial，那就已经有哪里出了问题——大家都会努力争取 settlement。所以，按 trial win record 来评判，还有第二个荒唐之处）。

### Locality、fields 与 modern physics 皇冠上的明珠

抱歉，这篇文章还没写完。我很快会编辑，把“未完待续”的部分替换掉。

上次，我们谈到为什么需要一种 field theory，把一个 mathematical field 与 space 中的任意 point associating 起来。今天，我们要谈谈我们的 fields 可能是什么样的。我们会发现一些令人惊讶的东西！

我还想强调 locality，为此，让我们把 space time 看作一个 lattice，而不是通常的 continuous space。

![](https://danluu.com/images/su3su2u1/image_014.jpg)

这就是一个 lattice。现在想象它是 4 dimensional，而不是 2 dimensional。

现在，一个 field configuration 涉及在 space 中的每个 point 放置一个我们的 phasors。

这里就是一个 field configuration：

![](https://danluu.com/images/su3su2u1/image_015.jpg)

为了让我们的 action 是 local 的（从而与 special relativity 相容），我们要求，一个 lattice point 处的 action 只 depends on 该 point 处的 field，以及 neighboring points 处的 fields。

我们还需要确保保留先前文章中了解到的 symmetry——我们知道，phasor 的 amplitude 才是重要的，而且我们有可以 change 那个 phase angle 的 symmetry。

![](https://danluu.com/images/su3su2u1/image_016.jpg)

central point 的 Neighbors，用 dotted lines 标出。

我们可以通过 subtracting（taking a derivative）来 compare neighboring points。

![](https://danluu.com/images/su3su2u1/image_017.jpg)

抱歉，这张图有些模糊。 . 中间的 phasor - 左边的 phasor = 某个其他 phasor。

最后，我们需要 capture 的是 symmetry——记住，phasor 的 angle 对 predictions 并不重要——probabilities 全都与 amplitudes（phasor 的 length）有关。最简单的做法，就是要求我们在 field 的所有位置 adjust 所有 phasors 的 angle：

![](https://danluu.com/images/su3su2u1/image_018.jpg)

抱歉，拍到了我手的影子

总之，这张图展示了所有 phasors 的一个 transformation。这是可行的，但似乎有点奇怪——考虑一个这样的 configuration：

![](https://danluu.com/images/su3su2u1/image_019.jpg)

这是两个 separate localized field configurations——我们也许可以把它 interpret 为两个 particles。但如果我们只对左边的 particle 做 experiments，难道真的应该还得 adjust 右边那个 particle 附近所有 fields 的 phase angle 吗？

也许我们真正想要的是一个 local symmetry。也就是一种 symmetry，让我们可以在任意 point individually rotate 一个 phasor 的 phase angle（而且只要我们愿意，对它们每一个都可以 differently 操作）。

_未完待续_