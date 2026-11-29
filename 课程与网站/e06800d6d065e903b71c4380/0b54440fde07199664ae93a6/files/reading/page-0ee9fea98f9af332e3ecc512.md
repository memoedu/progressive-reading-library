# 08导体棒所受的安培力

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/17%E7%94%B5%E7%A3%81%E6%84%9F%E5%BA%94/08%E5%AF%BC%E4%BD%93%E6%A3%92%E6%89%80%E5%8F%97%E7%9A%84%E5%AE%89%E5%9F%B9%E5%8A%9B)
- 1 安培力
  - [!important] 结论：有效长度为 $l$ 的金属棒，以有效速度 $v$ 切割匀强磁场磁感线时，金属棒所受安培力为 $F_{\mathrm{A}}=\dfrac{B^{2} l^{2}}{R+r} v$
  - 推导:
  - 导体棒切割磁感线，就会产生电动势 $$
    
    \mathscr{E}=B l v
    
    $$ 只要回路闭合，就会有感应电流 $$
    
    i=\frac{\mathscr{E}}{R+r}
    
    $$ 感应电流在磁场中，就会受安培力 $$
    
    F_{\mathrm{A}}=B i l=\frac{B^{2} l^{2} v}{R+r}
    
    $$ 请同学们记住最后这个表达式。
  - 这个表达式说明，安培力总是与棒的速度 $v$ 成正比，而这种问题中 $v$ 一般是在变化的，所以安培力一般是个变力。计算变力的冲量、做功量，都不能直接套公式，所以引起了如何求安培力冲量、安培力做功的问题。
  - 注意，$N$ 匝导体切割时，安培力公式变成 $F_{\mathrm{A}}=\dfrac{N^2 B^2 l^2 v}{R+r}$ ，多出来的系数因子是 $N^2$ 而不是 $N$ 。原因如下： $N$ 匝导体切割磁感线的动生电动势为
  - $$
    
    \mathscr{E}=N B l v
    
    $$
  - 每一匝都受到安培力，$N$ 匝的总安培力为
  - $$
    
    F_{\mathrm{A}}=N B i L
    
    $$
  - 于是，总安培力的表达式变成
  - $$
    
    F_{\mathrm{A}}=\frac{N^2 B^2 l^2 v}{R+r}
    
    $$
- 2 安培力的冲量 $I_{A}$ 和回路中通过的电量 $q$
  - 在安培力的表达式 $F_{\mathrm{A}}=\dfrac{B^{2} l^{2} v}{R+r}$ 两边同时取平均，得 $$
    
    \overline{F_{\mathrm{A}}}=\frac{B^{2} l^{2} \bar{v}}{R+r}
    
    $$ 那么，安培力的冲量 $$
    
    I_{\mathrm{A}}=\overline{F_{\mathrm{A}}} t=\frac{B^{2} l^{2} \bar{v}}{R+r} t
    
    $$ 注意，这里的 $\bar{v} t$ 正好可以凑成有意义的物理量——导体棒的位移 $x$ 。因此有如下结论： $$
    
    I_{\mathrm{A}}=\frac{B^{2} l^{2}}{R+r} x
    
    $$ 下面我们介绍另一个结论： $$
    
    I_{\mathrm{A}}=Bql
    
    $$ 通过回路某一截面的电量（以后我们叫它＂过电量＂） $$
    
    \left.\begin{array}{l}
    q=\bar{i} t \\
    i=\dfrac{B l v}{R+r} \Rightarrow \bar{i}=\dfrac{B l \bar{v}}{R+r}
    \end{array}\right\} \Rightarrow q=\bar{i} t=\dfrac{B l \bar{v}}{R+r} t=\dfrac{B l}{R+r} x=\frac{\Delta \phi}{R+r}
    
    $$ 对比这两个结论： $$
    
    \left.\begin{array}{l}
    q=\dfrac{B l}{R+r} x \\
    I_{\mathrm{A}}=\dfrac{B^{2} l^{2}}{R+r} x
    \end{array}\right\} \Rightarrow I_{\mathrm{A}}=Bql
    
    $$ 总结一下这个小节我们必须记住的结论：
  - 用运动学量（ $v$ 和 $x$ ）计算安培力及其冲量 $\left\{\begin{array}{l}F_{\mathrm{A}}=\dfrac{B^{2} l^{2}}{R+r} v \\ I_{A}=\dfrac{B^{2} l^{2}}{R+r} x\end{array}\right.$
  - 用电学量（ $i$ 和 $q$ ）计算安培力及其冲量 $\left\{\begin{array}{l}F_{\mathrm{A}}=B i l \\ I_{\mathrm{A}}=B q l\end{array}\right.$
- 3 安培力的功 $W_{A}$
  - [!important]
  - 结论：安培力做负功，使得金属棒机械能减少，转化为回路的电能。
  - 下面我们先从宏观图景推导这个结论：
  - 设有一处于磁感应强度为 $B$ 的匀强磁场中的无电阻理想回路，一根有效长度为 $L$ 的金属棒以瞬时速度 $v$ 切割磁感线，回路中某一时刻的瞬时电流为 $i$ 。
  - 在极短的时间 $\mathrm{d} t$ 内，金属棒发生的位移为
  - $$
    
    \mathrm{d} x=v \mathrm{~d} t
    
    $$
  - 金属棒所受的瞬时安培力方向与运动方向相反，大小为
  - $$
    
    F_{\mathrm{A}}=B i L
    
    $$
  - 安培力在 $\mathrm{d} t$ 时间内做的功为
  - $$
    
    \begin{equation*}
    \mathrm{d} W_{\mathrm{A}}=-F_{\mathrm{A}} \mathrm{~d} x=-B i L(v \mathrm{~d} t)=-B L v i \mathrm{~d} t \tag{1}
    \end{equation*}
    
    $$
  - 根据法拉第电磁感应定律，金属棒在这一时刻产生的电动势为：
  - $$
    
    \mathscr{E}=B L v
    
    $$
  - 金属棒提供给回路的电能，等于非静电力对电荷做的功。在 $\mathrm{d} t$ 时间内，流过回路横截面的电荷量为
  - $$
    
    \mathrm{d} q=i \mathrm{~d} t
    
    $$
  - 回路中产生的电能为：
  - $$
    
    \begin{equation*}
    \mathrm{d} E=\mathscr{E} \mathrm{d} q=(B L v)(i \mathrm{~d} t)=B L v i d t \tag{2}
    \end{equation*}
    
    $$
  - 对比式（1）和式（2）可得：
  - $$
    
    -\mathrm{d} W_{\mathrm{A}}=\mathrm{d} E
    
    $$
  - 下面我们从微观图景来推导同一结论：
  - 设导体的自由电子数密度为 $n$ ，电子电量为 $e$ ，金属棒横截面积为 $S$ 。电子一方面随棒速度运动，速度为 $v$ ，此外还有沿棒方向速度为 $u$ 的定向移动（这个定向运动形成电流）。
  - 电流可表示为
  - $$
    
    i=nSeu
    
    $$
  - 整个金属棒内的自由电子总数为
  - $$
    
    N=n S L
    
    $$
  - 电子在磁场中受到的洛伦兹力 $f$ 永远垂直于其合速度，因此洛伦兹力对电子绝不做总功。将洛伦兹力分解为两个分力：产生电动势的非静电力 $f_1$ 和产生安培力的 $f_2$ 。 ![](<../_assets/89bc1000899c0d0b77a4be256b951b170583ff6fe9aa51456da171b3cdf9930e.png>) [SVG 原图](https://bojian.cc/%E9%99%84%E4%BB%B6%E6%96%87%E4%BB%B6%E5%A4%B9/006.svg) （1）产生电动势的非静电力 $f_1$ 由速度 $v$ 引起，方向沿金属棒，大小为
  - $$
    
    f_1=e v B
    
    $$
  - 在 $\mathrm{d} t$ 时间内，电子沿棒定向移动的位移为
  - $$
    
    \mathrm{d} y=u \mathrm{~d} t
    
    $$
  - $f_1$ 对单个电子做的正功为：
  - $$
    
    \mathrm{d} W_1=f_1 \mathrm{~d} y=e v B(u \mathrm{~d} t)
    
    $$
  - 所有 $N$ 个电子的非静电力做功总和，即宏观上产生的电能为
  - $$
    
    \mathrm{d} E=N \cdot \mathrm{~d} W_1=(n S L) \cdot e v B u \mathrm{~d} t=(n S e u) \cdot B L v \mathrm{~d} t=i B L v \mathrm{~d} t=i B L \mathrm{~d} x=F_{\mathrm{A}} \mathrm{~d} x
    
    $$
  - $f_1$ 对电子做正功，对棒不做功。
  - （2）产生安培力 $f_2$ 由定向移动速度 $u$ 引起，方向与运动方向相反，大小为
  - $$
    
    f_2=e u B
    
    $$
  - 在 $\mathrm{d} t$ 时间内，电子随棒运动的位移为
  - $$
    
    \mathrm{d} x=v \mathrm{~d} t
    
    $$
  - $f_2$ 对单个电子做的负功为：
  - $$
    
    \mathrm{d} W_2=-f_2 \mathrm{~d} x=-e u B(v \mathrm{~d} t)
    
    $$
  - 所有 $N$ 个电子的 $f_2$ 做功总和：
  - $$
    
    \mathrm{d} W_A=N \cdot \mathrm{~d} w_2=(n S L) \cdot(-e u B v \mathrm{~d} t)=-(n S e u) \cdot B L v \mathrm{~d} t=-i B L v \mathrm{~d} t=-F_{\mathrm{A}} \mathrm{~d} x
    
    $$
  - $f_2$ 对电子做负功，对棒也做负功。这里，我们对微观图景做个更详细的解释：电子受到向后的 $f_2$ ，就会堆积在金属棒的后侧壁，而金属棒的前侧壁就会缺少电子，从而产生一个向后指的附加电场 $E^{\prime}$ 。这和磁场中的霍尔效应是类似的。在这个附加场的作用下，电子的积累也会很快达到动态平衡。平衡的条件是：
  - $$
    
    f_2=e E^{\prime}
    
    $$
  - 当平衡时，金属晶格（金属阳离子组成）就会受到这个附加电场的作用。它的大小是
  - $$
    
    N e E^{\prime}=N f_2=n S L e u B=B I L
    
    $$
  - 这正是安培力的实质。
  - （3）$f_2$ 对棒做负功，同时 $f_1$ 对电子做正功，这两个功的绝对值相等，这样洛伦兹力总功虽然为 $0$ ，但实现了将机械能转化为电能的效果。
