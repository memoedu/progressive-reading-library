# 导体棒转动切割磁感线

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E5%AF%BC%E4%BD%93%E6%A3%92%E8%BD%AC%E5%8A%A8%E5%88%87%E5%89%B2%E7%A3%81%E6%84%9F%E7%BA%BF)
- 1 转切电动势公式的推导
  - 如图所示，长为 $l$ 的导体棒以角速度 $\omega$ 绕 $O$ 点逆时针旋转，求导体棒中产生的电动势。
  - ![](<../_assets/8eb5c4866ef3b16281a9ad7c0ab44a36614ac33b228b7deb7caac467e355e8c2.png>) **方法 1**：构造一个假想的回路面积变化过程。设导体棒从 $O A$ 旋转到 $O B$ ，根据法拉第电磁感应定律：
  - $$
    
    \mathscr{E}=\frac{\Delta \phi}{\Delta t}=\frac{B \Delta S}{\Delta t}=\frac{B \frac{1}{2} l^2 \Delta \theta}{\Delta t}=\frac{1}{2} B l^2 \omega
    
    $$ **方法2**：利用平动切割公式，在 $\mathscr{E}=B l v$ 中，把速度换成棒上各点的平均线速度 $\bar{v}_0$ 。$\mathscr{E}=B l v$ 原本只适用于各点速度大小和方向都相同的平动导体。对于转动的棒，棒上各点距离旋转中心的半径 $r$ 不同，线速度 $v$ 也不同。能够直接取首尾平均值的根本原因，在于线速度随半径是线性变化的。 $$
    
    \begin{gathered}
    \bar{v}=\frac{0+\omega l}{2}=\frac{1}{2} \omega l \\
    \mathscr{E}=B l \bar{v}=B l\left(\frac{1}{2} \omega l\right)=\frac{1}{2} B l^2 \omega
    \end{gathered}
    
    $$
- 2 转切电动势公式的应用
  - 如图所示，长为 $l$ 的导体棒以角速度 $\omega$ 绕 $O$ 点逆时针旋转，求导体棒中产生的电动势。
  - ![](<../_assets/1c9afeeb9766179f78ad63e1412c2c6c91ab77f73b22d7ed032397301534b10f.png>)
  - 解：由上面的方法2： $$
    
    \begin{align*}
    \mathscr{E}=Bl\dfrac{\omega r+\omega R}{2}=\dfrac{1}{2}Bl(R+r)\omega
    \end{align*}
    
    $$ 如果采用方法1，过程如下： $$
    
    \begin{align*}
    \mathscr{E}&=\dfrac{1}{2}BR^{2}\omega-\dfrac{1}{2}Br^{2}\omega \\
    &=\dfrac{1}{2}B\omega(R^{2}-r^{2}) \\
    &=\dfrac{1}{2}B\omega(R+r)(R-r)\\
    &=\dfrac{1}{2}B\omega(R+r)l
    \end{align*}
    
    $$
