# Why are deep neural networks hard to train?

[原课页](http://neuralnetworksanddeeplearning.com/chap5.html)

想象你是一名 engineer，受命从零开始 design 一台 computer。 一天，你正在办公室里忙碌，designing logical circuits，setting out `AND` gates、`OR` gates， 等等，这时你的老板走进来，带来了坏消息。客户 刚刚增加了一项令人意外的 design requirement：整台 computer 的 circuit 必须只有 two layers deep：

![](../raw/media/1df1d47c9505606a2f11aaeb7918f7161ff797104c78450d00e0b0e7158762fc.png)

你惊呆了，对老板说：“客户疯了！”

老板回答：“我也觉得他们疯了。但是 客户想要什么，就得给他们什么。”

事实上，从某种有限的意义上说，客户并没有疯。 假设你可以 use 一种特殊的 logical gate，它让你能够 `AND` together 任意多个你想要的 inputs。而且你还 可以使用一个 many-input `NAND` gate，也就是说，一个能够 `AND` multiple inputs，然后 negate 这个 output 的 gate。有了这些 特殊的 gates，事实证明，using 一个仅有 two layers deep 的 circuit，就能 compute 任意 function。

但某件事可以做到，并不意味着这样做是个好主意。 实际中，在 solving circuit design problems（或几乎任何一种 algorithmic problem）时，我们通常先弄清如何 solve sub-problems，然后逐步 integrate 这些 solutions。换句 话说，我们通过 multiple layers of abstraction 来 build up 一个 solution。

例如，假设我们正在 designing 一个 logical circuit，用来 multiply two numbers。我们很可能想通过 sub-circuits 来 build 它 up，这些 sub-circuits doing 的是 adding two numbers 之类的 operations。用于 adding two numbers 的 sub-circuits 又会由用于 adding two bits 的 sub-sub-circuits 来 built up。非常粗略地说，我们的 circuit 会如下所示：

![](../raw/media/6208eafd7c4b8862f7bdbceea92c31c951e0b466dc98d06e192ad6e73852cef0.png)

也就是说，我们最终的 circuit contains at least three layers 的 circuit elements。事实上，它很可能会 contain more than three layers，因为 我们会 break 这些 sub-tasks down 成比我所描述的 smaller units。 不过，你已经明白大致的意思了。

所以，deep circuits 让 design 的过程 easier。但它们并不 只是有助于 design。事实上，有 mathematical proofs showing，对于某些 functions，very shallow circuits require 比 deep circuits 多 exponentially more 的 circuit elements 来 compute。 例如，早在 1980s 初期的一系列著名 papers\* \*这段历史有些复杂，所以我不会给出 详细的 references。有关早期 历史的介绍和 references，请参见 Johan Håstad 的 2012 paper [On the correlation of parity and small-depth circuits](http://eccc.hpi-web.de/report/2012/137/)。 showed，computing 一个 set of bits 的 parity requires exponentially many gates，如果使用的是一个 shallow circuit。另一方面，如果你 use deeper circuits，就很容易 using 一个 small circuit 来 compute 这个 parity：你只需 compute pairs of bits 的 parity，然后 use 这些 results 来 compute pairs of pairs of bits 的 parity，如此继续，很快就能 building up 到整体的 parity。因此，Deep circuits 可以比 shallow circuits intrinsically much more powerful。

到目前为止，这本书对待 neural networks 的方式就像那个疯狂的 客户。我们曾 worked with 的 networks 几乎都只有一个 由 neurons 组成的 single hidden layer（外加 input 和 output layers）：

![](../raw/media/b8edb039bd89f37825621fa74267c0ffbb047d99d06b38b0675357519a6bc8a4.png)

这些 simple networks 非常有用：在之前的 chapters 中， 我们 used 这样的 networks 来 classify handwritten digits，达到了 better than 98 percent 的 accuracy！尽管如此，intuitively 我们还是会预期， 具有 many more hidden layers 的 networks 会 more powerful：

![](../raw/media/79d4a9297864a0321f77622207ccdae51742822762593dd18b7568ec096009c3.png)

这样的 networks 可以 use intermediate layers 来 build up multiple layers of abstraction，就像我们在 Boolean circuits 中所做的那样。例 如，如果我们正在 doing visual pattern recognition，那么 first layer 中的 neurons 也许会 learn to recognize edges， second layer 中的 neurons 则可以 learn to recognize more complex shapes，比如 由 edges built up 的 triangle 或 rectangles。third layer 接着会 recognize 甚至 more complex shapes。如此继续。这些 multiple layers of abstraction 似乎很可能让 deep networks 在 learning to solve complex pattern recognition problems 方面拥有显著的 优势。 此外，正如 circuits 的情况一样，有 theoretical results 表明 deep networks 比 shallow networks intrinsically more powerful\* \*对于某些 problems 和 network architectures，这一点已在以下 paper 中 proved： [On the number of response regions of deep feed forward networks with piece-wise linear activations](http://arxiv.org/pdf/1312.6098.pdf)，作者是 Razvan Pascanu、Guido Montúfar 和 Yoshua Bengio （2014）。另请参见 Yoshua Bengio 的 [Learning deep architectures for AI](http://www.iro.umontreal.ca/~bengioy/papers/ftml_book.pdf)（2009）中 section 2 的更非正式的 discussion。。

我们怎样才能 train 这样的 deep networks？在本章中，我们会尝试 training deep networks，using 我们的主力 learning algorithm - 通过 [backpropagation](http://neuralnetworksanddeeplearning.com/chap2.html) 进行的 [stochastic gradient descent](http://neuralnetworksanddeeplearning.com/chap1.html#learning_with_gradient_descent)。但是，我们会 遇到麻烦，我们的 deep networks 并没有 performing much（如果 真有的话）better than shallow networks。

考虑到上面的 discussion，这样的失败似乎令人意外。 我们不会放弃 deep networks，而会深入探究，尝试 理解是什么让我们的 deep networks 难以 train。当我们 仔细观察时，会发现 deep network 中不同的 layers 正在以 vastly different speeds 进行 learning。具体来说，当 network 中的 later layers 正在 learning well 时，early layers 却经常在 training 期间 get stuck，几乎没有 learning 到任何东西。这种 stuckness 并不仅仅是运气不好。相反，我们会发现， learning slowdown 的 occurs 有其 fundamental reasons，并且与我们对 gradient-based learning techniques 的 use 存在联系。

随着我们更深入地探究这个 problem，我们会了解到， opposite phenomenon 也可能 occur：early layers 可能正在 learning well，但 later layers 却可能 become stuck。事实上，我们会发现， 在 deep、many-layer neural networks 中通过 gradient descent 进行 learning，存在一种与之 associated to 的 intrinsic instability。这种 instability 往往 result in early 或 later layers 在 training 期间 getting stuck。

这一切听起来都是坏消息。但通过深入探究这些 困难，我们可以开始理解，要 train deep networks effectively，需要满足什么要求。因此，这些 investigations 为 下一章做好了准备，我们将在那里 use deep learning 来 attack image recognition problems。

### [vanishing gradient problem](http://neuralnetworksanddeeplearning.com/chap5.html#the_vanishing_gradient_problem)

那么，当我们尝试 train 一个 deep network 时，会出什么问题？

为了回答这个问题，我们先回顾一个只有 single hidden layer 的 network 的情况。和往常一样，我们会 use MNIST digit classification problem 作为 learning 和 experimentation 的练习场\* \*我曾在 [这里](http://neuralnetworksanddeeplearning.com/chap1.html#learning_with_gradient_descent)和 [这里](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits)介绍过 MNIST problem 和 data。。

如果你愿意，可以通过在你的 computer 上 training networks 来跟着做。当然，只是跟着读也完全可以。如果你确实 希望实际操作，那么你需要 Python 2.7、Numpy，以及一份 code，你可以从 command line 通过 cloning 相应的 repository 来获取它：

git clone https://github.com/mnielsen/neural-networks-and-deep-learning.git

如果你不 use `git`，那么你可以在 [这里](https://github.com/mnielsen/neural-networks-and-deep-learning/archive/master.zip) download data 和 code。你需要 change into `src` subdirectory。

然后，我们从一个 Python shell 中 load MNIST data：

\>>> import mnist\_loader
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()

我们 set up 我们的 network：

\>>> import network2
\>>> net \= network2.Network(\[784, 30, 10\])

这个 network 的 input layer 中有 784 个 neurons，corresponding to input image 中的 $28 \times 28 = 784$ 个 pixels。我们使用 30 个 hidden neurons，以及 10 个 output neurons，corresponding to MNIST digits 的 10 种 possible classifications（'0', '1', '2', $\ldots$, '9'）。

我们试着对 network 进行 30 个 complete epochs 的 training，使用 每次包含 10 个 training examples 的 mini-batches、learning rate $\eta = 0.1$ 和 regularization parameter $\lambda = 5.0$。在 train 时， 我们会 monitor 在 `validation_data` 上的 classification accuracy\* \*请注意，这些 networks 可能需要 几分钟才能完成 train，这取决于你的 machine 的 speed。 所以，如果你正在 running 这些 code，可以先继续阅读， 过后再回来，不必等 code 完成 executing。：

\>>> net.SGD(training\_data, 30, 10, 0.1, lmbda\=5.0, 
... evaluation\_data\=validation\_data, monitor\_evaluation\_accuracy\=True)

我们得到 96.48 percent 的 classification accuracy（或大致如此—— 从一次 run 到另一次 run，它会略有 vary），comparable to 我们先前的 results， 当时使用的是 similar configuration。

现在，我们来 add 另一个 hidden layer，其中也有 30 个 neurons，并 尝试使用相同的 hyper-parameters 进行 training：

\>>> net \= network2.Network(\[784, 30, 30, 10\])
\>>> net.SGD(training\_data, 30, 10, 0.1, lmbda\=5.0, 
... evaluation\_data\=validation\_data, monitor\_evaluation\_accuracy\=True)

这给出了 improved classification accuracy，96.90 percent。这 很令人鼓舞：稍许 more depth 正在起作用。我们再 add 一个 30-neuron hidden layer：

\>>> net \= network2.Network(\[784, 30, 30, 30, 10\])
\>>> net.SGD(training\_data, 30, 10, 0.1, lmbda\=5.0, 
... evaluation\_data\=validation\_data, monitor\_evaluation\_accuracy\=True)

这完全没有帮助。事实上，result drops back down to 96.57 percent，close to 我们最初的 shallow network。而且，suppose 我们 insert 另一个 hidden layer：

\>>> net \= network2.Network(\[784, 30, 30, 30, 30, 10\])
\>>> net.SGD(training\_data, 30, 10, 0.1, lmbda\=5.0, 
... evaluation\_data\=validation\_data, monitor\_evaluation\_accuracy\=True)

classification accuracy 再次 drops，至 96.53 percent。这 可能并不是 statistically significant drop，但也并不 令人鼓舞。

这种 behaviour 看起来很奇怪。直觉上，额外的 hidden layers 应该 让 network 能够 learn more complex classification functions，从而在 classifying 上做得更好。当然，情况 不应该变得更糟，因为额外的 layers 在 worst case 下 可以只是 do nothing\* \*参见[后面的这个 problem](http://neuralnetworksanddeeplearning.com/chap5.html#identity_neuron)，了解如何 build 一个 hidden layer，让它 does nothing。。但实际情况并非如此。

那么，到底发生了什么？我们来 assume，额外的 hidden layers 确实 原则上能够帮上忙，而问题在于我们的 learning algorithm 没有 finding right weights 和 biases。我们想 弄清楚我们的 learning algorithm 哪里出了问题，以及如何做得 更好。

为了了解哪里出了问题，我们来 visualize network 如何 learns。下面，我已 plotted 一个 $[784, 30, 30, 10]$ network 的一部分，即一个有 two hidden layers 的 network，每个 layer containing $30$ 个 hidden neurons。diagram 中每个 neuron 上都有一个小 bar， representing 这个 neuron 在 network learns 时 changing 有多 quickly。一个 big bar 意味着这个 neuron 的 weights 和 bias 正在 changing rapidly，而一个 small bar 则意味着 weights 和 bias 正在 changing slowly。More precisely，这些 bars denote 每个 neuron 的 gradient $\partial C / \partial b$，即 cost 的 rate of change with respect to 这个 neuron 的 bias。之前在 [Chapter 2](http://neuralnetworksanddeeplearning.com/chap2.html#the_four_fundamental_equations_behind_backpropagation) 中，我们看到这个 gradient quantity controlled 的不仅是 在 learning 期间 bias changes 有多 rapidly，还有 input to 这个 neuron 的 weights change 有多 rapidly。不记得 细节也不必担心：只需要记住，这些 bars show 每个 neuron 的 weights 和 bias 在 network learns 时 changing 有多 quickly。

为让 diagram 保持 simple，我只 shown 了 这 two hidden layers 中的 top six neurons。我 omitted 了 input neurons，因为它们 没有要 learn 的 weights 或 biases。我还 omitted 了 output neurons， 因为我们在做 layer-wise comparisons，而且最合理的是 compare 具有相同 number of neurons 的 layers。这些 results plotted 于 training 刚开始时，即 network initialized 后立刻。如下\* \*这些 plotted 的 data 是 使用这个 program 来 generated 的： [generate\_gradient.py](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/fig/generate_gradient.py)。 同一个 program 也用于 generate 后面引用的 results， 它们位于本 section 中。：

![原书插图](../raw/initial-media/chap5-initial_gradient.png)

这个 network 是 initialized randomly 的，因此 neurons learn 有多 rapidly 存在很大 variation，并不令人惊讶。不过， 有一点很显眼：second hidden layer 中的 bars 大多 much larger than first hidden layer 中的 bars。因此， second hidden layer 中的 neurons 会 learn quite a bit faster，相比之下 first hidden layer 中的 neurons 更慢。这仅仅是 巧合，还是说 second hidden layer 中的 neurons 通常就可能 learn faster than first hidden layer 中的 neurons？

为了 determine 是否如此，拥有一种 global 方法 来 comparing first 和 second hidden layers 的 speed of learning 会有所帮助。为此，我们来 denote 这个 gradient 为 $\delta^l_j = \partial C / \partial b^l_j$，即 $j$th neuron 在 $l$th layer 中的 gradient\* \*之前在 [Chapter 2](http://neuralnetworksanddeeplearning.com/chap2.html#the_four_fundamental_equations_behind_backpropagation) 中，我们称它为 error，但这里我们会采用 informal term "gradient"。我说它是 "informal"，是因为当然 它并未 explicitly include cost 的 partial derivatives with respect to weights，$\partial C / \partial w$。。我们可以 将 gradient $\delta^1$ 看作一个 vector，其 entries determine first hidden layer learns 有多 quickly，而 $\delta^2$ 是一个 vector， 其 entries determine second hidden layer learns 有多 quickly。 随后，我们会使用这些 vectors 的 lengths 作为各 layers 正在 learning 的 speed 的 global measures（很 rough！）。因此，例如， length $\| \delta^1 \|$ measures first hidden layer 正在 learning 的 speed，而 length $\| \delta^2 \|$ measures second hidden layer 正在 learning 的 speed。

根据这些 definitions，并采用与上面 plotted 时相同的 configuration， 我们 find $\| \delta^1 \| = 0.07\ldots$ 和 $\| \delta^2 \| = 0.31\ldots$。所以，这 confirms 我们先前的猜测： second hidden layer 中的 neurons 确实 learning much faster than first hidden layer 中的 neurons。

如果我们 add 更多 hidden layers，会发生什么？如果有 three hidden layers，构成一个 $[784, 30, 30, 30, 10]$ network，那么各自的 speeds of learning 结果是 0.012、0.060 和 0.283。同样， earlier hidden layers 正在 learning much slower than later hidden layers。Suppose 我们再 add 一个有 $30$ 个 hidden neurons 的 layer。 在这种情况下，各自的 speeds of learning 是 0.003、0.017、 0.070 和 0.285。这个 pattern holds：early layers learn slower than later layers。

我们一直在看 training 开始时的 speed of learning， 也就是 networks 刚 initialized 之后。随着我们 train 我们的 networks，speed of learning 会如何 change？我们回头看看 只有 two hidden layers 的 network。speed of learning changes 如下：

![](../raw/media/e6dbafac25d6fe0b72040470b61f09989e803b801d123d9fa31d8ac6dfb6792c.png)

为了 generate 这些 results，我使用了 batch gradient descent，只用了 1,000 个 training images，trained 了 500 个 epochs。这与 我们通常 train 的方式有些不同——我没有使用 mini-batches， 而且只用了 1,000 个 training images，而非 full 50,000 image training set。我并不是想偷偷做什么，或者蒙骗 你，只是使用 mini-batch stochastic gradient descent 得到的 results 会 much noisier（不过，当你 average away the noise 后，它们非常 similar）。使用我选定的 parameters 是 一种 smoothing results out 的简单方式，这样我们就能看清正在发生 什么。

无论如何，正如你所见，这 two layers 开始 learning 时具有 very different speeds（我们已经知道这一点）。随后，both layers 中的 speed 会 drops very quickly，然后 rebounding。但在整个过程中，first hidden layer learns much more slowly than second hidden layer。

那么，more complex networks 呢？ 这里是一个类似的 experiment 的 results，不过这次有 three hidden layers（一个 $[784, 30, 30, 30, 10]$ network）：

![](../raw/media/154f0148940cee282a94f2a1a166355470b0e5a30c7b5bb4b5b65d9b6e1c631a.png)

同样，early hidden layers learn much more slowly than later hidden layers。 最后，我们来 add 一个 fourth hidden layer（一个 $[784, 30, 30, 30, 30, 10]$ network），看看 train 时会发生什么：

![](../raw/media/a3d8552793500723cd26c3e29d671daff60846d357782bf5622868832fb701c6.png)

同样，early hidden layers learn much more slowly than later hidden layers。 在这种情况下，first hidden layer 正在 learning，其速度 roughly 100 times slower than final hidden layer。 难怪我们之前 training 这些 networks 时遇到了困难！

这里我们有一个重要的 observation：在至少一些 deep neural networks 中，随着我们 move backward through 这些 hidden layers，gradient 往往会 get smaller。 这意味着，较早的 layers 中的 neurons learn much more slowly than 较后的 layers 中的 neurons。 而且，虽然 我们只在一个 single network 中看到了这一点，但它在许多 neural networks 中发生是有根本 原因的。 这个 phenomenon 被称为 _vanishing gradient problem_\* \*参见 [Gradient flow in recurrent nets: the difficulty of learning long-term dependencies](http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.24.7321)，作者为 Sepp Hochreiter、Yoshua Bengio、Paolo Frasconi 和 Jürgen Schmidhuber（2001）。 这篇 paper studied recurrent neural nets，但其本质 phenomenon 与我们正在 studying 的 feedforward networks 中的 phenomenon 是 same as。 另见 Sepp Hochreiter 的 早期 Diploma Thesis， [Untersuchungen zu dynamischen neuronalen Netzen](http://www.idsia.ch/~juergen/SeppHochreiter1991ThesisAdvisorSchmidhuber.pdf)（1991，德语）。。

为什么 vanishing gradient problem 会发生？ 有没有办法让我们 避免它？ 而在 training deep neural networks 时，我们该如何应对它？ 事实上，我们很快就会知道，它并非不可避免， 不过另一种情况也不太令人满意：有时， gradient 在较早的 layers 中会 gets much larger！ 这就是 _exploding gradient problem_，它也不比 vanishing gradient problem 好多少。 更一般地说，事实表明， deep neural networks 中的 gradient 是 _unstable_ 的，往往会在较早的 layers 中 要么 explode，要么 vanish。 这种 instability 是 deep neural networks 中 gradient-based learning 的一个根本问题。 我们需要理解它，并且在可能的情况下， 采取措施加以解决。

面对 vanishing（或 unstable）gradients，一种反应是怀疑 它们是否真有那么大的问题。 暂时离开 neural nets，想象一下，我们正在尝试 numerically minimize 一个 single variable 的 function $f(x)$ 。 如果 derivative $f'(x)$ 是 small 的，难道不是好消息吗？ 那难道不意味着我们已经 near 一个 extremum 了吗？ 类似地，一个 deep network 的 early layers 中的 small gradient，是否可能意味着我们不需要对 weights 和 biases 做太多 adjustment？

当然，事实并非如此。 回想一下，我们 randomly initialized 了 network 中的 weight 和 biases。 我们的 initial weights 和 biases 几乎不可能很好地完成我们 希望 network 完成的任务。 具体来说，consider 一个用于 MNIST problem 的 $[784, 30, 30, 30, 10]$ network 中的 first layer 的 weights。 random initialization 意味着 first layer throws away 大部分 关于 input image 的 information。 即使较后的 layers 已经经过 充分的 trained，它们仍然会觉得 identify 这个 input image 极其困难，仅仅是因为它们没有足够的 information。 因而，first layer 不需要做多少 learning，这显然不可能。 如果我们要 train deep networks，就需要弄清楚如何解决 vanishing gradient problem。

### [是什么在 causing 这个 vanishing gradient problem？ deep neural nets 中的 Unstable gradients](http://neuralnetworksanddeeplearning.com/chap5.html#what's_causing_the_vanishing_gradient_problem_unstable_gradients_in_deep_neural_nets)

为了理解 vanishing gradient problem 为什么会发生，我们来 consider 最 simplest 的 deep neural network：每个 layer 中都只有一个 single neuron 的 network。 这里是一个有 three hidden layers 的 network：

![](../raw/media/39739d746e7b9a1677d5a2c991b0f19c3753fe001efcff2d4ad5d006355ec85d.png)

这里，$w_1, w_2, \ldots$ 是 weights，$b_1, b_2, \ldots$ 是 biases，而 $C$ 是某个 cost function。 为了提醒你它是如何 工作的，来自第 $j$ 个 neuron 的 output $a_j$ 是 $\sigma(z_j)$，其中 $\sigma$ 是通常的 [sigmoid activation function](http://neuralnetworksanddeeplearning.com/chap1.html#sigmoid_neurons)，而 $z_j = w_{j} a_{j-1}+b_j$ 是这个 neuron 的 weighted input。 我在末尾 drawn 了 cost $C$，以强调 cost 是 network 的 output $a_4$ 的一个 function：如果 network 的 actual output close to desired output，那么 cost 就会是 low 的；而如果它 far away，cost 就会是 high 的。

我们将 study 与 first hidden neuron associated to 的 gradient $\partial C / \partial b_1$ 。 我们会 figure out 一个用于 $\partial C / \partial b_1$ 的 expression ，并通过 studying 那个 expression， 理解 vanishing gradient problem 为什么会发生。

我先直接展示 $\partial C / \partial b_1$ 的 expression。 它看起来令人生畏，但实际上有一个 simple structure，我稍后会介绍。 下面就是这个 expression （暂时忽略 network，并注意 $\sigma'$ 只是 $\sigma$ function 的 derivative）：

![](../raw/media/ac4abeb7ebdbd6abc3660179607aea715135b9642d0971bb0a29e9e248fb1f1e.png)

这个 expression 的 structure 如下：对于 network 中的每个 neuron，product 中都有一个 $\sigma'(z_j)$ term；对于 network 中的每个 weight，都有一个 weight $w_j$ term；还有末尾的一个 $\partial C / \partial a_4$ term，corresponding to 末尾的 cost function。 注意，我已经 placed 了 expression 中的每个 term，使其位于 network 的 corresponding part 上方。 因此，network 本身就是这个 expression 的一个 mnemonic。

你完全可以直接接受这个 expression，然后跳到 [关于它如何 relates to vanishing gradient problem 的 discussion](http://neuralnetworksanddeeplearning.com/chap5.html#discussion_why)。 这样做没有什么问题，因为这个 expression 是我们 [之前关于 backpropagation 的 discussion](http://neuralnetworksanddeeplearning.com/chap2.html#the_four_fundamental_equations_behind_backpropagation) 的一个 special case。 不过，这个 expression 为什么是 true 的，也有一个 simple 解释，因此看看这个解释也很有趣（而且 或许会有所启发）。

想象我们在 bias $b_1$ 中 make 一个 small change $\Delta b_1$。 这 会在 network 的其余部分 set off 一个 cascading series of changes。 首先，它 causes first hidden neuron 的 output 中的一个 change $\Delta a_1$。 接着，这又会 cause second hidden neuron 的 weighted input 中的一个 change $\Delta z_2$。 然后是 second hidden neuron 的 output 中的一个 change $\Delta a_2$。 如此继续，一直 到 output 处的 cost 中的一个 change $\Delta C$。 我们有 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b_1} \approx \frac{\Delta C}{\Delta b_1}. \end{array}\tag{114}
$$

 这表明，我们可以通过仔细 tracking 这个 cascade 中每个 step 的 effect，figure out 一个用于 gradient $\partial C / \partial b_1$ 的 expression。

为此，我们来想想 $\Delta b_1$ 如何 causes first hidden neuron 的 output $a_1$ 发生 change。 我们有 $a_1 = \sigma(z_1) = \sigma(w_1 a_0 + b_1)$，因此 

$$
\begin{array}{rcll} \Delta a_1 & \approx & \frac{\partial \sigma(w_1 a_0+b_1)}{\partial b_1} \Delta b_1 &\quad\text{(115)}\\ & = & \sigma'(z_1) \Delta b_1. &\quad\text{(116)}\end{array}
$$

 那个 $\sigma'(z_1)$ term 应该看起来很熟悉：它就是 我们所声称的 gradient $\partial C / \partial b_1$ 的 expression 中的 first term。 Intuitively，这个 term converts bias 中的一个 change $\Delta b_1$ into output activation 中的一个 change $\Delta a_1$。 那个 change $\Delta a_1$ 接着又 causes second hidden neuron 的 weighted input $z_2 = w_2 a_1 + b_2$ 中的一个 change： 

$$
\begin{array}{rcll} \Delta z_2 & \approx & \frac{\partial z_2}{\partial a_1} \Delta a_1 &\quad\text{(117)}\\ & = & w_2 \Delta a_1. &\quad\text{(118)}\end{array}
$$

 Combining 我们关于 $\Delta z_2$ 和 $\Delta a_1$ 的 expressions，就能看出 bias $b_1$ 中的 change 如何 propagates along 这个 network，从而 affect $z_2$： 

$$
\begin{array}{rcl} \Delta z_2 & \approx & \sigma'(z_1) w_2 \Delta b_1. \end{array}\tag{119}
$$

 同样，这应该看起来很熟悉：我们现在已经得到了 所声称的 gradient $\partial C / \partial b_1$ 的 expression 中的 first two terms。

我们可以照此继续，tracking changes 如何 propagate through 这个 network 的其余部分。 在每个 neuron 处，我们都会得到一个 $\sigma'(z_j)$ term，而通过每个 weight 时，我们都会得到一个 $w_j$ term。 最终结果是一个 expression，它 relating cost 中最后的 change $\Delta C$ to bias 中的 initial change $\Delta b_1$： 

$$
\begin{array}{rcl} \Delta C & \approx & \sigma'(z_1) w_2 \sigma'(z_2) \ldots \sigma'(z_4) \frac{\partial C}{\partial a_4} \Delta b_1. \end{array}\tag{120}
$$

 Dividing by $\Delta b_1$，我们的确得到了所需的 gradient 的 expression： 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b_1} = \sigma'(z_1) w_2 \sigma'(z_2) \ldots \sigma'(z_4) \frac{\partial C}{\partial a_4}. \end{array}\tag{121}
$$

**vanishing gradient problem 为什么会发生：** 为了理解 vanishing gradient problem 为什么会发生，我们来 explicitly write out gradient 的整个 expression： 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b_1} = \sigma'(z_1) \, w_2 \sigma'(z_2) \, w_3 \sigma'(z_3) \, w_4 \sigma'(z_4) \, \frac{\partial C}{\partial a_4}. \end{array}\tag{122}
$$

 除了最后一个 term，这个 expression 是 form 为 $w_j \sigma'(z_j)$ 的 terms 的 product。 为了理解这些 terms 各自如何 behave，我们来看看 function $\sigma'$ 的一个 plot：![原书插图](../raw/initial-media/chap5-sigmoid_prime_graph.png)

这个 derivative 在 $\sigma'(0) = 1/4$ 处 reaches 一个 maximum。 现在，如果我们 使用我们的[standard approach](http://neuralnetworksanddeeplearning.com/chap3.html#weight_initialization) 来 initializing 这个 network 中的 weights，那么我们会使用一个 mean 为 $0$、standard deviation 为 $1$ 的 Gaussian 来 choose 这些 weights。 因此， 这些 weights 通常会 satisfy $|w_j| < 1$。 综合这些 observations，我们可以看出，terms $w_j \sigma'(z_j)$ 通常会 satisfy $|w_j \sigma'(z_j)| < 1/4$。 而当我们取许多这样的 terms 的 product 时，product 往往会 exponentially decrease：terms 越多，product 就会越 smaller。 这 开始有点像是对 vanishing gradient problem 的一种可能的解释了。

为了让这一切更 explicit，我们来 compare $\partial C / \partial b_1$ 的 expression 与一个关于较后的 bias（比如 $\partial C / \partial b_3$）的 gradient with respect to 的 expression。 当然， 我们还没有 explicitly worked out 一个用于 $\partial C / \partial b_3$ 的 expression，但它遵循上面为 $\partial C / \partial b_1$ 描述的同一个 pattern。 下面是这两个 expressions 的 comparison：

![](../raw/media/34bca9027951f5e72a8b43c5cc87434e7f00333a5282d888dcd7cef449e1003a.png)

这两个 expressions share 许多 terms。 但 gradient $\partial C / \partial b_1$ includes 两个额外的 terms，每个的 form 都是 $w_j \sigma'(z_j)$。 正如我们所见，这样的 terms 的 magnitude 通常是 less than $1/4$ 的。 因而，gradient $\partial C / \partial b_1$ 通常会 比 $\partial C / \partial b_3$ smaller 一个 factor of $16$（或更多）。 这就是 vanishing gradient problem 的根本起因。

当然，这是一个 informal argument，而不是一个 rigorous proof，能证明 vanishing gradient problem 会发生。存在几种可能的 例外。尤其是，我们可能会想，weights $w_j$ 是否会在 training 期间 grow。如果会，那么 product 中的 terms $w_j \sigma'(z_j)$ 可能就不再 satisfy $|w_j \sigma'(z_j)| < 1/4$。确实，如果这些 terms get large enough - greater than $1$ - 那么我们就不再有 vanishing gradient problem。相反，gradient 实际上会 grow exponentially，随着我们 沿着 layers move backward。我们遇到的就不再是 vanishing gradient problem，而是 exploding gradient problem。

**exploding gradient problem:** 我们来看一个 explicit example，其中会出现 exploding gradients。这个 example 有些 刻意构造：我会以恰当的方式 fix network 中的 parameters， 以确保得到一个 exploding gradient。不过，尽管这个 example 是刻意构造的，它的好处在于能够确凿地 establishing： exploding gradients 并不只是一个 hypothetical possibility，它们 确实可能发生。

得到一个 exploding gradient 有两个 steps。首先，我们 choose network 中的所有 weights，使它们为 large，比如 $w_1 = w_2 = w_3 = w_4 = 100$。其次，我们会 choose biases，使 $\sigma'(z_j)$ terms 不会 too small。这实际上相当容易 做到：我们只需要 choose biases，以确保每个 neuron 的 weighted input 是 $z_j = 0$（因此 $\sigma'(z_j) = 1/4$）。所以， 例如，我们希望有 $z_1 = w_1 a_0 + b_1 = 0$。我们可以 通过 setting $b_1 = -100 * a_0$ 实现这一点。我们可以用相同的思路 select 其他 biases。这样做时，我们会看到所有 terms $w_j \sigma'(z_j)$ 都 equal to $100 * \frac{1}{4} = 25$。通过这些 choices，我们得到一个 exploding gradient。

**unstable gradient problem:** 这里的 fundamental problem 与其说是 vanishing gradient problem 或 exploding gradient problem，不如说是 early layers 中的 gradient 是 所有 later layers 的 terms 的 product。当 layers 很多时，这就是 一种 intrinsically unstable 的情况。所有 layers 要想以接近相同 speed 的方式 learn，就必须让所有这些 products of terms come close to balancing out。如果没有某种 mechanism 或深层原因 使这种 balancing 发生，那么它仅凭偶然发生的可能性就极低。 简而言之，这里真正的 problem 是 neural networks 存在一个 _unstable gradient problem_。因此， 如果我们使用 standard gradient-based learning techniques， network 中的不同 layers 就往往会以 wildly different speeds 来 learn。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap5.html#exercise_255808)

*   在我们关于 vanishing gradient problem 的讨论中，我们利用了 $|\sigma'(z)| < 1/4$ 这一事实。Suppose 我们 used 一个 different activation function，它的 derivative 可以 much larger。 那会帮助我们 avoid 这个 unstable gradient problem 吗？

**vanishing gradient problem 的 prevalence:** 我们已经看到， deep network 的 early layers 中的 gradient 可能 vanish，也可能 explode。 事实上，使用 sigmoid neurons 时，gradient 将 usually vanish。要了解原因，请再次 consider 这个 expression $|w \sigma'(z)|$。要 avoid 这个 vanishing gradient problem，我们需要 $|w \sigma'(z)| \geq 1$。你可能认为，只要 $w$ 是 very large，这就很容易发生。然而，这比看起来更困难。 原因在于，$\sigma'(z)$ term 也 depends on $w$: $\sigma'(z) = \sigma'(wa +b)$，其中 $a$ 是 input activation。所以，当我们 make $w$ large 时，需要小心，确保我们没有 simultaneously making $\sigma'(wa+b)$ small。事实证明，这是一个相当大的 constraint。原因在于，当我们 make $w$ large 时，我们往往会 make $wa+b$ very large。查看 $\sigma'$ 的 graph，你会发现， 这会让我们落在 $\sigma'$ function 的“wings”中，在那里它 takes very small values。要避免这一点，唯一的办法是 input activation falls within 一个 fairly narrow range of values（这个 qualitative explanation 会在下面第一个 problem 中被 made quantitative）。 有时这会偶然发生。不过，更多时候，它 不会发生。因此，在 generic case 中，我们会有 vanishing gradients。

#### [Problems](http://neuralnetworksanddeeplearning.com/chap5.html#problems_778071)

*   Consider 这个 product $|w \sigma'(wa+b)|$。Suppose $|w \sigma'(wa+b)| \geq 1$。(1) Argue：只有在 $|w| \geq 4$ 时，这才可能发生。(2) Supposing $|w| \geq 4$，consider 这个 input activations $a$ 的 set，其中 $|w \sigma'(wa+b)| \geq 1$。Show： satisfying 那个 constraint 的 $a$ 的 set 可以 range over 一个 interval，其 no greater in width than 
    
    $$
    \begin{array}{rcl} \frac{2}{|w|} \ln\left( \frac{|w|(1+\sqrt{1-4/|w|})}{2}-1\right). \end{array}\tag{123}
    $$
    
     (3) Show numerically：上述 bounding 这个 range 的 width 的 expression 在 $|w| \approx 6.9$ 处 greatest，在那里它 takes 一个 value $\approx 0.45$。因此，即使一切都恰好完美配合， 我们仍然只有一个 fairly narrow range of input activations， 能够 avoid 这个 vanishing gradient problem。

*   **Identity neuron:** Consider 一个 neuron，它有一个 single input $x$、一个 corresponding weight $w_1$、一个 bias $b$，以及 output 上的一个 weight $w_2$。Show：通过 choosing 这些 weights 和 bias appropriately，我们能够 ensure $w_2 \sigma(w_1 x+b) \approx x$，对 $x \in [0, 1]$ 而言。因此，这样的 neuron 可以被用作 一种 identity neuron，也就是一个 neuron，其 output 与其 input 是 same (up to rescaling by 一个 weight factor)。_Hint: rewrite $x = 1/2+\Delta$、assume $w_1$ 是 small， 并 use 一个 Taylor series expansion in $w_1 \Delta$，会有所帮助。_

### [more complex networks 中的 Unstable gradients](http://neuralnetworksanddeeplearning.com/chap5.html#unstable_gradients_in_more_complex_networks)

我们一直在研究 toy networks，其中每个 hidden layer 只有一个 neuron。那么，对于 more complex deep networks，其中每个 hidden layer 都有许多 neurons，情况又如何？

![](../raw/media/1961947692abb1dfee8d44ccb9643e86d8e20e6f602100d2a9dda962761b4085.png)

事实上，这样的 networks 中也会出现大致 same behaviour。在 前面关于 backpropagation 的章节中，我们看到，一个 $L$ layer network 的 $l$th layer 中的 gradient [由下式 given](http://neuralnetworksanddeeplearning.com/chap2.html#alternative_backprop):

$$
\begin{array}{rcl} \delta^l = \Sigma'(z^l) (w^{l+1})^T \Sigma'(z^{l+1}) (w^{l+2})^T \ldots \Sigma'(z^L) \nabla_a C \end{array}\tag{124}
$$

这里，$\Sigma'(z^l)$ 是一个 diagonal matrix，其 entries 是 $l$th layer 的 weighted inputs 所对应的 $\sigma'(z)$ values。 $w^l$ 是不同 layers 的 weight matrices。而 $\nabla_a C$ 是 $C$ with respect to output activations 的 partial derivatives 的 vector。

这个 expression 比 single-neuron case 中的 much more complicated。不过，仔细观察就会发现，其主要 form 是 very similar 的， 有许多 form 为 $(w^j)^T \Sigma'(z^j)$ 的 pairs。此外， matrices $\Sigma'(z^j)$ 的 diagonal 上有 small entries，没有任何一个 larger than $\frac{1}{4}$。只要 weight matrices $w^j$ 不是 too large，每个 additional term $(w^j)^T \Sigma'(z^l)$ 往往都会 make gradient vector smaller，从而 leading to 一个 vanishing gradient。More generally，product 中的大量 terms 往往会导致 unstable gradient，就像我们之前的 example 一样。实践中， empirically 通常会发现，在 sigmoid networks 中，gradients 会 在 earlier layers 中 vanish exponentially quickly。因此，learning 会在那些 layers 中 slows down。这种 slowdown 不只是偶然或 不便：它是我们采用的 learning 方法所带来的 fundamental consequence。

### [deep learning 的其他 obstacles](http://neuralnetworksanddeeplearning.com/chap5.html#other_obstacles_to_deep_learning)

本章中，我们重点讨论了 vanishing gradients，以及更 一般的 unstable gradients，将它们视为 deep learning 的一个 obstacle。 事实上，unstable gradients 只是 deep learning 的一个 obstacle， 尽管它是一个重要的 fundamental obstacle。许多正在进行的 research 都致力于 更好地理解 training deep networks 时可能出现的 challenges。我不会在这里全面总结那些工作，只是 想简要提及几篇 papers，让你了解 人们正在探讨的一些问题。

作为第一个 example，在 2010，Glorot 和 Bengio\* \*[Understanding training deep feedforward neural networks 的 difficulty](http://jmlr.org/proceedings/papers/v9/glorot10a/glorot10a.pdf)，作者为 Xavier Glorot 和 Yoshua Bengio (2010)。另见之前 关于 sigmoids 的 use 的讨论，见 [Efficient BackProp](http://yann.lecun.com/exdb/publis/pdf/lecun-98b.pdf)，作者为 Yann LeCun、Léon Bottou、 Genevieve Orr 和 Klaus-Robert Müller (1998)。 found 了一些 evidence，suggesting sigmoid activation functions 的 use 可能 cause training deep networks 的 problems。尤其是，他们 found 一些 evidence：sigmoids 的 use 会 cause final hidden layer 中的 activations 在 training 早期 saturate near $0$， 从而 substantially slowing down learning。他们 suggested 一些 alternative activation functions，这些 functions 似乎没有那么受这个 saturation problem 的困扰。

作为第二个 example，在 2013，Sutskever、Martens、Dahl 和 Hinton\* \*[关于 initialization 和 momentum 在 deep learning 中的重要性](http://www.cs.toronto.edu/~hinton/absps/momentum.pdf)， 作者为 Ilya Sutskever、James Martens、George Dahl 和 Geoffrey Hinton (2013)。 研究了 random weight initialization，以及 momentum-based stochastic gradient descent 中的 momentum schedule 对 deep learning 的 impact。在这两种情况下，做出好的选择，都会 显著影响 train deep networks 的能力。

这些 examples suggest，“是什么让 deep networks hard to train？”是一个复杂的问题。本章中，我们重点讨论了 deep networks 中的 instabilities associated to gradient-based learning。 前两段的 results suggest，activation function 的 choice、weights 被 initialized 的方式，甚至 learning by gradient descent 如何 implemented 的 details，也都会起作用。 当然，network architecture 和其他 hyper-parameters 的 choice 也很重要。因此，许多 factors 都可能 使 deep networks hard to train，而 understanding 所有这些 factors 仍是正在进行的 research 的一个课题。这一切似乎相当 消沉，令人悲观。不过，好消息是，在 下一章，我们会扭转这种局面，并 develop 几种 deep learning 的 approaches，在一定程度上设法克服或绕过 所有这些 challenges。
