# 斜面上的二维问题

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E6%96%9C%E9%9D%A2%E4%B8%8A%E7%9A%84%E4%BA%8C%E7%BB%B4%E9%97%AE%E9%A2%98)
- 本节我们研究含斜面的典型情景。当重力、弹力、摩擦力处于同一平面时，受力分析相对简单。我们就从简单的情况入手来认识斜面。
- 斜面模型的核心参数包括：
- 斜面的倾角 $\theta$ ；
- 物体和斜面之间的摩擦因数 $\mu$ ；
- 如果斜面可以在地面上滑动，还要关心斜面和地面间的摩擦因数 $\mu^{\prime}$ 。
- 0.1 物体在固定斜面上保持静止
  - 如下图所示，质量为 $m$ 物体静止在倾角为 $\theta$ 的固定斜面上，求出所有未知力，并指出动摩擦因数 $\mu$ 应满足的条件。
  - ![](<../_assets/a0c3c808ec0b5294d43dc3f7425baaedd30e5b6ab0fba882da204b1f28328840.webp>)
  - 物体受重力 $m g$ 、弹力 $N$ 、静摩擦力 $f$ 。下面我们详细讲力的运算。
  - 第一类方法是正交分解。正交分解需要建立坐标系。
  - 如果按照水平、坚直方向建系，列出的方程为：
  - $$
    
    \left\{\begin{array}{l}
    f \cos \theta=N \sin \theta  \tag{1}\\
    f \sin \theta+N \cos \theta=m g
    \end{array}\right.
    
    $$
  - 从这个方程组中解算 $f$ 和 $N$ ，需要做一些代数变形工作。这是一个关于 $f$ 和 $N$ 的二元一次不等式组，我们可以用加减消元法来处理它。为此，需要调整两个式子中 $f$ 的系数，让它们相等。
  - 式（1）两边同时乘以 $\sin \theta$ ，得
  - $$
    
    \begin{equation*}
    f \cos \theta \sin \theta=N \sin ^{2} \theta \tag{3}
    \end{equation*}
    
    $$
  - 式（2）两边同时乘以 $\cos \theta$ ，得
  - $$
    
    \begin{equation*}
    f \sin \theta \cos \theta+N \cos ^{2} \theta=m g \cos \theta \tag{4}
    \end{equation*}
    
    $$
  - （4）—（3），得
  - $$
    
    N \cos ^{2} \theta=m g \cos \theta-N \sin ^{2} \theta
    
    $$
  - 即
  - $$
    
    N \cos ^{2} \theta+N \sin ^{2} \theta=m g \cos \theta
    
    $$
  - 注意到 $\cos ^{2} \theta+\sin ^{2} \theta \equiv 1$ ，则
  - $$
    
    N=m g \cos \theta
    
    $$
  - 得到了 $N$ 的表达式，再回代到式（1），便可求出 $f$ 。
  - 这种思路计算时是有点繁琐的。原因在于建系不科学，$N$ 和 $f$ 两个未知力不在坐标轴上，都需要分解。
  - 换一种建系的思路，让 $N$ 和 $f$ 落在坐标轴上，就是以沿斜面方向（切向）和垂直于斜面方向（法向）进行正交分解：
  - $$
    
    \left\{\begin{array}{c}
    f=m g \sin \theta \\
    N=m g \cos \theta
    \end{array}\right.
    
    $$
  - 这样，我们一步到位就得到了 $N$ 和 $f$ 的表达式。
  - 第二类方法是矢量图运算。
  - 物体在重力 $m g$ 、弹力 $N$ 、静摩擦力 $f$ 三个力作用下处于平衡状态，则这三个力的矢量和为 $0$ ，它们可以围成一个封闭的矢量三角形。
  - ![](<../_assets/6c52fb66d21e6eb3299e114ea9a98769f4ccca8e098b4c3c3dca5d889a0b4be6.png>)
  - 这个三角形是直角三角形，可以利用三角函数写出边长和角度的关系。
  - $$
    
    \begin{aligned}
    \sin \theta & =\frac{f}{m g} \Rightarrow f=m g \sin \theta \\
    \cos \theta & =\frac{N}{m g} \Rightarrow N=m g \cos \theta
    \end{aligned}
    
    $$
  - 总结一下：受力分析只是把物体受的力找全了，把各个力的方向确定了。它的后续步骤是力的定量计算。而定量计算有正交分解和矢量图两种思路。两种方法各有优劣。
  - 正交分解逻辑清晰、步骤固定。首先建系，然后通过勾股定理、三角函数进行分力的计算，能得到精确的数值解。当物体受到的力不止 $3$ 个时，优势更加明显。但是把物理问题化成了纯代数运算，缺乏物理直观性，计算也可能比较繁琐。
  - 矢量图法直观、形象，特别适用于分析动态变化。但它一般只适用于 $3$ 个力（因为最终要依靠解三角形来建立等量关系）。
  - 回到原问题，我们还要确定 $\mu$ 应满足的条件。无论用哪种方法，我们最终得到 $\left\{\begin{array}{l}f=m g \sin \theta \\ N=m g \cos \theta\end{array}\right.$ 。在这个基础上，我们补充静摩擦力的限制条件 $f \leqslant \mu N$ ，则可得到：
  - $$
    m g \sin \theta \leqslant \mu m g \cos \theta \Leftrightarrow \sin \theta \leqslant \mu \cos \theta \Leftrightarrow \mu \geqslant \tan \theta
    $$ 当一个物体放在斜面上能保持静止不动，则必满足 $\mu \geqslant \tan \theta$ 。否则物体会沿斜面加速下滑。
  - $\mu>\tan \theta$ 的斜面，叫做大 $\mu$ 斜面。
  - $\mu<\tan \theta$ 的斜面，叫做小 $\mu$ 斜面。
  - 这个结论在后面学习倾斜传送带时很有用，请大家记住。
- 0.2 物体沿固定斜面匀速下滑
  - 下滑时，物体受到的不再是静摩擦力，而是滑动摩擦力 $f=\mu N$ 。
  - 已知斜面质量为 $M$ ，倾角为 $\theta$ ，静止在水平地面上。物体质量为 $m$ ，沿斜面匀速下滑。 ![](<../_assets/8c54a691e80d01200ebcddc5097940e537299d6bc96f74429b53a49c9c542dd0.webp>) ![](<../_assets/a3c2ffc4e6dae478b7da462ed86f9bfa735446d63dce23195a146e9f1b0d7867.webp>)
  - 如果系统中部分物体静止、部分物体有加速度，分析时就要注意，静止的物体仍然处于平衡态，而有加速度的物体就不再处于平衡状态了，系统整体也不再处于平衡状态了。要注意灵活运用整体法、隔离法（可以交错使用），并且对力、加速度进行灵活的正交分解。
- 0.3 物体沿固定斜面匀加速下滑
  - 已知斜面质量为 $M$ ，倾角为 $\theta$ ，静止在水平地面上。物体质量为 $m$ ，沿斜面以加速度 $a$ 匀加速下滑。 ![](<../_assets/4e328b908efaedb4cf0bbc249f187bed6444e1835b63235ee09442bfec57a337.webp>) ![](<../_assets/48eb6501edecf8b8a828db7098b292e83a9e5a4d7c22516db15f034afc9b8020.webp>)
- 0.4 物体沿固定斜面匀减速上滑
  - ![](<../_assets/6fe8d0c29a66c12276e538ac9703a4147f37c22647609538aac54e54501e252c.webp>)
  - ![](<../_assets/88eebc152730b14131a6e4276b7e199fc651aedaadd8905573d446b75fbdfea9.webp>)
- 0.5 物体和运动斜面的分离
  - ![](<../_assets/67e5e83ecb7dd847b780830d1286bb8175a11f959d2d889574c6770a26b34bdf.webp>)
- 0.6 斜杆问题 [↗](<../全书大纲.md#page-4f686da53f3f63ef75f68811>)