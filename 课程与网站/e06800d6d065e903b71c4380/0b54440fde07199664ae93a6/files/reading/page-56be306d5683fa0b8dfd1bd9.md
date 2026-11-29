# 综合题

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E7%BB%BC%E5%90%88%E9%A2%98)
- 已知 $O 、 A 、 B 、 C$ 为同一直线上的四点，$A B$ 间的距离为 $l_{1}, B C$ 间的距离为 $l_{2}$ ，一物体自 $O$ 点由静止出发，沿此直线做匀加速运动，依次经过 $A 、 B 、 C$ 三点，已知物体通过 $A B$ 段与 $B C$ 段所用的时长相等，求 $O A$ 的距离。
- 【解析】纯字母变量的问题，考数理结合能力，对解方程组的要求是比较高的。
- 解决运动学问题，应该先画个情景图，作好信息的梳理和标注，增强画面感。
- ![](<../_assets/7f9f99aad57eb62a6e3aac9e7911fb8cac0ed6bb9a0b0db8c74e9ebe354a5ea3.jpg>)
- 下面考虑对运动过程分段建模，一些有用的经验是：
- （1）建模时，尽量用同一组公式
- （2）尽量研究从 $O$ 点开始的过程，充分利用初速度为 0 。
- 法一：用速方差公式 $2 a s=v_{t}^{2}$ 建模
- 对 $O A$ 段：
- $$
  
  \begin{equation*}
  2 a l=v_{A}^{2} \tag{1}
  \end{equation*}
  
  $$
- 对 $O B$ 段：
- $$
  
  \begin{equation*}
  2 a\left(l+l_{1}\right)=v_{B}^{2} \tag{2}
  \end{equation*}
  
  $$
- 对 $O C$ 段：
- $$
  
  \begin{equation*}
  2 a\left(l+l_{1}+l_{2}\right)=v_{C}^{2} \tag{3}
  \end{equation*}
  
  $$
- 再由 $v_{B}-v_{A}=v_{C}-v_{B}$（都等于 $a t$ ）得
- $$
  
  \begin{equation*}
  2 v_{B}=v_{A}+v_{C} \tag{4}
  \end{equation*}
  
  $$
- 由（1）、（2）、（3）解出 $v_{A} 、 v_{B} 、 v_{C}$ ，代入（4）：
- $$
  
  \begin{aligned}
  2 a l & =v_{A}^{2} \Rightarrow v_{A}=\sqrt{2 a l} \\
  2 a\left(l+l_{1}\right) & =v_{B}^{2} \Rightarrow v_{B}=\sqrt{2 a\left(l+l_{1}\right)} \\
  2 a\left(l+l_{1}+l_{2}\right) & =v_{C}^{2} \Rightarrow v_{C}=\sqrt{2 a\left(l+l_{1}+l_{2}\right)}
  \end{aligned}
  
  $$
- 代入（4）得
- $$
  
  2 \sqrt{2 a\left(l+l_{1}\right)}=\sqrt{2 a l}+\sqrt{2 a\left(l+l_{1}+l_{2}\right)}
  
  $$
- 两边约去 $\sqrt{2 a}$ 得
- $$
  
  2 \sqrt{l+l_{1}}=\sqrt{l}+\sqrt{l+l_{1}+l_{2}}
  
  $$
- 两边平方得
- $$
  
  \begin{gathered}
  4 l+4 l_{1}=l+2 \sqrt{l\left(l+l_{1}+l_{2}\right)}+l+l_{1}+l_{2} \\
  \Leftrightarrow 2 l+3 l_{1}-l_{2}=2 \sqrt{l^{2}+l_{1} l+l_{2} l} \\
  \Leftrightarrow 4 l^{2}+2 \cdot 2 l \cdot\left(3 l_{1}-l_{2}\right)+\left(3 l_{1}-l_{2}\right)^{2}=4 l^{2}+4 l_{1} l+4 l_{2} l \\
  \Leftrightarrow 4 l\left(l_{1}+l_{2}-3 l_{1}+l_{2}\right)=\left(3 l_{1}-l_{2}\right)^{2} \\
  \Leftrightarrow l=\frac{\left(3 l_{1}-l_{2}\right)^{2}}{8\left(l_{2}-l_{1}\right)}
  \end{gathered}
  
  $$
- 法 ：：用时间公式 $t=\sqrt{\frac{2 x}{a}}$ 建模
- ![](<../_assets/a864a884b9a24f9a42dbb07a2872daef3a4650ffc576dd6887f65e4dacc20c04.jpg>)
- 对 $O A$ 段：
- $$
  
  \begin{equation*}
  t_{1}=\sqrt{\frac{2 l}{a}} \tag{5}
  \end{equation*}
  
  $$
- 对 $O B$ 段：
- $$
  
  \begin{equation*}
  t_{1}+t=\sqrt{\frac{2\left(l+l_{1}\right)}{a}} \tag{6}
  \end{equation*}
  
  $$
- 对 $O C$ 段：
- $$
  
  \begin{equation*}
  t_{1}+2 t=\sqrt{\frac{2\left(l+l_{1}+l_{2}\right)}{a}} \tag{7}
  \end{equation*}
  
  $$
- （6）－（5）得
- $$
  
  \begin{equation*}
  t=\sqrt{\frac{2\left(l+l_{1}\right)}{a}}-\sqrt{\frac{2 l}{a}} \tag{8}
  \end{equation*}
  
  $$
- （7）－（6）得
- $$
  
  \begin{equation*}
  t=\sqrt{\frac{2\left(l+l_{1}+l_{2}\right)}{a}}-\sqrt{\frac{2\left(l+l_{1}\right)}{a}} \tag{9}
  \end{equation*}
  
  $$
- 联立（8）（9）得
- $$
  
  \begin{gathered}
  \sqrt{\frac{2\left(l+l_{1}\right)}{a}}-\sqrt{\frac{2 l}{a}}=\sqrt{\frac{2\left(l+l_{1}+l_{2}\right)}{a}}-\sqrt{\frac{2\left(l+l_{1}\right)}{a}} \\
  \Leftrightarrow 2 \sqrt{\frac{2\left(l+l_{1}\right)}{a}}=\sqrt{\frac{2\left(l+l_{1}+l_{2}\right)}{a}}+\sqrt{\frac{2 l}{a}}
  \end{gathered}
  
  $$
- 两边同时约去 $\sqrt{\frac{2}{a}}$ 得
- $$
  
  2 \sqrt{l+l_{1}}=\sqrt{l+l_{1}+l_{2}}+\sqrt{l}
  
  $$
- 这个方程和法一中得到的方程一样。如何解此方程不赘述。
- 法三：用推论 $v_{\frac{t}{2}}=\bar{v}$ 和 $\Delta x=a T^{2}$ 求解。
- ![](<../_assets/8d6f74add8734d705ce084a142707e474f1903d956ac59b05282517409d2c09c.jpg>)
- 对 $O B$ ：
- $$
  
  \begin{equation*}
  2 a\left(l+l_{1}\right)=v_{B}^{2} \tag{10}
  \end{equation*}
  
  $$
- 其中 $v_{B}$ 是 $A C$ 的中间时刻速度，它等于 $A C$ 段的平均速度，所以
- $$
  
  \begin{equation*}
  v_{B}=\frac{l_{1}+l_{2}}{2 t} \tag{11}
  \end{equation*}
  
  $$
- 又 $A B$ 和 $B C$ 是相邻两段等时长的位移，所以
- $$
  
  \begin{equation*}
  l_{2}-l_{1}=a t^{2} \Rightarrow a=\frac{l_{2}-l_{1}}{t^{2}} \tag{12}
  \end{equation*}
  
  $$
- 把（11）（12）代入（10），得
- $$
  
  \begin{gathered}
  2 \frac{l_{2}-l_{1}}{t^{2}}\left(l+l_{1}\right)=\frac{\left(l_{1}+l_{2}\right)^{2}}{4 t^{2}} \\
  \Leftrightarrow l=\frac{\left(l_{1}+l_{2}\right)^{2}}{8\left(l_{2}-l_{1}\right)}-l_{1}=\frac{9 l_{1}^{2}-6 l_{1} l_{2}+l_{2}^{2}}{8\left(l_{2}-l_{1}\right)}=\frac{\left(3 l_{1}-l_{2}\right)^{2}}{8\left(l_{2}-l_{1}\right)}
  \end{gathered}
  
  $$
- 法四：逐段刻画法。
- ![](<../_assets/eb83039bebc2e0dc6dd635ceded7170cb3727ecb936a5dcac3f783468ce08b1e.jpg>) $O A$ 段：
- $$
  
  2 a l=v_{A}^{2}
  
  $$
- $A B$ 段：
- $$
  
  l_{1}=v_{A} t+\frac{1}{2} a t^{2}
  
  $$
- $A C$ 段：
- $$
  
  l_{1}+l_{2}=v_{A}(2 t)+\frac{1}{2} a(2 t)^{2}
  
  $$
- 化简得方程组，得
- $$
  
  \begin{gather*}
  2 a l=v_{A}^{2}  \tag{13}\\
  l_{1}=v_{A} t+\frac{1}{2} a t^{2}  \tag{14}\\
  l_{1}+l_{2}=2 v_{A} t+2 a t^{2} \tag{15}
  \end{gather*}
  
  $$
- 这个方程组有 $v_{A} 、 t 、 a 、 l$ 四个未知数，但是只有三个方程。如果直接消元，是缺少方程的。
- 遇到这种情况，要考虑把某些未知量作为一个整体，这种变形带有一定的技巧性。不过，我们仍然可以找到一些规律，让这种变形不那么盲目和随机。
- 我们关心的物理量是 $l, l$ 在方程（13）中。
- $$
  
  2 a l=v_{A}^{2} \Rightarrow l=\frac{v_{A}^{2}}{2 a}
  
  $$
- 可见，只要能找到 $v_{A}$ 和 $a$ 的关系，就有可能求出 $l$ ，而不必执着于把 $v_{A}$ 和 $a$ 都求出来。 $v_{A}$ 和 $a$ 都出现在了方程（14）（15）中
- $$
  
  \left\{\begin{array}{l}
  l_{1}=v_{A} t+\frac{1}{2} a t^{2} \\
  l_{1}+l_{2}=2 v_{A} t+2 a t^{2}
  \end{array}\right.
  
  $$
- 把这个方程组理解为未知量是 $\left(v_{A} t\right)$ 和 $\left(a t^{2}\right)$ 的二元一次方程组，即可解得
- $$
  
  \left\{\begin{array} { l } 
  { v _ { A } t = \frac { 1 } { 2 } ( 3 l _ { 1 } - l _ { 2 } ) } \\
  { a t ^ { 2 } = l _ { 2 } - l _ { 1 } }
  \end{array} \Rightarrow \left\{\begin{array}{l}
  v_{A}^{2} t^{2}=\frac{1}{4}\left(3 l_{1}-l_{2}\right)^{2} \\
  a t^{2}=l_{2}-l_{1}
  \end{array}\right.\right.
  
  $$
- 两式作比得
- $$
  
  \begin{gathered}
  \frac{v_{A}^{2}}{a}=\frac{\left(3 l_{1}-l_{2}\right)^{2}}{4\left(l_{2}-l_{1}\right)} \\
  \therefore l=\frac{v_{A}^{2}}{2 a}=\frac{\left(3 l_{1}-l_{2}\right)^{2}}{8\left(l_{2}-l_{1}\right)}
  \end{gathered}
  
  $$
