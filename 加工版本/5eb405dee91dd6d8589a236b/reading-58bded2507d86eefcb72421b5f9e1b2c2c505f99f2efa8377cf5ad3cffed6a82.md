# 11复杂电路的简化和变换

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/16%E6%81%92%E5%AE%9A%E7%94%B5%E6%B5%81/11%E5%A4%8D%E6%9D%82%E7%94%B5%E8%B7%AF%E7%9A%84%E7%AE%80%E5%8C%96%E5%92%8C%E5%8F%98%E6%8D%A2)
- 1 三端网络的星三角变换
  - 三端网络的电阻有两种基本模式，左图为星形接法，右图为三角形接法。 $1,2,3$ 是网络的三个端子。如果要求任意两个端子之间的电阻相等，那么它们对外部电路的作用就是等效的。这时，内部电阻具有两组换算关系。
  - ![](<../_assets/b321033ae60203bdaff85b477c194f7cca453e87c8d743b9140ab5b06762fd13.webp>)星变三角： $$
    
    R_{i j}=\frac{R_{i} R_{j}+R_{j} R_{k}+R_{i} R_{k}}{R_{k}}
    
    $$ 记忆方法：分子是星形网络中任意两个电阻求积，再遍历求和。分母是待求三角边＂对面＂星形端子的电阻。例如，求 $R_{12}$ 时，分母是 3 号端子所连的电阻。
  - 三角变星： $$
    
    R_{i}=\frac{R_{i j} R_{i k}}{R_{i j}+R_{j k}+R_{i k}}
    
    $$ 记忆方法：分母是三角形网络中各电阻之和，分子是三角形网络中连接对应端子的电阻之积。例如求 $R_{1}$ 时，$R_{1}$ 连接 1 号端子，在三角形网络中连接 1 号端子的是 $R_{12}$ 和 $R_{13}$ 。所以公式中的分子为 $R_{12} R_{13}$ 。
  - 例1 在如图所示的电路中，已知 $\mathscr{E}=5 \mathrm{~V}$ ，内阻 $r=\frac{3}{7} \Omega$ 。电阻 $R_{1}=1 \Omega, R_{2}=2 \Omega, R_{3}=3 \Omega$ 。求干路电流 $I$ 。 ![](<../_assets/981b049f62a81c7baec26a651fc2151a8133dca6667501d3cb983e87cf92bbd2.jpg>)
  - 【解析】将左侧 $R_{1}, R_{2}, R_{3}$ 组成的三角形电路转化为星形电路。 ![](<../_assets/b68dc83cb11b6c7f2d2c6bf4950877dacb56bdbe8d0621e7fd2fee916a1de70d.jpg>)
  - $$
    
    \begin{gathered}
    r_{1}=\frac{R_{2} R_{3}}{R_{1}+R_{2}+R_{3}}=\frac{6}{6}=1 \Omega \\
    r_{2}=\frac{R_{1} R_{2}}{R_{1}+R_{2}+R_{3}}=\frac{2}{6}=\frac{1}{3} \Omega \\
    r_{3}=\frac{R_{1} R_{3}}{R_{1}+R_{2}+R_{3}}=\frac{3}{6}=\frac{1}{2} \Omega
    \end{gathered}
    
    $$
  - 这样，电路就变成简单的混联电路了。
  - $$
    
    \begin{gathered}
    R=r_{1}+\left(r_{2}+R_{3}\right) / /\left(r_{3}+R_{2}\right)=\frac{17}{7} \Omega \\
    I=\frac{\mathscr{E}}{R+r}=\frac{7}{4} \mathrm{~A}
    \end{gathered}
    
    $$
- 2 对称电阻网络
  - 在一个复杂电路中，如果能找到在电阻结构上呈现对称性的节点，则这些节点都是等电势点。等电势点之间的导线和电阻可以直接去掉，以简化电路。
  - 例1 $n$ 边形的顶点顺次记为 $A, B, C, \cdots$ 在其每一条边、每一条对角线上都接入阻值为 $R$ 的电阻。求 $R_{A B}$ 。
  - 【解析】例如 $n=5$ 的情景。 ![](<../_assets/23e749b71a14e906130edee679aba52d1d65d05daaad478d631d5d3da5fd94e5.jpg>)
  - 从而去掉 $C D 、 D E 、 C E$ 三条支路，简化为下面的电路： ![](<../_assets/afc8c0555052410b5c836244b974eb63abfa2bf0ee253cb99be58c0e83dba825.jpg>)
  - 推广到 $n$ 边形：
  - $$
    
    \begin{aligned}
    R_{A B} & =R / / 2 R / / 2 R / / 2 R \\
    & =\frac{R}{2} / / 2 R=\frac{2 R}{5}
    \end{aligned}
    
    $$
  - $$
    
    \begin{aligned}
    R_{A B}= & R / / \underbrace{2 R / / 2 R / / 2 R}_{(n-2) \text { 组 }} \\
    & =R / / \frac{2 R}{n-2}=\frac{2}{n} R
    \end{aligned}
    
    $$