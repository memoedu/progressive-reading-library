# 单棒+电容

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E5%8D%95%E6%A3%92%2B%E7%94%B5%E5%AE%B9)
- ![](<../_assets/2c500b66eaf8242970176c3ccfcd47b57de1ee50b7b31f04ee6f8357ecf2dc12.png>)
- 1 动力学分析
  - 闭合电路的欧姆定律 $$
    
    B l v=U+I R \Rightarrow I=\frac{B l v-U}{R}
    
    $$ 安培力 $$
    
    F_{\mathrm{A}}=\frac{B l(B l v-U)}{R}
    
    $$ 与 $v$ 反向。
  - 牛顿第二定律 $$
    
    F_{\mathrm{A}}=m a
    
    $$ 分析规律： $$
    
    \left\{\begin{array}{l}
    v \downarrow \\
    U \uparrow
    \end{array} \Rightarrow F_{\mathrm{A}} \downarrow \Longrightarrow a \downarrow\right.
    
    $$ 导体棒做 $a$ 逐渐减小的减速运动，直至安培力减小为 $0$ ，此时 $$
    
    B l v=U
    
    $$ 画出 $v-t$ 图： ![](<../_assets/91e3dc2da1149ac1909800849601e83092bcdb9bfd908ea26452f6547a159b6f.png>)
- 2 动量定理
  - 对全过程： $$
    
    \begin{equation*}
    m v_0-m v=B \bar{I} l t_1=B l q \tag{1}
    \end{equation*}
    
    $$ 式中的 $q$ 表示在棒减速的过程中，充入电容器的电量。
  - 电容器的电量 $$
    
    q=C U
    
    $$ 达到稳定时，有 $$
    
    U=B l v
    
    $$ 则 $$
    
    q=C B l v
    
    $$ 代入 式 $(1)$ 得： $$
    
    m v_0-m v=C B^2 l^2 v \Rightarrow v=\frac{m v_0}{m+C B^2 l^2}
    
    $$
- 3 动能定理
  - 安培力做负功，表示机械能转化为电能。
  - 棒的机械能减少 $\dfrac{1}{2} m v_0^2-\dfrac{1}{2} m v^2$ ，则回路的电能增加 $\dfrac{1}{2} m v_0^2-\dfrac{1}{2} m v^2$ 。增加的电能转化为两部分［不考虑电磁辐射］：
  - 储存在电容器中的电场能 $E_1=\dfrac{1}{2} C U^2$
  - 电阻 $R$ 上消耗的焦耳热 $Q$
  - 综上， $$
    
    \frac{1}{2} C U^2+Q=\frac{1}{2} m v_0^2-\frac{1}{2} m v^2
    
    $$
- 4 微分方程
  - 4.1 思路一
    - 由牛顿第二定律（取初速度方向为正方向）： $$
      -\dfrac{Bl(Blv - U)}{R} = ma = m\dfrac{\mathrm{d}v}{\mathrm{d}t}
      $$ 从 $0$ 时刻到任意时刻 $t$，对棒应用动量定理，建立瞬时速度 $v$ 与电容器极板电压 $U$ 的关系： $$
      mv_0 - mv = Blq = CBlU \implies U = \dfrac{m(v_0 - v)}{CBl}
      $$ 将 $U$ 代入牛顿第二定律方程消去电学变量，整理得： $$
      -\dfrac{Bl}{R}\left[ Blv - \dfrac{m(v_0 - v)}{CBl} \right] = m\dfrac{\mathrm{d}v}{\mathrm{d}t}
      $$ 通分并提取含 $v$ 的项： $$
      -\dfrac{m + CB^2l^2}{mRC}\left( v - \dfrac{mv_0}{m + CB^2l^2} \right) = \dfrac{\mathrm{d}v}{\mathrm{d}t}
      $$ 引入常数 $k = \dfrac{m + CB^2l^2}{mRC}$ 以及稳定时的末速度 $v_\text{m} = \dfrac{mv_0}{m + CB^2l^2}$，化为标准形式： $$
      k(v - v_\text{m}) = -\dfrac{\mathrm{d}v}{\mathrm{d}t}
      $$ 此方程可分离变量： $$
      -k\mathrm{d}t = \dfrac{1}{v - v_\text{m}}\mathrm{d}v
      $$ 两边同时不定积分： $$
      -k\int \mathrm{d}t = \int \dfrac{1}{v - v_\text{m}}\mathrm{d}v
      $$ 即 $$
      -kt = \ln(v - v_\text{m}) + C_0
      $$
    - $t = 0$ 时，$v = v_0$，代入得积分常数 $C_0 = -\ln(v_0 - v_\text{m})$，则： $$
      -kt = \ln(v - v_\text{m}) - \ln(v_0 - v_\text{m})\\\dfrac{v - v_\text{m}}{v_0 - v_\text{m}} = \mathrm{e}^{-kt}\\v = v_\text{m} + (v_0 - v_\text{m})\mathrm{e}^{-kt}
      $$
    - 将 $v_\text{m} = \dfrac{mv_0}{m + CB^2l^2}$ 代入展开，可得瞬时速度表达式： $$
      v = \dfrac{mv_0}{m + CB^2l^2} + \dfrac{CB^2l^2 v_0}{m + CB^2l^2}\mathrm{e}^{-kt}
      $$
    - 其中 $k = \dfrac{m + CB^2l^2}{mRC}$。
  - 4.2 思路二
    - 由闭合电路的欧姆定律： $$
      Blv = U + IR
      $$ 两边对时间 $t$ 求导： $$
      Bl\dfrac{\mathrm{d}v}{\mathrm{d}t} = \dfrac{\mathrm{d}U}{\mathrm{d}t} + R\dfrac{\mathrm{d}I}{\mathrm{d}t}
      $$
    - 将 $\dfrac{\mathrm{d}v}{\mathrm{d}t} =a= -\dfrac{BlI}{m}$ 和 $\dfrac{\mathrm{d}U}{\mathrm{d}t} = \dfrac{I}{C}$ 代入上式，得 $$
      -\dfrac{B^2l^2}{m}I = \dfrac{1}{C}I + R\dfrac{\mathrm{d}I}{\mathrm{d}t}
      $$ 移项整理得关于电流 $I$ 的微分方程： $$
      \left( \dfrac{B^2l^2}{mR} + \dfrac{1}{RC} \right)I = -\dfrac{\mathrm{d}I}{\mathrm{d}t}
      $$
    - 引入 $k = \dfrac{m + CB^2l^2}{mRC}$，化为标准形式： $$
      kI = -\dfrac{\mathrm{d}I}{\mathrm{d}t}
      $$ 此方程可分离变量： $$
      -k\mathrm{d}t = \dfrac{1}{I}\mathrm{d}I
      $$ 两边同时不定积分： $$
      -k\int \mathrm{d}t = \int \dfrac{1}{I}\mathrm{d}I\\-kt = \ln I + C_0
      $$
    - $t = 0$ 时，电容器未带电（$U = 0$），初始电流 $I_0 = \dfrac{Blv_0}{R}$，代入得 $C_0 = -\ln I_0$，则： $$
      -kt = \ln I - \ln I_0\\\dfrac{I}{I_0} = \mathrm{e}^{-kt}\\I = \dfrac{Blv_0}{R}\mathrm{e}^{-kt}
      $$
    - 再由牛顿第二定律 $\dfrac{\mathrm{d}v}{\mathrm{d}t} = -\dfrac{Bl}{m}I$，两边对时间积分即可求出速度 $v$： $$
      v - v_0 = \int_0^t \left( -\dfrac{B^2l^2 v_0}{mR}\mathrm{e}^{-kt} \right)\mathrm{d}t = \dfrac{B^2l^2 v_0}{mRk}\left( \mathrm{e}^{-kt} - 1 \right)
      $$
    - 将 $k = \dfrac{m + CB^2l^2}{mRC}$ 代入化简，得： $$
      v = \dfrac{mv_0}{m + CB^2l^2} + \dfrac{CB^2l^2 v_0}{m + CB^2l^2}\mathrm{e}^{-kt}
      $$
    - 其中 $k = \dfrac{m + CB^2l^2}{mRC}$。
