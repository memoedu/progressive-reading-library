# 变压器的等效分析法

- [原文](https://bojian.cc/Part2%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89%E7%BD%91%E9%A1%B5%E7%89%88/02%E5%89%A5%E8%8C%A7%E9%AB%98%E4%B8%AD%E7%89%A9%E7%90%86%E8%AE%B2%E4%B9%89/%E5%8F%98%E5%8E%8B%E5%99%A8%E7%9A%84%E7%AD%89%E6%95%88%E5%88%86%E6%9E%90%E6%B3%95)
- 例 原线圈电阻记作 $R_{1}$ ，副线圈电阻（也称为负载）记作 $R_{2}$ 。原线圈输入电压为 $U_{0}$ ，原副线圈匝数比 $n_{1}: n_{2}=k$ 。求原线圈电流 $I_{1}$ 和副线圈电流 $I_{2}$ 。 ![](<../_assets/7834c30c54990a0d2847cff0f885e6e7dbe1ba885942613514d9a6fcacbee796.jpg>)
- 法一：对原副线圈分别列闭合电路欧姆定律。 原线圈：
- $$
  
  \begin{equation*}
  U_{0}=I_{1} R_{1}+U_{1} \Rightarrow I_{1}=\frac{U_{0}-U_{1}}{R_{1}} \tag{1}
  \end{equation*}
  
  $$
- 副线圈：
- $$
  
  \begin{equation*}
  U_{2}=I_{2} R_{2} \Rightarrow I_{2}=\frac{U_{2}}{R_{2}} \tag{2}
  \end{equation*}
  
  $$
- 电流比
- $$
  
  \begin{equation*}
  \frac{I_{1}}{I_{2}}=\frac{n_{2}}{n_{1}}=\frac{1}{k} \tag{3}
  \end{equation*}
  
  $$
- （1）（2）代入（3）得
- $$
  
  \begin{equation*}
  \frac{U_{0}-U_{1}}{R_{1}}=\frac{U_{2}}{k R_{2}} \tag{4}
  \end{equation*}
  
  $$
- 电压比
- $$
  
  \begin{equation*}
  \frac{U_{1}}{U_{2}}=\frac{n_{1}}{n_{2}}=k \tag{5}
  \end{equation*}
  
  $$
- （5）代入（4）得
- $$
  
  \left\{\begin{array}{l}
  U_{1}=\frac{k^{2} U_{0} R_{2}}{R_{1}+k^{2} R_{2}} \\
  U_{2}=\frac{k U_{0} R_{2}}{R_{1}+k^{2} R_{2}} \\
  I_{1}=\frac{U_{0}}{R_{1}+k^{2} R_{2}} \\
  I_{2}=\frac{k U_{0}}{R_{1}+k^{2} R_{2}}
  \end{array}\right.
  
  $$
- 法二：把原线圈电阻之后的电路等效为一个电阻。可以证明，等效电阻阻值为 $R^{\prime}=k^{2} R_{2}$
- 证明：红色部分为等效电阻。其两端电压为 $U^{\prime}=U_{1}$ ，电流为 $I^{\prime}=I_{1}$ 。因此，等效电阻值
- $$
  
  \begin{equation*}
  R^{\prime}=\frac{U^{\prime}}{I^{\prime}}=\frac{U_{1}}{I_{1}} \tag{1}
  \end{equation*}
  
  $$
- ![](<../_assets/16ba610f5fc94643f71ec46317f8a899342490d8022845aa58a974e31ac3a9ca.jpg>)
- 另一方面，副线圈电阻
- $$
  
  \begin{equation*}
  R_{2}=\frac{U_{2}}{I_{2}} \tag{2}
  \end{equation*}
  
  $$
- $\frac{(1)}{(2)}$ 得
- $$
  
  \frac{R^{\prime}}{R_{2}}=\frac{U_{1}}{I_{1}} \cdot \frac{I_{2}}{U_{2}}=k^{2} \Rightarrow R^{\prime}=k^{2} R_{2}
  
  $$
- 于是可以比较快捷地计算 $I_{1}$ ：
- $$
  
  I_{1}=\frac{U_{0}}{R_{1}+R^{\prime}}=\frac{U_{0}}{R_{1}+k^{2} R_{2}}
  
  $$
- 法三：把副线圈电阻之前的电路等效为一个电源。可以证明，等效电源的参数为 $\left\{\begin{array}{l}E^{\prime}=\dfrac{U_{0}}{k} \\ r^{\prime}=\dfrac{R_{1}}{k^{2}}\end{array}\right.$
- 证明：红色部分为等效电源。0 ![](<../_assets/7fc03ad390e2cb5e479977988b87a46e22519cb77f4a5c6380b208b7bb9288ee.jpg>)
- 等效电源对外，只给 $R_{2}$ 供电：
- $$
  
  \begin{equation*}
  E^{\prime}=U_{2}+I_{2} r^{\prime} \tag{1}
  \end{equation*}
  
  $$
- 等效电源内部：
- $$
  
  \begin{equation*}
  U_{0}=U_{1}+I_{1} R_{1} \tag{2}
  \end{equation*}
  
  $$
- 只要能把（2）式改为电动势 $=U_{2}+I_{2}$ ．内阻的形式，就能通过对比系数得到等效电源的参数。引入电流比和电压比，不难得到
- $$
  
  U_{0}=k U_{2}+\frac{1}{k} I_{2} R_{1} \Leftrightarrow \frac{U_{0}}{k}=U_{2}+I_{2} \frac{R_{1}}{k^{2}}
  
  $$
- 因此，等效电动势 $E^{\prime}=\dfrac{U_{0}}{k}$ ，等效内阻 $r^{\prime}=\dfrac{R_{1}}{k^{2}}$ 。 于是可以比较快捷地计算 $I_{2}$ ：
- $$
  
  I_{2}=\frac{E^{\prime}}{r^{\prime}+R_{2}}=\frac{\frac{U_{0}}{k}}{\frac{R_{1}}{k^{2}}+R_{2}}=\frac{k U_{0}}{R_{1}+k^{2} R_{2}}
  
  $$
