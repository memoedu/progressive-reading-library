# 复分析的本质 - 2 何谓复数？｜What are complex numbers?｜Essence of complex analysis #2

## 阅读前置卡

- 价值判断：高。从三次方程求解动机连接复数的几何表示，并解释辐角约定和坐标转换中的象限问题；完整语境还串联 Euler's formula 的证明与复数运算，适合建立概念联系。
- 信息密度判断：高。正文集中包含定义、几何解释、转换方法与取值范围限制，重复较少；口述中的图示指代和过渡语略微降低独立阅读的信息密度。
- 是否继续阅读：4 精细阅读。辐角的范围、负实轴上的骤降及 arctangent 的象限修正需要逐步辨析；完整语境中的多种证明也值得对照精读。

## 核心洞察

一、无解并非研究复数的充分动机：从 quadratic equation 没有 solution 出发而 invent 一个叫作 i 的 solution，并不能解释为什么必须研究 complex numbers：没有 roots 本身并不是问题。真正的问题出现在系统求解已有实根的 cube equation 时：4 是合法的 root，64-60-4 确实是 0，但将 p and q 代入 Cardano's formula 后会涉及 negative numbers 的 square root，还需要对这些对象 take cube roots。因为方程确实有 root 4，这次不能直接忽略这些对象；这才是促使人们 study complex numbers 的原因。
[正文跳转](#pr-142952546eab)

二、两个实数确定复平面中的点：i 表示 negative 1 的 square root，称为 imaginary unit。Cartesian 方式用两个普通的 real numbers a、b 指定 complex number：a 是 real part，b 是 imaginary part，两者本身都是 real。坐标为 a、b 的 point 对应 a plus b i，这一 correspondence 使所有 complex numbers 都能在 complex plane 上表示。通常用 z 表示 complex number，因此也称 z-plane；horizontal axis 是 real axis，vertical axis 是 imaginary axis。
[正文跳转](#pr-3506d3688b34)

三、模与辐角共同指定位置：polar coordinates 中，R 指定从 origin 到 point 的 distance，称为 modulus，用 z 的 absolute value 表示。只知道 modulus 不够，因为同一个 circle 上的 point 具有相同的 modulus；还需要指定与 horizontal 方向之间的 angle theta，这个角称为 argument。
[正文跳转](#pr-e504ab716a61)

四、辐角约定带来负实轴骤降：同一个下方的 point 可以沿 clockwise 取 negative angle，也可以沿 counterclockwise 绕行取 positive angle，还可以再 add 2 pi radian；只要 convention 明确并始终遵循，就没有问题。这里采用的 convention 是 upper half plane 取 positive argument，lower half plane 取 negative argument，negative real axis 取 positive pi。positive real axis 上的 argument 是 0，沿 upper half plane 增至 positive pi，而进入 lower half plane 时降至 negative pi，因此 negative real axis 上出现幅度很大的 drop-off。
[正文跳转](#pr-db3be0e0a02c)

五、坐标转换必须辨别象限：从 r、theta 得到 a、b，可利用 right angle triangle：a 是 r cosine theta，b 是 r sine theta。反过来可用 Pythagorean theorem 求 r，并得到 tangent theta 为 b over a，但不能不考虑 range 就直接用 arctan b over a 求 argument：arctangent function 只覆盖 negative pi over 2 到 positive pi over 2，在 right half plane 可以直接使用。同一直线上 opposite side 的 points 有相同的 b over a，arguments 却相差 pi；下方的情形应使用 arctangent minus pi，得到 negative argument，second quadrant 则应使用 arctangent plus pi，避免结果落在 fourth quadrant。再加上 negative real axis 上的巨大 drop-off，argument function 并不是很好用的 function，但仍需要处理。
[正文跳转](#pr-1676d0109262)

六、复数也可视为向量：除了将 complex number 看作 point，也可以将它看作从 origin 出发的 vector。
[正文跳转](#pr-f1c614b5cc00)

七、级数证明严格但启发性不足：Euler's formula 如何推导，取决于如何定义 exponential function。最常见的定义使用 power series：将每隔一个 term 分组，根据 i squared equals negative one 改写，识别出 cosine theta 和 sine theta，得到 e to the i theta equals cosine theta plus i sine theta。这个 proof 不太有启发性，因为仍需解释这些 series 为什么对应 sines 和 cosines。直接用这些 series 定义 sines 和 cosines，在严格性上没有问题，但它们与 geometric characterisations 的联系仍需解释；这种解释并非不可能，只是留待另一次讲解。
[正文跳转](#pr-570151f933f4)

八、乘以 i 就是逆时针转直角：乘以 i 时，a 变为 a i，b i 因为 i squared equals negative 1 而变为 negative b，因此 point a b 被映射到 point negative b a。multiplication by i 的几何意义，就是绕 origin 逆时针旋转一个直角。
[正文跳转](#pr-976682421701)

九、微分关系与起点确定轨迹：第二种定义使用 derivative 是 i times itself 这一性质。将 e to the i theta 看作 complex plane 中的位置，随 theta 变化形成的 trajectory 受这个微分关系控制：左边是粒子的 velocity，右边是 position vector 绕 origin 逆时针旋转一个直角。这个关系加上 theta 为 0 时 exponential 为 1，可以确定轨迹。粒子从 1 出发，velocity 垂直于 position vector，初速度向上；位置改变时速度方向随之改变，最终形成的 trajectory 恰好是 unit circle。
[正文跳转](#pr-7938d538ec3b)

十、单位速率把时间联系到角度：整个 trajectory 中，position vector 的长度是 1；velocity 只是将它旋转而没有伸缩，因此 speed 始终为 1。经过 time theta 后，行进距离恰好是 theta；根据 radian 衡量角度的定义，这个点的 argument 恰好是 theta。由于这个点就是 e to the i theta，得到 e to the i theta equals cosine theta plus i sine theta。
[正文跳转](#pr-b6ef07792ff8)

十一、Euler's identity：在 Euler's formula 中取 theta 为 pi：cosine pi equals negative 1，sine pi equals 0，因此 e to the i pi equals negative 1。这个结果通常称为 Euler's identity。
[正文跳转](#pr-3fd0887f85d6)

十二、加减法对应向量运算：两个 complex numbers 相加或相减，就是分别对 real and imaginary parts 进行相加或相减。在 complex plane 中，加法等同于向量加法，可通过平移其中一个向量或使用 parallelogram rule 求和。difference 表示 z1 相对于 z2 的 relative position；将这一向量平移到以 origin 为起点，其终点就表示 z1 minus z2。根据图中 triangle 的 normal triangle inequality，modulus of the sum 小于 sum of the moduli。
[正文跳转](#pr-eca7f42f7973)

十三、乘法的两种表示与范围限制：在 Cartesian form 中，先将 i 当作另一个 variable 按通常方式展开，再使用 i squared equals negative 1，最后分离 real and imaginary parts。根据 Euler's formula，polar form 中括号内的部分恰好是 e to the i theta，因此乘法可简化为 modulus 相乘、arguments 相加。但即使两个 theta 都在规定范围内，它们的和也未必在范围内；指数中的角不一定直接就是实际 argument，两者可能相差 multiples of 2 pi。
[正文跳转](#pr-2edcca64f717)

十四、乘法的旋转与伸缩构造：先确定 1 的位置，构造以 origin、1、z1 为顶点的 triangle；旋转，使相应边与 z2 对齐，再拉伸，使该边完全匹配表示 z2 的 vector，另一个顶点就表示 product。思考这一几何解释与前述乘法 equation 的联系。
[正文跳转](#pr-2edcca64f717)

十五、共轭的反射与乘积：任意 complex number 的 complex conjugate 通过将 imaginary part 变号得到，本系列用上方的 bar 表示。几何上，conjugate 是关于 real axis 的 reflection：modulus 不变，argument 变号，因此 z-bar 可以写成 r e to the negative i theta。计算 z 与其 conjugate 的 product，Cartesian form 下得到 a squared plus b squared，根据 Pythagorean theorem 即 modulus squared；polar form 下两个 exponentials 相互抵消，也得到 modulus squared。
[正文跳转](#pr-402828c5a69a)

十六、除法的共轭法与极坐标法：Cartesian form 的除法较繁琐，但有时仍需掌握：用原 denominator 的 conjugate 同时乘 numerator 和 denominator，新 denominator 成为 real，等于原 denominator 的 modulus squared；新 numerator 是两个 complex numbers 的 product，可用已有乘法处理。polar form 则是 moduli 相除、arguments 相减；实际 argument 未必直接等于这个差，可能与它相差 multiples of 2 pi。
[正文跳转](#pr-e1d5e21f8be3)

十七、除法的旋转与伸缩构造：构造以 z1、z2、origin 为顶点的 triangle，旋转至原先对应 z2 的边与 positive real axis 对齐，再拉伸或压缩，使 real axis 上的顶点移到 1；另一个顶点就表示 quotient。思考这一构造与前述除法 formula 的联系，并练习考察这些 products 或 quotients 如何与 calculation of pi 有关；更多细节见所提到的视频。
[正文跳转](#pr-e1d5e21f8be3)

十八、复指数与多值对数：给定 Cartesian form 的 z，代入指数函数、分离 real and imaginary parts，并使用 Euler's formula，可以看出结果的 modulus 是 e to the x，而 y 与 argument 可以相差 multiples of 2 pi。反过来求 logarithm，实部是模的通常 real natural logarithm，虚部可以是 argument 加上任意整数倍的 2 pi，因此同一个复数的 logarithm 可以取许多不同值。
[正文跳转](#pr-1ed34eb06921)

十九、选定对数值后计算复数幂：通常只需要一个 logarithm 值，于是选择 imaginary part 位于 negative pi 到 pi 范围内的那个，使它等于 argument；本材料在负实轴上取 positive pi。因此 logarithm of negative 1 的所选值是 i pi。复数的复数次幂与 real case 完全 analogous，同时使用 logarithm 和 exponentiation；使用上述选定的 logarithm，i to the i 得到 e to the negative pi over 2，这是一个 real number，也是 transcendental。
[正文跳转](#pr-1ed34eb06921)

二十、共轭提取实部与虚部：若 z equals a plus bi，其 conjugate 是 a minus bi；只知道 z 和 z bar，也可以通过求解这组方程得到 real and imaginary parts。从几何上看，real part 是两者的 average position；图中两者之差是竖直向上的 purely imaginary 向量，其长度是 z 的 imaginary part 的两倍，因此提取 imaginary part 时除了取一半，还必须 divide by i。
[正文跳转](#pr-d27481c17828)

二十一、用指数定义复数三角函数：在 Euler's formula 中，cosine theta 和 sine theta 分别是 real part 与 imaginary part，conjugate 是 e to the negative i theta，因此可以用 exponentials 表示 cosine 和 sine。按此前建立公式的方式，它们仅在 theta 为 real 时成立；既然已经能够计算 e 的任意 complex power，就可以用这些指数表达式定义 complex numbers 的 cosine 和 sine，使其适用于 theta 不是 real 的情况。
[正文跳转](#pr-d27481c17828)

二十二、共轭是实轴反射：conjugation 只是关于 real axis 的 reflecting；这些 properties 基本上说明，本章介绍的 operations 在 reflected world 中以相同方式运作。验证这些性质时，不仅要进行代数验证，也要尽可能进行几何验证。
[正文跳转](#pr-c07ae355249d)

二十三、从乘法得到整数次幂：多个 complex numbers 相乘时，将 moduli 相乘、arguments 相加；若所有 moduli 都为 1，就只剩 arguments 相加。进一步令各 argument 都为 theta，再用 Euler's formula 将指数形式改写为 Cartesian form，便得到 de Moivre's theorem，其中 n 必须是 integer。对一般复数取 nth power，额外的 modulus 只使结果的 modulus 变为 r to the n。严格来说，前面的单位模形式是 de Moivre's theorem，一般形式只差一步，此后也称为该定理。
[正文跳转](#pr-5d95e2249e30)

二十四、单位根来自角的多种表示：求 nth roots of 1 时，比较 polar form 得到 r to the n 是 1；r 是 positive real modulus，只要 n 不是 0，就只有 r equals 1。若只把 1 的角写成 0，就只得到根 1；但它的角还可以写成 2k pi，其中 k 是 integer，因此 theta 是 2k pi over n。取 k equals 0 到 n-1，恰好得到 n 个不同的解，称为 nth roots of unity。它们在 unit circle 上沿圆周均匀分布；n equals 1 时只有根 1。1 上方的第一个通常记为带 subscript n 的 zeta，其余所有 roots 都是它的 powers。
[正文跳转](#pr-d94bfbdb289f)

25、用单位根生成其余根：求其他对象的 nth roots，不必对每个根重复完整过程。例如求 2 plus 11i 的 cube roots，只需先找到其中一个，其余通过 multiplying powers of zeta 3 得到。将这些根 cubed 时虽然会多出一个 factor，但按定义 zeta 3 cubed 是 1，因此它们的 cube 都到同一个位置。
[正文跳转](#pr-7216468f8ed2)

26、按辐角选择主立方根：虽然有 3 个 cube roots，有时仍需要选择一个偏好的或 standard 的根。将原 complex number 的 argument 按 negative pi 到 pi 的范围取值，再选择 argument 恰好是原值 a third 的那个，这称为 principal cube root。本例选择 2 plus i，因为它的 argument 恰好是原值的 a third。
[正文跳转](#pr-02817a02101c)

27、反向证明须避免循环论证：此前从 Euler's formula 推导了 De Moivre's theorem，若直接用这一结果反过来证明 Euler's formula，就会形成循环论证。但可以只用 compound angle formulas 和 induction 证明 De Moivre's theorem，完全不依赖 Euler's formula；以这一独立证明为基础反推，便不构成循环论证。
[正文跳转](#pr-2cbb4ccf8538)

28、旋转与伸缩呈现极限的几何图景：从 exponentials 的 limit definition 出发，先定位 1 和 1 plus i theta over n。暂取 n 为 2，以 0、1、1 plus i theta over 2 为顶点构造三角形，通过旋转和伸缩得到平方；继续增大 n，这些三角形逐渐共同形成扇形。所考察的点并不恰好在 unit circle 上，但随 n 增大越来越接近；图中距离为 theta over n，按 radians 的定义，对应角也趋近 theta over n，因此可近似表示为 cos theta over n plus i sine theta over n，并在极限中相等。
[正文跳转](#pr-2cbb4ccf8538)

29、由极限定义得到欧拉公式：e to the i theta 是 1 plus i theta over n 的 nth power 所对应的极限。按前述几何近似改写后，根据 de Moivre's theorem，角被乘以 n，最终极限为 cos theta plus i sine theta，即 Euler's formula。
[正文跳转](#pr-2cbb4ccf8538)

---

## 正文

# complex numbers 的表示、运算与 Euler's formula

- study complex numbers 的 motivation <a id="pr-142952546eab"></a>
  - 最老套的解释从一个 quadratic equation 出发。
    - squares 总是 non-negative，对它 add one 后肯定是 positive。
    - 因此这个 equation 没有 solution，于是 invent 一个叫作 i 的 solution。
  - 这个解释的问题在于：没有 solution，并不意味着必须 invent 一个。
    - 没有 roots 本身并不是问题。
    - 这种解释反倒让人觉得 mathematicians 在主动处理一个本可以忽略的问题。
  - 真正的问题出现在尝试用 general 的方法 solve this cube equation 时。
    - 通过 inspection，4 是一个完全 legitimate 的 root。
      - 它的 cube 是 64。
      - multiplying by 15 得到 60。
      - 64-60-4 确实是 0。
    - 我们可能希望用比 inspection 更 systematic 的方式 work out。
      - 可以使用 Cardano's formula，只需 substitute p and q。
      - 得到的结果涉及 negative numbers 的 square root。
      - 不仅要接受这些对象，还需要知道如何对它们 take cube roots。
    - 这次不能直接忽略这些对象，因为这里确实存在一个 root：4。
    - 这才是促使人们 study complex numbers 的原因。

- representing complex numbers

  - Cartesian 方式 <a id="pr-3506d3688b34"></a>
    - i denotes negative 1 的 square root，称为 imaginary unit。
    - a 和 b 都是普通的 real numbers。
      - a 是 real part，不带 i。
      - b 是 imaginary part，multiplying imaginary unit。
      - real and imaginary parts 两者都是 real。
    - 需要两个 real numbers，即 a 和 b，来 specify 一个 complex number。
    - 因此可以将它放在 coordinate plane 上。
      - 具有 coordinates a、b 的 point，corresponds to complex number a plus b i。
      - 利用这种 correspondence，可以在一个 plane 上 represent 所有 complex numbers；这个 plane 称为 complex plane。
    - 通常用 z 来 denote 一个 complex number，因此这个 complex plane 也称为 z-plane。
    - 两条轴
      - horizontal axis 是 real axis，通常 labelled 为 re-z。
      - vertical axis 是 imaginary axis，通常 labelled 为 im-z。

  - polar coordinates <a id="pr-e504ab716a61"></a>
    - R specifies 从 origin 到该 point 的 distance。
      - 这个 distance 称为 modulus。
      - 用 z 的 absolute value 来 denoted。
    - 只知道 modulus 不够。
      - 同一个 circle 上的 point 具有相同的 modulus。
      - 还需要 specify 与 horizontal 方向之间的 angle theta。
      - 这个角称为 argument，用 arg 对应的 z 来 denote。

  - argument 的 convention <a id="pr-db3be0e0a02c"></a>
    - 对于下方的 point，可以有两种取法。
      - 沿 clockwise，记为 negative angle。
      - 沿 counterclockwise 绕行，记为 positive angle。
    - 取法取决于 convention。
      - technically，也可以再 add 2 pi radian。
      - 只要 convention 明确并始终遵循，就没有问题。
    - 这里采用通常的 convention，让 argument 处于 range negative pi pi。
      - upper half plane 中取 positive argument。
      - lower half plane 中取 negative argument。
      - edge case 是 negative real axis，此时取 positive pi。
    - 将 argument 相对于 complex plane 进行 plot。
      - positive real axis 上的 argument 是 0。
      - 沿 upper half plane 移动时，argument increases up to positive pi。
      - 进入 lower half plane 时，argument decreases to negative pi。
      - negative real axis 上出现幅度很大的 drop-off，有时很烦人；下一个视频会进一步讨论。

  - 两种 representation 之间的 interconversion <a id="pr-1676d0109262"></a>
    - 从 r、theta 得到 a、b。
      - 利用 trigonometry 中简单的 right angle triangle，可以看出：
        - a 是 r cosine theta。
        - b 是 r sine theta。
      - 因此，除了将 z 写成 a plus b i，也可以使用 modulus 和 argument；这一部分稍后还能进一步 simplified。
    - 从 a、b 得到 r、theta。
      - 利用 Pythagorean theorem 可以求出 r。
      - 根据 triangle，可以将 represent tangent theta 表示为 b over a。
      - 这似乎表明 theta 等于 arctan b over a，但需要考虑 range。
        - argument 的 range 是 negative pi pi。
        - arctangent function 只 ranges from negative pi over 2 到 positive pi over 2。
      - 在 right half plane，theta 的 range 与 arctangent function 的范围 matches exactly，因此可以直接使用。
      - 同一条 line 上的 ratio b over a 是 the same；opposite side 的 points 也有相同的比值。
        - 两侧的 arguments differ by pi。
        - 对于下方的情形，应使用 arctangent minus pi；对应口述是“不会有 positive argument，而会有一个 negative one”。
        - 对于 second quadrant，ratio b over a 仍然 unchanged，但直接使用的 formula 落在 fourth quadrant。
        - 此时 argument 应为 positive 而不是 negative，因此应使用 arctangent plus pi。
      - 加上 negative real axis 上的巨大 drop-off，argument function 并不是很好用的 function，但仍需要处理。

  - 除了将 complex number 看作 point，也可以将它看作从 origin 出发的 vector。 <a id="pr-f1c614b5cc00"></a>

- Euler's formula

  - 如何 derive，取决于如何 define exponential function。
    - 这个视频安排三个 proofs，基于三个 definitions。

  - 基于 power series 的 proof <a id="pr-570151f933f4"></a>
    - 最常见的 definition 是使用 power series 来 define exponentials。
    - 将每隔一个 term group 在一起。
    - 根据 i squared equals negative one，对每个 bracket 进行 rewrite。
    - 识别两个 series。
      - 第一个是 cosine theta。
      - 第二个是 sine theta。
      - 于是得到 e to the i theta equals cosine theta plus i sine theta。
    - 这个 proof 不太有启发性：为什么这些 series correspond to sines 和 cosines？
      - 通常直接使用这些 series 来 define sines 和 cosines。
      - rigorously speaking，这没有问题。
      - 仍需解释这些 series 如何 relate 到 sines 和 cosines 的 geometric characterisations。
      - 这并非不可能，但留到另一个 time 再讲。

  - 基于 differentiation 的 visual proof

    - exponential 的 second definition 使用与 differentiation 有关的 property：derivative 是 i times itself。

    - 先理解如何 multiply a complex number by i。 <a id="pr-976682421701"></a>
      - a 被 multiplied by i，得到 a i。
      - b i 被 multiplied by i，得到 negative b，因为 i squared equals negative 1。
      - 因此，point a b 被 mapped 到 point negative b a。
      - multiplication by i 的 geometric 意义，是绕 origin 进行一个 right angle 的 counterclockwise rotation。

    - 将 e to the i theta 看作 complex plane 中的 position。 <a id="pr-7938d538ec3b"></a>
      - 随着 theta changes，变化的 position 形成 trajectory。
      - 这个 trajectory 不是 random，而受 derivative 对应的 equation 控制。
        - left-hand side denotes 沿该 trajectory 运动的 particle 的 velocity。
        - right side 是 position vector 绕 origin 逆时针转一个 right angle。
      - 这个 relation，加上 theta 为 0 时 exponential 为 1，使我们能够 determine the trajectory。

    - trajectory 的形成
      - theta 为 0 时，particle 从 1 处 starts。
      - velocity perpendicular to position vector，因此 initial velocity points upwards。
      - 经过很小一段 time 后，position vector 不再 perfectly horizontal，velocity vector 也不再 points directly upwards。
      - 随着 time 推移，形成的 trajectory 恰好是 unit circle。

    - theta 与 argument <a id="pr-b6ef07792ff8"></a>
      - 整个 trajectory 中，position vector 的 length 是 1。
      - velocity 只是 rotating the position vector，没有 stretching，因此 speed 始终是 1。
      - 经过 time theta 后，distance travelled 恰好是 theta。
      - 根据以 radian 衡量 angles 的 by definition，这个 point 的 argument 恰好是 theta。
      - 因为这个 point 是 e to the i theta，最终得到 e to the i theta equals cosine theta plus i sine theta。

    - 这个 proof 出现在上一个视频提到的 visual complex analysis 中，也被 3Blue1Brown 在一个视频中改编过。

  - 基于 limit definition 的 third proof
    - 我打算留到对 complex numbers 建立更好的 intuition 后再讲。

  - Euler's identity <a id="pr-3fd0887f85d6"></a>
    - theta 为 pi 时：
      - cosine pi equals negative 1。
      - sine pi equals 0。
      - 因此 e to the i pi equals negative 1。
    - 这个结果通常称为 Euler's identity。

- manipulate these complex numbers

  - addition 和 subtraction <a id="pr-eca7f42f7973"></a>
    - Adding two complex numbers，就是对 real and imaginary parts 进行 adding。
    - subtracting two complex numbers，就是对 real and imaginary parts 进行 subtracting。
    - complex plane 中的 adding two complex numbers，等同于 adding two vectors。
      - 可以 shift one of the vectors 来得到 sum。
      - 也可以 apply the parallelogram rule。
    - difference 表示 z1 相对于 z2 的 relative position。
      - 将这个 vector translate，使其从 origin emanating。
      - 它的 tip 就是 z1 minus z2。
    - 根据图中 triangle 的 normal triangle inequality，modulus of the sum 是 smaller than sum of the moduli。

  - multiplication <a id="pr-2edcca64f717"></a>
    - Cartesian form 中的做法
      - 按通常方式 expand，将 i 当作另一个 variable。
      - 使用 i squared equals negative 1。
      - separate real and imaginary parts。
    - polar form 中的做法
      - 第一章的 polar way of representing complex numbers 中，bracket 内的部分，根据第二章介绍的 Euler's formula，恰好是 e to the i theta。
      - 以这种 form 表示两个 complex numbers，可以简化 multiplication。
        - non-exponential parts multiply。
        - multiplying exponentials 转化为 exponent 中的 addition。
        - 即 multiply the modulus，并 add the arguments。
      - argument 的范围限制仍然适用。
        - 即使两个 theta 都处于规定的 range，它们的 sum 也不一定在这个 range 内。
        - 因此 exponent 不一定直接是 argument。
        - 实际 argument 可能与它 differ，差为 multiples of 2 pi。
    - complex plane 中的 interpretation
      - 先 identify 1 的位置。
      - construct a triangle，以 origin、1、z1 为 vertices。
      - rotate the triangle，使相应的 side 与 z2 对齐。
      - stretch，使该 side 完全匹配表示 z2 的 vector。
      - 另一 tip 表示 product。
      - 思考这个 interpretation 如何 related 于之前的 equation。

  - conjugation <a id="pr-402828c5a69a"></a>
    - 任意 complex number 的 complex conjugate，通过 negating its imaginary part 得到。
    - 这个视频 series 使用上方的 bar 来 denote complex conjugation。
    - geometric intuition
      - For any complex number z，它的 conjugate 是关于 real axis 的 reflection。
      - reflection 不改变 modulus，但使 argument 变号。
      - 因此 z-bar 可以写成 r e to the negative i theta。
    - z 与其 conjugate 的 product
      - algebraic 方法
        - 将 z 写成 Cartesian form。
        - 对 product 进行 rewritten。
        - 通过 basic algebraic manipulations，得到 equal to a squared plus b squared。
        - 根据 Pythagorean theorem，这就是 modulus squared。
      - polar form 方法
        - conjugate 的 argument negated。
        - 两个 exponentials 相互抵消。
        - 再次得到 modulus squared。

  - division of complex numbers <a id="pr-e1d5e21f8be3"></a>
    - Cartesian form 中的做法较繁琐，但有时仍需要掌握。
      - 用原 denominator 的 conjugate，同时 multiply numerator 和 denominator。
      - 新的 denominator 是 real，即原 denominator 的 modulus squared。
      - numerator 是两个 complex numbers 的 product，可以用已经介绍的方法处理。
    - polar form 中的做法
      - divide the moduli。
      - subtract the arguments。
      - 实际 argument 不一定直接等于这个 difference，可能 different up to multiples of 2 pi。
    - complex plane 中的做法
      - construct a triangle，以 z1、z2、origin 为 vertices。
      - rotate，使原先 corresponding to z2 的 side aligned with positive real axis。
      - stretch 或 squish，使 real axis 上的 vertex goes to 1。
      - 另一 tip 表示 quotient。
      - 思考这个做法如何 related to 于之前的 formula。
    - exercise：考虑这些 products 或 quotients，看看它们如何与 calculation of pi 有关；更多细节在所提到的视频中。

  - exponentiation、logarithm 与 complex exponents <a id="pr-1ed34eb06921"></a>
    - 一个 complex number to the power of 另一个 complex number，需要同时了解 exponentiation 和 logarithm。
    - exponentiation
      - Given z 的 Cartesian form，求 e to the z 的 value。
        - 按通常方式 substitute。
        - separate real and imaginary parts。
        - 还可以使用 Euler's formula 来 rewrite e to the i y。
      - 对照 polar form：
        - modulus 是 e to the x。
        - y 是 argument，但允许相差 multiples of 2 pi。
    - define logarithms
      - 若 e to the z 已用 polar form 表示，如何求 z？
        - x 是 r 的通常 real natural logarithm。
        - y 可以是 argument plus 任意 multiple 的 2 pi。
      - 因此 w 的 logarithm，即 z 或 x plus i y，可以取许多 different values。
      - 通常只想要一个 answers。
        - choose imaginary part 处于 negative pi 到 pi 的 range 内的那个。
        - 此时 y 就是 argument of w。
      - example：logarithm of negative 1。
        - 对其 absolute value 1 取 natural logarithm。
        - plus i times argument，而这里 argument 是 pi。
        - 结果是 i pi。
    - complex exponents
      - 与 real case 完全 analogous，同时使用 logarithm 和 exponentiation。
      - 例如 calculate i to the i。
        - 在 definition 中，将 z 和 w 都代为 i。
        - 使用刚才解释的 complex numbers 的 logarithm，求 logarithm of i。
        - 稍作 manipulation，得到 e to the negative pi over 2。
        - 这是一个 real number，也是 transcendental。

  - 通过 conjugation 提取 real and imaginary parts <a id="pr-d27481c17828"></a>
    - 若 z equals a plus bi，其 conjugate 是 a minus bi。
    - 假设只知道 z 和 z bar，如何 find a 和 b？
      - 这是一个相对 simple 的 system of equations，可以 solve 并 verify 相应 formulas。
    - geometric 理解
      - real part 是 z 与 z bar 的 average position。
      - 两者的 difference，其 length 是 z 的 imaginary part 的 twice。
      - 这里 vector points vertically upwards，difference 是 purely imaginary，因此还必须 divide by i。
    - 回到 Euler's formula
      - cosine theta 是 real part，sine theta 是 imaginary part。
      - conjugate 是 e to the negative i theta。
      - 因此可以用 exponentials 来 write cosine 和 sine theta。
      - 根据此前建立这些 formulas 的方式，它们仅在 theta 为 real 时成立。
      - 现在已经知道如何 take e to any complex power，因此可以用这些 formulas 对 complex numbers define cosine 和 sine，使其适用于 theta 不是 real 的情况。

  - properties of conjugation <a id="pr-c07ae355249d"></a>
    - 这些 properties 基本上说明：本章介绍的 operations 在 reflected world 中运作方式相同。
    - 原因是 conjugation 只是关于 real axis 的 reflecting。
    - 验证这些 properties of conjugation，不仅要 algebraically，也要尽可能 geometrically。
    - 本章的主要内容是上述四类 operations。

- de Moivre's theorem 与 nth roots

  - 从 multiplication 推到 Muave's theorem <a id="pr-5d95e2249e30"></a>
    - 多个 complex numbers 相乘，仍采用 similar procedure：
      - multiplying the moduli。
      - adding up the arguments。
    - 若所有 moduli 都为 1，只剩 adding arguments。
    - 若进一步 assume 所有 arguments 都相同，都是 theta：
      - 对应口述为“Multiplying e to the i theta 与自身 n 次相乘就是 e to the i m theta”。
      - 利用 Euler's formula，将 exponentials rewrite 为 Cartesian form，得到 Muave's theorem。
      - n 必须是 integer。
    - 对更 general complex number 的对象 consider nth power。
      - 额外的 modulus 只使结果的 modulus 变为 r to the n。
      - 严格来说，上面的形式是 de Moivre's theorem；下面的形式只差一步，从现在起也称为 de theorem。

  - nth roots of unity <a id="pr-d94bfbdb289f"></a>
    - 最初研究 complex numbers，是因为遇到 square roots，但还需要处理 cube roots。
    - Muave's theorem 可用于 finding cube roots，通常也对 finding nth roots of 1 很有用。
    - nth roots of 1 按定义满足相应 equation。
      - 将 1 表示为 polar form，并与右侧比较。
      - modulus 是 1，因此 r to the n 是 1。
        - r 是 modulus，必须是 real 且 positive。
        - 只要 n 不是 0，就只有 only one solution：r equals 1。
      - 若将角写为 0，则 n theta 为 0。
        - 只要 n 不是 0，theta 就只能是 0。
        - 将 r、theta 代入 r cosine theta plus i sine theta，得到 x equals 1。
    - 1 不只有这一种 representations。
      - angle 也可以是 2 pi、4 pi、6 pi。
      - general 情况下可以写成 2k pi，其中 k 是 integer。
      - modulus 的 equation 不变。
      - 角对应的 equation 改变：
        - n theta 不再只是 0，而是 2 pi 的任意 multiple。
        - 因此 theta 是 2k pi over n。
    - nth root 恰好有 n 个 different possible arguments。
      - 取 k equals 0 到 n-1。
      - 这 n 个 different answers 称为 nth roots of unity。
    - roots of unity 在 complex plane 上的分布
      - n equals 1 时，只有一个 root，即 1。
      - 它们都 lie on unit circle，沿 circumference evenly spaced。
      - 1 的 above 的第一个通常很重要，denoted by zeta，并带 subscript n。
      - 其余所有 roots 都是 zeta n 的 powers。

  - 利用 roots of unity 求其他对象的 nth roots <a id="pr-7216468f8ed2"></a>
    - 不必对所有 nth roots 重复完整 procedure。
    - 例如，要 find cube roots，对象为 2 plus 11i。
      - 只需先 find 其中一个。
      - 其余通过 multiplying powers of zeta 3 得到。
    - 原因
      - 将这些 solutions cubed 时，结果带有一个额外 factor。
      - 根据 by definition，zeta 3 cubed 是 1。
      - 因此这些 roots 的 cube 都到同一个位置。

  - principal cube root <a id="pr-02817a02101c"></a>
    - 虽然有 3 个 cube roots，有时需要选择一个偏好的或 standard 的。
    - 比较这些 arguments 与原 complex number 的 argument。
      - 原 argument 按 range negative pi pi 取值。
      - 选择 argument 恰好是原值 a third 的那个。
    - 这里选择 2 plus i，其 argument 恰好是原值的 a third。
    - 这种按 arguments 进行的选择，称为 principal cube root。

- 利用 De Moivre's theorem 来 prove Euler's formula <a id="pr-2cbb4ccf8538"></a>
  - 避免 circular argument
    - 本视频此前从 Euler's formula derived De Moivre's theorem；若再反过来 derive Euler's formula，就会形成 circle argument。
    - 可以不先使用 Euler's formula。
      - 只用 compound angle formulas 和 induction 来证明 De Moivre's theorem。
      - 这种证明完全不 rely on Euler's formula，因此不构成 circular argument。
    - 视频余下部分讲解 right to left implication，从 exponentials 的 limit definition 开始。
  - limit definition 的 visually 理解
    - 先 identify 1 和 1 plus i theta over n 的位置。
    - 暂取 n 为 2。
      - construct a triangle，以 0、1、1 plus i theta over 2 为 vertices。
      - 按之前介绍的方式 rotate 并 stretch，得到它的 square。
      - 这只是 n equals 2 的情形。
    - 继续 increase value of n。
      - 这些 triangles 一起逐渐形成 sector。
  - 小 triangles 与 unit circle 的关系
    - 在图中加入一部分 unit circle。
    - 该 point 并不恰好在 unit circle 上，但随着 n increases，会越来越接近。
    - 这里的 distance 是 theta over n。
      - 按 radians 的定义，对应的角也趋近 theta over n。
      - 因此可以说 approximately cos theta over n plus i sine theta over n，并在 limit 中相等。
  - 得到 Euler's formula
    - e to the i theta 是 1 plus i theta over n 的 nth power 所对应的 limit。
    - 按上述近似进行 rewritten。
    - 根据 de Moivre's theorem，angle 被 multiplied by n。
    - 最终 limit 是 cos theta plus i sine theta，即 Euler's formula。
    - 这个 proof 也出现在此前提到的 visual complex analysis 一书中；口述另提到 mythology 也曾在一个视频中提及它。

- 视频的范围与后续内容
  - 本视频讲解 complex numbers 的 basics，主要作为观看我今后视频时的参考。
  - 这是一个关于 complex analysis 的视频 series，目前已经讲过两个。
  - 下一个视频将重点讲解各种 complex functions。

---

## 原文

> [!quote]- 原文
> The most cliché motivation of complex numbers is to stare at this quadratic equation and say,oh look, squares are always non-negative,and if we add one to it,it is surely positive,
>
> so this equation has no solution,and that's why we invent a solution called i.But the problem is that having no solution doesn't mean we have to invent one.If anything,it makes you think that mathematicians
>
> actively seek trouble,addressing a problem that could be ignored,because having no roots is not a problem.The actual problem arises when we try to solve this cube equation with a general
>
> method.By inspection,4 is a totally legitimate root,because its cube is 64, and multiplying by 15 gives 60,and indeed 64-60-4 is 0, so 4 is indeed a root.But we might want to work this out
>
> in a more systematic way than inspection.This can be done using Cardano's formula,and all we need to do is to substitute p and q,and this is what we got.So we really have to come to terms
>
> with square root of negative numbers.Not only that, we also need to know how to take cube roots with these weird stuff.This time we can't just ignore this,because there is a root, 4,
>
> and this was really what prompted the study of complex numbers.This is one way of representing complex numbers.i here denotes the square root of negative 1,called the imaginary unit.
>
> a and b are plain old real numbers,and this time, a is called the real part,without the attachment of i,and b is the imaginary part,multiplying the imaginary unit.In other words,both real and imaginary parts are real.
>
> So we need two real numbers, a and b,to specify a complex number,which could naturally be put on a coordinate plane.So this point, having coordinates a, b,corresponds to the complex number a plus
>
> b,i.Because of this correspondence,we can represent all complex numbers on a plane,called the complex plane.We usually denote a complex number as z,which is why it can also be called
>
> the z-plane.Now since a is the real part,b is the imaginary part,the horizontal axis is the real axis,usually labelled as re-z,and the vertical axis is the imaginary axis,usually labelled as im-z.
>
> However,this is only one way of thinking about this point,the Cartesian way.There is another, the polar coordinates.R here specifies the distance from the origin,called the modulus,
>
> and denoted as the absolute value of z.Knowing the modulus is not enough,because those on the circle all have the same modulus,so we also need to specify the angle theta made with the horizontal,
>
> called the argument,and denote it as arg of z.However, this can spark some arguments,pun very much intended.What if the point is down here?
>
> The modulus is perfectly fine,but for the argument,would you go clockwise,registering as a negative angle,or would you still go counterclockwise all the way around,registering as a positive angle?
>
> It really depends on your convention,I mean, technically,we can also add another 2 pi radian to it whenever we want.As long as you have a clear convention and stick to it,you are fine.
>
> In this case,the usual convention is to consider the negative argument.Essentially,we want the argument to be in the range negative pi pi,so on the upper half plane,we get a positive argument,
>
> and on the lower half plane,we get a negative argument.The edge case is negative real axis.In this case,we say that the argument is positive pi.If we plot the argument against the complex plane,
>
> this is what we get.So we can see that on the positive real axis,the argument is 0.As we go along the upper half plane,the argument increases up to positive pi.On the other hand,if we go to the lower half plane,
>
> the argument decreases to negative pi.You can see that there is a massive drop-off on the negative real axis,which is sometimes annoying.We will talk more about these problems in the next video.
>
> For now,let's go back to our normal complex plane.This is the Cartesian way of representing complex numbers,and this is the polar way.Using simple trigonometry on the right angle triangle,
>
> it is not difficult to see that a is r cosine theta,and b is r sine theta.So apart from writing z as a plus b i,the other way is to use the modulus and the argument.As we'll see later,
>
> this bit can be further simplified.Anyway,this white box represents how we know a and b from r and theta,but what about the other way around?
>
> Using Pythagorean theorem,r can be quite easily found,and if we focus on the triangle,we can represent tangent theta as b over a,which seems to suggest that theta is arctan b over a, or is it?
>
> Remember that the argument is in a range,negative pi pi,but the arctangent function only ranges from negative pi over 2 to positive pi over 2,so clearly something's wrong.But this isn't completely wrong though.
>
> If we are in the right half plane,then this is perfectly fine,because in this case,the range of theta matches exactly that of the arctangent function.But what's happening is that the ratio b
>
> over a is the same on this line,but still the same even for points on the opposite side.But instead of having positive argument,we would have a negative one.Since the arguments differ by pi,
>
> in this case,it should be the arctangent minus pi.Similarly,the ratio b over a is unchanged even on the other side of the line,and since this formula is perfectly fine in the fourth quadrant,
>
> and the argument should have been positive rather than negative,in the second quadrant,the argument should be the arctangent plus pi.Coupled with the issue of that massive drop-off,
>
> the argument function is not exactly the nicest function to work with, but we need to deal with it.As a very quick recap,for any complex number,we have the usual Cartesian way of representation in terms of its real
>
> and imaginary parts,but also the polar way of representation using a modulus and the argument,and this box is the interconversion between the two ways of representation.However,one thing before we close this chapter.
>
> Instead of thinking about the complex number as a point,we can also think of it as a vector emanating from the origin.And now we move on.Euler's formula is the gateway to study more about complex numbers,
>
> but to actually derive it,it depends on how you define the exponential function.There will be three proofs based on three definitions in this video.The most common definition would
>
> be the power series.If this is how you define exponentials,this is the most classic way to prove the formula.We basically group every other term together,And based on the definition that i squared
>
> equals negative one,we rewrite each bracket a little bit.And now we recognise that the first series is that of cosine theta,and the second series is sine theta.And so we have e to the i theta equals
>
> cosine theta plus i sine theta.But this proof isn't that illuminating,because why do these series correspond to sines and cosines?
>
> To address this problem,people usually simply define sines and cosines using these series,which, well,rigorously speaking isn't a problem,but how do these series even relate to the geometric characterisations of sines
>
> and cosines?It isn't impossible,but that's a story for another time.So we turn to the second definition of the exponential,which uses its property related differentiation,namely,the derivative is simply i times itself,
>
> which is the basis of a nice visual proof.Before explaining this proof,we need a little fact,which is how we multiply a complex number by i.When a is multiplied by i,not too surprisingly, we get a i.
>
> And when b i is multiplied by i,we get negative b,because i squared equals negative 1.This means that the point a b is mapped to the point negative b a by multiplication of i.But there is a really simple geometric
>
> illustration.This is the point a b,and after multiplying by i,we will get here, negative b a.If we add the vectors and the angle,it might be a bit clearer what the multiplication by i does.
>
> Yes,it is simply a counterclockwise rotation about the origin by a right angle.And so, we get onto the proof.First of all,we need to understand what this derivative means.e to the i theta can be thought of as your
>
> position on the complex plane.But the position changes with theta,so the changing positions create a trajectory.In this case, the trajectory isn't random,it is governed by this derivative
>
> equation,where the left-hand side denotes the velocity of a particle following the trajectory.The right side is the position vector,rotated anticlockwise about the origin by a right angle.
>
> This relation,together with the fact that when theta is 0, the exponential is 1, allows us to determine the trajectory.So this is the complex plane.When theta is 0, it is 1, so the particle starts here.
>
> Since the velocity is perpendicular to the position vector,the initial velocity points upwards.So after a very small time,the velocity vector no longer points directly upwards because the position
>
> vector is no longer perfectly horizontal.In fact, as time goes on, the trajectory is exactly a unit circle.Throughout the trajectory,the position vector has length 1,and so the speed is 1 throughout
>
> the journey,because the velocity is simply rotating the position vector with no stretching.So after time theta,the distance travelled is precisely theta,and so by definition of angles in radian,
>
> the argument of this point is exactly theta.Because this point is e to the i theta,we finally get that e to the i theta equals cosine theta plus i sine theta,Euler's formula.This amazing proof was in visual complex
>
> analysis mentioned in the previous video,and also adapted by 3Blue1Brown in this video.So this proof uses the second definition of the exponential.There is actually a third proof,using the limit definition,
>
> but I'm going to put this off until later,where we develop an even better intuition of complex numbers.But let's consider the case where theta is pi,then cosine pi equals negative 1,
>
> and sine pi equals 0,and so e to the i pi equals negative 1.This is usually called Euler's identity,which is often considered the most beautiful equation.How do we manipulate these complex numbers
>
> then?Let's start with addition and subtraction,which is what you will expect.Adding two complex numbers simply means adding the real and imaginary parts separately.Similarly,subtracting two complex numbers means
>
> subtracting the real and imaginary parts separately.On the complex plane,adding two complex numbers is the same as adding two vectors together,so you either shift one of the vectors,
>
> or apply the parallelogram rule to get the sum.If we are considering the difference,then this is simply the relative position of z1 from z2.We simply translate so that it is emanating from the origin,
>
> and now z1 minus z2 is the tip of the vector.So addition and subtraction of complex numbers are rather easy.Just one more thing,by normal triangle inequality on this triangle,we get the modulus of the sum is smaller
>
> than the sum of the moduli.And now, let's get on to multiplication.To multiply two complex numbers,expand normally,treating i as just another variable,but then Note that i squared equals
>
> negative 1,and separate the real and imaginary parts.This looks rather complicated.Is there a better way to do it?
>
> Remember that in the first chapter,we have looked at the polar way of representing complex numbers.Now we know that the bracket is precisely e to the i theta,because of the Euler's formula presented
>
> in the second chapter.So now,if we represent two complex numbers in this form,multiplication becomes a lot easier.The non-exponential parts multiply,and multiplying exponentials become
>
> addition in the exponent.In other words, we multiply the modulus,and add the arguments together.Well,technically not necessarily just adding,because while theta 1 and theta 2 are in the range for argument,
>
> it isn't necessarily the case that the sum is in the range.This the exponent is not necessarily the argument.The argument could differ from this by multiples of 2 pi.On the complex plane,
>
> how do we multiply two complex numbers?To do that, we identify where 1 is, and construct a triangle with the origin,1, and z1 as the vertices.We then rotate the triangle so that the correct side aligns with z2,
>
> and then stretch it so that that side perfectly matches the vector representing z too,and the tip would represent a product.And I encourage you to think for yourself how this interpretation is related
>
> to the previous equation we have talked about,and we now consider conjugation.The complex conjugate of any complex number is simply obtained by negating its imaginary part.In this video series,
>
> I'm going to use a bar of both to denote complex conjugation.A geometric intuition is not too difficult to grasp either.For any complex number z,its conjugate is simply its reflection
>
> across the real axis,which gives us another way of looking at it.Since we can always write a complex number in terms of its modulus and argument,let's see what the corresponding information for z-bar might be.
>
> A simple reflection doesn't change the modulus,but the argument changes from positive to negative,and so z-bar is actually r e to the negative i theta.So this is another way of thinking about
>
> conjugation.With all these,let's consider the product of z and its conjugate.The algebraic way would be to first write z in its Cartesian form.Then the product can be rewritten this
>
> way,and through some basic algebraic manipulations,we get that it is equal to a squared plus b squared.But looking back at the form of z,it is simply the modulus squared.This simply came from applying
>
> the Pythagorean theorem.The other approach would be to write z in the polar form.Then from what we discussed,the conjugate has its argument negated,and and the exponentials cancel each
>
> other,and we get again modulus squared.And this will be the inspiration for division of complex numbers.When it comes to division,the Cartesian form is quite messy.We first multiply both numerator
>
> and denominator by the same complex number,namely the conjugate of the original denominator,because now,the denominator would be real,which is simply modulus squared.The numerator however is a mess,
>
> but this is only the product of two complex numbers,which we knew how to deal with.To be honest,this expression is quite disgusting,but sometimes we do need to know how to divide complex numbers this way.
>
> The much better way would be to write everything in polar form.Quite similar to multiplication,the result is rather nice.We divide the moduli,and subtract the arguments,well again technically,
>
> the argument isn't simply the difference,it could be different up to multiples of 2 pi.On the complex plane,how do we divide two complex numbers?
>
> We first construct a triangle with z1, z2,and the origin as vertices,then rotate it,so that the side originally corresponding to z2 is aligned with the positive real axis.Then stretch or squish it so
>
> that the vertex on the real axis goes to 1, and then the tip would represent the quotient.Again,I encourage you to think about how this is related to the formula we described earlier.
>
> As a fun little exercise,consider these products or quotients,and see how these are actually related to the calculation of pi.More details in this video.The final boss is a complex number
>
> to the power of another complex number.To do that, we need to know both exponentiation and logarithm.But let's tackle exponentiation first.Given z in its Cartesian form,what is the value of e to the z?
>
> Well, substitute normally into expression,and simply separate the real and imaginary parts.If you really want,we can further rewrite e to the i y using Euler's formula.But let's focus on this second step.
>
> Isn't this similar to the polar form of a complex number?So the modulus is precisely e to the x,y is the argument, well, again,only up to multiples of 2 pi.And that could directly lead to how we
>
> define logarithms.If we have e to the z to be in polar form,how do we find out z?
>
> Well, just like what we said on the left,the modulus is e to the x,and so x is the usual real natural logarithm of r.But what about y?
>
> As we saw just earlier,it should be the argument, right?Well actually it could be the argument plus any multiple of 2 pi.So,does this mean that the logarithm of w,which is z or x plus i y,
>
> can take a lot of different values.Usually, we only want one of the answers,and we choose the one such that the imaginary part is in the range,negative pi, pi.So really, it is just the argument of w.
>
> So with that, let's give a very simple example.The logarithm of negative 1 is then the natural logarithm of its absolute value 1 plus i times the argument,which is pi in this case,
>
> which means it is i pi.And finally,we see how we do complex exponents.This is completely analogous to the real case,using both logarithm and exponentiation.For instance, to calculate i to the i,
>
> we have to substitute z and w to be i in the definition,and recall the logarithm of complex numbers explained just now.We can calculate the logarithm of i,and after slight manipulation,
>
> we get e to the negative pi over 2,a real number, and transcendental as well.But before we wrap this chapter up,we need to revisit conjugation.Recall that if z equals a plus bi,then its conjugate is a minus bi.
>
> Let's say we now only know z and z bar,how do we find a and b,the real and imaginary parts of z.This is a relatively simple system of equations to solve,and you could and should verify these
>
> formulas.A more geometric way is to consider the complex plane.The real part is the average position of z and z bar,while the difference of z and z bar has length twice the imaginary part of z,
>
> but since the vector points vertically upwards,the difference is purely imaginary,so we have to divide by i.Now let's get back to Euler's formula.Cosine theta is the real part,sine theta is the imaginary part,
>
> and since its conjugate is simply e to the negative i theta,just like what we did a moment ago,we can write cosine and sine theta in terms of the exponentials.However, from the way we established it,
>
> this is only true when theta is real,so these formulas only make sense when theta is real.But we define cosine and sine of complex numbers using these formulas so that they remain true even when theta isn't real.
>
> Because now we know how to take e to any complex power.A final thing about conjugation,which is also a sort of summary of this chapter.Conjugation has all these properties,which looks a lot,
>
> but basically they say that the operations we have covered in this chapter work the same way in the reflected world,because conjugation is just reflecting in a real axis.And I do encourage you to verify all these
>
> properties of conjugation,not just algebraically,but also geometrically whenever you can.But in any case,these four types of operations are the major ones talked about in this long
>
> chapter.Previously,we mentioned that if we multiply the complex numbers,we simply have to multiply the moduli and add up the arguments.So if we multiply any of them,we have a similar procedure,
>
> still multiplying the moduli and adding up the arguments.And so, in particular,if all the moduli are 1, then we only get the adding arguments bit.And if we further assume that all the arguments are the same,
>
> being theta, then we get this.Multiplying e to the i theta by itself n times is e to the i m theta.Using Euler's formula,we can rewrite the exponentials in the Cartesian form,and this is the Muave's theorem.
>
> Note that n has to be an integer,but why dedicate an entire chapter to this theorem?
>
> Remember that in the very beginning,the reason to start the study of complex numbers was the appearance of these square roots,but we also need to deal with the cube roots.And the Muave's theorem is going
>
> to be involved in finding cube roots,because it is generally useful in finding nth roots of 1.Let's make de Moivre's theorem slightly more useful.We consider the nth power of a more
>
> general complex number,so we also have the modulus to consider.But the added modulus only changes the modulus of the result to r to the n.Technically,the above is the de Moivre's theorem,
>
> but since the bottom one is just one step away,let's call the bottom one de theorem from now on.The nth roots of 1 satisfy this equation by definition,and 1 could be represented in this polar
>
> form.Now compare it with the right hand side.Here, the modulus is 1, so r to the n is 1, and n theta is 0.For the first equation, r is the modulus,so it has to be real and positive.
>
> As long as n is not 0,there is only one solution, r equals 1.What about the other equation?
>
> Well again, as long as n is not 0,theta can only be 0, since ultimately x is r cosine theta plus i sine theta,by substituting the values of r and theta,x equals 1,which definitely isn't surprising at all.
>
> However,that is not the only way to write 1.The angle could also have been 2 pi,or 4 pi, or 6 pi, or in general, 2k pi,where k is an integer.With these new representations,the first equation about the modulus
>
> wouldn't change,but the second equation would change,because now,n theta is not just 0 anymore,but any multiple of 2 pi,and so theta is 2k pi over n,which means that the nth root can actually
>
> have a lot of different possible arguments.Well, actually exactly n of them, namely,from when k equals 0 all the way to n-1,and these n different answers are called nth roots of unity.
>
> How do these roots of unity look on a complex plane?Well, when n equals 1,there is only one root, namely, 1.And when n gets large,it is easier to see the pattern of these roots of unity.
>
> They all lie on a unit circle,and are evenly spaced across the circumference.Usually,the first one above 1 is important,denoted by zeta with subscript n,because now all of the other roots
>
> are powers of zeta n.So instead of using this procedure to find all nth roots,say if we want to find cube roots of 2 plus 11i,we only need to find one of them,and the others are obtained by multiplying
>
> powers of zeta 3.Why?When we actually consider the solutions cubed,we then have 2 plus i cubed with an additional factor.But by definition, zeta 3 cubed is 1.So all these roots cube to the same place.
>
> This means there are 3 cube roots,but sometimes we have a preferred or a standard one.How do we choose?
>
> Well, we simply consider their arguments,compared with the complex number we want to take the cube root of, remembering that argument lives in the range negative pi pi.Then we choose the one with the argument
>
> exactly a third of the original.In this case,we choose 2 plus i with an argument exactly a third of the original,and this choice using the arguments is called the principal cube root.
>
> And this is just one of the shenanigans of De Moivre's theorem.There is another,which is to prove Euler's formula.Wait, what?
>
> In this video,we have literally derived De Moivre's theorem from Euler's formula,and now you want to derive Euler's formula from De Moivre's theorem?
>
> This is a circle argument.But there is a way out if we didn't use the Euler's formula in the first place.In fact,it is possible to only use compound angle formulas and induction,which does not rely on Euler's formula
>
> at all,so this is not really a circular argument.The bottom right to left implication is what the remainder of this video is about.The proof would start from the limit definition of the exponentials.
>
> Let's look at how this limit definition works visually.First of all,we identify where 1 and 1 plus i theta over n are. We have chosen n to be 2 for now.We then construct a triangle with 0,
>
> 1, and 1 plus i theta over 2 as vertices,and as we have illustrated before,rotate and stretch the triangle to get its square.But that is only the case when n equals 2.We should increase the value of n,
>
> and these triangles together gradually become a sector.But how do we explain this phenomenon?
>
> Well,let's focus on a very tiny bit of the picture before we draw the triangles.Let's add a part of the unit circle.While this point is not exactly on the unit circle,it will be closer and closer when n
>
> increases.Since the distance here is theta over n,the angle subtended by definition of radians would also be theta over n.So we can say that it is approximately cos theta over n plus i sine theta over n,
>
> equal in the limit.Now e to the i theta being the limit of nth power of 1 plus i theta over n can be rewritten like this.By de Moivre's theorem,the angle is multiplied by n,and so the limit is cos theta plus i sine
>
> theta,Euler's formula.This proof was again in visual complex analysis mentioned before,and also mentioned by mythology in this video.And that's it.We have covered quite comprehensively
>
> the basics of complex numbers,and this video is mostly made so that it is a reference for viewers for any of my future videos.In case you're new here,this is part of a video series on complex
>
> analysis,and we have gone through two of them.The next video will focus on all sorts of complex functions,where you might see stuff like this.If you think you know what this is, comment below.
>
> Thanks to these patrons, and as always,like and subscribe with notifications on, comment and share the video as well.See you next time!