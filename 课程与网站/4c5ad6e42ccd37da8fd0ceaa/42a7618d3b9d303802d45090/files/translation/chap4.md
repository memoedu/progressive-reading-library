# A visual proof that neural nets can compute any function

[原课页](http://neuralnetworksanddeeplearning.com/chap4.html)

neural networks 最引人注目的事实之一是，它们可以 compute 任何 function。也就是说，suppose 有人给你一个 complicated、wiggly function，$f(x)$：

![原书插图](../raw/initial-media/chap4-function.png)

不论这个 function 是什么，都 guaranteed 有一个 neural network，使得对于每个 possible input $x$，value $f(x)$（或某个 close approximation）都会 从这个 network output，例如：

![原书插图](../raw/initial-media/chap4-basic_network.png)

即使这个 function has 多个 inputs $f = f(x_1, \ldots, x_m)$ 和多个 outputs，这个 result 也 holds。例如，这里有一个 network， computing 一个有 $m = 3$ 个 inputs 和 $n = 2$ 个 outputs 的 function：

![原书插图](../raw/initial-media/chap4-vector_valued_network.png)

这个 result 告诉我们，neural networks have 一种 _universality_。无论我们想 compute 什么 function，我们都 知道有一个 neural network 可以完成这项工作。

而且，即使我们 restrict 我们的 networks，使它们仅 have 一个 single layer，intermediate between input 与 output neurons——也就是所谓的 single hidden layer，这个 universality theorem 仍然 holds。因此，即使 非常 simple 的 network architectures 也可以 extremely powerful。

universality theorem 为使用 neural networks 的人所熟知。但它为什么是 true，却没有那么广为人知。大多数 现有的 explanations 都相当 technical。例如，其中一篇 最早 proving 这个 result 的 papers\* \*[通过 一个 sigmoidal function 的 superpositions 进行 Approximation](http://www.dartmouth.edu/~gvc/Cybenko_MCSS.pdf)，作者是 George Cybenko (1989)。这个 result 当时已呼之欲出，而且 有几个 groups proved closely related results。Cybenko 的 paper 包含对其中许多工作的有用 discussion。另一篇 重要的早期 paper 是 [Multilayer feedforward networks 是 universal approximators](http://www.sciencedirect.com/science/article/pii/0893608089900208)，作者是 Kurt Hornik、 Maxwell Stinchcombe 和 Halbert White (1989)。这篇 paper 使用 Stone-Weierstrass theorem 来 arrive at similar results。 就是这样做到的， 使用了 Hahn-Banach theorem、Riesz Representation theorem 和 一些 Fourier analysis。如果你是一位 mathematician，这个 argument 并不 难理解，但对大多数人来说就没有那么容易了。这很 可惜，因为 universality 背后的原因既 simple 又 美妙。

在这一章中，我会对 universality theorem 给出一个 simple、主要是 visual 的 explanation。我们会逐步探讨它背后的 ideas。你将明白，为什么 neural networks 能 compute 任何 function 这一点是 true。你将了解这个 result 的一些 limitations。你还将明白，这个 result 如何 relates to deep neural networks。

要理解这一章的内容，你不需要读过 本书前面的章节。这一章的安排使它可以 作为一篇 self-contained essay，令人愉快地阅读。只要你对 neural networks 有 一点基本了解，你应该就能 理解这个 explanation。不过，我偶尔会提供通往 前面内容的链接，帮助你填补知识上的空白。

Universality theorems 在 computer science 中很常见，以至于 我们有时会忘记它们有多么惊人。不过，我们值得 提醒自己：能够 compute 一个 arbitrary function，确实 非同寻常。你能想象的几乎任何 process，都可以看作 function computation。请 Consider 根据一段音乐的 short sample 来 naming 这段音乐的 problem。这可以看作 computing 一个 function。或者，consider translating 一段 Chinese text into English 的 problem。同样，这可以看作 computing 一个 function\* \*实际上，是 computing 多个 functions 中的一个，因为 对于给定的一段 text，往往有多个可接受的 translations。。或者，consider taking 一个 mp4 movie file 并 generating 关于这部电影 plot 的 description，以及关于 acting 的 quality 的 discussion 这一 problem。同样，这可以看作一种 function computation\* \*关于 translation 以及 存在多个 possible functions 的说明在这里同样适用。。Universality 意味着，在 原则上，neural networks 可以完成所有这些事情，以及更多事情。

当然，仅仅因为我们知道一个 neural network exists，而且它可以（比如） translate Chinese text into English，并不意味着我们有好的 techniques 来 constructing 甚至 recognizing 这样的 network。这个 limitation 也 applies to 针对 Boolean circuits 等 models 的传统 universality theorems。不过，正如我们在本书前面已经看到的， neural networks 有用于 learning functions 的 powerful algorithms。 learning algorithms + universality 这样的结合是一个 很有吸引力的组合。到目前为止，本书一直关注 learning algorithms。在这一章中，我们关注 universality，以及它 意味着什么。

### [两个 caveats](http://neuralnetworksanddeeplearning.com/chap4.html#two_caveats)

在解释 universality theorem 为什么是 true 之前，我想 提及针对“一个 neural network 可以 compute 任何 function”这一 informal statement 的两个 caveats。

首先，这并不意味着一个 network 可以用来 _exactly_ compute 任何 function。我们可以 get 的是一个 _approximation_， 它能达到我们想要的 good 程度。通过 increasing hidden neurons 的 number，我们可以 improve 这个 approximation。例如， [前面](http://neuralnetworksanddeeplearning.com/chap4.html#basic_network_precursor)我展示过一个 network， 使用 three hidden neurons 来 computing 某个 function $f(x)$。对于大多数 functions，使用 three hidden neurons 时，只有 low-quality approximation 才是 possible。 通过 increasing hidden neurons 的 number （比如到 five），我们通常可以 get 一个 better approximation：

![原书插图](../raw/initial-media/chap4-bigger_network.png)

而且，通过 further increasing hidden neurons 的 number，我们还可以做得 better。

为了让这个 statement 更 precise，suppose 我们被 given 一个 function $f(x)$，我们希望 compute to within 某个期望的 accuracy $\epsilon > 0$。这个 guarantee 是：只要使用足够多的 hidden neurons， 我们就总能 find 一个 neural network，其 output $g(x)$ satisfies $|g(x) - f(x)| < \epsilon$，对于所有 inputs $x$ 都如此。换句话说，这个 approximation 会 good to within 期望的 accuracy，对每个 possible input 都如此。

第二个 caveat 是，能够按所述方式被 approximated 的 class of functions，是 _continuous_ functions。 如果一个 function 是 discontinuous，也就是说，它 makes sudden, sharp jumps，那么 它就 in general 无法使用一个 neural net 来 approximate。 这并不奇怪，因为我们的 neural networks compute 它们 input 的 continuous functions。不过，即使我们真正 想 compute 的 function 是 discontinuous，也往往会有一个 continuous approximation 已经 good enough 的情况。如果是这样，我们就可以 使用一个 neural network。在实践中，这通常并不是一个重要的 limitation。

总的来说，universality theorem 的一个 more precise statement 是 具有 single hidden layer 的 neural networks 可以被 used 来 approximate 任意 continuous function，达到任意所需的 precision。在这个 chapter 中，我们将实际 prove 这个 result 的一个 slightly weaker version， using two hidden layers 而非 one。在 problems 中，我会简要 概述如何稍作调整，让这个 explanation 被 adapted，从而给出 一个只 uses single hidden layer 的 proof。

### [具有 one input 和 one output 的 Universality](http://neuralnetworksanddeeplearning.com/chap4.html#universality_with_one_input_and_one_output)

为了理解 universality theorem 为什么是 true，我们先来 理解如何 construct 一个 neural network，使它 approximates 一个 只有 one input 和 one output 的 function：

![原书插图](../raw/initial-media/chap4-function_2.png)

事实证明，这就是 universality 这个 problem 的核心。 一旦理解了这个 special case，要 extend 到具有 many inputs 和 many outputs 的 functions，其实就相当容易了。

为了深入理解如何 construct 一个 network 来 compute $f$，我们先 从一个 containing 仅 single hidden layer 的 network 开始，其中有 two hidden neurons，以及一个 containing single output neuron 的 output layer：

![原书插图](../raw/initial-media/chap4-two_hidden_neurons.png)

为了直观了解 network 中的 components 如何 work，我们来关注 上方的 hidden neuron。在下面的 diagram 中，click 这个 weight， $w$，并向 right 稍微 drag 这个 mouse，以 increase $w$。 你可以立即看到由上方 hidden neuron computed 的 function 如何 changes：

![原交互初始画面](../raw/initial-media/chap4-basic_manipulation.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#basic_manipulation)

正如我们在[本书前面](http://neuralnetworksanddeeplearning.com/chap1.html#sigmoid_neurons)学过的， hidden neuron 正在 computed 的是 $\sigma(wx + b)$，其中 $\sigma(z) \equiv 1/(1+e^{-z})$ 是 sigmoid function。到目前为止， 我们经常使用这个 algebraic form。但对于 universality 的 proof， 我们将通过完全忽略 algebra， 转而 manipulating 并 observing 在 graph 中显示的 shape，获得更深入的理解。 这不仅会让我们更直观地了解正在发生什么， 也会给我们一个 universality 的 proof\* \*严格来说，我所采用的 visual approach 并不是传统意义上的 proof。但我认为，这个 visual approach 比 traditional proof 更能让人深入理解 这个 result 为什么是 true。当然， 这种理解才是 proof 背后的真正目的。 偶尔，我给出的 reasoning 中会有一些小 gaps： 在某些地方，我给出的 visual argument 是 plausible 的，但并不 十分 rigorous。如果这让你感到困扰，就把它当作一个挑战， 去补全缺失的 steps。但不要忘记真正的 目的：理解 universality theorem 为什么是 true。，它 适用于 sigmoid function 以外的 activation functions。

为了开始这个 proof，试着 clicking 上方 diagram 中的 bias $b$，并向 right dragging，以 increase 它。你会看到， 随着 bias increases，graph 向 left moves，但它的 shape 并不 change。

接下来，向 left click 并 drag，以 decrease 这个 bias。 你会看到，随着 bias decreases，graph 向 right moves， 但它的 shape 同样并不 change。

接下来，decrease 这个 weight 到大约 $2$ 或 $3$。你会看到，随着 你 decrease 这个 weight，curve broadens out。你可能还需要 change 这个 bias，以使 curve 保持 in-frame。

最后，increase 这个 weight，使其超过 $w = 100$。在这个过程中，curve 会变得 steeper，直到它最终开始看起来像一个 step function。 试着 adjust 这个 bias，使 step occurs 在 $x = 0.3$ 附近。 下面的短片展示了你的结果应该是什么样子。Click 这个 play button 来 play（或 replay）这个 video：

![](../raw/media/f800de7945fd4f6cde4ebbbce51f092c6f85c110d916ccec92c3eee934481b0f.png)

[原始 video](https://raw.githubusercontent.com/mnielsen/nnadl_site/432a38f0d08330ade884fa4859e490919d020fd8/movies/create_step_function.webm)

我们可以通过大幅 increasing 这个 weight 来显著 simplify 我们的 analysis， 使 output 确实成为一个 step function，达到非常好的 approximation。下面我已经 plotted 上方 hidden neuron 在 weight 为 $w = 999$ 时的 output。请注意，这个 plot 是 static， 而且你不能 change 诸如 weight 这样的 parameters。

![](../raw/media/567271c043897e3d3eff5ec78b9127f444360170b13757bdcb626ecd40b128cf.jpg)

实际上，处理 step functions 比处理 general sigmoid functions 容易得多。原因在于，在 output layer 中，我们 add up 来自所有 hidden neurons 的 contributions。要 analyze 一组 step functions 的 sum 很容易，但要 推想当你 add up 一组 sigmoid shaped curves 时会发生什么，就困难得多。因此，assume 我们的 hidden neurons 正在 outputting step functions，会让事情容易得多。更 具体地说，我们通过 fixing 这个 weight $w$ 为某个非常 large 的 value，然后通过 modifying 这个 bias 来 setting 这个 step 的 position，从而做到这一点。当然，treating 这个 output 为 step function 是一种 approximation，但它是非常好的 approximation，目前我们会 将它视为 exact。我稍后会回来讨论 偏离这个 approximation 的 deviations 所造成的影响。

这个 step 在 $x$ 的哪个 value 处 occur？换句话说， step 的 position 如何 depend upon 这个 weight 和 bias？

要回答这个问题，试着 modifying 上方 diagram 中的 weight 和 bias（你可能需要向回 scroll 一点）。你能否弄清 step 的 position 如何 depends on $w$ 和 $b$？稍加 尝试，你应该就能确信，step 的 position 与 $b$ 是 _proportional_ 的，而与 $w$ 是 _inversely proportional_ 的。

事实上，这个 step 位于 position $s = -b/w$，你可以通过 modifying 下面 diagram 中的 weight 和 bias 看出这一点：

![原交互初始画面](../raw/initial-media/chap4-step.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#step)

用 仅一个 single parameter $s$，即 step position $s = -b/w$，来 describe hidden neurons，会让我们轻松很多。 请尝试 modifying 下面 diagram 中的 $s$，以便习惯 这种新的 parameterization：

![原交互初始画面](../raw/initial-media/chap4-step_parameterization.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#step_parameterization)

如上所述，我们已经 implicitly set 这个 input 上的 weight $w$ 为 某个 large value - 其 big enough，使这个 step function 成为一个 very good approximation。我们可以轻松地 convert 一个以这种 方式 parameterized 的 neuron back into 常规 model，方法是 choosing 这个 bias $b = -w s$。

到目前为止，我们一直只关注 top hidden neuron 的 output。现在来看看整个 network 的 behavior。特别 是，我们假设 hidden neurons 正在 computing step functions，它们是 parameterized by step points $s_1$（top neuron）和 $s_2$ （bottom neuron）的。它们还会有各自的 output weights $w_1$ 和 $w_2$。这个 network 如下：

![原交互初始画面](../raw/initial-media/chap4-two_hn_network.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#two_hn_network)

右侧正在被 plotted 的是 hidden layer 的 _weighted output_ $w_1 a_1 + w_2 a_2$。这里，$a_1$ 和 $a_2$ 分别是 top 和 bottom hidden neurons 的 outputs\* \*顺便注意，整个 network 的 output 是 $\sigma(w_1 a_1+w_2 a_2 + b)$，其中 $b$ 是 output neuron 上的 bias。显然，这与 hidden layer 的 weighted output 并不 same as，后者才是我们在这里 plotting 的内容。 我们现在会关注 hidden layer 的 weighted output， 稍后才会考虑它如何 relates 到 整个 network 的 output。。这些 outputs 被 denoted 为 $a$s，因为它们通常被称为这些 neurons 的 _activations_。

请尝试 increasing 和 decreasing 这个 top hidden neuron 的 step point $s_1$。体会一下这如何 changes 这个 hidden layer 的 weighted output。 尤其值得理解的是，当 $s_1$ goes past $s_2$ 时会发生什么。你会看到，此时 graph changes shape， 因为我们已经从 top hidden neuron 最先被 activated 的情况，变成了 bottom hidden neuron 最先被 activated 的情况。

同样，请尝试 manipulating 这个 bottom hidden neuron 的 step point $s_2$，并体会一下这如何 changes 这些 hidden neurons 的 combined output。

请尝试 increasing 和 decreasing 每个 output weights。留意这如何 rescales 各自 hidden neurons 的 contribution。 当其中一个 weights 为 zero 时，会发生什么？

最后，请尝试 setting $w_1$ 为 $0.8$，以及 $w_2$ 为 $-0.8$。你会 get 一个 "bump" function，它 starts at point $s_1$，ends at point $s_2$，并且 has height $0.8$。例如，这个 weighted output 可能 看起来像这样：

![](../raw/media/bf6c506e4c40197c24ee861127228d7179ed308bd421e272504e266251ea97eb.jpg)

当然，我们可以 rescale 这个 bump，让它具有任意 height。我们 用 single parameter $h$ 来 denote 这个 height。为了减少杂乱， 我还会 remove "$s_1 = \ldots$" 和 "$w_1 = \ldots$" 这些 notations。

![原交互初始画面](../raw/initial-media/chap4-bump_fn.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#bump_fn)

请尝试 changing $h$ 的 value，使其 up and down，看看这个 bump 的 height 如何 changes。请尝试 changing 这个 height，使其为 negative，并 observe 会发生什么。再尝试 changing 这些 step points，看看这如何 changes 这个 bump 的 shape。

顺便说一下，你会注意到，我们使用 neurons 的这种方式 不仅可以从 graphical terms 来理解，还可以从更 常规的 programming terms 来理解，即把它看作一种 `if-then-else` statement，例如：

    if input >\= step point:
        add 1 to the weighted output
    else:
        add 0 to the weighted output

大部分时候，我会坚持采用 graphical point of view。 但在接下来的内容中，你有时可能会发现，切换 视角并从 `if-then-else` 的角度思考会有所帮助。

我们可以用这个 bump-making trick 来 get two bumps，方法是 gluing two pairs of hidden neurons together into 同一个 network：

![原交互初始画面](../raw/initial-media/chap4-double_bump.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#double_bump)

我在这里 suppressed 了这些 weights，只为 每一 pair of hidden neurons writing 其 $h$ values。请尝试 increasing 和 decreasing 这两个 $h$ values，并 observe 这如何 changes 这个 graph。通过 changing 这些 step points 来 Move 这些 bumps。

More generally，我们可以用这个想法 get 任意多的 peaks， 它们可以具有任意 height。特别是，我们可以 divide 这个 interval $[0, 1]$ up into 一个 large number（即 $N$）的 subintervals，并使用 $N$ pairs of hidden neurons 来 set up 具有任意所需 height 的 peaks。来看看对于 $N = 5$，它如何 works。这里有相当多的 neurons，所以我会把 它们排得紧凑一些。这个 diagram 有些复杂，抱歉：我本可以 通过进一步 abstracting away 来隐藏这种复杂，但我觉得， 为了更具体地体会这些 networks 如何 work， 忍受一点复杂还是值得的。

![原交互初始画面](../raw/initial-media/chap4-five_bumps.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#five_bumps)

你可以看到，这里有 five pairs 的 hidden neurons。 respective pairs 的 neurons 的 step points 是 $0, 1/5$，然后是 $1/5, 2/5$，依此类推，一直到 $4/5, 5/5$。 这些 values 是 fixed——它们 使我们能在 graph 上得到 five evenly spaced bumps。

每一 pair 的 neurons 都有一个与之 associated 的 $h$ 的 value。 请记住， 从 neurons output 的 connections 有 weights $h$ 和 $-h$（未 标出）。 对其中一个 $h$ values 进行 Click，并向 right 或 left 方向 drag 这个 mouse，以 change 这个 value。 在这样做时，观察 function 如何 change。 通过 changing 这些 output weights，我们实际上是在 _designing_ 这个 function！

反过来，试着在 graph 上 clicking，并向 up 或 down 方向 dragging，以 change 任意一个 bump functions 的 height。 当你 change 这些 heights 时，你可以看到 $h$ values 的 corresponding change。 而且， 虽然没有显示出来，corresponding output weights 也有 change，它们是 $+h$ 和 $-h$。

换句话说，我们可以 directly manipulate 右侧 graph 中出现的 function， 并看到这在左侧的 $h$ values 中 reflected。 有趣的一种玩法是 hold 这个 mouse button down，并从 graph 的一侧向另一侧 drag 这个 mouse。 在这样做时，你会 draw out 一个 function，并能观察 neural network 中的 parameters 如何 adapt。

到了迎接挑战的时候。

让我们回想一下我在这个 chapter 开头 plotted 的那个 function：

![原书插图](../raw/initial-media/chap4-function_3.png)

我当时没有说，但我 plotted 的其实是这个 function 

$$
\begin{array}{rcl} f(x) = 0.2+0.4 x^2+0.3x \sin(15 x) + 0.05 \cos(50 x), \end{array}\tag{113}
$$

 它在 $x$ 上从 $0$ 到 $1$ 的范围内 plotted，而 $y$ axis taking values 的范围是从 $0$ 到 $1$。

那显然不是一个 trivial function。

你将弄清楚如何用一个 neural network 来 compute 它。

在我们上面的 networks 中，我们一直在 analyzing 这个 weighted combination $\sum_j w_j a_j$，它由 hidden neurons output。 我们现在知道如何 对这个 quantity 获得很大程度的 control。 但正如我之前提到的， 这个 quantity 并不是 network 所 output 的内容。 这个 network 所 output 的是 $\sigma(\sum_j w_j a_j + b)$，其中 $b$ 是 output neuron 上的 bias 。 有没有什么办法能让我们对 network 的 actual output achieve control？

这个 solution 是 design 一个 neural network，其 hidden layer 有一个 weighted output，given by $\sigma^{-1} \circ f(x)$，其中 $\sigma^{-1}$ 只是 $\sigma$ function 的 inverse。 也就是说，我们希望 hidden layer 的 weighted output 是：

![原书插图](../raw/initial-media/chap4-inverted_function.png)

如果我们能做到这一点，那么整个 network 的 output 就会是 $f(x)$ 的一个 good approximation\* \*请 Note，我已经 set 了 output neuron 上的 bias 为 $0$。。

那么，你的挑战就是 design 一个 neural network，来 approximate 刚刚在上面展示的 goal function。 为了尽可能多地学到东西，我希望 你 solve 这个 problem 两次。 第一次，请在 graph 上 click，directly adjusting 各个 bump functions 的 heights。 你应该会发现，要得到与 goal function 的 good match 相当容易。 你做得有多好，是由 goal function 与 network 实际正在 computing 的 function 之间的 _average deviation_ 来 measured 的。 你的挑战是 drive 这个 average deviation， 使其尽可能 _low_。 当你 drive 这个 average deviation 至 $0.40$ 或 below 时，就完成了挑战。

完成之后，对 "Reset" 进行 click，以 randomly re-initialize 这些 bumps。 第二次 solve 这个 problem 时，请克制住在 graph 上 click 的冲动。 请改为 modify 左侧的 $h$ values ，并再次尝试 drive 这个 average deviation 至 $0.40$ 或 below。

![原交互初始画面](../raw/initial-media/chap4-design_function.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#design_function)

现在，你已经弄清楚了 network 要 approximately compute 这个 function $f(x)$ 所需的所有 elements！ 这只是一个 coarse approximation，但我们很容易就能做得好得多，只需要 increasing hidden neurons 的 pairs 的 number，从而 allowing 更多 bumps。

特别是，我们很容易就能 convert 我们找到的所有 data，回到 用于 neural networks 的 standard parameterization。 让我 快速回顾一下这是如何运作的。

weights 的 first layer 都有某个 large, constant value，比如 $w = 1000$。

hidden neurons 上的 biases 就是 $b = -w s$。因此，比方 说，对于 second hidden neuron，$s = 0.2$ becomes $b = -1000 \times 0.2 = -200$。

weights 的最后一个 layer 由这些 $h$ values determined。因此，比方 说，你在上面为第一个 $h$ 选定的 value，即 $h = $ ，means 最上面 two hidden neurons 的 output weights 分别是 和 。 整个 output weights 的 layer 都依此类推。

最后，output neuron 上的 bias 是 $0$。

这就是全部：我们现在有了一个 neural network 的 complete description，它能相当好地 computing 我们原先的 goal function。我们也理解了如何 improve 这个 approximation 的 quality，方法是 improving hidden neurons 的 number。

而且，我们原先的 goal function，即 $f(x) = 0.2+0.4 x^2+0.3 \sin(15 x) + 0.05 \cos(50 x)$，并没有什么特殊之处。我们 本可以对任何 continuous function from $[0, 1]$ to $[0, 1]$ used 这个 procedure。实质上，我们在 using 我们的 single-layer neural networks 来 build 这个 function 的 lookup table。而我们将能够 在这个想法的基础上给出一个 universality 的 general proof。

### [Many input variables](http://neuralnetworksanddeeplearning.com/chap4.html#many_input_variables)

让我们 extend 我们的 results 到有许多 input variables 的 case。这 听起来很复杂，但我们需要的所有想法都能在 只有 two inputs 的 case 中理解。所以，让我们来讨论这个 two-input case。

我们先来考虑一个 neuron 有 two inputs 时会发生什么：

![原书插图](../raw/initial-media/chap4-two_inputs.png)

这里，我们有 inputs $x$ 和 $y$，它们的 corresponding weights 是 $w_1$ 和 $w_2$，neuron 上还有一个 bias $b$。让我们 set weight $w_2$ to $0$，然后试着摆弄 first weight，即 $w_1$，以及 bias， 即 $b$，看看它们如何 affect 这个 neuron 的 output：

![原交互初始画面](../raw/initial-media/chap4-ti_graph.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap4.html#ti_graph)

正如你所见，在 $w_2 = 0$ 的情况下，input $y$ makes no difference to 这个 neuron 的 output。就仿佛 $x$ 是 only input。

基于这一点，你认为当我们 increase weight $w_1$ to $w_1 = 100$，同时 $w_2$ remaining $0$ 时，会发生什么？如果你没有 立刻看出答案，就想一想这个问题，看看 能否弄清会发生什么。然后试一试，看看你是否 想对了。我在下面的影片中展示了会发生什么：

![](../raw/media/f800de7945fd4f6cde4ebbbce51f092c6f85c110d916ccec92c3eee934481b0f.png)

[原始视频](https://raw.githubusercontent.com/mnielsen/nnadl_site/432a38f0d08330ade884fa4859e490919d020fd8/movies/step_3d.mp4)
