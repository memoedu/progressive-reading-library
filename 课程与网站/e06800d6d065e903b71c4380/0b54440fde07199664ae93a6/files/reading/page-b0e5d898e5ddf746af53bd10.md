# 34二元函数的全微分

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/01%E6%95%B0%E5%AD%A6%E5%9F%BA%E7%A1%80/34%E4%BA%8C%E5%85%83%E5%87%BD%E6%95%B0%E7%9A%84%E5%85%A8%E5%BE%AE%E5%88%86)
- 给出具体的二元函数，可以求其全微分。 例 $$
  
  z=x^{2} y+y^{2}
  
  $$ 它的全微分 $$
  
  \mathrm{d} z=\frac{\partial z}{\partial x} \mathrm{~d} x+\frac{\partial z}{\partial y} \mathrm{~d} y=2 x y \mathrm{~d} x+\left(x^{2}+2 y\right) \mathrm{d} y
  
  $$
- [!question] 例题1 利用单摆测重力加速度的原理是 $g=\dfrac{4 \pi^{2} l}{T}$ ，先测得摆长 $l=(100 \pm 0.1) \mathrm{cm}$ ，周期 $T=(2 \pm 0.004) \mathrm{s}$ 。问由此引起的 $g$ 的最大绝对误差、最大相对误差是多少？
- 解： 求 $g$ 的全微分： $$
  \mathrm{d} g=\frac{\partial g}{\partial l} \mathrm{~d} l+\frac{\partial g}{\partial T} \mathrm{~d} T
  $$ $$
  \Delta g \approx \frac{\partial g}{\partial l} \Delta l+\frac{\partial g}{\partial T} \Delta T
  $$ $$
  |\Delta g| \approx\left|\frac{\partial g}{\partial l} \Delta l+\frac{\partial g}{\partial T} \Delta T\right|
  $$ $$
  \leqslant\left|\frac{\partial g}{\partial l} \Delta l\right|+\left|\frac{\partial g}{\partial T} \Delta T\right|
  $$ $$
  =\left|\frac{\partial g}{\partial l}\right||\Delta l|+\left|\frac{\partial g}{\partial T}\right||\Delta T|
  $$ $$
  =\left|\frac{\partial g}{\partial l}\right| \delta l+\left|\frac{\partial g}{\partial T}\right| \delta T \xlongequal{\text { 记作 }} \delta g
  $$ $\delta g$ 称为最大绝对误差。
- 本题中，以 $\dfrac{\partial g}{\partial l}=\dfrac{4 \pi^{2}}{T^{2}}, \dfrac{\partial g}{\partial T}=\dfrac{-8 \pi^{2} l}{T^{3}}$ 代入得$\delta g=4.93 \mathrm{~cm} / \mathrm{s}^{2}$ 。
- 最大相对误差定义为 $\dfrac{\delta g}{|g|}$ ，本题 $\dfrac{\delta g}{|g|}=0.5 \%$ 注意： $\mathrm{d} g$ 表示无限小增量。 $\Delta g$ 表示小增量。 $\delta l=|\Delta l|$ ，表示误差限。
