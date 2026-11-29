# Improving the way neural networks learn

[原课页](http://neuralnetworksanddeeplearning.com/chap3.html)

当一个 golf player 刚开始学习 play golf 时，他们通常会花 大部分时间 developing 一个 basic swing。他们只是逐渐地 develop 其他 shots，学习 chip、draw 和 fade 这个 ball， 在他们的 basic swing 上 building on 并 modifying 它。同样地，到 目前为止，我们一直着重理解 backpropagation algorithm。 它是我们的「basic swing」，是大多数 neural networks 研究中 learning 的基础。在这个 Chapter 中，我会介绍一套 techniques， 它们可以用来 improve 我们的 vanilla implementation 所采用的 backpropagation，从而 improve 我们的 networks 的 learn 方式。

我们将在这个 Chapter 中 develop 的 techniques 包括：对 cost function 的更好 choice， 称为 [这个 cross-entropy](http://neuralnetworksanddeeplearning.com/chap3.html#the_cross-entropy_cost_function) cost function；四种所谓的 [「regularization」 methods](http://neuralnetworksanddeeplearning.com/chap3.html#overfitting_and_regularization)（L1 和 L2 regularization、dropout，以及 training data 的 artificial expansion），它们使我们的 networks 更善于 generalizing beyond training data；一个 [更好的 method，用来 initializing weights](http://neuralnetworksanddeeplearning.com/chap3.html#weight_initialization)，这些 weights 属于 network；以及一组 [用于 帮助 network choose 合适的 hyper-parameters 的 heuristics](http://neuralnetworksanddeeplearning.com/chap3.html#how_to_choose_a_neural_network's_hyper-parameters)。 我还会较简略地概述[其他几种 techniques](http://neuralnetworksanddeeplearning.com/chap3.html#other_techniques)。这些 discussions 基本上彼此 independent， 因此你愿意的话可以跳着读。我们还会 [implement](http://neuralnetworksanddeeplearning.com/chap3.html#handwriting_recognition_revisited_the_code) 其中许多 techniques，写成 running code，并用它们 improve 在 handwriting classification problem 上 obtained 的 results；这个 problem 曾在 [Chapter 1](http://neuralnetworksanddeeplearning.com/chap1.html) 中 studied。

当然，我们这里只介绍众多 techniques 中的少数几种， 这些 techniques 是为 neural nets 而 developed 的。这里的理念是， 面对大量可用的 techniques，最好的入门方式是 对其中最重要的几种进行 in-depth study。掌握这些 重要的 techniques 不仅本身有用，还会 加深你对使用 neural networks 时可能出现哪些 problems 的理解。 这会让你做好准备，在有需要时迅速学会 其他 techniques。

### [这个 cross-entropy cost function](http://neuralnetworksanddeeplearning.com/chap3.html#the_cross-entropy_cost_function)

我们大多数人都觉得犯错令人不快。刚开始 学钢琴不久，我第一次在观众面前表演。我很 紧张，开始弹奏时把曲子弹低了一个八度。我一下子 乱了，直到有人指出我的错误才继续下去。我 非常尴尬。然而，尽管犯错令人不快，当我们 明显犯错时，我们也会学得很快。你可以肯定，下一次我在 观众面前演奏时，一定用了正确的八度！相比之下，当我们的 错误不那么明确时，我们学得就比较慢。

理想情况下，我们希望并期待我们的 neural networks 能从它们的 errors 中 learn fast。 实际情况是这样吗？为了回答这个 问题，我们来看一个 toy example。这个 example 涉及一个 neuron， 它只有一个 input：

![](../raw/media/38cec8e34f7e56829c9a9f3457aba229d2dbebde69751f939176b6c1dd5ed1a8.png)

我们将 train 这个 neuron，让它做一件简单得离谱的事：take input $1$ to output $0$。当然，这是一个如此 trivial 的 task， 以至于我们可以轻松地 by hand 找出合适的 weight 和 bias， 而不必 using 一个 learning algorithm。不过，事实证明， use gradient descent 来尝试 learn 一个 weight 和 bias 很有启发性。因此，我们来看看这个 neuron 如何 learns。

为了具体一些，我会 pick initial weight 为 $0.6$，并且 initial bias 为 $0.9$。这些是用作 learning 起点的 generic choices， 我并没有刻意挑选它们， 让它们有什么特别之处。这个 neuron 的 initial output 是 $0.82$，因此还需要相当多的 learning，我们的 neuron 才能 gets near 所需的 output，即 $0.0$。在下方右下角 Click「Run」， 看看这个 neuron 如何 learns 一个 much closer to $0.0$ 的 output。注意， 这不是 pre-recorded animation，你的 browser 实际上正在 computing gradient，然后 using gradient 来 update weight 和 bias，并 displaying result。learning rate 是 $\eta = 0.15$，事实证明它足够 slow，让我们能跟上 发生的事情，同时又足够 fast，让我们能在 短短几秒内获得大量 learning。cost 是 quadratic cost function，即 $C$， 它曾在 Chapter 1 中介绍过。我很快就会提醒你 cost function 的 exact form， 因此不必回头查找 definition。注意，你可以通过 再次 clicking「Run」来多次 run 这个 animation。

![原交互初始画面](../raw/initial-media/chap3-saturation1.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap3.html#saturation1)

正如你所见，这个 neuron rapidly learns 一个 weight 和 bias，它们 drives down cost，并 gives 一个约为 $0.09$ 的 neuron output。它还没有完全达到 desired output，即 $0.0$，但已经相当 不错了。不过，假设我们改为 choose starting weight 和 starting bias 都为 $2.0$。在这种情况下，initial output 是 $0.98$，这就错得非常离谱了。我们来看看这个 neuron 在这种情况下如何 learns 来 output $0$。再次 Click「Run」：

![原交互初始画面](../raw/initial-media/chap3-saturation2.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap3.html#saturation2)

尽管这个 example 使用相同的 learning rate（$\eta = 0.15$），我们 可以看到，learning 起初 much more slowly。事实上，在 最初大约 150 个 learning epochs 中，weights 和 biases 几乎没有 change。 随后 learning kicks in，而且与第一个 例子很相似，neuron 的 output rapidly moves closer to $0.0$。

与 human learning 相比，这种 behaviour 很奇怪。正如我 在本节开头所说，当我们在某件事上错得离谱时，我们往往学得最快。 但我们刚刚看到，我们的 artificial neuron 在错得离谱时，learning 非常困难， 远比它只错了一点点时困难。 而且，事实证明，这种 behaviour 不仅出现在这个 toy model 中，也出现在 more general networks 中。为什么 learning 这么 slow？ 我们能否找到避免这种 slowdown 的方法？

为了理解这个 problem 的根源，请考虑：我们的 neuron 通过 changing weight 和 bias 来 learns，其 rate 是 determined by 这个 cost function 的 partial derivatives，即 $\partial C/\partial w$ 和 $\partial C / \partial b$。因此，说「learning 很 slow」，实际上 就是 the same as 说那些 partial derivatives 很 small。 难点在于理解它们为什么很 small。为了理解这一点， 我们来 compute 这些 partial derivatives。回想一下，我们正在使用 quadratic cost function，根据 Equation [(6)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn6)，它是 given by 

$$
\begin{array}{rcl} C = \frac{(y-a)^2}{2}, \end{array}\tag{54}
$$

 其中，$a$ 是在 training input $x = 1$ 被 used 时 neuron 的 output，而 $y = 0$ 是 corresponding desired output。为了 write 它 more explicitly in terms of weight 和 bias，回想一下，$a = \sigma(z)$，其中 $z = wx+b$。通过 Using chain rule 来 differentiate with respect to weight 和 bias，我们 get 

$$
\begin{array}{rcll} \frac{\partial C}{\partial w} & = & (a-y)\sigma'(z) x = a \sigma'(z) &\quad\text{(55)}\\ \frac{\partial C}{\partial b} & = & (a-y)\sigma'(z) = a \sigma'(z), &\quad\text{(56)}\end{array}
$$

 其中，我已经 substituted $x = 1$ 和 $y = 0$。为了理解 这些 expressions 的 behaviour，我们来更仔细地看看 right-hand side 的 $\sigma'(z)$ term。回想一下 $\sigma$ function 的 shape：

![原书插图](../raw/initial-media/chap3-sigmoid_graph.png)

从这个 graph 可以看出，当 neuron 的 output 是 close to $1$ 时，curve gets very flat，因此 $\sigma'(z)$ gets very small。 Equations [(55)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn55) 和 [(56)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn56) 随后告诉我们， $\partial C / \partial w$ 和 $\partial C / \partial b$ get very small。这就是 learning slowdown 的根源。而且，正如 稍后我们将会看到的，learning slowdown 在 more general neural networks 中也会因基本相同的原因而发生，并不只出现在 我们一直探索的 toy example 中。

#### [介绍 cross-entropy cost function](http://neuralnetworksanddeeplearning.com/chap3.html#introducing_the_cross-entropy_cost_function)

我们如何应对 learning slowdown？事实证明，我们可以 通过 replacing quadratic cost with 一个不同的 cost function 来 solve 这个 problem，这个 cost function 称为 cross-entropy。为了理解 这个 cross-entropy，我们先稍微离开这个极其简单的 toy model。我们改为假设，我们正尝试 train 一个 neuron，它具有 几个 input variables，即 $x_1, x_2, \ldots$，corresponding weights $w_1, w_2, \ldots$，以及一个 bias，即 $b$：

![](../raw/media/be46c70d3acecfb3f3fa0f73a6dbb2637223f2411c3c964f240a03607b9dde4d.png)

这个 neuron 的 output 当然是 $a = \sigma(z)$，其中 $z = \sum_j w_j x_j+b$ 是这些 inputs 的 weighted sum。我们为这个 neuron define 如下 cross-entropy cost function： 

$$
\begin{array}{rcl} C = -\frac{1}{n} \sum_x \left[y \ln a + (1-y ) \ln (1-a) \right], \end{array}\tag{57}
$$

 其中，$n$ 是 training data 中 items 的 total number，sum 是 over 所有 training inputs，即 $x$，而 $y$ 是 corresponding desired output。

这个 expression [(57)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn57) 是否 fixes learning slowdown problem，并不显然。事实上，坦率地说，甚至 称它为一个 cost function 是否合理，都并不 显然！在处理 learning slowdown 之前，我们先看看 这个 cross-entropy 在什么意义上可以被 interpreted as 一个 cost function。

有两个 properties 尤其使得我们有理由 interpret 这个 cross-entropy 为一个 cost function。首先，它是 non-negative，也就是， $C > 0$。要理解这一点，请注意：(a) 在 [(57)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn57) 的 sum 中，所有 individual terms 都是 negative，因为这两个 logarithms 中的 numbers 都在 $0$ 到 $1$ 的 range 内；而且 (b) 在 sum 的前面有一个 minus sign。

其次，如果 neuron 的 actual output close to desired output， 对所有 training inputs 都如此，$x$，那么 cross-entropy 就会 close to zero\* \*为了 prove 这一点，我需要 assume，desired outputs $y$ 全都是 $0$ 或 $1$。例如，在 solving classification problems 时，或者 computing Boolean functions 时，通常就是这种情况。要理解我们不作出 这个 assumption 时会发生什么，请看本 section 末尾的 exercises。。要 理解这一点，例如可以 suppose，对于某个 input $x$，有 $y = 0$ 和 $a \approx 0$。在这种情况下，neuron 在这个 input 上表现良好。我们看到，cost 的 expression [(57)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn57) 中的 first term vanishes，因为 $y = 0$，而 second term 只是 $-\ln (1-a) \approx 0$。一种 similar analysis 在 $y = 1$ 和 $a \approx 1$ 时也 holds。因此，只要 actual output close to desired output，对 cost 的 contribution 就会是 low。

总之，cross-entropy 是 positive，并且会 tends toward zero，随着 neuron 越来越擅长 computing desired output（$y$），对所有 training inputs（$x$）都如此。这两者都是我们凭直觉 会期待一个 cost function 具有的 properties。事实上，这两个 properties 也同样由 quadratic cost 所 satisfied。所以，这对 cross-entropy 来说是个好消息。不过，cross-entropy cost function 的优势 在于，与 quadratic cost 不同，它 avoids learning slowing down 这个问题。要理解这一点，我们来 compute 这个 cross-entropy cost 的 partial derivative with respect to weights。我们 substitute $a = \sigma(z)$ into [(57)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn57)，并 apply chain rule 两次，obtaining： 

$$
\begin{array}{rcll} \frac{\partial C}{\partial w_j} & = & -\frac{1}{n} \sum_x \left( \frac{y }{\sigma(z)} -\frac{(1-y)}{1-\sigma(z)} \right) \frac{\partial \sigma}{\partial w_j} &\quad\text{(58)}\\ & = & -\frac{1}{n} \sum_x \left( \frac{y}{\sigma(z)} -\frac{(1-y)}{1-\sigma(z)} \right)\sigma'(z) x_j. &\quad\text{(59)}\end{array}
$$

 Putting 所有内容 over 一个 common denominator 并 simplifying 后，这 becomes： 

$$
\begin{array}{rcl} \frac{\partial C}{\partial w_j} & = & \frac{1}{n} \sum_x \frac{\sigma'(z) x_j}{\sigma(z) (1-\sigma(z))} (\sigma(z)-y). \end{array}\tag{60}
$$

 Using sigmoid function 的 definition（$\sigma(z) = 1/(1+e^{-z})$），再加上一点 algebra，我们可以 show $\sigma'(z) = \sigma(z)(1-\sigma(z))$。我会在下面的一个 exercise 中请你 verify 这一点， 不过现在我们先接受它。我们看到， $\sigma'(z)$ 和 $\sigma(z)(1-\sigma(z))$ 这些 terms 在 上面的 equation 中 cancel，而它会 simplifies，从而 become： 

$$
\begin{array}{rcl} \frac{\partial C}{\partial w_j} = \frac{1}{n} \sum_x x_j(\sigma(z)-y). \end{array}\tag{61}
$$

 这是一个漂亮的 expression。它告诉我们， weight learns 的 rate 是由 $\sigma(z)-y$ 所 controlled，也就是由 output 中的 error 来决定。error 越 larger，neuron 就会越 faster 地 learn。这正是我们凭直觉会期待的。尤其是，它 avoids 了 quadratic cost 的 analogous equation，也就是 Equation [(55)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn55) 中的 $\sigma'(z)$ term 所造成的 learning slowdown。 当我们使用 cross-entropy 时，$\sigma'(z)$ term 会 canceled out，我们就不再需要担心它是 small。这种 cancellation 是 cross-entropy cost function 所 ensured 的特殊奇迹。其实，这并不真是什么奇迹。正如我们稍后会看到的， cross-entropy 是特意 chosen 来具有这个 property 的。

同样，我们可以 compute bias 的 partial derivative。 我不会再次讲述所有细节，但你可以轻松 verify， 有 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b} = \frac{1}{n} \sum_x (\sigma(z)-y). \end{array}\tag{62}
$$

 同样，这 avoids 了 quadratic cost 的 analogous equation 中由 $\sigma'(z)$ term 所造成的 learning slowdown，那个 equation 是 Equation [(56)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn56)。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_35813)

*   请 Verify $\sigma'(z) = \sigma(z)(1-\sigma(z))$。

我们回到之前试过的那个 toy example，来 explore 使用 cross-entropy 而非 quadratic cost 时会发生什么。为了重新熟悉情况，我们先从 quadratic cost 表现不错的情况开始，其中 starting weight 是 $0.6$，starting bias 是 $0.9$。请 Press "Run"，看看我们 replace quadratic cost 为 cross-entropy 时会发生什么：

![原交互初始画面](../raw/initial-media/chap3-saturation3.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap3.html#saturation3)

不出所料，neuron 在这种情况下 learns perfectly well， 正如之前一样。现在我们来看看之前 neuron got stuck 的情况（[link](http://neuralnetworksanddeeplearning.com/chap3.html#saturation2_anchor)，可供 comparison），其中 weight 和 bias 都 starting at $2.0$：

![原交互初始画面](../raw/initial-media/chap3-saturation4.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap3.html#saturation4)

成功了！这次 neuron learned quickly，正如我们所希望的。如果 仔细观察，你可以看到，cost curve 的 slope 在 起初比 quadratic cost 的 对应的 corresponding curve 上起始的 flat region 要 much steeper。正是这种 steepness 由 cross-entropy 带给了我们，preventing 我们 getting stuck，恰恰是在 我们会期待 neuron 能 learn fastest 的时候，也就是 neuron 一开始 就 badly wrong 的时候。

我还没有说刚才展示的 examples 使用了什么 learning rate。 之前，使用 quadratic cost 时，我们使用的是 $\eta = 0.15$。 在新的 examples 中，我们应该使用相同的 learning rate 吗？ 事实上，随着 cost function 的 change，我们无法 确切地说使用“same” learning rate 意味着什么；这是一个 难以相提并论的 comparison。对于这两个 cost functions，我都只是 通过 experimented 来 find 一个 learning rate，让我们能够看清 发生了什么。如果尽管我这样说，你还是很好奇，那么这里就是 实情：刚才的 examples 中，我使用了 $\eta = 0.005$。

你可能会反驳说，learning rate 的 change 让上面的 graphs 毫无意义。如果 learning rate 的选择从一开始就是 arbitrary， 谁还在乎 neuron learns 得有多 fast？！这个反驳 没有抓住重点。这些 graphs 的重点并不是 learning 的 absolute speed，而是 learning 的 speed 如何 changes。 尤其是，当我们使用 quadratic cost 时，learning 会 _slower_， 在 neuron 是 unambiguously wrong 的时候，相比于后来 neuron gets closer to correct output 的时候；而使用 cross-entropy 时， learning 在 neuron 是 unambiguously wrong 的时候是 faster。这些 陈述并不 depend on learning rate 是如何 set 的。

我们一直在研究 single neuron 的 cross-entropy。不过， 很容易 generalize cross-entropy 到 many-neuron multi-layer networks。具体来说，suppose $y = y_1, y_2, \ldots$ 是 output neurons 的 desired values，也就是 final layer 中那些 neurons 的 desired values，而 $a^L_1, a^L_2, \ldots$ 是 actual output values。 那么，我们如下 define cross-entropy： 

$$
\begin{array}{rcl} C = -\frac{1}{n} \sum_x \sum_j \left[y_j \ln a^L_j + (1-y_j) \ln (1-a^L_j) \right]. \end{array}\tag{63}
$$

 这与我们之前的 expression 相同，也就是 Equation [(57)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn57)，只是现在其中的 $\sum_j$ 会 summing over 所有 output neurons。我不会 explicitly 进行 derivation，但应该不难相信，使用这个 expression [(63)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn63) 会 avoids many-neuron networks 中的 learning slowdown。如果你有兴趣，可以在 下面的 problem 中完成这个 derivation。

顺便说一下，我使用“cross-entropy”这个 term 的方式曾经 让一些早期读者感到困惑，因为它表面上似乎 与其他 sources 不一致。具体来说，常见的做法是 define 两个 probability distributions（$p_j$ 和 $q_j$）的 cross-entropy 为 $\sum_j p_j \ln q_j$。这个 definition 可以 connected to [(57)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn57)，如果我们 treat 一个 single sigmoid neuron as outputting 一个 probability distribution，consisting of 这个 neuron 的 activation $a$ 及其 complement $1-a$。

不过，当 final layer 中有许多 sigmoid neurons 时， activations 的 vector $a^L_j$ 通常并不 form 一个 probability distribution。因此，像 $\sum_j p_j \ln q_j$ 这样的 definition 甚至没有意义，因为我们所处理的并不是 probability distributions。你可以改而认为 [(63)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn63) 是 一个 per-neuron cross-entropies 的 summed set，其中 每个 neuron 的 activation 被 interpreted 为一个 two-element probability distribution 的一部分\* \*当然，在我们的 networks 中，没有 probabilistic elements，所以它们并不真是 probabilities。。在 这个意义上，[(63)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn63) 是 probability distributions 的 cross-entropy 的一个 generalization。

我们什么时候应该使用 cross-entropy 而非 quadratic cost？ 事实上，cross-entropy 几乎总是更好的选择， 只要 output neurons 是 sigmoid neurons。要理解原因，请考虑， 当我们 setting up network 时，通常会 initialize weights 和 biases，使用某种 randomization。有可能 那些 initial choices 会 result in network 对某个 training input 表现得 decisively wrong——也就是说，一个 output neuron 会已经 在应当为 $0$ 时 saturated near $1$，或者反过来。如果我们 使用 quadratic cost，这就会 slow down learning。它不会 stop learning completely，因为 weights 会 continue learning from 其他 training inputs，但这显然并不理想。

#### [Exercises](http://neuralnetworksanddeeplearning.com/chap3.html#exercises_824189)

*   cross-entropy 有一个容易弄错的地方，就是起初可能很难 记住这些 $y$s 和这些 $a$s 各自的 roles。 很容易弄混 right form 究竟是 $-[y \ln a + (1-y) \ln (1-a)]$ 还是 $-[a \ln y + (1-a) \ln (1-y)]$。当 $y = 0$ 或 $1$ 时，这些 expressions 中的第二个会发生什么 变化？这个 problem 也会影响第一个 expression 吗？为什么会或为什么不会？

*   在本 section 开头关于 single-neuron 的 discussion 中，我 argued，如果 $\sigma(z) \approx y$ for all training inputs，那么 cross-entropy 就是 small。这个 argument 依赖于 $y$ equal to $0$ 或 $1$ 中的一个。这在 classification problems 中通常成立， 但对于其他 problems（例如 regression problems），$y$ 有时可以 take values intermediate between $0$ and $1$。Show，这个 cross-entropy 仍然会 minimized，只要 $\sigma(z) = y$ for all training inputs。在这种情况下，cross-entropy 的 value 是： 
    
    $$
    \begin{array}{rcl} C = -\frac{1}{n} \sum_x [y \ln y+(1-y) \ln(1-y)]. \end{array}\tag{64}
    $$
    
     $-[y \ln y+(1-y)\ln(1-y)]$ 这个 quantity 有时被称为 [binary entropy](http://en.wikipedia.org/wiki/Binary_entropy_function)。

#### [Problems](http://neuralnetworksanddeeplearning.com/chap3.html#problems_382219)

*   **Many-layer multi-neuron networks** 采用 [上一 chapter](http://neuralnetworksanddeeplearning.com/chap2.html) 中 introduced 的 notation，show，对于 quadratic cost，partial derivative with respect to 位于 output layer 中的 weights 是 
    
    $$
    \begin{array}{rcl} \frac{\partial C}{\partial w^L_{jk}} & = & \frac{1}{n} \sum_x a^{L-1}_k (a^L_j-y_j) \sigma'(z^L_j). \end{array}\tag{65}
    $$
    
     每当一个 output neuron saturates on 一个 wrong value 时，$\sigma'(z^L_j)$ 这个 term 就会 causes learning slowdown。Show，对于 cross-entropy cost，针对一个 single training example $x$ 的 output error $\delta^L$ 是 given by 
    
    $$
    \begin{array}{rcl} \delta^L = a^L-y. \end{array}\tag{66}
    $$
    
     Use 这个 expression 来 show，partial derivative with respect to 位于 output layer 中的 weights 是 given by 
    
    $$
    \begin{array}{rcl} \frac{\partial C}{\partial w^L_{jk}} & = & \frac{1}{n} \sum_x a^{L-1}_k (a^L_j-y_j). \end{array}\tag{67}
    $$
    
     $\sigma'(z^L_j)$ 这个 term 已经 vanished，因此 cross-entropy avoids learning slowdown 这个 problem，不仅是在与一个 single neuron 一起 used 时如此，正如我们之前看到的，在 many-layer multi-neuron networks 中也是如此。这个 analysis 的一个 simple variation 对 biases 也 holds。如果你觉得这并不明显，那么你也应该 work through 那个 analysis。

*   **当我们的 output layer 中有 linear neurons 时 Using quadratic cost** Suppose，我们有一个 many-layer multi-neuron network。Suppose，final layer 中的所有 neurons 都是 _linear neurons_，也就是说，sigmoid activation function 没有被 applied，而 outputs 就是 $a^L_j = z^L_j$。Show， 如果我们 use quadratic cost function，那么针对一个 single training example $x$ 的 output error $\delta^L$ 是 given by 
    
    $$
    \begin{array}{rcl} \delta^L = a^L-y. \end{array}\tag{68}
    $$
    
     与前一个 problem 类似，use 这个 expression 来 show， partial derivatives with respect to 位于 output layer 中的 weights 和 biases 是 given by 
    
    $$
    \begin{array}{rcll} \frac{\partial C}{\partial w^L_{jk}} & = & \frac{1}{n} \sum_x a^{L-1}_k (a^L_j-y_j) &\quad\text{(69)}\\ \frac{\partial C}{\partial b^L_{j}} & = & \frac{1}{n} \sum_x (a^L_j-y_j). &\quad\text{(70)}\end{array}
    $$
    
     这 shows，如果 output neurons 是 linear neurons，那么 quadratic cost 就不会 give rise to 任何与 learning slowdown 有关的 problems。在这种情况下，quadratic cost 事实上是一个 适合 use 的 cost function。

#### [Using cross-entropy 来 classify MNIST digits](http://neuralnetworksanddeeplearning.com/chap3.html#using_the_cross-entropy_to_classify_mnist_digits)

cross-entropy 很容易 implement，作为一个 learns using gradient descent 和 backpropagation 的 program 的一部分。我们会在 [本 chapter 后面](http://neuralnetworksanddeeplearning.com/chap3.html#handwriting_recognition_revisited_the_code)这样做，developing 我们 [之前的 program](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits) 的一个 improved version，用于 classifying MNIST handwritten digits， `network.py`。这个新 program 叫作 `network2.py`，并且 incorporates 的不仅是 cross-entropy，还有本 chapter 中 developed 的其他几种 techniques\* \*这个 code 可以 [在 GitHub 上](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/network2.py)获取。。现在，我们先看看这个新 program classifies MNIST digits 的表现如何。与 Chapter 1 中一样，我们会 use 一个 有 $30$ 个 hidden neurons 的 network，并且 use 一个为 $10$ 的 mini-batch size。我们 set learning rate to $\eta = 0.5$\* \*在 Chapter 1 中， 我们 used quadratic cost 和一个为 $\eta = 3.0$ 的 learning rate。正如 上面讨论过的，当 cost function changed 时，无法 precisely 说明 use "same" learning rate 究竟意味着什么。 对于这两个 cost functions，我都 experimented 来 find 一个 learning rate， 使它在其他 hyper-parameter choices 已定的情况下 provides near-optimal performance。  
  
顺便说一下，有一个很 rough 的 general heuristic，用于 relating cross-entropy 和 quadratic cost 的 learning rate。正如我们之前看到的， quadratic cost 的 gradient terms 中多了一个 $\sigma' = \sigma(1-\sigma)$ term。Suppose 我们 average 这一项 over values， 对应 $\sigma$, $\int_0^1 d\sigma \sigma(1-\sigma) = 1/6$。我们看到 (非常 roughly)，在 same learning rate 下，quadratic cost learns average of $6$ times slower。这表明，一个 合理的起点是 divide quadratic cost 的 learning rate by $6$。当然，这个 argument 远非 rigorous，不应该太当真。不过，它 有时可以作为一个有用的起点。，并且我们 train，持续 $30$ epochs。 `network2.py` 的 interface 相比于 `network.py` 是 slightly different，但具体在做什么应该仍然很清楚。顺便说一下，你 可以 get 关于 `network2.py` 的 interface 的 documentation，方法是在 Python shell 中 using `help(network2.Network.SGD)` 这样的 commands。

\>>> import mnist\_loader
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()
\>>> import network2
\>>> net \= network2.Network(\[784, 30, 10\], cost\=network2.CrossEntropyCost)
\>>> net.large\_weight\_initializer()
\>>> net.SGD(training\_data, 30, 10, 0.5, evaluation\_data\=test\_data,
... monitor\_evaluation\_accuracy\=True)

顺便注意，`net.large_weight_initializer()` 这个 command 用于 initialize weights 和 biases，方式与 Chapter 1 中描述的相同。我们需要 run 这个 command，因为在 本 chapter 后面，我们会 change 我们的 networks 中的 default weight initialization。running 上述 sequence of commands 的 result 是一个 有 $95.49$ percent accuracy 的 network。这与我们在 Chapter 1 中 using quadratic cost 时 obtained 的 result——$95.42$ percent——已经很 close。

我们也看看 use $100$ 个 hidden neurons、 cross-entropy，而其他方面 keep parameters 为 same 的情况。在这种 情况下，我们 obtain 一个为 $96.82$ percent 的 accuracy。这相比于 Chapter 1 的 results 是一个 substantial improvement；当时，我们 using quadratic cost，obtained 了 $96.59$ percent 的 classification accuracy。 这看起来可能只是一个 small change，但请考虑，error rate 已经 dropped from $3.41$ percent to $3.18$ percent。也就是说，我们已经 eliminated 原有 errors 中约 one in fourteen。这是一个相当 实用的 improvement。

cross-entropy cost gives 我们与 quadratic cost 相比 similar 或 better 的 results，这很令人鼓舞。然而，这些 results 并不能 conclusively prove cross-entropy 是一个 better 的选择。 原因是，我在 choosing learning rate、mini-batch size 等 hyper-parameters 上只花了一点精力。 要让这个 improvement 真正有说服力，我们需要彻底地 做好 optimizing 这些 hyper-parameters 的工作。不过，这些 results 仍然令人鼓舞，并且 reinforce 了我们之前的 theoretical argument，即 相比于 quadratic cost，cross-entropy 是一个 better 的选择。

顺便说一下，这是一个普遍规律的一部分，我们将在 本 chapter，乃至本书其余很大一部分内容中看到它。我们会 develop 一种新 technique，试一试，然后 get "improved" 的 results。当然，看到这样的 improvements 是件好事。但 这些 improvements 的 interpretation 总是存在问题。 只有在我们投入巨大精力 optimizing 所有其他 hyper-parameters 之后，仍然看到 improvement， 它们才真正有说服力。 这需要大量工作和大量 computing power，而 我们通常不会进行这样的 exhaustive investigation。 相反，我们会依据与上述类似的 informal tests 继续推进。 不过，你应该记住，这些 tests 还达不到 definitive proof 的程度，并且要留意 arguments 正在 breaking down 的迹象。

到现在为止，我们已经花了很大篇幅讨论 cross-entropy。当它只能给我们的 MNIST results 带来一个 small improvement 时，为什么还要花 这么多精力？本 chapter 后面，我们会看到其他 techniques——尤其是 [regularization](http://neuralnetworksanddeeplearning.com/chap3.html#overfitting_and_regularization)——它们 会带来大得多的 improvements。那么，为什么如此关注 cross-entropy？ 部分原因是，cross-entropy 是一个 widely-used 的 cost function，因此值得好好理解。但更重要的 原因是，neuron saturation 是 neural nets 中的一个重要 problem，我们将在本书中反复回到这个 problem。因此， 我花了很大篇幅讨论 cross-entropy，因为它是一个很好的 试验场，可以从这里开始理解 neuron saturation，以及如何让它得到 addressed。

#### [cross-entropy mean 什么？它来自哪里？](http://neuralnetworksanddeeplearning.com/chap3.html#what_does_the_cross-entropy_mean_where_does_it_come_from)

我们对 cross-entropy 的 discussion 一直集中于 algebraic analysis 和 practical implementation。这很有用，但仍有一些 更广泛的 conceptual questions 尚未回答，例如：cross-entropy mean 什么？ 有没有某种 intuitive 的方式来思考 cross-entropy？而且， 我们最初究竟怎么会想出 cross-entropy？

我们先从这些问题中的最后一个开始：最初是什么可能 促使我们想到 cross-entropy 呢？ 假设我们已经发现了前面描述的 learning slowdown，并且 明白其 origin 是 $\sigma'(z)$ terms，它们位于 Equations [(55)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn55) 和 [(56)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn56) 中。盯着 这些 equations 看了一会儿之后，我们也许会想，是否可以 choose 一个 cost function，让 $\sigma'(z)$ term disappeared。在这种 情况下，对于一个 single training example $x$，cost $C = C_x$ 会 satisfy 

$$
\begin{array}{rcll} \frac{\partial C}{\partial w_j} & = & x_j(a-y) &\quad\text{(71)}\\ \frac{\partial C}{\partial b } & = & (a-y). &\quad\text{(72)}\end{array}
$$

 如果我们能够 choose 这个 cost function 来 make 这些 equations true， 那么它们就会以简单的方式 capture 这个 intuition：initial error 越 greater， neuron 就 learns 得越 faster。它们也会 eliminate learning slowdown 的 problem。事实上，starting from 这些 equations，我们现在会 show，可以 derive cross-entropy 的 form，只需跟着我们的 mathematical 直觉走。要 看清这一点，请注意，由 chain rule，我们有 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b} = \frac{\partial C}{\partial a} \sigma'(z). \end{array}\tag{73}
$$

 Using $\sigma'(z) = \sigma(z)(1-\sigma(z)) = a(1-a)$，上一个 equation becomes 

$$
\begin{array}{rcl} \frac{\partial C}{\partial b} = \frac{\partial C}{\partial a} a(1-a). \end{array}\tag{74}
$$

 Comparing to Equation [(72)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn72)，我们 obtain 

$$
\begin{array}{rcl} \frac{\partial C}{\partial a} = \frac{a-y}{a(1-a)}. \end{array}\tag{75}
$$

 Integrating 这个 expression with respect to $a$，gives 

$$
\begin{array}{rcl} C = -[y \ln a + (1-y) \ln (1-a)]+ {\rm constant}, \end{array}\tag{76}
$$

 其中含有某个 constant of integration。这是 一个 single training example $x$ 对 cost 的 contribution。为了 get full cost function，我们必须 average over training examples，从而 obtaining 

$$
\begin{array}{rcl} C = -\frac{1}{n} \sum_x [y \ln a +(1-y) \ln(1-a)] + {\rm constant}, \end{array}\tag{77}
$$

 这里的 constant 是每个 training example 的 individual constants 的 average。 因此我们看到， Equations [(71)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn71) 和 [(72)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn72) uniquely determine cross-entropy 的 form，up to 一个 overall constant term。 cross-entropy 并不是什么神奇地凭空 变出来的东西。相反，我们本来能够以简单 而自然的方式发现它。

cross-entropy 的 intuitive meaning 又是什么呢？我们应该如何 理解它？深入解释这一点，会让我们走得比我希望的 更远。不过，值得一提的是，有一种 来自 information theory 领域的 standard 方式，可以 interpreting cross-entropy。 粗略来说，这个想法是， cross-entropy 是一种 measure of surprise。具体来说，我们的 neuron 正在 尝试 compute 这个 function $x \rightarrow y = y(x)$。但实际上， 它 computes 这个 function $x \rightarrow a = a(x)$。假设我们把 $a$ 看作我们的 neuron 的 estimated probability，即 $y$ 是 $1$ 的概率，而 $1-a$ 是 $y$ 的 right value 为 $0$ 的 estimated probability。那么，cross-entropy measures 我们有多么 "surprised"，这是指 on average 而言，当我们得知 $y$ 的 true value 时。如果 output 是我们 expect 的，就会有 low surprise；如果 output 是 unexpected，就会有 high surprise。当然，我还没有确切说明 "surprise" 是什么意思，所以这些话也许显得空洞。但事实上， 有一种 precise 的 information-theoretic 方式，可以说明 surprise 是什么意思。遗憾的是，我不知道网上有什么出色、简短、 self-contained 的讨论来介绍这个主题。 不过，如果你想深入了解，Wikipedia 有一个 [简短的 summary](http://en.wikipedia.org/wiki/Cross_entropy#Motivation)，可以引导你沿着正确的方向起步。而 细节则可以通过研读相关材料来补足，这些材料介绍了 Kraft inequality，位于 [Cover and Thomas](http://books.google.ca/books?id=VWq5GG6ycxMC) 所著的 information theory 一书的 chapter 5 中。

#### [Problem](http://neuralnetworksanddeeplearning.com/chap3.html#problem_712707)

*   我们已经详细讨论过这种 learning slowdown，它可能 occur 在 output neurons saturate 时，出现在 using quadratic cost 来 train 的 networks 中。另一个可能 inhibit learning 的 factor，是 Equation [(61)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn61) 中 $x_j$ term 的 presence。由于 这个 term，当一个 input $x_j$ near to zero 时，corresponding weight $w_j$ 就会 learn slowly。请 Explain 为什么不可能 通过对一个 cost function 的巧妙 choice 来 eliminate 这个 $x_j$ term。

#### [Softmax](http://neuralnetworksanddeeplearning.com/chap3.html#softmax)

在这个 chapter 中，我们主要会 use cross-entropy cost 来处理 learning slowdown 的 problem。不过，我想简要介绍 处理这个 problem 的另一种 approach，它基于所谓的 _softmax_ layers of neurons。实际上，我们并不打算在这个 chapter 剩余部分 use softmax layers，所以如果你非常 赶时间，可以跳到下一节。不过，softmax 仍然值得理解，部分原因是它本身 很有趣，另一部分原因是我们会在 [Chapter 6](http://neuralnetworksanddeeplearning.com/chap6.html) 中 use softmax layers，届时我们会讨论 deep neural networks。

softmax 的想法，是为我们的 neural networks define 一个新 type 的 output layer。它与 sigmoid layer 一样， 先 forming weighted inputs\* \*在介绍 softmax 时， 我们会经常 use 在 [上一 chapter](http://neuralnetworksanddeeplearning.com/chap2.html) 中 introduced 的 notation。你也许可以重读那个 chapter，如果你需要回忆这些 notation 的含义。 $z^L_j = \sum_{k} w^L_{jk} a^{L-1}_k + b^L_j$。然而， 我们不 apply sigmoid function 来 get output。相反，在一个 softmax layer 中，我们 apply 所谓的 _softmax function_ 于 $z^L_j$。根据这个 function， $j$th output neuron 的 activation $a^L_j$ 是 

$$
\begin{array}{rcl} a^L_j = \frac{e^{z^L_j}}{\sum_k e^{z^L_k}}, \end{array}\tag{78}
$$

 其中，在 denominator 中，我们 sum over 所有 output neurons。

如果你不熟悉 softmax function， Equation [(78)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn78) 可能看起来相当晦涩。我们为什么要 use 这个 function， 当然并不明显。而且，这会如何帮助 我们处理 learning slowdown problem，也并不明显。 为了更好地理解 Equation [(78)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn78)，假设我们有一个 具有 four 个 output neurons 的 network，以及 four 个 corresponding weighted inputs，我们将 denote 它们为 $z^L_1, z^L_2, z^L_3$ 和 $z^L_4$。下面 Shown 的是一些 adjustable sliders，它们 showing weighted inputs 的 possible values，以及 corresponding output activations 的 graph。一个不错的 探索起点，是 using 最下面的 slider 来 increase $z^L_4$：

![原交互初始画面](../raw/initial-media/chap3-softmax.png)  
[查看原交互](http://neuralnetworksanddeeplearning.com/chap3.html#slider1)

当你 increase $z^L_4$ 时，你会看到 corresponding output activation $a^L_4$ 的 increase，以及其他 output activations 的 decrease。类似地，如果你 decrease $z^L_4$，那么 $a^L_4$ 就会 decrease，而所有其他 output activations 都会 increase。实际 上，如果仔细看，你会发现，在这两种 cases 下，其他 activations 的 total change exactly compensates for $a^L_4$ 的 change。原因是，output activations 是 guaranteed 会 always sum up to $1$，正如我们可以 prove，只需 using Equation [(78)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn78) 和少量 algebra： 

$$
\begin{array}{rcl} \sum_j a^L_j & = & \frac{\sum_j e^{z^L_j}}{\sum_k e^{z^L_k}} = 1. \end{array}\tag{79}
$$

 因此，如果 $a^L_4$ increases，那么其他 output activations 就必须 decrease by same total amount，以 ensure 所有 activations 的 sum remains $1$。当然，similar statements 也 hold for 所有其他 activations。

Equation [(78)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn78) 还 implies，output activations 全部是 positive，因为 exponential function 是 positive。 通过 Combining 这一点与上一段中的 observation，我们看到， softmax layer 的 output 是一个 positive numbers 的 set，它们 sum up to $1$。换句话说，softmax layer 的 output 可以 看作一个 probability distribution。

一个 softmax layer outputs 一个 probability distribution 这一点 相当令人满意。在许多 problems 中，能够 interpret output activation $a^L_j$ 为 network 对 correct output 是 $j$ 的 probability 的 estimate，是很方便的。因此，例如，在 MNIST classification problem 中，我们可以 interpret $a^L_j$ 为 network 对 correct digit classification 是 $j$ 的 estimated probability。

相比之下，如果 output layer 是一个 sigmoid layer，那么我们 当然不能 assume 这些 activations formed 一个 probability distribution。我不会明确地 prove 这一点，但应该不难相信， 一个 sigmoid layer 的 activations 不会 in general form 一个 probability distribution。因此，使用一个 sigmoid output layer 时，我们就没有 这种对 output activations 的简单 interpretation。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_332838)

*   Construct 一个 example，showing explicitly：在一个具有 sigmoid output layer 的 network 中，output activations $a^L_j$ 并不总会 sum to $1$。

我们开始对 softmax function 以及 softmax layers 的行为方式有些感觉了。回顾一下目前的内容： Equation [(78)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn78) 中的 exponentials ensure 所有 output activations 都是 positive。而 Equation [(78)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn78) 的 denominator 中的 sum ensures 这些 softmax outputs sum to $1$。因此，那个特定的 form 不再显得那么神秘：相反， 它是一种很自然的方式，能够 ensure 这些 output activations form 一个 probability distribution。你可以认为 softmax 是一种对 这些 $z^L_j$ 进行 rescaling，然后对它们进行 squishing together，以 form 一个 probability distribution 的方式。

#### [Exercises](http://neuralnetworksanddeeplearning.com/chap3.html#exercises_193619)

*   **Monotonicity of softmax** Show：如果 $j = k$，$\partial a^L_j / \partial z^L_k$ 就是 positive；如果 $j \neq k$，就是 negative。因此， increasing $z^L_j$ 就 guaranteed to increase 其 corresponding output activation，$a^L_j$，并且会 decrease 所有 其他 output activations。我们已经通过 sliders empirically 看到了这一点，但这是一个 rigorous proof。

*   **Non-locality of softmax** sigmoid layers 的一个好处是， output $a^L_j$ 是一个 function of 其 corresponding weighted input，$a^L_j = \sigma(z^L_j)$。Explain 为什么对于一个 softmax layer 情况并非如此：任何一个特定的 output activation $a^L_j$ 都 depends on _所有_ weighted inputs。

#### [Problem](http://neuralnetworksanddeeplearning.com/chap3.html#problem_905066)

*   **Inverting 这个 softmax layer** Suppose 我们有一个 neural network， 它具有一个 softmax output layer，并且 activations $a^L_j$ 是 known。 Show：其 corresponding weighted inputs 具有 form $z^L_j = \ln a^L_j + C$，其中某个 constant $C$ 是 independent of $j$ 的。

**这个 learning slowdown problem:** 我们现在已经对 由 neurons 组成的 softmax layers 相当熟悉了。但我们 还没有看到 softmax layer 如何让我们处理 learning slowdown problem。为了理解这一点，我们来 define 这个 _log-likelihood_ cost function。我们会用 $x$ 来 denote 一个 network 的 training input，并用 $y$ 来 denote 其 corresponding desired output。那么，associated to 这个 training input 的 log-likelihood cost 是 

$$
\begin{array}{rcl} C \equiv -\ln a^L_y. \end{array}\tag{80}
$$

 因此，例如，如果我们用 MNIST images 进行 training，并且 input 一个 $7$ 的 image，那么 log-likelihood cost 就是 $-\ln a^L_7$。为了看出 这在直觉上是合理的，考虑 network 表现良好的情况，也就是说，它 confident 这个 input 是一个 $7$。在 这种情况下，它会为 corresponding probability $a^L_7$ estimate 一个 close to $1$ 的 value，因此 cost $-\ln a^L_7$ 会是 small。相比之下，当 network 表现不那么好时， probability $a^L_7$ 会是 smaller，而 cost $-\ln a^L_7$ 会是 larger。因此，log-likelihood cost 的行为符合我们对 cost function 的预期。

那么 learning slowdown problem 呢？为了 analyze 这一点，回想一下， learning slowdown 的关键是 quantities $\partial C / \partial w^L_{jk}$ 和 $\partial C / \partial b^L_j$ 的 behaviour。我不会明确地逐步讲解 derivation——我会让你 在下面的 problems 中完成它——但只需一点 algebra，你就可以 show：\* \*注意，我在这里是在 abusing notation，使用 $y$ 的 方式与上一段略有不同。在上一段中，我们 用 $y$ 来 denote 这个 network 的 desired output——例如， 如果一个 $7$ 的 image 被 input，就 output 一个 "$7$"。但在 接下来的 equations 中，我用 $y$ 来 denote 与 $7$ corresponds to 的 output activations 的 vector，也就是说，一个 vector，其中全是 $0$s，except for 一个 $1$ 在 $7$th location。 

$$
\begin{array}{rcll} \frac{\partial C}{\partial b^L_j} & = & a^L_j-y_j &\quad\text{(81)}\\ \frac{\partial C}{\partial w^L_{jk}} & = & a^{L-1}_k (a^L_j-y_j) &\quad\text{(82)}\end{array}
$$

 这些 equations 是 same as 我们先前对 cross-entropy 的 analysis 中 obtained 的 analogous expressions。例如，Compare Equation [(82)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn82) 与 Equation [(67)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn67)。这是 同一个 equation，尽管在后者中，我已经 averaged over training instances。而且，正如先前的 analysis 中一样，这些 expressions ensure 我们不会遇到 learning slowdown。事实上， 把一个使用 log-likelihood cost 的 softmax output layer 看作 与一个使用 cross-entropy cost 的 sigmoid output layer 相当 similar to，是有帮助的。

鉴于这种 similarity，你应该使用 sigmoid output layer 和 cross-entropy，还是 softmax output layer 和 log-likelihood 呢？事实上， 在许多情况下，两种 approaches 都表现良好。在本 chapter 剩下的部分，我们会使用 sigmoid output layer，配合 cross-entropy cost。稍后，在 [Chapter 6](http://neuralnetworksanddeeplearning.com/chap6.html) 中，我们会 有时使用 softmax output layer，配合 log-likelihood cost。 这样切换是为了让我们后面的一些 networks 更加 similar to 某些有影响力的 academic papers 中的 networks。作为 一个更普遍的 principle，只要你想 interpret 这些 output activations as probabilities，softmax plus log-likelihood 就值得 使用。这并不总是需要考虑的事，但对于 涉及 disjoint classes 的 classification problems（比如 MNIST）可能很有用。

#### [Problems](http://neuralnetworksanddeeplearning.com/chap3.html#problems_805405)

*   Derive Equations [(81)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn81) 和 [(82)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn82)。

*   **"softmax" 这个名称从何而来？** Suppose 我们 change 这个 softmax function，使 output activations 是 given by 
    
    $$
    \begin{array}{rcl} a^L_j = \frac{e^{c z^L_j}}{\sum_k e^{c z^L_k}}, \end{array}\tag{83}
    $$
    
     其中 $c$ 是一个 positive constant。注意，$c = 1$ corresponds to 这个 standard softmax function。但如果我们使用 $c$ 的一个不同 value， 就会得到一个不同的 function，不过它在 qualitatively 上仍然相当 similar to softmax。具体而言，show 这些 output activations form 一个 probability distribution，就像通常的 softmax 一样。Suppose 我们让 $c$ become large，即 $c \rightarrow \infty$。这些 output activations $a^L_j$ 的 limiting value 是什么？在 solving 这个 problem 后，你应该能明白为什么我们 把 $c = 1$ function 看作 maximum function 的一个 "softened" 版本。这就是 "softmax" 一词的由来。

*   **使用 softmax 和 log-likelihood cost 的 Backpropagation** 在 上一 chapter 中，我们为一个 containing sigmoid layers 的 network derived 了 backpropagation algorithm。 为了对一个具有 softmax layer 的 network apply 这个 algorithm， 我们需要找出一个 expression，来表示 final layer 中的 error $\delta^L_j \equiv \partial C / \partial z^L_j$。 Show 一个合适的 expression 是： 
    
    $$
    \begin{array}{rcl} \delta^L_j = a^L_j -y_j. \end{array}\tag{84}
    $$
    
     使用这个 expression，我们就可以对一个使用 softmax output layer 和 log-likelihood cost 的 network apply 这个 backpropagation algorithm。

### [Overfitting 和 regularization](http://neuralnetworksanddeeplearning.com/chap3.html#overfitting_and_regularization)

Nobel prizewinning physicist Enrico Fermi 曾被问到， 他对几位同事曾 proposed 作为一个重要的 unsolved physics problem 的 solution 的 mathematical model 有何看法。这个 model gave 极好的 agreement with experiment，但 Fermi 持怀疑态度。他 问这个 model 中有多少 free parameters 可以被 set。"Four" 是得到的回答。Fermi 回答道\* \*这段引文来自一篇 有趣的文章，作者是 [Freeman Dyson](http://www.nature.com/nature/journal/v427/n6972/full/427297a.html)，他也是 proposed 那个 flawed model 的人之一。一个 four-parameter 大象可以在 [这里](http://www.johndcook.com/blog/2011/06/21/how-to-fit-an-elephant/)找到。 ： "我记得我的朋友 Johnny von Neumann 过去常说，用 four 个 parameters，我就能 fit 一头大象；用 five 个，我就能让它扭动 鼻子。"。

当然，这里的意思是，具有大量 free parameters 的 models 可以 describe 范围广得惊人的 phenomena。即使 这样的 model 与现有 data agrees well，也不意味着它是一个 好的 model。它可能只是意味着这个 model 中有足够的 freedom， 可以 describe 几乎任何具有 given size 的 data set，而没有 capturing 对 underlying phenomenon 的任何真正 insights。当 这种情况发生时，model 对现有 data 会表现良好，但会 无法 generalize to 新的情况。一个 model 真正的 test，是它能否在以前未曾 exposed to 的情况下 make predictions。

Fermi 和 von Neumann 曾对具有 four 个 parameters 的 models 持怀疑态度。 我们用于 classifying MNIST digits 的 30 hidden neuron network 有接近 24,000 个 parameters！这可是很多 parameters。我们的 100 hidden neuron network 有接近 80,000 个 parameters，而 state-of-the-art deep neural nets 有时 contain millions 甚至 billions 个 parameters。 我们应该相信这些 results 吗？

让我们构造一种情形，让这个问题更明确：我们的 network 在 generalizing 到新情形时表现很差。我们会使用我们的 30 hidden neuron network，它有 23,860 个 parameters。但我们不会 使用全部 50,000 张 MNIST training images 来 train 这个 network。相反， 我们只会使用前 1,000 张 training images。使用这个 restricted set，会让 generalization 的问题更加明显。 我们会采用与之前类似的方式 train，使用 cross-entropy cost function，learning rate 为 $\eta = 0.5$，mini-batch size 为 $10$。不过，我们会 train 400 epochs，这是一个比之前稍微 larger 的 number，因为我们没有使用那么多 training examples。 让我们用 `network2` 看看 cost function 如何 changes：

 
\>>> import mnist\_loader 
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()
\>>> import network2 
\>>> net \= network2.Network(\[784, 30, 10\], cost\=network2.CrossEntropyCost) 
\>>> net.large\_weight\_initializer()
\>>> net.SGD(training\_data\[:1000\], 400, 10, 0.5, evaluation\_data\=test\_data,
... monitor\_evaluation\_accuracy\=True, monitor\_training\_cost\=True)

利用这些 results，我们可以 plot 当 network learns 时 cost 如何 changes\* \*这张以及接下来的四张 graphs，是由 program [overfitting.py](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/fig/overfitting.py) generated 的。 ：

![](../raw/media/7716802a840abebf3ff84d14b4a7d4994d53f4267e3b8058a6336e29072cef01.png)

这看起来令人鼓舞，showing 的是 cost 的 smooth decrease，正如 我们所预期的。注意，我只 shown 了 training epochs 200 through 399。 这让我们能近距离看清 learning 后期的 stages， 而我们将会看到，有趣的事情恰恰发生在那里。

现在，让我们看看 test data 上的 classification accuracy 如何 changes over time：

![](../raw/media/d96cc37418b823883ce99bd935b9237052f0f9443b3986baeff8a5c0006f432a.png)

我又大幅 zoomed in 了。在前 200 个 epochs（未 shown）中，accuracy rises 到 just under 82 percent。随后 learning gradually slows down。最后，在大约 epoch 280 时，classification accuracy 几乎 stops improving。后来的 epochs 只是出现 small stochastic fluctuations，位置 near epoch 280 时 accuracy 的 value。 对比之前那张 graph，其中 associated to training data 的 cost continues to smoothly drop。如果我们只看这个 cost，就会觉得我们的 model 仍在 getting "better"。但是， test accuracy 的 results 表明，这种 improvement 是一种假象。就像 Fermi 不喜欢的那个 model，我们的 network 在 epoch 280 之后 learns 的内容 不再 generalizes 到 test data。因此，这不是 useful learning。我们说，这个 network 在 epoch 280 之后发生了 _overfitting_ 或 _overtraining_。

你也许会想，这里的问题是否在于，我看的是 training data 上的 _cost_，而不是 test data 上的 _classification accuracy_。换句话说， 问题也许在于，我们在拿苹果和橘子作 comparison。如果我们 compared training data 上的 cost 和 test data 上的 cost，从而 comparing similar measures，会发生什么？或者，我们能否 compare training data 和 test data 两者的 classification accuracy？实际上，无论我们怎样作 comparison，基本上都会出现相同的 phenomenon。不过， 细节确实会有所不同。例如，让我们看看 test data 上的 cost：

![](../raw/media/e2e10d4f7b4736e8f0e1da47aedc11fd85105c3cb0f0b4d773802a68fb60e8ea.png)

我们可以看到，test data 上的 cost improves，直到大约 epoch 15，但在那之后，它实际上开始 get worse，尽管 training data 上的 cost 正在 continuing to get better。这是 我们的 model 正在 overfitting 的另一个迹象。不过，这又带来一个疑问： 我们应该 regard epoch 15 还是 epoch 280 为 overfitting 开始 dominate learning 的 point？从 实际角度看，我们真正关心的是 improving test data 上的 classification accuracy，而 test data 上的 cost 只不过是 classification accuracy 的 proxy。因此， 最合理的做法是 regard epoch 280 为这样一个 point：在它之后， overfitting 在我们的 neural network 中 dominating learning。

另一个 overfitting 的迹象，可以从 training data 上的 classification accuracy 中看出：

![](../raw/media/cc5a251fb2d7969639322f84856a06c19d7b01edff6c56d215bc1bdaa850ec13.png)

accuracy 一路 rises up to $100$ percent。也就是说，我们的 network correctly classifies 全部 $1,000$ 张 training images！与此同时， 我们的 test accuracy tops out at 仅 $82.27$ percent。因此，我们的 network 确实在 learning training set 的 peculiarities，而不仅仅是 一般意义上的 recognizing digits。这几乎就像我们的 network 只是在 memorizing training set，却没有做到 understanding digits well 到足以 generalize 到 test set 的程度。

Overfitting 是 neural networks 中的一个严重问题。对于现代 networks，尤其 如此，它们往往有 very large numbers 的 weights 和 biases。为了 train effectively，我们需要一种 detecting 何时正在发生 overfitting 的办法，这样才不会 overtrain。我们也希望 有一些 techniques，用于 reducing overfitting 的 effects。

detect overfitting 的明显办法，就是使用上面的 approach， 在我们的 network trains 时，keeping track of test data 上的 accuracy。如果 我们发现 test data 上的 accuracy 不再 improving，那么 我们就应该 stop training。当然，严格来说，这并不 一定是 overfitting 的迹象。也有可能 test data 和 training data 上的 accuracy 同时 stop improving。 尽管如此，采用这种 strategy 仍能 prevent overfitting。

实际上，我们会使用这种 strategy 的一种变体。回想一下，当我们 load in MNIST data 时，会 load in 三个 data sets：

 
\>>> import mnist\_loader 
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()

到目前为止，我们一直在使用 `training_data` 和 `test_data`，同时 ignoring `validation_data`。 `validation_data` contains $10,000$ 张 digits 的 images，这些 images 是 different from MNIST training set 中的 $50,000$ 张 images，以及 MNIST test set 中的 $10,000$ 张 images。我们不会使用 `test_data` 来 prevent overfitting，而会使用 `validation_data`。为此，我们会采用与上面针对 `test_data` 所描述的基本相同的 strategy。也就是说，我们会 在每个 epoch 结束时 compute `validation_data` 上的 classification accuracy。 一旦 `validation_data` 上的 classification accuracy 已经 saturated，我们就 stop training。这种 strategy 称为 _early stopping_。当然，在实践中，我们不会 立刻知道 accuracy 何时已经 saturated。相反，我们会 continue training，直到我们确信 accuracy 已经 saturated\* \*需要一定判断，才能 determine 何时 stop。在之前的 graphs 中，我 identified epoch 280 为 accuracy saturated 的位置。这个判断可能过于悲观。 Neural networks 有时会在 training 中 plateau 一段时间，然后才 continuing to improve。如果甚至在 epoch 400 之后还可能发生更多 learning， 我也不会感到意外，不过，任何进一步 improvement 的 magnitude 很可能都是 small。因此，我们可以 为 early stopping 采用或多或少 aggressive 的 strategies。。

为什么使用 `validation_data` 来 prevent overfitting，而不是 `test_data`？实际上，这是一个更一般的 strategy 的一部分：使用 `validation_data` 来 evaluate hyper-parameters 的不同 trial choices，例如用于 train 的 epochs 的 number、learning rate、best network architecture， 等等。我们用这些 evaluations 来 find 并 set hyper-parameters 的 good values。其实，虽然直到现在我才提到 这一点，但这也是我得出本书前面那些 hyper-parameter choices 的 部分依据。（关于这一点， [后面](http://neuralnetworksanddeeplearning.com/chap3.html#how_to_choose_a_neural_network's_hyper-parameters)会进一步讨论。）

当然，这丝毫没有回答我们为什么 使用 `validation_data` 来 prevent overfitting，而不是 `test_data`。相反，它把这个问题换成了一个更一般的 问题：为什么我们使用 `validation_data`，而不是 `test_data`，来 set good hyper-parameters？要理解 原因，请考虑：在 setting hyper-parameters 时，我们很可能会 try 许多不同的 hyper-parameters choices。如果我们根据 `test_data` 的 evaluations 来 set hyper-parameters， 最终就可能会 overfitting 我们的 hyper-parameters 到 `test_data`。也就是说，我们最终可能会 finding 一些 hyper-parameters， 它们 fit `test_data` 的特定 peculiarities，但 network 的 performance 却不会 generalize 到其他 data sets。 我们通过使用 `validation_data` 来 figuring out hyper-parameters， 以防止这种情况。然后，一旦我们得到了想要的 hyper-parameters， 就使用 `test_data` 对 accuracy 作最后一次 evaluation。 这使我们确信，`test_data` 上的 results 是 我们的 neural network generalizes 得有多好的 true measure。换一种 说法，你可以把 validation data 看作一种 training data，它帮助我们 learn good hyper-parameters。这种 finding good hyper-parameters 的 approach 有时称为 _hold out_ method，因为 `validation_data` 被 kept apart， 或从 `training_data` 中 "held out"。

在实践中，即使已经 evaluating `test_data` 上的 performance， 我们也可能改变主意，想要 try 另一种 approach——也许是不同的 network architecture——这会 涉及 finding 一组新的 hyper-parameters。如果这样做， 难道不会有最终也 overfitting 到 `test_data` 的 风险吗？我们是否需要 data sets 的 potentially infinite regress，才能 确信我们的 results 会 generalize？要全面回应这种担忧， 是一个深刻而困难的问题。不过，出于我们的实际 目的，我们不会过于担心这个问题。 相反，我们会继续前进，使用基本的 hold out method，以 `training_data`、`validation_data` 和 `test_data` 为依据，如上所述。

到目前为止，我们考察的是仅使用 1,000 张 training images 时的 overfitting。如果使用包含 50,000 张 images 的 full training set，会发生什么？我们会 keep 其他所有 parameters 为 same (30 hidden neurons，learning rate 0.5，mini-batch size 为 10)，但会 train， 使用全部 50,000 张 images，共 30 epochs。这里有一张 graph，展示 training data 和 test data 两者的 classification accuracy 的 results。注意，我在这里使用了 test data，而不是 validation data，目的是使这些 results 能与之前的 graphs 更 directly comparable。

![](../raw/media/1b3963515d0fd2761aebf781f0b2ebe892752486ea92a330812fca0ba551a9ab.png)

如你所见，test 和 training data 上的 accuracy 比我们使用 1,000 个 training examples 时 remain much closer together。具体来 说，best classification accuracy 为 $97.86$ percent，在 training data 上只比 test data 上的 $95.33$ percent $2.53$ percent higher。 而这是 compared to 我们 先前 $17.73$ percent 的 gap！Overfitting 仍在发生，但已经 greatly reduced。我们的 network 正在 generalizing much better，从 training data 到 test data。总体来说，reducing overfitting 的最佳方法之一是 increase training data 的 size。有了足够的 training data，即使一个 very large network 也很难 overfit。遗憾的是，training data 可能价格昂贵或者难以 获取，因此这并非始终是一个可行的选择。

#### [Regularization](http://neuralnetworksanddeeplearning.com/chap3.html#regularization)

Increasing training data 的 amount 是 reducing overfitting 的一种方法。我们还有其他方法可以 reduce overfitting occurs 的 extent 吗？一种可能的 approach 是 reduce 我们 network 的 size。不过，large networks 有可能比 small networks more powerful，因此这是一个我们只会勉强采用的 选择。

幸运的是，还有其他 techniques 可以 reduce overfitting， 即使我们已有 fixed network 和 fixed training data。这些被 称为 _regularization_ techniques。在这个 section 中，我将介绍 最常用的 regularization techniques 之一，这种 technique 有时称为 _weight decay_ 或 _L2 regularization_。 L2 regularization 的想法是在 cost function 中 add 一个 extra term，这个 term 称为 _regularization term_。下面是 regularized cross-entropy：

$$
\begin{array}{rcl} C = -\frac{1}{n} \sum_{xj} \left[ y_j \ln a^L_j+(1-y_j) \ln (1-a^L_j)\right] + \frac{\lambda}{2n} \sum_w w^2. \end{array}\tag{85}
$$

第一个 term 就是 cross-entropy 的通常 expression。 不过，我们 added 第二个 term，也就是 network 中所有 weights 的 squares 的 sum。它 scaled by 一个 factor $\lambda / 2n$，其中 $\lambda > 0$ 称为 _regularization parameter_，而 $n$ 和往常一样，是我们 training set 的 size。 稍后我会讨论 $\lambda$ 是如何 chosen 的。另外，值得注意 的是，regularization term _不_ include biases。我 还会在下面再谈这一点。

当然，也可以 regularize 其他 cost functions，例如 quadratic cost。这可以用类似的方式完成：

$$
\begin{array}{rcl} C = \frac{1}{2n} \sum_x \|y-a^L\|^2 + \frac{\lambda}{2n} \sum_w w^2. \end{array}\tag{86}
$$

在这两种情况下，我们都可以 write regularized cost function 为 

$$
\begin{array}{rcl} C = C_0 + \frac{\lambda}{2n} \sum_w w^2, \end{array}\tag{87}
$$

，其中 $C_0$ 是 original、unregularized cost function。

Intuitively，regularization 的 effect 是让 network prefers to learn small weights，其他条件都相同。Large weights 只有在它们 considerably improve cost function 的第一 part 时才会被 allowed。换句话说，regularization 可以被 看作一种在 finding small weights 和 minimizing original cost function 之间 compromising 的方法。这个 compromise 的 两个 elements 的 relative importance depends on $\lambda$ 的 value：当 $\lambda$ 是 small 时，我们更倾向于 minimize original cost function， 但当 $\lambda$ 是 large 时，我们更倾向于 small weights。

现在，做出这种 compromise 为什么 会帮助 reduce overfitting，确实一点也不显然！但事实证明，它确实会。我们会在 下一个 section 讨论它为什么有帮助。不过，首先， 让我们 work through 一个 showing regularization 确实会 reduce overfitting 的 example。

要 construct 这样的 example，我们首先得弄清如何 apply 我们的 stochastic gradient descent learning algorithm 于一个 regularized neural network。具体来说，我们需要知道如何 compute network 中所有 weights 和 biases 的 partial derivatives $\partial C / \partial w$ 和 $\partial C / \partial b$。Taking Equation [(87)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn87) 的 partial derivatives 会 gives

$$
\begin{array}{rcll} \frac{\partial C}{\partial w} & = & \frac{\partial C_0}{\partial w} + \frac{\lambda}{n} w &\quad\text{(88)}\\ \frac{\partial C}{\partial b} & = & \frac{\partial C_0}{\partial b}. &\quad\text{(89)}\end{array}
$$

这些 $\partial C_0 / \partial w$ 和 $\partial C_0 / \partial b$ terms 可以 computed using backpropagation，正如 [上一 chapter](http://neuralnetworksanddeeplearning.com/chap2.html) 所述。因此我们发现， compute regularized cost function 的 gradient 很容易：只要照常 use backpropagation，然后在 所有 weight terms 的 partial derivative 上 add $\frac{\lambda}{n} w$。这些 partial derivatives with respect to biases 是 unchanged，所以 biases 的 gradient descent learning rule 相比通常的 rule 不会 change：

$$
\begin{array}{rcl} b & \rightarrow & b -\eta \frac{\partial C_0}{\partial b}. \end{array}\tag{90}
$$

weights 的 learning rule becomes：

$$
\begin{array}{rcll} w & \rightarrow & w-\eta \frac{\partial C_0}{\partial w}-\frac{\eta \lambda}{n} w &\quad\text{(91)}\\ & = & \left(1-\frac{\eta \lambda}{n}\right) w -\eta \frac{\partial C_0}{\partial w}. &\quad\text{(92)}\end{array}
$$

这与通常的 gradient descent learning rule 是 exactly the same， 不过我们先按一个 factor $1-\frac{\eta \lambda}{n}$ rescale weight $w$。这种 rescaling 有时被称为 _weight decay_，因为它会让 weights smaller。乍 看之下，这似乎意味着 weights 正被 driven unstoppably toward zero。但这不对，因为另一个 term 可能 lead weights to increase，如果这样做 causes unregularized cost function 的 decrease。

好，gradient descent 就是这样 works 的。那么 stochastic gradient descent 呢？嗯，就像在 unregularized stochastic gradient descent 中一样，我们可以通过 averaging over 一个包含 $m$ 个 training examples 的 mini-batch 来 estimate $\partial C_0 / \partial w$。因此，stochastic gradient descent 的 regularized learning rule becomes (c.f. Equation [(20)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn20))

$$
\begin{array}{rcl} w \rightarrow \left(1-\frac{\eta \lambda}{n}\right) w -\frac{\eta}{m} \sum_x \frac{\partial C_x}{\partial w}, \end{array}\tag{93}
$$

其中 sum 是 over mini-batch 中的 training examples $x$，而 $C_x$ 是每个 training example 的 (unregularized) cost。这 与通常的 stochastic gradient descent rule 是 exactly the same， 区别在于 $1-\frac{\eta \lambda}{n}$ weight decay factor。 最后，为了完整起见，我来 state biases 的 regularized learning rule。当然，这与 unregularized case 中的是 exactly the same (c.f. Equation [(21)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn21))，

$$
\begin{array}{rcl} b \rightarrow b - \frac{\eta}{m} \sum_x \frac{\partial C_x}{\partial b}, \end{array}\tag{94}
$$

 其中 sum 是 over mini-batch 中的 training examples $x$。

我们来看看 regularization 如何 changes 我们 neural network 的 performance。我们会 use 一个 network，它具有 $30$ 个 hidden neurons、mini-batch size 为 $10$、learning rate 为 $0.5$，以及 cross-entropy cost function。不过，这次我们会 use 一个值为 $\lambda = 0.1$ 的 regularization parameter。注意，在 code 中，我们 use variable name `lmbda`，因为 `lambda` 在 Python 中是一个 reserved word， 另有含义。我还再次 used `test_data`，而不是 `validation_data`。严格说来，我们应该 use `validation_data`，理由都是我们前面讨论过的。但 我决定 use `test_data`，因为这样会让 results 与我们先前的 unregularized results more directly comparable。你 可以很容易地 change code 来 use `validation_data`， 你会发现它 gives similar results。

 
\>>> import mnist\_loader 
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper() 
\>>> import network2 
\>>> net \= network2.Network(\[784, 30, 10\], cost\=network2.CrossEntropyCost)
\>>> net.large\_weight\_initializer()
\>>> net.SGD(training\_data\[:1000\], 400, 10, 0.5,
... evaluation\_data\=test\_data, lmbda \= 0.1,
... monitor\_evaluation\_cost\=True, monitor\_evaluation\_accuracy\=True,
... monitor\_training\_cost\=True, monitor\_training\_accuracy\=True)

training data 上的 cost 在整个过程中 decreases，这与 先前 unregularized case 中的情况很相似\* \*这张和接下来的 两张 graphs 都是用 program [overfitting.py](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/fig/overfitting.py) produced 的。：

![](../raw/media/0c3d3eb315e7fae733ac5ac88cf1f2ea2170d526a4334c3df588df1414d95504.png)

但这次，`test_data` 上的 accuracy 在整个 400 epochs 中持续 increase：

![](../raw/media/35d918859dcadbf68a94f0a5897a149d5b63c302bc59abc621a3f77491e5413e.png)

显然，regularization 的使用已经 suppressed overfitting。而且， accuracy 也 considerably higher，peak classification accuracy 为 $87.1$ percent，compared to 在 unregularized case 中 obtained 的 peak $82.27$ percent。事实上，我们几乎肯定可以 通过继续 train 超过 400 epochs 来获得 considerably better results。empirically 看来，regularization 正在 causing 我们的 network 去 generalize better，并 considerably reducing overfitting 的 effects。

如果我们 move out 这个仅仅 有 1,000 个 training images 的 artificial environment，并 return 到 full 50,000 image training set，会怎样呢？当然，我们已经看到，overfitting 问题在 full 50,000 images 上已经 much less。regularization 还能进一步帮上忙吗？让我们 keep hyper-parameters 与之前 same - $30$ epochs、learning rate $0.5$、mini-batch size 为 $10$。 不过，我们需要 modify regularization parameter。原因 是 training set 的 size $n$ 已经 changed，由 $n = 1,000$ 到 $n = 50,000$，这也 changes weight decay factor $1 - \frac{\eta \lambda}{n}$。如果我们继续 use $\lambda = 0.1$，那 就意味着 much less weight decay，因此也会有 much less 的 regularization effect。我们通过 changing 为 $\lambda = 5.0$ 来 compensate。

好的，让我们 train 我们的 network，先停下来 re-initialize weights:

 
\>>> net.large\_weight\_initializer()
\>>> net.SGD(training\_data, 30, 10, 0.5,
... evaluation\_data\=test\_data, lmbda \= 5.0,
... monitor\_evaluation\_accuracy\=True, monitor\_training\_accuracy\=True)

我们 obtain 以下 results:

![](../raw/media/35ec0234b5312ac9a676ac28fd61538aa805ac8a042391b96257f61c0a8d09dd.png)

这里有很多好消息。 首先，我们在 test data 上的 classification accuracy 已经 up，从 running 在 unregularized 状态下时的 $95.49$ percent， 到 $96.49$ percent。 这是一个 big improvement。 其次，我们可以看到， training 和 test data 上的 results 之间的 gap 比以前 narrower 得多，running 在 under 一个 percent 的水平。 这仍然是一个 significant gap，但显然，我们已经在 reducing overfitting 方面取得了实质性进展。

最后，让我们看看，当我们 use 100 hidden neurons 和一个值为 $\lambda = 5.0$ 的 regularization parameter 时，能得到怎样的 test classification accuracy。我不会在这里展开关于 overfitting 的 detailed analysis，这 纯粹是为了好玩，只是想看看，当我们 use 我们的新招数——cross-entropy cost function 和 L2 regularization 时，能得到多 high 的 accuracy。

 
\>>> net \= network2.Network(\[784, 100, 10\], cost\=network2.CrossEntropyCost)
\>>> net.large\_weight\_initializer()
\>>> net.SGD(training\_data, 30, 10, 0.5, lmbda\=5.0,
... evaluation\_data\=validation\_data,
... monitor\_evaluation\_accuracy\=True)

最后的 result 是在 validation data 上 $97.92$ percent 的 classification accuracy。 这比 30 hidden neuron 的情况有了一个 big jump。 事实上，只要再稍微 tuning 一点，在 $\eta = 0.1$ 和 $\lambda = 5.0$ 下 run 60 epochs，我们就能 break $98$ percent 的门槛，在 validation data 上 achieving $98.04$ percent classification accuracy。 对于结果只有 152 lines of code 的程序来说，这很不错！

我已经将 regularization 描述为一种用来 reduce overfitting 并 increase classification accuracies 的方法。 事实上，这并不是唯一的 好处。 Empirically，在对我们的 MNIST networks 进行 multiple runs 时， 如果采用不同的 (random) weight initializations，我发现 那些 unregularized runs 偶尔会 get "stuck"，似乎 会 caught in 这个 cost function 的 local minima。 结果是， 不同的 runs 有时会 provide 相当不同的 results。 相比之下， regularized runs 已经 provided much more easily replicable results。

为什么会这样？ Heuristically，如果 cost function 是 unregularized，那么在 all other things being equal 的情况下，weight vector 的 length 很可能 grow。 随着时间推移，这可能 lead to weight vector 确实变得 very large。 这可能 cause 这个 weight vector get stuck pointing in 大致相同的 direction，因为由 gradient descent 引起的 changes 只会 make tiny changes to 这个 direction，而此时 length 已经是 long。我认为，这个 phenomenon 使得我们的 learning algorithm 很难 properly explore 这个 weight space， 因而也更难 find 这个 cost function 的 good minima。

#### [为什么 regularization 会 help reduce overfitting？](http://neuralnetworksanddeeplearning.com/chap3.html#why_does_regularization_help_reduce_overfitting)

我们已经 empirically 看到，regularization helps reduce overfitting。 这令人鼓舞，但遗憾的是，regularization 为什么 helps 并不明显！ 人们通常用来解释这种情况的说法 大致如下：smaller weights 在某种 意义上是 lower complexity 的，因此 provide 对这些 data 的 simpler 且 more powerful 的 explanation，所以应该被 preferred。 不过，这个说法 相当简略，而且包含若干可能 令人怀疑或困惑的要素。 让我们拆解这个说法，并 examine 它，而且要 critically。 为此，让我们 suppose 我们有一个 simple data set， 并希望为它 build 一个 model:

![原书插图](../raw/initial-media/chap3-simple_model.png)

Implicitly，我们在这里研究的是某个 real-world phenomenon，其中 $x$ 和 $y$ representing real-world data。 我们的目标是 build 一个 model， 让我们能够 predict $y$ as a function of $x$。 我们可以尝试 using neural networks 来 build 这样一个 model，但我打算做一件 甚至更 simpler 的事：我会试着 model $y$ 为一个 polynomial in $x$。 我这样做， 而不是 using neural nets，是因为 using polynomials 会让 事情格外清楚。 一旦我们理解了 polynomial 的情况，就会 translate 到 neural networks。 现在，上方的 graph 中有 ten 个 points， 这 means 我们可以 find 一个 unique $9$th-order polynomial $y = a_0 x^9 + a_1 x^8 + \ldots + a_9$，它 fits 这些 data exactly。 下面就是那个 polynomial 的 graph\* \*我不会 show 这些 coefficients explicitly，尽管它们很容易通过 using 一个 诸如 Numpy 的 `polyfit` 这样的 routine 来 find。 如果你好奇，可以查看 这个 polynomial 的 exact form，它就在[这张 graph 的 source code](http://neuralnetworksanddeeplearning.com/js/polynomial_model.js)中。 它就是 function `p(x)`， 从 program 的第 14 行开始 defined；这个 program produces 这张 graph。:

![原书插图](../raw/initial-media/chap3-polynomial_fit.png)

这 provides 一个 exact fit。 不过，我们也可以 get 一个 good fit，办法是 using linear model $y = 2x$:

![原书插图](../raw/initial-media/chap3-linear_fit.png)

这些当中哪一个是 better model？ 哪一个 more likely 是 true？ 哪个 model 又 more likely 能 generalize well 到 同一个 underlying real-world phenomenon 的其他 examples？

这些问题很难。 事实上，如果没有多得多的 关于 underlying real-world phenomenon 的信息，我们就无法 determine with certainty 上述任何一个问题的答案。 不过，让我们 consider 两种 possibilities：(1) 这个 $9$th order polynomial 事实上 就是真正 describes 这个 real-world phenomenon 的 model，因此这个 model 将 generalize perfectly；(2) correct model 是 $y = 2x$，但还有一点 additional noise，比如来自 measurement error，这就是这个 model 不是 exact fit 的原因。

我们无法 _a priori_ 地说，这两种 possibilities 中哪一种是 correct。 （甚至也无法说，是否有某种第三种 possibility holds）。 Logically，任何一种都可能是 true。 而且，这并不是 trivial difference。 在给出的 data 上，这两个 models 之间确实只有 small difference。 但 suppose 我们想 predict $y$ 的 value，它 corresponding to $x$ 的某个 large value，而后者 much larger than 上方 graph 中 shown 的任何一个。 如果我们尝试这样做， 这两个 models 的 predictions 之间就会有 dramatic difference，因为 这个 $9$th order polynomial model 会逐渐 dominated by $x^9$ term，而 linear model 则 remains，嗯，linear。

一种观点认为，在 science 中，我们应该采用 simpler explanation，除非迫不得已。 当我们 find 一个似乎能 explain 许多 data points 的 simple model 时，我们就忍不住想喊 “尤里卡！” 毕竟，一个 simple explanation 仅仅因为 coincidence 而出现，似乎是 unlikely 的。 相反，我们推测，这个 model 必定在 expressing 关于这个 phenomenon 的某种 underlying truth。 在 当前的例子中，model $y = 2x+{\rm noise}$ 看起来比 $y = a_0 x^9 + a_1 x^8 + \ldots$ 要 simpler 得多。 如果这种 simplicity 是偶然出现的，那会令人惊讶，因此我们推测，$y = 2x+{\rm noise}$ expresses 某种 underlying truth。 按照这种观点， 这个 9th order model 实际上只是在 learning local noise 的 effects。因此，尽管这个 9th order model 对这些 特定的 data points works perfectly，它对其他 data points 将 fail to generalize，而 noisy linear model 则会有 greater predictive power。

让我们看看这种观点对 neural networks means 什么。 Suppose 我们的 network 大多具有 small weights，这在 regularized network 中往往会发生。 weights 的 smallness means， 如果我们零星地 change 几个 random inputs，network 的 behaviour 不会 change 太多。 这使得 regularized network 很难 learn 这些 data 中 local noise 的 effects。 可以这样理解：这是一种让单条 evidence 不会对 network 的 output 过于 matter 的方法。 相反，regularized network learns 如何 respond to 那些在整个 training set 中经常 seen 的 types 的 evidence。 相比之下，一个具有 large weights 的 network 可能会大幅 change 它的 behaviour，以此 in response to input 中的 small changes。 因此，一个 unregularized network 可以 use large weights 来 learn 一个 complex model，它 carries 大量关于 training data 中 noise 的 information。 简而言之，regularized networks 被 constrained，去 build relatively simple models，based on 那些在 training data 中经常 seen 的 patterns，而且对于 learning training data 中 noise 的 peculiarities 是 resistant 的。 我们希望， 这会 force 我们的 networks 对当前 phenomenon 进行 real learning， 并从它们 learn 的内容中 generalize better。

话虽如此，这种 preferring simpler explanation 的想法应该 让你感到不安。 人们有时将这种想法称为 "Occam's Razor"，并会热衷于 apply 它，仿佛它具有 某种 general scientific principle 的地位。 但当然，它并不是 general scientific principle。 并没有 _a priori_ 的 logical reason 来 prefer simple explanations over more complex explanations。 确实， 有时候 more complex explanation 结果才是 correct 的。

让我描述两个例子，其中 more complex explanations 已 被证明是 correct 的。在 1940s 年代，physicist Marcel Schein 宣布 discovery 了一种新的自然界 particle。他 工作的公司 General Electric 欣喜若狂，并广泛宣传了这个 discovery。但 physicist Hans Bethe 对此持怀疑态度。Bethe 拜访了 Schein，并查看了 showing Schein 的新 particle 的 tracks 的 plates。Schein 给 Bethe 看了一张又一张 plate，但在 每张 plate 上，Bethe 都 identified 一些问题，suggested 这些 data 应该被 discarded。最后，Schein 给 Bethe 看了一张看起来 不错的 plate。Bethe 说，这可能只是一次 statistical fluke。Schein 说： “是的，但即使按照 你自己的 formula，这只是 statistics 的 chance 也是 one in five。”Bethe 说：“但我们已经 看过 five plates 了。”最后，Schein 说：“但对于我的 plates， 每一张好的 plate、每一张好的 picture，你都 用不同的 theory 来 explain，而我只有一个 hypothesis， explains 所有这些 plates，即它们是 \[这个新 particle\]。”Bethe 回答：“你的 explanations 与我的 explanations 之间唯一的差别， 就是你的是 wrong，而我的全部都是 right。你的 single explanation 是 wrong，而我的所有 multiple explanations 都是 right。” 后来的研究 confirmed，Nature 赞同 Bethe，而 Schein 的 particle 也就不复存在了\* \*这个故事由 physicist Richard Feynman 在一次 [访谈](https://www.aip.org/history-programs/niels-bohr-library/oral-histories/5020-4) 中向 historian Charles Weiner 讲述。。

第二个例子发生在 1859 年，astronomer Urbain Le Verrier observed， planet Mercury 的 orbit 并不完全具有 Newton's theory of gravitation 所 says 它应有的 shape。这是一个 tiny、 tiny deviation from Newton's theory，当时提出的若干 explanations 归结起来都是说，Newton's theory 或多或少是 right 的，只是需要一个 tiny alteration。在 1916 年，Einstein showed，使用他的 general theory of relativity 可以很好地 explained 这个 deviation；这个 theory 与 Newtonian gravitation 是 radically different to 的，并且 based on much more complex mathematics。 尽管具有这些额外的 complexity，如今人们接受 Einstein 的 explanation 是 correct 的，而 Newtonian gravity，即使是其 modified forms，也是 wrong 的。这部分是因为我们现在知道， Einstein's theory explains 许多其他 phenomena，而 Newton's theory 难以应对这些 phenomena。此外，更令人印象深刻的是， Einstein's theory accurately predicts 若干 phenomena，而它们根本不会被 Newtonian gravity 所 predicted。但这些令人印象深刻的特质 在早期并不完全明显。如果当时仅仅 根据 simplicity 作判断，那么 Newton's theory 的某种 modified form 或许会更有吸引力。

从这些故事中可以得出三个道理。首先，要决定两个 explanations 中哪一个真正 是“simpler”，可能是一件相当微妙的事。 其次，即使我们能作出这样的判断，simplicity 也只是一个必须极其谨慎地使用的指引！第三，一个 model 的真正 test 并非 simplicity，而是它在新的 regimes of behaviour 中 predicting 新 phenomena 时表现得有多 well。

话虽如此，在牢记需要谨慎的同时，有一个 empirical fact：regularized neural networks 通常 generalize better than unregularized networks。因此，在本书的其余部分， 我们会经常使用 regularization。我加入 上面的故事，只是为了帮助说明，为何还没有人提出 完全令人信服的 theoretical explanation，来说明 regularization 为什么 有助于 networks generalize。事实上，researchers 仍在撰写 papers，在其中尝试不同的 regularization approaches，compare 它们以看看哪个 works better，并尝试理解不同的 approaches 为什么会 work better or worse。因此，你可以把 regularization 看作某种 kludge。虽然它常常有帮助，但对于究竟发生了什么，我们还没有 完全令人满意的 systematic understanding， 只有 incomplete heuristics 和 rules of thumb。

这里还有一组更深层的问题，它们直指 science 的核心。那就是我们如何 generalize 的问题。Regularization 也许 能给我们一根 computational 魔杖，帮助我们的 networks generalize better，但它并不能让我们对 generalization 如何 运作、什么才是最佳 approach 形成 principled understanding\* \*这些 问题可以追溯到 [problem of induction](http://en.wikipedia.org/wiki/Problem_of_induction)，苏格兰 philosopher David Hume 曾在 ["An Enquiry Concerning Human Understanding"](http://www.gutenberg.org/ebooks/9662)（1748）中对此作过著名的讨论。这个 problem of induction 在 David Wolpert 和 William Macready（1997）的 no-free lunch theorem （[链接](http://ieeexplore.ieee.org/xpl/articleDetails.jsp?tp=&arnumber=585893)） 中获得了一种现代 machine learning form。。

这尤其令人懊恼，因为在日常生活中，我们人类 generalize phenomenally well。只给孩子看几张大象的 images， 孩子就会很快 learn to recognize 其他大象。当然， 他们偶尔可能会犯错，也许会把犀牛 误认成大象，但总体而言，这个 process 运作得非常 accurately。因此，我们拥有一个 system——human brain——其中有数量庞大的 free parameters。而在只看过一张或几张 training images 后，这个 system 就 learns to generalize 到其他 images。我们的 brains 从某种意义上说，正在 regularizing amazingly well！我们是怎样做到的 呢？目前我们还不知道。我预计，在未来几年里，我们 会为 artificial neural networks 中的 regularization 开发出 more powerful techniques；这些 techniques 最终将使 neural nets 即使只有 small data sets，也能 generalize well。

事实上，我们的 networks 已经 generalize better than 人们可能 _a priori_ 预期的程度。一个具有 100 个 hidden neurons 的 network 有近 80,000 个 parameters。而我们的 training data 中只有 50,000 张 images。这 就像试图 fit 一个 80,000th degree polynomial to 50,000 个 data points。按理说，我们的 network 应该 overfit terribly。然而， 正如我们先前所见，这样的 network 实际上在 generalizing 方面做得相当不错。为什么会这样？人们还没有很好地理解这一点。有人 conjectured\* \*见 [Gradient-Based Learning Applied to Document Recognition](http://yann.lecun.com/exdb/publis/pdf/lecun-01a.pdf)，作者为 Yann LeCun、 Léon Bottou、Yoshua Bengio 和 Patrick Haffner （1998）。：“gradient descent learning 在 multilayer nets 中的 dynamics 具有一种 \`self-regularization' effect。”这 格外幸运，但我们 不理解其中的原因，也多少让人感到不安。与此同时，我们会采取 务实的 approach，尽可能使用 regularization。我们的 neural networks 会因此变得更好。

让我回到先前没有解释的一个细节，以此结束本节： L2 regularization _并不_ constrain 这些 biases。当然，很容易 modify 这个 regularization procedure，以 regularize 这些 biases。Empirically， 这样做通常不会使 results 有很大的 change，因此在某种程度上， 是否 regularize 这些 biases 仅仅是一种惯例。 不过，值得注意的是，具有 large bias 并不会使 neuron 像具有 large weights 那样，对其 inputs 变得 sensitive。因此，我们无需担心 large biases enabling 我们的 network 去 learn 我们的 training data 中的 noise。同时， allowing large biases 会让我们的 networks 在 behaviour 上具有更多 flexibility——特别是，large biases 让 neurons 更容易 saturate，这有时正是我们希望的。出于这些原因，我们在 regularizing 时通常不 include bias terms。

#### [其他用于 regularization 的 techniques](http://neuralnetworksanddeeplearning.com/chap3.html#other_techniques_for_regularization)

除了 L2 regularization，还有许多 regularization techniques。 事实上，已经开发出的 techniques 太多了，我不可能 全部概述。在本节中，我会简要介绍另外三种 用于 reducing overfitting 的 approaches：L1 regularization、dropout，以及 artificially increasing 这个 training set size。我们不会像先前那样 深入研究这些 techniques。 这里的目的是熟悉主要思路，并 了解现有 regularization techniques 的 多样性。

**L1 regularization:** 在这个 approach 中，我们通过 adding 这些 weights 的 absolute values 的 sum 来 modify 这个 unregularized cost function：

$$
\begin{array}{rcl} C = C_0 + \frac{\lambda}{n} \sum_w |w|. \end{array}\tag{95}
$$

Intuitively，这与 L2 regularization 是 similar to 的，会 penalizing large weights，并倾向于使 network prefer small weights。当然， 这个 L1 regularization term 并不是 same as 这个 L2 regularization term，因此我们不应指望得到那种 exactly same behaviour。让我们尝试理解，一个 使用 L1 regularization 来 trained 的 network，其 behaviour 如何 differs from 一个 使用 L2 regularization 来 trained 的 network。

为此，我们来看看 cost function 的 partial derivatives。Differentiating [(95)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn95) 后，我们 obtain： 

$$
\begin{array}{rcl} \frac{\partial C}{\partial w} = \frac{\partial C_0}{\partial w} + \frac{\lambda}{n} \, {\rm sgn}(w), \end{array}\tag{96}
$$

其中 ${\rm sgn}(w)$ 是 $w$ 的 sign，也就是说，若 $w$ 是 positive，则为 $+1$；若 $w$ 是 negative，则为 $-1$。使用这个 expression，我们可以 轻松地 modify backpropagation，以使用 L1 regularization 来 do stochastic gradient descent。一个 L1 regularized network 的 resulting update rule 为 

$$
\begin{array}{rcl} w \rightarrow w' = w-\frac{\eta \lambda}{n} \text{sgn}(w) - \eta \frac{\partial C_0}{\partial w}, \end{array}\tag{97}
$$

其中，和往常一样，如果愿意，我们可以 estimate $\partial C_0 / \partial w$，使用 一个 mini-batch average。Compare 它与下面这个 update rule： L2 regularization 的规则（参见 Equation [(93)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn93)）， 

$$
\begin{array}{rcl} w \rightarrow w' = w\left(1 - \frac{\eta \lambda}{n} \right) - \eta \frac{\partial C_0}{\partial w}. \end{array}\tag{98}
$$

 在这两个 expressions 中，regularization 的 effect 都是 shrink weights。这符合我们的 intuition：这两种 regularization 都 penalize large weights。不过，weights shrink 的方式 不同。在 L1 regularization 中，weights shrink by 一个 constant amount toward $0$。在 L2 regularization 中，weights shrink by 一个 amount，这个 amount 是 proportional to $w$。因此，当某个 weight 具有 large magnitude，即 $|w|$ 时，L1 regularization shrinks 这个 weight 的程度 much less than L2 regularization 所做的程度。相反，当 $|w|$ 是 small 时，L1 regularization shrinks 这个 weight 的程度 much more than L2 regularization 所做的程度。net result 是，L1 regularization 往往会 concentrate 这个 network 的 weight 于 relatively small number 的 high-importance connections，而其他 weights 则被 driven toward zero。

我在上面的讨论中略过了一个问题，那就是 partial derivative $\partial C / \partial w$ 在 $w = 0$ 时并不是 defined。原因是 function $|w|$ 在 $w = 0$ 处有一个 sharp "corner"，因此在那个 point 不是 differentiable。不过，这没关系。 我们只需 apply 常用的 (unregularized) rule， 在 $w = 0$ 时进行 stochastic gradient descent。这应该没有问题 - intuitively，regularization 的 effect 是 shrink weights，而 显然，它无法 shrink 一个已经是 $0$ 的 weight。说得 more precisely 一些，我们会使用 Equations [(96)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn96) 和 [(97)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn97)，并采用 $\text{sgn}(0) = 0$ 这个 convention。 这样就 gives 一个很好的 compact rule，用于进行 stochastic gradient descent， 同时采用 L1 regularization。

**Dropout:** Dropout 是一种截然不同的 technique，用于 regularization。与 L1 和 L2 regularization 不同，dropout 并不 rely on modifying 这个 cost function。相反，在 dropout 中，我们 modify network 本身。在深入探讨它为何 works、results 是什么之前，先让我描述 dropout 如何 works 的 basic mechanics。

假设我们正在尝试 train 一个 network：

![](../raw/media/7c197266209b831b9570e22e5896c6216f7a966aeb496b129761f00e4f79cbb5.png)

具体来说，假设我们有一个 training input $x$ 及其 corresponding desired output $y$。通常，我们会通过 forward-propagating $x$ 经过 network 来 train，然后 backpropagating，以 determine 对 gradient 的 contribution。使用 dropout 时，这个 process 会被 modified。 我们首先 randomly (并且 temporarily) deleting network 中 half 的 hidden neurons，同时 leaving input 和 output neurons untouched。这样做之后，我们会得到一个 network，大致如 下图所示。请注意，dropout neurons，也就是那些 已被 temporarily deleted 的 neurons，仍然 ghosted in：

![](../raw/media/655c6922a2d82b8af4d44245c68867b88d73d25a3ebbe03aab1d8b331b396ad2.png)

我们 forward-propagate 这个 input $x$，通过 modified network，然后 backpropagate 这个 result，同样通过 modified network。 对一个 mini-batch 的 examples 这样做之后，我们 update 相应的 weights 和 biases。然后我们 repeat 这个 process，首先 restoring dropout neurons，接着 choosing 一个新的 random subset，其成员是 要 delete 的 hidden neurons，然后 estimating 另一个 mini-batch 的 gradient，并 updating network 中的 weights 和 biases。

通过反复 repeating 这个 process，我们的 network 将 learn 一个 weights 和 biases 的 set。当然，这些 weights 和 biases 都已经 learnt 于 half 的 hidden neurons 被 dropped out 的 conditions 下。当我们实际 run full network 时，就意味着 会有 twice as many hidden neurons 处于 active。为 compensate for 这一点， 我们 halve 那些 weights，它们 outgoing from hidden neurons。

这个 dropout procedure 可能显得奇怪，而且 _ad hoc_。为什么 我们会预期它有助于 regularization？为解释这是怎么回事， 我想请你暂时不去想 dropout，转而 想象以 standard 方式 training neural networks（没有 dropout）。 具体来说，想象我们 train 好几个不同的 neural networks，它们全都 使用 same training data。当然，这些 networks 起初可能并不 identical，因此在 training 之后，它们有时可能 give 不同的 results。这种情况发生时，我们可以使用某种 averaging 或 voting scheme 来决定 accept 哪个 output。例如， 如果我们已经 trained five 个 networks，而其中 three 个正在 classifying 一个 digit 为 "3"，那么它很可能确实是 "3"。 另外 two 个 networks 很可能只是出错了。人们经常发现，这种 averaging scheme 是一种 powerful（尽管 expensive）的 reducing overfitting 方式。原因是，不同的 networks 可能以不同的方式 overfit，而 averaging 可能有助于 eliminate 那种 overfitting。

这与 dropout 有什么关系？Heuristically，当我们 dropout neurons 的不同 sets 时，就很像是在 training 不同的 neural networks。因此，dropout procedure 就像是在 averaging 一个 very large number 的不同 networks 的 effects。不同的 networks 会以不同方式 overfit，因此，我们希望 dropout 的 net effect 会是 reduce overfitting。

关于 dropout 的一个相关 heuristic explanation， 见于最早使用这种 technique 的 papers 之一\* \*[ImageNet Classification，使用 Deep Convolutional Neural Networks](https://papers.nips.cc/paper/4824-imagenet-classification-with-deep-convolutional-neural-networks.pdf), 作者为 Alex Krizhevsky、Ilya Sutskever 和 Geoffrey Hinton (2012).: "这种 technique reduces neurons 的 complex co-adaptations，因为一个 neuron 不能 rely on 某些其他 neurons 的 presence。因此，它 被迫 learn more robust features，它们在 in conjunction with 其他 neurons 的许多不同 random subsets 时是 useful 的。" 换句话说，如果认为我们的 network 是一个正在 making predictions 的 model，那么我们可以把 dropout 看作一种确保 model 是 robust to 任何 individual piece of evidence 的 loss 的方式。 在这方面，它与 L1 和 L2 regularization 有些相似，这两者往往 reduce weights，从而使 network more robust to losing network 中的任何 individual connection。

当然，dropout 的真正 measure 在于，它已经非常 成功地 improving neural networks 的 performance。最初的 那篇 paper\* \*[Improving neural networks，方法是 preventing feature detectors 的 co-adaptation](http://arxiv.org/pdf/1207.0580.pdf) 作者为 Geoffrey Hinton、Nitish Srivastava、Alex Krizhevsky、Ilya Sutskever 和 Ruslan Salakhutdinov (2012)。请注意，这篇 paper 讨论了许多我在这段 简介中略过的细微之处。 在介绍这种 technique 时，applied 它于许多 不同的 tasks。对我们而言，特别值得关注的是，他们 applied dropout 于 MNIST digit classification，使用一个 vanilla feedforward neural network，其设计与我们一直考虑的类似。 这篇 paper 指出，在那之前，任何人使用这种 architecture 得到的 best result 是在 test set 上达到 $98.4$ percent classification accuracy。他们 improved 它到 $98.7$ percent accuracy，使用 dropout 和一种 modified form 的 L2 regularization 的 combination。许多其他 tasks 也已得到同样出色的 results， 包括 image 和 speech recognition 中的 problems， 以及 natural language processing。Dropout 尤其 useful， 在 training large, deep networks 时，其中 overfitting 的 problem 往往是 acute 的。

**Artificially expanding 这些 training data:** 我们前面看到， 当我们只使用 1,000 张 training images 时，MNIST classification accuracy dropped down 到 mid-80s 的 percentages。这种情况并不令人意外， 因为 less training data 意味着我们的 network 会 exposed to 人们 write digits 的方式中 fewer variations。 我们来尝试 training 这个 30 hidden neuron network，使用各种 不同的 training data set sizes，看看 performance 如何 varies。我们 train 时使用 10 这个 mini-batch size、$\eta = 0.5$ 这个 learning rate、 $\lambda = 5.0$ 这个 regularization parameter，以及 cross-entropy cost function。我们会在使用 full training data set 时 train 30 个 epochs， 并在使用 smaller training sets 时 scale up epochs 的 number proportionally。为确保各 training sets 的 weight decay factor remains same，我们会使用一个 regularization parameter，值为 $\lambda = 5.0$，当使用 full training data set 时；并且 scale down $\lambda$ proportionally，当使用 smaller training sets 时\* \*这张和接下来的两张 graph 是使用 program [more\_data.py](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/fig/more_data.py) produced 的。。

![](../raw/media/a5831237f6cf17c37e0eb85ee043e6041029550a01057fd8b309f9eeeaf98421.png)

如你所见，classification accuracies 会 improve considerably，随着 我们使用 more training data。想必如果能获得 more data，这种 improvement 还会 进一步持续。当然，从上面的 graph 来看，我们似乎正在 getting near saturation。 不过，假设我们 redo 这个 graph，其中 training set size 是 plotted logarithmically 的：

![](../raw/media/ef62d8e9e324c26f6582d56ee41d1a6f4cff21edcac0c73b5a2343c921f4b09c.png)

看起来很清楚，graph 到末尾时仍然在 going up。这 表明，如果我们使用 vastly more training data - 比如 millions 乃至 billions 的 handwriting samples，而不是只有 50,000 - 那么我们很可能获得 considerably better performance，即便来自这个 very small network。

Obtaining more training data 是个好主意。可惜，这可能很 expensive，因此在实际中并非总能做到。不过， 还有另一个几乎同样有效的办法，那就是 artificially expand training data。例如，假设我们 take 一张内容为 five 的 MNIST training image，

![](../raw/media/97c05c2b2a2250a0417419a83bd7b9dec4f4266311148c49b1a26be84070afd9.png)

并 rotate 它，幅度为一个 small amount，比如 15 degrees：

![](../raw/media/8c0e54c8826c49cd0a32be0ce75bc9df709645437f14dc6191658dfcd5422640.png)

它仍然 recognizably 是那个 same digit。 然而，在 pixel level 上， 它与目前 MNIST training data 中的任何 image 都相当 different。 可以设想，adding 这张 image 到 training data 可能会帮助我们的 network learn 更多关于如何 classify digits 的知识。 此外，显然我们并不限于 adding 这单独一张 image。 我们可以 expand 我们的 training data，方法是 making _许多_ small rotations，针对 _所有_ MNIST training images，然后使用 expanded training data 来 improve 我们的 network 的 performance。

这个想法非常有用，而且已经得到广泛使用。 我们来看看 一篇 paper 中的一些 results， 这篇 paper\* \*[Best Practices，针对 Convolutional Neural Networks Applied 于 Visual Document Analysis](http://dx.doi.org/10.1109/ICDAR.2003.1227801)，作者是 Patrice Simard、Dave Steinkraus 和 John Platt（2003）。 applied 这个想法的几种 variations 于 MNIST。 他们考虑的一种 neural network architectures 与我们一直使用的相似，是一个 feedforward network， 具有 800 个 hidden neurons，并使用 cross-entropy cost function。 使用 standard MNIST training data 来 Running 这个 network，他们 在自己的 test set 上 achieved 98.4 percent 的 classification accuracy。 但随后他们 expanded 这些 training data，使用的不只是 rotations，如 我上面所述，还包括对 images 进行 translating 和 skewing。 通过 在 expanded data set 上 training，他们 increased 其 network 的 accuracy 到 98.9 percent。 他们还 experimented 他们 称为 "elastic distortions" 的方法，这是一种特殊类型的 image distortion， 目的是 emulate 在 hand muscles 中发现的 random oscillations。 通过 使用 elastic distortions 来 expand 这些 data，他们 achieved 了还要 higher 的 accuracy，达到 99.3 percent。 实际上，他们是在 broadening 其 network 的 experience，方法是 exposing 它于 real handwriting 中存在的那类 variations。

这个想法的 Variations 可以用来 improve 许多 learning tasks 的 performance，而不仅仅是 handwriting recognition。 一般的 principle 是 expand 这些 training data，方法是 applying 能够 reflect real-world variation 的 operations。 想到实现这一点的方法并不难。 例如，假设你正在 building 一个 neural network 来进行 speech recognition。 我们人类能够 recognize speech，即使 存在 background noise 之类的 distortions。 因此，你 可以通过 adding background noise 来 expand 你的 data。 我们也能 recognize speech，即使它被 sped up 或 slowed down。 所以，这也是一种 我们可以 expand 这些 training data 的方法。 这些 techniques 并不总是被使用 - 例如，与通过 adding noise 来 expanding 这些 training data 相比，先 applying 一个 noise reduction filter 来 clean up 这个 network 的 input， 很可能会是 more efficient 的。 不过，还是值得 记住 expanding 这些 training data 的想法，并寻找 运用它的机会。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_195778)

*   如上所述，expanding 这些 MNIST training data 的一种方法 是使用 training images 的 small rotations。 如果我们允许 training images 出现 arbitrarily large rotations，可能会发生什么问题 呢？

**关于 big data 以及 compare classification accuracies 意味着什么的一则 aside：** 我们再来看看我们的 neural network 的 accuracy 如何随 training set size 而 varies：

![](../raw/media/ef62d8e9e324c26f6582d56ee41d1a6f4cff21edcac0c73b5a2343c921f4b09c.png)

假设我们不使用 neural network，而是使用某种其他的 machine learning technique 来 classify digits。 例如，我们来 尝试使用之前在 [Chapter 1](http://neuralnetworksanddeeplearning.com/chap1.html#SVM) 中简要接触过的 support vector machines (SVM)。 与 Chapter 1 中的情况一样， 如果你不熟悉 SVMs，也不用担心，我们不需要 了解它们的细节。 我们会使用由 [scikit-learn library](http://scikit-learn.org/stable/) 提供的 SVM。 下面展示的是 SVM performance 如何 varies as a function of training set size。 我还 plotted 了 neural net results，以便进行 comparison\* \*这个 graph 是用 program [more\_data.py](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/fig/more_data.py) 来 produced 的 （前面的几个 graphs 也是如此）。：

![](../raw/media/9e252b00e937be88843aa8f625859d0f874d7dc83c835060f943f8c6bb1ee884.png)

关于这个 graph，你最先注意到的可能是，我们的 neural network 在每个 training set size 下都 outperforms 这个 SVM。 这很好，不过你不应过度解读，因为我 只是使用了 scikit-learn 的 SVM 的 out-of-the-box settings，而 我们已经为 improving 我们的 neural network 做了相当多的工作。 关于这个 graph，一个更 微妙但更有趣的事实是，如果我们 train 我们的 SVM，使用 50,000 张 images，那么它实际上具有 better performance （94.48 percent accuracy），超过我们的 neural network 在 trained 时 使用 5,000 张 images 的情况（93.24 percent accuracy）。 换句话说，more training data 有时可以 compensate for 所使用的 machine learning algorithm 之间的 differences。

还可能发生更有趣的事情。 假设我们正尝试 使用两个 machine learning algorithms 来 solve 一个 problem，它们是 algorithm A 和 algorithm B。 有时会出现这种情况：algorithm A 会 outperform algorithm B，使用的是一组 training data，而 algorithm B 会 outperform algorithm A，使用的是一组 different 的 training data。 我们 在上面没有看到这种情况 - 那会要求两个 graphs cross - 但它确实会发生\* \*引人注目的例子可以在 [Scaling 到非常 非常 large corpora，用于 natural language disambiguation](http://dx.doi.org/10.3115/1073012.1073017) 中找到，作者是 Michele Banko 和 Eric Brill（2001）。。 对于 "algorithm A 是否 better than algorithm B？" 这个问题，恰当的回答 其实是："你使用的是什么 training data set？"

无论是在做 development， 还是在阅读 research papers 时，以上这些都是需要牢记的提醒。 许多 papers 专注于寻找新的 tricks，以便在 standard benchmark data sets 上 wring out improved performance。 "我们炫酷的 technique 在 standard benchmark Y 上给我们带来了 X percent 的 improvement"，是 research claim 的一种 canonical form。 这样的 claims 往往确实很有趣，但必须理解为 它们只 applying 于所使用的那个特定 training data set 的情境。 想象另一种历史情形：最初 created 这个 benchmark data set 的人获得了更多研究经费。 他们 可能会用额外的钱来 collect more training data。 完全 有可能，这个炫酷的 technique 所带来的 "improvement" 会在一个 larger data set 上 disappear。 换句话说，这个 所谓的 improvement 可能只是历史的偶然。 需要记住的 要点，尤其是在 practical applications 中，是 我们既想要 better algorithms，_也_想要 better training data。 寻找 better algorithms 很好，但要确保你 没有专注于 better algorithms，而忽略了那些通过 getting more 或 better training data 就能轻易获得的收益。

#### [Problem](http://neuralnetworksanddeeplearning.com/chap3.html#problem_455958)

*   **（Research problem）** 我们的 machine learning algorithms 在 very large data sets 的 limit 下如何 perform？ 对于任意 given algorithm，很自然会尝试 define 一个关于 asymptotic performance 的 notion，考虑的是真正 big data 的 limit。 一种 quick-and-dirty 的 approach 是简单地尝试 fitting curves 到 graphs， 就像上面展示的那些，然后 extrapolate 这些 fitted curves， 一直 out to infinity。 对这种 approach 的一个 objection 是，different 的 curve fitting approaches 会给出 different 的 asymptotic performance notions。 你能否找到一个 principled justification，支持 fitting 到 某个特定的 class of curves？ 如果可以，请 compare 几种 different 的 machine learning algorithms 的 asymptotic performance。

**Summing up：** 我们现在已经完成了对 overfitting 和 regularization 的深入探讨。 当然，我们还会再次回到这个问题。 正如我已经 多次提到的，overfitting 是 neural networks 中的一个主要问题，尤其是随着 computers 变得 more powerful，而且我们有 能力 train larger networks。 因此，迫切需要 develop powerful regularization techniques 来 reduce overfitting， 而这也是当前工作中极为活跃的一个领域。

### [Weight initialization](http://neuralnetworksanddeeplearning.com/chap3.html#weight_initialization)

当我们 create 我们的 neural networks 时，必须为 initial weights 和 biases 作出选择。 到目前为止，我们一直在 choosing 它们时 遵循一种 prescription，我之前只简要讨论过它， 就在[前面的 Chapter 1](http://neuralnetworksanddeeplearning.com/chap1.html#weight_initialization) 中。 这里再 提醒你一下，那个 prescription 是 choose 这两者，即 weights 和 biases，使用 independent Gaussian random variables，normalized 到具有 mean $0$ 和 standard deviation $1$。 虽然这种 approach 效果 不错，但它相当 _ad hoc_，值得重新审视，看看 我们能否找到一种 better 的方式来 setting 我们的 initial weights 和 biases， 并且或许能帮助我们的 neural networks learn faster。

事实证明，比起 initializing 时使用 normalized Gaussians，我们可以做得好得多。 要理解原因，假设我们正在使用一个 network，它有 large number 的 input neurons - 比如 $1,000$ 个。 而且 假设我们已经使用 normalized Gaussians 来 initialize 那些 connecting 到 first hidden layer 的 weights。 现在我会 专门关注那些 connecting 这些 input neurons 到 hidden layer 中的 first neuron 的 weights，并 ignore 这个 network 的其余部分：

![](../raw/media/c26d6ff960fa0e7fcf131657f143f1598d0cb7e21ea418948241d830187c4aaf.png)

为简单起见，我们 suppose 自己正尝试 train，使用一个 training input $x$，其中一半 input neurons 是 on，即 set to $1$，另一半 input neurons 是 off，即 set to $0$。接下来的 argument 能 applies more generally，不过你可以从这个 special case 领会大意。我们来 consider 输入到 hidden neuron 的 inputs 的 weighted sum $z = \sum_j w_j x_j+b$。这个 sum 中的 $500$ 个 terms vanish，因为对应的 input $x_j$ 是 zero。因此，$z$ 是一个 sum over total 为 $501$ 的 normalized Gaussian random variables， accounting for $500$ 个 weight terms 和 $1$ 个额外的 bias term。 因此，$z$ 本身 distributed as 一个 Gaussian，其 mean 为 zero， standard deviation 为 $\sqrt{501} \approx 22.4$。也就是说，$z$ 有一个非常 broad Gaussian distribution，完全不 sharply peaked：

![原书插图](../raw/initial-media/chap3-wide_gaussian.png)

具体来说，从这个 graph 可以看出，$|z|$ 很可能会 相当 large，即要么 $z \gg 1$，要么 $z \ll -1$。如果 是这种情况，那么 hidden neuron 的 output $\sigma(z)$ 会 very close to $1$ 或 $0$ 中的一个。这意味着我们的 hidden neuron 将已经 saturated。而一旦发生这种情况，正如我们所知，在 weights 中 making small changes，只会在 我们的 hidden neuron 的 activation 中 make absolutely miniscule changes。hidden neuron 的 activation 中这种 miniscule change 又会 barely affect network 中其余的 neurons，而我们会看到 cost function 中一个 correspondingly miniscule change。因此，当我们使用 gradient descent algorithm 时，这些 weights 只会 learn very slowly\* \*我们在 Chapter 2 中更详细地讨论过这一点， 当时我们使用了 [equations of backpropagation](http://neuralnetworksanddeeplearning.com/chap2.html#the_four_fundamental_equations_behind_backpropagation) 来 show：input to saturated neurons 的 weights 会 learned slowly。。这与我们在本章前面讨论过的问题 similar， 在那里，output neurons 在 wrong value 上 saturated，导致 learning 会 slow down。我们之前通过巧妙地 choice cost function 解决了 那个问题。遗憾的是， 虽然这对 saturated output neurons 有帮助，但对于 涉及 saturated hidden neurons 的问题却完全没有作用。

我一直在谈论 input to 第一 hidden layer 的 weights。 当然，similar arguments 也适用于后面的 hidden layers：如果 后面的 hidden layers 中的 weights 是使用 normalized Gaussians 来 initialized，那么 activations 通常会 very close to $0$ 或 $1$， 而 learning 会 proceed very slowly。

有没有什么办法能为 weights 和 biases choose 更好的 initializations， 使我们不会出现这种 saturation，从而 avoid learning slowdown？Suppose 我们有一个带 $n_{\rm in}$ 个 input weights 的 neuron。那么，我们将 initialize 这些 weights 为 Gaussian random variables，其 mean 为 $0$，standard deviation 为 $1/\sqrt{n_{\rm in}}$。 也就是说，我们会 squash 这些 Gaussians down，让 我们的 neuron 更不容易 saturate。我们会继续 choose bias，使其为一个 Gaussian，其 mean 为 $0$，standard deviation 为 $1$，原因我 稍后会再谈。有了这些选择，weighted sum $z = \sum_j w_j x_j + b$ 将再次是一个 Gaussian random variable，其 mean 为 $0$，但它会比之前 much more sharply peaked。 Suppose 和前面一样，inputs 中的 $500$ 个是 zero， $500$ 个是 $1$。那么，很容易 show（见下面的 exercise）， $z$ 有一个 Gaussian distribution，其 mean 为 $0$，standard deviation 为 $\sqrt{3/2} = 1.22\ldots$。这比之前 much more sharply peaked， 以至于下面的 graph 都没有充分体现 这一情况，因为与前面的 graph 相比，我不得不 rescale vertical axis：

![原书插图](../raw/initial-media/chap3-narrow_gaussian.png)

这样的 neuron 发生 saturate 的可能性小得多，相应地， 遇到 learning slowdown 问题的可能性也小得多。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_319349)

*   Verify 上一段中 $z = \sum_j w_j x_j + b$ 的 standard deviation 是 $\sqrt{3/2}$。了解以下事实可能会有所帮助： (a) independent random variables 的 sum 的 variance 是各个 random variables 的 variances 的 sum； 以及 (b) variance 是 standard deviation 的 square。

我在上面说过，我们会继续像之前一样 initialize biases， 使其为 Gaussian random variables，其 mean 为 $0$，standard deviation 为 $1$。这样没问题，因为这不会让 我们的 neurons 发生 saturate 的可能性增加太多。事实上，只要我们 avoid 涉及 saturation 的问题，如何 initialize biases 并不太 要紧。有些人甚至会 initialize 所有 那些 biases 为 $0$，并依靠 gradient descent 来 learn 合适的 biases。不过，既然这不太可能带来多大差别，我们会 继续采用之前相同的 initialization procedure。

我们来使用 MNIST digit classification task，compare 新旧两种 weight initialization approaches 的 results。和 之前一样，我们会使用 $30$ 个 hidden neurons、为 $10$ 的 mini-batch size、 regularization parameter $\lambda = 5.0$，以及 cross-entropy cost function。我们会 decrease learning rate slightly，从 $\eta = 0.5$ 到 $0.1$，因为这样能让 results 在 graphs 中更容易 看清。我们可以使用旧的 weight initialization method 来 train：

\>>> import mnist\_loader
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()
\>>> import network2
\>>> net \= network2.Network(\[784, 30, 10\], cost\=network2.CrossEntropyCost)
\>>> net.large\_weight\_initializer()
\>>> net.SGD(training\_data, 30, 10, 0.1, lmbda \= 5.0,
... evaluation\_data\=validation\_data, 
... monitor\_evaluation\_accuracy\=True)

我们也可以使用新的 weight initialization approach 来 train。 这实际上甚至更容易，因为 `network2` 的 default initializing weights 的方式就是使用这个新 approach。这意味着我们 可以 omit 上面的 `net.large_weight_initializer()` call：

\>>> net \= network2.Network(\[784, 30, 10\], cost\=network2.CrossEntropyCost)
\>>> net.SGD(training\_data, 30, 10, 0.1, lmbda \= 5.0,
... evaluation\_data\=validation\_data, 
... monitor\_evaluation\_accuracy\=True)

对 results 进行 Plotting\* \*用来 generate 这个 graph 和 下一个 graph 的 program 是 [weight\_initialization.py](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/fig/weight_initialization.py)。， 我们 obtain：

![](../raw/media/d1e3682fcf52692cdbb725f74b84c3726e648e2a409e3cd5a1d132542ab7ce63.png)

在这两种情况下，我们最终都得到 classification accuracy 为 over 96 percent。两种情况下的 final classification accuracy 是 almost exactly same 的。不过，新的 initialization technique 能让我们 much, much faster 地达到这一点。在 training 的第一 epoch 结束时， 旧的 weight initialization approach 的 classification accuracy 还 under 87 percent，而新的 approach 已经 almost 93 percent。看起来，新的 weight initialization approach 让我们从一个好得多的 regime 开始，这 让我们能更快地获得好的 results。如果我们 plot 使用 $100$ 个 hidden neurons 时的 results，也会 看到同样的现象：

![](../raw/media/54a389a71915617a12191bce0862908dc9490393147e248a62b53a369fc32783.png)

在这种情况下，两条 curves 并没有完全 meet。不过，我的 experiments 表明，只需再进行几个 training 的 epochs（未 shown），这些 accuracies 就会 become almost exactly same。因此，根据 这些 experiments，improved weight initialization 看起来只会 speeds up learning，并不会 change 我们的 networks 的 final performance。不过，在 Chapter 4，我们会看到一些 neural networks 的 examples， 其中，使用 $1/\sqrt{n_{\rm in}}$ weight initialization 时，long-run behaviour 会 significantly better。因此，得到 improved 的不仅是 learning 的 speed，有时还有 final performance。

这个 $1/\sqrt{n_{\rm in}}$ weight initialization approach 有助于 improve 我们的 neural nets 的 learn 方式。其他 weight initialization techniques 也已被提出，其中许多都基于这个基本 想法。我不会在这里回顾其他 approaches，因为对我们的目的来说，$1/\sqrt{n_{\rm in}}$ 已经足够好用。如果你有兴趣 进一步了解，我建议阅读 Yoshua Bengio 的一篇 2012 paper 中第 14 页和 第 15 页的 discussion\* \*[Practical Recommendations for Gradient-Based Training of Deep Architectures](http://arxiv.org/pdf/1206.5533v2.pdf)，作者为 Yoshua Bengio（2012）。，以及其中的 references。

#### [Problem](http://neuralnetworksanddeeplearning.com/chap3.html#problem_735589)

*   **Connecting regularization 与 weight initialization 的 improved method** L2 regularization 有时会 automatically 给我们 与新的 weight initialization approach similar 的东西。 Suppose 我们正在使用旧的 weight initialization approach。 Sketch 一个 heuristic argument，说明：(1) supposing $\lambda$ 不太 small，training 最初的 epochs 将由 weight decay dominated almost entirely；(2) 只要 $\eta \lambda \ll n$，这些 weights 就会 decay by $\exp(-\eta \lambda / m)$ 这一 factor per epoch；以及 (3) supposing $\lambda$ 不太 large，weight decay 会在 weights down to 一个 size around $1/\sqrt{n}$ 时 tail off，其中 $n$ 是 network 中 weights 的 total number。Argue 这些 conditions 在本 section 的 graphed examples 中全部都 satisfied。

### [再谈 Handwriting recognition: code](http://neuralnetworksanddeeplearning.com/chap3.html#handwriting_recognition_revisited_the_code)

我们来 implement 本章讨论过的想法。我们会 develop 一个新的 program， [`network2.py`](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/network2.py)， 它是 program [`network.py`](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/network.py) 的 improved version，后者是我们在 [Chapter 1](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits) 中 developed 的。如果你已经有一阵子没看过 `network.py`，那么 花几分钟快速回顾一下 前面的讨论可能会有所帮助。它只有 74 lines of code，而且很容易 理解。

和 `network.py` 的情况一样，`network2.py` 的主角 是 `Network` class，我们用它来 represent 我们的 neural networks。我们 initialize 一个 `Network` 的 instance，使用一个 list，其中有 network 中各 layers 对应的 `sizes`，以及一个 对所用 `cost` 的 choice，defaulting to 这个 cross-entropy：

class Network(object):

    def \_\_init\_\_(self, sizes, cost\=CrossEntropyCost):
        self.num\_layers \= len(sizes)
        self.sizes \= sizes
        self.default\_weight\_initializer()
        self.cost\=cost

`__init__` method 的前两 lines 与 `network.py` 中相同，而且很容易看懂。不过， 接下来的两 lines 是新增的，我们需要详细理解它们 具体在做什么。

我们先来看看 `default_weight_initializer` method。它使用我们用于 weight initialization 的 [新的、 improved approach](http://neuralnetworksanddeeplearning.com/chap3.html#weight_initialization)。 正如我们已经看到的，在那个 approach 中，weights input to 一个 neuron 会 initialized as Gaussian random variables，其 mean 为 0，standard deviation 为 $1$ divided by square root of number of connections input to 该 neuron。 此外，在 这个 method 中，我们还会 initialize biases，using Gaussian random variables，其 mean 为 $0$，standard deviation 为 $1$。 code 如下：

    def default\_weight\_initializer(self):
        self.biases \= \[np.random.randn(y, 1) for y in self.sizes\[1:\]\]
        self.weights \= \[np.random.randn(y, x)/np.sqrt(x) 
                        for x, y in zip(self.sizes\[:\-1\], self.sizes\[1:\])\]

要理解这些 code，回想一下 `np` 是一个 用于 doing linear algebra 的 Numpy library，可能会有帮助。 我们会在 program 的开头 `import` Numpy。 另外，请注意，我们不会 initialize first layer of neurons 的任何 biases。 我们避免这样做， 因为 first layer 是一个 input layer，因此任何 biases 都不会 被 used。 我们在 `network.py` 中做的完全一样。

Complementing `default_weight_initializer`，我们还会 include 一个 `large_weight_initializer` method。 这个 method initializes weights 和 biases，using Chapter 1 中原来的 approach，其中 weights 和 biases 都 initialized as Gaussian random variables，其 mean 为 $0$，standard deviation 为 $1$。 这些 code 当然只和 `default_weight_initializer` 有一点点不同：

    def large\_weight\_initializer(self):
        self.biases \= \[np.random.randn(y, 1) for y in self.sizes\[1:\]\]
        self.weights \= \[np.random.randn(y, x) 
                        for x, y in zip(self.sizes\[:\-1\], self.sizes\[1:\])\]

我 included 这个 `large_weight_initializer` method，主要是为了 方便 compare 本章中的 results 和 Chapter 1 中的那些。 我想不出多少实际情况， 会让我推荐 using 它！

`Network` 的 `__init__` method 中第二个新变化是， 我们现在会 initialize 一个 `cost` attribute。 要理解它 如何工作，我们来看看用于 represent cross-entropy cost 的 class\* \*如果你不熟悉 Python 的 static methods，可以忽略 `@staticmethod` decorators， 只需将 `fn` 和 `delta` 视为 ordinary methods。 如果 你想了解细节，`@staticmethod` 所做的只是告诉 Python interpreter，后面的 method 并不以任何方式 depend on 这个 object。 因此，`self` 不会 passed as 一个 parameter 给 `fn` 和 `delta` methods。：

class CrossEntropyCost(object):

    @staticmethod
    def fn(a, y):
        return np.sum(np.nan\_to\_num(\-y\*np.log(a)\-(1\-y)\*np.log(1\-a)))

    @staticmethod
    def delta(z, a, y):
        return (a\-y)

我们来逐步看看。 首先要注意的是，即使 这个 cross-entropy，mathematically speaking，是一个 function，我们却 implemented 它为一个 Python class，而不是一个 Python function。 为什么我 会这样选择？ 原因是，cost 在我们的 network 中有两种不同的 作用。 显然的作用是，它是一个 measure，表示一个 output activation `a` matches desired output `y` 有多 well。 这个作用 captured by `CrossEntropyCost.fn` method。 （顺便注意，`np.nan_to_num` call 在 `CrossEntropyCost.fn` 内 ensures Numpy deals correctly with log of numbers very close to zero。） 但 cost function 还有第二种方式 enters 我们的 network。 回想一下 [Chapter 2](http://neuralnetworksanddeeplearning.com/chap2.html#the_four_fundamental_equations_behind_backpropagation)，当 running backpropagation algorithm 时，我们需要 compute 这个 network 的 output error $\delta^L$。 output error 的 form depends on cost function 的 choice：different cost function， 就有 output error 的 different form。 对于 cross-entropy，output error 正如我们在 Equation [(66)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn66) 中所看到的，是

$$
\begin{array}{rcl} \delta^L = a^L-y. \end{array}\tag{99}
$$

 因此，我们 define 第二个 method， `CrossEntropyCost.delta`，目的是告诉我们的 network 如何 compute output error。 然后我们 bundle 这 two methods up into 一个 single class，containing 我们的 networks 需要知道的关于 这个 cost function 的一切。

类似地，`network2.py` 也 contains 一个 class，用来 represent quadratic cost function。 它被 included，以便 与 Chapter 1 的 results 进行 comparison，因为接下来我们将 主要 use cross entropy。 code 就在下面。 `QuadraticCost.fn` method 是一个 straightforward computation，针对 associated to actual output `a` 和 desired output `y` 的 quadratic cost。 这个 value returned by `QuadraticCost.delta` 是 based on quadratic cost 的 output error 的 expression [(30)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtn30)， 我们之前已在 Chapter 2 中 derived 它。

class QuadraticCost(object):

    @staticmethod
    def fn(a, y):
        return 0.5\*np.linalg.norm(a\-y)\*\*2

    @staticmethod
    def delta(z, a, y):
        return (a\-y) \* sigmoid\_prime(z)

现在，我们已经理解了 `network2.py` 和 `network.py` 之间的主要差别。 这些都很简单。 还有 一些较小的 changes，我会在下面讨论，包括 L2 regularization 的 implementation。 在此之前，我们先来 看看 `network2.py` 的完整 code。 你不需要 详细阅读所有 code，但理解总体 structure，尤其是阅读 documentation strings，是值得的，这样你就能 理解 program 的每个部分在做什么。 当然，你 也可以按自己的意愿深入研究！ 如果你感到困惑，可以 继续阅读下面的文字，之后再回来看 code。 总之，code 如下：

"""network2.py
\~~~~~~~~~~~~~~

An improved version of network.py, implementing the stochastic
gradient descent learning algorithm for a feedforward neural network.
Improvements include the addition of the cross-entropy cost function,
regularization, and better initialization of network weights.  Note
that I have focused on making the code simple, easily readable, and
easily modifiable.  It is not optimized, and omits many desirable
features.

"""

\#### Libraries
\# Standard library
import json
import random
import sys

\# Third-party libraries
import numpy as np

\#### Define the quadratic and cross-entropy cost functions

class QuadraticCost(object):

    @staticmethod
    def fn(a, y):
        """Return the cost associated with an output \`\`a\`\` and desired output
        \`\`y\`\`.

        """
        return 0.5\*np.linalg.norm(a\-y)\*\*2

    @staticmethod
    def delta(z, a, y):
        """Return the error delta from the output layer."""
        return (a\-y) \* sigmoid\_prime(z)

class CrossEntropyCost(object):

    @staticmethod
    def fn(a, y):
        """Return the cost associated with an output \`\`a\`\` and desired output
        \`\`y\`\`.  Note that np.nan\_to\_num is used to ensure numerical
        stability.  In particular, if both \`\`a\`\` and \`\`y\`\` have a 1.0
        in the same slot, then the expression (1-y)\*np.log(1-a)
        returns nan.  The np.nan\_to\_num ensures that that is converted
        to the correct value (0.0).

        """
        return np.sum(np.nan\_to\_num(\-y\*np.log(a)\-(1\-y)\*np.log(1\-a)))

    @staticmethod
    def delta(z, a, y):
        """Return the error delta from the output layer.  Note that the
        parameter \`\`z\`\` is not used by the method.  It is included in
        the method's parameters in order to make the interface
        consistent with the delta method for other cost classes.

        """
        return (a\-y)

\#### Main Network class
class Network(object):

    def \_\_init\_\_(self, sizes, cost\=CrossEntropyCost):
        """The list \`\`sizes\`\` contains the number of neurons in the respective
        layers of the network.  For example, if the list was \[2, 3, 1\]
        then it would be a three-layer network, with the first layer
        containing 2 neurons, the second layer 3 neurons, and the
        third layer 1 neuron.  The biases and weights for the network
        are initialized randomly, using
        \`\`self.default\_weight\_initializer\`\` (see docstring for that
        method).

        """
        self.num\_layers \= len(sizes)
        self.sizes \= sizes
        self.default\_weight\_initializer()
        self.cost\=cost

    def default\_weight\_initializer(self):
        """Initialize each weight using a Gaussian distribution with mean 0
        and standard deviation 1 over the square root of the number of
        weights connecting to the same neuron.  Initialize the biases
        using a Gaussian distribution with mean 0 and standard
        deviation 1.

        Note that the first layer is assumed to be an input layer, and
        by convention we won't set any biases for those neurons, since
        biases are only ever used in computing the outputs from later
        layers.

        """
        self.biases \= \[np.random.randn(y, 1) for y in self.sizes\[1:\]\]
        self.weights \= \[np.random.randn(y, x)/np.sqrt(x)
                        for x, y in zip(self.sizes\[:\-1\], self.sizes\[1:\])\]

    def large\_weight\_initializer(self):
        """Initialize the weights using a Gaussian distribution with mean 0
        and standard deviation 1.  Initialize the biases using a
        Gaussian distribution with mean 0 and standard deviation 1.

        Note that the first layer is assumed to be an input layer, and
        by convention we won't set any biases for those neurons, since
        biases are only ever used in computing the outputs from later
        layers.

        This weight and bias initializer uses the same approach as in
        Chapter 1, and is included for purposes of comparison.  It
        will usually be better to use the default weight initializer
        instead.

        """
        self.biases \= \[np.random.randn(y, 1) for y in self.sizes\[1:\]\]
        self.weights \= \[np.random.randn(y, x)
                        for x, y in zip(self.sizes\[:\-1\], self.sizes\[1:\])\]

    def feedforward(self, a):
        """Return the output of the network if \`\`a\`\` is input."""
        for b, w in zip(self.biases, self.weights):
            a \= sigmoid(np.dot(w, a)+b)
        return a

    def SGD(self, training\_data, epochs, mini\_batch\_size, eta,
            lmbda \= 0.0,
            evaluation\_data\=None,
            monitor\_evaluation\_cost\=False,
            monitor\_evaluation\_accuracy\=False,
            monitor\_training\_cost\=False,
            monitor\_training\_accuracy\=False):
        """Train the neural network using mini-batch stochastic gradient
        descent.  The \`\`training\_data\`\` is a list of tuples \`\`(x, y)\`\`
        representing the training inputs and the desired outputs.  The
        other non-optional parameters are self-explanatory, as is the
        regularization parameter \`\`lmbda\`\`.  The method also accepts
        \`\`evaluation\_data\`\`, usually either the validation or test
        data.  We can monitor the cost and accuracy on either the
        evaluation data or the training data, by setting the
        appropriate flags.  The method returns a tuple containing four
        lists: the (per-epoch) costs on the evaluation data, the
        accuracies on the evaluation data, the costs on the training
        data, and the accuracies on the training data.  All values are
        evaluated at the end of each training epoch.  So, for example,
        if we train for 30 epochs, then the first element of the tuple
        will be a 30-element list containing the cost on the
        evaluation data at the end of each epoch. Note that the lists
        are empty if the corresponding flag is not set.

        """
        if evaluation\_data: n\_data \= len(evaluation\_data)
        n \= len(training\_data)
        evaluation\_cost, evaluation\_accuracy \= \[\], \[\]
        training\_cost, training\_accuracy \= \[\], \[\]
        for j in xrange(epochs):
            random.shuffle(training\_data)
            mini\_batches \= \[
                training\_data\[k:k+mini\_batch\_size\]
                for k in xrange(0, n, mini\_batch\_size)\]
            for mini\_batch in mini\_batches:
                self.update\_mini\_batch(
                    mini\_batch, eta, lmbda, len(training\_data))
            print "Epoch %s training complete" % j
            if monitor\_training\_cost:
                cost \= self.total\_cost(training\_data, lmbda)
                training\_cost.append(cost)
                print "Cost on training data: {}".format(cost)
            if monitor\_training\_accuracy:
                accuracy \= self.accuracy(training\_data, convert\=True)
                training\_accuracy.append(accuracy)
                print "Accuracy on training data: {} / {}".format(
                    accuracy, n)
            if monitor\_evaluation\_cost:
                cost \= self.total\_cost(evaluation\_data, lmbda, convert\=True)
                evaluation\_cost.append(cost)
                print "Cost on evaluation data: {}".format(cost)
            if monitor\_evaluation\_accuracy:
                accuracy \= self.accuracy(evaluation\_data)
                evaluation\_accuracy.append(accuracy)
                print "Accuracy on evaluation data: {} / {}".format(
                    self.accuracy(evaluation\_data), n\_data)
            print
        return evaluation\_cost, evaluation\_accuracy, \\
            training\_cost, training\_accuracy

    def update\_mini\_batch(self, mini\_batch, eta, lmbda, n):
        """Update the network's weights and biases by applying gradient
        descent using backpropagation to a single mini batch.  The
        \`\`mini\_batch\`\` is a list of tuples \`\`(x, y)\`\`, \`\`eta\`\` is the
        learning rate, \`\`lmbda\`\` is the regularization parameter, and
        \`\`n\`\` is the total size of the training data set.

        """
        nabla\_b \= \[np.zeros(b.shape) for b in self.biases\]
        nabla\_w \= \[np.zeros(w.shape) for w in self.weights\]
        for x, y in mini\_batch:
            delta\_nabla\_b, delta\_nabla\_w \= self.backprop(x, y)
            nabla\_b \= \[nb+dnb for nb, dnb in zip(nabla\_b, delta\_nabla\_b)\]
            nabla\_w \= \[nw+dnw for nw, dnw in zip(nabla\_w, delta\_nabla\_w)\]
        self.weights \= \[(1\-eta\*(lmbda/n))\*w\-(eta/len(mini\_batch))\*nw
                        for w, nw in zip(self.weights, nabla\_w)\]
        self.biases \= \[b\-(eta/len(mini\_batch))\*nb
                       for b, nb in zip(self.biases, nabla\_b)\]

    def backprop(self, x, y):
        """Return a tuple \`\`(nabla\_b, nabla\_w)\`\` representing the
        gradient for the cost function C\_x.  \`\`nabla\_b\`\` and
        \`\`nabla\_w\`\` are layer-by-layer lists of numpy arrays, similar
        to \`\`self.biases\`\` and \`\`self.weights\`\`."""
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
        delta \= (self.cost).delta(zs\[\-1\], activations\[\-1\], y)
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

    def accuracy(self, data, convert\=False):
        """Return the number of inputs in \`\`data\`\` for which the neural
        network outputs the correct result. The neural network's
        output is assumed to be the index of whichever neuron in the
        final layer has the highest activation.

        The flag \`\`convert\`\` should be set to False if the data set is
        validation or test data (the usual case), and to True if the
        data set is the training data. The need for this flag arises
        due to differences in the way the results \`\`y\`\` are
        represented in the different data sets.  In particular, it
        flags whether we need to convert between the different
        representations.  It may seem strange to use different
        representations for the different data sets.  Why not use the
        same representation for all three data sets?  It's done for
        efficiency reasons -- the program usually evaluates the cost
        on the training data and the accuracy on other data sets.
        These are different types of computations, and using different
        representations speeds things up.  More details on the
        representations can be found in
        mnist\_loader.load\_data\_wrapper.

        """
        if convert:
            results \= \[(np.argmax(self.feedforward(x)), np.argmax(y))
                       for (x, y) in data\]
        else:
            results \= \[(np.argmax(self.feedforward(x)), y)
                        for (x, y) in data\]
        return sum(int(x \== y) for (x, y) in results)

    def total\_cost(self, data, lmbda, convert\=False):
        """Return the total cost for the data set \`\`data\`\`.  The flag
        \`\`convert\`\` should be set to False if the data set is the
        training data (the usual case), and to True if the data set is
        the validation or test data.  See comments on the similar (but
        reversed) convention for the \`\`accuracy\`\` method, above.
        """
        cost \= 0.0
        for x, y in data:
            a \= self.feedforward(x)
            if convert: y \= vectorized\_result(y)
            cost += self.cost.fn(a, y)/len(data)
        cost += 0.5\*(lmbda/len(data))\*sum(
            np.linalg.norm(w)\*\*2 for w in self.weights)
        return cost

    def save(self, filename):
        """Save the neural network to the file \`\`filename\`\`."""
        data \= {"sizes": self.sizes,
                "weights": \[w.tolist() for w in self.weights\],
                "biases": \[b.tolist() for b in self.biases\],
                "cost": str(self.cost.\_\_name\_\_)}
        f \= open(filename, "w")
        json.dump(data, f)
        f.close()

\#### Loading a Network
def load(filename):
    """Load a neural network from the file \`\`filename\`\`.  Returns an
    instance of Network.

    """
    f \= open(filename, "r")
    data \= json.load(f)
    f.close()
    cost \= getattr(sys.modules\[\_\_name\_\_\], data\["cost"\])
    net \= Network(data\["sizes"\], cost\=cost)
    net.weights \= \[np.array(w) for w in data\["weights"\]\]
    net.biases \= \[np.array(b) for b in data\["biases"\]\]
    return net

\#### Miscellaneous functions
def vectorized\_result(j):
    """Return a 10-dimensional unit vector with a 1.0 in the j'th position
    and zeroes elsewhere.  This is used to convert a digit (0...9)
    into a corresponding desired output from the neural network.

    """
    e \= np.zeros((10, 1))
    e\[j\] \= 1.0
    return e

def sigmoid(z):
    """The sigmoid function."""
    return 1.0/(1.0+np.exp(\-z))

def sigmoid\_prime(z):
    """Derivative of the sigmoid function."""
    return sigmoid(z)\*(1\-sigmoid(z))

code 中较有意思的 changes 之一，是 include L2 regularization。 虽然这是一个重大的 conceptual change，但它的 implement 如此 trivial，以至于很容易在 code 中被忽略。 大部分 情况下，它只是涉及 passing parameter `lmbda` 给各个 methods，尤其是 `Network.SGD` method。 实际工作是在 program 的一个 single line 中完成的，也就是 `Network.update_mini_batch` method 的 fourth-last line。 我们在那里 modify gradient descent update rule，以 include weight decay。 不过，虽然 这个 modification 很小，它对 results 的影响却很大！

顺便说一句，在 neural networks 中 implementing 新的 techniques 时，这种情况很常见。 我们已经花了数千字讨论 regularization。 它在 conceptually 上相当 subtle，也很难理解。 然而， add 到我们的 program 中却如此 trivial！ sophisticated techniques 可以通过对 code 的小幅 changes 来 implemented，这种情况出现得出乎意料地频繁。

我们的 code 中另一个虽小却重要的 change，是 addition 若干 optional flags 到 stochastic gradient descent method， `Network.SGD` 中。 这些 flags 使我们能够 monitor cost 和 accuracy，既可以在 `training_data` 上，也可以在一个 set of `evaluation_data` 上，后者可以 passed to `Network.SGD`。 我们在本章前面经常 used 这些 flags，不过让我再给出 一个例子，提醒你它是如何工作的：

\>>> import mnist\_loader
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()
\>>> import network2
\>>> net \= network2.Network(\[784, 30, 10\], cost\=network2.CrossEntropyCost)
\>>> net.SGD(training\_data, 30, 10, 0.5,
... lmbda \= 5.0,
... evaluation\_data\=validation\_data,
... monitor\_evaluation\_accuracy\=True,
... monitor\_evaluation\_cost\=True,
... monitor\_training\_accuracy\=True,
... monitor\_training\_cost\=True)

这里，我们 setting `evaluation_data` 为 `validation_data`。 不过，我们也可以在 `test_data` 或任何其他 data set 上 monitored performance。 我们还有 four flags，告诉我们要同时在 `evaluation_data` 和 `training_data` 上 monitor cost 和 accuracy。 这些 flags by default 是 `False`，但这里它们已被 turned on，以便 monitor 我们的 `Network` 的 performance。 此外， `network2.py` 的 `Network.SGD` method returns 一个 four-element tuple，representing monitoring 的 results。 我们可以这样使用它：

\>>> evaluation\_cost, evaluation\_accuracy, 
... training\_cost, training\_accuracy \= net.SGD(training\_data, 30, 10, 0.5,
... lmbda \= 5.0,
... evaluation\_data\=validation\_data,
... monitor\_evaluation\_accuracy\=True,
... monitor\_evaluation\_cost\=True,
... monitor\_training\_accuracy\=True,
... monitor\_training\_cost\=True)

因此，例如，`evaluation_cost` 会是一个 30-element list， containing 每个 epoch 结束时 evaluation data 上的 cost。 这类 information 对理解一个 network 的 behaviour 非常有用。 例如，它可以用于 draw graphs， showing 这个 network 如何随时间 learns。 事实上，这正是 我 constructed 本章前面所有 graphs 的方式。 不过，请注意， 如果任何 monitoring flags 没有 set，那么 tuple 中的 corresponding element 就会是 empty list。

code 中其他新增内容包括一个 `Network.save` method，用于 save `Network` objects 到 disk，以及一个 function，用于以后再次 `load` 它们。 请注意，这里的 saving 和 loading 是 using JSON 完成的，而不是 Python 的 `pickle` 或 `cPickle` modules， 后者是我们通常在 Python 中 save 和 load objects 往返 disk 的 方式。 Using JSON requires 比 `pickle` 或 `cPickle` 更多的 code。 要理解我为什么使用 JSON，请想象 未来某个时候，我们决定 change 我们的 `Network` class，以 allow neurons other than sigmoid neurons。 要 implement 这个 change，我们很可能会 change 在 `Network.__init__` method 中 defined 的 attributes。 如果我们只是 pickled 这些 objects， 那就会导致我们的 `load` function fail。 Using JSON 来 do serialization explicitly，使我们很容易 ensure 旧的 `Network`s 仍然能 `load`。

`network2.py` 的 code 中还有许多其他小的 changes， 不过它们都是 `network.py` 的简单 variations。 最终 结果是 expand 我们的 74-line program 至远为 capable 的 152 lines。

#### [Problems](http://neuralnetworksanddeeplearning.com/chap3.html#problems_201277)

*   Modify 上面的 code 来 implement L1 regularization，并 use L1 regularization 来 classify MNIST digits，using 一个 $30$ hidden neuron network。 你能 find 一个 regularization parameter，让你能够 do better than running unregularized 吗？

*   看看 `Network.cost_derivative` method，它位于 [`network.py`](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/network.py) 中。 那个 method 是为 quadratic cost 而 written 的。 对于 cross-entropy cost，你会如何 rewrite 这个 method？ 你能想到 cross-entropy version 中可能出现的 problem 吗？ 在 `network2.py` 中，我们已经 eliminated `Network.cost_derivative` method entirely，而是 incorporating 它的 functionality into `CrossEntropyCost.delta` method。 这会怎样 solve 你刚刚 identified 的 problem？

### [如何 choose 一个 neural network 的 hyper-parameters？](http://neuralnetworksanddeeplearning.com/chap3.html#how_to_choose_a_neural_network's_hyper-parameters)

到现在为止，我还没有解释我是如何为 hyper-parameters，例如 learning rate，$\eta$，regularization parameter，$\lambda$ 等，choosing values 的。我只是一直在 supplying values， 而它们 work 得相当好。在实践中，当你 using neural nets 来 attack 一个 problem 时，要 find 合适的 hyper-parameters 可能很困难。 例如，想象我们刚刚接触 MNIST problem，并且已经开始 working on 它，却完全不知道 该 use 什么 hyper-parameters。假设幸运的是，在 最初的 experiments 中，我们 choose 许多 hyper-parameters 的 方式与本章前面相同：30 个 hidden neurons， mini-batch size 为 10，training 持续 30 epochs，并 using cross-entropy。 但我们 choose 的 learning rate 是 $\eta = 10.0$，regularization parameter 是 $\lambda = 1000.0$。下面是我在一次这样的 run 中看到的情况：

\>>> import mnist\_loader
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()
\>>> import network2
\>>> net \= network2.Network(\[784, 30, 10\])
\>>> net.SGD(training\_data, 30, 10, 10.0, lmbda \= 1000.0,
... evaluation\_data\=validation\_data, monitor\_evaluation\_accuracy\=True)
Epoch 0 training complete
Accuracy on evaluation data: 1030 / 10000

Epoch 1 training complete
Accuracy on evaluation data: 990 / 10000

Epoch 2 training complete
Accuracy on evaluation data: 1009 / 10000

...

Epoch 27 training complete
Accuracy on evaluation data: 1009 / 10000

Epoch 28 training complete
Accuracy on evaluation data: 983 / 10000

Epoch 29 training complete
Accuracy on evaluation data: 967 / 10000

我们的 classification accuracies 并不 better than chance！我们的 network 正在 acting as 一个 random noise generator！

你可能会说：“嗯，这很容易解决，只要 decrease learning rate 和 regularization hyper-parameters 就行了。”遗憾的是， 你并不 _a priori_ 知道那些就是你需要 adjust 的 hyper-parameters。也许真正的 problem 是，我们的 30 hidden neuron network 永远无法 work 好，不管其他 hyper-parameters 如何 chosen？也许我们实际上需要 at least 100 个 hidden neurons？或者 300 个 hidden neurons？或者 multiple hidden layers？或者用不同的 approach 来 encoding output？也许我们的 network 正在 learning，但我们需要 train 更多 epochs？也许 mini-batches 太 small？也许 我们 switching back 到 quadratic cost function 会更好？也许 我们需要尝试不同的 approach 来进行 weight initialization？诸如此类， 没完没了。在 hyper-parameter space 中很容易感到迷失。如果你的 network 非常 large，或者 uses 大量 training data，这尤其令人沮丧，因为你可能 train 数 hours， 或者数 days，甚至数 weeks，却得不到任何 result。如果这种情况持续下去， 就会打击你的信心。也许 neural networks 是应对你的 problem 的错误 approach？也许你应该辞职去 养蜂？

在本 section 中，我会介绍一些 heuristics，它们可以用来 set neural network 中的 hyper-parameters。目标是帮助你 develop 一个 workflow，让你能够相当好地进行 setting hyper-parameters。当然，我不会涵盖关于 hyper-parameter optimization 的所有内容。这是一个庞大的课题，而且无论如何， 它都不是一个能被 completely solved 的 problem， practitioners 对于应该 use 哪些 strategies 也没有一致意见。 你总能再尝试一个技巧，从 network 中争取多一点 performance。不过，本 section 中的 heuristics 应该能帮助你入门。

**总体 strategy:** 当 using neural networks 来 attack 一个新的 problem 时，第一个挑战是 get _任何_ non-trivial learning， 也就是说，让 network achieve results better than chance。这可能 出乎意料地困难，尤其是在面对一个新的 class 的 problem 时。我们来看看，当你遇到 这类困难时可以用哪些 strategies。

例如，假设你是第一次 attacking MNIST。 起初你热情高涨，但当你的 第一个 network 像上面的 example 那样 fails completely 时，你有点灰心。接下来应该 strip 这个 problem down。Get rid of 所有 training 和 validation images，只留下那些是 0s 或 1s 的 images。然后尝试 train 一个 network 来 distinguish 0s from 1s。这不仅是一个 inherently easier 的 problem，相比 distinguishing 全部 ten 个 digits 而言，它还 reduces training data 的 amount，幅度为 80 percent，speeding up training 达一个 factor of 5。这 enables 快得多的 experimentation，从而 让你更快地理解如何 build 一个好的 network。

你还可以进一步 speed up experimentation，方法是 stripping 你的 network down 到那个 simplest、可能 do meaningful learning 的 network。如果你 认为一个 `[784, 10]` network 很可能可以对 MNIST digits do better-than-chance classification，那么就从这样的 network 开始你的 experimentation。 这会比 training 一个 `[784, 30, 10]` network 要快得多，而且你之后可以 build back up 到后者。

你还可以通过 increasing monitoring 的 frequency，让 experimentation 再获得一次 speed up。在 `network2.py` 中，我们会在每个 training epoch 结束时 monitor performance。 每个 epoch 有 50,000 张 images，这 意味着，在得到有关 network learning 得如何的 feedback 之前，要等一小会儿——在我的 laptop 上，training 一个 `[784, 30, 10]` network 时，大约是 ten seconds per epoch。 当然，ten seconds 并不算长，但如果你想 trial dozens 种 hyper-parameter choices，这就很烦人；如果你想 trial hundreds 或 thousands 种 choices，就开始让人吃不消了。我们 可以通过 monitoring 这个 validation accuracy 更频繁一些，更快地得到 feedback，比如每经过 1,000 张 training images 就进行一次。此外， 我们不必 using full 10,000 image validation set 来 monitor performance，而可以 using 仅 100 张 validation images，得到一个快得多的 estimate。关键只在于 network sees 足够的 images，能够 do real learning，并得到一个相当不错的 rough estimate，来衡量 performance。当然，我们的 program `network2.py` 目前并不 进行这种 monitoring。不过，为了 illustration，我们会用一个 kludge 来 achieve 类似的效果，也就是 strip down 我们的 training data，只留下最前面的 1,000 张 MNIST training images。我们来 试试看会发生什么。（为了让下面的 code 保持 simple，我还没有 implemented 只 using 0 和 1 images 的想法。当然， 只要再做一点工作就能做到。）

\>>> net \= network2.Network(\[784, 10\])
\>>> net.SGD(training\_data\[:1000\], 30, 10, 10.0, lmbda \= 1000.0, \\
... evaluation\_data\=validation\_data\[:100\], \\
... monitor\_evaluation\_accuracy\=True)
Epoch 0 training complete
Accuracy on evaluation data: 10 / 100

Epoch 1 training complete
Accuracy on evaluation data: 10 / 100

Epoch 2 training complete
Accuracy on evaluation data: 10 / 100
...

我们得到的仍然是 pure noise！但有一个很大的收获：我们现在 能在一个 fraction of 一个 second 内得到 feedback，而不是每 ten seconds 左右才得到一次。这意味着你可以更快地 experiment 其他 hyper-parameter 的 choices，甚至 conduct experiments，trialling 许多 不同的 hyper-parameter 的 choices，而且 nearly simultaneously。

在上面的 example 中，我 left $\lambda$ 为 $\lambda = 1000.0$，就像我们 之前 used 的那样。但既然我们 changed training examples 的 number，我们 实际上应该 change $\lambda$，以 keep weight decay 为 same。 这意味着 changing $\lambda$ 为 $20.0$。如果我们这样做， 就会发生以下情况：

\>>> net \= network2.Network(\[784, 10\])
\>>> net.SGD(training\_data\[:1000\], 30, 10, 10.0, lmbda \= 20.0, \\
... evaluation\_data\=validation\_data\[:100\], \\
... monitor\_evaluation\_accuracy\=True)
Epoch 0 training complete
Accuracy on evaluation data: 12 / 100

Epoch 1 training complete
Accuracy on evaluation data: 14 / 100

Epoch 2 training complete
Accuracy on evaluation data: 25 / 100

Epoch 3 training complete
Accuracy on evaluation data: 18 / 100
...

啊哈！我们有 signal 了。虽然不是特别好的 signal，但毕竟是一个 signal。 我们可以以此为基础，modifying hyper-parameters，争取进一步的 improvement。也许我们猜测 learning rate 需要 higher。（你也许已经意识到， 这是个愚蠢的猜测，原因我们很快就会讨论，不过请先 耐心看下去。）因此，为了 test 我们的猜测，我们尝试 dialing $\eta$ up to $100.0$：

\>>> net \= network2.Network(\[784, 10\])
\>>> net.SGD(training\_data\[:1000\], 30, 10, 100.0, lmbda \= 20.0, \\
... evaluation\_data\=validation\_data\[:100\], \\
... monitor\_evaluation\_accuracy\=True)
Epoch 0 training complete
Accuracy on evaluation data: 10 / 100

Epoch 1 training complete
Accuracy on evaluation data: 10 / 100

Epoch 2 training complete
Accuracy on evaluation data: 10 / 100

Epoch 3 training complete
Accuracy on evaluation data: 10 / 100

...

这可不行！它 suggests 我们的猜测错了，problem 并不是 learning rate 太 low。因此，我们转而尝试 dialing $\eta$ down to $\eta = 1.0$：

\>>> net \= network2.Network(\[784, 10\])
\>>> net.SGD(training\_data\[:1000\], 30, 10, 1.0, lmbda \= 20.0, \\
... evaluation\_data\=validation\_data\[:100\], \\
... monitor\_evaluation\_accuracy\=True)
Epoch 0 training complete
Accuracy on evaluation data: 62 / 100

Epoch 1 training complete
Accuracy on evaluation data: 42 / 100

Epoch 2 training complete
Accuracy on evaluation data: 43 / 100

Epoch 3 training complete
Accuracy on evaluation data: 61 / 100

...

这就好多了！于是我们可以继续，individually adjusting 每个 hyper-parameter，gradually improving performance。一旦我们 explored 并 find 了 $\eta$ 的一个 improved value，就接着 find 一个合适的 value 给 $\lambda$。然后对一个 more complex 的 architecture 进行 experiment，比如一个有 10 个 hidden neurons 的 network。然后再次 adjust $\eta$ 和 $\lambda$ 的 values。接着 increase 到 20 个 hidden neurons。然后再 adjust 其他 hyper-parameters。如此 继续，在每个阶段 evaluating performance，using 我们的 held-out validation data，并 using 这些 evaluations 来 find 越来越好的 hyper-parameters。在这个过程中，通常要更久才能看到 hyper-parameters 的 modifications 所带来的 impact，因此我们可以 gradually decrease monitoring 的 frequency。

作为一个总体 strategy，这一切看起来很有希望。不过，我想 回到最初那个 finding hyper-parameters 的阶段，让它们 enable 一个 network 至少 learn 一点东西。事实上，就连上面的 discussion 也描绘得过于乐观了。与一个什么也没 learning 的 network 打交道， 可能会让人极其沮丧。你可以 tweak hyper-parameters 数 days，却仍然得不到任何 meaningful response。 因此，我想再次强调，在早期阶段，你应该 确保自己能从 experiments 中得到快速的 feedback。Intuitively， simplifying problem 和 architecture 似乎 只会拖慢你的进度。事实上，这会加快进度，因为你 能更快地 find 一个带有 meaningful signal 的 network。一旦 有了这样的 signal，往往就能通过 tweaking hyper-parameters 很快取得 improvements。 正如生活中的许多事情一样，迈出 第一步可能是最困难的。

好，这就是总体 strategy。现在来看看一些具体的 关于 setting hyper-parameters 的 recommendations。我将重点讨论 learning rate，$\eta$，L2 regularization parameter，$\lambda$，以及 mini-batch size。不过，其中许多说明也 apply 于其他 hyper-parameters，包括那些 associated to network architecture 的， 其他 forms 的 regularization，以及我们在本书后面还会遇到的一些 hyper-parameters， 例如 momentum co-efficient。

**Learning rate:** 假设我们 run three 个 MNIST networks，采用 three 个 不同的 learning rates，即 $\eta = 0.025$、$\eta = 0.25$ 和 $\eta = 2.5$，respectively。我们会像前面 sections 的 experiments 中那样 set 其他 hyper-parameters，running 持续 30 epochs， mini-batch size 为 10，并且采用 $\lambda = 5.0$。我们还会重新 using full $50,000$ 张 training images。这里有一个 graph，showing 我们 train 时 training cost 的 behaviour\* \*这个 graph 是 由 [multiple\_eta.py](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/fig/multiple_eta.py) generated 的。：

![](../raw/media/140836274ee6a9777fadd102bbdb7b6a1acfb37c6cc8b78d769958223a8f4b61.png)

采用 $\eta = 0.025$ 时，cost decreases smoothly，直到最后一个 epoch。 采用 $\eta = 0.25$ 时，cost 最初 decreases，但大约 $20$ epochs 之后，它就 near saturation 了，此后大部分 changes 只是 small 且 apparently random 的 oscillations。最后，采用 $\eta = 2.5$ 时，cost 从一开始就 makes large oscillations。要 理解这些 oscillations 的原因，请回想 stochastic gradient descent 应该让我们 step gradually down 到 这个 cost function 的一个 valley，

![](../raw/media/0ccf9098d6db60d7c92a7843fa54d25b29f72a63eef723d6f34e9f9a072fa636.png)

不过，如果 $\eta$ 太 large，那么 steps 就会如此 large，以至于 它们可能真的会 overshoot 这个 minimum，causing 这个 algorithm 反而 climb up out of 这个 valley。这很可能就是\* \*这幅 图很有帮助，但它旨在作为一个 intuition-building illustration，展示可能发生的情况，而非一个 complete, exhaustive explanation。简而言之，一个更 complete 的 explanation 如下： gradient descent uses 一个针对 cost function 的 first-order approximation，来指引如何 decrease 这个 cost。当 $\eta$ 是 large 时， cost function 中的 higher-order terms 变得更重要，并且 可能 dominate 其 behaviour，causing gradient descent break down。 当我们 approach 这个 cost function 的 minima 和 quasi-minima 时，这尤其可能发生， 因为在这些 points 附近，gradient 会变得 small，使 higher-order terms 更容易 dominate behaviour。在 $\eta = 2.5$ 时 causing 这个 cost oscillate 的原因。 当我们 choose $\eta = 0.25$ 时，最初的 steps 确实会带我们朝向 一个 cost function 的 minimum，而只有当我们接近那个 minimum 时，才开始遇到 overshooting problem。而 当我们 choose $\eta = 0.025$ 时，在最初的 $30$ epochs 中，我们完全 不会遇到这个问题。当然，choosing 如此 small 的 $\eta$ 会带来另一个问题，即它会 slows down stochastic gradient descent。一个更好的 approach 是先从 $\eta = 0.25$ 开始，train $20$ epochs，然后 switch 到 $\eta = 0.025$。我们稍后会讨论这种 variable learning rate schedules。 不过，现在还是先专注于弄清如何为 learning rate 找到一个好的 value，即 $\eta$。

有了这幅图景，我们可以按如下方式 set $\eta$。首先，我们 estimate $\eta$ 的 threshold value，在这个 value 下，training data 上的 cost 会立即开始 decreasing，而非 oscillating 或 increasing。这个 estimate 不必太 accurate。你可以 从 $\eta = 0.01$ 开始，estimate 这个 order of magnitude。如果 cost 在最初几个 epochs 中 decreases，那么你应该 依次尝试 $\eta = 0.1, 1.0, \ldots$，直到找到一个 $\eta$ 的 value，使 cost 在最初几个 epochs 中 oscillates 或 increases。或者，如果在 $\eta = 0.01$ 时，cost 在 最初几个 epochs 中 oscillates 或 increases，那么就尝试 $\eta = 0.001, 0.0001, \ldots$，直到找到一个 $\eta$ 的 value，使 cost decreases 于最初几个 epochs 中。按照这个 procedure，我们就能得到一个 关于 $\eta$ 的 threshold value 的 order of magnitude estimate。你 也可以选择 refine 你的 estimate，pick out 使 $\eta$ 的 cost 在最初几个 epochs 中 decreases 的 largest value，比如 $\eta = 0.5$ 或 $\eta = 0.2$（不必做到 super-accurate）。这样就得到了一个关于 $\eta$ 的 threshold value 的 estimate。

显然，你实际使用的 $\eta$ 的 value 应该 no larger than 这个 threshold value。事实上，如果 $\eta$ 的 value 要 在许多 epochs 中保持 usable，那么你可能会希望使用一个 smaller 的 $\eta$ 的 value，比如 factor of two below 这个 threshold。 这样的选择通常能让你 train 许多 epochs， 而不会在 learning 中造成太多 slowdown。

对于 MNIST data，按照这个 strategy 会得到一个 关于 $\eta$ 的 threshold value 的 order of magnitude 的 estimate， 即 $0.1$。经过进一步 refinement，我们 obtain 一个 threshold value $\eta = 0.5$。按照上面的 prescription，这意味着建议 using $\eta = 0.25$ 作为我们的 learning rate 的 value。事实上，我发现 using $\eta = 0.5$ 在 $30$ epochs 中的效果已经足够好，因此大多数 时候，我都没有担心是否需要 using 一个 lower 的 $\eta$ 的 value。

这一切看起来都很直观。不过，using 这个 training cost 来 pick $\eta$，似乎与我在本节前面所说的内容 contradict，即 我们会通过 evaluating performance、using 我们的 held-out validation data 来 pick hyper-parameters。事实上，我们会 use validation accuracy 来 pick 这个 regularization hyper-parameter、 mini-batch size，以及 network parameters，例如 number of layers 和 hidden neurons 等等。为什么对于 learning rate 要采用不同的做法？坦率地说，这个选择是我个人的审美 偏好，或许有些独特。理由是 其他 hyper-parameters 旨在 improve 最终的 test set 上的 classification accuracy，因此根据 validation accuracy 来 select 它们是合理的。不过， learning rate 对最终的 classification accuracy 的 impact 只是附带的 目的。它的主要目的其实是 control gradient descent 中的 step size，而 monitoring 这个 training cost 是 detect 这个 step size 是否太 big 的最佳方式。话虽如此， 这仍是个人的审美偏好。在 learning 的早期， training cost 通常只有在 validation accuracy improves 时才会 decreases，因此在实践中，你使用哪个 criterion 不太可能造成很大区别。

**Use early stopping 来 determine 这个 number of training epochs：**正如我们在本章前面讨论过的，early stopping means 在每个 epoch 结束时，我们都应该 compute 这个 validation data 上的 classification accuracy。当它 stops improving 时， terminate。这让 setting 这个 number of epochs 变得非常简单。 具体而言，这意味着我们不必担心如何 explicitly 弄清 number of epochs 如何 depends on 其他 hyper-parameters。相反，这会 automatically 得到处理。 此外，early stopping 也会 automatically prevents 我们 发生 overfitting。这当然是件好事，不过在 experimentation 的早期，turn off early stopping 可能会有帮助，这样你就能看到任何 overfitting 的 signs，并用它们来 inform 你针对 regularization 的 approach。

要 implement early stopping，我们需要 more precisely 地说明 classification accuracy 已经 stopped improving 意味着什么。正如 我们已经看到的，accuracy 可能会 jump around 得相当厉害，即使 overall trend 是 improve。如果我们在 accuracy 第一次 decreases 时就 stop，那么几乎肯定会在仍有更多 improvements 可获得时就 stop。一个更好的 rule 是，如果 best classification accuracy 在相当长一段时间内都没有 improve，就 terminate。Suppose， 例如，我们正在做 MNIST。那么，我们可以选择 terminate， 如果 classification accuracy 在最近的 ten epochs 中没有 improved。这 ensures 我们不会因为 training 中运气不好 就过早 stop，同时也不会永远等待 一个始终不会到来的 improvement。

这个 no-improvement-in-ten rule 很适合最初对 MNIST 的 exploration。不过，networks 有时会在某个 classification accuracy 附近 plateau 相当长一段时间，然后才又开始 improving。如果你试图获得非常好的 performance， no-improvement-in-ten rule 在 stopping 方面可能太 aggressive。 在这种情况下，我建议在最初的 experimentation 中使用 no-improvement-in-ten rule， 并随着你更了解自己的 network 如何 trains，逐渐采用更 lenient 的 rules： no-improvement-in-twenty、no-improvement-in-fifty，等等。当然， 这又引入了一个需要 optimize 的新 hyper-parameter！不过，在 实践中，通常很容易 set 这个 hyper-parameter， 以获得相当好的 results。同样，对于 MNIST 以外的 problems， no-improvement-in-ten rule 可能太过 aggressive，也可能 远远不够 aggressive，这取决于 problem 的具体情况。 不过，经过少量 experimentation，通常很容易找到一个 相当好的 early stopping 的 strategy。

到目前为止，我们还没有在 MNIST experiments 中 used early stopping。 原因是我们一直在对不同的 learning 的 approaches 做大量 comparisons。对于这样的 comparisons，在每种情况下使用 相同的 number of epochs 会很有帮助。不过，非常值得 modifying `network2.py` 来 implement early stopping：

#### [Problem](http://neuralnetworksanddeeplearning.com/chap3.html#problem_831601)

*   Modify `network2.py`，使它 implements early stopping， using 一个 no-improvement-in-$n$ epochs strategy，其中 $n$ 是一个 可以 set 的 parameter。

*   你能想到一个用于 early stopping、_不同_于 no-improvement-in-$n$ 的 rule 吗？理想情况下，这个 rule 应该在 getting high validation accuracies 和不 training 太长时间之间 compromise。Add 你的 rule 到 `network2.py`，并 run 三个 experiments，comparing 其 validation accuracies 和 number of epochs of training 与 no-improvement-in-$10$ 的相应结果。

**Learning rate schedule：**我们一直在 holding 这个 learning rate $\eta$ constant。不过，vary 这个 learning rate 往往有好处。在 learning process 的早期， weights 很可能是 badly wrong。因此，最好 use 一个 large learning rate，它会 causes 这些 weights change quickly。之后，随着我们对 自己的 weights make 更多 fine-tuned adjustments，就可以 reduce 这个 learning rate。

我们应该如何 set 我们的 learning rate schedule？有许多 approaches 可供选择。一个自然的 approach 是采用与 early stopping 相同的基本思路。这个思路是 hold 这个 learning rate constant，直到 validation accuracy 开始 get worse。然后 decrease 这个 learning rate 一定幅度，比如一个 factor of two 或 ten。我们反复这样做许多 次，直到例如 learning rate 是 factor of 1,024 (或 1,000) times lower than 这个 initial value。然后我们 terminate。

variable learning schedule 可以 improve performance，但它也 为 learning schedule 带来了大量可能的选择。这些 选择可能让人头疼——你可能花上没完没了的时间来 optimize 你的 learning schedule。对于最初的 experiments，我的建议是使用 一个 single, constant value 作为 learning rate。这会让你得到一个 不错的 first approximation。之后，如果你想从自己的 network obtain best performance，就值得 experimenting，采用一种 learning schedule，并沿着我描述过的思路进行\* \*最近有一篇易读的 paper，它 demonstrates 了使用 variable learning rates 来 attacking MNIST 的益处，题为 [Deep, Big, Simple Neural Nets Excel on Handwritten Digit Recognition](http://arxiv.org/abs/1003.0358)，作者是 Dan Claudiu Cireșan、Ueli Meier、Luca Maria Gambardella 和 Jürgen Schmidhuber (2010)。。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_336628)

*   Modify `network2.py`，使它 implements 一个 learning schedule：每当 validation accuracy 满足下述条件时，它就 halves learning rate：validation accuracy satisfies no-improvement-in-$10$ rule；并且在 learning rate 已 dropped 到其 original value 的 $1/128$ 时 terminates。

**regularization parameter，$\lambda$：**我建议起初 不使用 regularization ($\lambda = 0.0$)，并像上面那样 determining $\eta$ 的一个 value。采用为 $\eta$ 所作的那个选择后，我们便可以 使用 validation data 来 select 一个好的 value，供 $\lambda$ 使用。先 trialling $\lambda = 1.0$\* \*对于为什么使用它作为 starting value，我没有很好的 principled justification。如果有人知道 关于 $\lambda$ 应从何处开始的好的 principled discussion， 我很愿意听一听 (mn@michaelnielsen.org)。，然后 根据需要 increase 或 decrease by factors of $10$，以 improve 在 validation data 上的 performance。一旦找到了合适的 order of magnitude，你就可以 fine tune 你的 $\lambda$ 的 value。完成后，你 应该回头再次 re-optimize $\eta$。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_281746)

*   人们很容易想使用 gradient descent，尝试 learn 好的 values，供 $\lambda$ 和 $\eta$ 这样的 hyper-parameters 使用。你能 想到使用 gradient descent 来 determine $\lambda$ 的一个障碍吗？你能想到使用 gradient descent 来 determine $\eta$ 的一个障碍吗？

**我在本书前面 selected hyper-parameters 的方式：**如果你 采用本节的建议，你会发现自己得到的 $\eta$ 和 $\lambda$ 的 values，并不总是 exactly match 我在本书前面使用的 values。原因是，本书的 叙事限制有时使得 对 hyper-parameters 进行 optimize 并不现实。想想我们对不同 approaches to learning 所做的所有 comparisons， 例如 comparing quadratic 和 cross-entropy cost functions，comparing 旧的和新的 methods of weight initialization，分别在使用和不使用 regularization 的情况下 running，等等。为了让这些 comparisons 有意义，我 通常尝试在所 compared 的 approaches 之间 keep hyper-parameters constant (或者以适当的方式 scale 它们)。当然， 没有理由认为 same hyper-parameters 对所有 不同的 approaches to learning 都是 optimal，因此我使用的 hyper-parameters 多少是一种折中。

除了这样折中，我也本可以尝试竭尽全力 optimize 每一种 approach to learning 的 hyper-parameters。 原则上，那会是一种更好、更公平的做法，因为 我们便能看到每一种 approach to learning 的最佳表现。不过， 我们已经进行了几十次这样的 comparisons，而在实践中，我 发现这样做实在太 computationally expensive。这就是我采用 折中方案的原因：为 hyper-parameters 作出相当不错 (但不一定 optimal) 的选择 。

**Mini-batch size：**我们应该如何 set mini-batch size？为了 回答这个问题，我们先 suppose 自己正在进行 online learning，即使用的 mini-batch size 为 $1$。

对于 online learning，一个显而易见的担忧是：使用的 mini-batches 只 contain 一个 single training example，会 cause significant errors，出现在我们对 gradient 的 estimate 中。不过，事实上，这些 errors 并没有造成那么大的问题。原因是，各个 individual gradient estimates 不需要是 super-accurate。我们只需要一个 estimate，它足够 accurate，能让我们的 cost function tends to keep decreasing。这就好像你试图前往 North Magnetic Pole，但手里的指南针不太靠谱，每次 查看时都会偏离 10-20 degrees。只要你经常停下来查看指南针， 而且指南针 on average 能指对方向， 你最终就能顺利到达 North Magnetic Pole。

根据这个 argument，听起来我们似乎应该使用 online learning。事实上，情况比这更复杂。 在[上一章的一道 problem](http://neuralnetworksanddeeplearning.com/chap2.html#backprop_over_minibatch) 中，我指出，可以使用 matrix techniques，对一个 mini-batch 中的 _all_ examples compute gradient update 且 simultaneously 进行，而不是 looping over 它们。具体取决于 你的 hardware 和 linear algebra library 的细节， 这可能使得 compute 一个 mini-batch 的 gradient estimate 明显 faster， 例如它的 size 为 $100$；相比之下，另一种做法是 computing mini-batch gradient estimate，具体通过 looping over $100$ 个 training examples separately 来进行。它可能只需要 (比如说) $50$ times as long， 而不是 $100$ times as long。

乍看之下，这似乎并没有帮上我们太多。对于 我们 size 为 $100$ 的 mini-batch，weights 的 learning rule 如下 ： 

$$
\begin{array}{rcl} w \rightarrow w' = w-\eta \frac{1}{100} \sum_x \nabla C_x, \end{array}\tag{100}
$$

 其中 sum 是 over mini-batch 中的 training examples。这是 versus 

$$
\begin{array}{rcl} w \rightarrow w' = w-\eta \nabla C_x \end{array}\tag{101}
$$

 后者用于 online learning。即使进行 mini-batch update 只需要 $50$ times as long， 进行 online learning 似乎仍然可能更好， 因为我们会 more frequently 地 updating。现在 suppose， 在 mini-batch 情形中，我们 increase learning rate by 一个 factor $100$，那么 update rule 就变成 

$$
\begin{array}{rcl} w \rightarrow w' = w-\eta \sum_x \nabla C_x. \end{array}\tag{102}
$$

 这很像进行 $100$ 个 separate instances of online learning， 其 learning rate 为 $\eta$。但它所需的时间只是 $50$ times as long， 参照的是进行一个 single instance of online learning。当然，它并不 真正等同于 $100$ 个 instances of online learning，因为在 mini-batch 中，$\nabla C_x$'s 都是针对 same set of weights 而 evaluated 的，而不是 online 情形中发生的 cumulative learning 。尽管如此，使用 那个 larger mini-batch 似乎确实很可能 speed things up。

考虑到这些因素，choosing best mini-batch size 是一种 折中。过于 small，你就无法充分利用 好的 matrix libraries 所带来的益处，而这些 libraries 已针对 fast hardware 进行了 optimized。 过于 large，你就无法做到 updating 你的 weights often enough。 你需要的是 choose 一个折中的 value，它能 maximizes speed of learning。幸运的是，speed 达到 maximized 时对应的 mini-batch size 的选择，relatively independent of 其他 hyper-parameters (overall architecture 除外)，因此你 不需要先 optimized 那些 hyper-parameters，才能找到一个好的 mini-batch size。因此，做法是先为其他 hyper-parameters 使用一些可以接受的 (但不一定 optimal) values， 然后 trial 多个不同的 mini-batch sizes，并像上面那样 scaling $\eta$ 。Plot validation accuracy versus _time_ (也就是说， real elapsed time，而不是 epoch！)，并选择能让 performance 获得 most rapid improvement 的 mini-batch size。选定 mini-batch size 后，你就可以继续 optimize 其他 hyper-parameters。

当然，正如你肯定已经意识到的，我在我们的工作中并没有进行这种 optimization。事实上，我们的 implementation 根本没有使用 针对 mini-batch updates 的 faster approach。我只是在几乎所有 examples 中使用了 mini-batch size 为 $10$ 的设置，而没有评论或解释 。因此，我们本可以通过 reducing mini-batch size 来 sped up learning。我没有这样做，部分原因是我想 illustrate mini-batches 在 beyond size $1$ 时的使用，另一部分 原因是，我的初步 experiments suggested，speedup 会 相当 modest。不过，在 practical implementations 中，我们肯定会 implement 针对 mini-batch updates 的 faster approach，并 努力 optimize mini-batch size，从而 maximize 我们的 overall speed。

**Automated techniques：**我一直在描述这些 heuristics， 仿佛你是在手动 optimizing 自己的 hyper-parameters。 Hand-optimization 是建立直觉、体会 neural networks 如何 behave 的好办法。不过，不出所料，已经有大量工作 致力于 automating 这个 process。一种常见的 technique 是 _grid search_，它会 systematically searches through 一个 grid，而这个 grid 位于 hyper-parameter space 中。关于 grid search 的成果与 limitations 的 review (其中还建议了一些 easily-implemented alternatives)，可以在一篇 2012 paper\* \*[Random search for hyper-parameter optimization](http://dl.acm.org/citation.cfm?id=2188395)，作者是 James Bergstra 和 Yoshua Bengio (2012)。中找到，作者是 James Bergstra 和 Yoshua Bengio。许多 更 sophisticated 的 approaches 也已被 proposed。我不会在这里 review 所有这些工作，但确实想提到一篇特别有前景的 2012 paper，它使用 Bayesian approach 来 automatically optimize hyper-parameters\* \*[Practical Bayesian optimization of machine learning algorithms](http://papers.nips.cc/paper/4522-practical-bayesian-optimization-of-machine-learning-algorithms.pdf)，作者是 Jasper Snoek、Hugo Larochelle 和 Ryan Adams。。这篇 paper 的 code 是 [publicly available](https://github.com/jaberg/hyperopt) 的，而且 其他 researchers 已经使用它取得了一些成功。

**Summing up:** 遵循我所描述的 rules-of-thumb，并不能 让你的 neural network 得到 absolute best possible results。 但这很可能让你有一个好的开端，并为进一步的 improvements 打下基础。尤其是，我对 hyper-parameters 的讨论 基本上是 independently 进行的。实际中，hyper-parameters 之间 存在 relationships。你可能会对 $\eta$ 进行 experiment，觉得 已经恰到好处，然后开始 optimize for $\lambda$，却 发现它干扰了你对 $\eta$ 的 optimization。在 实际中，来回尝试、逐渐接近 好的 values 会有所帮助。最重要的是，请记住，我所 描述的 heuristics 是 rules of thumb，而不是一成不变的规则。你应该 留意事情进展不顺利的迹象，并愿意 进行 experiment。尤其是，这意味着仔细 monitoring 你的 network 的 behaviour，特别是 validation accuracy。

choosing hyper-parameters 的困难还因以下事实而加剧： 关于如何 choose hyper-parameters 的经验知识分散在 许多 research papers 和 software programs 中，而且往往只 存在于个别从业者的头脑中。有 很多很多 papers 提出了关于如何继续的 recommendations，有时这些 recommendations 还相互矛盾。不过，有几篇 特别有用的 papers，综合并提炼了其中大量的 经验知识。Yoshua Bengio 有一篇 2012 paper\* \*[Practical recommendations for gradient-based training of deep architectures](http://arxiv.org/abs/1206.5533)，作者是 Yoshua Bengio（2012）。，其中给出了一些 关于 using backpropagation 和 gradient descent 来 train neural networks 的 practical recommendations，其中包括 deep neural nets。Bengio 对许多问题的讨论比我详细得多，包括如何 进行更 systematic 的 hyper-parameter searches。另一篇好 paper 是 一篇 1998 paper\* \*[Efficient BackProp](http://yann.lecun.com/exdb/publis/pdf/lecun-98b.pdf)，作者是 Yann LeCun、Léon Bottou、 Genevieve Orr 和 Klaus-Robert Müller（1998），作者是 Yann LeCun、Léon Bottou、Genevieve Orr 和 Klaus-Robert Müller。这两篇 papers 都收录在 一本极其有用的 2012 书中，该书汇集了许多常用于 neural nets 的 tricks\* \*[Neural Networks: Tricks of the Trade](http://www.springer.com/computer/theoretical+computer+science/book/978-3-642-35288-1)，由 Grégoire Montavon、Geneviève Orr 和 Klaus-Robert Müller 编辑。。这本书很贵，但许多 articles 已经 由各自的作者放到了网上，想必得到了 出版商的同意，可以通过 search engine 找到。

当你阅读这些 articles，尤其是 亲自进行 experiments 时，有一点会逐渐清晰： hyper-parameter optimization 并不是一个能够彻底 solved 的 problem。总有另一个 trick 可以尝试，用来 improve performance。作家中有一句常见的话：书永远 写不完，只能放手。neural network optimization 也是如此：hyper-parameters 的 space 如此 large，以至于 人们从未真正完成 optimizing，而只是把 network 留给 后人。因此，你的目标应该是建立一种 workflow，让 你能迅速把 optimization 做得相当好，同时保留 尝试更细致的 optimizations 的灵活性，如果那样做 很重要的话。

setting hyper-parameters 的挑战让一些人 抱怨，与其他 machine learning techniques 相比， neural networks 需要付出大量工作。我听过以下抱怨的许多 版本：“是的，一个 well-tuned neural network 可能在这个 problem 上获得 best performance。另一方面，我可以尝试一个 random forest［或者 SVM 或者$\ldots$填入你自己最喜欢的 technique］， 它就能奏效。我没有时间去琢磨恰到好处的 neural network。”当然，从实际角度来看，拥有 easy-to-apply techniques 是件好事。当 你刚开始处理一个 problem，甚至还不清楚 machine learning 能否帮助 solve 这个 problem 时，尤其如此。另一 方面，如果获得 optimal performance 很重要，那么你可能 需要尝试那些要求更多 specialist knowledge 的 approaches。虽然 如果 machine learning 总是很容易就好了，但并没有 _a priori_ 的理由说明它应该轻而易举。

### [其他 techniques](http://neuralnetworksanddeeplearning.com/chap3.html#other_techniques)

本章中 developed 的每种 technique，本身都 值得了解，但这并不是我介绍它们的唯一原因。 更重要的目的是让你熟悉一些可能在 neural networks 中 occur 的 problems，以及一种可以帮助 克服这些 problems 的 analysis 方式。从某种意义上说，我们一直在学习如何思考 neural nets。在本章余下的部分，我会简要 介绍其他几种 techniques。这些介绍没有之前的讨论 那么深入，但应该能让你感受到 可用于 neural networks 的 techniques 的多样性。

#### [stochastic gradient descent 的 Variations](http://neuralnetworksanddeeplearning.com/chap3.html#variations_on_stochastic_gradient_descent)

通过 backpropagation 进行的 Stochastic gradient descent，在 处理 MNIST digit classification problem 时一直很有帮助。不过，还有 许多其他用于 optimizing 这个 cost function 的 approaches，而且有时 这些其他 approaches 所提供的 performance 会 superior to mini-batch stochastic gradient descent。在本节中，我会简要介绍两种这样的 approaches，即 Hessian 和 momentum techniques。

**Hessian technique:** 为了开始讨论，先把 neural networks 暂时放在一边会有所帮助。接下来，我们只 consider 这样一个 abstract problem：minimizing 一个 cost function $C$，它 是许多 variables $w = w_1, w_2, \ldots$ 的 function，因此 $C = C(w)$。根据 Taylor's theorem，这个 cost function 可以在 一个 point $w$ 附近 approximated 为 

$$
\begin{array}{rcl} C(w+\Delta w) & = & C(w) + \sum_j \frac{\partial C}{\partial w_j} \Delta w_j \\ & & + \frac{1}{2} \sum_{jk} \Delta w_j \frac{\partial^2 C}{\partial w_j \partial w_k} \Delta w_k + \ldots \end{array}\tag{103}
$$

 我们可以更 compactly 地 rewrite 为 

$$
\begin{array}{rcl} C(w+\Delta w) = C(w) + \nabla C \cdot \Delta w + \frac{1}{2} \Delta w^T H \Delta w + \ldots, \end{array}\tag{104}
$$

 其中 $\nabla C$ 是通常的 gradient vector，而 $H$ 是一个 称为 _Hessian matrix_ 的 matrix，其 $jk$th entry 是 $\partial^2 C / \partial w_j \partial w_k$。Suppose 我们通过 discarding 上面由 $\ldots$ represented 的 higher-order terms 来 approximate $C$， 

$$
\begin{array}{rcl} C(w+\Delta w) \approx C(w) + \nabla C \cdot \Delta w + \frac{1}{2} \Delta w^T H \Delta w. \end{array}\tag{105}
$$

 Using calculus，我们可以 show，right-hand side 的 expression 可以 minimized\* \*严格来说，要使它成为一个 minimum， 而不仅仅是一个 extremum，我们需要 assume 这个 Hessian matrix 是 positive definite。Intuitively，这意味着 function $C$ locally 看起来像一个 valley，而不是 mountain 或 saddle。，方法是 choosing 

$$
\begin{array}{rcl} \Delta w = -H^{-1} \nabla C. \end{array}\tag{106}
$$

 只要 [(105)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn105) 是这个 cost function 的一个好的 approximate expression，那么我们就会预期，从 point $w$ 到 $w+\Delta w = w-H^{-1} \nabla C$ 的 moving 应该会 significantly decrease 这个 cost function。这提示了一种可能用于 minimizing 这个 cost 的 algorithm：

*   Choose 一个 starting point，$w$。

*   Update $w$ 为一个新的 point $w' = w-H^{-1} \nabla C$，其中 Hessian $H$ 和 $\nabla C$ 都是在 $w$ 处 computed 的。

*   Update $w'$ 为一个新的 point $w{'}{'} = w'-H'^{-1} \nabla' C$， 其中 Hessian $H'$ 和 $\nabla' C$ 都是在 $w'$ 处 computed 的。

*   $\ldots$ 实际中，[(105)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn105) 只是一个 approximation，因此 最好 take smaller steps。我们通过 repeatedly changing $w$ 来做到这一点，每次的 amount 为 $\Delta w = -\eta H^{-1} \nabla C$，其中 $\eta$ 被称 为 _learning rate_。

这种用于 minimizing 一个 cost function 的 approach 被称为 _Hessian technique_ 或 _Hessian optimization_。有 theoretical 和 empirical results，showing Hessian methods 相较于 standard gradient descent，能以 fewer steps converge on 一个 minimum。 尤其是，通过 incorporating 这个 cost function 中的 second-order changes 的 information，Hessian approach 就有可能 avoid 许多可能在 gradient descent 中 occur 的 pathologies。此外， backpropagation algorithm 还有一些 versions，可以用它们 来 compute 这个 Hessian。

如果 Hessian optimization 这么好，为什么我们没有在自己的 neural networks 中 using 它呢？遗憾的是，虽然它有许多理想的 properties，但它有一个非常不理想的 property：在实际中 很难 apply。部分 problem 在于 Hessian matrix 的 size 实在太大。Suppose 你有一个包含 $10^7$ 个 weights 和 biases 的 neural network。那么，corresponding Hessian matrix 将 contain $10^7 \times 10^7 = 10^{14}$ 个 entries。这可是很多 entries！而这 使得 computing $H^{-1} \nabla C$ 在实际中极其困难。 不过，这并不意味着了解它没有用。事实 上，gradient descent 有许多 variations，它们的灵感来自 Hessian optimization，但能 avoid 与 overly-large matrices 有关的 problem。让我们来看这样一种 technique，即 momentum-based gradient descent。

**Momentum-based gradient descent:** Intuitively， Hessian optimization 的优势在于，它 incorporates 的不只是 关于 gradient 的 information，还有关于 gradient 如何 changing 的 information。Momentum-based gradient descent 是 based on 类似的 直觉，但 avoids 由 second derivatives 构成的 large matrices。要 理解 momentum technique，请回想我们 [最初的图景](http://neuralnetworksanddeeplearning.com/chap1.html#gradient_descent)中所描绘的 gradient descent，当时我们考虑的是一个滚进山谷的小球。在 那时，我们观察到，尽管叫这个名字，gradient descent 与 小球落到谷底也只是 loosely similar。 momentum technique 从两个方面 modifies gradient descent，使它 与这个 physical picture 更 similar。首先，它 introduces 一个 关于 "velocity" 的 notion，用于我们正试图 optimize 的 parameters。 gradient acts to change 的是 velocity，而非 (directly) "position"， 这与 physical forces change velocity 的方式大致一样，而且只会 indirectly affect position。其次，momentum method introduces 一种 friction term，它往往会 gradually reduce velocity。

我们来给出一个更 precise 的 mathematical description。我们 introduce velocity variables $v = v_1, v_2, \ldots$，每个 corresponding $w_j$ variable 对应一个\* \*在 neural net 中，$w_j$ variables 当然会 包括所有 weights 和 biases。。然后，我们 replace 这个 gradient descent update rule $w \rightarrow w'= w-\eta \nabla C$ by 

$$
\begin{array}{rcll} v & \rightarrow & v' = \mu v - \eta \nabla C &\quad\text{(107)}\\ w & \rightarrow & w' = w+v'. &\quad\text{(108)}\end{array}
$$

 在这些 equations 中，$\mu$ 是一个 hyper-parameter，它 controls 这个 system 中 damping 或 friction 的 amount。要理解这些 equations 的含义，先考虑 $\mu = 1$ 的情况会有帮助，这 corresponds to 没有 friction。在这种情况下， 对这些 equations 的 inspection shows，现在 "force" $\nabla C$ 正在 modifying velocity $v$，而 velocity 正在 controlling $w$ 的 rate of change。Intuitively，我们 build up velocity 的方式是对它 repeatedly adding gradient terms。这意味着，如果 gradient 在几轮 learning 中 都沿着（大致）same direction，我们 就能 build up 朝那个 direction moving 的很大一股势头。例如，想一想， 如果我们正沿 slope 径直向下运动，会发生什么：

![](../raw/media/770e2cccdd1f85b7ba60274cd5fa99e1dfd7ccb9a2f4d7881360313d1e4757b9.png)

每个 step 中，沿 slope 向下的 velocity 都会 gets larger，所以我们会 朝谷底 move 得 more and more quickly。这可以使 momentum technique 比 standard gradient descent work 得 much faster。当然，一个问题是，一旦我们到达 谷底，就会 overshoot。或者，如果 gradient 应当 change rapidly， 那么我们可能会沿 wrong direction moving。这就是 [(107)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn107) 中存在 $\mu$ 这个 hyper-parameter 的原因。我 前面说过，$\mu$ controls 这个 system 中 friction 的 amount； 更 precise 一点，你应该把 $1-\mu$ 看作这个 system 中 friction 的 amount。当 $\mu = 1$ 时，正如我们已经看到的，没有 friction，velocity 是 completely driven by 这个 gradient $\nabla C$。相比之下，当 $\mu = 0$ 时，friction 很大， velocity 无法 build up，而 Equations [(107)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn107) 和 [(108)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn108) reduce to 通常用于 gradient descent 的 equation，$w \rightarrow w'=w-\eta \nabla C$。在实践中，使用 一个 intermediate between $0$ and $1$ 的 $\mu$ value，能让我们获得 能够 build up speed 的大部分好处，同时不会 causing overshooting。我们可以用 held-out validation data 为 $\mu$ choose 这样一个 value，方式与我们 select $\eta$ 和 $\lambda$ 时大致相同。

到现在为止，我一直避免 naming 这个 hyper-parameter $\mu$。原因 是 $\mu$ 的 standard name 选得不好：它被称为 _momentum co-efficient_。这可能令人困惑，因为 $\mu$ 与来自 physics 的 momentum notion 完全不是 same。相反，它是 much more closely related to friction。 不过，momentum co-efficient 这个 term 使用得很广泛，所以我们会 继续使用它。

momentum technique 的一个好处是，几乎不费什么功夫就能 modify 一个 gradient descent 的 implementation，使其 incorporate momentum。我们仍然可以像以前一样，用 backpropagation 来 compute gradients， 并使用 sampling stochastically chosen mini-batches 等想法。这样，我们能获得 Hessian technique 的一些优势， 利用关于 gradient 如何 changing 的 information。但这样做没有那些缺点，而且只需 对我们的 code 做少量 modifications。在实践中，momentum technique 被普遍使用，而且经常 speeds up learning。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_603875)

*   如果我们在 momentum technique 中 used $\mu > 1$，会出什么问题？

*   如果我们在 momentum technique 中 used $\mu < 0$，会出什么问题？

#### [Problem](http://neuralnetworksanddeeplearning.com/chap3.html#problem_713937)

*   Add momentum-based stochastic gradient descent 至 `network2.py`。

**其他用于 minimizing cost function 的 approaches：** 许多其他 用于 minimizing cost function 的 approaches 已经被 developed，而且 对于哪种 approach 最好，还没有普遍共识。随着 你更深入地了解 neural networks，值得进一步研究其他 techniques，理解它们如何 work、各自的优缺点， 以及如何在实践中 apply 它们。我之前提到的一篇 paper\* \*[Efficient BackProp](http://yann.lecun.com/exdb/publis/pdf/lecun-98b.pdf)，作者是 Yann LeCun、Léon Bottou、 Genevieve Orr 和 Klaus-Robert Müller (1998)。 introduces 并 compares 其中几种 techniques，包括 conjugate gradient descent 和 BFGS method（另见与其 closely related 的 limited-memory BFGS method，称为 [L-BFGS](http://en.wikipedia.org/wiki/Limited-memory_BFGS)）。 另一种最近展现出令人期待的 results 的 technique\* \*例如，参见 [关于 initialization 和 momentum 在 deep learning 中的重要性](http://www.cs.toronto.edu/~hinton/absps/momentum.pdf)，作者是 Ilya Sutskever、James Martens、George Dahl 和 Geoffrey Hinton (2012)。 是 Nesterov's accelerated gradient technique，它 improves on momentum technique。不过，对于许多 problems，plain stochastic gradient descent works well，尤其是在 momentum 被 used 时，所以在本书剩下的部分，我们会继续使用 stochastic gradient descent。

#### [artificial neuron 的其他 models](http://neuralnetworksanddeeplearning.com/chap3.html#other_models_of_artificial_neuron)

到现在为止，我们都是用 sigmoid neurons 来 built 我们的 neural networks。在 原则上，用 sigmoid neurons built 的 network 可以 compute 任意 function。不过，在实践中，用其他 model neurons built 的 networks 有时会 outperform sigmoid networks。根据 application，based on 这类 alternate models 的 networks 可能 learn faster， generalize better to test data，或者两者皆能。让我介绍 几个 alternate model neurons，让你了解一些 常用的 variations。

也许 simplest variation 是 tanh (发音为 "tanch") neuron，它 replaces 这个 sigmoid function by 这个 hyperbolic tangent function。一个 tanh neuron 的 input 为 $x$、weight vector 为 $w$、bias 为 $b$ 时，其 output 是 given by 

$$
\begin{array}{rcl} \tanh(w \cdot x+b), \end{array}\tag{109}
$$

 其中，$\tanh$ 当然就是 hyperbolic tangent function。事实 证明，它与 sigmoid neuron 是 very closely related。要 看出这一点，请回想这个 $\tanh$ function 是 defined by 

$$
\begin{array}{rcl} \tanh(z) \equiv \frac{e^z-e^{-z}}{e^z+e^{-z}}. \end{array}\tag{110}
$$

 通过少量 algebra，就可以 easily verified： 

$$
\begin{array}{rcl} \sigma(z) = \frac{1+\tanh(z/2)}{2}, \end{array}\tag{111}
$$

 也就是说，$\tanh$ 只是 sigmoid function 的一个 rescaled version。 我们也能 see graphically，与 sigmoid function 相比，这个 $\tanh$ function has same shape，

![原书插图](../raw/initial-media/chap3-tanh.png)

tanh neurons 与 sigmoid neurons 之间的一个 difference 是， tanh neurons 的 output ranges from -1 to 1，而不是 0 to 1。这意味着， 如果你打算 build 一个 based on tanh neurons 的 network，你可能 需要以稍微 differently 的方式 normalize 你的 outputs（而且，根据 application 的细节，可能还有你的 inputs），相对于 在 sigmoid networks 中的做法而言。

Similar to sigmoid neurons，tanh neurons 的 network 可以，在 原则上，compute 任意 function\* \*对于这个 statement，存在一些 technical caveats，涉及 tanh 和 sigmoid neurons，也涉及 下文讨论的 rectified linear neurons。不过， informally，通常可以把 neural networks 看作 能够 approximate 任意 function to arbitrary accuracy。，这个 function 会 mapping inputs to 这个 range -1 to 1。此外，诸如 backpropagation 和 stochastic gradient descent 这样的想法，都能同样 easily applied 到 tanh neurons 的 network 和 sigmoid neurons 的 network。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap3.html#exercise_589023)

*   Prove Equation [(111)](http://neuralnetworksanddeeplearning.com/chap3.html#eqtn111) 中的这个 identity。

在你的 networks 中，你应该 use 哪种 type 的 neuron，tanh 还是 sigmoid？_A priori_，答案并不明显，这已经是很委婉的说法了！ 不过，有 theoretical arguments 和一些 empirical evidence 可以 suggest，tanh 有时 performs better\* \*例如，请参阅 以下文献： [Efficient BackProp](http://yann.lecun.com/exdb/publis/pdf/lecun-98b.pdf)，作者是 Yann LeCun、Léon Bottou、 Genevieve Orr 和 Klaus-Robert Müller（1998），以及 [Understanding training deep feedforward networks 的 difficulty](http://jmlr.org/proceedings/papers/v9/glorot10a/glorot10a.pdf)，作者是 Xavier Glorot 和 Yoshua Bengio（2010）。。让我简要介绍一下 支持 tanh neurons 的其中一个 theoretical arguments 的思路。Suppose 我们正在 using sigmoid neurons，因此我们的 network 中所有 activations 都是 positive。让我们 consider 那些 weights $w^{l+1}_{jk}$，它们 input 到 $l+1$th layer 中的 $j$th neuron。backpropagation 的 rules（见 [这里](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4)）告诉我们，associated gradient 将是 $a^l_k \delta^{l+1}_j$。由于这些 activations 是 positive， 这个 gradient 的 sign 会 same as $\delta^{l+1}_j$ 的 sign。这意味着，如果 $\delta^{l+1}_j$ 是 positive，那么_所有_ weights $w^{l+1}_{jk}$ 都会 decrease， 发生在 gradient descent 期间；而如果 $\delta^{l+1}_j$ 是 negative，那么 _所有_ weights $w^{l+1}_{jk}$ 都会 increase，发生在 gradient descent 期间。换句话说，通向同一个 neuron 的所有 weights 都必须要么 increase together，要么 decrease together。这是个问题，因为一些 weights 可能需要 increase，而其他的需要 decrease。 只有当一些 input activations 具有不同的 signs 时，这才可能发生。这 suggests 用一个 activation function replacing 这个 sigmoid， 例如 $\tanh$，它 allows positive 和 negative 两种 activations。 事实上，由于 $\tanh$ 是 symmetric about zero，$\tanh(-z) = -\tanh(z)$，我们甚至可以预期，粗略地说， hidden layers 中的 activations 会在 positive 和 negative 之间 equally balanced。这将有助于确保 weight updates 不会存在偏向某一个方向的 systematic bias。

我们应该多认真地看待这个 argument？虽然这个 argument 是 suggestive，但它只是一个 heuristic，并不是 tanh neurons outperform sigmoid neurons 的 rigorous proof。也许 sigmoid neuron 还有其他 properties， 能够 compensate for 这个问题？事实上，对于许多 tasks，tanh 被 found empirically 只 provide small 或没有 相对于 sigmoid neurons 的 improvement in performance。遗憾的是，我们 还没有严格明确的 rules，能让我们知道哪些 neuron types 会 learn fastest，或者能针对某个特定 application 给出 best generalization performance。

sigmoid neuron 的另一种 variation 是 _rectified linear neuron_，或称 _rectified linear unit_。一个 rectified linear unit 的 input 为 $x$、weight vector 为 $w$、bias 为 $b$ 时，其 output 是 given by 

$$
\begin{array}{rcl} \max(0, w \cdot x+b). \end{array}\tag{112}
$$

 Graphically，这个 rectifying function $\max(0, z)$ 看起来如下：

![原书插图](../raw/initial-media/chap3-relu.png)

显然，这些 neurons 与 sigmoid 和 tanh neurons 都相当不同。不过，与 sigmoid 和 tanh neurons 一样，rectified linear units 可以被 used 来 compute 任何 function，而且它们可以被 trained using backpropagation 和 stochastic gradient descent 等思路。

什么时候你应该 use rectified linear units，而不是 sigmoid 或 tanh neurons？近期一些关于 image recognition 的 work\* \*例如，请参阅 以下文献： [哪种 是用于 Object Recognition 的 Best Multi-Stage Architecture？](http://yann.lecun.com/exdb/publis/pdf/jarrett-iccv-09.pdf)，作者是 Kevin Jarrett、Koray Kavukcuoglu、Marc'Aurelio Ranzato 和 Yann LeCun（2009）， [Deep Sparse Rectiﬁer Neural Networks](http://www.jmlr.org/proceedings/papers/v15/glorot11a.html)，作者是 Xavier Glorot、Antoine Bordes 和 Yoshua Bengio（2011），以及 [ImageNet Classification，使用 Deep Convolutional Neural Networks](https://papers.nips.cc/paper/4824-imagenet-classification-with-deep-convolutional-neural-networks.pdf)，作者是 Alex Krizhevsky、Ilya Sutskever 和 Geoffrey Hinton（2012）。请注意， 这些 papers 补充了重要细节，说明如何 set up output layer、cost function 和 regularization，所涉及的是 using rectified linear units 的 networks。在这段简短介绍中，我略过了所有这些细节。 这些 papers 还更详细地讨论了 using rectified linear units 的 benefits 和 drawbacks。另一篇很有启发性的 paper 是 [Rectified Linear Units Improve Restricted Boltzmann Machines](https://www.cs.toronto.edu/~hinton/absps/reluICML.pdf)，作者是 Vinod Nair 和 Geoffrey Hinton（2010），它 demonstrates，在一种略有不同的 neural networks 的 approach 中，using rectified linear units 的 benefits。 已经 found，在 network 的很大一部分中 using rectified linear units 有 considerable benefit。不过，与 tanh neurons 一样， 我们还没有真正深入理解，究竟在什么时候 rectified linear units 是 preferable，以及为什么。为了让你 了解其中一些问题，请回想 sigmoid neurons 会 stop learning，当它们 saturate 时，也就是它们的 output near $0$ 或 $1$ 时。正如我们在本章反复看到的，问题在于 $\sigma'$ terms 会 reduce 这个 gradient，而这会 slows down learning。Tanh neurons 在它们 saturate 时也有类似的问题。相比之下，increasing 一个 rectified linear unit 的 weighted input 绝不会 cause 它 saturate，因此也就没有 corresponding learning slowdown。另一方面，当一个 rectified linear unit 的 weighted input 是 negative 时，gradient vanishes， 因此这个 neuron 就 stops learning entirely。这只是众多问题中的两个， 这些问题使得理解什么时候以及为什么 rectified linear units 会比 sigmoid 或 tanh neurons perform better 成为一件 non-trivial 的事。

我在这里描绘了一幅充满不确定性的图景，强调我们 还没有一个坚实的 theory，说明 activation functions 应该如何被 chosen。 事实上，这个问题甚至比我描述的还难，因为 possible activation functions 有 infinitely many。对于任何 given problem，哪种是 best？ 哪种会 result in 一个 learns fastest 的 network？哪种会给出 highest test accuracies？让我惊讶的是， 针对这些问题，真正深入且 systematic 的 investigation 竟然如此之少。 理想情况下，我们会有一个 theory，详细告诉我们 如何 choose（或许还能 modify-on-the-fly）我们的 activation functions。另一方面，我们也不该让缺乏完整 theory 这件事阻碍我们！我们手上已经有强大的 tools，而且可以 借助这些 tools 取得很多进展。在本书的其余部分， 我会继续 use sigmoid neurons 作为我们的首选 neuron，因为 它们很强大，并且能为 neural nets 的 core ideas 提供具体的例子。 但请记住，这些相同的 ideas 也可以被 applied 于其他 types 的 neuron，而且 这样做有时会有优势。

#### [关于 neural networks 中的故事](http://neuralnetworksanddeeplearning.com/chap3.html#on_stories_in_neural_networks)

> _**Question:** 你如何 着手 utilizing 和 researching 那些 machine learning techniques，它们 几乎完全是 supported empirically，而非 mathematically？此外，你注意到在什么情况下，其中一些 techniques 会 fail？_

**Answer:** 你必须认识到，我们的 theoretical tools 非常 weak。有时，我们会有良好的 mathematical intuitions， 能解释为什么某个特定 technique 应该 work。有时，我们的 intuition 最终却是 wrong \[...\] 问题就变成：我的 method 在这个特定 problem 上 work 得有多 well，以及那些 它能 works well 的 problems 所组成的 set 有多 large。

\- [Question 和 answer](http://www.reddit.com/r/MachineLearning/comments/25lnbt/ama_yann_lecun/chivdv7)：与 neural networks researcher Yann LeCun

有一次，在参加一个关于 foundations of quantum mechanics 的会议时， 我注意到一种在我看来非常奇怪的说话习惯：报告 结束后，听众的提问常常以“我很赞同 你的观点，但是 \[...\]”开头。Quantum foundations 并不是我平时研究的领域，而我之所以注意到这种提问方式， 是因为在其他 scientific conferences 上，我很少甚至从未听到 提问者表达对 报告者观点的赞同。当时，我觉得这种提问 如此普遍，说明 quantum foundations 几乎没有取得真正的进展，大家只是在原地打转。后来，我 意识到这个判断太苛刻了。报告者们正在努力应对 人类头脑曾面对过的一些最困难的 problems。 进展当然会缓慢！但听听 大家的思考有了什么新动向，仍然有价值，即使他们并不总有 无可争议的新进展可以报告。

你可能已经注意到，本书中也有一种类似“我很赞同 \[...\]”的口头习惯。为了解释我们看到的情况，我经常 借助“Heuristically，\[...\]”或“Roughly speaking， \[...\]”这样的说法，然后讲一个故事，解释某种 phenomenon。 这些故事是 plausible，但我给出的 empirical evidence 往往相当薄弱。如果你浏览 research literature，就会发现，许多关于 neural nets 的 research papers 中 也有类似风格的故事，而且 supporting evidence 往往很薄弱。我们应该如何看待这些故事？

在 science 的许多领域——尤其是那些研究 simple phenomena 的领域——可以 obtain 非常 solid、非常 reliable 的 evidence，来支持相当 general 的 hypotheses。但在 neural networks 中， 有大量 parameters 和 hyper-parameters，而且它们之间有 extremely complex interactions。在如此 extraordinarily complex 的 systems 中，要 establish reliable general statements 极其困难。以其 full generality 来 Understanding neural networks， 是一个像 quantum foundations 一样、考验 人类心智极限的 problem。相反，我们往往只能借助支持或反对 某个 general statement 的少数 specific instances 的 evidence。 因此，当新的 evidence 出现时，这些 statements 有时后来就需要被 modified 或 abandoned。

看待这种情况的一种方式是：任何关于 neural networks 的 heuristic 故事都隐含着一个挑战。例如， 看看我[先前引用 过](http://neuralnetworksanddeeplearning.com/chap3.html#dropout_explanation)的这个 statement，它 explaining 为什么 dropout works\* \*出自 [ImageNet Classification with Deep Convolutional Neural Networks](https://papers.nips.cc/paper/4824-imagenet-classification-with-deep-convolutional-neural-networks.pdf)，作者为 Alex Krizhevsky、Ilya Sutskever 和 Geoffrey Hinton (2012)。：“这种 technique reduces complex co-adaptations of neurons，因为一个 neuron 不能 rely on 其他特定 neurons 的 presence。因此，它 被迫 learn more robust features，这些 features 在 与其他 neurons 的许多不同 random subsets 一起使用时是 useful 的。” 这是一个内容丰富、发人深省的 statement，人们完全可以 build 一个富有成果的 research program，专门围绕 unpacking 这个 statement，弄清楚 其中哪些是 true，哪些是 false，哪些需要 variation 和 refinement。确实，如今已有一小批 researchers 在 investigating dropout（以及许多 variations），试图 understand 它如何 works，以及它的 limits 是什么。我们讨论过的许多 heuristics 也都是如此。每个 heuristic 不仅仅是一个 （potential）explanation，也是一个让人更详细地 investigate 和 understand 的挑战。

当然，任何一个人都没有时间深入 investigate 所有 这些 heuristic explanations。neural networks 的 researchers 群体要 develop 一种 真正 powerful、evidence-based 的 theory，来解释 neural networks 如何 learn， 还需要数十年（甚至更久）。这是否意味着，你应该因为 heuristic explanations 是 unrigorous， 而且不够 evidence-based，就 reject 它们？不！事实上，我们需要这样的 heuristics 来启发和引导我们的思考。这就像伟大的 探索时代：早期的探索者有时依据在重要方面存在错误的信念进行探索（并有了新的 发现）。后来，随着我们逐渐充实对 geography 的 知识，那些错误得到了纠正。当你对某件事 understand 的程度很低时——就像 探索者当时 understood geography，以及我们如今 understand neural nets 那样——大胆探索比在思考的每一步都做到 rigorously correct 更重要。因此，你应该 把这些故事看作思考 neural nets 的有用指南，同时对这些 故事的 limitations 保持清醒的认识，并仔细留意任何特定 line of reasoning 的 evidence 究竟有多 strong。 换个说法，我们需要好的 故事来帮助激励和启发我们，也需要 rigorous in-depth investigation 来揭示事情真正的 facts。
