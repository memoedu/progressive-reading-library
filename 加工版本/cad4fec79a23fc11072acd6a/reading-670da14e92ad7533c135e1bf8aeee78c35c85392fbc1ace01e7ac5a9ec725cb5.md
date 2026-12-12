# 从基、自由度与不变子空间理解线性代数｜Linear Algebra Through Bases, Degrees of Freedom, and Invariant Subspaces

---

## 正文

# Linear Algebra Through Bases, Degrees of Freedom，以及 Invariant Subspaces

- Talk scope and follow-up
  - 这是关于二年级 linear algebra course.
    - 我想说明这门课程的学习动机，解释高层次的 intuitions，并着重讲解其中最难的部分。
    - 一个核心主题是，linear algebra 在整个 maths.
  - 今天的 application 是 statistics 和 linear regression，讲解方式与二年级课程不同。
  - 第二场讲座将于周一 7:30 在这里举行。
    - 它将涵盖 numerical analysis methods 和 applications of linear algebra.
    - 它还将讨论 dual spaces，并讲得更详细。
  - 我想改善自己的口头表达、讲座和教学。
    - 之后我会把反馈 form 发布到 Facebook 活动页面。
    - 请建议我哪些地方可以做得更好、可以作出哪些改变，以及你们希望第二场讲座讲哪些话题。
    - 也请说说哪些内容对你们有帮助，让我知道下次哪些方面可以多做一些。

- Intuition，并提前为我的以下内容致歉：My Handwriting

  - 本章给出这门课程的 high-level overview。
    - 为什么 linear algebra exists。
    - 它最重要的 intuitions 和 results.
    - 如何思考这些 objects，也就是它 studies 的对象。

  - Vector spaces 与 linear maps
    - 一个 vector space 是一种你可以在其中 add 一些对象并 scale 它们的东西。
    - 一个 linear map 是一个 map，它位于 vector spaces 之间，并且 preserves addition and scaling.
      - 这些是 natural functions，当 addition 和 scaling 是可用的 structure.
    - 这些 objects 出现在整个 maths.
      - Mechanics
        - Positions 在一个 plane 中可以由 x 和 y coordinates.
        - 这个 resultant force 是这些 vector addition，对应于这些 forces.
      - Geometry
        - Rotations, reflections，以及 scaling 都是以下对象的 examples：linear maps.
        - 这些 examples 位于 real coordinate spaces.
      - Calculus
        - Differentiation approximates a function，借助一个 linear map.
        - 在 one dimension 中，画一条 tangent line 会 describes 这个 local change，它属于这个 function，所借助的是一条 straight line.
        - ![用切线近似一元函数在一点附近的变化（据讲解重绘）](images/redraw-shot_00_03_48.png)

    - 从总体上看，这门课程 studies linear maps 在不同情境中的表现。
      - Maps，位于不同的 vector spaces.
      - Maps，从一个 vector space 到它自身。
      - Bilinear forms.
      - Maps，涉及 dual spaces.
    - abstraction 的目的是 isolate 那些在整个以下领域中反复出现的 ideas：maths.
      - Study 这些 ideas，并建立 intuition 和一套 toolkit。
      - 每当相同的 structure 出现在陌生情境中时，就 Apply 那种理解。
    - 在学习一个新的 area，它属于 maths 时，要问它有哪些重要的 definitions，以及为什么要 introduced 它们。

  - Degrees of freedom
    - fundamental intuition 在于 vector spaces，也就是有一些事物能够 vary independently.
    - 一个 point 在 plane 中有两个 independently varying components.
    - Addition 和 scaling 让我们能够 describe points，使用选定的 vectors，同时 independently varying 它们的 contributions。
    - ![平面中的两个方向](images/shot_00_06_55.png)

    - 想到 linear algebra，只要一个 problem 涉及 degrees of freedom 或 independently varying quantities.
    - Linear equations 说明了 constraints 如何 affect degrees of freedom.
      - 三个 real variables x, y, 和 z 起初有三个 degrees of freedom.
      - Setting y to zero 会 removes one degree of freedom.
      - Setting z to zero 会 removes 另一个，留下 one.
      - 另一个 constraint implied by 先前的 constraints 不会 changes 任何东西。
        - 黑板上的第三个 constraint，也就是所说的“this”，是 $y+z=0$.
        - 先前的 constraints 是 $y=0$ 和 $z=0$.
      - 每个 added linear constraint 要么 removes one degree of freedom，要么什么也不做。
    - ![三个变量与三条约束](images/shot_00_08_12.png)
      - ```mermaid
        flowchart TD
        A["添加一个线性约束"] --> B{"约束是否带来新的限制？"}
        B -->|"是"| C["减少一个自由度"]
        B -->|"已由原有约束蕴含"| D["自由度不变"]
        ```

  - Rank-nullity
    - Rank-nullity 将这个 intuition（关于 degrees of freedom 和 constraints.

    - dimension（属于最初的 initial space）是 nullity plus rank.
      - Nullity 是 dimension（属于 kernel）：即 vectors sent to zero.
      - Rank 是 dimension，属于 image.
      - degrees of freedom（在最初的 initial space 中），minus 那些在 kernel 中 lost 的，就 give degrees of freedom，位于 image.
    - ![秩—零化度定理](images/shot_00_08_58.png)

    - 我把 rank-nullity 看作一种 intuition pump.
      - 它把一个模糊的 intuition（关于 independent constraints）变成一个 formal result，可在 problems 中 usable。
      - 在思考 degrees of freedom 和 constraints.

  - Finite-dimensional vector spaces
    - 这门 course studies spaces，具有 finitely many degrees of freedom.
      - Finite-dimensional spaces 比起 infinite-dimensional spaces.
      - 一个 finite basis 给出 finitely many independently varying components.
    - 对于一个 linear map，它位于 finite-dimensional spaces, any two（以下各项中的）imply 它是一个 isomorphism.
      - 它是 injective.
      - 它是 surjective.
      - 它的 input and output spaces 具有相同的 same dimension.
    - ![同构判定的三个条件](images/shot_00_11_04.png)

    - 这类似于关于 finite sets.
      - 一个 injective map，位于 finite sets，具有相同的 same size，是一个 bijection.
      - Any two（来自 injectivity, surjectivity 和 equal size）给出第三项。
    - Exam strategy
      - Study 典型的 questions、反复出现的措辞，以及经常要求你 prove.
      - 当被要求 prove 一个 map 是一个 isomorphism 时，立即问自己这三个 properties 中哪两个最容易 establish。

  - Bases 作为透镜

    - 一个 basis 是一个 set，其中的元素是 vectors such that every vector 都可以被 written uniquely 为一个 linear combination，其对象是它们。

    - Bases 将一个 abstract n-dimensional vector space turn 为 n 个 independently varying numbers.
      - Choose n 个能够 vary independently.
      - 给每个 contribution 一个 numerical coordinate.

    - 在学习 maths 时，要区分复杂的 objects 与使它们易于处理的工具。
      - Abstract vector spaces 很难思考。
      - 一个 basis 通过以下内容使它们变得易于理解：numbers.

    - 关于以下内容的三种视角：linear algebra
      - 使用一个单一的 standard Cartesian basis.
        - Vectors 成为 columns，其中包含 numbers.
        - Linear maps 成为 matrices.
        - 这对以下活动很有用：computation.
        - 我认为，作为一种一般视角，它的局限性很大。
          - 它把所选的观察视角融入了 objects 被 described 的方式。
          - 它可能掩盖底层的 basis-free structure.
          - Conjugating a matrix changes 其 basis，而不是底层的 linear map.
          - Definitions，例如将 determinant 作为 sum over permutations，或将 trace 作为 sum of diagonal entries，可能掩盖那个 structure.
      - 完全以 abstractly 的方式开展工作。
        - 将 linear maps Treat 为 functions.
        - Study 以下内容：kernels, images，以及 diagrams，而不进行 choosing bases.
        - 这使 basis independence 变得显而易见。
        - 它也有局限性，因为 abstract objects 可能很难思考。
      - Choose 一个 basis，使其适合这个 problem。
        - Identify 那些 structures 中重要的部分。
          - Subspaces.
          - 特定的 maps.
          - Inner products.
        - 选择一个观察视角，使那些 structures 变得 simple。
        - 从这个视角来看，这门课程讲的是 choosing 合适的 basis，以适应不同情境。
      - ```mermaid
        flowchart TD
        A["阅读问题"] --> B["识别关心的结构"]
        B --> C["子空间"]
        B --> D["特定映射"]
        B --> E["内积"]
        C --> F["选择与该结构相适应的基"]
        D --> F
        E --> F
        F --> G["通过合适的坐标理解问题"]
        ```

  - Steinitz exchange lemma
    - 给定一个 linearly independent set A，其大小为 size k，以及一个 spanning set B，从 B 中移除 k 个 vectors，并 replace 为 A，同时 retaining a spanning set.
    - 以三维坐标空间的一组生成向量为例。
      - 随后将所指的两个 vectors 替换为“1, 1, 1”和“1, 1, 2”。
      - 在 Steinitz exchange 中，换出的向量可随所选的生成集和换入向量而异。
    - 最有用的理解是：任意 basis，只要属于某个 subspace，就可以 extended to a basis，对应于 entire space.
      - 对于一条 line，若它位于一个 plane 中，取一个 vector，使其位于该 line 上，再 add 一个 vector，使其不在这条线上。
      - 对于一个 plane，若它位于 three dimensions 中，取一组 basis，对应于该 plane，再 add 第三个 vector，比如example one orthogonal 于该 plane.
    - 这使得 subspaces 看起来像 coordinate subspaces.
      - 一个 plane，若位于 three dimensions 中，就可以成为 x-y plane，只需选取一个 suitable basis.
      - 对于 nested subspaces，反复 extend the basis.
        - 先取一组 basis，对应于 smallest subspace.
        - Extend，使其成为下一层的 subspace.
        - 沿着以下结构继续：nested sequence.
      - ```mermaid
        flowchart TD
        A["选择最小子空间的基"] --> B["扩充为下一层子空间的基"]
        B --> C["沿嵌套子空间继续扩充"]
        C --> D["得到与各层子空间相适应的基"]
        D --> E["各层子空间中的向量坐标为若干数后接零"]
        ```
      - Vectors 所属的每一个 subspace 中的表示，此时看起来都是一段 sequence of coordinates，后面接着 zeros.

  - Dimension，针对这个 sum，它来自两个 subspaces
    - 考虑两个 subspaces U 和 W，例如两个 planes，处于 three dimensions，并 meeting in 一个 line.
    - 它们的 sum consists of 这些 sums，每个由一个 vector 来自 one subspace 和一个 vector 来自另一个。
    - 选择一个 basis，使其 adapted to 它们的 intersection.
      - 先取一个 basis of the intersection.
      - Extend 它，使之成为一个 basis of U.
      - Extend 它，另行使之成为一个 basis of W.
      - 将这个 intersection basis 和这两个 sets，其中包含 added vectors，进行 Join，以 obtain 一个 basis of the sum.
    - 板书使用 $V,W$ 并陈述：
      - $\dim(V+W)=\dim V+\dim W-\dim(V\cap W)$
      - 这个 dimension，对应于这个 sum，按如下方式 counted：$a+b+c$.
      - 这两个 dimensions，对应于这两个 subspaces，分别是 $a+b$ 和 $a+c$.
      - Subtract 这个 intersection dimension $a$.
    - ![子空间和的维数公式](images/shot_00_23_41.png)

  - Bases adapted to a linear map
    - 这个 kernel 是一个 natural subspace，在 studying 一个 linear map.
      - Choose 一个 basis of the kernel.
      - Extend 它，使其成为一个 basis of the domain.
      - 这些 kernel basis vectors go to zero.
      - 这些 images，来自这些 added vectors，provide 这些 image coordinates.
    - 这给出 rank-nullity，而且是 directly。

  - Canonical forms 作为 theorems，关于 choosing bases

    - Maps，在 different vector spaces
      - Choose bases，使得这个 matrix 有一个 identity block 和 zeros，位于其他位置。
      - 黑板上写道：
        - $\begin{pmatrix}I_r&0\\0&0\end{pmatrix}$
      - 对于 rank two，这个 example 是：
        - $\begin{pmatrix}1\\2\\3\end{pmatrix}\mapsto\begin{pmatrix}1\\2\\0\end{pmatrix}$
      - 这个 map 变为一个 truncation 或一个 padding-by-zeros operation.
      - 这个 proof 从一个 basis of the kernel 开始，并 extends 它。

    - ![一般线性映射的秩标准形](images/shot_00_26_06.png)

    - Endomorphisms
      - 一个 endomorphism 是一个 linear map，从一个 space 到它自身。
      - 相同的 basis 必须用于 input 和 output space，所以 there is freedom 更少。
      - Jordan normal form 给出 blocks，沿着 diagonal，并有 zeros 位于它们之间。
      - 后面的一个 chapter 会解释这些 blocks 及其 significance。

    - Bilinear forms
      - 一个 bilinear form takes 两个 vector inputs，在每个 linear，对于每个 argument，并 returns 一个 real number.
      - 分别选择 bases 会提供很大的 freedom 来 simplify 它的 matrix.
      - 一个 matrix representing 一个 bilinear form 与一个 matrix representing 一个 endomorphism.
        - 它们的 change-of-basis rules 不同。
        - Taking eigenvalues, diagonalizing 作为一个 endomorphism，或将这个 matrix 放入 Jordan normal form，都不能正确地 treat 这个 bilinear-form structure。
        - 在所讨论的 example 中，doubling every basis element 使这个 bilinear-form matrix shrink，幅度为一个 factor of four，而这个 endomorphism matrix 不会 change。

    - Symmetric bilinear forms，在 one space
      - Sylvester's law of inertia gives 相应的 standard form.
      - 这个 form 具有 domain $V\times V\to\mathbb R$.
      - 黑板上的 standard form 是 $\operatorname{diag}(I_p,-I_q,0)$.
      - 这是 different from Jordan normal form.
      - 我将在第二部分进一步讨论它。

    - 这些 theorems identify bases，后者 respect structure，其所属者是相应的 objects.

    - ![四类对象的标准形及两种换基规则](images/shot_00_29_42.png)

  - Bases of related spaces
    - Dual spaces
      - 任意一个 basis，在一个 vector space 中 determines 一个 dual basis.
      - 要处理 dual-space problems:
        - Identify 这些 maps 和 subspaces，它们位于原来的 original space.
        - Choose 一个 basis，使其 respecting 那个 structure.
        - Pass to 这个 dual basis.
    - Spaces of linear maps
      - Linear maps，在两个 vector spaces 之间，它们本身 form 一个 vector space.
        - Add maps，通过 adding 它们的 outputs.
        - Scale maps，通过 scaling 它们的 outputs.
      - 对于 spaces，其 dimensions 为 a 和 b，这个 space of linear maps 具有 dimension a times b.
      - Choose bases，它们属于这两个 spaces.
        - Represent maps 作为 matrices，在那些 bases.
        - Use matrices，其中有一个 one 位于 single position，而 zeros 位于其余位置，以此作为 natural natural basis.

  - Example sheet one, question 12
    - Setup
      - 有四个 vector spaces A, B, C 和 D。
      - 有 fixed linear maps，位于第一对与第二对之间。
      - Define 一个 map，在 spaces of linear maps 之间，方式是 composing 这些 fixed maps.
      - Find 它的 rank.
    - 黑板说明了 composition order.
      - $f(\theta)=\beta\circ\theta\circ\alpha$
      - 这些 fixed maps 是 $\alpha:A\to B$ 和 $\beta:C\to D$.
      - 这个 induced map 是 $f:L(B,C)\to L(A,D)$.
    - ![由左右复合定义的线性映射](images/shot_00_33_44.png)

    - Choose bases，使用这些 fixed maps 作为需要 respect 的 structure。
      - 把 alpha 和 beta Put 到 identity-block-and-zero form.
      - 使用相应的 single-entry matrix bases，用于这些 spaces of linear maps.
    - Special case
      - 全部四个 spaces 都是 two-dimensional.
      - 两个 fixed maps 都有 rank one.
      - Compose 每个 single-entry basis matrix 与这两个 fixed matrices.
        - 三个 basis matrices 被 sent to zero.
        - One 被 preserved.
      - 这个 induced map 有 rank one.
    - General case
      - 若 $\operatorname{rank}\alpha=r$、$\operatorname{rank}\beta=s$，在两者的单位分块坐标下，$\beta T\alpha$ 只保留 $T$ 左上角的 $s\times r$ 个矩阵元。
      - 这 $rs$ 个矩阵元可独立变化，因此复合映射 $T\mapsto\beta T\alpha$ 的 rank 是 $rs$。
      - 这里的 point 在于，choosing suitable bases 会把一个 abstract problem turns 成一个 direct computation.

  - Gram-Schmidt
    - 给定一个 basis, Gram-Schmidt 会 produces 一个 orthonormal basis.
      - Every 新的 vector 具有 unit length.
      - Distinct 新的 vectors 是 perpendicular.
      - For each k，前 k 个新的 vectors span 同一个 space，与前 k 个原来的 vectors.
    - Combine Gram-Schmidt 与 basis extension.
      - Choose 一个 basis，属于一个 subspace.
      - Extend 它，使之成为一个 basis，属于整个 whole space.
      - Apply Gram-Schmidt，以 obtain 一个 orthonormal basis，它 respecting 这个 subspace structure.
    - 这是另一个 intuition pump.
      - 它能处理同时涉及 subspaces 和 inner products.
    - Exam technique
      - Applying Gram-Schmidt 是一道典型的 question。
      - 练习这个 computation，以便能高效地完成它。
    - Computational procedure
      - Subtract 这些 components parallel 于前面的 preceding vectors.
      - 这个 expression 被称为“minus this thing”，是：
        - $w_2'=v_2-\left(\frac{v_2\cdot w_1}{w_1\cdot w_1}\right)w_1$
      - 接下来的 normalization line 没有给出完整的 denominator.
    - 我建议推迟 normalization，直到最后。
      - 先 construct 一个 orthogonal basis，通过 subtracting parallel components.
      - 然后 normalize 所有这些 vectors.
      - 这个 projection calculation 并不要求前面的 preceding vector 具有 unit length.
      - 这避免了引入 square roots 贯穿整个 calculation。
      - 它在 numerical analysis 中处理 orthogonal polynomials.

- Linear Regression

  - 目标是从 linear algebra 的视角重新讲授第三章。
    - 解释为什么 linear algebra 能 clarifies linear regression.
    - 利用这个 application 来加深对 linear algebra.
    - 对于没有 statistics 背景的人来说，这一节的节奏较快。

  - Independent normal variables 与 orthonormal bases

    - Normal distributions 是以下领域的核心：statistics.

    - 先取 n 个 independent normal variables，其具有 mean zero 和 variance one.

    - Independence 使 joint density 成为以下各项的 product：各个 individual densities.
      - 黑板将 joint density 写为 $f(x_1,\ldots,x_n)=C\exp\left(-\frac{x_1^2+\cdots+x_n^2}{2}\right)$.
      - 这些 variables satisfy $X_i\sim N(0,1)$.

    - ![标准正态变量的联合密度](images/shot_00_44_24.png)

    - 这个 joint density depends on 其 length，后者是 vector，由以下对象构成：variables.
      - 这允许 change 到一个 orthonormal basis.
      - 在新的 coordinates 中，squared length 又是 sum of the squares，其对象是 components.

    - 联合密度的指数依赖于 squared norm。正交换基保持 $x_1^2+x_2^2=y_1^2+y_2^2$，因此指数中的 $-\lVert x\rVert^2/2$ 保持不变。

    - Two-variable example
      - Choose 这些 normalized basis vectors $\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}$ 和 $\frac1{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}$.
      - 这个 squared-length expression 变为：
        - $\left(\frac{x+y}{\sqrt2}\right)^2+\left(\frac{x-y}{\sqrt2}\right)^2$
      - Rewrite 这个 density，使用新的 coordinates.
      - Factor 它，得到 densities，对应于 normalized sum 和 normalized difference.
      - 这些新的 variables 是 independent normal variables.

    - ![正交归一的和差坐标](images/shot_00_45_47.png)

    - 这就是核心的 geometric idea，它是 multivariate normal calculations 在此处所依据的思想。
      - density 涉及 length.
      - orthogonal change of coordinates preserves 相关的 structure，并给出新的 independent normal coordinates.

  - Estimating variance，通过 removing the mean

    - 假设这些 normal observations 有一个 unknown common mean 和 unknown variance.

    - 熟悉的 variance estimate 涉及 deviations，相对于这个 sample mean，以及 division，除以 n minus one.
      - 相关的 sum of squares 具有一个 chi-square distribution，在适当的 variance scaling.

    - Geometric interpretation
      - 考虑这条 line spanned，由这个 vector of ones.
      - 找出这个 vector，它在那条 line closest，相对于这个 observation vector.
      - Remove 它，并考察这个 length，属于这个 remaining vector.
      - 计算 sample variance 时用残差的平方长度，再除以 $n-1$。

    - 样本方差 $S^2$ 等于残差向量 $X-\bar X\mathbf 1$ 的 squared norm 除以 $n-1$，即 $S^2=\sum_i(X_i-\bar X)^2/(n-1)$。

    - Choose 一个 orthonormal basis，adapted to 这个 line of constant vectors.
      - 这个 first basis vector 是 $k=\frac{1}{\sqrt n}(1,\ldots,1)^T$.
      - 其余的 basis vectors 是 $v_2,\ldots,v_n$.
      - 它们的具体 values 并不重要；这个 basis 可以被 constructed.

    - 令 $k=(1,\ldots,1)^T/\sqrt n$。样本向量在 $k$ 方向的坐标是 $X\cdot k=\sqrt n\,\bar X$，因此再除以 $\sqrt n$ 得到 sample mean。

    - Write the observation vector 在新的 new basis.
      - 这个 first coordinate 是 proportional to 这个 sample mean.
      - 把与第一个 basis vector 的点积除以 $\sqrt n$，就得到 sample mean。
      - Subtracting the fitted constant vector removes 这个 first component.

    - 剩余的 squared length 是剩余的 sum of squares，其对应于剩余的 n minus one coordinates.
      - 它们是 independent normal variables，具有相同的 variance.
      - 它们的 means 是 zero，因为相应的 basis vectors 是 orthogonal 于这个 constant direction.

    - 去掉常数方向的分量后，残差向量的 squared norm 是 $Y_2^2+\cdots+Y_n^2$。

    - 当各残差坐标独立且服从 $N(0,\sigma^2)$ 时，标准化后的平方和 $(Y_2^2+\cdots+Y_n^2)/\sigma^2$ 服从 $\chi^2_{n-1}$。

    - Removing the mean 因此给出这个 chi-square calculation，具有 n minus one degrees of freedom.
      - 这个 mean depends on 这个 first coordinate.
      - 这个 variance estimate depends on 剩余的 coordinates.

    - ![残差平方和的分布标注](images/shot_00_51_08.png)

    - mean 和 variance estimate 是 independent，因为它们 depend on disjoint sets，其中的元素是 independent coordinates.

    - one degree of freedom 的 loss 来自于 estimating the mean，所用的是这些 data.

    - 一般方法如下：
      - 确定相关的 subspace.
      - 选择它的一组 basis。
      - Extend 这组 basis.
      - 使这组 basis orthonormal.
      - 研究所得的 coordinates.

  - Linear regression setup
    - Y 是一个 observed random vector，有 n 个 components.
    - X 是一个 known, fixed n by p matrix.
    - Beta 是一个 unknown, fixed p-dimensional parameter vector.
    - Epsilon 是一个 unknown, random n-dimensional error vector.
    - 这个 model 将 Y expresses 为 X applied to beta plus epsilon.
    - 目标是 find 这个 beta，使其给出 best fit，针对这些 data.
    - Straight-line fitting example
      - 这些 observations 是 points，其 coordinates 为 x_i and y_i。
      - Fit a line，带有一个 gradient 和一个 constant term.
      - 这个 response vector contains 这些 y observations.
      - 这个 parameter order 是 $\beta=(m,c)^T$.
      - Row $i$，属于这个 design matrix，是 $(x_i,1)$.
      - 这些 fitted responses 是这个 gradient times 每个 x observation plus 这个 constant term.
      - Subtract 这些 fitted responses，从这些 observed responses 中，以 obtain errors.
    - Linear regression 在 machine learning 和 data science.
      - Linear relationships 经常 occur。
      - Linearity 也可以 approximate 一个更 complicated 的 true relationship.

  - Maximum likelihood 作为一个 least-squares problem
    - Model the errors 为 independent normal variables.
    - 这个 error density depends on squared length，它属于这个 error vector.
      - Smaller error length gives 一个 larger density.
      - Maximizing the likelihood 因此意味着 means minimizing the length，它属于这个 difference，即 Y 与 X applied to beta.
    - ![最小二乘与正态密度](images/shot_00_56_27.png)
    - 这将这个 problem converts 为 linear algebra.

  - Orthogonal projection

    - Simple case: n 是 two，而 p 是 one.
      - X 是一个 vector.
      - Beta 是一个 scalar.
      - 可能的 fitted vectors form 一个 line.
      - Choose 这个 point，它在那条 line closest Y，通过 dropping a perpendicular.
      - ![到拟合直线的垂直投影](images/shot_00_57_29.png)

    - Choose one basis vector，沿着这条 line，以及 one perpendicular 它。
      - 这个 fitted vector uses 第一个 first coordinate.
      - 剩余的 error uses 第二个 second coordinate.

    - 在图示的二维坐标系中，拟合向量是 $X\hat\beta=(Y_1,0)^T$，垂直于拟合方向的残差是 $Y-X\hat\beta=(0,Y_2)^T$。

    - General case
      - Choosing beta 就是 chooses 一个 linear combination，其对象是这些 columns，它们属于 X。
      - Equivalently，它 chooses 一个 point，位于这个 image of X.
      - 将这个 image 称为 U。
      - Assume X 有 rank p.
        - 它的 columns 是 linearly independent.
        - 这避免了处理 redundant columns.
        - 这个 geometric idea 并不 depend on 这个 simplifying assumption.

    - Choose 一个 orthonormal basis adapted to U.
      - Take 一个 basis of U.
      - Extend 它到整个 n-dimensional space.
      - Apply Gram-Schmidt.
      - 这些 columns 属于 X，不能直接保持 unchanged 使用，因为它们不一定是 orthogonal.

    - 在这个 basis 中，Y 仍然有 independent normal coordinates.
      - 它的 means 在这个 new basis.
      - 每个 coordinate retains variance sigma squared.

    - matrix X 有一个 invertible p by p block，其后是 zero rows.
      - 前 p 个 basis vectors span 其 image.
      - fitted vector 有 p 个 freely selectable coordinates，其后是 n minus p zeros.
      - 选择其 first p coordinates，使之与 Y 的相应坐标一致。
      - estimator 通过将 inverse（针对该 p by p block）作用于这些 coordinates.

  - Truncation, padding by zeros，以及通常的 usual estimator
    - 令 Q 为这个 map，它 removing 最后 n minus p coordinates.
      - 它的 transpose pads 一个 p-dimensional vector，用 zeros.
    - 板书记录如下：
      - $X=\begin{pmatrix}A\\0\end{pmatrix}=Q^TA$
      - $Q=(I_p\;0)$
      - 这两个 column-block widths 是 $p$ 和 $n-p$.
      - “A followed by Q transpose”描述了这些 maps act 的 order。
    - 在 adapted coordinates 中，estimator 对 Y applies Q，然后 applies inverse，其中对象为 A。
    - 用 X 来 Rewrite 这个式子。
      - Insert 这个 transpose of A 及其 inverse.
      - Padding with zeros，然后 removing 那些 zeros，就是 identity.
      - 所得的 expression 是 inverse，其对象为 X transpose times X，随后是 X transpose，applied to Y。
    - Exam sanity check
      - 当 n equals p 时，选择 beta，使得这个 fitted vector 恰好 equals Y。
      - 这个 estimator 应当 reduce to 这个 inverse of X applied to Y。
      - 用这个 case 来检查这些 order of the factors.

  - Residual sum of squares
    - Linear regression projects Y orthogonally 到这个 image of X.
      - 这个 fitted vector 是这个 projection.
      - 这个 residual 是在 subtracting 它之后剩下的部分。
    - 这个 residual sum of squares measures 剩余的 error.
      - 它与 estimating the variance 的 errors.
      - Minimizing 它也会 maximizes 这个 normal-error likelihood.
    - 在这个 adapted orthonormal basis 中，它是最后 sum of squares 个 n minus p coordinates.
      - 这些 coordinates 具有 mean zero.
      - 它们是 independent.
      - 它们具有 variance sigma squared.
    - 它的 distribution 是 sigma squared times 一个 chi-square distribution，其具有 n minus p degrees of freedom.
    - 它是 independent 于这个 parameter estimator.
      - 这个 parameter estimator uses 前 first p coordinates.
      - 这个 residual variance estimate uses 剩余的 coordinates.
      - Functions，其来自这些 disjoint sets，其中包含 independent variables，是 independent.
    - Estimating a common mean 是这个 special case，其中 X 是这个 vector of ones，而 beta 是一个 single scalar.

  - Gauss-Markov theorem
    - 这个 least-squares estimator 是 best linear unbiased estimator，在 variance comparison 中，该 comparison 由以下内容 stated：theorem.
    - 对于另一个 linear unbiased estimator，黑板上给出：
      - $\operatorname{Var}(t^T\hat\beta)\leq\operatorname{Var}(t^T\tilde\beta)$
      - $\tilde\beta=CY$
      - $\hat\beta=DY$
      - $C=D+C'$
    - ![残差分布与估计量方差比较](images/shot_01_09_28.png)
    - Geometric interpretation
      - 这个 least-squares estimator uses 这些 coordinates，它们 containing information about beta.
      - Unbiasedness fixes 这些 coordinates 必须如何被 used。
      - 一个不同的 linear unbiased estimator 还可以 use 其余的 noise coordinates.
      - 那个额外的 contribution adds variance，而不 adding information about beta.
    - 在这个 proof, decomposing C 为 D plus 一个额外的 map isolates 这个额外的 noise contribution.

  - Hypothesis testing：nested models

    - Compare 一个 stripped-down model 与一个 model，其中 containing extra parameters.
      - 这个 null hypothesis 表示，这些 extra columns 是 unnecessary。
      - 这个 alternative 询问，这些 additional parameters 是否有用。
      - X naught 是一个 n by p-zero matrix.
      - X 是一个 n by p matrix.
      - column space（属于 X naught）是 contained in 这个 column space（属于 X）。

    - Example
      - Compare 一个 line through the origin 与一个 model，后者还 includes 一个 constant term.
      - 询问：允许这个 translation 是否 improves 这个 fit.

    - Compare 这些 residual sums of squares.
      - $RSS_0=\|Y-X_0\hat\beta_0\|^2$
      - $RSS=\|Y-X\hat\beta\|^2$
      - 黑板上随后给出了这个 ratio:
        - $\frac{RSS_0-RSS}{RSS}$

    - 这个 statistic 应当 increase，当 alternative model 给出更大的 reduction in error.
      - 这个 numerator measures 该 reduction。
      - 这个 denominator 使用 residual error，在该 larger model.

    - Choose 一个 basis，使其 adapted to 这些 nested column spaces.
      - 先取一个 basis，属于该 null-model space.
      - Extend 它到该 larger model space.
      - Extend 它到整个 observation space.
      - 使这个 basis orthonormal.

    - 在这些 coordinates:
      - reduction in residual sum of squares 使用这些 coordinates，它们由以下模型新增：larger model.
      - larger model 的 residual sum of squares 使用这些 coordinates，它们位于以下空间之外：model space.
      - 这些 sums 是 independent 的，因为它们使用 disjoint sets，其中的元素是 independent coordinates.
      - 它们的 degrees of freedom 由相应的以下各组的大小决定：coordinate groups.

- Endomorphisms 与 Jordan Normal Form

  - 目标是找到一个 basis，在其中，一个 map 从一个 space 到它自身时尽可能简单。
    - Diagonal matrices 是理想的 example.
      - 每个 basis vector 被 scaled，而不与其他的 mixed。
      - Inverting the map means dividing，除以对应的 scaling，在每个 basis vector.
      - 所展示的 inverse example 有 diagonal entries one, a half，以及 a quarter.
    - 并非 every endomorphism 都有一个 diagonal form，在某个 basis.

  - Eigenbases 与 invariant subspaces
    - 作为引入的example将一个 vector（其 coordinates 为 x 和 y）映射为一个 vector，其两个 coordinates 均为 x 加 y。
      - 它的 image 位于一条 line 上，其 direction one, one.
      - 在这组 basis 下，其 directions one, one 和 one，负 one:
        - One direction 被 doubled.
        - 另一个则被 sent to zero.
    - ![全一矩阵的作用与特征方向](images/shot_01_18_45.png)
    - 这就 decomposes 了 plane，得到两条 invariant lines.
      - 一个 invariant subspace 是这样一个 subspace：该 map sends into itself.
      - 将一条 line 映射到 origin，仍然是将它映入自身。

    - Decomposition 是一种基本的 mathematical strategy.
      - 将复杂对象拆成较小的部分。
      - 独立理解每个部分。
      - 把这些 local descriptions 组合起来，形成对整体的理解。
    - Prime factorization 就是一个类比。
      - Integers 被 decomposed 成 factors，这些因子不能再被 factored。
      - 我认为，研究 endomorphisms 却不考虑 invariant subspaces，就像研究 number theory 却不考虑 primes.
    - 一个 decomposition，其各部分为 invariant subspaces，会给出一个 block-diagonal matrix.
      - 每个 block 描述的是该映射的 restriction，所限范围为 one subspace.
      - Zeros 位于各个 blocks 之间，表示该 map 不会移动 vectors 使其跨越不同部分。
    - ![块对角矩阵示意](images/shot_01_20_24.png)

    - Representation theory 也广泛使用这一思想。
    - 目标是 decompose 这个 space，使其成为若干 invariant pieces，在这些部分上，该 map 更简单。

  - Jordan blocks over complex numbers
    - 从这里开始，vector spaces 是 over complex numbers.
    - Jordan normal form 给出一个 basis，其中有 blocks $J_m(\lambda)$ 和 zeros，位于它们之间。
      - 一个 block $J_m(\lambda)$ 有 eigenvalue，位于 diagonal，以及 ones，位于它的紧上方。
      - 黑板上明确指出，$J_m(\lambda)$ 有：
        - $1$，位于 immediately upper diagonal.
        - $\lambda$，位于 main diagonal.
        - $0$，位于其他位置。
    - 每个 block 都是 scaling plus 一个 nilpotent part.
      - 将 diagonal scaling 与 upper-diagonal matrix J 进行 Separate。
    - ![Jordan 块与标量、幂零部分](images/shot_01_22_18.png)

    - J shifts the coordinates 向前，并 appends 一个 zero.
      - 对它 Applying 两次会再次 shifts，并 appends 两个 zeros.
      - 对它 Applying m 次会给出 zero matrix，对于一个 block，其 size 为 m。
      - 这就是它 means，即 J 是 nilpotent.

  - Computing 借助一个 Jordan block

    - Large powers
      - 对于这个 size-two example，其 nilpotent part 是：
        - $J=\begin{pmatrix}0&1\\0&0\end{pmatrix}$
      - 黑板上写着：
        - $J^2=0$
      - 将 binomial theorem 应用于 thousandth power of scaling plus J。
        - 这两个 terms commute.
        - Terms 中 containing 其 second or higher powers of J 的那些 vanish.
      - 这个 surviving expression 是：
        - $(\lambda I+J)^{1000}=\lambda^{1000}I+1000\lambda^{999}J$
      - 它的 matrix 是 $\begin{pmatrix}\lambda^{1000}&1000\lambda^{999}\\0&\lambda^{1000}\end{pmatrix}$.

    - Inverses
      - 对这个进行 Rewrite：inverse，使其采用一种 geometric-series form.
      - Nilpotence 使所有 sufficiently high 的 terms vanish.
      - 等比展开的零次项是单位矩阵 $I$。
      - 若 $J^m=0$ 且 $\lambda\ne0$，则 $(\lambda I+J)^{-1}=\lambda^{-1}\sum_{j=0}^{m-1}(-J/\lambda)^j$。求和从 $j=0$ 开始，因此括号内第一项是单位矩阵 $I$。
      - 二阶 Jordan block 的逆矩阵是 $\begin{pmatrix}\lambda^{-1}&-\lambda^{-2}\\0&\lambda^{-1}\end{pmatrix}$。
      - 同一 method 也适用于更大的 Jordan blocks，但有更多 terms.
      - Jordan block 可逆当且仅当 $\lambda\ne0$。

  - Eigenspaces 作为 kernels

    - 将这个进行 Define：eigenspace，针对一个 eigenvalue，将其定义为这个 kernel of A minus 那个 eigenvalue times the identity.
      - Kernels 是 intrinsic 于这个 linear map.
      - 它们便于进行 manipulate.

    - ![特征空间的核表达式](images/shot_01_26_56.png)

    - 这个 squared-map example factors 相关的 polynomial，在 complex numbers.
      - 将这个进行 Write：candidate eigenvalue，写成一个 square.
      - Factor 这个 map polynomial，成为对应的两个 linear factors.
      - 两个因子都是 $A$ 的多项式，所以可交换。
      - 当 $\mu\ne0$ 时，$\ker(A^2-\mu^2I)=\ker(A-\mu I)\oplus\ker(A+\mu I)$。两侧特征空间的向量之和可属于 $A^2$ 的特征空间，且未必是 $A$ 的 eigenvector。

    - ![平方映射与线性因式](images/shot_01_28_08.png)

    - 当 $\lambda=\mu^2$ 时，$A^2-\lambda I=(A-\mu I)(A+\mu I)$。若 $Av=\mu v$ 或 $Av=-\mu v$，对 $v$ 再施加一次 $A$ 都得到 $A^2v=\lambda v$。

    - 这些 complex numbers 很重要，因为 polynomials factor 成 linear factors.
      - Eigenvalue questions 关心的是 map 在哪里像 scaling.
      - 一个 algebraically closed field 使这些 polynomial arguments 能通过以下形式来 expressed：linear factors.

  - Existence of an eigenvector

    - 对于一个 endomorphism，它作用于一个 nonzero finite-dimensional complex vector space，choose 一个 nonzero vector w。

    - 这一存在性结论适用于非零有限维复向量空间上的 endomorphism。证明从 $w,Aw,\ldots,A^nw$ 的线性相关性出发，并使用复多项式可以分解为线性因子。

    - Consider w 及其 successive images，一直到 nth power of A。
      - 这些是 n plus one vectors，位于一个 n-dimensional space.
      - 它们是 linearly dependent.
      - 一个 nonzero polynomial in A 因此 sends w to zero.

    - 黑板上的 example 是：
      - $(A^2+2A+I)w=0$
      - $(A+I)^2w=0$

    - Factor 这个 polynomial 为 linear factors，在 complex numbers.
      - 将这些 factors 看作一个 sequence，其中包含 composed linear maps.
      - 这个 sequence 以一个 nonzero vector 开始，并结束于 zero.
      - 在某个阶段，一个 factor 将一个 nonzero vector sends 到 zero.
      - 那个 factor 有一个 nontrivial kernel，从而给出一个 eigenvector，属于 A。

    - 比起 determinant proof.
      - 这个 standard proof takes determinant，其对象是 A minus 一个 variable times 这个 identity.
      - 一个 root 使这个 matrix singular，并给出一个 eigenvector.
      - 我认为这把复杂的 structure 隐藏在这个 determinant.
      - 我想推迟讨论 determinants，直到这个 theory 提供一个更 intuitive 的 definition，其中包括它们的 relation，所关联的是 volume.

  - Kernels 与 images 作为 invariant subspaces
    - 所展示的example不具有 eigenbasis.
      - 这个 nilpotent map 的 eigenvalue 是 $0$，对应的 eigenvectors 是 $\ker A$ 中的非零向量。
      - 它的 square 为 zero.
    - Kernels 与 images 是自然的 invariant subspaces.
      - A 将其 kernel 映到 zero.
      - A 将其 image 映入其 image 所对应的 square，后者包含于其 image.
      - Rank-nullity 表明，kernel 的维数与 image dimensions add 得到 dimension，对应于整个 space.
      - 它们未必给出一个 decomposition，因为它们可能 overlap.
    - 对于所展示的 matrix $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$:
      - $\ker A$ 与 $\operatorname{Im}A$ 均由以下 vectors 组成，其 form $(x,0)^{\mathsf T}$.
      - $\ker A^2$ 由以下 vectors 组成，其 form $(x,y)^{\mathsf T}$.
      - $\operatorname{Im}A^2$ 是 zero subspace.
    - ![多项式示例与幂零映射的核、像](images/shot_01_34_27.png)
    - Passing to powers 可以消除这种 overlap.

  - Stabilization 与 decomposition

    - images 对于 successive powers form 一个 decreasing sequence，其成员是 subspaces.

    - kernels 对于 successive powers form 一个 increasing sequence.
      - 如果 A sends a vector to zero，它的 higher powers 也如此。
      - 相同的 implication holds 于每个 successive pair of powers.

    - 若 $A^kv=0$，则 $A^{k+1}v=A(A^kv)=0$。因此 $\ker A\subseteq\ker A^2\subseteq\cdots$。

    - image dimensions 不能无限地 decrease。
      - 它们是 integers，介于 zero 和 n 之间。
      - 最终，two successive image dimensions agree。
      - 因为这些 images 是 nested, equal dimensions imply equal subspaces.

    - 黑板上说明，there is $k$ such that:
      - $\operatorname{Im}(A^k)=\operatorname{Im}(A^{k+1})=A(\operatorname{Im}(A^k))$
      - 它还写出了 equality 与 $A^k(\operatorname{Im}(A^k))$.

    - A restricts 为一个 isomorphism，在该 stabilized image.
      - 它是 surjective，从该 space 到其自身。
      - Finite dimensionality 使它成为 invertible.
      - 任何 power，对于这个 restriction，也都是 invertible.

    - 该 stabilized image 因此具有 trivial intersection，与该 kernel，其对应于该 corresponding power.
      - 该 power 不能 send 一个 nonzero vector，它位于该 stabilized image，到 zero.
      - Rank-nullity 给出所需的 dimension sum.
      - 这两个 subspaces 都是 invariant.
      - 它们一起 decompose 整个 whole space.

    - Size-three nilpotent example
      - 这些 successive images 具有 coordinate forms “x, y, zero,”，然后是 “x, zero, zero,”，然后是 zero vector.
      - 这些 successive kernels 具有 forms “x, zero, zero,”，然后是 “x, y, zero,”，然后是整个 three-dimensional space.
      - Stabilization 在 three 时发生。

    - ![三阶幂零块各次幂的像与核](images/shot_01_39_08.png)

  - Generalized eigenspaces
    - 这个 decomposition 对于 identity.
      - 它的 kernel 是 trivial.
      - 它的 image 是整个 entire space.
    - zero map 把整个空间送到零，因此 $\operatorname{im} A=\{0\}$，而 $\ker A=V$。
    - 一个有用的 application 是针对一个 map，它有一个 nontrivial kernel.
      - Every complex endomorphism 在此讨论的每个都有一个 eigenvalue.
      - Subtract 那个 eigenvalue times the identity.
      - 将 stabilized kernel-image decomposition Apply 于所得的 map.
    - Subtracting 一个 scalar multiple of the identity 不会 change 哪些 subspaces 是 invariant.
      - Scalar multiples，其中的 vectors 在一个 subspace 中，仍 remain 在其中。
      - Sums and differences，其中的 vectors 在其中，仍 remain 在其中。
    - Set 到一旁，所得的 generalized eigenspace.
      - 它有 dimension at least one.
      - 剩下的 image 是一个 invariant subspace.
      - Restrict A 到那个剩下的 subspace，然后 repeat。
    - 这个 process 会 terminates，因为这个 space 是 finite-dimensional.
      - 这个 space decomposes 为 generalized eigenspaces.
      - 在每个 piece 上，A minus 相应的 eigenvalue times the identity 是 nilpotent.
    - ![移位映射与广义特征空间分解](images/shot_01_43_07.png)

  - Constructing Jordan blocks 与 proving uniqueness
    - 在以下对象上 Work：one generalized eigenspace.
      - Assume 它的 eigenvalue 是 zero，以 simplify 讨论。
      - 一个 space，例如这个 kernel，它对应于这个 third power，可以 contain more than one Jordan block.
    - 详细的 construction 很繁琐，这里予以省略。
      - 在每个 block 中，第一个 first vector lies in 这个 kernel of A.
      - 第二个 lies in 这个 kernel of the square，但不在这个 kernel of A.
      - 第三个 lies in 这个 kernel of the cube，但不在这个 kernel of the square.
      - Choose 以下对象：vectors，从这些 nested kernels 的新增部分中选取，并 extend bases，以 build 这些 chains.
      - 我可以推荐提供完整 proof.
    - Kernel dimensions determine 这个 number of blocks.
      - 这个 number，其所计数的是 blocks of size at least $k$，是这个 number，其所计数的是 new directions，它们 appearing 在这个阶段，属于这个 kernel sequence.
      - 黑板上对 Jordan blocks 的 count 是：
        - $=\dim\ker(A^k)-\dim\ker(A^{k-1})$
    - 这些 counts determine 这些 block sizes.
      - 对 blocks 按每个 exact size 所作的 Counts，以及对 blocks 按至少每个 size 所作的 counts，determine one 另一个。
      - 这些 kernel dimensions 是 intrinsic properties，属于这个 map.
      - 这 gives uniqueness，属于 Jordan normal form.

  - Jordan forms，对应于 related maps
    - 讨论首先询问 Jordan normal form，对应于这个 transpose.
      - 转置保持 Jordan block 的阶数和 eigenvalues。复共轭也保持各阶数，同时把 eigenvalues 换成其复共轭。
    - Conjugation
      - Compare dimensions，对应于 kernels，对应于 powers，在 conjugating the matrix 和 eigenvalue.
      - 这些 block sizes 被 preserved.
      - 每个 eigenvalue 被 replaced by 它的 complex conjugate.
    - Inversion
      - Compare 相应的 kernel dimensions，对于这个 inverse map.
      - 这些 block sizes 被 preserved.
      - 每个 eigenvalue 被 replaced by 它的 reciprocal.
    - 方法是 recover block structure，通过 kernel dimensions，而不是 manipulate 一个复杂的 matrix directly。

- Applications of Jordan Normal Form

  - Jordan normal form 将 endomorphism 问题转为关于 simpler 的 invariant pieces.
    - Study 其 restriction 到每个 piece。
    - Combine 所得的描述，以理解整个 map.
    - 这些 blocks 由以下部分组成：scaling 加上一个 nilpotent part.

  - Minimal polynomials
    - 每个 invariant subspace 都有一个 restricted map 以及它自身的 minimal polynomial.
    - 一个 polynomial annihilating 整个 whole space 的多项式必须 annihilate every invariant piece.
      - 因此，它必须是一个 multiple，以每个 restricted minimal polynomial.
    - minimal polynomial 在 whole space 上是 least common multiple，取自这些 restricted minimal polynomials.
    - 在一个 generalized eigenspace 上，相关的 factor 是一个 power，其底数为 linear eigenvalue factor.
      - exponent 由以下阶段决定：kernel sequence stabilizes.
      - 在前一个阶段，kernel 更小，因此该 lower power 不能 annihilate 整个部分。
    - 对于 powers，其底数为 linear factors，least common multiple 取 largest exponent for each distinct factor.
    - Example
      - $V=\ker A^3\oplus\ker(A-I)^4$
      - 这两个部分分别标记为 $x^3$ 和 $(x-1)^4$.
      - whole-space minimal polynomial 标记为 $x^3(x-1)^4$.
    - ![不变子空间分解与最小多项式](images/shot_01_53_39.png)

    - Diagonalization 成立的条件是 minimal polynomial 具有 distinct linear factors.
      - Every restricted factor 此时具有 exponent at most one.
      - generalized eigenspaces 就是 ordinary eigenspaces.
      - map 是 diagonalizable.

  - Cayley-Hamilton
    - 在每个 Jordan block 上，characteristic polynomial equals minimal polynomial.
    - characteristic polynomial 在整个 map 上是各 product 的 characteristic polynomials，其中各项来自这些 blocks.
      - 在所讨论的 eigenvalue example 中，exponent 是 five，因为它是对应的 sum 的 block sizes.
    - minimal polynomial 在整个 map 上是各 least common multiple 的 block minimal polynomials.
    - 这个 product 是那个 multiple 的 least common multiple.
      - characteristic polynomial 因此是 multiple 的 minimal polynomial.
      - Substituting the map 到它的 characteristic polynomial 中 gives zero.
    - 同一 eigenvalue $\lambda$ 的两个 Jordan blocks 若总阶数为 $5$，它们对 characteristic polynomial 的贡献就是 $(x-\lambda)^5$。Cayley–Hamilton 定理给出 $p_A(A)=0$。

  - Trace
    - 前面的 theory 尚未用到 trace 或 determinants.
    - Define trace additively 跨各个 invariant pieces.
      - 它们的 blocks partition 这个 main diagonal.
      - 在一个 Jordan block 上，将 trace define 为 block size times 它的 eigenvalue.
    - 一般而言，将 trace define 为 sum，其中的各个 eigenvalues 按照 algebraic multiplicity.
    - ![迹的分块求和与特征值求和](images/shot_01_57_07.png)

    - 我认为这比从以下内容开始更自然：sum of diagonal entries.
      - 这个 definition 是 intrinsic 于这个 map，并且是 basis independent.
      - 它 agrees with 那个 diagonal-entry definition，在 Jordan normal form.
      - Invariance，针对 diagonal sum 在 change of basis 下，随后 shows 这些 definitions coincide。
    - 我没有同样令人满意的 geometric explanation 来解释 trace.

  - Determinant
    - Define determinant multiplicatively，跨越各个 invariant pieces.
      - 在一个 Jordan block 上，使用这个 eigenvalue raised to 这个 block size.
      - 一般而言，取这些 product 的 eigenvalues, counting each occurrence 在这个 diagonal.
    - 这是 intrinsic 于这个 linear map 且是 basis independent.
    - 它 agrees with permutation-sum 或 Laplace-formula definitions.
      - 这些 formulas 是 invariant 在 change of basis.
      - 在 Jordan normal form 中，它们给出相同的 product.

  - Determinant 与 volume
    - 一个 basis 是一个 set，包含 axes.
    - 对于一个 diagonalizable map，选择 axes，使这个 map 沿这些轴仅 scales.
      - 在这个 example 中，三个 directions 分别被 scaled，对应的倍数为 one、two 和 three。
      - Multiplying 这些值会得到一个 volume scaling factor，其值为 six。
      - 这就是 product，其因子为这些 eigenvalues.
    - ![三个方向上的对角缩放](images/shot_02_00_35.png)

    - 一个 Jordan block 的额外部分产生 shearing.
      - Shears translate parallel slices，且不会 affect area.
      - ![剪切前后的方向变化](images/shot_02_00_55.png)
      - 这个 scaling 在相关 direction 上仍是该 eigenvalue.
    - ![二维剪切矩阵与方向示意](images/shot_02_00_53.png)

    - 这个 volume scaling 是由这些 scalings 构成的，它们来自 n 个 independent directions.
    - Decomposition 为 invariant pieces 使 trace, determinant 和 minimal polynomials 能通过简单的 local calculations.

- 后续讲座
  - 这场线性代数讲座另有第二部分。
  - 还宣布了一场“group training modules talk”。
    - 地点在这里，时间是“Friday in a week and a bit's time.”
    - 它于 8 p.m. 开始。

---


## 原文

> [!quote]- 原文
> # Linear Algebra Through Bases, Degrees of Freedom, and Invariant Subspaces
>
> - Talk scope and follow-up
>   - This is the first of two talks about the second year linear algebra course.
>     - I want to motivate the course, explain high-level intuitions, and focus on its hardest parts.
>     - A central theme is that linear algebra is useful throughout maths.
>   - Today's application is statistics and linear regression, approached differently from the second year course.
>   - Talk two is on Monday at 7:30 in here.
>     - It will cover numerical analysis methods and applications of linear algebra.
>     - It will also discuss dual spaces in more detail.
>   - I want to improve my speaking, talks, and teaching.
>     - I will post a feedback form to the Facebook event after this.
>     - Please suggest things I could do better, changes I could make, and topics you would like in the second talk.
>     - Please also say what you found helpful so I know what to do more of next time.
>
> - Intuition and Apologies in Advance for My Handwriting
>
>   - This chapter gives a high-level overview of the course.
>     - Why linear algebra exists.
>     - Its most important intuitions and results.
>     - How to think about the objects it studies.
>
>   - Vector spaces and linear maps
>     - A vector space is something in which you can add things and scale them.
>     - A linear map is a map between vector spaces that preserves addition and scaling.
>       - These are the natural functions to study when addition and scaling are the available structure.
>     - These objects occur throughout maths.
>       - Mechanics
>         - Positions in a plane can be represented by x and y coordinates.
>         - The resultant force is the vector addition of the forces.
>       - Geometry
>         - Rotations, reflections, and scaling are examples of linear maps.
>         - These examples live in real coordinate spaces.
>       - Calculus
>         - Differentiation approximates a function by a linear map.
>         - In one dimension, drawing a tangent line describes the local change of the function by a straight line.
>         - ![用切线近似一元函数在一点附近的变化（据讲解重绘）](images/redraw-shot_00_03_48.png)
>
>     - At a high level, the course studies linear maps in different contexts.
>       - Maps between different vector spaces.
>       - Maps from a vector space to itself.
>       - Bilinear forms.
>       - Maps involving dual spaces.
>     - The purpose of abstraction is to isolate ideas that recur throughout maths.
>       - Study those ideas and build intuition and a toolkit.
>       - Apply that understanding whenever the same structure appears in an unfamiliar setting.
>     - When learning a new area of maths, ask what its important definitions are and why they have been introduced.
>
>   - Degrees of freedom
>     - The fundamental intuition behind vector spaces is having things that can vary independently.
>     - A point in the plane has two independently varying components.
>     - Addition and scaling let us describe points using chosen vectors while varying their contributions independently.
>     - ![平面中的两个方向](images/shot_00_06_55.png)
>
>     - Think of linear algebra whenever a problem involves degrees of freedom or independently varying quantities.
>     - Linear equations illustrate how constraints affect degrees of freedom.
>       - Three real variables x, y, and z initially have three degrees of freedom.
>       - Setting y to zero removes one degree of freedom.
>       - Setting z to zero removes another, leaving one.
>       - A further constraint implied by the previous constraints changes nothing.
>         - The board's third constraint, referred to as “this,” is $y+z=0$.
>         - The preceding constraints are $y=0$ and $z=0$.
>       - Each added linear constraint either removes one degree of freedom or does nothing.
>     - ![三个变量与三条约束](images/shot_00_08_12.png)
>       - ```mermaid
>         flowchart TD
>         A["添加一个线性约束"] --> B{"约束是否带来新的限制？"}
>         B -->|"是"| C["减少一个自由度"]
>         B -->|"已由原有约束蕴含"| D["自由度不变"]
>         ```
>
>   - Rank-nullity
>     - Rank-nullity formalizes the intuition about degrees of freedom and constraints.
>
>     - The dimension of the initial space is the nullity plus the rank.
>       - Nullity is the dimension of the kernel: the vectors sent to zero.
>       - Rank is the dimension of the image.
>       - The degrees of freedom in the initial space, minus those lost in the kernel, give the degrees of freedom in the image.
>     - ![秩—零化度定理](images/shot_00_08_58.png)
>
>     - I think of rank-nullity as an intuition pump.
>       - It turns a fuzzy intuition about independent constraints into a formal result usable in problems.
>       - Use it when thinking about degrees of freedom and constraints.
>
>   - Finite-dimensional vector spaces
>     - This course studies spaces with finitely many degrees of freedom.
>       - Finite-dimensional spaces are easier to handle than infinite-dimensional spaces.
>       - A finite basis gives finitely many independently varying components.
>     - For a linear map between finite-dimensional spaces, any two of the following imply that it is an isomorphism.
>       - It is injective.
>       - It is surjective.
>       - Its input and output spaces have the same dimension.
>     - ![同构判定的三个条件](images/shot_00_11_04.png)
>
>     - This resembles the corresponding result for finite sets.
>       - An injective map between finite sets of the same size is a bijection.
>       - Any two of injectivity, surjectivity, and equal size give the third.
>     - Exam strategy
>       - Study typical questions, recurring wording, and common things you are asked to prove.
>       - When asked to prove that a map is an isomorphism, immediately ask which two of these three properties are easiest to establish.
>
>   - Bases as a lens
>
>     - A basis is a set of vectors such that every vector can be written uniquely as a linear combination of them.
>
>     - Bases turn an abstract n-dimensional vector space into n independently varying numbers.
>       - Choose n things that vary independently.
>       - Give each contribution a numerical coordinate.
>
>     - When learning maths, distinguish the complicated objects from the tools that make them manageable.
>       - Abstract vector spaces are hard to think about.
>       - A basis makes them accessible through numbers.
>
>     - Three perspectives on linear algebra
>       - Use a single standard Cartesian basis.
>         - Vectors become columns of numbers.
>         - Linear maps become matrices.
>         - This is useful for computation.
>         - I think it is deeply limiting as a general perspective.
>           - It builds the chosen lens into how objects are described.
>           - It can obscure the underlying basis-free structure.
>           - Conjugating a matrix changes the basis, not the underlying linear map.
>           - Definitions such as a determinant as a sum over permutations or a trace as a sum of diagonal entries can hide that structure.
>       - Work entirely abstractly.
>         - Treat linear maps as functions.
>         - Study kernels, images, and diagrams without choosing bases.
>         - This makes basis independence apparent.
>         - It is also limiting because abstract objects can be hard to think about.
>       - Choose a basis that fits the problem.
>         - Identify the structures that matter.
>           - Subspaces.
>           - Particular maps.
>           - Inner products.
>         - Choose a lens that makes those structures simple.
>         - From this perspective, the course is about choosing the right basis in different settings.
>       - ```mermaid
>         flowchart TD
>         A["阅读问题"] --> B["识别关心的结构"]
>         B --> C["子空间"]
>         B --> D["特定映射"]
>         B --> E["内积"]
>         C --> F["选择与该结构相适应的基"]
>         D --> F
>         E --> F
>         F --> G["通过合适的坐标理解问题"]
>         ```
>
>   - Steinitz exchange lemma
>     - Given a linearly independent set A of size k and a spanning set B, remove k vectors from B and replace them with A while retaining a spanning set.
>     - Consider a spanning set in three-dimensional coordinate space.
>       - It then replaces two indicated vectors with “1, 1, 1” and “1, 1, 2.”
>       - In a Steinitz exchange, the vectors removed can depend on the spanning set and the vectors inserted.
>     - The most useful interpretation is that any basis of a subspace can be extended to a basis of the entire space.
>       - For a line in a plane, take a vector on the line and add a vector off it.
>       - For a plane in three dimensions, take a basis of the plane and add a third vector, for example one orthogonal to the plane.
>     - This makes subspaces look like coordinate subspaces.
>       - A plane in three dimensions can become the x-y plane in a suitable basis.
>       - For nested subspaces, repeatedly extend the basis.
>         - Start with a basis of the smallest subspace.
>         - Extend it to the next subspace.
>         - Continue through the nested sequence.
>       - ```mermaid
>         flowchart TD
>         A["选择最小子空间的基"] --> B["扩充为下一层子空间的基"]
>         B --> C["沿嵌套子空间继续扩充"]
>         C --> D["得到与各层子空间相适应的基"]
>         D --> E["各层子空间中的向量坐标为若干数后接零"]
>         ```
>       - Vectors in each subspace then look like a sequence of coordinates followed by zeros.
>
>   - Dimension of the sum of two subspaces
>     - Consider two subspaces U and W, such as two planes in three dimensions meeting in a line.
>     - Their sum consists of sums of a vector from one subspace and a vector from the other.
>     - Choose a basis adapted to their intersection.
>       - Start with a basis of the intersection.
>       - Extend it to a basis of U.
>       - Extend it separately to a basis of W.
>       - Join the intersection basis and the two sets of added vectors to obtain a basis of the sum.
>     - The board uses $V,W$ and states:
>       - $\dim(V+W)=\dim V+\dim W-\dim(V\cap W)$
>       - The dimension of the sum is counted as $a+b+c$.
>       - The dimensions of the two subspaces are $a+b$ and $a+c$.
>       - Subtract the intersection dimension $a$.
>     - ![子空间和的维数公式](images/shot_00_23_41.png)
>
>   - Bases adapted to a linear map
>     - The kernel is a natural subspace to consider when studying a linear map.
>       - Choose a basis of the kernel.
>       - Extend it to a basis of the domain.
>       - The kernel basis vectors go to zero.
>       - The images of the added vectors provide the image coordinates.
>     - This gives rank-nullity directly.
>
>   - Canonical forms as theorems about choosing bases
>
>     - Maps between different vector spaces
>       - Choose bases so that the matrix has an identity block and zeros elsewhere.
>       - The board writes:
>         - $\begin{pmatrix}I_r&0\\0&0\end{pmatrix}$
>       - For rank two, the example is:
>         - $\begin{pmatrix}1\\2\\3\end{pmatrix}\mapsto\begin{pmatrix}1\\2\\0\end{pmatrix}$
>       - The map becomes a truncation or a padding-by-zeros operation.
>       - The proof starts with a basis of the kernel and extends it.
>
>     - ![一般线性映射的秩标准形](images/shot_00_26_06.png)
>
>     - Endomorphisms
>       - An endomorphism is a linear map from a space to itself.
>       - The same basis must be used for the input and output space, so there is less freedom.
>       - Jordan normal form gives blocks along the diagonal with zeros between them.
>       - A later chapter explains these blocks and their significance.
>
>     - Bilinear forms
>       - A bilinear form takes two vector inputs, is linear in each argument, and returns a real number.
>       - Separate choices of bases give substantial freedom to simplify its matrix.
>       - A matrix representing a bilinear form is fundamentally different from a matrix representing an endomorphism.
>         - Their change-of-basis rules differ.
>         - Taking eigenvalues, diagonalizing as an endomorphism, or putting the matrix into Jordan normal form does not treat the bilinear-form structure correctly.
>         - In the example discussed, doubling every basis element makes the bilinear-form matrix shrink by a factor of four, while the endomorphism matrix does not change.
>
>     - Symmetric bilinear forms on one space
>       - Sylvester's law of inertia gives the relevant standard form.
>       - The form has domain $V\times V\to\mathbb R$.
>       - The board's standard form is $\operatorname{diag}(I_p,-I_q,0)$.
>       - This is different from Jordan normal form.
>       - I will discuss it further in part two.
>
>     - These theorems identify bases that respect the structure of the corresponding objects.
>
>     - ![四类对象的标准形及两种换基规则](images/shot_00_29_42.png)
>
>   - Bases of related spaces
>     - Dual spaces
>       - Any basis of a vector space determines a dual basis.
>       - To approach dual-space problems:
>         - Identify the maps and subspaces in the original space.
>         - Choose a basis respecting that structure.
>         - Pass to the dual basis.
>     - Spaces of linear maps
>       - Linear maps between two vector spaces themselves form a vector space.
>         - Add maps by adding their outputs.
>         - Scale maps by scaling their outputs.
>       - For spaces of dimensions a and b, the space of linear maps has dimension a times b.
>       - Choose bases of the two spaces.
>         - Represent maps as matrices in those bases.
>         - Use matrices with a one in a single position and zeros elsewhere as the natural basis.
>
>   - Example sheet one, question 12
>     - Setup
>       - There are four vector spaces A, B, C, and D.
>       - There are fixed linear maps between the first pair and the second pair.
>       - Define a map between spaces of linear maps by composing with those fixed maps.
>       - Find its rank.
>     - The board specifies the composition order.
>       - $f(\theta)=\beta\circ\theta\circ\alpha$
>       - The fixed maps are $\alpha:A\to B$ and $\beta:C\to D$.
>       - The induced map is $f:L(B,C)\to L(A,D)$.
>     - ![由左右复合定义的线性映射](images/shot_00_33_44.png)
>
>     - Choose bases using the fixed maps as the structure to respect.
>       - Put alpha and beta into identity-block-and-zero form.
>       - Use the associated single-entry matrix bases for the spaces of linear maps.
>     - Special case
>       - All four spaces are two-dimensional.
>       - Both fixed maps have rank one.
>       - Compose each single-entry basis matrix with the two fixed matrices.
>         - Three basis matrices are sent to zero.
>         - One is preserved.
>       - The induced map has rank one.
>     - General case
>       - If $\operatorname{rank}\alpha=r$ and $\operatorname{rank}\beta=s$, in the identity-block coordinates $\beta T\alpha$ keeps only the top-left $s\times r$ entries of $T$.
>       - The $rs$ entries vary independently, so $T\mapsto\beta T\alpha$ has rank $rs$.
>       - The point is that choosing suitable bases turns an abstract problem into a direct computation.
>
>   - Gram-Schmidt
>     - Given a basis, Gram-Schmidt produces an orthonormal basis.
>       - Every new vector has unit length.
>       - Distinct new vectors are perpendicular.
>       - For each k, the first k new vectors span the same space as the first k original vectors.
>     - Combine Gram-Schmidt with basis extension.
>       - Choose a basis of a subspace.
>       - Extend it to a basis of the whole space.
>       - Apply Gram-Schmidt to obtain an orthonormal basis respecting the subspace structure.
>     - This is another intuition pump.
>       - It handles problems involving both subspaces and inner products.
>     - Exam technique
>       - Applying Gram-Schmidt is a typical question.
>       - Practise the computation so that it can be carried out efficiently.
>     - Computational procedure
>       - Subtract the components parallel to the preceding vectors.
>       - The expression referred to as “minus this thing” is:
>         - $w_2'=v_2-\left(\frac{v_2\cdot w_1}{w_1\cdot w_1}\right)w_1$
>       - The following normalization line does not give a complete denominator.
>     - I recommend postponing normalization until the end.
>       - First construct an orthogonal basis by subtracting parallel components.
>       - Then normalize all the vectors.
>       - The projection calculation does not require the preceding vector to have unit length.
>       - This avoids introducing square roots throughout the calculation.
>       - It is also useful in numerical analysis when working with orthogonal polynomials.
>
> - Linear Regression
>
>   - The goal is to reteach chapter three through a linear algebra perspective.
>     - Explain why linear algebra clarifies linear regression.
>     - Use the application to deepen understanding of linear algebra.
>     - This section moves quickly for anyone without a statistics background.
>
>   - Independent normal variables and orthonormal bases
>
>     - Normal distributions are central to statistics.
>
>     - Start with n independent normal variables having mean zero and variance one.
>
>     - Independence makes the joint density the product of the individual densities.
>       - The board writes the joint density as $f(x_1,\ldots,x_n)=C\exp\left(-\frac{x_1^2+\cdots+x_n^2}{2}\right)$.
>       - The variables satisfy $X_i\sim N(0,1)$.
>
>     - ![标准正态变量的联合密度](images/shot_00_44_24.png)
>
>     - The joint density depends on the length of the vector of variables.
>       - This allows a change to an orthonormal basis.
>       - In the new coordinates, the squared length is again the sum of the squares of the components.
>
>     - The exponent of the joint density depends on the squared norm. An orthogonal change of basis preserves $x_1^2+x_2^2=y_1^2+y_2^2$, so $-\lVert x\rVert^2/2$ remains unchanged.
>
>     - Two-variable example
>       - Choose the normalized basis vectors $\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}$ and $\frac1{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}$.
>       - The squared-length expression becomes:
>         - $\left(\frac{x+y}{\sqrt2}\right)^2+\left(\frac{x-y}{\sqrt2}\right)^2$
>       - Rewrite the density using the new coordinates.
>       - Factor it into the densities of the normalized sum and normalized difference.
>       - These new variables are independent normal variables.
>
>     - ![正交归一的和差坐标](images/shot_00_45_47.png)
>
>     - This is the central geometric idea behind the multivariate normal calculations used here.
>       - The density involves length.
>       - An orthogonal change of coordinates preserves the relevant structure and gives new independent normal coordinates.
>
>   - Estimating variance by removing the mean
>
>     - Suppose the normal observations have an unknown common mean and unknown variance.
>
>     - The familiar variance estimate involves deviations from the sample mean and division by n minus one.
>       - The associated sum of squares has a chi-square distribution after the appropriate variance scaling.
>
>     - Geometric interpretation
>       - Consider the line spanned by the vector of ones.
>       - Find the vector on that line closest to the observation vector.
>       - Remove it and examine the length of the remaining vector.
>       - To obtain the sample variance, square the residual length and divide by $n-1$.
>
>     - The sample variance $S^2$ is the squared norm of $X-\bar X\mathbf 1$ divided by $n-1$: $S^2=\sum_i(X_i-\bar X)^2/(n-1)$.
>
>     - Choose an orthonormal basis adapted to the line of constant vectors.
>       - The first basis vector is $k=\frac{1}{\sqrt n}(1,\ldots,1)^T$.
>       - The remaining basis vectors are $v_2,\ldots,v_n$.
>       - Their particular values do not matter; the basis can be constructed.
>
>     - Let $k=(1,\ldots,1)^T/\sqrt n$. The coordinate in the direction of $k$ is $X\cdot k=\sqrt n\,\bar X$, so dividing that coordinate by $\sqrt n$ gives the sample mean.
>
>     - Write the observation vector in the new basis.
>       - The first coordinate is proportional to the sample mean.
>       - Dividing the dot product with the first basis vector by $\sqrt n$ gives the sample mean.
>       - Subtracting the fitted constant vector removes the first component.
>
>     - The remaining squared length is the sum of squares of the remaining n minus one coordinates.
>       - They are independent normal variables with the same variance.
>       - Their means are zero because the corresponding basis vectors are orthogonal to the constant direction.
>
>     - After removing the constant-direction component, the squared norm of the residual vector is $Y_2^2+\cdots+Y_n^2$.
>
>     - When the residual coordinates are independently $N(0,\sigma^2)$, their scaled sum of squares $(Y_2^2+\cdots+Y_n^2)/\sigma^2$ has distribution $\chi^2_{n-1}$.
>
>     - Removing the mean therefore gives the chi-square calculation with n minus one degrees of freedom.
>       - The mean depends on the first coordinate.
>       - The variance estimate depends on the remaining coordinates.
>
>     - ![残差平方和的分布标注](images/shot_00_51_08.png)
>
>     - The mean and variance estimate are independent because they depend on disjoint sets of independent coordinates.
>
>     - The loss of one degree of freedom comes from estimating the mean from the data.
>
>     - The general method is:
>       - Identify the relevant subspace.
>       - Choose a basis of it.
>       - Extend that basis.
>       - Make the basis orthonormal.
>       - Study the resulting coordinates.
>
>   - Linear regression setup
>     - Y is an observed random vector with n components.
>     - X is a known, fixed n by p matrix.
>     - Beta is an unknown, fixed p-dimensional parameter vector.
>     - Epsilon is an unknown, random n-dimensional error vector.
>     - The model expresses Y as X applied to beta plus epsilon.
>     - The objective is to find the beta giving the best fit to the data.
>     - Straight-line fitting example
>       - The observations are points with coordinates x_i and y_i.
>       - Fit a line with a gradient and a constant term.
>       - The response vector contains the y observations.
>       - The parameter order is $\beta=(m,c)^T$.
>       - Row $i$ of the design matrix is $(x_i,1)$.
>       - The fitted responses are the gradient times each x observation plus the constant term.
>       - Subtract those fitted responses from the observed responses to obtain errors.
>     - Linear regression is widely used in machine learning and data science.
>       - Linear relationships occur frequently.
>       - Linearity can also approximate a more complicated true relationship.
>
>   - Maximum likelihood as a least-squares problem
>     - Model the errors as independent normal variables.
>     - The error density depends on the squared length of the error vector.
>       - Smaller error length gives a larger density.
>       - Maximizing the likelihood therefore means minimizing the length of the difference between Y and X applied to beta.
>     - ![最小二乘与正态密度](images/shot_00_56_27.png)
>     - This converts the problem into linear algebra.
>
>   - Orthogonal projection
>
>     - Simple case: n is two and p is one.
>       - X is a vector.
>       - Beta is a scalar.
>       - The possible fitted vectors form a line.
>       - Choose the point on that line closest to Y by dropping a perpendicular.
>       - ![到拟合直线的垂直投影](images/shot_00_57_29.png)
>
>     - Choose one basis vector along the line and one perpendicular to it.
>       - The fitted vector uses the first coordinate.
>       - The remaining error uses the second coordinate.
>
>     - In the illustrated two-dimensional coordinate system, the fitted vector is $X\hat\beta=(Y_1,0)^T$ and the orthogonal residual is $Y-X\hat\beta=(0,Y_2)^T$.
>
>     - General case
>       - Choosing beta chooses a linear combination of the columns of X.
>       - Equivalently, it chooses a point in the image of X.
>       - Call this image U.
>       - Assume X has rank p.
>         - Its columns are linearly independent.
>         - This avoids dealing with redundant columns.
>         - The geometric idea does not depend on this simplifying assumption.
>
>     - Choose an orthonormal basis adapted to U.
>       - Take a basis of U.
>       - Extend it to the whole n-dimensional space.
>       - Apply Gram-Schmidt.
>       - The columns of X cannot simply be used unchanged because they need not be orthogonal.
>
>     - In this basis, Y still has independent normal coordinates.
>       - Its means are expressed in the new basis.
>       - Each coordinate retains variance sigma squared.
>
>     - The matrix X has an invertible p by p block followed by zero rows.
>       - The first p basis vectors span its image.
>       - The fitted vector has p freely selectable coordinates followed by n minus p zeros.
>       - Choose its first p coordinates to match those of Y.
>       - The estimator is obtained by applying the inverse of the p by p block to those coordinates.
>
>   - Truncation, padding by zeros, and the usual estimator
>     - Let Q be the map removing the last n minus p coordinates.
>       - Its transpose pads a p-dimensional vector with zeros.
>     - The board records:
>       - $X=\begin{pmatrix}A\\0\end{pmatrix}=Q^TA$
>       - $Q=(I_p\;0)$
>       - The two column-block widths are $p$ and $n-p$.
>       - “A followed by Q transpose” describes the order in which the maps act.
>     - In adapted coordinates, the estimator applies Q to Y and then applies the inverse of A.
>     - Rewrite this using X.
>       - Insert the transpose of A and its inverse.
>       - Padding with zeros and then removing those zeros is the identity.
>       - The resulting expression is the inverse of X transpose times X, followed by X transpose, applied to Y.
>     - Exam sanity check
>       - When n equals p, choose beta so that the fitted vector equals Y exactly.
>       - The estimator should reduce to the inverse of X applied to Y.
>       - Use this case to check the order of the factors.
>
>   - Residual sum of squares
>     - Linear regression projects Y orthogonally onto the image of X.
>       - The fitted vector is the projection.
>       - The residual is what remains after subtracting it.
>     - The residual sum of squares measures the remaining error.
>       - It is related to estimating the variance of the errors.
>       - Minimizing it also maximizes the normal-error likelihood.
>     - In the adapted orthonormal basis, it is the sum of squares of the final n minus p coordinates.
>       - These coordinates have mean zero.
>       - They are independent.
>       - They have variance sigma squared.
>     - Its distribution is sigma squared times a chi-square distribution with n minus p degrees of freedom.
>     - It is independent of the parameter estimator.
>       - The parameter estimator uses the first p coordinates.
>       - The residual variance estimate uses the remaining coordinates.
>       - Functions of these disjoint sets of independent variables are independent.
>     - Estimating a common mean is the special case in which X is the vector of ones and beta is a single scalar.
>
>   - Gauss-Markov theorem
>     - The least-squares estimator is the best linear unbiased estimator in the variance comparison stated by the theorem.
>     - For another linear unbiased estimator, the board gives:
>       - $\operatorname{Var}(t^T\hat\beta)\leq\operatorname{Var}(t^T\tilde\beta)$
>       - $\tilde\beta=CY$
>       - $\hat\beta=DY$
>       - $C=D+C'$
>     - ![残差分布与估计量方差比较](images/shot_01_09_28.png)
>     - Geometric interpretation
>       - The least-squares estimator uses the coordinates containing information about beta.
>       - Unbiasedness fixes how those coordinates must be used.
>       - A different linear unbiased estimator can additionally use the remaining noise coordinates.
>       - That extra contribution adds variance without adding information about beta.
>     - In the proof, decomposing C into D plus an extra map isolates this additional noise contribution.
>
>   - Hypothesis testing for nested models
>
>     - Compare a stripped-down model with a model containing extra parameters.
>       - The null hypothesis says the extra columns are unnecessary.
>       - The alternative asks whether the additional parameters are useful.
>       - X naught is an n by p-zero matrix.
>       - X is an n by p matrix.
>       - The column space of X naught is contained in the column space of X.
>
>     - Example
>       - Compare a line through the origin with a model that also includes a constant term.
>       - Ask whether allowing the translation improves the fit.
>
>     - Compare the residual sums of squares.
>       - $RSS_0=\|Y-X_0\hat\beta_0\|^2$
>       - $RSS=\|Y-X\hat\beta\|^2$
>       - The board then gives the ratio:
>         - $\frac{RSS_0-RSS}{RSS}$
>
>     - The statistic should increase when the alternative model gives a greater reduction in error.
>       - The numerator measures the reduction.
>       - The denominator uses the residual error under the larger model.
>
>     - Choose a basis adapted to the nested column spaces.
>       - Start with a basis of the null-model space.
>       - Extend it to the larger model space.
>       - Extend it to the whole observation space.
>       - Make the basis orthonormal.
>
>     - In these coordinates:
>       - The reduction in residual sum of squares uses the coordinates added by the larger model.
>       - The larger model's residual sum of squares uses the coordinates outside that model space.
>       - These sums are independent because they use disjoint sets of independent coordinates.
>       - Their degrees of freedom follow from the sizes of the corresponding coordinate groups.
>
> - Endomorphisms and Jordan Normal Form
>
>   - The goal is to find a basis in which a map from a space to itself is as simple as possible.
>     - Diagonal matrices are the ideal example.
>       - Each basis vector is scaled without being mixed with the others.
>       - Inverting the map means dividing by the corresponding scaling on each basis vector.
>       - The displayed inverse example has diagonal entries one, a half, and a quarter.
>     - Not every endomorphism has a diagonal form in some basis.
>
>   - Eigenbases and invariant subspaces
>     - The motivating example sends a vector with coordinates x and y to a vector whose two coordinates are both x plus y.
>       - Its image lies on the line in direction one, one.
>       - In the basis with directions one, one and one, minus one:
>         - One direction is doubled.
>         - The other is sent to zero.
>     - ![全一矩阵的作用与特征方向](images/shot_01_18_45.png)
>     - This decomposes the plane into two invariant lines.
>       - An invariant subspace is a subspace that the map sends into itself.
>       - Sending a line to the origin still sends it into itself.
>
>     - Decomposition is a fundamental mathematical strategy.
>       - Break a complicated object into smaller pieces.
>       - Understand each piece independently.
>       - Assemble those local descriptions into an understanding of the whole.
>     - Prime factorization is an analogy.
>       - Integers are decomposed into factors that cannot be factored further.
>       - I think studying endomorphisms without invariant subspaces is like doing number theory without primes.
>     - A decomposition into invariant subspaces gives a block-diagonal matrix.
>       - Each block describes the restriction to one subspace.
>       - Zeros between blocks express that the map does not move vectors between the pieces.
>     - ![块对角矩阵示意](images/shot_01_20_24.png)
>
>     - Representation theory also makes extensive use of this idea.
>     - The goal is to decompose the space into invariant pieces on which the map is simpler.
>
>   - Jordan blocks over the complex numbers
>     - From here, the vector spaces are over the complex numbers.
>     - Jordan normal form gives a basis with blocks $J_m(\lambda)$ and zeros between them.
>       - A block $J_m(\lambda)$ has the eigenvalue on the diagonal and ones immediately above it.
>       - The board specifies that $J_m(\lambda)$ has:
>         - $1$ on the immediately upper diagonal.
>         - $\lambda$ on the main diagonal.
>         - $0$ elsewhere.
>     - Each block is scaling plus a nilpotent part.
>       - Separate the diagonal scaling from the upper-diagonal matrix J.
>     - ![Jordan 块与标量、幂零部分](images/shot_01_22_18.png)
>
>     - J shifts the coordinates toward the front and appends a zero.
>       - Applying it twice shifts again and appends two zeros.
>       - Applying it m times gives the zero matrix for a block of size m.
>       - This is what it means for J to be nilpotent.
>
>   - Computing with a Jordan block
>
>     - Large powers
>       - For the size-two example, the nilpotent part is:
>         - $J=\begin{pmatrix}0&1\\0&0\end{pmatrix}$
>       - The board records:
>         - $J^2=0$
>       - Apply the binomial theorem to the thousandth power of scaling plus J.
>         - The two terms commute.
>         - Terms containing the second or higher powers of J vanish.
>       - The surviving expression is:
>         - $(\lambda I+J)^{1000}=\lambda^{1000}I+1000\lambda^{999}J$
>       - Its matrix is $\begin{pmatrix}\lambda^{1000}&1000\lambda^{999}\\0&\lambda^{1000}\end{pmatrix}$.
>
>     - Inverses
>       - Rewrite the inverse in a geometric-series form.
>       - Nilpotence makes all sufficiently high terms vanish.
>       - The zeroth term in the geometric expansion is the identity matrix $I$.
>       - For $J^m=0$ and $\lambda\ne0$, $(\lambda I+J)^{-1}=\lambda^{-1}\sum_{j=0}^{m-1}(-J/\lambda)^j$. The sum starts at $j=0$, so its first term is the identity matrix $I$.
>       - The inverse of the size-two Jordan block is $\begin{pmatrix}\lambda^{-1}&-\lambda^{-2}\\0&\lambda^{-1}\end{pmatrix}$.
>       - The same method works for larger Jordan blocks, with more terms.
>       - A Jordan block is invertible exactly when $\lambda\ne0$.
>
>   - Eigenspaces as kernels
>
>     - Define the eigenspace for an eigenvalue as the kernel of A minus that eigenvalue times the identity.
>       - Kernels are intrinsic to the linear map.
>       - They are convenient to manipulate.
>
>     - ![特征空间的核表达式](images/shot_01_26_56.png)
>
>     - The squared-map example factors the relevant polynomial over the complex numbers.
>       - Write the candidate eigenvalue as a square.
>       - Factor the map polynomial into the corresponding two linear factors.
>       - The factors commute because both are polynomials in $A$.
>       - For $\mu\ne0$, $\ker(A^2-\mu^2I)=\ker(A-\mu I)\oplus\ker(A+\mu I)$. A sum of vectors from the two summands can be an eigenvector of $A^2$ without being an eigenvector of $A$.
>
>     - ![平方映射与线性因式](images/shot_01_28_08.png)
>
>     - For $\lambda=\mu^2$, $A^2-\lambda I=(A-\mu I)(A+\mu I)$. If $Av=\mu v$ or $Av=-\mu v$, applying $A$ once more yields $A^2v=\lambda v$.
>
>     - The complex numbers matter because polynomials factor into linear factors.
>       - Eigenvalue questions concern where the map acts like scaling.
>       - An algebraically closed field lets the polynomial arguments be expressed through linear factors.
>
>   - Existence of an eigenvector
>
>     - For an endomorphism of a nonzero finite-dimensional complex vector space, choose a nonzero vector w.
>
>     - The existence claim concerns an endomorphism of a nonzero finite-dimensional complex vector space. The proof starts from the linear dependence of $w,Aw,\ldots,A^nw$ and uses factorization of complex polynomials into linear factors.
>
>     - Consider w and its successive images through the nth power of A.
>       - These are n plus one vectors in an n-dimensional space.
>       - They are linearly dependent.
>       - A nonzero polynomial in A therefore sends w to zero.
>
>     - The board's example is:
>       - $(A^2+2A+I)w=0$
>       - $(A+I)^2w=0$
>
>     - Factor the polynomial into linear factors over the complex numbers.
>       - Regard the factors as a sequence of composed linear maps.
>       - The sequence begins with a nonzero vector and ends at zero.
>       - At some stage, a factor sends a nonzero vector to zero.
>       - That factor has a nontrivial kernel, giving an eigenvector for A.
>
>     - I prefer this to the determinant proof.
>       - The standard proof takes the determinant of A minus a variable times the identity.
>       - A root makes the matrix singular and gives an eigenvector.
>       - I think this hides sophisticated structure inside the determinant.
>       - I want to postpone determinants until the theory provides a more intuitive definition, including their relation to volume.
>
>   - Kernels and images as invariant subspaces
>     - The displayed example does not have an eigenbasis.
>       - This nilpotent map has eigenvalue $0$ and its eigenvectors are the nonzero vectors in $\ker A$.
>       - Its square is zero.
>     - Kernels and images are natural invariant subspaces.
>       - A sends its kernel to zero.
>       - A sends its image into the image of its square, which lies in its image.
>       - Rank-nullity says the kernel and image dimensions add to the dimension of the space.
>       - They need not give a decomposition because they can overlap.
>     - For the displayed matrix $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$:
>       - $\ker A$ and $\operatorname{Im}A$ both consist of vectors of the form $(x,0)^{\mathsf T}$.
>       - $\ker A^2$ consists of vectors of the form $(x,y)^{\mathsf T}$.
>       - $\operatorname{Im}A^2$ is the zero subspace.
>     - ![多项式示例与幂零映射的核、像](images/shot_01_34_27.png)
>     - Passing to powers can remove the overlap.
>
>   - Stabilization and decomposition
>
>     - The images of successive powers form a decreasing sequence of subspaces.
>
>     - The kernels of successive powers form an increasing sequence.
>       - If A sends a vector to zero, its higher powers do too.
>       - The same implication holds between each successive pair of powers.
>
>     - If $A^kv=0$, then $A^{k+1}v=A(A^kv)=0$. Thus $\ker A\subseteq\ker A^2\subseteq\cdots$.
>
>     - The image dimensions cannot decrease indefinitely.
>       - They are integers between zero and n.
>       - Eventually two successive image dimensions agree.
>       - Because the images are nested, equal dimensions imply equal subspaces.
>
>     - The board states that there is $k$ such that:
>       - $\operatorname{Im}(A^k)=\operatorname{Im}(A^{k+1})=A(\operatorname{Im}(A^k))$
>       - It also writes equality with $A^k(\operatorname{Im}(A^k))$.
>
>     - A restricts to an isomorphism on the stabilized image.
>       - It is surjective from that space to itself.
>       - Finite dimensionality makes it invertible.
>       - Any power of this restriction is also invertible.
>
>     - The stabilized image therefore has trivial intersection with the kernel of the corresponding power.
>       - That power cannot send a nonzero vector in the stabilized image to zero.
>       - Rank-nullity gives the required dimension sum.
>       - Both subspaces are invariant.
>       - Together they decompose the whole space.
>
>     - Size-three nilpotent example
>       - The successive images have coordinate forms “x, y, zero,” then “x, zero, zero,” then the zero vector.
>       - The successive kernels have forms “x, zero, zero,” then “x, y, zero,” then the whole three-dimensional space.
>       - Stabilization occurs at three.
>
>     - ![三阶幂零块各次幂的像与核](images/shot_01_39_08.png)
>
>   - Generalized eigenspaces
>     - The decomposition gives little new information for the identity.
>       - Its kernel is trivial.
>       - Its image is the entire space.
>     - The zero map sends every vector to zero. Thus $\operatorname{im} A=\{0\}$ and $\ker A=V$.
>     - A useful application is to a map with a nontrivial kernel.
>       - Every complex endomorphism under discussion has an eigenvalue.
>       - Subtract that eigenvalue times the identity.
>       - Apply the stabilized kernel-image decomposition to the resulting map.
>     - Subtracting a scalar multiple of the identity does not change which subspaces are invariant.
>       - Scalar multiples of vectors in a subspace remain in it.
>       - Sums and differences of vectors in it remain in it.
>     - Set aside the resulting generalized eigenspace.
>       - It has dimension at least one.
>       - The remaining image is an invariant subspace.
>       - Restrict A to that remaining subspace and repeat.
>     - The process terminates because the space is finite-dimensional.
>       - The space decomposes into generalized eigenspaces.
>       - On each piece, A minus the corresponding eigenvalue times the identity is nilpotent.
>     - ![移位映射与广义特征空间分解](images/shot_01_43_07.png)
>
>   - Constructing Jordan blocks and proving uniqueness
>     - Work on one generalized eigenspace.
>       - Assume its eigenvalue is zero to simplify the discussion.
>       - A space such as the kernel of the third power can contain more than one Jordan block.
>     - The detailed construction is fiddly and is omitted here.
>       - In each block, the first vector lies in the kernel of A.
>       - The second lies in the kernel of the square but not in the kernel of A.
>       - The third lies in the kernel of the cube but not in the kernel of the square.
>       - Choose vectors from the new parts of these nested kernels and extend bases to build the chains.
>       - I can recommend sources for the full proof.
>     - Kernel dimensions determine the number of blocks.
>       - The number of blocks of size at least $k$ is the number of new directions appearing at that stage of the kernel sequence.
>       - The board's count of Jordan blocks is:
>         - $=\dim\ker(A^k)-\dim\ker(A^{k-1})$
>     - These counts determine the block sizes.
>       - Counts of blocks of each exact size and counts of blocks of at least each size determine one another.
>       - The kernel dimensions are intrinsic properties of the map.
>       - This gives uniqueness of Jordan normal form.
>
>   - Jordan forms of related maps
>     - The discussion begins by asking for the Jordan normal form of the transpose.
>       - Transposition preserves Jordan block sizes and eigenvalues. Complex conjugation also preserves the sizes and conjugates the eigenvalues.
>     - Conjugation
>       - Compare dimensions of kernels of powers after conjugating the matrix and the eigenvalue.
>       - The block sizes are preserved.
>       - Each eigenvalue is replaced by its complex conjugate.
>     - Inversion
>       - Compare the corresponding kernel dimensions for the inverse map.
>       - The block sizes are preserved.
>       - Each eigenvalue is replaced by its reciprocal.
>     - The method is to recover block structure through kernel dimensions rather than manipulate a complicated matrix directly.
>
> - Applications of Jordan Normal Form
>
>   - Jordan normal form turns endomorphism questions into questions about simpler invariant pieces.
>     - Study the restriction to each piece.
>     - Combine the resulting descriptions to understand the whole map.
>     - The blocks consist of scaling plus a nilpotent part.
>
>   - Minimal polynomials
>     - Each invariant subspace has a restricted map and its own minimal polynomial.
>     - A polynomial annihilating the whole space must annihilate every invariant piece.
>       - It must therefore be a multiple of each restricted minimal polynomial.
>     - The minimal polynomial on the whole space is the least common multiple of the restricted minimal polynomials.
>     - On a generalized eigenspace, the relevant factor is a power of the linear eigenvalue factor.
>       - The exponent is determined by the stage at which the kernel sequence stabilizes.
>       - At the preceding stage, the kernel is smaller, so that lower power does not annihilate the whole piece.
>     - For powers of linear factors, the least common multiple takes the largest exponent for each distinct factor.
>     - Example
>       - $V=\ker A^3\oplus\ker(A-I)^4$
>       - The two pieces are labelled $x^3$ and $(x-1)^4$.
>       - The whole-space minimal polynomial is labelled $x^3(x-1)^4$.
>     - ![不变子空间分解与最小多项式](images/shot_01_53_39.png)
>
>     - Diagonalization follows when the minimal polynomial has distinct linear factors.
>       - Every restricted factor then has exponent at most one.
>       - The generalized eigenspaces are ordinary eigenspaces.
>       - The map is diagonalizable.
>
>   - Cayley-Hamilton
>     - On each Jordan block, the characteristic polynomial equals the minimal polynomial.
>     - The characteristic polynomial of the whole map is the product of the characteristic polynomials of the blocks.
>       - In the discussed eigenvalue example, the exponent is five because it is the sum of the corresponding block sizes.
>     - The minimal polynomial of the whole map is the least common multiple of the block minimal polynomials.
>     - The product is a multiple of that least common multiple.
>       - The characteristic polynomial is therefore a multiple of the minimal polynomial.
>       - Substituting the map into its characteristic polynomial gives zero.
>     - Two Jordan blocks with the same eigenvalue $\lambda$ contribute $(x-\lambda)^5$ to the characteristic polynomial when their sizes sum to $5$. The Cayley–Hamilton theorem gives $p_A(A)=0$.
>
>   - Trace
>     - The preceding theory has not required trace or determinants.
>     - Define trace additively across invariant pieces.
>       - Their blocks partition the main diagonal.
>       - On a Jordan block, define trace as the block size times its eigenvalue.
>     - In general, define trace as the sum of the eigenvalues counted with algebraic multiplicity.
>     - ![迹的分块求和与特征值求和](images/shot_01_57_07.png)
>
>     - I think this is more natural than starting with the sum of diagonal entries.
>       - The definition is intrinsic to the map and basis independent.
>       - It agrees with the diagonal-entry definition in Jordan normal form.
>       - Invariance of the diagonal sum under change of basis then shows that the definitions coincide.
>     - I do not have a comparably satisfying geometric explanation for trace.
>
>   - Determinant
>     - Define determinant multiplicatively across invariant pieces.
>       - On a Jordan block, use the eigenvalue raised to the block size.
>       - In general, take the product of the eigenvalues, counting each occurrence on the diagonal.
>     - This is intrinsic to the linear map and basis independent.
>     - It agrees with permutation-sum or Laplace-formula definitions.
>       - Those formulas are invariant under change of basis.
>       - In Jordan normal form they give the same product.
>
>   - Determinant and volume
>     - A basis is a set of axes.
>     - For a diagonalizable map, choose axes along which the map only scales.
>       - In the example, the three directions are scaled by one, two, and three.
>       - Multiplying these gives a volume scaling factor of six.
>       - This is the product of the eigenvalues.
>     - ![三个方向上的对角缩放](images/shot_02_00_35.png)
>
>     - The extra part of a Jordan block produces shearing.
>       - Shears translate parallel slices and do not affect area.
>       - ![剪切前后的方向变化](images/shot_02_00_55.png)
>       - The scaling in the relevant direction remains the eigenvalue.
>     - ![二维剪切矩阵与方向示意](images/shot_02_00_53.png)
>
>     - The volume scaling is built from the scalings in the n independent directions.
>     - Decomposition into invariant pieces makes trace, determinant, and minimal polynomials understandable through simple local calculations.
>
> - Further talks
>   - The linear algebra talk continues in Part 2.
>   - A “group training modules talk” is also announced.
>     - It is in here on “Friday in a week and a bit's time.”
>     - It starts at 8 p.m.