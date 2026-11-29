# 瞬心

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/10%E5%88%9A%E4%BD%93%E7%9A%84%E5%AE%9A%E8%BD%B4%E8%BD%AC%E5%8A%A8/%E7%9E%AC%E5%BF%83)
- 如果在刚体上选取一个在所考察瞬间**速度为零**的点作为基点 $A$，那么求解刚体上任意一点 $B$ 的速度就会变得非常直接。
- 对于作一般平面运动的刚体，这样选取的点 $A$ 被称为**瞬时速度中心**（简称**瞬心**，英文教材中常用 IC 表示，是instantaneous center的缩写）。
- 在选取瞬心后，刚体上每个点都是在绕着瞬心作**圆周运动**。
- 例如，在下图所示的自行车车轮中，瞬心位于车轮与地面的接触点（因为一般情况车轮是相对地面做无滑滚动的）。观察照片可以发现，接触点附近的辐条看起来相对清晰，而车轮顶部的辐条则因为线速度更大而变得模糊。如果我们在脑海中想象，车轮在这一瞬间被一根大头针“钉”在了这个接触点上（即整个车轮正绕着该接触点转动），那么车轮上任意一点的速度都可以直接用 $v = \omega r$ 来求解。在实际计算时，各点到瞬心的径向距离 $r$ 需要通过车轮的几何关系来确定。
- ![](<../_assets/45eb628b9cd09a80215e7a7a7021e148733f2f569123200a6d766df80844afce.png>)
- 此图出自R.C.Hibbeler所著Engineering Mechanics-Dynamics (14th Edition) 。这是一本非常出色的工程力学教材，书中到处都是这样细腻、严格的插图，阅读这样的教材真是一种享受。
- 例题
- 如图所示，半径为$r=2 ~\mathrm{m}$的轮子在地面无滑滚动，求$B$点的对地速度$v_{B}$。
- ![](<../_assets/3077f5c2957db25c10f889c903cb862c0699a04b3c5f418a21ab205ef8169a7c.png>)
- 解：
- 把$B$点的对地速度$v_{B}$分解为两个速度：$B$相对于圆心$O$的速度$v_{BO}$，以及圆心相对于地面的速度$v_{O}$，则 $$
  
  \begin{align*}
  \boldsymbol{v_{B}}=\boldsymbol{v_{BO}} +\boldsymbol{v_{O}
  }
  \end{align*}
  
  $$ 注意，$P$点的对地运动也可以照此方式分解为： $$
  
  \begin{align*}
  \boldsymbol{v_{P}}=\boldsymbol{v_{PO}}+\boldsymbol{v_{O}}
  \end{align*}
  
  $$
- ![](<../_assets/4724b2cff8078e77667097d35c55de666cf023dd4e2559554a0dfffbc3cab7df.png>)
- 已知轮子做的是无滑滚动，可得$v_{P}=0$，于是 $$
  
  \begin{align*}
  v_{O}=v_{PO}=\omega R=16 \mathrm{m} / \mathrm{s}
  \end{align*}
  
  $$ $B$相对于圆心$O$的速度大小 $$
  
  \begin{align*}
  v_{BO}=\omega \cdot OB=16 \mathrm{m} / \mathrm{s}
  \end{align*}
  
  $$ 再结合$v_{BO}$和$v_{O}$的夹角为$45^{\circ}$，可用余弦定理或用正交分解法求出$v_{B}$，有一定的计算量。
- 如果利用瞬心概念，计算会更简洁一些。此时，可以认为整个圆柱体在绕$P$定轴转动，于是： $$
  
  \begin{align*}
  v_{B}=\omega \cdot PB=\omega \cdot 2R\cos 22.5^{\circ}
  \end{align*}
  
  $$
