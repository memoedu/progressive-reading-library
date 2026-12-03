# Complex Integration、Cauchy's Theorem 与 Residue Theorem

- Real integration 及其 complex analogue

  - Real integration 有两种常见的解释。
    - 即 area under a graph。
    - 即 mass，对应一根 spanning from a to b 的长 rod，以 $f(x)$ 作为其 density function。

  - 两种解释都 sum 小的 contributions.
    - 对于 area，每个 rectangular strip 都有 height $f(x)$ 和一个小的 width dx.
    - integral sums 这些 contributions $f(x) dx$.
    - ![实积分的矩形条求和](images/shot_00_00_55.png)
    - integration symbol 是一个 elongated s，表示 sum.

    - 对于这根 rod，integral sums 这些 masses，它们属于 small rods.
      - $f(x)$ represents density，位置在一个 point.
      - dx 是 length，它属于一根 small rod.

  - Complex integration 将 extends 这一关于 summing small contributions.
    - Replace 这个 integrand 为一个 complex function.
      - 在这个 rod interpretation 中，这意味着将 density 作为 complex-valued.
    - Replace dx 为 dz，即一个 small complex increment.
      - 这个 small rod 的 length 的 analogue 现在是一个 complex number.
    - Specify 一个 path，而不只是这些 endpoints.
      - 在这条 real line 上，从 a 到 b 只有一个 direction.
      - 在这个 complex plane 上，一个 straight path 和一些 curved paths 可以 connect 相同的 endpoints.
      - ![复平面中连接同一端点的不同路径](images/shot_00_02_47.png)
      - Integrating 沿着不同的 curves 可能给出不同的 results。
    - ```mermaid
      flowchart TD
      A["复平面中从 A 到 B 有不同路径"] --> B["沿不同曲线的积分可能不同"]
      B --> C["必须指定所取路径"]
      ```

    - Denote 这个 directed path 为 gamma.
      - 一个 directed path 被称为一个 contour.
      - 对于一个 closed contour，一个特殊的 integration symbol 可以 indicate 一个 closed loop.
      - 普通的 integration symbol 也足够，只要 gamma 被正确 specified。

- Direct parameterisation
  - Summing 所有 dz contributions 直接 follows 这个 definition，但并不 efficient。
  - Integration 在一个 real interval 上即使其 integrand 是 complex-valued.
    - Separate 其 real and imaginary parts.
    - Integrate 每个部分，分别进行。
  - Find 一个 function phi，它将 maps 一个 real interval 到这个 complex path.
    - Finding phi 是一种 parameterisation.
    - 这个 path runs，起自 phi of a，止于 phi of b。
    - 在一个 real parameter x 处，对应的 function value 是 f of phi of x。
  - Convert 这个 real increment 为这个 complex increment.
    - Scale dx，以 $φ′(x)$ 来 obtain dz.
    - 在这个 parametrization 下，z 是 $φ(x)$.
    - 这个 scaling factor 将 dz 与 dx relating 的值是 $φ′(x)$.
    - 这将这个 complex integral represents 为一个 integral，其所在范围为一个 real interval.
    - ![参数化与复积分换元](images/shot_00_05_49.png)
  - ```mermaid
    flowchart TD
    A["寻找将实区间映到复路径的参数化 phi"] --> B["用 f 与 phi 的复合表示对应函数值"]
    B --> C["用 phi 的导数将 dx 缩放为 dz"]
    C --> D["将复积分表示为实参数积分"]
    D --> E["分别积分实部与虚部"]
    ```

- Pólya vector field
  - 在 every point z 处（位于 complex plane），附上 vector，它对应于 conjugate，后者取自 $f(z)$.
    - 把 z 和该 function 写成 real and imaginary parts，得到一个 vector，其 components 为 u 和 minus v。
    - u 和 v 都是 functions，以 x 和 y 为自变量。
  - 显示该 field
    - 过长的 vectors 可能使 plot 显得杂乱，即使只选取一些 points.
    - 通常，vector lengths 会被 standardised.
    - 颜色可以表示 magnitude，在需要时使用。
  - ![波利亚向量场的绘制](images/shot_00_06_56.png)

  - Divergence, 2D curl，以及 Cauchy-Riemann equations
    - 该 divergence 对于这个 field 而言是一个 difference，其项为 partial derivatives.
    - 它的 2D curl 是 negative，作用于一个 sum，其项为 partial derivatives.
    - 第一个 Cauchy-Riemann equation 是 equivalent to zero divergence，针对该 Pólya vector field.
    - 第二个是 equivalent to zero 2D curl.
    - 如果 f satisfies the Cauchy-Riemann equations，则 divergence 和 2D curl（属于它的 Pólya vector field）均为 zero.
    - ![柯西—黎曼方程与散度、旋度](images/shot_00_08_08.png)
  - ```mermaid
    flowchart TD
    A["f 满足柯西—黎曼方程"] --> B["波利亚向量场的散度为零"]
    A --> C["波利亚向量场的二维旋度为零"]
    ```

- Complex integration 作为 work 和 flux

  - 进行 Integrate，从 a 到 b 沿 gamma，方法是 summing contributions 来自小 complex increments dz。

  - 将 integrand 和 dz 视为 vectors.
    - 令 argument 对于 function value 为 alpha，并令 argument 对于 dz 为 beta.
    - Multiplication multiplies their moduli 并且 adds their arguments.
    - 这个 Pólya vector $\overline{f(z)}$ 具有 argument $-\alpha$.
    - 这个 angle theta 位于 $\overline{f(z)} and dz$ 之间，是 difference，所涉及的两者是 beta 和 negative alpha: alpha plus beta.
    - ![共轭向量与路径增量的夹角](images/shot_00_09_38.png)

  - 这个 real part represents work.
    - Euler's formula 将 contribution separates 为 cosine 和 sine terms.
    - Multiplying 这两个 magnitudes，它们是两个 vectors，再乘以其 cosine，对应于它们的 angle，得到它们的 dot product.
    - 把 $\overline{f(z)}$ 视为 force，并把 dz 视为 displacement.
      - 它们的 dot product 就是在那个小 work done 上的 displacement.
      - Integrating 给出 total work done，来自这个 field 沿着 gamma.

  - imaginary part 表示 flux.
    - 考虑这个 normal，它对应于 dz.
    - angle 位于那个 normal 与 $\overline{f(z)}$ 之间，是 $\frac{\pi}{2}-\theta$.
    - 使用 $\sin\theta = \cos\left(\frac{\pi}{2}-\theta\right)$ 可将这个 imaginary contribution 识别为一个 dot product.
    - 具体来说，它是一个 dot product，其对象是 $\overline{f(z)}$ 和这个 normal.
    - ![虚部对应的法向点积](images/shot_00_11_03.png)
    - 把 $\overline{f(z)}$ 视为 fluid flow.
      - Dotting 它与这个 normal 会得到 flux：fluid passing directly across dz，由其 velocity component normal 于 dz.

    - Summing 这些 contributions 会得到 total flux across 这个 contour.

  - 因此，这个 complex integral combines 沿 work 所在的 gamma 的部分作为其 real part，并将 flux across gamma 作为其 imaginary part。

  - ```mermaid
    flowchart TD
    A["沿 gamma 的复积分"] --> B["实部：共轭向量场沿路径做的总功"]
    A --> C["虚部：共轭向量场穿过路径的总通量"]
    ```

  - Qualitative example
    - 如果这个 vector field crosses gamma 时在几乎 every point 都是 from left to right，那么这个 imaginary part 就是 positive，而无需 calculation。

- Cauchy's theorem

  - Work-and-flux derivation
    - 假设 gamma 是一个 closed contour，enclosing 一个 region D。
    - Green's theorem 将 work around gamma 与 area integral（其对象为 2D curl）联系起来。
    - 这个 divergence theorem 将 flux across gamma 与 integral（其对象为 divergence，范围为 enclosed region）联系起来。
    - 如果这些 Cauchy-Riemann equations 在 D 中 everywhere hold，且具有 continuous partial derivatives，那么 divergence 和 2D curl（均属于这个 Pólya vector field）都是 zero。
    - 沿着 Total work 所在的 gamma 的部分以及 total flux across gamma 因此都是 zero。

    - 由于这些是 real and imaginary parts（属于这个 complex integral），所以这个 integral 是 zero。
    - ![柯西定理的功与通量推导](images/shot_00_13_38.png)

  - ```mermaid
    flowchart TD
    A["D 内处处满足 CR 方程且偏导连续"] --> B["散度与二维旋度均为零"]
    B --> C["格林定理：沿闭曲线总功为零"]
    B --> D["散度定理：穿过闭曲线总通量为零"]
    C --> E["复积分的实部与虚部均为零"]
    D --> E
    ```

  - Conditions 的 precise formulation

    - 假设 gamma 和 D 都位于一个更大的 set U 内，且 f 是 holomorphic，或 complex differentiable，在整个 U 上均如此。
    - 仅仅说 gamma 是任意一个 closed loop，位于 U 内，还不够精确。
    - 一种版本要求 $U$ 是一个 simply connected domain.
      - 任意一个 closed loop 都可以被 continuously shrunk 到一个 single point.
      - 移除一个 point 可能阻止一个 loop，它 surrounding 那个 point，使其无法 shrinking 完全。
      - ![移除一点后的非单连通区域](images/shot_00_14_52.png)
      - 在那个例子中，U minus the point 不是 simply connected.

    - 一个更一般的版本要求 U 是 open，并且 gamma 是 homologous 0.
      - For any point 在 $U$ 之外，这个 winding number 是 gamma 关于那个 point 的，必须为 zero.
    - 这两个版本都要求 gamma 是 piecewise smooth.

    - 这个 work-and-flux derivation 给出整体 picture，同时让若干 assumptions implicit.

  - ```mermaid
    flowchart TD
    A["f 在 U 内全纯；gamma 为 U 内分段光滑闭曲线"] --> B["版本一：U 为单连通域"]
    A --> C["版本二：U 开且 gamma 同调于零"]
    C --> D["对 U 外任一点，gamma 绕数为零"]
    B --> E["沿 gamma 的积分为零"]
    D --> E
    ```

  - Limits of the theorem
    - f 必须是 holomorphic，遍及所要求的 set U。
    - 如果 f 不是 holomorphic，即使仅在一个 point，这个 theorem 也不适用。
    - 稍后讨论的 reciprocal function 不是 holomorphic，在 origin 处、在 traditional complex plane 上。

  - Contour deformation
    - 这个 region，其中 f 是 holomorphic，不必 cover 整个 enclosed region，也能使两个 contour integrals agree。
    - 如果 f 是 holomorphic，所在的 region 位于两个 loops 之间，而且两个 loops 都是 anticlockwise 或都是 clockwise，那么它们的 integrals 是 equal。
    - ```mermaid
      flowchart TD
      A["f 在两闭曲线之间的区域全纯"] --> C["两条曲线积分相同"]
      B["两曲线均逆时针或均顺时针"] --> C
      C --> D["可据此变形积分轮廓"]
      ```
    - 要看出这一点，沿一个相关的 section 进行 reverse the direction，并应用 Cauchy's theorem。
      - 这些 section integrals sum to zero。
      - Reversing the direction 会 cancels 这个 negative sign。
    - 这就允许 deformation of contours，而不改变 integral。
    - ![保持积分不变的轮廓变形](images/shot_00_17_14.png)

- Datacamp 赞助
  - Datacamp 是一个学习 data science 的在线平台。
    - 它提供超过 350 门课程，涵盖 basic 和 intermediate Python、SQL 和 R，包括使用这些 languages 进行 data visualisation。
  - 我正在学习 Introduction to R，因为我之前没有机会学习 R。
  - 它的 XP system 会区分错误答案和提示。
    - 错误答案不会影响 XP。
    - 使用提示会获得较少的 XP。
    - 我喜欢这一点，因为它鼓励尝试，而不是等着别人把答案喂给你。
  - Data science 在 field work 中很有用。
  - description 中的链接可让你免费学习任意 Data Camp 课程的第一章。

- Integrating the reciprocal function，绕 origin

  - Setup
    - Gamma 是一个 circle，且 centred at the origin，具有 radius r。
    - Traverse 它，按 anticlockwise。
    - 考虑这个 Pólya vector field，它对应于 $1/z$。

  - Qualitative prediction
    - 这个 field 是 perpendicular 于这个 contour everywhere 的，因此 total work 应当是 zero。

    - 这个 field 从 left 到 right crosses the contour everywhere，因此 flux 应当是 positive。
    - 因此，这个 integral 应当是 purely imaginary，并具有一个 positive imaginary part。

  - ![1/z 的向量场与圆周](images/shot_00_19_26.png)

  - Direct parameterisation
    - Parameterise，按照这个 argument theta.
      - Zero corresponds to 所标示的 point，位于 real axis.
      - 从 zero 到 two pi traverses gamma 一次。
      - Phi 是 r times 这个 complex exponential of i theta.
    - Substitute 到这个 parameterisation formula.
      - 这个 denominator 是 $\varphi(\theta)$.
      - 由于这个 function 是 $1/z$, substitution 得到 $\frac{1}{re^{i\theta}}$.
      - 剩余的 factor 是 $\varphi'(\theta)$.
      - 这个 denominator cancels，留下 i 作为 integrand.
      - 这个 integral 是 $2\pi i$.
      - ![1/z 圆周积分的参数化结果](images/shot_00_21_34.png)

  - ```mermaid
    flowchart TD
    A["逆时针圆周：phi 为 r 乘以角度的复指数"] --> B["角度从 0 到 2π"]
    B --> C["代入函数与参数化导数"]
    C --> D["分母消去，被积函数剩下 i"]
    D --> E["积分为 2πi，与半径无关"]
    ```

  - Independence from radius
    - 这个 contour depends on r，但这个 integral 并不如此。

    - 对于两个不同的 radii，f 是 holomorphic，遍及一个 region，它 covering 这些 loops 之间的空间。
    - Cauchy's theorem 使它们的 integrals equal。

  - 这个 anticlockwise orientation 很重要。

- Integrals：其他 integer powers 的情形

  - reciprocal square
    - 这个 radius 并不重要，只要这个 contour encircles the origin.
    - Work cancels，依据 up-down symmetry.
      - 在 upper half，这个 field 通常 aligns with direction of travel，产生 positive work.
      - 在 lower half，它通常 opposes direction of travel，产生 negative work.
      - Total work 是 zero.
    - ![1/z² 向量场的功抵消](images/shot_00_23_25.png)

    - Flux cancels，依据 left-right symmetry.
      - 在 right half，这个 field 通常 points out of 这个 loop，产生 positive flux.
      - 在 left half，它通常 points into 这个 loop，产生 negative flux.
      - Total flux 是 zero.
    - 这个 integral 因此是 zero.

  - ```mermaid
    flowchart TD
    A["上半周功为正、下半周功为负"] --> B["上下对称使总功为零"]
    C["右半周通量为正、左半周通量为负"] --> D["左右对称使总通量为零"]
    B --> E["复积分为零"]
    D --> E
    ```

  - 一个 source-and-sink explanation
    - Symmetry 也给出 zero，对于 reciprocal cube 而言，但 combining fields 提供了一个更 general 的 argument.

    - Superpose 两个 translated fields.
      - 一个是 source：一个 translated copy，来自 reciprocal field.
      - 另一个是 sink：一个 translated copy，来自它的 negative.
      - 将它们合在一起，并采用适当的 scaling，便 produces 这个 reciprocal-square field.
    - 从 separated 的 source 和 sink 开始，它们位于一个大的 closed loop.
      - Deform the contour 成两个 circular loops，surrounding 这个 source 和 sink anticlockwise，joined 所用的是一个 connecting path.
      - 这些 circular integrals 具有 opposite values，并且 cancel.

      - 这个 connecting path 被 traversed 来回进行，因此它的 contributions cancel.
    - ![源汇场的双环轮廓与连接段](images/shot_00_25_40.png)
    - 这个 original integral 是 zero，无论 distance 是多少，该量位于 source 和 sink.
    - 它保持 zero，贯穿整个 merging process，从而给出 zero，对于 reciprocal square.
    - ```mermaid
      flowchart TD
      A["大闭曲线包围源与汇"] --> B["变形成两个圆环及连接段"]
      B --> C["两个圆环积分互为相反数"]
      B --> D["连接段往返积分相消"]
      C --> E["原轮廓积分为零，与源汇距离无关"]
      D --> E
      E --> F["适当缩放并合并后，1/z² 的积分仍为零"]
      ```

  - Generalising 这个 merging argument

    - 放置一个 translated reciprocal-square field 在右侧，并放置一个 translated negative reciprocal-square field 在左侧。
    - Merge 它们，并采用适当的 scaling，以得到 reciprocal-cube field.
    - 同样的 cancellation argument 得到 zero.
    - 重复这个 argument 会得到 zero，适用于 reciprocal fourth power 以及 subsequent powers.
    - 这个 limit 需要 verify，这里针对 n larger than 1 的情形，其表达式为 $\lim_{z_0\to0}\frac{1}{2nz_0}\left(\frac{1}{(z-z_0)^n}-\frac{1}{(z+z_0)^n}\right)=\frac{1}{z^{n+1}}$.
      - $\frac{1}{(z-z_0)^n} and -\frac{1}{(z+z_0)^n}$ 是这些 opposite fields.
      - $\frac{1}{2nz_0}$ 是适当的 scaling.
    - ![相反场合并的极限表达式](images/shot_00_27_17.png)

    - 这个 limit 本质上是如下的 derivative，其对象是 negative powers，以 z 为底数。

  - Summary：一个 closed loop，围绕 origin
    - 这个 reciprocal function 给出先前 calculated 的 nonzero integral。
    - Negative integer powers 在 n larger than 1 时给出 zero。
    - Positive powers 给出 zero，因为它们是 holomorphic，且 Cauchy's theorem applies。
    - 在 integer powers 中，只有 negative-first-power term contributes。

  - ```mermaid
    flowchart TD
    A["本节逆时针绕原点一周的闭合轮廓"] --> B["1/z 项"]
    A --> C["1/z 的 n 次幂，n 大于 1"]
    A --> D["非负整数幂"]
    B --> E["积分为 2πi"]
    C --> F["积分为零"]
    D --> G["全纯，由柯西定理积分为零"]
    ```

- Cauchy integral formula

  - Setup
    - Gamma 是一个围绕 a 的 closed loop。
    - f 是 holomorphic，在整个 region（enclosed by gamma）内均如此。
    - 这个 integrand 的 numerator 中有 f，而 translated reciprocal factor 位于 denominator 中。
    - 它是 holomorphic，在 gamma 内均如此，但 a 处可能例外。

  - Shrinking the contour
    - By Cauchy's theorem, shrink the loop 至 a 附近，而不改变这个 integral.
    - Function values 在这个 small loop 都接近 $f(a)$.
    - Approximate the numerator 用 $f(a)$.
    - ![柯西积分公式中的缩圈近似](images/shot_00_29_23.png)
    - $f(a)$ 是 constant，并且可以被 taken outside the integral.
    - 剩下的 integral 是这个 reciprocal-function integral translated 了 a。

    - 随着这个 loop 进一步向 a shrinks，这个 approximation 就成为一个 equality.
    - Rearranging 得到这个 Cauchy integral formula.

  - ```mermaid
    flowchart TD
    A["f 在轮廓内全纯；被积函数仅在 a 可能不全纯"] --> B["将轮廓缩向 a，积分不变"]
    B --> C["轮廓上 f 的值接近 f(a)"]
    C --> D["用常数 f(a) 近似分子并提出积分"]
    D --> E["剩余平移后的 1/z 积分为 2πi"]
    E --> F["继续缩圈，近似成为等式"]
    F --> G["整理得到柯西积分公式"]
    ```

  - Boundary values determine interior values。
    - 这个 formula 仅使用 f 的 values，且仅限于 gamma 上。
    - 然而，它能确定 value，其位置是 every point，位于 gamma 内部。
    - 这展示了 rigidity，它是 holomorphic functions 的性质。

  - Differentiating 这个 formula
    - Differentiate with respect to a。
      - 首先，differentiate 这个 $\frac{1}{z-a}$ factor.
      - Differentiate 再次进行，现在作用于 $\frac{1}{(z-a)^2}$ 并 introducing 一个 factor，其值为 2。
      - 继续以获得 general formula，对应于 nth derivative.
      - ![柯西积分公式的高阶导数形式](images/shot_00_31_07.png)

    - Theoretical consequence
      - 一个 holomorphic function 可以被 differentiated，次数可以任意多。
    - Practical consequence
      - Derivatives（f 的）可以仅使用它的 values（在 gamma.

  - ```mermaid
    flowchart TD
    A["柯西积分公式"] --> B["路径上的函数值确定内部函数值"]
    A --> C["对 a 反复求导"]
    C --> D["得到 n 阶导数公式"]
    D --> E["全纯函数可任意多次求导"]
    D --> F["仅用路径上的函数值计算导数"]
    ```

- Residue theorem

  - Scope
    - 这个 residue theorem 是一种通用方法，用于 computing an integral，沿着一个 closed loop 进行。
    - 如果 f 是 holomorphic，且在所需的整个 region 中都如此，Cauchy's theorem 就已经会给出 zero。
    - 对于这里所考虑的 setting，f 可能不是 holomorphic，但仅限于 finite number of points。
      - 这些 points 被称为 singularities。

  - Deforming the contour around singularities
    - 进行 Deform：使 original loop 成为较小的 anticlockwise loops，分别围绕各个 singularities，并彼此连接。
    - 沿着一个 singularity loop 前行，再移到下一个，最终返回 starting point。
    - 这个 integral 沿着 connecting triangular loop 的值是 zero，这是由 Cauchy's theorem 得到的。
    - 只剩下 loops around singularities。

  - ![多个奇点周围的变形轮廓](images/shot_00_32_45.png)

  - Isolating the contributing power
    - 尝试 expand $f(z)$ 为 integer powers，围绕 a。
    - 所有 negative powers，除了 negative first power contribute zero.
    - 所有 non-negative powers 也 contribute zero.
    - integral 因此是 two pi i 乘以该 coefficient，它属于 negative-first-power term.
    - 所需的 expansion，针对 $f(z)$，是一个 Laurent series.
    - coefficient $c_{-1}$ 被称为 residue，位于 a。
    - ![级数中的留数系数](images/shot_00_34_18.png)

    - 一个 Laurent series 要求 f 是 holomorphic，所在范围是一个 annulus，围绕其 centre a。
      - 这个 assumption 对于这里所考虑的用途，通常都能满足。

  - Combining the singularities
    - 对 integral 而言，$f(z)$ 绕 a 所得的是 two pi i 乘以其 residue 在 a 处的值。
    - 我使用 notation “res sub f of a.”
    - 每个 singularity loop 都贡献 two pi i 乘以该处的 residue。
    - 原来的 original integral 是 two pi i 乘以 sum of the residues，其中各项位于 singularities enclosed by gamma。

    - Gamma 必须被 traversed anticlockwise。

  - ```mermaid
    flowchart TD
    A["轮廓内仅有有限个非全纯点；轮廓逆时针"] --> B["将轮廓变形为各奇点周围的小环及连接回路"]
    B --> C["全纯区域内的连接回路积分为零"]
    C --> D["分别在奇点附近作整数幂级数展开"]
    D --> E["需在以该点为中心的环域内全纯"]
    E --> F["除负一次幂外，各项积分为零"]
    F --> G["负一次幂系数称为留数"]
    G --> H["总积分为 2πi 乘以所围奇点留数之和"]
    ```

  - Computing a residue，通过 series expansion
    - 通常，最有效的方法是 expand the function 并 extract the negative-first-power coefficient.
    - 为了 find $\operatorname{Res}_{e^{1/z}}(0)$, substitute $\frac{1}{z}$ 到通常的 exponential power series.
    - ![e 的 1/z 次方的留数示例](images/shot_00_36_12.png)
    - 这个 residue 是 1，因为它是 coefficient 对应的 $\frac{1}{z}$.

- Real integrals，通过 contour integration

  - Feynman's account
    - 在 *Surely You're Joking, Mr Feynman* 中，Feynman 回忆道：
      - “I can do by other methods any integral anybody else needs contour integration to do.”
      - “So Paul 就摆出了这个大得要命的 integral；他先从一个自己知道答案的 complex function 出发，取出它的 real part，只留下 complex part，从而得到了它。他把它拆开了，所以只能通过 contour integration 来做。”
      - “他总是这样挫我的锐气，他是个非常聪明的家伙。”

    - 他当时讨论的是 real integrals。
    - 没人知道他指的是哪个 integral。
    - 一个 Stack Exchange 讨论串尝试 construct 一个。
      - 这个想法使用 Cauchy's integral formula。
      - 它会产 rod 生看起来很复杂的 integrals，可能曾让 Feynman 束手无策。

  - A standard example
    - 考虑 $\int_{-\infty}^{\infty}\frac{\cos x\,dx}{x^2+1}$。
    - ![待转换为围道积分的实积分](images/shot_00_37_37.png)
    - 这些 calculation 细节留作一个 exercise。
    - 直接用 z replacing x 是很自然的首次尝试。

    - 根据经xp验，cosine 在 complex integration 中通常不方便。
      - 改用 complex exponential，并取其 real part。
      - 在这种情况下，当 integrals 为 equal 的条件是 gamma 1 是 real line。
      - Exercise：说xp明为什么 imaginary part 自动为 zero。

  - Closing the contour
    - 首先使用一条 finite straight path，起自 $-R to R$.
    - 将它 Close，方法是沿着 $on a semicircular path anticlockwise from R$ 返回 $-R$.
    - singularities 是 $\pm i$，这些位置的 denominator 是 zero.
    - closed contour encloses exactly one，即 i。
    - ![上半圆闭合轮廓及奇点](images/shot_00_38_54.png)
    - 根据 residue theorem，straight and semicircular integrals sum 为 two pi i 倍的 residue（在 i 处）。
    - straight part approaches 所需的 integral，当 $R$ tends to infinity.

    - 在这种情况下，semicircular contribution tends to zero “as r tends to infinity.”
    - 只剩下 residue calculation，只要那个 limit 得以确立。
    - 剩余的 exercise 细节
      - 说明为什么 semicircular integral tends to zero，在那个 limit.
      - Calculate the residue（在 i 处）。

  - ```mermaid
    flowchart TD
    A["用复指数替代余弦并考虑实部"] --> B["先积分实轴上负 r 到 r 的线段"]
    B --> C["用逆时针上半圆闭合轮廓"]
    C --> D["奇点为正负 i，轮廓仅包围 i"]
    D --> E["两段积分之和为 2πi 乘以 i 处留数"]
    E --> F["本例中 r 趋于无穷时，半圆段积分趋于零"]
    F --> G["实轴段趋于目标积分，需计算 i 处留数"]
    G --> H["半圆段趋零的证明及留数计算细节留待补足"]
    ```

  - 说明cr中的链接提供了省略的细节。