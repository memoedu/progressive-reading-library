# 42一阶线性非齐次方程

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/01%E6%95%B0%E5%AD%A6%E5%9F%BA%E7%A1%80/42%E4%B8%80%E9%98%B6%E7%BA%BF%E6%80%A7%E9%9D%9E%E9%BD%90%E6%AC%A1%E6%96%B9%E7%A8%8B)
- [!question] 例题1 解微分方程 $$
   x \frac{\mathrm{~d} y}{\mathrm{~d} x}+y=\sin x
  $$ 解: 化为标准形式： $$
  \frac{\mathrm{d} y}{\mathrm{~d} x}+\dfrac{1}{x} y=\dfrac{\sin x}{x}
  $$ 先解此方程对应的齐次方程，即 $$
  \dfrac{\mathrm{d} y}{\mathrm{~d} x}+\dfrac{1}{x} y=0
  $$ 分离变量：$$
  \dfrac{\mathrm{d} y}{\mathrm{~d} x}=-\frac{y}{x} \Rightarrow \dfrac{1}{y} \mathrm{~d} y=-\dfrac{1}{x} \mathrm{~d} x
  $$ 两边积分： $$
  \ln |y|=-\ln |x|+C
  $$ $$
  \ln |y|=\ln \dfrac{1}{|x|}+\ln e^{C}=\ln \frac{e^{C}}{|x|}
  $$ $$
  |y|=\dfrac{e^{C}}{|x|}=\dfrac{C^{\prime}}{|x|}\text{(}C^{\prime}为任意正数\text{)}
  $$ $$
  y=\dfrac{C^{\prime \prime}}{x}\text{(}C^{\prime \prime}为0以外的任意实数\text{)}
  $$ 常数变易法：令 $C^{\prime \prime}=u(x)$ ，则 $y=\dfrac{u}{x}$ 回代到原方程，消去 $y$ ，得到 $u$ 和 $x$ 的微分关系： $$
  \dfrac{u^{\prime} x-u}{x^{2}}+\frac{u}{x^{2}}=\frac{\sin x}{x}
  $$ $$
  u^{\prime}=\sin x \Rightarrow u=-\cos x+C
  $$ 则 $$
  y=\frac{-\cos x+C}{x}
  $$
