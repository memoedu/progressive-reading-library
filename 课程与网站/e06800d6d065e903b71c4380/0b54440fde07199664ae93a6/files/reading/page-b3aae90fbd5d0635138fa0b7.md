# 变力做功

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E5%8F%98%E5%8A%9B%E5%81%9A%E5%8A%9F)
- [!example] 例题1 设 $F$ 与切线夹角始终为 $\alpha$ ，大小不变，求从 $A$ 到 $B$ 的过程中 $F$ 所做的功。
- ![](<../_assets/32422aadb7b17dd88bf6552ad4a08df5597a8ccb608f6b13e5dce688659f2fd8.png>) 【分析】
- 研究过程中的任意一点 $P$ 。 ![](<../_assets/384c24ca359f2dfdee966a8f942ebba912e56d3eedfca6c0e75799676e0f1db6.png>)
- 在 $P$ 点附近，$F$ 做的微元功 $$
  \mathrm{d} W=F \cos \alpha \mathrm{~d} l
  $$ $\mathrm{d} W$ 在整个过程中保持恒定，因此全过程 $F$ 做的功为 $$
  W=F \cos \alpha \cdot R \theta
  $$
- [!example] 例题2 如下图所示，问 $W_{A B}$ 和 $W_{B C}$ 的关系。
- ![](<../_assets/9826f87da6a107144b9ae2cac8a0f6cf0516c9e93a7db5d40baca7fadc7502b5.png>) 【分析】
- 研究过程中的任意一点 $P$ 。
- ![](<../_assets/c360969855297efee23d3615aff73a94dd17ab7ab3cca55c4552e17e4639ff27.png>)
- 在 $P$ 点附近，$F$ 做的微元功为
- $$
  
  \mathrm{d} W=F \cos \theta \mathrm{~d} l
  
  $$
- 随着小球位置上升，$\theta \uparrow \Rightarrow \mathrm{d} W \downarrow$ ，因此 $$
  
  W_{A B}>W_{B C}
  
  $$
- [!example] 例题3 如下图所示，恒力 $F$ 将物体从 $A$ 拉到 $B$ ，求这个过程中，绳子对物块做的功。
- ![](<../_assets/2586db373d2fe389d7c7011458f7dde58ec214c877a96cec03b59e028d904e21.png>) 【分析】
- 研究过程中的任意一点 $P$ 。建立如下图所示的坐标系。记 $O P=l$ 。
- ![](<../_assets/c88c843d82e05b05ee01492a7075edbce0a1267e6411b900e307876df60c740f.png>)
- 在 $P$ 点附近，$F$ 做的微元功为
- $$
  
  \mathrm{d} W=-F \cos \theta \mathrm{~d} l
  
  $$
- 必须进一步寻找 $\theta$ 与 $l$ 的函数关系，才能统一被积函数的变量和积分变量。
- 注意到 $$
  
  \tan \theta=\frac{h}{l} \Rightarrow l=\frac{h}{\tan \theta}
  
  $$ 两边同时微分，得 $$
  
  \mathrm{d} l=h \mathrm{~d}\left(\frac{1}{\tan \theta}\right)=-\frac{h}{\sin ^2 \theta} \mathrm{~d} \theta
  
  $$ 微元功 $$
  
  \mathrm{d} W=F h \frac{\cos \theta}{\sin ^2 \theta} \mathrm{~d} \theta
  
  $$ 积分得 $$
  
  W=F h \int_\alpha^\beta \frac{\cos \theta}{\sin ^2 \theta} \mathrm{~d} \theta=F h\left[-\frac{1}{\sin \theta}\right]_\alpha^\beta=F h\left(\frac{1}{\sin \alpha}-\frac{1}{\sin \beta}\right)
  
  $$
- 以上是本题的通用解法。但对于尚未系统学习微积分的同学来说，这个方法是很难想到的，并且计算也较繁琐。以下介绍一种常用的转换思考。大家需要先掌握一个结论：不可伸长的轻绳配合无摩擦的定滑轮，只能起到传递能量的作用。或者等价表述为：不可伸长的轻绳对其两端物体做的总功为 $0$。相应的证明，参见绳张力对绳两端物体做的总功 [↗](<../全书大纲.md#page-143963902341a976444a3c71>)。
- 利用此结论可知，绳子对物体做的功，等于拉力 $F$ 对绳子自由端做的功。因此，问题变得非常简单，仅需求出自由端移动的距离 $s$ 即可，这个距离等于滑轮左侧绳长的减小量，即 $$
  
  s=\frac{h}{\sin \alpha}-\frac{h}{\sin \beta}
  
  $$ 因此，
- $$
  
  W=F s=F h\left(\frac{1}{\sin \alpha}-\frac{1}{\sin \beta}\right)
  
  $$
