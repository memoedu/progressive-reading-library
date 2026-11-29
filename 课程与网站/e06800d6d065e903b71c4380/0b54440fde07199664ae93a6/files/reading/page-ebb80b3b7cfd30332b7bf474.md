# 06虚功原理

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/06%E5%8A%9F%E5%92%8C%E8%83%BD%E9%87%8F/06%E8%99%9A%E5%8A%9F%E5%8E%9F%E7%90%86)
- 当物体处于平衡状态时，所受合力 $$
  
  \begin{align*}
  \sum \boldsymbol{F}_{i}=\boldsymbol{0}
  \end{align*}
  
  $$ 在此式两端同时点乘无限小位移 $\delta \boldsymbol{x}$ ，得 $$
  
  \begin{align*}
  \sum \boldsymbol{F}_{i}\cdot \delta \boldsymbol{x}=\boldsymbol{0}\cdot \delta \boldsymbol{x}=0
  \end{align*}
  
  $$ 其中的无限小位移是假想出来的、满足约束条件的位移，称为虚位移。外力 $\boldsymbol{F}$ 点乘虚位移，称作外力 $\boldsymbol{F}$ 的虚功。
- 上面的等式可以表述为：
- [!note] 虚功原理 在平衡时，如果物体发生一个无限小虚位移，则各个力的虚功之和为 $0$ 。
- 虚位移是假想的、无限小的位移，它不真实发生，必须符合系统的约束条件，例如：
- 如果一个滑块只能在斜面上滑动，那么虚位移就只能沿着斜面方向
- 如果一根杆被固定在一个点上，虚位移只能是绕该点的小转动
- 质量为 $m$ 的均匀细绳，搭放在半径为 $R$ 的光滑圆桶上，细绳所对的圆心角为 $θ$，求最高点 $A$ 处绳中张力的大小 $T$。 ![](<../_assets/71ead4510420d1a97734ae5a3e79c4ec0efa190cd3fb1be79daab1c0de41bc70.png>)
- 【解析】 由于桶面光滑，细绳必然关于 $OA$ 对称。
- 隔离右边这段绳子作为研究对象。它在三个力作用下保持平衡：
- ![](<../_assets/41969294a83f25e65834dc2cad532cc2390ea9b4357504926159c44f4fd20bc6.png>)
- $A$ 点受到向左的拉力 $T$
- 圆柱面的弹力：是一个分布载荷，不好处理
- 重力 $mg$
- 考虑利用虚功原理。设绳子沿 $T$ 方向左移一小段距离 $δx$，则：
- $T$ 的虚功 $W_{T}=Tδx$
- 弹力的虚功为 $0$
- 重力的虚功 $W_{G}$ 按下面的方法求得： ![](<../_assets/c912b5b57cf59198323ac76e9f10ce5b8432c47fb6881525c380757fd89443d4.png>) 设绳子的线密度为 $$
  \lambda=\frac{m}{\theta R}
  $$ 那么，长为 $\delta x$ 的一小段绳子，其质量为 $$
  \delta m=\lambda \delta x
  $$ 重力的虚功，其效果是使这一小段绳子从 $B$ 上升到 $A$ ，重力势能增大了 $\delta m g R\left(1-\cos \dfrac{\theta}{2}\right)$ （绳子的其他部分重力势能没有变），那么，重力的虚功 $$
  
    \begin{align*}
    W_{G}=-\delta m g R\left(1-\cos \dfrac{\theta}{2}\right)
    \end{align*}
    
  $$ 由于 $$
  
    \begin{align*}
    W_{G}+W_{T}=0
    \end{align*}
    
  $$ 那么， $$
  
    \begin{aligned}
    & T \delta x=\delta m g R\left(1-\cos \frac{\theta}{2}\right) \\
    & \Rightarrow T=\frac{m g}{\theta}\left(1-\cos \frac{\theta}{2}\right)
    \end{aligned}
    
  $$
