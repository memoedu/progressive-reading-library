# 28一元微积分

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/01%E6%95%B0%E5%AD%A6%E5%9F%BA%E7%A1%80/28%E4%B8%80%E5%85%83%E5%BE%AE%E7%A7%AF%E5%88%86)
- 1 变化率
  - 一个量如果随着时间的流逝会发生改变，就称为变量，否则称为恒量。
  - 设有一变量 $x$ ，初始值为 $x_{1}$ ，经过一段时间后，值变成了 $x_{2}$ ，定义 $\Delta x=x_{2}-x_{1}$ 为 $x$ 在此过程中的变化量（或叫增加量、增量）。
  - 变量随时间变化的规律，可以用函数 $x=f(t)$ 来描述。只要给定时刻 $t$ ，就能通过函数 $f$ 确定变量在 $t$ 时刻的值。
  - 我们感兴趣的问题包括：
  - 1. 在某个过程中，$x$ 是增大还是减小？这是变化方向的问题，定性判断即可。
  - 2. $x$ 增大了多少？减小了多少？这是变化量的问题，需要定量计算。
  - 3. 变化是缓慢的还是急剧的？这是变化率的问题。
  - 定义变量 $x$ 在某一过程中的平均变化率为 $\dfrac{\Delta x}{\Delta t}$ 。当 $\Delta t \rightarrow 0$ 时，$\dfrac{\Delta x}{\Delta t}$ 表示的就是瞬时变化率$\lim _{\Delta t \rightarrow 0} \dfrac{\Delta x}{\Delta t}$。
- 2 导数
  - 下面，我们通过二次函数 $x=t^{2}$ 来初步窥探导数这个概念。 ![](<../_assets/4abdea78b865c4149927e3546a402c1ab67e5e5134faaea418c3f5dc4188a9d0.png>)
  - 我们在 $P(1,1)$ 这个点附近做如下的研究：
  - 让点 $P$ 沿着函数图线向右移动到 $P_{1}, t$ 的变化量是 $\Delta t, x$ 的变化量是 $\Delta x$ 。
  - 当 $\Delta t$ 取不同值时，$\Delta x$ 的值会有变化，如下表所示： ![](<../_assets/3231ff6f23c7e219326d63619953abd3a50aafa7445898e14b84086ae5fccbba.png>) 从表中我们看出，随着 $\Delta t$ 的减小，$\Delta x$ 也在减小，但是比值 $\dfrac{\Delta x}{\Delta t}$ 却趋近于一个固定值 $2$ 。 现在我们用字母计算代替上述的数值计算，来推导一下 $\dfrac{\Delta x}{\Delta t}$ 。 $$
    \dfrac{\Delta x}{\Delta t}=\dfrac{t_{1}^{2}-t_{0}^{2}}{t_{1}-t_{0}}=\dfrac{\left(t_{1}+t_{0}\right)\left(t_{1}-t_{0}\right)}{t_{1}-t_{0}}=t_{1}+t_{0}=2 t_{0}+\Delta t
    $$ 其中 $t_{0}=1$ ，而 $\Delta t$ 无限接近于 $0$。我们可以直观感觉到 $2 t_{0}+\Delta t$ 会无限接近于 $2 t_{0}$ 。
  - 这里的 $\dfrac{\Delta x}{\Delta t}$ 从几何意义上讲，是割线段 $P_{1} P$ 的斜率。而当 $P_{1}$ 和 $P$ 无限接近时，割线也过渡为切线。于是我们求出的 $2 t_{0}$ ，表示的就是 $P$ 处的切线斜率。
  - 总结一下，通过上面一大段工作，最终得到的成果是：
  - [!note] 在 $x=t^{2}$ 的图像上，横坐标为 $t_{0}$ 的点处，切线斜率为 $2 t_{0}$ 。
  - 如果我们把切线斜率 $k$ 理解为横坐标的函数，则 $k(t)=2 t$ 。在数学上，我们把 $2 t$ 这个函数叫做 $x=t^{2}$ 的导函数（简称导数）。求一个函数的导函数，叫做求导。常用 $x^{\prime}$ 表示对函数 $x$ 求导。
  - 现在我们用更抽象的语言记录上面的成果：
  - [!note] 已知$x=t^{2}$ ， 则$x^{\prime}=2 t$。
  - 数学工作者重复上述过程，对各种函数进行了求导。高中物理课中主要用以下几条：
  - 初等函数的求导公式：
  - $$
    \left(x^{n}\right)^{\prime}=n x^{n-1}
    $$
  - $$
    (\sin x)^{\prime}=\cos x
    $$
  - $$
    (\cos x)^{\prime}=-\sin x
    $$
  - $$
    \left(\mathrm{e}^{x}\right)^{\prime}=\mathrm{e}^{x}
    $$
  - 和、积、商的求导：
  - $$
    (f+g)^{\prime}=f^{\prime}+g^{\prime}
    $$
  - $$
    (f g)^{\prime}=f^{\prime} g+f g^{\prime}
    $$
  - $$
    \left(\frac{f}{g}\right)^{\prime}=\frac{f^{\prime} g-f g^{\prime}}{g^{2}}
    $$
  - 复合函数的求导：
  - $$
    
    f(g(x))^{\prime}=f^{\prime}(g) g^{\prime}(x)
    
    $$ 举个例子： $$
    
    \left(\sin x^{2}\right)^{\prime}=\cos x^{2} \cdot\left(x^{2}\right)^{\prime}=2 x \cos x^{2}
    
    $$
- 3 微分
  - 微分是对变量 $x$ 实施的一种运算，对变量 $x$ 进行微分运算的结果用符号 $\mathrm{d} x$ 表示。
  - $\mathrm{d} x$ 表示变量 $x$ 的微小变化。例如 $\mathrm{d} t$ 表示 $t$ 的微小变化，代表一段无限接近 $0$ 的时长，是＂一刹那、一瞬间＂这些概念的数学表示。
  - 在比较难的物理问题中，经常使用微元法。微元法核心是＂分割、近似、求和、取极限＂。面对复杂物理量（如变力做功、曲线运动位移等），先将研究对象（如位移区间、力的作用过程）无限细分，取微元段（对应微分 $\mathrm{d} x, \mathrm{~d} t$ 等），在微元内将物理量近似为恒量（如微元位移内力近似恒力），再通过积分把微元上的＂恒量作用＂累加，得到全局物理量，实现从＂变＂到＂不变＂、从局部到整体的转化，是解决连续变化物理问题的有力工具。
  - 以下微分运算法则要熟悉： $$
    \mathrm{d} y=y^{\prime} \mathrm{d} x \Leftrightarrow y^{\prime}=\frac{\mathrm{d} y}{\mathrm{~d} x}
    $$ 例如：
  - $\mathrm{d}\left(x^{2}\right)=\left(x^{2}\right)^{\prime} \mathrm{d} x=2 x \mathrm{~d} x$
  - $\mathrm{d}(\sin x)=(\sin x)^{\prime} \mathrm{d} x=\cos x \mathrm{~d} x$ $$
    \mathrm{d}(x+y)=\mathrm{d} x+\mathrm{d} y
    $$ 例如：
  - $\mathrm{d}\left(x^{2}+\sin x\right)=\mathrm{d}\left(x^{2}\right)+\mathrm{d}(\sin x)=2 x \mathrm{~d} x+\cos x \mathrm{~d} x$
  - $\mathrm{d}\left(x^{2}+1\right)=\mathrm{d}\left(x^{2}\right)+\mathrm{d}(1)=2 x \mathrm{~d} x+0=2 x \mathrm{~d} x$ （3） $$
    \mathrm{d}(u v)=v \mathrm{~d} u+u \mathrm{~d} v
    $$ 例如：
  - $\mathrm{d}\left(x^{2} \sin x\right)=\sin x \mathrm{~d}\left(x^{2}\right)+x^{2} \mathrm{~d}(\sin x)=2 x \sin x \mathrm{~d} x+x^{2} \cos x \mathrm{~d} x$
  - 矢量也可以被微分，微分的结果仍然是一个矢量。比如，一辆汽车正在加速，则其速度 $\boldsymbol{v}$ 是一个变化的矢量， $\mathrm{d} v$ 可以描述汽车速度在极短的时间 $\mathrm{d} t$ 内的幅度非常小的一个增加量。
  - 对物理公式两侧同时进行微分运算的例子：
  - $Q=C U \Rightarrow \mathrm{~d} Q=\mathrm{d}(C U)=C \mathrm{~d} U+U \mathrm{~d} C$
  - $p V=\nu R T \Rightarrow \mathrm{~d}(p V)=\nu R \mathrm{~d} T \Rightarrow p \mathrm{~d} V+V \mathrm{~d} p=\nu R \mathrm{~d} T$
- 4 小量近似
  - 简单介绍一下高等数学中泰勒展开的简单应用。
  - 当 $x \rightarrow 0$ 时，
  - $\sin x \rightarrow x-\dfrac{1}{6} x^{3}$
  - $\cos x \rightarrow 1-\dfrac{1}{2} x^{2}$
  - $\tan x \rightarrow x+\dfrac{1}{3} x^{3}$
  - $(1+x)^{n} \rightarrow 1+n x$
  - [!question] 例题1 近似地计算下列数值： （1） $\sin 0.01$ （2） $\cos 0.005$ （3） $\tan 0.02$ （4） $1.01^{2}$ （5） $0.99^{3}$ （6）$\dfrac{1}{0.999}$ （7）$\sqrt{1.02}$
  - 解： （1） $\sin 0.01 \approx 0.01$ （2） $\cos 0.005 \approx 1-\frac{1}{2} 0.005^{2} \approx 1$ （3） $\tan 0.02 \approx 0.02$ （4） $1.01^{2}=(1+0.01)^{2} \approx 1+2(0.01)=1.02$ （5） $0.99^{3}=(1-0.01)^{3} \approx 1-3(0.01)=0.97$ （6）$\dfrac{1}{0.999}=(1-0.001)^{-1} \approx 1+0.001=1.001$ （7）$\sqrt{1.02}=(1+0.02)^{\frac{1}{2}} \approx 1+0.01=1.01$
