# 万有引力例题1

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E4%B8%87%E6%9C%89%E5%BC%95%E5%8A%9B%E4%BE%8B%E9%A2%981)
- 1 题目
  - 如图，$P 、 Q$ 为某地区水平地面上的两点，在 $P$ 点正下方一球形区域内储藏有石油。假定区域周围岩石均匀分布，密度为 $\rho$ ；石油密度远小于 $\rho$ ，可将上述球形区域视为空腔。如果没有这一空腔，则该地区重力加速度（正常值）沿竖直方向；当存在空腔时，该地区重力加速度的大小和方向会与正常情况有微小偏离。重力加速度在原竖直方向（即 $P O$ 方向）上的投影相对于正常值的偏离叫做＂重力加速度反常＂。为了探寻石油区域的位置和石油储量，常利用 $P$ 点附近重力加速度反常现象。已知引力常数为 $G$ 。![](<../_assets/79a0f35142e4abffb148d0d2633ae9d0013b7e1f67ef7168ec6b96fbc9265a60.png>)
  - 1. 设球形空腔体积为 $V$ ，球心深度为 $d$（远小于地球半径），$\overline{P Q}=x$ ，求空腔所引起的 $Q$ 点处的重力加速度反常。
  - 2. 若在水平地面上半径 $L$ 的范围内发现：重力加速度反常值在 $\delta$ 与 $k \delta(k>1)$ 之间变化，且重力加速度反常的最大值出现在半径为 $L$ 的范围的中心，如果这种反常是由于地下存在某一球形空腔造成的，试求此球形空腔球心的深度和空腔的体积。
- 2 解析
  - 1. $Q$ 处正常的重力加速度方向坚直向下，它是两部分引力导致的：—部分是空腔内的岩石（无空腔相当于空腔内充满岩石），一部分是空腔外的岩石。现在，缺少了空腔内的岩石，只剩下空腔外的岩石，我们只需要计算出原来空腔中的岩石在 $Q$ 产生的万有引力 $F_O$ 所对应的重力加速度 $g^{\prime}$ 。 ![](<../_assets/d5fcbfaa13c173a340da769c4f6cf58d4d9b1abced3952792f6efda4dbbe3fe6.png>) 在 $Q$ 处取一个质量为 $m$ 的质点，则 $$
    
       F_O=\frac{G(\rho V) m}{x^2+d^2}
       
    $$ $F_{O}$对应的重力加速度为 $$
    
       g^{\prime}=\frac{F_O}{m}=\frac{G \rho V}{x^2+d^2}
       
    $$ 现在的重力加速度为$\boldsymbol{g}-\boldsymbol{g'}$，它在坚直方向的投影为 $g-g^{\prime} \cos \alpha$ ，其中 $$
    
       \cos \alpha=\frac{d}{\sqrt{x^2+d^2}}
       
    $$ 则重力加速度反常 $$
    
       \Delta g=g^{\prime} \cos \alpha=\frac{G \rho V d}{\left(x^2+d^2\right)^{\frac{3}{2}}}
       
    $$
  - 2. 分析 $\Delta g(x)=\dfrac{G \rho V d}{\left(x^2+d^2\right)^{\frac{3}{2}}}$ 的单调性： $x \uparrow \Rightarrow \Delta g \downarrow$ ，所以 $\Delta g_{\text {max }}=\Delta g(0)=\dfrac{G \rho V}{d^2}=k \delta$ 如图所示，$P$ 处的重力加速度反常最大，最大值为 $k \delta$。$Q$ 处的重力加速度反常最小，最小值为 $\delta$ 。 ![](<../_assets/93594136f58108eb2975ecb27453b3f755d2bc3b711751a8f5058747f805802c.png>) 第1小题中已得到 $$
    
       \delta=\frac{G \rho V d}{\left(L^2+d^2\right)^{\frac{3}{2}}}
       
    $$ 联立 $$
    
       \left\{\begin{array}{l} \\
       \delta=\dfrac{G \rho V d}{\left(L^2+d^2\right)^{\frac{3}{2}}} \\ \\
       k\delta=\dfrac{G \rho V}{d^2} \\
       \end{array}\right.
       
    $$ 作比得， $$
    
       \begin{gathered}
       \frac{1}{k}=\frac{d^3}{\left(L^2+d^2\right)^{\frac{3}{2}}} \\
       \Rightarrow\left(\frac{1}{k}\right)^{\frac{2}{3}}=\frac{d^2}{L^2+d^2} \\
       \Rightarrow k^{\frac{2}{3}}=\frac{L^2+d^2}{d^2} \\
       \Rightarrow d=\frac{L}{\sqrt{k^{\frac{2}{3}}-1}}
       \end{gathered}
       
    $$ 因此， $$
    
       V=\frac{k \delta d^2}{G \rho}=\frac{k \delta L^2}{G \rho\left(k^{\frac{2}{3}}-1\right)}
       
    $$
