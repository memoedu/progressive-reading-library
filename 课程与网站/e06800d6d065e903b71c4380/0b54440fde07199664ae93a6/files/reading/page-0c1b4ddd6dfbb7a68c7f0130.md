# 38曲线和曲面的几何特征

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/01%E6%95%B0%E5%AD%A6%E5%9F%BA%E7%A1%80/38%E6%9B%B2%E7%BA%BF%E5%92%8C%E6%9B%B2%E9%9D%A2%E7%9A%84%E5%87%A0%E4%BD%95%E7%89%B9%E5%BE%81)
- 曲线的切线
  - 问题：求曲线上某点 $\left(x_{0}, y_{0}, z_{0}\right)$ 处的切线。
  - 方法： 先求曲线在这点的切向量 $$
    
    \tau=(\mathrm{d} x, \mathrm{~d} y, \mathrm{~d} z)
    
    $$
  - 套用直线的点向式方程，得 $$
    
    \frac{x-x_{0}}{\mathrm{~d} x}=\frac{y-y_{0}}{\mathrm{~d} y}=\frac{z-z_{0}}{\mathrm{~d} z}
    
    $$
- 曲线的法平面
  - 问题：求曲线上某点 $\left(x_{0}, y_{0}, z_{0}\right)$ 处的法平面。
  - 方法：
  - 先求曲线在这点的切向量 $$
    
    \tau=(\mathrm{d} x, \mathrm{~d} y, \mathrm{~d} z)
    
    $$ 法平面是以 $\tau$ 为法向量的平面，套用平面的点法式方程，得 $$
    
    \mathrm{d} x\left(x-x_{0}\right)+\mathrm{d} y\left(y-y_{0}\right)+\mathrm{d} z\left(z-z_{0}\right)=0
    
    $$
- 曲面的切平面
  - 问题：求曲面 $F(x, y, z)=0$ 上某点 $\left(x_{0}, y_{0}, z_{0}\right)$ 处的切平面。
  - 方法：
  - 先求曲面在这点的法向量 $n$ ，即梯度 $\left(F_{x}, F_{y}, F_{z}\right)$
  - 切平面是以 $n$ 为法向量的平面，套用平面的点法式方程，得 $$
    
    F_{x}\left(x-x_{0}\right)+F_{y}\left(y-y_{0}\right)+F_{z}\left(z-z_{0}\right)=0
    
    $$
- 曲面的法线
  - 问题：求曲面 $F(x, y, z)=0$ 上某点 $\left(x_{0}, y_{0}, z_{0}\right)$ 处的法线。
  - 先求曲面在这点的法向量 $n$ ，即梯度 $\left(F_{x}, F_{y}, F_{z}\right)$
  - 法线是以 $n$ 为方向向量的直线，套用直线的点向式方程，得 $$
    
    \frac{x-x_{0}}{F_{x}}=\frac{y-y_{0}}{F_{y}}=\frac{z-z_{0}}{F_{z}}
    
    $$
