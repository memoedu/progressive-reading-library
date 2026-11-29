# 05斜抛运动

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/05%E6%9B%B2%E7%BA%BF%E8%BF%90%E5%8A%A8/05%E6%96%9C%E6%8A%9B%E8%BF%90%E5%8A%A8)
- 斜抛运动的基本研究方法，和平抛运动一样，仍然是**分解**。
- 1 斜抛的正交分解
  - 对初速度进行正交分解，把初速度分解到竖直方向和水平方向：
  - 竖直方向是匀变速直线运动
  - 水平方向是匀速直线运动
  - 如下图所示：
  - ![](<../_assets/b52dcea5d075b5397db792112f392e887241e8901dd41b95d2561ad2b6058ce8.png>)
  - 取竖直向上、水平向右为正方向，则任意时刻的位置： $$
    
    \left\{\begin{array}{l}
    x=v_{0} t \cos \theta \\
    y=v_{0} t \sin \theta-\dfrac{1}{2} g t^{2}
    \end{array}\right.
    
    $$ 消去时间 $t$ ,可以得到 $y$ 和 $x$ 的关系式，这也就是斜抛运动的轨迹方程。
  - 具体的操作方法是：
  - 由$$
    x=v_{0} t \cos \theta \Rightarrow t=\dfrac{x}{v_{0} \cos \theta}
    $$ 代入 $y=v_{0} t \sin \theta-\dfrac{1}{2} g t^{2}$ 得 $$
    y=x \tan \theta-\dfrac{g}{2 v_{0}^{2}} \dfrac{1}{\cos ^{2} \theta} x^{2}
    $$ 这个式子中出现了两种三角函数 $\tan \theta$ 和 $\cos \theta$ ，可利用三角恒等式 $\dfrac{1}{\cos ^{2} \theta}=1+\tan ^{2} \theta$ 作个代换，消去$\cos ^{2}\theta$，最终得到：
  - [!note] 斜抛的轨迹方程 $$
    
    > y=x \tan \theta-\frac{g}{2 v_{0}^{2}}\left(1+\tan ^{2} \theta\right) x^{2}
    > 
    $$
  - 在 $v_{0} 、 \theta$ 都给定的情况下，$y$ 是 $x$ 的二次函数。
  - 从抛出到落地所用的时间 $T$ ，通过竖直方向的速度变化来求： $$
    
    T=\frac{2 v_{0} \sin \theta}{g}
    
    $$ 最高点的高度$H$，通过对竖直方向列速方差公式来求： $$
    
    H=\frac{v_{0}^{2} \sin ^{2} \theta}{2 g}
    
    $$ 水平射程$X$，用水平方向的匀速运动来求： $$
    
    X=v_{0} \cos \theta \cdot T=\frac{2 v_{0}^{2} \sin \theta \cos \theta}{g}=\frac{v_{0}^{2} \sin 2 \theta}{g}
    
    $$
  - 若 $v_{0}$ 为定值，$\theta$ 为自变量，则当抛射角 $\theta=45^{\circ}$ 时，$X=X_{\text {max }}=\dfrac{v_{0}^{2}}{g}$
  - 当抛射角互余时，射程相等。 证明： $$
    
      \begin{align*}
      \theta_{1}+\theta_{2}=\dfrac{\pi}{2}\implies 2\theta_{1}+2\theta_{2}=\pi \implies 2\theta_{1}=\pi-2\theta_{2}
      \end{align*}
      
    $$ 则 $$
    
      \begin{align*}
      \sin 2\theta_{1}=\sin 2\theta_{2}
      \end{align*}
      
    $$
  - $v_{0}^{2}=\dfrac{g X}{\sin 2 \theta}$ ，若 $X$ 为定值，$\theta$ 为自变量，$v_{0}$ 为因变量，则当 $\theta=45^{\circ}$ 时，$v_{0}=v_{0 \min }=\sqrt{g X}$
  - 重力场中的斜抛运动有几个重要特点：
  - 最高点处速度方向水平，速率达到最小值，速率的最小值不是 $0$。
  - 高度相等的两点，速率相等。
  - 轨迹的顶点就是物体运动的最高点，轨迹的对称轴和重力的方向相一致。
- 2 斜抛的斜交分解
  - 把斜抛运动分解为沿初速度方向的匀速运动 + 竖直方向的匀加速直线运动。
  - 位移三角形、速度三角形如下图所示。
  - ![](<../_assets/f0dc126a25238a682fcf1a9d38c7eb85ac8cbc5c3fd32a15527ae01f568de080.png>)
  - ![](<../_assets/2f3faa26d78eeb5888d0a0ad7f7624698db2ef5164f7d0552f61407d8699351f.png>)
  - 从图中可以得到如下结论：
  - 位移矢量的延长线过 $g t$ 的中点。
  - 末速度矢量的反向延长线过 $v_{0} t$ 的中点。
- 3 斜抛的矢量解法
  - 设初速度为 $\vec{v}_{1}$ ，末速度为 $\vec{v}_{2}$ ，加速度为 $\vec{g}$ ，位移为 $\vec{x}$ ，则有方程组
  - $$
    
    \left\{\begin{array}{l}
    \vec{v}_{2}-\vec{v}_{1}=\vec{g} t \\
    \vec{v}_{2}+\vec{v}_{1}=\frac{2}{t} \vec{x}
    \end{array} \Rightarrow v_{2}^{2}-v_{1}^{2}=2 \vec{g} \cdot \vec{x} \Leftrightarrow m \vec{g} \cdot \vec{x}=\frac{1}{2} m v_{2}^{2}-\frac{1}{2} m v_{1}^{2}\right.
    
    $$
- 4 斜抛的射程问题
  - 问题：将小球从高度为$h$处以初速度$v_{0}$抛出，$v_{0}$与水平方向夹角为$\theta$，如下图所示。不计空气阻力，以$\theta$为自变量，求射程$x$的最大值。
  - ![](<../_assets/1b835a38b2564173b41777d235fc5b05f3a2cdc464875b24ffc8ba980fb0292b.png>)
  - **解法一**：利用斜交分解的速度三角形做文章，如下图所示。
  - ![](<../_assets/2f46c665fb9fe8a0ea2898f3914236716649342c49d68ce6bba71964452a4b87.png>) 射程 $$
    
    \begin{align*}
    x=(v_{0}\cos \theta)t
    \end{align*}
    
    $$ 速度三角形的面积有两种算法：
  - 1. 以$gt$为底，以$v_{0}\cos \theta$为高： $$
    
       \begin{align*}
       S=\dfrac{1}{2}v_{0}\cos \theta \cdot gt=\dfrac{1}{2}gx
       \end{align*}
       
    $$
  - 2. 以$v_{0}$和$v$为邻边： $$
    
       \begin{align*}
       S=\dfrac{1}{2}v_{0}v\sin \phi
       \end{align*}
       
    $$ 于是可得 $$
    
    \begin{align*}
    gx=v_{0}v\sin \phi \implies x=\dfrac{v_{0}v\sin \phi}{g}
    \end{align*}
    
    $$ 根据能量守恒可得，末速度$v$为一定值： $$
    
    \begin{align*}
    \dfrac{1}{2}mv^{2}-\dfrac{1}{2}mv_{0}^{2}=mgh \implies v=\sqrt{ 2gh+v_{0}^{2} }
    \end{align*}
    
    $$ 那么，当$\phi=\dfrac{\pi}{2}$时，$x$取得最大值。此时， $$
    
    \begin{align*}
    \tan \theta=\dfrac{v_{0}}{v}=\dfrac{v_{0}}{\sqrt{ 2gh+v_{0}^{2} }}
    \end{align*}
    
    $$ 最大射程 $$
    
    \begin{align*}
    x_{\mathrm{max}}=\dfrac{v_{0}}{g}\sqrt{ v_{0}^{2}+2gh }
    \end{align*}
    
    $$ **解法二**：利用[斜抛包络线](https://bojian.cc/%E6%96%9C%E6%8A%9B%E5%8C%85%E7%BB%9C%E7%BA%BF)做文章。 直接用斜抛包络线的结论：斜抛包络线是先把抛点抬高$H=\dfrac{v_{0}^{2}}{2g}$后，再以$v_{0}$平抛的轨迹。 ![](<../_assets/9b39cf085d91a0a1d1bd1d8449acb3d49e352e98625c330728b8220ef90756bc.png>)
  - 斜抛包络线与水平面的交点就是以各种抛射角抛射所能打到的最远点，因此 $$
    
    \begin{align*}
    x_{\mathrm{max}}=v_{0}\sqrt{ \dfrac{2(H+h)}{g} }=\dfrac{v_{0}}{g}\sqrt{ v_{0}^{2}+2gh }
    \end{align*}
    
    $$
- 5 斜面上的斜抛
  - 如图所示，在斜面顶端以初速度$v_{0}$抛出一个质点，$v_{0}$与斜面的夹角为$\alpha$，斜面的倾角为$\theta$，求小球在斜面上的最大射程$s_{\mathrm{max}}$以及对应的抛射角（用$\alpha$表示）。
  - ![](<../_assets/164ad3a114117901d41ecc4240051be5b905b40e2ead76b4a2c594ce73f3f1b2.png>)
  - 解：利用斜交分解的位移三角形做文章。
  - ![](<../_assets/80294fb74a6a29f73c63ec3dffeee3da6f2ed27048ea96c099d8bf6f1d2e2739.png>)
  - 对位移三角形列正弦定理，得 $$
    
    \begin{align*}
    \dfrac{s}{\sin(\dfrac{\pi}{2}-\alpha+\theta)}=\dfrac{\dfrac{1}{2}gt^{2}}{\sin \alpha}
    =\dfrac{v_{0}t}{\sin(\dfrac{\pi}{2}-\theta)}\end{align*}
    
    $$ 化简为： $$
    
    \begin{align*}
    \dfrac{s}{\cos(\alpha-\theta)}=\dfrac{\dfrac{1}{2}gt^{2}}{\sin \alpha}
    =\dfrac{v_{0}t}{\cos \theta}
    \end{align*}
    
    $$ 连等式可以拆成两个等式组成的方程组： $$
    
    \begin{align*}
    \dfrac{\dfrac{1}{2}gt^{2}}{\sin \alpha}
    =\dfrac{v_{0}t}{\cos \theta}\implies t=\dfrac{2v_{0}\sin \alpha}{g\cos \theta}
    \end{align*}
    
    $$ $$
    
    \begin{align*}
    s&=\dfrac{v_{0}t \cos(\alpha-\theta)}{\cos \theta}\\
    &=\dfrac{v_{0}^{2}}{g\cos ^{2}\theta}(2\sin \alpha \cos(\alpha-\theta))
    \end{align*}
    
    $$ 利用和差化积公式，继续化简，得到射程$s$与抛射角$\alpha$的函数关系：
  - [!note] 射程$s$与抛射角$\alpha$的函数关系 $$
    
    > \begin{align*}
    > s=\dfrac{v_{0}^{2}}{g\cos ^{2}\theta}(\sin(2\alpha-\theta)+\sin \theta)
    > \end{align*}
    > 
    $$
  - 1. 最值分析 当$2\alpha-\theta=\dfrac{\pi}{2}\iff \alpha=\dfrac{\pi}{4}+\dfrac{\theta}{2}$时，$s$取得最大值， $$
    
       \begin{align*}
       s_{\mathrm{max}}=\dfrac{v_{0}^{2}}{g\cos ^{2}\theta}(1+\sin \theta)=\dfrac{v_{0}^{2}}{g(1-\sin \theta)}
       \end{align*}
       
    $$ $s$取得最大值时，抛出方向沿着竖直方向和斜面所成夹角的角平分线。 ![](<../_assets/8795940dc4a3ad2c573b2690ffee4e7508d3cb3bf47e0c176994a834dc19fcc3.png>)
  - 2. 性态分析 注意解析式中$\sin(2\alpha-\theta)$这一项，它的图象关于$2\alpha-\theta=\dfrac{\pi}{2}\iff \alpha=\dfrac{\pi}{4}+\dfrac{\theta}{2}$对称，则$s$也关于$\dfrac{\pi}{4}+\dfrac{\theta}{2}$对称。这说明，同一个射程对应两个不同的抛射角$\alpha_{1}$和$\alpha_{{2}}$，且满足$\alpha_{1}+\alpha_{{2}}=\dfrac{\pi}{2}+\theta$
