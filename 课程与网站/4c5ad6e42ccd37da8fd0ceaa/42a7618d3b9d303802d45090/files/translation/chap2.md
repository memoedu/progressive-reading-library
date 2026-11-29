# How the backpropagation algorithm works

[原课页](http://neuralnetworksanddeeplearning.com/chap2.html)

在[上一章](http://neuralnetworksanddeeplearning.com/chap1.html)中，我们看到了 neural networks 如何能够 使用 gradient descent algorithm 来 learn 它们的 weights 和 biases。 然而，我们的说明中还有一个缺口：我们没有讨论如何 compute 这个 cost function 的 gradient。这可不是个小缺口！在 这一章中，我会解释一个用于 computing 这些 gradients 的 fast algorithm，也就是名为 _backpropagation_ 的 algorithm。

backpropagation algorithm 最初是在 1970s 年代引入的， 但直到 [David Rumelhart](http://en.wikipedia.org/wiki/David_Rumelhart)、 [Geoffrey Hinton](http://www.cs.toronto.edu/~hinton/) 和 [Ronald Williams](http://en.wikipedia.org/wiki/Ronald_J._Williams) 发表了[著名的 1986 paper](http://www.nature.com/nature/journal/v323/n6088/pdf/323533a0.pdf)，它的重要性才得到充分认识。那篇 paper describes 几个 neural networks，其中 backpropagation works far faster，相比早期用于 learning 的 approaches，这使得人们能够使用 neural nets 来 solve 此前一直 insoluble 的 problems。如今， backpropagation algorithm 是 neural networks 中 learning 的主力。

这一章比本书其余部分更 mathematically involved。 如果你不太喜欢 mathematics，你可能会想要 跳过这一章，并且 treat backpropagation as 一个 black box，愿意忽略其中的 细节。为什么要花时间研究这些 细节呢？

原因当然在于理解。在 backpropagation 的核心，是 cost function $C$ with respect to network 中任意 weight $w$（或 bias $b$）的 partial derivative $\partial C / \partial w$ 的一个 expression。这个 expression 告诉我们， 当我们 change weights 和 biases 时，cost changes 有多 quickly。而尽管这个 expression 有些 complex，它也有一种美感，其中每个 element 都有一个 natural, intuitive interpretation。因此， backpropagation 不只是一个用于 learning 的 fast algorithm。它实际上 让我们深入认识到，changing weights 和 biases 如何 changes 这个 network 的 overall behaviour。这很值得 仔细研究。

话虽如此，如果你想略读这一章，或者直接跳到 下一章，也完全可以。我写作本书其余部分时，已经考虑到 即使你 treat backpropagation as 一个 black box，也能读懂。当然， 书中后面有些地方，我会回头引用 这一章的 results。不过，在那些地方，即使你没有跟上所有 reasoning，应该仍然能够理解主要的 conclusions。

### [热身：一个用于 computing neural network 的 output 的 fast matrix-based approach](http://neuralnetworksanddeeplearning.com/chap2.html#warm_up_a_fast_matrix-based_approach_to_computing_the_output_from_a_neural_network)

在讨论 backpropagation 之前，我们先用一个 fast matrix-based algorithm 来 compute neural network 的 output，热热身。 其实，我们已经在 [上一章 接近结尾的地方](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits)简略地见过这个 algorithm，但当时我讲得很快，所以 值得再仔细看一遍。特别是，这是一个很好的方式， 能让我们在熟悉的情境中，逐渐习惯 backpropagation 所使用的 notation。

我们先从一种 notation 开始，它让我们能够以 unambiguous 的方式 refer to network 中的 weights。我们会用 $w^l_{jk}$ 来 denote 这个 weight，它属于一个 connection，从 $(l-1)^{\rm th}$ layer 中的 $k^{\rm th}$ neuron 连向 $l^{\rm th}$ layer 中的 $j^{\rm th}$ neuron。 例如，下面的 diagram shows 一个 weight，它所在的 connection 从一个 network 的 second layer 中的 fourth neuron 连向 second neuron，后者位于 third layer：

![](../raw/media/3942ce1892ba29b0ac13174b85cf1b442230a2e6ac490807f3ffad6fe8100567.png)

这种 notation 一开始有些繁琐，确实需要花些功夫才能 掌握。但稍加努力，你就会发现这种 notation 变得 容易而自然。这种 notation 的一个古怪之处，是 $j$ 和 $k$ 这两个 indices 的 ordering。你可能觉得，用 $j$ 来 refer to input neuron，而 $k$ 用于 output neuron 更合理，而不是 像实际采用的做法那样 vice versa。我会在下面解释这个 古怪之处的原因。

对于 network 的 biases 和 activations，我们使用一种 similar notation。 具体来说，我们用 $b^l_j$ 表示 $l^{\rm th}$ layer 中 $j^{\rm th}$ neuron 的 bias。 而我们用 $a^l_j$ 表示 $l^{\rm th}$ layer 中 $j^{\rm th}$ neuron 的 activation。下面的 diagram shows 这些 notations 的使用 examples：

![](../raw/media/59834f0a86a368f21288e097e648e253fa6ea440b55cf41e99fd455233dbb85d.png)

使用这些 notations，$l^{\rm th}$ layer 中 $j^{\rm th}$ neuron 的 activation $a^{l}_j$ 与 $(l-1)^{\rm th}$ layer 中的 activations 之间 related to 的关系由这个 equation 给出（请 compare Equation [(4)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn4) 以及上一章前后相关的 讨论） 

$$
\begin{array}{rcl} a^{l}_j = \sigma\left( \sum_k w^{l}_{jk} a^{l-1}_k + b^l_j \right), \end{array}\tag{23}
$$

 其中，sum 是 over $(l-1)^{\rm th}$ layer 中所有 neurons $k$ 的。为了 以 matrix form rewrite 这个 expression，我们为每个 layer $l$ define 一个 _weight matrix_ $w^l$。这个 weight matrix 的 entries $w^l$ 就是那些 connecting to $l^{\rm th}$ layer 中 neurons 的 weights， 也就是说，$j^{\rm th}$ row 和 $k^{\rm th}$ column 处的 entry 是 $w^l_{jk}$。 同样，对于每个 layer $l$，我们 define 一个 _bias vector_，即 $b^l$。 你大概能猜到这是怎么回事——这个 bias vector 的 components 就是那些 values $b^l_j$，每个 component 对应 $l^{\rm th}$ layer 中的一个 neuron。最后，我们 define 一个 activation vector $a^l$， 它的 components 就是那些 activations $a^l_j$。

要以 matrix form rewrite [(23)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn23)，我们还需要最后一个要素，即 vectorizing 一个 function（例如 $\sigma$）的想法。 我们在上一章简略接触过 vectorization，不过再回顾一下， 这个想法是，我们想 apply 一个 function（例如 $\sigma$）到 vector $v$ 中的每个 element。我们使用显而易见的 notation $\sigma(v)$ 来 denote 这种对 function 的 elementwise application。也就是说， $\sigma(v)$ 的 components 就是 $\sigma(v)_j = \sigma(v_j)$。 举个 example，如果我们有 function $f(x) = x^2$，那么 $f$ 的 vectorized form 就会产生这样的效果 

$$
\begin{array}{rcl} f\left(\left[ \begin{array}{c} 2 \\ 3 \end{array} \right] \right) = \left[ \begin{array}{c} f(2) \\ f(3) \end{array} \right] = \left[ \begin{array}{c} 4 \\ 9 \end{array} \right], \end{array}\tag{24}
$$

 也就是说，vectorized 的 $f$ 只是 squares 这个 vector 的每个 element。

记住这些 notations，Equation [(23)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn23) 就可以 被 rewritten 为这个优美而 compact 的 vectorized form 

$$
\begin{array}{rcl} a^{l} = \sigma(w^l a^{l-1}+b^l). \end{array}\tag{25}
$$

 这个 expression 给了我们一种更 global 的思考方式，让我们理解 一个 layer 中的 activations 如何 relate to 上一个 layer 中的 activations：我们只需 apply 这个 weight matrix 到 activations，然后 add 这个 bias vector，最后 apply 这个 $\sigma$ function\* \*顺便说一下，正是这个 expression 导致了前面提到的 $w^l_{jk}$ notation 中的那个古怪之处。 如果我们用 $j$ 来 index input neuron，并用 $k$ 来 index output neuron，那么我们就需要 replace Equation [(25)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn25) 中的 weight matrix 为这个 weight matrix 的 transpose。这是个小改动，却很烦人，而且我们会失去 在表述（以及思考）“apply 这个 weight matrix 到 activations”时的简单明了。。这种 global view 往往比 我们迄今采用的 neuron-by-neuron view 更容易、更简洁（而且涉及更少的 indices！）。可以把它看作一种逃离 index hell 的方式， 同时仍然能 precise 地描述正在发生什么。这个 expression 在实践中也很 有用，因为大多数 matrix libraries 都提供了 fast 的方式来 implementing matrix multiplication、vector addition 和 vectorization。事实上， 上一章的[code](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits) 就 implicit 地使用了这个 expression 来 compute network 的 behaviour。

使用 Equation [(25)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn25) 来 compute $a^l$ 时， 我们在过程中会 compute 这个 intermediate quantity $z^l \equiv w^l a^{l-1}+b^l$。 这个 quantity 实际上相当有用，值得给它 命名：我们 call $z^l$ 为 layer $l$ 中 neurons 的 _weighted input_。 本章后面会大量使用 weighted input $z^l$。 Equation [(25)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn25) 有时会 被 written in terms of 这个 weighted input，即 $a^l = \sigma(z^l)$。还值得注意的是，$z^l$ 的 components 是 $z^l_j = \sum_k w^l_{jk} a^{l-1}_k+b^l_j$，也就是说，$z^l_j$ 就是 layer $l$ 中 neuron $j$ 的 activation function 的 weighted input。

### [我们对 cost function 所需的两个 assumptions](http://neuralnetworksanddeeplearning.com/chap2.html#the_two_assumptions_we_need_about_the_cost_function)

backpropagation 的目标是 compute cost function $C$ 的 partial derivatives $\partial C / \partial w$ 和 $\partial C / \partial b$，它们是 with respect to network 中任意 weight $w$ 或 bias $b$ 的。 为了让 backpropagation 能够 work，我们需要 make 两个主要的 assumptions，涉及 cost function 的 form。不过，在 stating 这些 assumptions 之前，心里先有一个 example cost function 会很 有帮助。我们会使用上一章的 quadratic cost function （参见 Equation [(6)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn6)）。按照 上一节的 notation，这个 quadratic cost 的 form 如下 

$$
\begin{array}{rcl} C = \frac{1}{2n} \sum_x \|y(x)-a^L(x)\|^2, \end{array}\tag{26}
$$

 其中：$n$ 是 training examples 的 total number；sum 是 over individual training examples $x$ 的；$y = y(x)$ 是 corresponding desired output；$L$ denotes 这个 network 中 layers 的 number；而 $a^L = a^L(x)$ 是一个 vector，其 activations 是这个 network output 的， 当 $x$ 被 input 时。

好的，那么，为了让 backpropagation 能够 applied，我们需要对 cost function， $C$，作出哪些 assumptions？我们需要的第一个 assumption 是，这个 cost function 可以 written as 一个 average $C = \frac{1}{n} \sum_x C_x$ over cost functions $C_x$，后者分别对应于 individual training examples，$x$。quadratic cost function 就是这种情况，其中单个 training example 的 cost 是 $C_x = \frac{1}{2} \|y-a^L \|^2$。这个 assumption 也会 hold true 于 本书中我们将遇到的所有其他 cost functions。

我们需要这个 assumption，是因为 backpropagation 实际上让我们能够 compute 单个 training example 的 partial derivatives $\partial C_x / \partial w$ 和 $\partial C_x / \partial b$。然后，我们通过 averaging over training examples 来 recover $\partial C / \partial w$ 和 $\partial C / \partial b$。实际上，考虑到这个 assumption，我们会 suppose 这个 training example $x$ 已经 fixed，并 drop 这个 $x$ subscript，将 cost $C_x$ writing as $C$。 我们最终会 put $x$ back in，但目前它只是一个 notational 上的麻烦，最好让它保持 implicit。

我们对 cost 作出的第二个 assumption 是，它可以 written as 一个 function of 来自 neural network 的 outputs：

![](../raw/media/d5461ea63cb234b75afdc18c24a4b52dfce352f3fe7aa7617e0b107c11dc7ecd.png)

例如，quadratic cost function satisfies 这个 requirement， 因为单个 training example $x$ 的 quadratic cost 可以 written as 

$$
\begin{array}{rcl} C = \frac{1}{2} \|y-a^L\|^2 = \frac{1}{2} \sum_j (y_j-a^L_j)^2, \end{array}\tag{27}
$$

 因此是一个 function of 这些 output activations。当然，这个 cost function 也 depends on 这个 desired output $y$，你可能会 想，为什么我们没有也 regarding 这个 cost as 一个 function of $y$。 不过，请记住，input training example $x$ 是 fixed，因此 output $y$ 也是一个 fixed parameter。具体来说，我们无法 通过以任何方式 changing 这些 weights 和 biases 来 modify 它， 也就是说，它不是 neural network learns 的东西。因此， regard $C$ as 一个仅涉及 output activations $a^L$ 的 function 是合理的，而 $y$ 只是一个帮助 define 那个 function 的 parameter。

### [这个 Hadamard product, $s \odot t$](http://neuralnetworksanddeeplearning.com/chap2.html#the_hadamard_product_$s_%5Codot_t$)

backpropagation algorithm 基于常见的 linear algebraic operations，例如 vector addition、multiplying 一个 vector by 一个 matrix，等等。不过，其中一个 operations 的使用稍微没那么 普遍。具体来说，suppose $s$ 和 $t$ 是两个具有 same dimension 的 vectors。然后，我们使用 $s \odot t$ 来 denote 这两个 vectors 的 _elementwise_ product。因此， $s \odot t$ 的 components 就是 $(s \odot t)_j = s_j t_j$。例如， 

$$
\begin{array}{rcl} \left[\begin{array}{c} 1 \\ 2 \end{array}\right] \odot \left[\begin{array}{c} 3 \\ 4\end{array} \right] = \left[ \begin{array}{c} 1 * 3 \\ 2 * 4 \end{array} \right] = \left[ \begin{array}{c} 3 \\ 8 \end{array} \right]. \end{array}\tag{28}
$$

 这种 elementwise multiplication 有时被称为 _Hadamard product_ 或 _Schur product_。我们会称它为 Hadamard product。好的 matrix libraries 通常 provide Hadamard product 的 fast implementations，这在 implementing backpropagation 时很有用。

### [backpropagation 背后的四个 fundamental equations](http://neuralnetworksanddeeplearning.com/chap2.html#the_four_fundamental_equations_behind_backpropagation)

Backpropagation 要理解的是，changing 一个 network 中的 weights 和 biases 如何 changes 这个 cost function。最终，这意味着 computing 这些 partial derivatives $\partial C / \partial w^l_{jk}$ 和 $\partial C / \partial b^l_j$。但为了 compute 它们，我们首先 introduce 一个 intermediate quantity，$\delta^l_j$，我们 call 它为 $l^{\rm th}$ layer 中 $j^{\rm th}$ neuron 的 _error_。 Backpropagation 会给我们一个 procedure 来 compute 这个 error $\delta^l_j$，然后会 relate $\delta^l_j$ to $\partial C / \partial w^l_{jk}$ 和 $\partial C / \partial b^l_j$。

为了理解 error 是如何 defined 的，想象我们的 neural network 中有一个小妖：

![](../raw/media/401c788efdb312347a24aa1fbcad851a8f351df7aa850d432384190675cb89a4.png)

这个小妖坐在 layer $l$ 的 $j^{\rm th}$ neuron 处。当这个 neuron 的 input 到来时，小妖就会干扰这个 neuron 的 operation。它 adds 一点 change $\Delta z^l_j$ to 这个 neuron 的 weighted input， 于是这个 neuron 不再 outputting $\sigma(z^l_j)$，而是 outputs $\sigma(z^l_j+\Delta z^l_j)$。这个 change propagates through 这个 network 中后续的 layers，最终 causing 这个 overall cost change by 一个 amount $\frac{\partial C}{\partial z^l_j} \Delta z^l_j$。

现在，这个小妖是个好心的小妖，正试图帮助你 improve 这个 cost，也就是说，它正试图 find 一个 $\Delta z^l_j$，使这个 cost smaller。Suppose $\frac{\partial C}{\partial z^l_j}$ 有一个 large value（可以是 positive，也可以是 negative）。那么，小妖就能够通过 choosing $\Delta z^l_j$，使其具有与 $\frac{\partial C}{\partial z^l_j}$ 的 opposite sign，来大幅 lower 这个 cost。 相比之下，如果 $\frac{\partial C}{\partial z^l_j}$ 是 close to zero，那么小妖 通过 perturbing 这个 weighted input $z^l_j$ 也无法大幅 improve 这个 cost。在小妖看来，这个 neuron 已经相当 near optimal\* \*当然，这只适用于 small changes $\Delta z^l_j$。我们会 assume 这个小妖是 constrained to make 这样的 small changes。。因此，从某种 heuristic 意义上 说，$\frac{\partial C}{\partial z^l_j}$ 是这个 neuron 中 error 的一个 measure。

受这个故事启发，我们 define layer $l$ 中 neuron $j$ 的 error $\delta^l_j$，方式如下： 

$$
\begin{array}{rcl} \delta^l_j \equiv \frac{\partial C}{\partial z^l_j}. \end{array}\tag{29}
$$

 按照我们通常的 conventions，我们使用 $\delta^l$ 来 denote 与 layer $l$ associated 的 errors 的 vector。Backpropagation 会给我们一种 为每个 layer computing $\delta^l$ 的方法，然后 relating 这些 errors to 真正关心的 quantities，$\partial C / \partial w^l_{jk}$ 和 $\partial C / \partial b^l_j$。

你可能会想，为什么小妖是在 changing 这个 weighted input $z^l_j$。 想象小妖 changing 这个 output activation $a^l_j$，当然似乎更自然；这样一来，我们就会 using $\frac{\partial C}{\partial a^l_j}$ 作为我们的 measure of error。实际上，如果你 这样做，情况会与下面的 discussion 非常相似。但这 会让 backpropagation 的 presentation 稍微更加 algebraically complicated。因此，我们仍然采用 $\delta^l_j = \frac{\partial C}{\partial z^l_j}$ 作为我们的 measure of error\* \*在 MNIST 这样的 classification problems 中，term "error" 有时 被用来指 classification failure rate。例如，如果 neural net correctly classifies 96.0 percent 的 digits，那么 error 就是 4.0 percent。显然，这与 我们的 $\delta$ vectors 有着很不一样的含义。实际使用中，你应该不难 分辨每次使用时指的是哪种含义。。

**Plan of attack:** Backpropagation 以四个 fundamental equations 为基础。这些 equations 共同给我们一种方法， 用于 computing 这个 error $\delta^l$ 和这个 cost function 的 gradient。我在下面 state 这四个 equations。不过，请注意：你 不应该期待立刻掌握这些 equations。这样的 期待会让人失望。实际上，这些 backpropagation equations 的内容非常丰富，要充分理解它们，就需要 大量时间和耐心，逐步深入探究这些 equations。好消息是，这种耐心会得到许多倍的 回报。因此，这个 section 中的 discussion 只是一个开始， 帮助你逐步透彻理解这些 equations。

下面预告一下，我们将在本章后面如何更深入地探究这些 equations：我会 [给出 这些 equations 的一个简短 proof](http://neuralnetworksanddeeplearning.com/chap2.html#proof_of_the_four_fundamental_equations_\(optional\))，帮助解释它们为什么是 true；我们会[restate 这些 equations](http://neuralnetworksanddeeplearning.com/chap2.html#the_backpropagation_algorithm)，使其呈现为 pseudocode 这种 algorithmic form，并且 [看看如何](http://neuralnetworksanddeeplearning.com/chap2.html#the_code_for_backpropagation)让这些 pseudocode 能够 implemented 为真正 running 的 Python code；此外，在 [本章最后的 section](http://neuralnetworksanddeeplearning.com/chap2.html#backpropagation_the_big_picture) 中，我们会形成一个 intuitive picture，理解 这些 backpropagation equations 的含义，以及人们可能如何从头 discover 它们。在这个过程中，我们会反复回到这四个 fundamental equations；随着理解加深，这些 equations 会开始让你感到熟悉，甚至可能觉得它们优美 而自然。

**output layer 中 error 的一个 equation，$\delta^L$：** $\delta^L$ 的 components 由以下内容 given by 

$$
\begin{array}{rcl} \delta^L_j = \frac{\partial C}{\partial a^L_j} \sigma'(z^L_j). \end{array}\tag{BP1}
$$

 这是一个非常自然的 expression。right 的第一个 term， $\partial C / \partial a^L_j$，只是 measures 这个 cost 作为第 $j^{\rm th}$ 个 output activation 的一个 function 时， changing 得有多 fast。例如，如果 $C$ 并不怎么 depend 于某个 output neuron，$j$， 那么 $\delta^L_j$ 就会是 small，这正是我们所预期的。 right 的第二个 term，$\sigma'(z^L_j)$，measures 这个 activation function $\sigma$ 在 $z^L_j$ 处 changing 得有多 fast。

请注意，[(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 中的所有内容都能够 easily computed。具体 来说，我们在 computing 这个 network 的 behaviour 时会 compute $z^L_j$， 而 compute $\sigma'(z^L_j)$ 只需要 small 的额外 overhead。当然，$\partial C / \partial a^L_j$ 的 exact form 会 depend on 这个 cost function 的 form。不过， 只要 cost function 是 known，那么 computing $\partial C / \partial a^L_j$ 应该就没什么困难。例如，如果我们使用的是 quadratic cost function，那么 $C = \frac{1}{2} \sum_j (y_j-a^L_j)^2$，因此 $\partial C / \partial a^L_j = (a_j^L-y_j)$， 显然它是 easily computable 的。

Equation [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 是 $\delta^L$ 的一个 componentwise expression。 这是一个完全可用的 expression，但并不是我们 为 backpropagation 所需的 matrix-based form。不过，很容易 rewrite 这个 equation 为一个 matrix-based form，如下 

$$
\begin{array}{rcl} \delta^L = \nabla_a C \odot \sigma'(z^L). \end{array}\tag{BP1a}
$$

 这里，$\nabla_a C$ 被 defined 为一个 vector，它的 components 是这些 partial derivatives $\partial C / \partial a^L_j$。 你可以认为 $\nabla_a C$ 在 expressing $C$ 的 rate of change with respect to 这些 output activations。 很容易看出，Equations [(BP1a)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1a) 和 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 是 equivalent，因此从现在起，我们会 用 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 来 interchangeably 指代这两个 equations。 作为一个 example，在 quadratic cost 的情况下，我们有 $\nabla_a C = (a^L-y)$，因此 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 的 fully matrix-based form becomes 

$$
\begin{array}{rcl} \delta^L = (a^L-y) \odot \sigma'(z^L). \end{array}\tag{30}
$$

 可以看到，这个 expression 中的一切都有一个很好的 vector form， 而且都很容易借助 Numpy 这样的 library 来 computed。

**一个 error $\delta^l$ 的 equation，in terms of 下一 layer 的 error $\delta^{l+1}$：** 具体来说 

$$
\begin{array}{rcl} \delta^l = ((w^{l+1})^T \delta^{l+1}) \odot \sigma'(z^l), \end{array}\tag{BP2}
$$

 其中，$(w^{l+1})^T$ 是 weight matrix $w^{l+1}$ 的 transpose，这个 weight matrix 属于 $(l+1)^{\rm th}$ layer。 这个 equation 看起来很复杂，但 每个 element 都有很好的 interpretation。 Suppose 我们知道 error $\delta^{l+1}$，它位于 $l+1^{\rm th}$ layer。当我们 apply transpose weight matrix $(w^{l+1})^T$ 时，在直觉上可以认为 这是在 moving 这个 error _backward_ 穿过 network，从而给出 某种关于 $l^{\rm th}$ layer 的 output 处的 error 的 measure。 接着，我们 take 这个 Hadamard product $\odot \sigma'(z^l)$。 这会 moves 这个 error backward，穿过 layer $l$ 的 activation function， 从而给出 layer $l$ 的 weighted input 中的 error $\delta^l$。

通过 combining [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2) 与 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1)，我们可以 compute 这个 error $\delta^l$，它可以属于 network 中的任意 layer。 我们首先 用 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 来 compute $\delta^L$，然后 apply Equation [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2) 来 compute $\delta^{L-1}$，接着 再次用 Equation [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2) 来 compute $\delta^{L-2}$，依此类推，一直 沿着 network 向回进行。

**一个关于 cost 的 rate of change with respect to network 中任意 bias 的 equation：** 具体来说： 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b^l_j} = \delta^l_j. \end{array}\tag{BP3}
$$

 也就是说，error $\delta^l_j$ 是 _exactly equal_ to 这个 rate of change $\partial C / \partial b^l_j$。 这是个好消息，因为 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 和 [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2) 已经告诉了我们如何 compute $\delta^l_j$。 我们可以用 shorthand 来 rewrite [(BP3)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP3)，如下 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b} = \delta, \end{array}\tag{31}
$$

 其中，默认 $\delta$ 是在与 bias $b$ 相同的 neuron 处 evaluated 的。

**一个关于 cost 的 rate of change with respect to network 中任意 weight 的 equation：** 具体来说： 

$$
\begin{array}{rcl} \frac{\partial C}{\partial w^l_{jk}} = a^{l-1}_k \delta^l_j. \end{array}\tag{BP4}
$$

 这告诉我们如何 compute 这些 partial derivatives $\partial C / \partial w^l_{jk}$，in terms of quantities $\delta^l$ 和 $a^{l-1}$，而我们已经知道如何 compute 它们。 这个 equation 可以用 一种 less index-heavy notation 来 rewritten，如下 

$$
\begin{array}{rcl} \frac{\partial C}{\partial w} = a_{\rm in} \delta_{\rm out}, \end{array}\tag{32}
$$

 其中，默认 $a_{\rm in}$ 是这个 neuron 的 activation，该 neuron 是 weight $w$ 的 input，而 $\delta_{\rm out}$ 是这个 neuron 的 error， 该 neuron 是 weight $w$ 的 output。 Zooming in，只看 weight $w$ 以及由这个 weight connected 的两个 neurons，我们可以 将其 depict 为：

![](../raw/media/7ee0993c769e35bc2c77d3cc0456da84888a6ea626e3a121aca6cd4c51e00238.png)

Equation [(32)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn32) 的一个很好的 consequence 是， 当 activation $a_{\rm in}$ 是 small 时，$a_{\rm in} \approx 0$，gradient term $\partial C / \partial w$ 也会 tend to be small。 在这种情况下，我们会说这个 weight _learns slowly_， 意思是它在 gradient descent 期间并没有 changing much。 换个 说法，[(BP4)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4) 的一个 consequence 是，weights output from low-activation neurons 会 learn slowly。

沿着这个思路，还可以得到其他认识， 它们来自 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1)\-[(BP4)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4)。 我们先来看 output layer。 Consider [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 中的 term $\sigma'(z^L_j)$。 Recall 上一章的 [sigmoid function 的 graph](http://neuralnetworksanddeeplearning.com/chap1.html#sigmoid_graph)，其中 $\sigma$ function 会 becomes very flat，当 $\sigma(z^L_j)$ 是 approximately $0$ 或 $1$ 时。 当这种情况 发生时，我们会有 $\sigma'(z^L_j) \approx 0$。 因此，可以得出的认识是， final layer 中的一个 weight 会 learn slowly，如果 output neuron 是 low activation ($\approx 0$) 或 high activation ($\approx 1$)。 在这种情况下，通常会说这个 output neuron 已经 _saturated_，因此，这个 weight 已经 stopped learning（或者 正在 learning slowly）。 类似的说法也 hold 于 output neuron 的 biases。

对于更前面的 layers，我们也能得到类似的认识。 具体来说， 注意 [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2) 中的 $\sigma'(z^l)$ term。 这意味着， 如果 neuron 是 near saturation，$\delta^l_j$ 就有可能 get small。 而这又意味着，任何 weights input to 一个 saturated neuron 都会 learn slowly\* \*如果 ${w^{l+1}}^T \delta^{l+1}$ 有 large enough entries 来 compensate for $\sigma'(z^l_j)$ 的 smallness，这个 reasoning 就不会 hold。 但我说的是总体 趋势。。

总的来说，我们已经知道，一个 weight 会 learn slowly，如果 input neuron 是 low-activation，或者 output neuron 已经 saturated， 即，是 high- or low-activation。

这些观察都不太令人惊讶。 不过，它们 有助于改善我们的 mental model，让我们理解 neural network learns 时发生的事情。 此外，我们还可以反过来运用这种 reasoning。 这 四个 fundamental equations 对任意 activation function 都 hold，而不只是 standard sigmoid function（这是因为，正如 我们马上会看到的，proofs 并不 use $\sigma$ 的任何 special properties）。 因此，我们可以用这些 equations 来 _design_ 具有某些理想 learning properties 的 activation functions。 举一个 example 来说明这个想法，假设我们 choose 一个 (non-sigmoid) activation function $\sigma$，使得 $\sigma'$ 是 always positive，而且从不 gets close to zero。 这就会 prevent 普通 sigmoid neurons 在 saturate 时发生的 slow-down of learning。 在本书后面，我们会看到一些 examples，其中 activation function 会经过这种 modification。 记住这四个 equations [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1)\-[(BP4)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4)，有助于解释为什么会尝试这样的 modifications，以及它们可能产生什么影响。

![](../raw/media/0cb35ef88620ed71d94d18e2283feef69d31b55e8b1a1285925aa191ae7fe9f0.png)

#### [Problem](http://neuralnetworksanddeeplearning.com/chap2.html#problem_543309)

*   **backpropagation 的 equations 的 Alternate presentation：** 我已经使用 Hadamard product 陈述了 backpropagation 的 equations（尤其是 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 和 [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2)）。如果你不习惯 Hadamard product，这种 presentation 可能 让你感到不安。还有 一种 alternative approach，它基于 conventional matrix multiplication，一些读者可能会觉得它很有启发。（1）Show 以下结论：[(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 可以被 rewritten 为 
    
    $$
    \begin{array}{rcl} \delta^L = \Sigma'(z^L) \nabla_a C, \end{array}\tag{33}
    $$
    
     其中，$\Sigma'(z^L)$ 是一个 square matrix，它的 diagonal entries 是 values $\sigma'(z^L_j)$，而它的 off-diagonal entries 是 zero。请注意，这个 matrix 通过 conventional matrix multiplication acts on $\nabla_a C$。（2）Show 以下结论：[(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2) 可以被 rewritten 为 
    
    $$
    \begin{array}{rcl} \delta^l = \Sigma'(z^l) (w^{l+1})^T \delta^{l+1}. \end{array}\tag{34}
    $$
    
     （3）通过 combining observations（1）和（2），show 以下结论： 
    
    $$
    \begin{array}{rcl} \delta^l = \Sigma'(z^l) (w^{l+1})^T \ldots \Sigma'(z^{L-1}) (w^L)^T \Sigma'(z^L) \nabla_a C \end{array}\tag{35}
    $$
    
     对熟悉 matrix multiplication 的读者而言，这个 equation 可能 比 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 和 [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2) 更容易理解。我之所以 一直关注 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1) 和 [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2)，是因为这种 approach 实际上可以更 faster 地 implement numerically。

### [四个 fundamental equations 的 Proof（可选）](http://neuralnetworksanddeeplearning.com/chap2.html#proof_of_the_four_fundamental_equations_\(optional\))

现在我们将 prove 这四个 fundamental equations [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1)\-[(BP4)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4)。这四个都是 来自 multivariable calculus 的 chain rule 的 consequences。如果你熟悉 这个 chain rule，那么我强烈建议你在继续阅读之前，尝试自己完成 这个 derivation。

我们先来看 Equation [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1)，它 gives 一个关于 output error $\delta^L$ 的 expression。要 prove 这个 equation，请回想，根据 definition， 

$$
\begin{array}{rcl} \delta^L_j = \frac{\partial C}{\partial z^L_j}. \end{array}\tag{36}
$$

 通过 Applying 这个 chain rule，我们可以用关于 output activations 的 partial derivatives 来 re-express 上述 partial derivative， 

$$
\begin{array}{rcl} \delta^L_j = \sum_k \frac{\partial C}{\partial a^L_k} \frac{\partial a^L_k}{\partial z^L_j}, \end{array}\tag{37}
$$

 其中，这个 sum 遍及 output layer 中的所有 neurons $k$。当然， $k^{\rm th}$ neuron 的 output activation $a^L_k$ 在 $k = j$ 时仅 depends on $j^{\rm th}$ neuron 的 weighted input $z^L_j$。因此，当 $k \neq j$ 时，$\partial a^L_k / \partial z^L_j$ vanishes。于是，我们可以 simplify 上一个 equation 为 

$$
\begin{array}{rcl} \delta^L_j = \frac{\partial C}{\partial a^L_j} \frac{\partial a^L_j}{\partial z^L_j}. \end{array}\tag{38}
$$

 回想起 $a^L_j = \sigma(z^L_j)$，右边的第二个 term 可以被 written 为 $\sigma'(z^L_j)$，而这个 equation becomes 

$$
\begin{array}{rcl} \delta^L_j = \frac{\partial C}{\partial a^L_j} \sigma'(z^L_j), \end{array}\tag{39}
$$

 这正是以 component form 表示的 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1)。

接下来，我们将 prove [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2)，它 gives 一个关于 error $\delta^l$ 的 equation，用的是下一个 layer 的 error $\delta^{l+1}$。 为此，我们希望用 $\delta^{l+1}_k = \partial C / \partial z^{l+1}_k$ 来 rewrite $\delta^l_j = \partial C / \partial z^l_j$。 我们可以使用 chain rule 做到这一点， 

$$
\begin{array}{rcll} \delta^l_j & = & \frac{\partial C}{\partial z^l_j} &\quad\text{(40)}\\ & = & \sum_k \frac{\partial C}{\partial z^{l+1}_k} \frac{\partial z^{l+1}_k}{\partial z^l_j} &\quad\text{(41)}\\ & = & \sum_k \frac{\partial z^{l+1}_k}{\partial z^l_j} \delta^{l+1}_k, &\quad\text{(42)}\end{array}
$$

 其中，在最后一行，我们已经 interchanged 右侧的两个 terms，并 substituted $\delta^{l+1}_k$ 的 definition。 要 evaluate 最后一行的第一个 term，请注意 

$$
\begin{array}{rcl} z^{l+1}_k = \sum_j w^{l+1}_{kj} a^l_j +b^{l+1}_k = \sum_j w^{l+1}_{kj} \sigma(z^l_j) +b^{l+1}_k. \end{array}\tag{43}
$$

 通过 Differentiating，我们 obtain 

$$
\begin{array}{rcl} \frac{\partial z^{l+1}_k}{\partial z^l_j} = w^{l+1}_{kj} \sigma'(z^l_j). \end{array}\tag{44}
$$

 通过 Substituting 回 [(42)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn42)，我们 obtain 

$$
\begin{array}{rcl} \delta^l_j = \sum_k w^{l+1}_{kj} \delta^{l+1}_k \sigma'(z^l_j). \end{array}\tag{45}
$$

 这正是以 component form written 的 [(BP2)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP2)。

我们要 prove 的最后两个 equations 是 [(BP3)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP3) 和 [(BP4)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4)。它们也 follow from 这个 chain rule，其方式 与上面两个 equations 的 proofs 相似。我把它们留给你， 作为一个 exercise。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap2.html#exercise_522523)

*   Prove Equations [(BP3)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP3) 和 [(BP4)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4)。

至此，backpropagation 的四个 fundamental equations 的 proof 就 完成了。这个 proof 可能显得 complicated。但它其实 只是仔细 applying 这个 chain rule 的结果。稍微不那么 简略地说，我们可以把 backpropagation 看作一种 computing cost function 的 gradient 的方法，其方式是 systematically applying 来自 multi-variable calculus 的 chain rule。backpropagation 实际上就只有这些 内容——其余都是细节。

### [这个 backpropagation algorithm](http://neuralnetworksanddeeplearning.com/chap2.html#the_backpropagation_algorithm)

这些 backpropagation equations 为我们提供了一种 computing 这个 cost function 的 gradient 的方法。让我们以 algorithm 的 形式明确写出它：

1.  **Input $x$：**为 input layer Set 相应的 activation $a^{1}$。

*   **Feedforward：**对于每个 $l = 2, 3, \ldots, L$，compute $z^{l} = w^l a^{l-1}+b^l$ 和 $a^{l} = \sigma(z^{l})$。

*   **Output error $\delta^L$：**Compute 这个 vector $\delta^{L} = \nabla_a C \odot \sigma'(z^L)$。

*   **Backpropagate 这个 error：**对于每个 $l = L-1, L-2, \ldots, 2$，compute $\delta^{l} = ((w^{l+1})^T \delta^{l+1}) \odot \sigma'(z^{l})$。

*   **Output：**这个 cost function 的 gradient 是 given by $\frac{\partial C}{\partial w^l_{jk}} = a^{l-1}_k \delta^l_j$ 和 $\frac{\partial C}{\partial b^l_j} = \delta^l_j$。

通过 Examining 这个 algorithm，你可以明白为什么它被称为 _back_propagation。我们 compute 这些 error vectors $\delta^l$ backward，从 final layer 开始。我们正在 going through 这个 network backward，这可能显得奇怪。 但如果你想想 backpropagation 的 proof，这种 backward movement 就是以下 事实的 consequence：这个 cost 是一个关于 network 的 outputs 的 function。要 理解这个 cost 如何随较早的 weights 和 biases 而 varies，我们需要 反复 apply 这个 chain rule，working backward through 各个 layers，以 obtain 可用的 expressions。

#### [Exercises](http://neuralnetworksanddeeplearning.com/chap2.html#exercises_675621)

*   **带有 single modified neuron 的 Backpropagation** 假设我们 modify 一个 feedforward network 中的 single neuron，使这个 neuron 的 output 是 given by $f(\sum_j w_j x_j + b)$，其中 $f$ 是某个 不同于 sigmoid 的 function。在这种情况下，我们应该如何 modify 这个 backpropagation algorithm？

*   **带有 linear neurons 的 Backpropagation** 假设我们在整个 network 中 replace 通常的 non-linear $\sigma$ function with $\sigma(z) = z$。 针对这种情况，Rewrite 这个 backpropagation algorithm。

如我上面所述，backpropagation algorithm computes 这个 cost function 针对 single training example 的 gradient，$C = C_x$. 在实践中，通常会 combine backpropagation 与一种 learning algorithm，例如 stochastic gradient descent，在其中我们 compute 许多 training examples 的 gradient。具体来说，given 一个 mini-batch，其中有 $m$ 个 training examples，以下 algorithm applies 一个基于该 mini-batch 的 gradient descent learning step：

1.  **Input 一个由 training examples 组成的 set**

*   **对于每个 training example $x$：** Set 其 corresponding input activation $a^{x,1}$，并 perform 以下 steps：

*   **Feedforward：** 对于每个 $l = 2, 3, \ldots, L$，compute $z^{x,l} = w^l a^{x,l-1}+b^l$ 和 $a^{x,l} = \sigma(z^{x,l})$。

*   **Output error $\delta^{x,L}$：** Compute 这个 vector $\delta^{x,L} = \nabla_a C_x \odot \sigma'(z^{x,L})$。

*   **Backpropagate 这个 error：** 对于每个 $l = L-1, L-2, \ldots, 2$，compute $\delta^{x,l} = ((w^{l+1})^T \delta^{x,l+1}) \odot \sigma'(z^{x,l})$。

*   **Gradient descent：** 对于每个 $l = L, L-1, \ldots, 2$， update 这些 weights，按照 rule $w^l \rightarrow w^l-\frac{\eta}{m} \sum_x \delta^{x,l} (a^{x,l-1})^T$，以及这些 biases，按照 rule $b^l \rightarrow b^l-\frac{\eta}{m} \sum_x \delta^{x,l}$。

当然，要在实践中 implement stochastic gradient descent，你 还需要一个 outer loop，用于 generating 由 training examples 组成的 mini-batches， 以及一个 outer loop，用于 stepping through training 的 multiple epochs。我为 简洁起见省略了它们。

### [backpropagation 的 code](http://neuralnetworksanddeeplearning.com/chap2.html#the_code_for_backpropagation)

在 abstract 层面理解 backpropagation 后，我们现在可以 理解上一章中 used 来 implement backpropagation 的 code。回想 [那一 章](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits)，这个 code contained 在 `update_mini_batch` 和 `backprop` methods 中，它们属于 `Network` class。这些 methods 的 code 是上面所述 algorithm 的 direct translation 。具体来说，`update_mini_batch` method updates `Network` 的 weights 和 biases，方法是 computing 当前 由 training examples 组成的 `mini_batch` 的 gradient：

class Network(object):
...
    def update\_mini\_batch(self, mini\_batch, eta):
        """Update the network's weights and biases by applying
        gradient descent using backpropagation to a single mini batch.
        The "mini\_batch" is a list of tuples "(x, y)", and "eta"
        is the learning rate."""
        nabla\_b \= \[np.zeros(b.shape) for b in self.biases\]
        nabla\_w \= \[np.zeros(w.shape) for w in self.weights\]
        for x, y in mini\_batch:
            delta\_nabla\_b, delta\_nabla\_w \= self.backprop(x, y)
            nabla\_b \= \[nb+dnb for nb, dnb in zip(nabla\_b, delta\_nabla\_b)\]
            nabla\_w \= \[nw+dnw for nw, dnw in zip(nabla\_w, delta\_nabla\_w)\]
        self.weights \= \[w\-(eta/len(mini\_batch))\*nw 
                        for w, nw in zip(self.weights, nabla\_w)\]
        self.biases \= \[b\-(eta/len(mini\_batch))\*nb 
                       for b, nb in zip(self.biases, nabla\_b)\]

大部分工作由这一行完成： `delta_nabla_b, delta_nabla_w = self.backprop(x, y)`，它 uses 这个 `backprop` method 来 figure out partial derivatives $\partial C_x / \partial b^l_j$ 和 $\partial C_x / \partial w^l_{jk}$。`backprop` method closely follows 上一节的 algorithm 。其中有一个小改动——我们 use 一种略有 不同的 approach 来 indexing 这些 layers。做这个改动是为了 利用 Python 的一个 feature，即 use negative list indices 从一个 list 的 end 开始 count backward，所以，例如， `l[-3]` 是 list `l` 中的 third last entry。下面是 `backprop` 的 code，以及几个 helper functions，它们 被 used 来 compute $\sigma$ function、derivative $\sigma'$， 以及 cost function 的 derivative。有了这些内容，你 应该可以独立理解这些 code。如果 有不明白的地方，可以参考 [这个 code 的原始 description（及 complete listing）](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits)。

class Network(object):
...
   def backprop(self, x, y):
        """Return a tuple "(nabla\_b, nabla\_w)" representing the
        gradient for the cost function C\_x.  "nabla\_b" and
        "nabla\_w" are layer-by-layer lists of numpy arrays, similar
        to "self.biases" and "self.weights"."""
        nabla\_b \= \[np.zeros(b.shape) for b in self.biases\]
        nabla\_w \= \[np.zeros(w.shape) for w in self.weights\]
        \# feedforward
        activation \= x
        activations \= \[x\] \# list to store all the activations, layer by layer
        zs \= \[\] \# list to store all the z vectors, layer by layer
        for b, w in zip(self.biases, self.weights):
            z \= np.dot(w, activation)+b
            zs.append(z)
            activation \= sigmoid(z)
            activations.append(activation)
        \# backward pass
        delta \= self.cost\_derivative(activations\[\-1\], y) \* \\
            sigmoid\_prime(zs\[\-1\])
        nabla\_b\[\-1\] \= delta
        nabla\_w\[\-1\] \= np.dot(delta, activations\[\-2\].transpose())
        \# Note that the variable l in the loop below is used a little
        \# differently to the notation in Chapter 2 of the book.  Here,
        \# l = 1 means the last layer of neurons, l = 2 is the
        \# second-last layer, and so on.  It's a renumbering of the
        \# scheme in the book, used here to take advantage of the fact
        \# that Python can use negative indices in lists.
        for l in xrange(2, self.num\_layers):
            z \= zs\[\-l\]
            sp \= sigmoid\_prime(z)
            delta \= np.dot(self.weights\[\-l+1\].transpose(), delta) \* sp
            nabla\_b\[\-l\] \= delta
            nabla\_w\[\-l\] \= np.dot(delta, activations\[\-l\-1\].transpose())
        return (nabla\_b, nabla\_w)

...

    def cost\_derivative(self, output\_activations, y):
        """Return the vector of partial derivatives \\partial C\_x /
        \\partial a for the output activations."""
        return (output\_activations\-y) 

def sigmoid(z):
    """The sigmoid function."""
    return 1.0/(1.0+np.exp(\-z))

def sigmoid\_prime(z):
    """Derivative of the sigmoid function."""
    return sigmoid(z)\*(1\-sigmoid(z))

#### [Problem](http://neuralnetworksanddeeplearning.com/chap2.html#problem_269962)

*   **针对一个 mini-batch 上的 backpropagation 的 Fully matrix-based approach** 我们对 stochastic gradient descent 的 implementation 会 loops over 一个 mini-batch 中的 training examples。可以 modify 这个 backpropagation algorithm，使它 simultaneously computes 一个 mini-batch 中所有 training examples 的 gradients。思路是， 不必 beginning 于 single input vector $x$，我们可以 begin 于一个 matrix $X = [x_1 x_2 \ldots x_m]$，其 columns 是这个 mini-batch 中的 vectors。我们通过 multiplying by 这些 weight matrices、adding 一个适合 bias terms 的 matrix， 以及 applying 这个 sigmoid function everywhere 来 forward-propagate。我们以 类似方式 backpropagate。请针对这个 backpropagation algorithm 的 approach Explicitly write out pseudocode。Modify `network.py`，使它 uses 这个 fully matrix-based approach。这个 approach 的优点在于，它充分利用了现代的 linear algebra libraries。因此，它可以比 looping over 这个 mini-batch 要 faster 得多。（例如，在我的笔记本电脑上， 当它在上一章讨论过的那类 MNIST classification problems 上 run 时，speedup 约为 factor of two。）在 实践中，所有专业的 backpropagation libraries 都 use 这种 fully matrix-based approach 或某种 variant。

### [从什么意义上说 backpropagation 是一个 fast algorithm？](http://neuralnetworksanddeeplearning.com/chap2.html#in_what_sense_is_backpropagation_a_fast_algorithm)

从什么意义上说 backpropagation 是一个 fast algorithm？为了回答这个 问题，我们来考虑 computing 这个 gradient 的另一种 approach。 想象一下，那时正是 neural networks research 的早期。也许是 1950s 或 1960s，而你是世界上第一个想到 using gradient descent 来 learn 的人！但为了让这个想法行得通，你 需要一种 computing 这个 cost function 的 gradient 的方法。你回想 自己关于 calculus 的知识，决定看看能否 use 这个 chain rule 来 compute 这个 gradient。但尝试一番之后， algebra 看起来 complicated，你感到气馁。于是你 尝试寻找另一种 approach。你决定 regard 这个 cost 为 关于 weights $C = C(w)$ alone 的 function（我们稍后再回到 biases ）。你 number 这些 weights 为 $w_1, w_2, \ldots$，并希望 compute 某个特定 weight $w_j$ 的 $\partial C / \partial w_j$。 一种显而易见的方法是 use 这个 approximation 

$$
\begin{array}{rcl} \frac{\partial C}{\partial w_{j}} \approx \frac{C(w+\epsilon e_j)-C(w)}{\epsilon}, \end{array}\tag{46}
$$

 其中 $\epsilon > 0$ 是一个 small positive number，而 $e_j$ 是沿 $j^{\rm th}$ direction 的 unit vector。换句话说，我们可以通过 computing 这个 cost $C$，针对 $w_j$ 的 two 个略有 不同的 values，再 applying Equation [(46)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn46)，来 estimate $\partial C / \partial w_j$。同样的思路也能让我们 compute 这些 partial derivatives $\partial C / \partial b$ with respect to 这些 biases。

这个 approach 看起来很有希望。它是 simple conceptually，而且 只用几行 code 就极其容易 implement。 当然，它看起来比 using 这个 chain rule 来 compute 这个 gradient 的想法更有希望！

遗憾的是，尽管这个 approach 看起来很有希望，但当你 implement 这个 code 时，会发现它极其 slow。要理解 原因，想象我们的 network 中有 million 个 weights。那么，对于每个 distinct weight $w_j$，我们都需要 compute $C(w+\epsilon e_j)$，以便 compute $\partial C / \partial w_j$。这意味着，为了 compute 这个 gradient，我们需要 compute 这个 cost function 共 million 次， 需要通过 network 进行 million 次 forward passes（每个 training example）。我们还需要 compute $C(w)$，所以总共要 通过 network 进行 million and one 次 passes。

backpropagation 的巧妙之处在于，它让我们能够 仅用通过 network 的 one forward pass，就 simultaneously compute _所有_ partial derivatives $\partial C / \partial w_j$， 随后再通过 network 进行 one backward pass。粗略地说， 这个 backward pass 的 computational cost 大约是 same as 这个 forward pass\* \*这应该是可信的，不过需要一些 analysis 才能作出严谨的陈述。它之所以可信，是因为 forward pass 中的 dominant computational cost 是 multiplying by 这些 weight matrices，而 backward pass 中则是 multiplying by 这些 weight matrices 的 transposes。这些 operations 显然 具有 similar computational cost。。因此，backpropagation 的 total cost 是 roughly same as 只 making two forward passes 通过 network。Compare 这个结果与基于 [(46)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn46) 的 approach 所需的 million and one 次 forward passes！所以，尽管 backpropagation 看起来比基于 [(46)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn46) 的 approach 是 superficially more complex，它实际上却要 faster 得多得多。

人们在 1986 首次充分认识到这个 speedup，它极大地 expanded neural networks 能够 solve 的 problems 的 range。 这进而引发了人们 using neural networks 的热潮。当 然，backpropagation 并非万能药。即使在 1980s 后期， 人们也遇到了 limits，尤其是在尝试 use backpropagation 来 train deep neural networks 时，即具有 许多 hidden layers 的 networks。在本书后面，我们将看到现代 computers 和一些巧妙的新想法如何让我们如今能够 use backpropagation 来 train 这样的 deep neural networks。

### [Backpropagation: 全貌](http://neuralnetworksanddeeplearning.com/chap2.html#backpropagation_the_big_picture)

按照我刚才的解释，backpropagation 带来了两个谜团。 首先， 这个 algorithm 到底在做什么？ 我们已经描绘了 error 从 output 被 backpropagated 的图景。 但我们能否再深入一些， 并对我们进行所有这些 matrix 和 vector multiplications 时所发生的事情建立更多 intuition？ 第二个谜团是， 最初究竟会有人如何发现 backpropagation？ follow 一个 algorithm 中的 steps，甚至 follow 说明这个 algorithm works 的 proof，是一回事。 但这并不意味着你 对这个 problem 理解得如此透彻，以至于最初就能发现这个 algorithm。 有没有一种合理的 reasoning 思路， 能够引导你发现 backpropagation algorithm？ 在 本节中，我会解答这两个谜团。

为了增进我们对这个 algorithm 所做事情的 intuition，让我们 设想，我们对 network 中某个 weight 做出了一个 small change $\Delta w^l_{jk}$，即 $w^l_{jk}$：

![](../raw/media/f9cb46176599270a2eaeab1fca78cd96e2cc15770d24d4ec9ec60802fc23909c.png)

weight 中的这个 change 会 cause 来自 corresponding neuron 的 output activation 中的一个 change：

![](../raw/media/f2c72b6e4532c2dfd894e8334887bb00856dbe8f0438b112c3885ab1cc90a231.png)

这又会 cause 下一个 layer 中 _所有_ activations 的一个 change：

![](../raw/media/ffd5e47b655d4e0df90cbfe10fcac6b74808d96ace4e13d2a9315193e755ef03.png)

这些 changes 又会 cause 下一个 layer 中的 changes，随后是 再下一个 layer，如此继续，一直到 causing final layer 中的一个 change，随后是 cost function 中的一个 change：

![](../raw/media/265408b2541f388651d4a9cbaf65e23fff0d9e7c23eb73ebf48370126bdfd103.png)

cost 中的 change $\Delta C$ 通过这个 equation related to weight 中的 change $\Delta w^l_{jk}$ 

$$
\begin{array}{rcl} \Delta C \approx \frac{\partial C}{\partial w^l_{jk}} \Delta w^l_{jk}. \end{array}\tag{47}
$$

 这表明，computing $\frac{\partial C}{\partial w^l_{jk}}$ 的一种可能方法，是仔细 track 一个 small change 如何从 $w^l_{jk}$ propagates，从而 cause $C$ 中的一个 small change。 如果我们能做到 这一点，并且在整个过程中谨慎地 express 所有内容，使用 easily computable quantities 来表达，也就是 in terms of 这些 quantities，那么我们应该能够 compute $\partial C / \partial w^l_{jk}$。

让我们试着这样做。 这个 change $\Delta w^l_{jk}$ causes 一个 small change $\Delta a^{l}_j$，发生在 $j^{\rm th}$ neuron 的 activation 中，而该 neuron 位于 $l^{\rm th}$ layer。 这个 change 是 given by 

$$
\begin{array}{rcl} \Delta a^l_j \approx \frac{\partial a^l_j}{\partial w^l_{jk}} \Delta w^l_{jk}. \end{array}\tag{48}
$$

 activation 中的 change $\Delta a^l_{j}$ 会 cause 下一个 layer，也就是 $(l+1)^{\rm th}$ layer 中 _所有_ activations 的 changes。 我们将专注于这些 activations 中 single 一个如何被 affected，比如 $a^{l+1}_q$，

![](../raw/media/7f1c2a8be67386ebc8c90c359e237a099155373053f5c5cbcb8772dd93f95337.png)

事实上，它会 cause 以下 change： 

$$
\begin{array}{rcl} \Delta a^{l+1}_q \approx \frac{\partial a^{l+1}_q}{\partial a^l_j} \Delta a^l_j. \end{array}\tag{49}
$$

 Substituting in Equation [(48)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn48) 中的 expression 后， 我们 get： 

$$
\begin{array}{rcl} \Delta a^{l+1}_q \approx \frac{\partial a^{l+1}_q}{\partial a^l_j} \frac{\partial a^l_j}{\partial w^l_{jk}} \Delta w^l_{jk}. \end{array}\tag{50}
$$

 当然，change $\Delta a^{l+1}_q$ 又会 cause 下一个 layer 中的 activations 的 changes。 事实上，我们可以设想一条 path， 从 $w^l_{jk}$ 一直穿过 network 到 $C$，每个 activation 中的 change 都 causing 下一个 activation 中的一个 change，并且 最终在 output 处引起 cost 中的一个 change。 如果这条 path goes through activations $a^l_j, a^{l+1}_q, \ldots, a^{L-1}_n, a^L_m$，那么 resulting expression 是 

$$
\begin{array}{rcl} \Delta C \approx \frac{\partial C}{\partial a^L_m} \frac{\partial a^L_m}{\partial a^{L-1}_n} \frac{\partial a^{L-1}_n}{\partial a^{L-2}_p} \ldots \frac{\partial a^{l+1}_q}{\partial a^l_j} \frac{\partial a^l_j}{\partial w^l_{jk}} \Delta w^l_{jk}, \end{array}\tag{51}
$$

 也就是说，我们 picked up 了一个 $\partial a / \partial a$ type term，来对应 每一个我们 passed through 的 additional neuron，此外还有末尾的 $\partial C/\partial a^L_m$ term。 这 represents $C$ 中的 change， 它是由沿着这条特定 path 穿过 network 的 activations 中的 changes 引起的。 当然，存在许多 paths，使得 $w^l_{jk}$ 中的一个 change 可以 propagate，从而 affect cost，而我们一直 只考虑一条 single path。 要 compute $C$ 中的 total change， 我们应该 sum over weight 与 final cost 之间所有 possible paths，这样的想法是合理的，即 

$$
\begin{array}{rcl} \Delta C \approx \sum_{mnp\ldots q} \frac{\partial C}{\partial a^L_m} \frac{\partial a^L_m}{\partial a^{L-1}_n} \frac{\partial a^{L-1}_n}{\partial a^{L-2}_p} \ldots \frac{\partial a^{l+1}_q}{\partial a^l_j} \frac{\partial a^l_j}{\partial w^l_{jk}} \Delta w^l_{jk}, \end{array}\tag{52}
$$

 其中，我们已经 summed over 沿着这条 path 的 intermediate neurons 的所有 possible choices。 Comparing with [(47)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn47)，我们 看出 

$$
\begin{array}{rcl} \frac{\partial C}{\partial w^l_{jk}} = \sum_{mnp\ldots q} \frac{\partial C}{\partial a^L_m} \frac{\partial a^L_m}{\partial a^{L-1}_n} \frac{\partial a^{L-1}_n}{\partial a^{L-2}_p} \ldots \frac{\partial a^{l+1}_q}{\partial a^l_j} \frac{\partial a^l_j}{\partial w^l_{jk}}. \end{array}\tag{53}
$$

 现在，Equation [(53)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn53) 看起来很 complicated。 不过， 它有一个很好的 intuitive interpretation。 我们正在 computing $C$ 的 rate of change，with respect to network 中的某个 weight。 这个 equation 告诉我们，network 中两个 neurons 之间的每条 edge 都 associated with 一个 rate factor，它就是一个 neuron 的 activation 的 partial derivative，with respect to 另一个 neuron 的 activation。 从第一个 weight 到第一个 neuron 的 edge 有一个 rate factor $\partial a^{l}_j / \partial w^l_{jk}$。 一条 path 的 rate factor 就是沿着这条 path 的 rate factors 的 product。 而 total rate of change $\partial C / \partial w^l_{jk}$ 就是所有从 initial weight 到 final cost 的 paths 的 rate factors 的 sum。 这里用 一条 single path 来说明这个 procedure：

![](../raw/media/db43bda7af5f7deb91b2658ac2dd23753ace62e41a648410622d0db7db3d9810.png)

到目前为止，我一直提供的是一个 heuristic argument，是一种思考方式， 用来理解在你 perturb network 中的一个 weight 时发生了什么。 让我勾勒一种思路，你可以用它进一步发展 这个 argument。 首先，你可以 derive 所有 individual partial derivatives 的 explicit expressions，它们位于 Equation [(53)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn53) 中。 只需用一点 calculus，就很容易做到。 完成之后，你就可以试着弄清如何 write 所有 sums over indices as matrix multiplications。 这件事 做起来很繁琐，需要一些毅力，但不需要 非凡的洞察力。 做完这些，并尽可能 simplifying 之后， 你会发现，最终得到的恰好就是 backpropagation algorithm！ 因此，你可以将 backpropagation algorithm 理解为提供了一种 computing 方法，来求 sum over 所有这些 paths 的 rate factor。 或者，稍微换一种 说法，backpropagation algorithm 是一种巧妙的方式，用来 keeping track of weights (和 biases) 的 small perturbations，看它们如何 propagate 穿过 network，reach output，然后 affect cost。

现在，我不打算在这里逐项讲解所有这些。 这些内容很繁杂， 要弄清所有细节，需要相当细心。 如果你 愿意接受挑战，或许会乐于尝试。 即使不愿意， 我也希望这种思路能让你更了解 backpropagation 正在完成什么。

那么另一个谜团呢——backpropagation 最初究竟是如何被 发现的？ 事实上，如果你沿着我 刚才勾勒的思路走，就会发现一个 backpropagation 的 proof。 遗憾的是，这个 proof 比我在本章前面描述的那个长得多，也更 complicated。 那么，那个 简短 (但更神秘) 的 proof 是如何被发现的？ 当你 写出那个很长的 proof 的所有细节时，你会发现，事后看来， 有几个显而易见的 simplifications 就摆在你眼前。 你进行这些 simplifications，得到一个更短的 proof，并将它 写下来。 然后，又有几个显而易见的 simplifications 出现在 你眼前。 于是你再次 repeat。 经过几次 iterations，结果就是 我们先前见到的 proof\* \*其中需要一个巧妙的 step。 在 Equation [(53)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn53) 中，intermediate variables 是 像 $a_q^{l+1}$ 这样的 activations。 巧妙的想法是 switch to using weighted inputs，比如 $z^{l+1}_q$，作为 intermediate variables。 如果 你没有这个想法，而是继续 using activations $a^{l+1}_q$，那么你 obtain 的 proof 就会比 本章前面给出的 proof 稍微更 complex。 - 简短，但 有些晦涩，因为通往其 construction 的所有路标都 已经被移除了！ 当然，我是在请你相信我，不过， 前面那个 proof 的来历确实没有什么大谜团。 它只是经过大量艰苦工作，simplifying 我在 本节勾勒的 proof 而得到的。
