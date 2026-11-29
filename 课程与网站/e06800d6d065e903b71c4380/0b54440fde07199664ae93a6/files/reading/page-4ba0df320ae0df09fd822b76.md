# 流体连续作用

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E6%B5%81%E4%BD%93%E8%BF%9E%E7%BB%AD%E4%BD%9C%E7%94%A8)
- 流体连续冲击表面时，如何求出其对表面产生的冲击力 $F$ 呢？可以想象，这个力与流量、冲击前后流体速度的变化有关。下面我们证明一个结论：
- [!important] 冲击力就等于质量流量和速度变化量的乘积。
- 流量有两种定义方式，一种是质量流量，一种是体积流量。
- **质量流量** $q_{m}$，即单位时间内流过横截面的液体质量： $$
  
  \begin{align*}
  q_{m}=\dfrac{\Delta m}{\Delta t} \tag{质量流量的定义式}
  \end{align*}
  
  $$ **体积流量** $q_{V}$，即单位时间内流过横截面的液体体积 $V$ : $$
  
  \begin{align*}
  q_{V}=\dfrac{\Delta V}{\Delta t} \tag{体积流量的定义式}
  \end{align*}
  
  $$ 若设流速为 $v$，流道的横截面积为 $S$，则 $$
  
  \begin{align*}
  \Delta V=Sv\Delta t
  \end{align*}
  
  $$ ![](<../_assets/09c62f8d109ca68c2eabbef1ca83efc384c11b93bbd0fd3318d1b075542a9393.png>) 那么，体积流量 $$
  
  \begin{align*}
  q_{V}=Sv\tag{体积流量的决定式}
  \end{align*}
  
  $$ 由于 $$
  
  \begin{align*}
  \Delta m=\rho \Delta V
  \end{align*}
  
  $$ 因此 $$
  
  \begin{align*}
  q_{m}=\rho q_{V}=\rho Sv \tag{质量流量的决定式}
  \end{align*}
  
  $$ 也就是说，质量流量和体积流量，可以通过流体密度 $\rho$ 进行换算。
- 计算流体冲击力要用到微元法。设冲击前流体的速度为 $v_1$ ，冲击后流体速度变成 $v_2$（一般假设 $v_2=0$ ）。选择一小段时间 $\Delta t$ ，这段时间内冲击到固体表面的流体质量 $\Delta m =q_{m} \Delta t$ ，对这个质量微元列写动量定理，即 $$
  
  F \Delta t=\Delta m\left(\Delta v\right)
  
  $$ 于是得到 $$
  
  \begin{align*}
  F=\dfrac{\Delta m}{\Delta t}\Delta v=q_{m}\Delta v
  \end{align*}
  
  $$
- [!example] 例 1 喷泉喷出的水柱将一质量为 $M$ 的玩具稳定地悬停在空中。假设水柱从横截面积为 $S$ 的喷口持续以速度 $v_0$ 竖直向上喷出。玩具底部为平板，面积略大于 $S$ ，水柱冲击到玩具底板后，在竖直方向的水的速度变为 $0$ ，在水平方向朝四周均匀散开。忽略空气阻力，已知水的密度为 $\rho$ ，重力加速度的大小为 $g$ 。求： （1）喷泉在单位时间内喷出的水的质量。 （2）玩具在空中悬停时，其底面相对于喷口的高度。
- 【解析】 （1）取单位时间 $\mathrm{d} t$ ，设单位时间内喷出的水质量为 $\mathrm{d} m$ ,则 $$
  
  \begin{gathered}
  \mathrm{d} m=\rho \mathrm{d} V=\rho S \mathrm{~d} h=\rho S v_0 \mathrm{~d} t \\
  \Rightarrow \frac{\mathrm{~d} m}{\mathrm{~d} t}=\rho S v_0
  \end{gathered}
  
  $$ （2）设所求高度为 $h$ ，取质量为 $\mathrm{d} m$ 的水为研究对象，设其到达底板时具有向上的速度 $v_1$ ，与玩具底板的相互作用力大小为 $F$ 。
- $\mathrm{d} m$ 从喷口喷出到达底板的过程： $$
  
  2 g h=v_0^2-v_1^2
  
  $$ $\mathrm{d} m$ 与玩具碰撞的极短过程： $\mathrm{d} m$ 是一无穷小量，故其重力可以忽略，此外它还受到玩具施加的向下的力 $F$ ，在这个力的作用下，速度由向上的 $v_1$ 减小为 $0$ 。取向上为正方向，对 $\mathrm{d} m$ 列动量定理： $$
  
  -F \mathrm{~d} t=0-m v_1
  
  $$ 取玩具为研究对象，它处于平衡态，则有 $$
  
  F=M g
  
  $$ 综上可解出 $$
  
  h=\frac{v_0^2}{2 g}-\frac{M^2 g}{2 \rho^2 v_0^2 S^2}
  
  $$
- [!example] 例2
- 风力发电机可以将风能（气流的动能）转化为电能。已知某风力发电机叶轮的有效受风面积为 $S$ ，风速为 $v$ 的空气与叶轮作用后速度变为 $0$ 。正常发电时，风力发电机将风能转化为电能的效率为定值 $\eta$，空气密度为 $\rho$ 。请建立风力发电机发电功率 $P$ 的解析式。
- 【解析】 取单位时间 $\mathrm{d} t$，打在叶轮上的空气质量为 $$
  
  \begin{align*}
  \mathrm{d}m=\rho Sv\mathrm{d}t\tag{1}
  \end{align*}
  
  $$ 作用前后，动能变化量 $$
  
  \begin{align*}
  \mathrm{d} E_{\mathrm{k}}=-\dfrac{1}{2}(\mathrm{d}m)v^{2}=-\dfrac{1}{2}\rho Sv^{3}\mathrm{d}t \tag{2}
  \end{align*}
  
  $$ 转化成电能 $$
  
  \begin{align*}
  \mathrm{d}E=\eta (-\Delta E_{\mathrm{k}})=\dfrac{1}{2}\eta\rho Sv^{3}\mathrm{d}t
  \end{align*}
  
  $$ 电功率 $$
  
  \begin{align*}
  P=\dfrac{\mathrm{d}E}{\mathrm{d} t}=\dfrac{1}{2}\eta \rho Sv^{3}
  \end{align*}
  
  $$ 【讨论】
- 如果空气与叶轮作用后，速度真的变成了 $0$，那么空气将不断地堆积在叶片的后方，这将阻碍后续空气通过叶轮，前方高速吹来的风不会再乖乖钻进叶轮，而是会直接从发电机外侧绕行。实际上，流体力学中有一条“贝茨定律”，它指出，当穿过叶轮后的风速降低到 $\dfrac{1}{3}v$ 时，风能的利用率可以达到极大值 $\dfrac{16}{27} \approx 59.3\%$。
- 假设风速为 $v$ 的空气与叶轮作用后速度变为 $\dfrac{1}{3}v$ ，我们用流体力学理论再来求解电功率 $P$。 $(1)$ 式变为 $$
  
  \begin{align*}
  \mathrm{d}m=\rho S\dfrac{v+\dfrac{1}{3}v}{2}\mathrm{d}t=\dfrac{2}{3}\rho Sv\mathrm{d}t
  \end{align*}
  
  $$
- $(2)$ 式变为 $$
  
  \begin{align*}
  \mathrm{d}E_{\mathrm{k}}=\dfrac{1}{2}(\mathrm{d}m)[(\dfrac{1}{3}v)^{2}-v^{2}]=-\dfrac{8}{27}\rho Sv^{3}\mathrm{d}t
  \end{align*}
  
  $$ 最终结果变为 $$
  
  \begin{align*}
  P=\dfrac{8}{27}\eta \rho Sv^{3}
  \end{align*}
  
  $$
- AI生成内容：贝茨定律的推导过程 [↗](<../全书大纲.md#page-6dd09e8efe31c1a44c8e28d2>)
