# 13电场和电介质的相互作用

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/14%E9%9D%99%E7%94%B5%E5%9C%BA/13%E7%94%B5%E5%9C%BA%E5%92%8C%E7%94%B5%E4%BB%8B%E8%B4%A8%E7%9A%84%E7%9B%B8%E4%BA%92%E4%BD%9C%E7%94%A8)
- 1 电介质分子的电矩
  - 分子电矩
  - $$
    
    p=q l
    
    $$
  - $q$ 是分子的电量，$l$ 是负电荷指向正电荷的矢量。
  - 极性分子具有固有电矩。一般分子的固有电矩，数量级在 $10^{-30} \mathrm{C} \cdot \mathrm{m}$ 。非极性分子在外电场中会产生感生电矩，数量级在 $10^{-35} \mathrm{C} \cdot \mathrm{m}$ 。
- 2 电介质的极化
  - 电介质在外电场的作用下，出现面束缚电荷（或叫面极化电荷）。 定义电极化强度：
  - $$
    
    P=\frac{\sum p_{i}}{\Delta V} 。
    
    $$
  - 对于非极性分子：
  - $$
    
    P=n p
    
    $$
  - 对于弱场、各向同性的电介质，实验证明：电极化强度 $P=\varepsilon_{0}\left(\varepsilon_{r}-1\right) E$ 面束缚电荷：
  - $$
    
    q_{\mathrm{out}}=\oint_{S} P \cdot \mathrm{~d} S
    
    $$
  - 体束缚电荷：
  - $$
    
    q_{\mathrm{in}}=-\oint_{S} P \cdot \mathrm{~d} S
    
    $$
- 3 电介质的击穿
  - 电介质的极化只是外电场不太强时的效应。如果外电场很强，有可能破坏电介质的绝缘性能，就是说，电介质分子中的正负电荷有可能被拉开，成为自由电荷。一种电介质材料能承受的不被击穿的最大场强，叫做介电强度。
  - 空气的介电强度约为 $3 \mathrm{kV} / \mathrm{mm}$ 。
- 4 电位移矢量 $D$
  - 定义
  - $$
    
    D=\varepsilon_{0} E+P
    
    $$
  - 对于弱场、各向同性的电介质，
  - $$
    
    D=\varepsilon_{0} \varepsilon_{r} E=\varepsilon E
    
    $$
  - $E$ 的高斯定理：
  - $$
    
    \oint_{S} E \cdot \mathrm{~d} S=\frac{1}{\varepsilon_{0}}\left(q_{\text {自由 }}+q_{\text {束缚 }}\right)
    
    $$
  - $D$ 的高斯定理：
  - $$
    
    \oint_{S} D \cdot \mathrm{~d} S=q_{\text {自由 }}
    
    $$
  - 推导：
  - $$
    
    \oint_{S} E \cdot \mathrm{~d} S=\frac{1}{\varepsilon_{0}}\left(q_{\text {自由 }}+q_{\text {束缚 }}\right)
    
    $$
  - 其中，$q_{\text {束缚 }}=-\oint_{S} P \cdot \mathrm{~d} S$ 代入得：
  - $$
    
    \oint_{S} E \cdot \mathrm{~d} S=\frac{1}{\varepsilon_{0}} q_{\text {自由 }}-\frac{1}{\varepsilon_{0}} \oint_{S} P \cdot \mathrm{~d} S
    
    $$
  - $$
    
    \begin{gathered}
    \varepsilon_{0} \oint_{S} E \cdot \mathrm{~d} S+\oint_{S} P \cdot \mathrm{~d} S=q_{\text {自由 }} \\
    \oint_{S}\left(\varepsilon_{0} E+P\right) \cdot \mathrm{d} S=q_{\text {自由 }}
    \end{gathered}
    
    $$
  - ![](<../_assets/7fdce4455a89a538fbb2a46ff747cac46d057a92785a74c41a7954e79c164e7e.jpg>)
- 5 静电场的边界条件
  - 在电场中，两种介质的交界面两侧，满足
  - $$
    
    \left\{\begin{array}{l}
    E_{1 \mathrm{t}}=E_{2 \mathrm{t}} \\
    D_{1 \mathrm{n}}=D_{2 \mathrm{n}}
    \end{array}\right.
    
    $$
  - $E_{1 \mathrm{t}}=E_{2 \mathrm{t}}$ 的证明：构造穿越界面两侧的闭合回路，利用环路定理积分。 $D_{1 \mathrm{n}}=D_{2 \mathrm{n}}$ 的证明：构造两个底面分居两种介质的扁圆柱，通过 $D$ 的高斯定理得到。 由此结论，还能推导出 $D$ 线的折射定律：
  - $$
    
    \frac{\tan \theta_{1}}{\tan \theta_{2}}=\frac{\varepsilon_{1}}{\varepsilon_{2}}
    
    $$
  - ![](<../_assets/9ab2c72bf430072479ae6223ec154398d5095de7a43613f6474f136b2ca5f56a.jpg>)