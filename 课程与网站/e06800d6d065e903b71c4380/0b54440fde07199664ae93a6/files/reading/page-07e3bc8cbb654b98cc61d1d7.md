# 相对论质量、动量和能量

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E7%9B%B8%E5%AF%B9%E8%AE%BA%E8%B4%A8%E9%87%8F%E3%80%81%E5%8A%A8%E9%87%8F%E5%92%8C%E8%83%BD%E9%87%8F)
- 根据狭义相对论的质速关系，质量 $m$ 与速度 $v$ 的关系为：
- $$
  
  m=\gamma m_{0}
  
  $$
- 式中 $\gamma=\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{1}{2}}$ 称为洛伦兹因子，此式两边取微分，得
- $$
  
  \mathrm{d} \gamma=-\frac{1}{2}\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{3}{2}} \cdot\left(-\frac{1}{c^{2}}\right) 2 v \mathrm{~d} v=\frac{v}{c^{2}}\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{3}{2}} \mathrm{~d} v
  
  $$
- $m=\gamma m_{0}$ 两边同时取微分，得
- $$
  
  \mathrm{d} m=m_{0} \mathrm{~d} \gamma
  
  $$
- 物体的动量
- $$
  
  p=m v=\gamma m_{0} v
  
  $$
- 两边取微分，得
- $$
  
  \mathrm{d} p=m_{0}(v \mathrm{~d} \gamma+\gamma \mathrm{d} v)=m_{0}\left(\frac{v^{2}}{c^{2}}\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{3}{2}} \mathrm{~d} v+\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{1}{2}}\right) \mathrm{d} v=m_{0}\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{3}{2}} \mathrm{~d} v
  
  $$
- 由动能定理，在极短时间 $\mathrm{d} t$ 内，动能的微分 $\mathrm{d} E_{\mathrm{k}}$ 等于力 $F$ 在位移 $\mathrm{d} x$ 上做的功：
- $$
  
  \mathrm{d} E_{\mathrm{k}}=F \mathrm{~d} x=\frac{\mathrm{d} p}{\mathrm{~d} t} \mathrm{~d} x=v \mathrm{~d} p
  
  $$
- 代入动能微分式：
- $$
  
  \mathrm{d} E_{\mathrm{k}}=m_{0} v\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{3}{2}} \mathrm{~d} v
  
  $$
- 若物体的速度由零增加到 $v$ ，对上式进行定积分，可得相对论动能 $E_{\mathrm{k}}$ ：
- $$
  
  E_{\mathrm{k}}=\int_{0}^{v} m_{0} v\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{3}{2}} \mathrm{~d} v=m_{0} \int_{0}^{v} v\left(1-\frac{v^{2}}{c^{2}}\right)^{-\frac{3}{2}} \mathrm{~d} v
  
  $$
- 下面我们推导这个定积分。 换元，设 $u=1-\frac{v^{2}}{c^{2}}$ 两边同时取微分，得
- $$
  
  \mathrm{d} u=-\frac{2 v}{c^{2}} \mathrm{~d} v
  
  $$
- 由此得到微分关系式：
- $$
  
  v \mathrm{~d} v=-\frac{c^{2}}{2} \mathrm{~d} u
  
  $$
- 当 $v=0$ 时，$u=1-\frac{0^{2}}{c^{2}}=1$ ；当 $v=v$ 时，$u=1-\frac{v^{2}}{c^{2}}$ 。 将上述关系代入原积分式：
- $$
  
  E_{\mathrm{k}}=-\frac{m_{0} c^{2}}{2} \int_{1}^{1-\frac{v^{2}}{c^{2}}} u^{-3 / 2} \mathrm{~d} u=-\frac{m_{0} c^{2}}{2}\left[\frac{u^{-1 / 2}}{-1 / 2}\right]_{1}^{1-\frac{v^{2}}{c^{2}}}=m_{0} c^{2}\left(\left(1-\frac{v^{2}}{c^{2}}\right)^{-1 / 2}-(1)^{-1 / 2}\right)=\gamma m_{0} c^{2}-m_{0} c^{2}
  
  $$
- 由此得到能量关系的表达式：
- $$
  
  \gamma m_{0} c^{2}=E_{\mathrm{k}}+m_{0} c^{2}
  
  $$
- 用文字表述，就是：总能 $=$ 动能 + 静能。 对于上述公式，爱因斯坦给出了深刻的物理诠释： －$m_{0} c^{2}$ 是物体静止时的能量，称为静能量。这表明物体只要具有静质量，就蕴含着巨大的能量。 －$m c^{2}$ 是物体以速率 $v$ 运动时的总能量，它等于物体的动能与静能量之和。 这一关系式揭示了质量与能量的不可分割性，即一定的质量总是与一定的能量相对应。在核反应中，当系统的静质量发生变化时，就会释放或吸收相应的能量。
- 静质量为 $m_{0}=1 \mathrm{~kg}$ 的物体，在速度分别为 $v=0.1 c$ 和 $0.9 c$ 的情况下，计算其质量、动量、动能，结果如下面的表格所示。 ![](<../_assets/16726c832f125e17683826b23f1f8fa9a697f12967a7600a2a53c8cfd11a5628.webp>)总结一下，我们得到了如下结论：
- 相对论质量 $m=\gamma m_{0}$
- 相对量动量 $p=\gamma m_{0} v$
- 相对量总能量 $E=\gamma m_{0} c^{2}$
- 其中的 $\gamma=\frac{1}{\sqrt{1-\frac{v^{2}}{c^{2}}}}$ 含有根号，为了去掉根号，两边平方得 $\gamma^{2}=\frac{c^{2}}{c^{2}-v^{2}}$ 。 注意对比 $\left\{\begin{array}{l}E^{2}=\gamma^{2} m_{0}^{2} c^{4} \\ p^{2}=\gamma^{2} m_{0}^{2} v^{2}\end{array}\right.$ ，如果在 $p^{2}=\gamma^{2} m_{0}^{2} v^{2}$ 两侧同时乘以 $c^{2}$ ，上下两个式子就有相同的量纲了。这样，我们得到
- $$
  
  \left\{\begin{array}{l}
  E^{2}=\gamma^{2} m_{0}^{2} c^{4} \\
  p^{2} c^{2}=\gamma^{2} m_{0}^{2} v^{2} c^{2}
  \end{array}\right.
  
  $$
- 两式作差，得到 $E^{2}-p^{2} c^{2}=\gamma^{2} m_{0}^{2} c^{2}\left(c^{2}-v^{2}\right)=\frac{c^{2}}{c^{2}-v^{2}} m_{0}^{2} c^{2}\left(c^{2}-v^{2}\right)=m_{0}^{2} c^{4}=\left(m_{0} c^{2}\right)^{2}$ ，移项整理成
- $$
  
  E^{2}=(p c)^{2}+\left(m_{0} c^{2}\right)^{2}
  
  $$
- 这是一个重要的恒等式。
- 如果用 $E$ 表示总能量，用 $E_{0}$ 表示静能，这两个物理量有存在两组关系：
- $E=E_{\mathrm{k}}+E_{0}$
- $E^{2}=(p c)^{2}+E_{0}^{2}$
- 在经典力学和牛顿物理学中，我们生活在三维空间中。一个位置矢量或速度矢量由三个空间维度组成。而在狭义相对论中，时间和空间统一为闵可夫斯基时空（四维时空）。一个四维矢量由一个时间维度和三个空间维度组成。四维矢量 $\left(\frac{E}{c}, p_{x}, p_{y}, p_{z}\right)$ 描述物体在四维时空中的运动状态，它将物体的能量与动量统一为一个整体。四维矢量的模长 $S$ 并非传统意义上的＂长度＂，它是洛伦兹变换下的不变量。
- 四维矢量 $\left(\frac{E}{c}, p_{x}, p_{y}, p_{z}\right)$ 模长 $S$ 满足 $S^{2}=\left(\frac{E}{c}\right)^{2}-\left(p_{x}^{2}+p_{y}^{2}+p_{z}^{2}\right)=\frac{E^{2}}{c^{2}}-p^{2}=m_{0}^{2} c^{2}$ ，这和我们得到的 $E^{2}=(p c)^{2}+E_{0}^{2}$ 是等价的。
