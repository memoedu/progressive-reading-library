# 02开普勒三定律

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/11%E5%A4%A9%E4%BD%93%E8%BF%90%E5%8A%A8/02%E5%BC%80%E6%99%AE%E5%8B%92%E4%B8%89%E5%AE%9A%E5%BE%8B)
- 1 开普勒第一定律(轨道定律)
  - [!note] 开普勒第一定律 行星沿椭圆轨道绕太阳运行，恒星位于椭圆的一个焦点上。
  - 如图所示，三种颜色分别代表三个行星的轨道，绿色轨道的焦点是 $F$ 和 $E$ ，橙色轨道的焦点是 $F$ 和 $A$ ，红色轨道的焦点是 $F$ 和 $B$ ，这些轨道的形状都是椭圆，并且拥有公共的焦点 $F$ ，恒星就在公共焦点上。 ![](<../_assets/9332a6988603cf261aa8099aef9b31c915acec3b6abdce111d21791de11b9bb4.png>)
  - 现代天文学指出，除了椭圆轨道，还有双曲线轨道和抛物线轨道。
  - 椭圆轨道是封闭的，环绕天体做周期性运动；而双曲线轨道和抛物线轨道则是开放的，环绕天体不能真正＂环绕＂恒星运动，只能从遥远的星空逐渐靠近恒星，一睹其芳容，从旁掠过后，义无反顾地奔向茫茫的宇宙。
  - 如图所示，绿色是椭圆轨道，蓝色是抛物线轨道，黑色是双曲线轨道。环绕天体的轨道都是圆锥曲线，中心天体位于这些圆锥曲线共同的焦点上。 ![](<../_assets/dc231e3dded15358375650acf53bab2c5fc12fc86731aa5db1e8dd55b0be49d6.png>)
  - 关于椭圆轨道的参数，请掌握以下数学知识：
  - （1）半长轴 $a$ 、半短轴 $b$ 和焦距 $c$ 的关系： $$
    
    a^{2}=b^{2}+c^{2}
    
    $$ （2）近日点距离 $p$ ，远日点距离 $q$ 满足的恒等式： $$
    
    \left\{\begin{array}{l}
    p+q=2 a \\
    p q=b^{2}
    \end{array}\right.
    
    $$ ![](<../_assets/ad5f9c46fd2414554324c8b8d1371f724b3b88d241cff2290f072673cd824321.png>)
  - 为了简化研究，当离心率 $e=\dfrac{c}{a}$ 趋近于 0 时，椭圆退化为圆，此时 $a=b=R$ 。这也是我们后续大多数定量计算的物理模型基础。
- 2 开普勒第二定律（面积定律）
  - [!note] 开普勒第二定律 行星与太阳的连线（径矢）在相等时间内扫过相等的面积，即 $$
    
    > \frac{\Delta S}{\Delta t}=C
    > 
    $$
  - 椭圆的面积公式为 $S=\pi a b$ ，行星绕太阳一周的时长为公转周期 $T$ ，因此 $$
    
    C=\frac{\pi a b}{T}
    
    $$ ![](<../_assets/be940e9b8975b9e6541e1c108cb317be4c66246a3c6a64b7da96dd90225d40f8.png>)
  - 如果取一小段极短的时长 $\Delta t$ 研究，径矢扫过的图形近似为扇形，其圆心角为 $\Delta \theta$ ，面积为 $\Delta S= \dfrac{1}{2} r v \Delta t$ ，于是 $$
    
    C=\frac{\Delta S}{\Delta t}=\frac{1}{2} r v
    
    $$ 这说明 $r$ 较大时，$v$ 较小；反之，$r$ 较小时，$v$ 较大。以地球为例，地球在近日点处公转线速度最大；在远日点处公转线速度最小。
  - 以上，我们从面积$S$的平均变化率和瞬时变化率入手，得到了两组$C$的表达式，联立可得： $$
    
    \begin{align*}
    \dfrac{\pi ab}{T}=\dfrac{1}{2}rv
    \end{align*}
    
    $$
  - 在中环系统中，线速度$v$和半径$r$之间存在关系$$
    v=\sqrt{\dfrac{G M}{r}}
    $$ 则 $$
    
    C=\frac{1}{2} \sqrt{G M r}
    
    $$ 这说明$r$越大，$C$ 越大。
- 3 开普勒第三定律（周期定律）
  - [!note] 开普勒第三定律 行星椭圆轨道的半长轴 $a$ 与行星绕太阳公转的周期 $T$ 成正比，即 $$
    
    > \frac{a^{3}}{T^{2}}=k
    > 
    $$
  - 如果把行星的轨道近似为正圆，则它的半长轴就是正圆的半径 $r$ ，此时 $$
    
    k=\frac{r^{3}}{T^{2}}=\frac{r^{3} \omega^{2}}{4 \pi^{2}}=\frac{r^{3}}{4 \pi^{2}} \frac{G M}{r^{3}}=\frac{G M}{4 \pi^{2}}
    
    $$
  - [!question] 例题1 设一小行星的近日点距离 $p=2 \mathrm{AU}$ ，远日点距离 $q=6 \mathrm{AU}$ ，求： （1）它的公转周期 $T$（以 a 为单位）； （2）它和太阳的连线在单位时间内扫过的面积大小（以 $\mathrm{AU}^{2} / \mathrm{a}$ 为单位） 解： （1）小行星轨道的半长轴
  - $$
    
    > a=\frac{p+q}{2}=4 \mathrm{AU}
    > 
    $$
  - 地球的轨道半长轴 $a_{\mathrm{e}}=1 \mathrm{AU}$ ，地球的公转周期 $T_{\mathrm{e}}=1 \mathrm{a}$ 由开普勒第三定律得
  - $$
    
    > \left(\frac{T}{T_{\mathrm{e}}}\right)^{2}=\left(\frac{a}{a_{\mathrm{e}}}\right)^{3} \Rightarrow\left(\frac{T}{1 \mathrm{a}}\right)^{2}=\left(\frac{4}{1}\right)^{3}=64 \Rightarrow T=8 \mathrm{a}
    > 
    $$
  - （2）小行星轨道的半短轴
  - $$
    
    > b=\sqrt{p q}=2 \sqrt{3} \mathrm{AU}
    > 
    $$
  - 由开普勒第二定律得
  - $$
    
    > \frac{\Delta S}{\Delta t}=\frac{\pi a b}{T}=\frac{\pi \cdot 4 \cdot 2 \sqrt{3}}{8}=\sqrt{3} \pi \mathrm{AU}^{2} / \mathrm{a}
    > 
    $$
- 4 中心力场中轨道方程的推导(强基选学)
  - 在高中物理的常规教学中，为了简化数学处理，常将天体轨道理想化为圆轨道。但在更一般的物理情形下，若初始速度不满足圆轨道条件，天体的真实运动轨迹需要通过严格的力学推导予以确认。以下内容基于牛顿力学，利用极坐标系与微积分工具，对一般引力场中质点的运动规律进行严密的理论论证。
  - 4.1 数学知识基础
    - 请参看21极坐标系中的位矢、速度、加速度 [↗](<../全书大纲.md#page-48a80165e8aaf2929a32da76>)，这里我们直接利用数学结论：径向加速度分量为$a_{\rho}=\ddot{r}-r \dot{\theta}^{2}$，横向加速度分量为$a_{\theta}=2 \dot{r} \dot{\theta}+r \ddot{\theta}$。
  - 4.2 角动量方程
    - 环绕天体的横向加速度为 $0$ ，则 $$
      m\left(r\ddot{\theta} + 2\dot{r}\dot{\theta}\right) = 0
      $$ 两边同乘 $r$，即可将其改写为某物理量对时间的全导数形式： $$
      \dfrac{\mathrm{d}}{\mathrm{d}t}\left(mr^2\dot{\theta}\right) = 0
      $$ 这表明括号内的物理量在质点运动过程中保持恒定，该物理量即为**角动量** $J$，因此得出中心力场中的角动量守恒定律： $$
      J = mr^2\dot{\theta} = \text{const}\tag{1}
      $$ 由此可严格推导出开普勒第二定律（面积定律）：在微小时间 $\mathrm{d}t$ 内，径矢扫过的微小面积为 $\mathrm{d}S = \dfrac{1}{2} r \cdot (r\mathrm{d}\theta)$。
    - 定义面积速度为： $$
      \dfrac{\mathrm{d}S}{\mathrm{d}t} = \dfrac{1}{2}r^2\dfrac{\mathrm{d}\theta}{\mathrm{d}t} = \dfrac{1}{2}r^2\dot{\theta}
      $$ 代入角动量表达式，得到： $$
      \dfrac{\mathrm{d}S}{\mathrm{d}t} = \dfrac{J}{2m}
      $$ 由于对于特定的中心力场运动，角动量 $J$ 与质点质量 $m$ 均为常数，故面积速度恒定。这证明了开普勒第二定律本质上是中心力场中角动量守恒的几何推论。
  - 4.3 能量方程
    - 天体系统机械能守恒，则 $$
      E = E_{\mathrm{k}} + E_{\mathrm{p}}= \text{const}
      $$
    - 其中，动能 $E_{\mathrm{k}}= \dfrac{1}{2}mv^2$ 可展开为径向动能 $\dfrac{1}{2}m\dot{r}^2$ 与横向动能 $\dfrac{1}{2}m(r\dot{\theta})^2$ 之和。
    - 利用角动量的定义改写横向动能 $$
      \dfrac{1}{2}m(r\dot{\theta})^2=\dfrac{J^2}{2mr^2}
      $$ 得到系统的能量方程： $$
      E = \dfrac{1}{2}m\dot{r}^2 + \left( \dfrac{J^2}{2mr^2} - G\dfrac{Mm}{r} \right) = \text{const}\tag{2}
      $$
  - 4.4 轨道方程的求解
    - 联立式 $(1)$ 和式 $(2)$，消去时间参量$t$，求出轨迹方程$r(\theta)$。
    - 已知 $\dot{\theta} = \dfrac{J}{mr^2}$，引入 $u = \dfrac{1}{r}$ ，则$\dot{\theta} = \dfrac{Ju^2}{m}$。
    - 根据链式求导法则，径向速度 $\dot{r}$ 可以改写为对极角 $\theta$ 的导数： $$
      
      \begin{align*}
      \dot{r} &= \dfrac{\mathrm{d}r}{\mathrm{d}t} \\&= \dfrac{\mathrm{d}r}{\mathrm{d}\theta} \cdot \dfrac{\mathrm{d}\theta}{\mathrm{d}t} \\
      &= \dfrac{\mathrm{d}(1/u)}{\mathrm{d}\theta} \cdot \dfrac{Ju^2}{m}\\
      &=\left( -\dfrac{1}{u^2} \dfrac{\mathrm{d}u}{\mathrm{d}\theta} \right) \cdot \dfrac{Ju^2}{m}\\
      &=-\dfrac{J}{m}\dfrac{\mathrm{d}u}{\mathrm{d}\theta}
      \end{align*}
      
      $$ 将改写后的 $\dot{r}$ 和 $u = \dfrac{1}{r}$ 代入式$(2)$，得 $$
      E = \dfrac{1}{2}m \left( -\dfrac{J}{m}\dfrac{\mathrm{d}u}{\mathrm{d}\theta} \right)^2 + \dfrac{J^2}{2m}u^2 - GMmu
      $$ 整理可得：
    - $$
      E = \dfrac{J^2}{2m} \left[ \left(\dfrac{\mathrm{d}u}{\mathrm{d}\theta}\right)^2 + u^2 \right] - GMmu \tag{3}
      $$ 这已经是一个只含 $u$ 和 $\theta$ 的一阶非线性微分方程了。
    - 为了求解此微分方程，对等式两边同时关于 $\theta$ 求导（注意 $E$ 是常数，导数为 $0$）： $$
      0 = \dfrac{J^2}{2m} \left[ 2\dfrac{\mathrm{d}u}{\mathrm{d}\theta}\dfrac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + 2u\dfrac{\mathrm{d}u}{\mathrm{d}\theta} \right] - GMm\dfrac{\mathrm{d}u}{\mathrm{d}\theta}
      $$ 提出公因式 $\dfrac{\mathrm{d}u}{\mathrm{d}\theta}$： $$
      \dfrac{\mathrm{d}u}{\mathrm{d}\theta} \left[ \dfrac{J^2}{m} \left( \dfrac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + u \right) - GMm \right] = 0
      $$ 除了完美的圆轨道（$r$ 为常数，$\dfrac{\mathrm{d}u}{\mathrm{d}\theta} \equiv 0$）之外，对于一般轨道，括号内的项必须为零。整理得到 $$
      \dfrac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + u = \dfrac{GMm^2}{J^2}
      $$ 这是一个二阶常系数线性非齐次微分方程。其通解等于对应的齐次方程的通解加上一个特解。
    - 特解显然为：$u^* = \dfrac{GMm^2}{J^2}$
    - 齐次方程 $\dfrac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + u = 0$ 的通解为：$A\cos(\theta - \theta_0)$
    - 因此，$u(\theta)$ 的通解为： $$
      u(\theta) = \dfrac{GMm^2}{J^2} + A\cos(\theta - \theta_0)
      $$ 为了方便，我们选择恰当的极轴方向，使得极角 $\theta = 0$ 时质点恰好位于近日点（此时 $u$ 取最大值，$r$ 取最小值），这意味着相位角 $\theta_0 = 0$。于是： $$
      u(\theta) = \dfrac{GMm^2}{J^2} + A\cos\theta
      $$ 将其还原回空间极径 $r = \dfrac{1}{u}$： $$
      r = \dfrac{1}{\dfrac{GMm^2}{J^2} + A\cos\theta} = \dfrac{\dfrac{J^2}{GMm^2}}{1 + \dfrac{A J^2}{GMm^2}\cos\theta}
      $$ 对照圆锥曲线的标准极坐标方程 $r = \dfrac{p}{1 + e\cos\theta}$，我们立刻可以确认：
    - **半通径：** $p = \dfrac{J^2}{GMm^2}$
    - **离心率：** $e = \dfrac{A J^2}{GMm^2}$
    - 我们只需要把 $u = \dfrac{GMm^2}{J^2} + A\cos\theta$ 以及它的导数 $\dfrac{\mathrm{d}u}{\mathrm{d}\theta} = -A\sin\theta$ 代回式 $(3)$： $$
      \begin{align*} E &= \dfrac{J^2}{2m} \left[ (-A\sin\theta)^2 + \left(\dfrac{GMm^2}{J^2} + A\cos\theta\right)^2 \right] - GMm\left(\dfrac{GMm^2}{J^2} + A\cos\theta\right) \\
      &=\dfrac{J^2}{2m} \left[ A^2\sin^2\theta + \dfrac{G^2M^2m^4}{J^4} + 2A\dfrac{GMm^2}{J^2}\cos\theta + A^2\cos^2\theta \right] - \dfrac{G^2M^2m^3}{J^2} - GMmA\cos\theta\\
      &= \dfrac{J^2}{2m} \left( A^2 + \dfrac{G^2M^2m^4}{J^4} \right) - \dfrac{G^2M^2m^3}{J^2} \\&= \dfrac{J^2 A^2}{2m} - \dfrac{G^2M^2m^3}{2J^2}
      \end{align*}
      $$ 解得 $$
      A = \sqrt{\dfrac{2mE}{J^2} + \dfrac{G^2M^2m^4}{J^4}}
      $$ 代入前面得到的离心率表达式 $e = \dfrac{A J^2}{GMm^2}$，得
    - $$
      e = \dfrac{J^2}{GMm^2} \sqrt{\dfrac{2mE}{J^2} + \dfrac{G^2M^2m^4}{J^4}} = \sqrt{\dfrac{2EJ^2}{G^2M^2m^3} + 1}
      $$
    - 至此，轨道方程 $r = \dfrac{p}{1 + e\cos\theta}$ 被彻底、严密地推导出来，离心率 $e$ 与系统机械能 $E$ 的关系也彻底导出。
- 5 活力公式（强基选学）
  - 对于半径为 $r$ 的圆轨道，系统总能量为 $$
    E = -\dfrac{GMm}{2r}
    $$ 对于半长轴为 $a$ 的椭圆轨道，其总能量又是多少呢？先说结论，只需要把 $r$ 换成 $a$ ，即 $$
    E = -\dfrac{GMm}{2a}
    $$ **第一种证明方法**，利用上面推导轨道方程时得到的结论
  - 1. 半通径：$p = \dfrac{J^2}{GMm^2}$
  - 2. 离心率：$e = \sqrt{1 + \dfrac{2EJ^2}{G^2M^2m^3}}$
  - 此外，圆锥曲线的 $p$、 $e$ 与 $a$ 存在一个恒等式： $$
    p = a(1 - e^2)
    $$
  - 离心率公式两边平方： $$
    e^2 = 1 + \dfrac{2EJ^2}{G^2M^2m^3}
    $$ 移项并整理出 $E$： $$
    E = \dfrac{G^2M^2m^3}{2J^2}(e^2 - 1)
    $$ 由 $p = \dfrac{J^2}{GMm^2}\implies J^2 = pGMm^2$，将其代入上式，得 $$
    E = \dfrac{G^2M^2m^3}{2(pGMm^2)}(e^2 - 1)= \dfrac{GMm}{2p}(e^2 - 1)
    $$ 将 $p = a(1 - e^2)$ 代入分母： $$
    E = \dfrac{GMm}{2a(1 - e^2)}(e^2 - 1)= -\dfrac{GMm}{2a}
    $$ **第二种证明方法** ：在近日点和远日点列守恒方程。
  - 设椭圆轨道的近日点距离为 $r_1$，此时速度为 $v_1$；远日点距离为 $r_2$，此时速度为 $v_2$。根据椭圆的几何性质，长轴 $2a$ 就等于近日点与远日点距离之和： $$
    2a = r_1 + r_2
    $$ 天体在近日点和远日点时，速度方向均与径向垂直。
  - 1. 角动量守恒：$$
    m v_1 r_1 = m v_2 r_2 \implies v_2 = \dfrac{r_1}{r_2}v_1\tag{1}
    $$
  - 2. 机械能守恒： 设系统总能量为 $E$，则在这两点有 $$
    E = \dfrac{1}{2}mv_1^2 - G\dfrac{Mm}{r_1} = \dfrac{1}{2}mv_2^2 - G\dfrac{Mm}{r_2}
    $$ 约去 $m$ 得： $$
    \dfrac{1}{2}v_1^2 - G\dfrac{M}{r_1} = \dfrac{1}{2}v_2^2 - G\dfrac{M}{r_2}\tag{2}
    $$
  - 将式 $(1)$ 代入式 $(2)$，得 $$
    \dfrac{1}{2}v_1^2 - G\dfrac{M}{r_1} = \dfrac{1}{2}\left(\dfrac{r_1}{r_2}v_1\right)^2 - G\dfrac{M}{r_2}
    $$ $$
    \dfrac{1}{2}v_1^2 - \dfrac{1}{2}\dfrac{r_1^2}{r_2^2}v_1^2 = G\dfrac{M}{r_1} - G\dfrac{M}{r_2}
    $$ 提取公因式并通分： $$
    \dfrac{1}{2}v_1^2 \left( \dfrac{r_2^2 - r_1^2}{r_2^2} \right) = GM \left( \dfrac{r_2 - r_1}{r_1 r_2} \right)
    $$ 利用平方差公式展开左边的分子 $(r_2 - r_1)(r_2 + r_1)$。由于 $r_1 \neq r_2$，两边可以同时除以 $(r_2 - r_1)$： $$
    \dfrac{1}{2}v_1^2 \dfrac{r_2 + r_1}{r_2^2} = \dfrac{GM}{r_1 r_2}
    $$ 由此解出近日点的动能： $$
    \dfrac{1}{2}mv_1^2 = \dfrac{GMm r_2}{r_1(r_1 + r_2)}
    $$ 将上面求出的动能代回近日点的能量表达式 $E = \dfrac{1}{2}mv_1^2 - G\dfrac{Mm}{r_1}$ 中： $$
    E = \dfrac{GMm r_2}{r_1(r_1 + r_2)} - G\dfrac{Mm}{r_1}
    $$ 提出公因式 $G\dfrac{Mm}{r_1}$ 进行通分计算： $$
    
    \begin{align*}
    E &= G\dfrac{Mm}{r_1} \left( \dfrac{r_2}{r_1 + r_2} - 1 \right) \\&= G\dfrac{Mm}{r_1} \left( \dfrac{-r_1}{r_1 + r_2} \right)\\
    &= -\dfrac{GMm}{r_1 + r_2}\\
    &= -\dfrac{GMm}{2a}
    \end{align*}
    
    $$
  - 既然得到了系统的总能量，那么，根据机械能守恒定律，可得 $$
    \dfrac{1}{2}mv^2 - G\dfrac{Mm}{r} = -\dfrac{GMm}{2a}
    $$ 经代数移项整理，即可得到描述中心力场中质点速率与空间位置关系的公式 $$
    v = \sqrt{2GM \left(\dfrac{1}{r} - \dfrac{1}{2a}\right)}
    $$ 该公式在处理轨道动力学及航天器变轨计算（如霍曼转移等）时具有直接的应用价值。在已知目标椭圆轨道的半长轴 $a$ 以及质点距力心距离 $r$ 的前提下，可直接计算出对应位置的瞬时速率，避免了繁琐的联立求解过程。
  - 这一结论在天体力学中被称为**活力公式**（Vis-viva equation）。活力（Vis-viva）其实是动能概念的前身。莱布尼茨提出用 $mv^2$ 来度量物体的运动，并称之为活力。直到19世纪，加入系数 $\dfrac{1}{2}$ 后才演变为现代的动能概念。由于天体力学发展极早，这个直接描述天体速度平方（$v^2$）与空间位置关系的方程，保留了这一块“历史化石”，故沿用古称定名为“活力公式”。
  - 活力公式深刻地揭示了引力场中的一个普适规律：对于给定中心天体的任意束缚态或非束缚态轨道，质点在某一点的瞬时速率，仅仅取决于它当前到力心的距离 $r$ 以及轨道的半长轴 $a$。我们甚至可以用它来统摄所有轨道模型：
  - 当 $a = r$ 时，公式退化为 $v = \sqrt{\dfrac{GM}{r}}$，这正是**圆轨道**（第一宇宙速度）的速率公式。
  - 当 $a \to \infty$ 时，椭圆被‘拉断’成为抛物线（刚好不再受束缚），公式退化为 $v = \sqrt{\dfrac{2GM}{r}}$，这正是**逃逸速度**（第二宇宙速度）的公式。
