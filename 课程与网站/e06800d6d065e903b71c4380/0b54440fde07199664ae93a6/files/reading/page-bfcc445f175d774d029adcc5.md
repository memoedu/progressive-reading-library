# 04平抛运动

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/05%E6%9B%B2%E7%BA%BF%E8%BF%90%E5%8A%A8/04%E5%B9%B3%E6%8A%9B%E8%BF%90%E5%8A%A8)
- 1 平抛运动的常用结论
  - 求解平抛运动，最关键的思想就是＂分解＂，把运动分解为水平方向的匀速直线运动、竖直方向的自由落体运动，注意两个分运动的等时性，很多问题可以迎刃而解。
  - 设一物体在地球表面做平抛运动。我们关心以下参数：
  - 1. 竖直位移 $$
    \quad h=\frac{1}{2} g t^{2}
    $$
  - 2. 水平位移 $$
    \quad x=v_{0} t
    $$
  - 3. 总位移 $$
    \quad d=\sqrt{h^{2}+x^{2}}
    $$
  - 4. 竖直速度 $$
    v_{y}=g t
    $$
  - 5. 水平速度 $$
    v_{x}=v_{0}
    $$
  - 6. 合速度 $$
    \quad v=\sqrt{v_{x}^{2}+v_{y}^{2}}
    $$
  - 7. 位移偏向角 $$
    \quad \tan \phi=\frac{h}{x}=\frac{g t}{2 v_{0}}
    $$
  - 8. 速度偏向角 $$
    \quad \tan \theta=\frac{v_{y}}{v_{0}}=\frac{g t}{v_{0}}
    $$
  - 9. 初动能 $$
    E_{\mathrm{k} 0}=\frac{1}{2} m v_{0}^{2}
    $$
  - 10. 末动能 $$
    
    E_{\mathrm{k}}=E_{\mathrm{k} 0}+m g h
    
    $$
  - 以上参数中，$h$ 和 $t$ 不独立，$\phi$ 和 $\theta$ 不独立，$E_{\mathrm{k} 0}$ 和 $v_{0}$ 不独立。其余任意两个参数都是独立的，任取两个独立的参数，都可以推导出其他的所有参数。
  - 例如，已知初动能 $E_{\mathrm{k} 0}$ 和位移偏向角 $\phi$ ，求末动能 $E_{\mathrm{k}}$ 。
  - 解： $$
    E_{\mathrm{k}}=E_{\mathrm{k} 0}+m g h
    $$ $$
    h=\frac{1}{2} g t^{2}
    $$ $$
    \tan \phi=\frac{g t}{2 v_{0}} \Rightarrow t=\frac{2 v_{0} \tan \phi}{g}
    $$ 则 $$
    h=\dfrac{2 v_{0}^{2} \tan ^{2} \phi}{g}
    $$ $$
    \begin{align*}
    E_{\mathrm{k}}&=E_{\mathrm{k} 0}+m g \frac{2 v_{0}^{2} \tan ^{2} \phi}{g}\\
    &=E_{\mathrm{k} 0}+4 E_{\mathrm{k} 0} \tan ^{2} \phi\\
    &=E_{\mathrm{k} 0}\left(1+4 \tan ^{2} \phi\right)
    \end{align*}
    $$ 平抛运动常和斜面问题结合在一起，这类问题的突破口往往就是角度，只要在斜面的倾角和平抛运动的两个偏向角之间建立联系，就能找到等量关系。注意，两个偏向角并不独立，而是有一固定的关系：
  - $$
    
    \tan \theta=2 \tan \phi
    
    $$
  - 这一关系引申出一个重要的推论：
  - [!important] 平抛运动的速度矢量，反向延长线必然通过位移三角形底边的中点。
  - ![](<../_assets/a85569d24d64a47172f9024ebdb66e975092f999bfa5038e1989d5c948c0ed17.png>)
  - 上图中，末速度$v$的反向延长线，通过$AB$的中点$M$。
  - 近年的高考题中，平抛运动常常有体育项目的背景，比如球类运动的出界、撞网，足球射门时的门框、门柱等等。这类问题分析的难度主要在于临界值。
  - 带电粒子在匀强电场中的类平抛运动，我们在后续章节中详论。
- 2 平抛与斜面模型的结合
  - 2.1 从斜面上平抛
    - ![](<../_assets/68ff4f7d7309ac2127268222c7d35b85b5d5f3ccc61c7b321f77829c2a64a556.png>)
    - 此情景的典型特征是：当小球落回斜面时，位移偏向角恰好等于斜面倾角$\theta$。抓住这个几何约束，相关问题迎刃而解。
    - 1. **物体在空中运动的时间**$t$
    - 1. 解:
    - 1. 位移偏向角 $$
      
         \begin{align*}
         \phi=\theta
         \end{align*}
         
      $$ 位移偏向角的正切 $$
      \tan \phi=\dfrac{gt}{2v_{0}}
      $$ 则有 $$
      
         \begin{align*}
         \tan \theta=\dfrac{gt}{2v_{0}}\implies t=\dfrac{2v_{0}\tan \theta}{g}
         \end{align*}
         
      $$ 结论：时间与$v_{0}$成正比。
    - 2. **物体在空中运动的位移大小**$s$
    - 2. 解：
    - 2. 竖直位移 $$
      
         \begin{align*}
         h=\dfrac{1}{2}gt^{2}=\dfrac{2v_{0}^{2}\tan ^{2} \theta}{g}
         \end{align*}
         
      $$ 水平位移 $$
      
         \begin{align*}
         x=v_{0}t=\dfrac{2v_{0}^{2}\tan \theta}{g}
         \end{align*}
         
      $$ 位移 $$
      
         \begin{align*}
         s=\sqrt{ h^{2}+s^{2} }=\dfrac{2v_{0}^{2}\tan \theta}{g}
         \sqrt{ 1+\tan ^{2}\theta }\end{align*}
         
      $$ 结论：竖直位移、水平位移、总位移都和$v_{0}^{2}$成正比。
    - 3. **物体落在斜面上时与斜面的夹角**$\alpha$
    - 3. 解：
    - 3. 速度偏向角$\beta$的正切 $$
      
         \begin{align*}
         \tan \beta=2\tan \theta
         \end{align*}
         
      $$ 末速度与斜面的夹角 $$
      
         \begin{align*}
         \alpha=\beta-\theta
         \end{align*}
         
      $$ 求夹角的正切: $$
      \begin{align*}
         \tan \alpha&=\tan(\beta-\theta)\\
         &=\dfrac{\tan \beta-\tan \theta}{1+\tan \beta \tan \theta}\\
         &=\dfrac{2\tan \theta-\tan \theta}{1+2\tan \theta \tan \theta}\\
         &=\dfrac{\tan \theta}{1+2\tan ^{2}\theta}
         \end{align*}
         
      $$ 结论：夹角是恒定的，无论小球初速度多大，落在斜面上时的末速度是彼此平行的。
    - 4. **物体落在斜面上时的末动能**$E_{\mathrm{k}}$
    - 4. 解：
    - 4. 末动能 $$
      
         \begin{align*}
         E_{\mathrm{k}}&=\dfrac{1}{2}mv_{0}^{2}+mgh\\
         &=\dfrac{1}{2}mv_{0}^{2}+2m{v_{0}^{2}\tan ^{2} \theta}\\
         &=\dfrac{1}{2}mv_{0}^{2}(1+4\tan ^{2}\theta)
         \end{align*}
         
      $$ 结论：末动能和初动能的比值为一定值： $$
      
         \begin{align*}
         \dfrac{E_{\mathrm{k}}}{\dfrac{1}{2}mv_{0}^2}=1+4\tan ^{2}\theta
         \end{align*}
         
      $$
    - 5. **物体何时距离斜面最远？最远距离**$d_{\mathrm{max}}$**是多大？**
    - 5. 解：沿斜面的切向和法向正交分解，当法向速度减为$0$时，物体离斜面最远。
    - 5. 法向运动描述：初速度为$-v_{0}\sin \theta$，加速度为$g\cos \theta$
    - 5. 法向速度 $$
      
         \begin{align*}
         v_{\mathrm{N}}
         =-v_{0}\sin \theta+(g\cos \theta)t
         \end{align*}
         
      $$ 令$v_{\mathrm{N}}=0$得 $$
      
         \begin{align*}
         t=\dfrac{v_{0}\tan \theta}{g}
         \end{align*}
         
      $$ 注意，这个时间正好是总飞行时间的一半。这并不是巧合，因为在斜面的法向上，小球的运动类似竖直上抛，从离开斜面到最远点，再从最远点落回斜面，时间必定是对称平分的。但要注意，轨迹形状并不完全对称，这是因为在斜面的切向上，小球并不是匀速运动。
    - 5. 最远距离 $$
      
         \begin{align*}
         d_{\mathrm{max}}=\dfrac{v_{0}^{2}\sin^2\theta}{2g\cos \theta}
         \end{align*}
         
      $$
  - 2.2 从斜面外某点向斜面平抛
    - 2.2.1 垂直击打斜面
      - 此情景的典型特征是：当小球击打斜面时，速度偏向角恰好与斜面倾角$\theta$互余。
    - 2.2.2 以最小位移击打斜面
      - 此情景的典型特征是：当小球击打斜面时，位移偏向角恰好与斜面倾角 $\theta$ 互余。
- 3 抛体运动和竖直墙壁的结合
  - 墙壁间的平抛反射问题 [↗](<../全书大纲.md#page-ae224cb5f4a9199a970049e3>)
