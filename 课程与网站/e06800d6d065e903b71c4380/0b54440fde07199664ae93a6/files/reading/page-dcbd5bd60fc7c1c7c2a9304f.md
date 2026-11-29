# 水平转盘

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E6%B0%B4%E5%B9%B3%E8%BD%AC%E7%9B%98)
- 转盘问题的典型情景是，物体随着转盘一起做圆周运动。稍微复杂一点的问题中，会设置两个物体，物体之间可能通过轻绳、轻杆或弹簧相连，也可能上下叠放。转盘也可以由水平改为倾斜放置。
- 如下图所示，水平转盘绕中心轴 $O$ 以角速度 $\omega$ 匀速转动。质量为 $m$ 的物体置于转盘上，距离转轴为 $R$ 处。已知物体和转盘之间的静摩擦因数为 $\mu$ ，求物体能随转盘一起转动的条件。 ![](<../_assets/44c80f4531b129015444d4ce953a9671ff13a01fe361a5d76e6de1253de571c0.jpg>)
- 分析：物体转动所需的向心力是由静摩擦力 $f$ 提供的：
- $$
  
  f=m \omega^{2} R \leqslant \mu m g \Rightarrow \omega \leqslant \sqrt{\frac{\mu g}{R}}
  
  $$
- 如下图所示，在转盘圆心同侧的某条半径上摆放两个物体，质量为 $m$ 的 $A$ 摆放在半径为 $r$ 处，质量为 $M$ 的 $B$ 摆放在半径为 $R$ 处，用绳子将两个物体连在一起。设两个物体与转盘之间的静摩擦因数都是 $\mu$ ，求两个物体都能随转盘一起转动的条件，并探索绳中张力 $F$ 和转盘角速度 $\omega$ 之间有何关系。 ![](<../_assets/265b2f73eee92d6a0540e733ef62609bf34151f81bec229de1145240ff7517d9.jpg>)
- 分析：当 $\omega$ 较小时，两物体均由静摩擦力提供向心力。 对 $A$ ：
- $$
  
  f_{1}=m \omega^{2} r \leqslant \mu m g \Rightarrow \omega^{2} \leqslant \frac{\mu g}{r}
  
  $$
- 对 $B$ ：
- $$
  
  f_{2}=M \omega^{2} R \leqslant \mu M g \Rightarrow \omega^{2} \leqslant \frac{\mu g}{R}
  
  $$
- 由于 $r<R$ ，两个临界值中以 $\frac{\mu g}{R}$ 为较小者，故当 $\omega^{2} \leqslant \frac{\mu g}{R}$ 时，绳中张力为 0 。当绳中出现张力 $F$ 后，
- 对 $A$ ，由静摩擦力和绳张力 $F$ 的合力提供向心力：
- $$
  
  \begin{gathered}
  f_{1}-F=m \omega^{2} r \\
  f_{1} \leqslant \mu g r
  \end{gathered}
  
  $$
- 对 $B$ ，由最大静摩擦力和绳张力 $F$ 的合力提供向心力：
- $$
  
  F+\mu M g=M \omega^{2} R
  
  $$
- 综上得，
- $$
  
  \omega^{2} \leqslant \frac{\mu(M+m) g}{M R+m r}
  
  $$
- 超过此角速度，物体将和转盘产生相对滑动。 绳中张力 $F$ 随角速度 $\omega$ 变化的函数和最大值是
- $$
  
  F=M \omega^{2} R-\mu M g \leqslant \frac{\mu M m g(R-r)}{M R+m r}
  
  $$
- $F-\omega^{2}$ 图像如图所示。 ![](<../_assets/ab4c1f06dccc8424e081887e6607ca1118eb4f39816bd727d15b36ba8de81d19.jpg>)
