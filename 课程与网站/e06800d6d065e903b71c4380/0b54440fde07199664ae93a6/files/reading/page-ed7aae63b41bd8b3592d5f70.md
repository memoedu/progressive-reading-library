# 16空间力系

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/02%E5%8F%97%E5%8A%9B%E5%88%86%E6%9E%90/16%E7%A9%BA%E9%97%B4%E5%8A%9B%E7%B3%BB)
- [!question] 例题1 如图所示，充满气的半径为 $R$ 的篮球放在由 $a 、 b$ 两根相互平行的直杆组成的置物架上。已知两根杆相距 $\sqrt{3} R$ ，其所在平面与水平面的夹角为 $15^{\circ}$ ，篮球受到的重力为 $G$ 。不计任何摩擦，求 $b$ 杆对篮球的支持力。 ![](<../_assets/9fb044562f84ebf64d7772f293c738adc2e21f9e2ddc1966d092a21a390b6639.jpg>)
- 【解析】解决空间力系问题的一个策略是画出视图，转换为平面问题。本题适合画右视图。如何画出侧视图，要紧密结合已知条件，这里对几何量的敏感性是重要的。篮球半径为 $R$ ，两杆相距为 $\sqrt{3} R$ ，要联想到 $1: 1: \sqrt{3}$ 的等腰三角形。 据此可以画出侧视图如下。 ![](<../_assets/a609c13e5d8061cad9b7562815979d08c39b87ab89edc8a9b8034f191c4d5032.jpg>)
- 在图中导出所需的角度。这里要提醒同学们，导角时，注意充分利用＂横平坚直＂的天然参考线（即铅锤方向和水平方向）。 由拉密定理得：
- $$
  
  > \frac{G}{\sin 120^{\circ}}=\frac{N}{\sin 135^{\circ}} \Rightarrow N=\frac{\sqrt{2}}{\sqrt{3}} G=\frac{\sqrt{6}}{3} G
  > 
  $$
- [!question] 例题2 一个质量为 $m$ 的均匀圆形晾衣网，用轻绳靠墙悬挂在钉子上，轻绳和晾衣网的连接点是直径的两端，如图所示。已知轻绳长度为圆形晾衣网直径的 2 倍，重力加速度为 $g$ ，该装置的重心在圆心处。求墙壁对晾衣网的支持力为 $N$ ，以及每根绳子中的张力 $T$ 。 ![](<../_assets/9146157022f44cc88f33050e0d684db91af6d159b3eff4c14010ae760ecb6853.jpg>)
- \section*{【解析】}
- 法一： 解决空间力系的另一个策略——先合成某些力，转换为平面力系问题。 本题，两根绳子中的张力具有对称性，先合成这两个张力。 ![](<../_assets/a501fa5c0772ff2c4ed4f3147153a64988430645e4c7bb4e112b4243b3688019.jpg>)
- 参考上图，分析几何关系，可知 $\triangle A B C$ 为等边三角形，因此，两个张力的合力 $F=\sqrt{3} T$ ，方向沿 $O C$ 。 ![](<../_assets/49c3c61e985f6d06d31a159120876e96ade30dee0720f1a4a6133ea9a6e8f07d.jpg>) $F, G$ 和 $N$ 是平面力系，利用力三角形和几何三角形的相似，可得：
- $$
  
  > \begin{gathered}
  > \sin \theta=\frac{G}{\sqrt{3} T}=\frac{\sqrt{2} r}{\sqrt{3} r} \Rightarrow G=\sqrt{2} T \Rightarrow T=\frac{\sqrt{2}}{2} G \\
  > \tan \theta=\frac{G}{N}=\frac{\sqrt{2} r}{r} \Rightarrow N=\frac{G}{\sqrt{2}}=\frac{\sqrt{2}}{2} G
  > \end{gathered}
  > 
  $$
- 法二：二次正交分解。 ![](<../_assets/4cc84943b80ee1d213b6e8b60898006a8b45c7b88b41f762f1247d2111715e8f.jpg>)
- 参考上图，先把 $T$ 分解到坚直方向和水平面方向：
- $$
  
  > \left\{\begin{array}{l}
  > T_{z}=T \sin 45^{\circ}=\frac{\sqrt{2}}{2} T \\
  > T^{\prime}=T \cos 45^{\circ}=\frac{\sqrt{2}}{2} T
  > \end{array}\right.
  > 
  $$
- 坚直方向平衡 $\Rightarrow 2 T_{z}=G \Rightarrow T=\frac{\sqrt{2}}{2} G$ 作出水平面的俯视图： ![](<../_assets/79e7b06a48b0333ba31654210a76d2fa3d3ff2ccac8d243873764579105f26f2.jpg>)
- 在水平面上对 2 个 $T^{\prime}$ 再次进行正交分解。
- $$
  
  > N=2 T^{\prime} \sin \varphi=2 \frac{\sqrt{2}}{2} T \sin 45^{\circ}=T
  > 
  $$
