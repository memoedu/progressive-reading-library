# Using neural nets to recognize handwritten digits

[原课页](http://neuralnetworksanddeeplearning.com/chap1.html)

human visual system 是世界奇观之一。 请看 下面这个 handwritten digits 的 sequence：

![](../raw/media/7cd50939daad8e476cdba5a0616f0ce81e8e53eaec89baeab03e3f019ad26305.png)

大多数人都 effortlessly recognize 那些 digits 为 504192。 那种轻松 其实具有迷惑性。 在我们 brain 的每个 hemisphere 中，人类都有一个 primary visual cortex，也称为 V1，其中 containing 140 million neurons，它们之间有 tens of billions 个 connections。 然而，human vision involves 的不仅是 V1，还有一整套 visual cortices - V2、 V3、V4 和 V5 - 它们在进行 progressively more complex image processing。 我们脑中带着一台 supercomputer，它由 evolution 在 hundreds of millions of years 中得到 tuned，并且 superbly adapted，能够 understand 这个 visual world。 Recognizing handwritten digits 并不容易。 实际上，我们 人类极其擅长 making sense of 我们的 eyes 所 show 给我们的东西。 但几乎所有这些 work 都是 unconsciously 完成的。 因此 我们通常不会意识到，我们的 visual systems 所 solve 的 problem 有多难。

如果你尝试 write 一个 computer program 来 recognize 像上面那样的 digits，visual pattern recognition 的难度就会变得明显。 我们自己做起来似乎很容易的事情，突然变得 极其困难。 关于我们如何 recognize shapes 的简单直觉 - “一个 9 has 一个位于 top 的 loop，以及一个位于 bottom right 的 vertical stroke” - 要 express algorithmically 却并不那么简单。 当你尝试 make 这样的 rules precise 时，很快就会陷入 由 exceptions、caveats 和 special cases 构成的泥潭。 这似乎 毫无希望。

Neural networks 以另一种方式 approach 这个 problem。 这个想法是 take 大量 handwritten digits，它们称为 training examples，

![](../raw/media/ac92ee0ca3ee9d5179778cf9a409113f5a284a2d6b50295ef357a10920f20c8c.png)

然后 develop 一个能够 learn from 那些 training examples 的 system。 换句话说，这个 neural network uses 这些 examples 来 automatically infer 用于 recognizing handwritten digits 的 rules。 此外，通过 increasing training examples 的 number，这个 network 就能够更多地 learn 关于 handwriting 的内容，从而 improve 它的 accuracy。 所以，虽然我在上面只展示了 100 个 training digits，也许我们可以 通过使用 thousands，甚至 millions 或 billions 个 training examples，来 build 一个 better handwriting recognizer。

本章我们会 write 一个 computer program，implementing 一个 neural network，它 learns 去 recognize handwritten digits。 这个 program 只有 74 lines long，而且不 uses 任何特殊的 neural network libraries。 但 这个短小的 program 能够 recognize digits，其 accuracy 为 over 96 percent，而且无需 human intervention。 此外，在后面的章节中 我们会 develop 一些想法，它们可以 improve accuracy 到 over 99 percent。 事实 上，如今 best commercial neural networks 已经十分出色，因此它们 已被 banks used 来 process cheques，也被 post offices 用来 recognize addresses。

我们关注 handwriting recognition，是因为它是一个出色的 prototype problem，适合用来了解 neural networks 的一般情况。 作为一个 prototype，它恰到好处：它具有挑战性 - recognize handwritten digits 可不是一件 小事 - 但它又没有困难到 require 一个 extremely complicated solution，或海量的 computational power。 此外，它也是 develop 更 advanced techniques 的好途径，例如 deep learning。 因此，在整本 书中，我们会反复回到 handwriting recognition 这个 problem。 在本书后面的部分，我们会讨论这些想法如何 applied 于 computer vision 中的其他 problems，以及 speech、 natural language processing 和其他 domains。

当然，如果本章的目的只是 write 一个 computer program 来 recognize handwritten digits，那么本章就会 短得多！ 不过，在此过程中，我们会 develop 许多关于 neural networks 的关键想法，包括 artificial neuron 的两个重要 types （perceptron 和 sigmoid neuron），以及 neural networks 的 standard learning algorithm，也就是 stochastic gradient descent。 在整个过程中，我着重解释事情_为什么_会以这样的方式 进行，并培养你对 neural networks 的 intuition。 这 需要比仅仅介绍其中的 basic mechanics 更长的讨论，但为了让你获得更深入的 理解，这是值得的。 收获之一是，到本 章结束时，我们就能够理解 deep learning 是什么，以及 它为什么重要。

### [Perceptrons](http://neuralnetworksanddeeplearning.com/chap1.html#perceptrons)

什么是 neural network？ 首先，我会解释一种 artificial neuron，称为 _perceptron_。 Perceptrons 是由 scientist [developed](http://books.google.ca/books/about/Principles_of_neurodynamics.html?id=7FhRAAAAMAAJ) 的，时间是在 1950s 和 1960s，这位 scientist 是 [Frank Rosenblatt](http://en.wikipedia.org/wiki/Frank_Rosenblatt)，其灵感来自更早的 [work](http://scholar.google.ca/scholar?cluster=4035975255085082870)， 由 [Warren McCulloch](http://en.wikipedia.org/wiki/Warren_McCulloch) 和 [Walter Pitts](http://en.wikipedia.org/wiki/Walter_Pitts) 完成。 如今，更常见的是使用 artificial neurons 的其他 models - 在本书以及许多现代关于 neural networks 的 work 中，主要 used 的 neuron model 称为 _sigmoid neuron_。 我们很快就会讲到 sigmoid neurons。 不过，为了 理解 sigmoid neurons 为什么这样 defined， 值得先花些时间理解 perceptrons。

那么，perceptrons 如何 work 呢？ 一个 perceptron takes 若干 binary inputs， $x_1, x_2, \ldots$，并 produces 一个 single binary output：

![](../raw/media/b66609b1d94084954db91ca9f9c2081fd1fad3de2d32fe457ab37ed2e072f514.png)

在所展示的例子中，这个 perceptron has three inputs，$x_1, x_2, x_3$。 一般来说，它也可以有 more or fewer inputs。 Rosenblatt proposed 一个 simple rule 来 compute 这个 output。 他 introduced _weights_，$w_1,w_2,\ldots$，它们是 real numbers， expressing 各个 inputs 对 output 的 importance。 这个 neuron 的 output（$0$ 或 $1$）是 determined by 以下情况：weighted sum $\sum_j w_j x_j$ 是 less than 还是 greater than 某个 _threshold value_。 与 weights 一样，这个 threshold 是一个 real number，也是这个 neuron 的一个 parameter。 用 more precise algebraic terms 来说： 

$$
\begin{array}{rcl} \text{output} & = & \left\{ \begin{array}{ll} 0 & \text{if } \sum_j w_j x_j \leq \text{ threshold} \\ 1 & \text{if } \sum_j w_j x_j > \text{ threshold} \end{array} \right. \end{array}\tag{1}
$$

 这就是 perceptron 如何 works 的全部内容！

这就是 basic mathematical model。 你可以这样看待这个 perceptron：它是一个通过 weighing up evidence 来 makes decisions 的 device。 让我举个例子。 这个例子不太现实， 但很容易理解，而且我们很快就会讲到更现实的 例子。 假设周末快到了，你听说 你所在的城市将举办奶酪节。 你喜欢奶酪， 正在考虑要不要去参加这个节日。 你 可能会权衡三个因素来作出决定：

1.  天气好吗？
2.  你的男朋友或女朋友想陪你一起去吗？
3.  节日举办地点靠近公共交通吗？(你没有车)。

我们可以用相应的 binary variables 来 represent 这三个因素 $x_1, x_2$, 以及 $x_3$. 比如，我们会有 $x_1 = 1$ 如果 天气好，以及 $x_1 = 0$ 如果天气不好。 同样， $x_2 = 1$ 如果你的男朋友或女朋友想去，并且 $x_2 = 0$ 如果 不想去。 对于下面这些，也同样如此：$x_3$ 和公共交通。

现在，假设你特别喜欢奶酪，喜欢到即使你的男朋友或女朋友 不感兴趣，而且去这个节日的交通很不方便，你也愿意 去。不过，也许你 非常讨厌坏天气，所以只要天气不好，你就绝不会去 这个节日。你可以用 perceptrons 来 model 这种 decision-making。一种方法是为天气 choose 一个 weight $w_1 = 6$ ，并为其他 conditions choose $w_2 = 2$ 和 $w_3 = 2$。 $w_1$ 的 larger value indicates，天气对你非常重要， 远比你的男朋友或女朋友是否和你一起去，或者 公共交通是否方便重要。最后，假设你为这个 perceptron choose 一个 值为 $5$ 的 threshold。有了这些选择，这个 perceptron 就 implements 所需的 decision-making model，在天气好时 outputting $1$，在天气不好时 outputting $0$。 无论你的男朋友或女朋友是否想去，或者 附近是否有公共交通，都不会影响这个 output。

通过 varying 这些 weights 和这个 threshold，我们可以得到不同的 models 来描述 decision-making。例如，假设我们改为 chose 一个 threshold ，其值为 $3$。那么，这个 perceptron 就会 decide，只要天气好，你就应该去 这个节日，_or_ 当这个 节日附近有公共交通 _and_ 你的男朋友或 女朋友愿意和你一起去时，你也应该去。换句话说，这就会是一个 不同的 decision-making 的 model。Dropping 这个 threshold 意味着 你更愿意去这个节日。

显然，这个 perceptron 并不是 human decision-making 的 complete model！不过，这个 example 所 illustrates 的是，一个 perceptron 如何 能够 weigh up 不同种类的 evidence，以便 make decisions。 而且，一个由 perceptrons 构成的 complex network 能够 make 相当 subtle decisions，这应该显得很合理：

![](../raw/media/a756911fe6f05fbb9f48e073747331704ab896e80470a5c46ea262e86a013469.png)

在这个 network 中，perceptrons 的 first column——我们将称之为 perceptrons 的 first _layer_——正在 making three 非常 simple 的 decisions，方式是 weighing 这些 input evidence。那么， second layer 中的 perceptrons 呢？其中的每个 perceptron 都在 making a decision， 方式是 weighing up 来自 first layer 的 decision-making 的 results。 这样，second layer 中的一个 perceptron 就能 make a decision，其 level 比 first layer 中的 perceptrons 更 complex，也更 abstract。而 third layer 中的 perceptron 甚至可以 make 更 complex 的 decisions。 这样，一个由 perceptrons 构成的 many-layer network 就能进行 sophisticated decision making。

顺便说一下，我在 defined perceptrons 时说过，一个 perceptron 只有一个 single output。在上面的 network 中，这些 perceptrons 看起来像是 有 multiple outputs。事实上，它们仍然是 single output。 这些 multiple output arrows 只是一种方便的表示方式，用于 indicating， 一个 perceptron 的 output 正被用作其他几个 perceptrons 的 input。这比 drawing 一条 single output line 然后让它 splits 更简便。

我们来 simplify 我们 describe perceptrons 的方式。这个 condition $\sum_j w_j x_j > \text{threshold}$ 很繁琐，我们可以做 two notational changes 来 simplify 它。 第一个改动是 write $\sum_j w_j x_j$ 为一个 dot product，即 $w \cdot x \equiv \sum_j w_j x_j$， 其中 $w$ 和 $x$ 是 vectors，它们的 components 分别是 weights 和 inputs。第二个改动是 move 这个 threshold 到 这个 inequality 的另一侧，并 replace 它为所谓的 这个 perceptron 的 _bias_，即 $b \equiv -\text{threshold}$。使用 bias 而不是 threshold 后，这个 perceptron rule 可以被 rewritten： 

$$
\begin{array}{rcl} \text{output} = \left\{ \begin{array}{ll} 0 & \text{if } w\cdot x + b \leq 0 \\ 1 & \text{if } w\cdot x + b > 0 \end{array} \right. \end{array}\tag{2}
$$

 你可以把 bias 看作一个 measure，用来衡量让这个 perceptron output 一个 $1$ 有多容易。或者用更偏 biological 的说法， bias 是一个 measure，用来衡量让这个 perceptron _fire_ 有多容易。对于一个 bias 非常 big 的 perceptron，让它 output 一个 $1$ 极其容易。但是，如果 bias 非常 negative，那么让这个 perceptron output 一个 $1$ 就很难。 显然，introducing 这个 bias 只是我们 describe perceptrons 的方式上的一个小改动，但我们稍后会看到，它会 leads to 更多的 notational simplifications。因此，在本书剩下的 部分，我们不会使用 threshold，而会一直使用 bias。

我已经 described perceptrons 为一种通过 weighing evidence 来 make decisions 的 method。perceptrons 的另一种用途是 compute 那些 我们通常认为 underlying computation 的 elementary logical functions，例如 `AND`、`OR` 和 `NAND` 这些 functions。例如，假设我们有一个带有 two inputs 的 perceptron，每个 input 的 weight 都是 $-2$，而 overall bias 为 $3$。下面是我们的 perceptron：

![](../raw/media/84f349e9483a11891ee88a85b7623bf9573d369ccc14cab29d30b3f2e9a2b934.png)

于是我们看到，input $00$ produces output $1$，因为 $(-2)*0+(-2)*0+3 = 3$ 是 positive。这里，我 introduced 了 $*$ symbol，以便 make 这些 multiplications explicit。Similar calculations show，inputs $01$ 和 $10$ produce output $1$。但 input $11$ produces output $0$，因为 $(-2)*1+(-2)*1+3 = -1$ 是 negative。 因此，我们的 perceptron implements 一个 `NAND` gate！

这个 `NAND` example shows，我们可以用 perceptrons 来 compute simple logical functions。 事实上，我们可以用 由 perceptrons 构成的 networks 来 compute _任何_ logical function。 原因是，`NAND` gate 对于 computation 是 universal，也就是说，我们可以用 `NAND` gates 来 build 任何 computation。例如，我们可以用 `NAND` gates 来 build 一个 circuit，它 adds two bits，即 $x_1$ 和 $x_2$。这 requires computing 这个 bitwise sum，即 $x_1 \oplus x_2$，以及一个 carry bit， 当 $x_1$ 和 $x_2$ 都是 $1$ 时，这个 carry bit 会被 set to $1$，也就是说，这个 carry bit 就是 bitwise product $x_1 x_2$：

![](../raw/media/a31cb39950cb06fb2a55cd82760a70c5ec50839f585c836fcfa5f5d8849ffc01.png)

要得到一个由 perceptrons 构成的 equivalent network，我们 replace 所有的 `NAND` gates 为带有 two inputs 的 perceptrons，每个 input 的 weight 都是 $-2$，而 overall bias 为 $3$。下面是得到的 network。请注意， 我稍微 moved 了那个 corresponding to 右下方 `NAND` gate 的 perceptron，只是为了更容易 draw 这些 arrows 在 diagram 上：

![](../raw/media/936ec032b8b4d4011ae9454bc315225db8bd7aeded077fb065bd734cb10df125.png)

这个由 perceptrons 构成的 network 有一个值得注意的方面，就是 leftmost perceptron 的 output 被两次用作 bottommost perceptron 的 input。我在 defined 这个 perceptron model 时，并没有说过 是否允许这种 double-output-to-the-same-place。事实上， 这并不太重要。如果我们不想允许这种情况， 那么可以直接 merge 这 two lines 为 single connection，其 weight 为 -4，而不是 two connections 各带有 -2 weights。（如果你觉得这并不明显，应该停下来，亲自 prove 这两者是 equivalent 的。）做出这个改动后，network 如下，其中所有未标记的 weights 都 equal to -2，所有 biases 都 equal to 3，还有一个 single weight 为 -4，如图所示：

![](../raw/media/edb09056ba96bca81043cd8853043c5f59f07598502d636ea96b472d74e5ad57.png)

到目前为止，我一直在 drawing 像 $x_1$ 和 $x_2$ 这样的 inputs，作为 variables 在这个由 perceptrons 构成的 network 的左侧 floating。事实上， 通常会 draw 一个额外的 perceptrons 的 layer——即 _input layer_——来 encode 这些 inputs：

![](../raw/media/3b86848e146158c84d8d2a0cc297c7795506df88b49b69fe51c1d6429ed24d23.png)

这种 input perceptrons 的 notation，其中有一个 output，但 没有 inputs，

![](../raw/media/a3a79e54c42844b664e158ae27b9075b840143b1129285e517ba1a110ec42ea7.png)

是一种 shorthand。它实际上并不表示一个没有 inputs 的 perceptron。 为了理解这一点，假设我们确实有一个没有 inputs 的 perceptron。那么 weighted sum $\sum_j w_j x_j$ 就会始终是 zero，因此这个 perceptron 会在 $b > 0$ 时 output $1$，在 $b \leq 0$ 时 output $0$。也就 是说，这个 perceptron 只会 output 一个 fixed value，而不是所需的 value（在上面的 example 中是 $x_1$）。更合适的理解是， 这些 input perceptrons 实际上根本不是 perceptrons，而是 一些 special units，它们只是被 defined 为 output 所需的 values， 即 $x_1, x_2,\ldots$。

这个 adder example demonstrates，一个由 perceptrons 构成的 network 如何能够 被用来 simulate 一个 containing 许多 `NAND` gates 的 circuit。而且， 因为 `NAND` gates 对于 computation 是 universal，所以 follows， perceptrons 对于 computation 也同样是 universal。

perceptrons 的 computational universality 同时 让人安心，也让人失望。让人安心，是因为它告诉我们， 由 perceptrons 构成的 networks 可以和任何其他 computing device 一样 powerful。但它也让人失望，因为这让人觉得， perceptrons 只不过是一种新类型的 `NAND` gate。 这可算不上什么大新闻！

不过，情况比这种看法所暗示的更好。事实 证明，我们可以 devise _learning algorithms_，它们能够 automatically tune 一个由 artificial neurons 构成的 network 的 weights 和 biases。这种 tuning 是对 external stimuli 的响应，不需要 programmer 的 direct intervention。这些 learning algorithms 使 我们能够以一种与 conventional logic gates radically different 的方式使用 artificial neurons。 我们的 neural networks 无需 explicitly laying out 一个由 `NAND` 和其他 gates 构成的 circuit， 就能直接 learn 来 solve problems，有时对于这些 problems，要 directly design 一个 conventional circuit 会极其 difficult。

### [Sigmoid neurons](http://neuralnetworksanddeeplearning.com/chap1.html#sigmoid_neurons)

Learning algorithms 听起来很棒。但是，我们如何为一个 neural network devise 这样的 algorithms 呢？假设我们有一个由 perceptrons 构成的 network，希望用它来 learn，从而 solve 某个 problem。例如， 这个 network 的 inputs 可能来自一个 digit 的 scanned, handwritten image 中的 raw pixel data。而且，我们希望这个 network learn weights 和 biases，使这个 network 的 output 能 correctly classifies 这个 digit。为了看看 learning 可能如何 work，假设我们在这个 network 中的某个 weight（或 bias）上 make 一个 small change。我们希望， 这个 weight 上的 small change 能 cause 这个 network 的 output 仅出现一个 small corresponding change。正如我们马上会看到的，这个 property 会 make learning possible。Schematically， 下面就是我们想要的效果（显然，这个 network 太 simple，无法 do handwriting recognition！）：

![](../raw/media/092a7901a933fac9899b221a833e66072bc717fd9ce0569158aa8db7921d42fd.png)

如果一个 weight（或 bias）的一次 small change 确实只 causes output 的一次 small change，那么我们就能利用这一事实来 modify weights 和 biases，使我们的 network 更按照我们 希望的方式 behave。例如，假设 network 正在 mistakenly classifying 一个 image as "8"，而它本应是 "9"。我们可以弄清如何 在 weights 和 biases 上 make 一次 small change，从而使 network gets 稍微 closer to classifying 这个 image as "9"。然后我们会 repeat 这一过程，反复 changing weights 和 biases，以 produce better and better output。这个 network 就会在 learning。

问题在于，我们的 network contains perceptrons 时，发生的并非如此。事实上，network 中任何 一个 perceptron 的 weights 或 bias 的一次 small change，有时可能 cause 那个 perceptron 的 output completely flip，比如从 $0$ 到 $1$。那次 flip 随后可能 cause network 其余部分的 behaviour 以某种很 complicated 的方式 completely change。因此，尽管你的 "9" 现在可能已经 classified correctly，但 network 在其他所有 images 上的 behaviour 很可能已经以某种 hard-to-control 的方式 completely changed。 这使我们很难看出如何 gradually modify weights 和 biases，使 network gets closer to 所期望的 behaviour。也许存在某种巧妙的方法来绕过这个 问题。但如何让一个由 perceptrons 组成的 network learn，并不是立刻显而易见的。

我们可以通过 introducing 一种新的 artificial neuron 来克服这个问题，它叫作 _sigmoid_ neuron。 Sigmoid neurons 是 similar to perceptrons，但经过 modified，使它们的 weights 和 bias 的 small changes 只 cause 它们的 output 的一次 small change。正是这一关键事实，使由 sigmoid neurons 组成的 network 能够 learn。

好，让我介绍一下 sigmoid neuron。我们会 depict sigmoid neurons，方式与我们 depicted perceptrons 时相同：

![](../raw/media/0cea8d6a959a319f30a25ad9a05255ab368114a2d97ed2459eb645a3f7378d91.png)

就像一个 perceptron 一样，sigmoid neuron 有 inputs，$x_1, x_2, \ldots$。但这些 inputs 不必只是 $0$ 或 $1$，还可以 take on 任何 _between_ $0$ and $1$ 的 values。因此，例如， $0.638\ldots$ 是一个 sigmoid neuron 的 valid input。同样，就像一个 perceptron 一样，sigmoid neuron 对每个 input 都有 weights，$w_1, w_2, \ldots$，还有一个 overall bias，$b$。但 output 不是 $0$ 或 $1$。 而是 $\sigma(w \cdot x+b)$，其中 $\sigma$ 叫作 _sigmoid function_\* \*顺便说一下，$\sigma$ 有时 叫作 _logistic function_，而这个 新的 neurons class 叫作 _logistic neurons_。记住这套 terminology 很有用，因为很多 从事 neural nets 工作的人都使用这些 terms。不过，我们会继续使用 sigmoid terminology。，并且它被 defined by： 

$$
\begin{array}{rcl} \sigma(z) \equiv \frac{1}{1+e^{-z}}. \end{array}\tag{3}
$$

 更明确地说，一个 sigmoid neuron 的 output， 在 inputs 为 $x_1,x_2,\ldots$、weights 为 $w_1,w_2,\ldots$、bias 为 $b$ 时，是 

$$
\begin{array}{rcl} \frac{1}{1+\exp(-\sum_j w_j x_j-b)}. \end{array}\tag{4}
$$

乍一看，sigmoid neurons 似乎很 different to perceptrons。 如果你还不熟悉 sigmoid function 的 algebraic form，它可能显得晦涩而 令人望而生畏。事实上， perceptrons 和 sigmoid neurons 之间有很多 similarities，而 事实证明，sigmoid function 的 algebraic form 更像是一个 technical detail，而非理解上的真正障碍。

为了理解与 perceptron model 的 similarity，假设 $z \equiv w \cdot x + b$ 是一个 large positive number。那么 $e^{-z} \approx 0$，所以 $\sigma(z) \approx 1$。换句话说，当 $z = w \cdot x+b$ 是 large 且 positive 时，sigmoid neuron 的 output 是 approximately $1$，就像 perceptron 的情况一样。 另一方面，假设 $z = w \cdot x+b$ 是 very negative。 那么 $e^{-z} \rightarrow \infty$，并且 $\sigma(z) \approx 0$。因此，当 $z = w \cdot x +b$ 是 very negative 时，sigmoid neuron 的 behaviour 也 closely approximates 一个 perceptron。只有当 $w \cdot x+b$ 是 modest size 时，才会有很大的 deviation from perceptron model。

那么 $\sigma$ 的 algebraic form 呢？我们该如何理解 它？事实上，$\sigma$ 的 exact form 并没有那么重要 - 真正重要的是 function 被 plotted 时的 shape。下面就是这个 shape：

![原书插图](../raw/initial-media/chap1-sigmoid_graph.png)

这个 shape 是一个 step function 的 smoothed out 版本：

![原书插图](../raw/initial-media/chap1-step_graph.png)

如果 $\sigma$ 实际上是一个 step function，那么 sigmoid neuron 就会_是_一个 perceptron，因为 output 会是 $1$ 或 $0$， 取决于 $w\cdot x+b$ 是 positive 还是 negative\* \*实际上，当 $w \cdot x +b = 0$ 时，perceptron outputs $0$，而 step function outputs $1$。所以，严格 来说，我们需要在那一个 point modify 这个 step function。 不过，你明白这个意思。。通过使用实际的 $\sigma$ function，我们 就会得到一个 smoothed out perceptron，正如上文已经暗示的那样。的确， 关键在于 $\sigma$ function 的 smoothness， 而不是它的详细 form。$\sigma$ 的 smoothness 意味着，weights 的 small changes $\Delta w_j$ 和 bias 的 small changes $\Delta b$ 会 produce neuron 的 output 的一次 small change $\Delta \text{output}$。 事实上，calculus 告诉我们，$\Delta \text{output}$ 可以 well approximated by 

$$
\begin{array}{rcl} \Delta \text{output} \approx \sum_j \frac{\partial \, \text{output}}{\partial w_j} \Delta w_j + \frac{\partial \, \text{output}}{\partial b} \Delta b, \end{array}\tag{5}
$$

 其中 sum 是 over 所有 weights（$w_j$）的，而 $\partial \, \text{output} / \partial w_j$ 和 $\partial \, \text{output} /\partial b$ denote 这个 $\text{output}$ 分别 with respect to $w_j$ 和 $b$ 的 partial derivatives。如果你不熟悉 partial derivatives，也不要惊慌！尽管上面的 expression 因为包含 这么多 partial derivatives 而显得 complicated，但它实际上说的是 一件非常简单的事（而且是个好消息）：$\Delta \text{output}$ 是 weights 和 bias 的 changes $\Delta w_j$ 和 $\Delta b$ 的一个 _linear function_。这种 linearity 使我们很容易 choose weights 和 biases 的 small changes，以 achieve output 中任何期望的 small change。因此，尽管 sigmoid neurons 的 qualitative behaviour 与 perceptrons 有很多相同之处，但它们让我们 更容易弄清 changing weights 和 biases 会如何 change output。

如果真正重要的是 $\sigma$ 的 shape，而不是它的 exact form，那么为什么要 use 在 Equation [(3)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn3) 中为 $\sigma$ used 的那个特定 form 呢？事实上，在本书后面，我们会 偶尔 consider 一些 neurons，它们的 output 是 $f(w \cdot x + b)$， 其中 $f(\cdot)$ 是其他某个 _activation function_。当我们使用一个 different activation function 时，主要 会 changes 的是 Equation [(5)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn5) 中 partial derivatives 的特定 values 会 change。事实证明，当我们稍后 compute 那些 partial derivatives 时，using $\sigma$ 会 simplify 这个 algebra，因为 exponentials 在被 differentiated 时具有很好的 properties。无论如何，$\sigma$ 在 neural nets 的研究中是 commonly-used，也是我们在 本书中最常 use 的 activation function。

我们应该如何 interpret 一个 sigmoid neuron 的 output？显然， perceptrons 和 sigmoid neurons 之间的一个重大 difference 是， sigmoid neurons 不只 output $0$ 或 $1$。它们可以 have as output 任何 between $0$ and $1$ 的 real number，因此 $0.173\ldots$ 和 $0.689\ldots$ 这样的 values 都是 legitimate outputs。这可能很有用， 例如，如果我们想 use output value 来 represent pixels 的 average intensity，而这些 pixels 位于一个 input to 一个 neural network 的 image 中。但 有时这也可能带来麻烦。假设我们希望 network 的 output indicate “这个 input image 是 9”或者“这个 input image 不是 9”。显然，如果 output 是 $0$ 或 $1$，就像在 perceptron 中那样，做起来就最容易。但在实际使用中，我们可以 set up 一个 convention 来处理这件事，例如，决定 interpret 任何 at least $0.5$ 的 output as indicating "9"，而任何 less than $0.5$ 的 output as indicating “不是 9”。每当我们使用这样的 convention 时，我都会 明确说明，因此它应该不会 引起任何混淆。

#### [Exercises](http://neuralnetworksanddeeplearning.com/chap1.html#exercises_191892)

*   **Sigmoid neurons simulating perceptrons, part I** $\text{}$  
    假设我们 take 一个由 perceptrons 组成的 network 中的所有 weights 和 biases，并 multiply 它们 by 一个 positive constant，$c > 0$。 Show 这个 network 的 behaviour 不会 change。

*   **Sigmoid neurons simulating perceptrons, part II** $\text{}$  
    假设我们有上一道 problem 的 same setup - 一个 由 perceptrons 组成的 network。再假设这个由 perceptrons 组成的 network 的 overall input 已经被 chosen。我们不需要实际的 input value，只需要 input 已经被 fixed。假设 weights 和 biases 是 such that $w \cdot x + b \neq 0$，这适用于 network 中任意一个特定 perceptron 的 input $x$。现在 replace network 中所有 perceptrons by sigmoid neurons，并 multiply weights 和 biases by 一个 positive constant $c > 0$。Show，在 limit as $c \rightarrow \infty$ 时，这个由 sigmoid neurons 组成的 network 的 behaviour 是 exactly the same as 那个由 perceptrons 组成的 network。 当 $w \cdot x + b = 0$ 发生在其中一个 perceptrons 上时，这怎么可能 fail？

### [neural networks 的 architecture](http://neuralnetworksanddeeplearning.com/chap1.html#the_architecture_of_neural_networks)

下一节我将介绍一个 neural network，它能在 classifying handwritten digits 方面做得相当好。为此先做些准备， 解释一些 terminology 会有所帮助，这些 terminology 能让我们 name 不同的 network parts。假设我们有这个 network：

![](../raw/media/d664d6b032d89bc317362ea13618f47b43fc27297a01726bb18c014eb0ff7f8d.png)

如前面所述，这个 network 中的 leftmost layer 被 called input layer，而位于这个 layer 中的 neurons 被 called _input neurons_。 rightmost 的那个或称 _output_ 的 layer contains _output neurons_，或者， 像这里这样，一个 single output neuron。middle layer 被 called 一个 _hidden layer_，因为这个 layer 中的 neurons 既不是 inputs 也不是 outputs。"hidden" 这个 term 听起来也许有点神秘——第一次听到这个 term 时， 我以为它一定有某种深刻的 philosophical 或 mathematical significance——但它其实无非就是指“不是 input 或 output”。上面的 network 仅 has 一个 single hidden layer，但 有些 networks have multiple hidden layers。例如，下面这个 four-layer network has two hidden layers：

![](../raw/media/890ae3f5d5e723cb0dec03d4612f45af6a582c35d4c2d4c068830483cbe814f2.png)

由于历史原因，有点让人困惑的是，这种 multiple layer networks 有时被 called _multilayer perceptrons_ 或 _MLPs_，尽管它们是 made up of sigmoid neurons，而不是 perceptrons。我不打算在这本书中 use MLP terminology， 因为我觉得它令人困惑，但还是想提醒你有这种叫法。

network 中 input 和 output layers 的 design 往往很 直接。例如，假设我们正尝试 determine 一幅 handwritten image 是否 depicts 一个 "9"。一种自然的 design 这个 network 的方式是 encode 这些 image pixels 的 intensities into input neurons。如果这幅 image 是 $64$ by $64$ 的 greyscale image，那么我们会 have $4,096 = 64 \times 64$ 个 input neurons，其中的 intensities 会 scaled appropriately between $0$ and $1$。output layer 将 contain 仅一个 single neuron，其 output values less than $0.5$ 时 indicating "input image 不是 9"，而 values greater than $0.5$ 时 indicating "input image 是 9 "。

虽然 neural network 的 input 和 output layers 的 design 往往很直接，但 hidden layers 的 design 可能相当讲究技巧。特别是，不可能用几条简单的 rules of thumb 来概括 hidden layers 的 design process。 相反，neural networks researchers 已经为 hidden layers 提出了许多 design heuristics，帮助人们从 nets 中 get 他们想要的 behaviour。例如，这类 heuristics 可以被 used 来帮助 determine 如何 trade off hidden layers 的 number against train 这个 network 所需的 time。我们会在这本书后面见到几种这样的 design heuristics。

到目前为止，我们一直在讨论这样的 neural networks，其中 one layer 的 output 被 used as next layer 的 input。这类 networks 被 called _feedforward_ neural networks。这意味着 network 中没有 loops—— information 总是 fed forward，从不 fed back。如果我们确实 have loops，就会出现这样的情况：$\sigma$ function 的 input depended on output。这会很难理解， 所以我们不 allow 这样的 loops。

不过，还有其他 artificial neural networks 的 models，其中 feedback loops 是可能存在的。这些 models 被 called [recurrent neural networks](http://en.wikipedia.org/wiki/Recurrent_neural_network)。这些 models 的想法是，让 neurons 先 fire 一段 limited duration of time，然后再 becoming quiescent。 这种 firing 能 stimulate 其他 neurons，后者可能稍后再 fire， 同样持续一段 limited duration。这又 causes 更多 neurons 去 fire，因此随着 time 推移，我们会得到 neurons firing 的 cascade。Loops 在这样的 model 中不会引发问题，因为 neuron 的 output 只会 affects 它在某个 later time 的 input，而不是 instantaneously。

Recurrent neural nets 的影响不及 feedforward networks，部分原因是 recurrent nets 的 learning algorithms 是 less powerful 的（至少到目前为止如此）。但 recurrent networks 仍然非常有趣。比起 feedforward networks，它们在思路上更接近我们的 brains 如何 work。而且，recurrent networks 有可能 solve 一些重要的 problems，而这些 problems 对 feedforward networks 来说，只有非常困难地才能 solved。不过，为了 限定 scope，这本书将专注于使用更 广泛的 feedforward networks。

### [一个用于 classify handwritten digits 的 simple network](http://neuralnetworksanddeeplearning.com/chap1.html#a_simple_network_to_classify_handwritten_digits)

在 defined neural networks 之后，让我们回到 handwriting recognition。我们可以 split 这个 recognizing handwritten digits 的 problem into two sub-problems。首先，我们希望找到一种 breaking 一幅 containing 许多 digits 的 image into 一个 separate images 的 sequence 的方法，每幅 都 containing 一个 single digit。例如，我们希望 break 这幅 image

![](../raw/media/7cd50939daad8e476cdba5a0616f0ce81e8e53eaec89baeab03e3f019ad26305.png)

成 six separate images，

![](../raw/media/b10fb2a38bd63831bdf08852d776945afd20b07c7d6cb3e5365189b46310fe7f.png)

我们人类可以轻松地 solve 这个 _segmentation problem_，但对 computer program 来说， correctly break up 这幅 image 却很困难。一旦这幅 image 已经 segmented，program 就需要 classify 每个 individual digit。因此，例如，我们希望我们的 program 能 recognize 上面的 first digit，

![](../raw/media/fe67c44b624af4a8844ebd935f070c0d38d22c5c63ba627db594c1619d05f10c.png)

是一个 5。

我们将专注于 writing 一个 program 来 solve second problem，也就是， classifying individual digits。我们这样做，是因为事实证明， segmentation problem 并没有那么难 solve，只要你有一种好的 classifying individual digits 的方法。有许多 approaches 可以用于 solving segmentation problem。一种 approach 是 trial 许多 不同的 segmenting 这幅 image 的方法，并且 using individual digit classifier 来 score 每个 trial segmentation。一个 trial segmentation gets high score 的条件是 individual digit classifier 对它在所有 segments 中的 classification 都是 confident 的， 而如果 classifier 在 one or more segments 中遇到很大困难，则是 low score。这种想法是， 如果 classifier 在某处遇到困难，那么它很可能 是因为 segmentation 被 chosen incorrectly 才遇到困难。 这种想法和其他 variations 可以被 used 来很好地 solve segmentation problem。因此，我们不用担心 segmentation，而会 专注于 developing 一个 neural network，它能 solve 更 有趣也更困难的 problem，也就是 recognizing individual handwritten digits。

为了 recognize individual digits，我们将 use 一个 three-layer neural network：

![](../raw/media/92dd24e11dc0c2f26b5603ea6ce58ad39bc410a85fb05038b848742feee37a50.png)

这个 network 的 input layer contains 一些 neurons，它们 encoding input pixels 的 values。如下一节所述，这个 network 的 training data 将 consist of 许多 $28$ by $28$ pixel images，其中是 scanned handwritten digits，因此 input layer contains $784 = 28 \times 28$ 个 neurons。为简单起见，我已经 omitted 上方 diagram 中大部分 $784$ 个 input neurons。input pixels 是 greyscale 的， 其中 $0.0$ 这个 value representing white，$1.0$ 这个 value representing black，而 in between values representing gradually darkening shades of grey。

这个 network 的 second layer 是一个 hidden layer。我们 denote 这个 hidden layer 中 neurons 的 number by $n$，并且我们将 experiment with $n$ 的不同 values。展示的这个 example illustrates 一个 small hidden layer，其中仅 containing $n = 15$ 个 neurons。

这个 network 的 output layer contains 10 个 neurons。如果 first neuron fires，i.e.，has 一个 output $\approx 1$，那么这就会 indicate 这个 network 认为这个 digit 是一个 $0$。如果 second neuron fires，那么这就会 indicate 这个 network 认为这个 digit 是一个 $1$。以此类推。更 precisely 一点，我们 number 这些 output neurons from $0$ through $9$，并 figure out 哪个 neuron 有 highest activation value。如果那个 neuron 是，比如说，neuron number $6$， 那么我们的 network 就会 guess 这个 input digit 是一个 $6$。其他 output neurons 也是如此。

你可能想知道我们为什么 use $10$ 个 output neurons。毕竟，这个 network 的目标 是告诉我们，哪个 digit（$0, 1, 2, \ldots, 9$） corresponds to input image。一种看似自然的做法 是只 use $4$ 个 output neurons，treating 每个 neuron 为 taking on 一个 binary value，depending on 这个 neuron 的 output 是 closer to $0$ 还是 $1$。Four neurons 已经 enough，可以 encode 这个 answer，因为 $2^4 = 16$ 是 more than input digit 的 10 个 possible values。 为什么我们的 network 应该改为 use $10$ 个 neurons？那不是 inefficient 吗？最终的 justification 是 empirical 的：我们可以 try out 这两种 network designs，而事实证明，对于这个特定的 problem，带有 $10$ 个 output neurons 的 network 在 learns to recognize digits 方面 better than 带有 $4$ 个 output neurons 的 network。但这 仍然让我们想知道，using $10$ 个 output neurons _为什么_ works better。 是否存在某种 heuristic，能事先告诉我们应该 use $10$\-output encoding，而不是 $4$\-output encoding？

为了理解我们为什么这样做，从 first principles 思考这个 neural network 在做什么会有所帮助。首先 Consider 我们 use $10$ 个 output neurons 的 case。让我们专注于 first output neuron，也就是那个尝试 decide 这个 digit 是否为一个 $0$ 的 neuron。它通过 weighing up 来自 neurons 的 hidden layer 的 evidence 来做到这一点。那些 hidden neurons 在做什么呢？为了讨论方便， 姑且假设 hidden layer 中的 first neuron detects 像下面这样的 image 是否 present：

![](../raw/media/ee711d1683407ce89c645ed38271cb3f2729fb94292b46b97d6378f7d057ccee.png)

它可以通过 heavily weighting 那些 overlap with 这幅 image 的 input pixels，并且只 lightly weighting 其他 inputs 来做到这一点。以类似的 方式，为了讨论方便，我们假设 hidden layer 中的 second、third， 以及 fourth neurons 会 detect 下面这些 images 是否 present：

![](../raw/media/b444610aea63692d9de350d0b51b4906f1a9a26e6a79aa0256f0a68d4f86a5ba.png)

你可能已经猜到，这 four images 一起 make up 那幅 $0$ image，也就是我们在[先前](http://neuralnetworksanddeeplearning.com/chap1.html#complete_zero) shown 的 digits 的 line 中看到过的那幅：

![](../raw/media/8171ae69e145dd3cd1cdf31c25b03476fbd02bd1bb9f3ee44011ad899100a30b.png)

所以，如果这四个 hidden neurons 都在 firing，那么我们就可以 conclude 这个 digit 是一个 $0$。当然，这并不是我们能用来 conclude 这个 image 是一个 $0$ 的_唯一_一类 evidence——我们 也完全可能通过许多其他方式得到一个 $0$（比如，通过 上述 images 的 translations，或轻微的 distortions）。不过， 至少在这种情况下，我们应该可以有把握地 conclude，这个 input 是一个 $0$。

假设这个 neural network 以这种方式 functions，我们就可以给出一个 plausible explanation，说明为什么让这个 network 有 $10$ 个 outputs 会比 $4$ 个更好。如果我们有 $4$ 个 outputs，那么第一个 output neuron 就会试图 decide 这个 digit 的 most significant bit 是什么。而且，没有什么简单的方法能 relate 那个 most significant bit to 上面展示的那些 simple shapes。我们很难 想象，有什么充分的历史原因会使这个 digit 的 component shapes 与（比如说）output 中的 most significant bit closely related to 彼此。

不过，话虽如此，这一切都只是一个 heuristic。没有任何规定说 这个 three-layer neural network 必须按我描述的方式 operate，也就是让 hidden neurons detecting simple component shapes。 也许，一个巧妙的 learning algorithm 会 find 某种 assignment of weights， 使我们只需使用 $4$ 个 output neurons。不过，作为一个 heuristic，我所描述的 思路效果很好，还能在 designing 好的 neural network architectures 时为你节省大量 时间。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap1.html#exercise_513527)

*   有一种方法可以 determining 一个 digit 的 bitwise representation， 方法是在上面的 three-layer network 上 adding 一个额外的 layer。 这个额外的 layer converts 前一个 layer 的 output into 一个 binary representation，如下面的 figure 中 illustrated 的那样。为这个 新的 output layer Find 一个 weights 和 biases 的 set。Assume 前 $3$ 个 layers 的 neurons 是 such that， third layer（即原来的 output layer）中的 correct output 的 activation 为 at least $0.99$，而 incorrect outputs 的 activation 为 less than $0.01$。

![](../raw/media/83555d3c3218260914e806cd6441b11e19bd70169aa10025e6bcde685fe4bd57.png)

### [使用 gradient descent 进行 Learning](http://neuralnetworksanddeeplearning.com/chap1.html#learning_with_gradient_descent)

现在我们已经有了 neural network 的 design，它要怎样 learn 才能 recognize digits 呢？我们首先需要一个供它 learn 的数据集，也就是所谓的 training data set。我们将使用 [MNIST data set](http://yann.lecun.com/exdb/mnist/)，它 contains 数万个 handwritten digits 的 scanned images， 以及它们的 correct classifications。 MNIST 这个名字来自这样一个事实：它是两个 data sets 的 modified subset，这两个 data sets 是由 [NIST](http://en.wikipedia.org/wiki/National_Institute_of_Standards_and_Technology) collected 的， 也就是美国的 National Institute of Standards and Technology。下面是 MNIST 中的一些 images：

![](../raw/media/b10fb2a38bd63831bdf08852d776945afd20b07c7d6cb3e5365189b46310fe7f.png)

如你所见，这些 digits 实际上与 [本章开头](http://neuralnetworksanddeeplearning.com/chap1.html#complete_zero)展示的、让你挑战 recognize 的那些相同。当然，在 testing 我们的 network 时，我们会让它 recognize 不在 training set 中的 images！

MNIST data 分为两部分。第一部分 contains 60,000 个 images，用作 training data。这些 images 是来自 250 个人的 scanned handwriting samples，其中一半是 US Census Bureau 的雇员，另一半是高中生。这些 images 是 greyscale，size 为 28 by 28 pixels。MNIST data set 的第二部分 是 10,000 个 images，用作 test data。同样， 这些也是 28 by 28 的 greyscale images。我们会用这些 test data 来 evaluate 我们的 neural network 在 recognize digits 方面 learned 得如何。 为了让这成为一个良好的 performance test，这些 test data 是从 一个与原始 training data _不同_的、由 250 个人组成的 set 中 taken 的 （不过，这群人仍然一部分是 Census Bureau 的雇员，另一部分是高中 生）。这有助于让我们相信，即使某个人的书写在 training 期间没有出现过，我们的 system 也能 recognize 其 digits。

我们会用 notation $x$ denote 一个 training input。为方便起见， 我们可以 regard 每个 training input $x$ as 一个 $28 \times 28 = 784$\-dimensional vector。这个 vector 中的每个 entry represents 这个 image 中 single pixel 的 grey value。我们会用 $y = y(x)$ denote 这个 corresponding desired output，其中 $y$ 是一个 $10$\-dimensional vector。 例如，如果某个 training image $x$ depicts 一个 $6$，那么 $y(x) = (0, 0, 0, 0, 0, 0, 1, 0, 0, 0)^T$ 就是这个 network 的 desired output。 注意，这里的 $T$ 是 transpose operation，即 turning 一个 row vector into 一个 ordinary (column) vector。

我们想要的是一个 algorithm，它能让我们 find weights 和 biases， 使这个 network 的 output approximates $y(x)$，对所有 training inputs $x$ 都如此。为了 quantify 我们实现这个目标的程度， 我们 define 一个 _cost function_\* \*有时也称为 _loss_ 或 _objective_ function。我们在本书中一直使用 cost function 这个术语，但你也应该留意其他 terminology，因为它们经常出现在 research papers 和其他 关于 neural networks 的讨论中。 ： 

$$
\begin{array}{rcl} C(w,b) \equiv \frac{1}{2n} \sum_x \| y(x) - a\|^2. \end{array}\tag{6}
$$

 这里，$w$ denotes 这个 network 中所有 weights 的 collection，$b$ 则是 所有 biases，$n$ 是 training inputs 的 total number，$a$ 是 $x$ 被 input 时这个 network 的 outputs 所组成的 vector，而 sum 是 over 所有 training inputs $x$ 的。当然，output $a$ depends on $x$、$w$ 和 $b$，但为了使 notation 保持 simple，我没有 explicitly indicated 这种 dependence。Notation $\| v \|$ 只是 denotes vector $v$ 通常的 length function。我们将称 $C$ 为 _quadratic_ cost function；它有时也 称为 _mean squared error_，或者简称 _MSE_。 Inspecting 这个 quadratic cost function 的 form，我们可以看到， $C(w,b)$ 是 non-negative，因为 sum 中的每个 term 都是 non-negative。 此外，这个 cost $C(w,b)$ becomes small，即 $C(w,b) \approx 0$，precisely when $y(x)$ approximately equal to 这个 output $a$， 对所有 training inputs $x$ 都如此。所以，如果我们的 training algorithm 能 find weights 和 biases，使得 $C(w,b) \approx 0$，它就做得很好。 相反，当 $C(w,b)$ 是 large 时，它就做得不太好——那 意味着，对于大量的 inputs，$y(x)$ 并不 close to 这个 output $a$。 因此，我们的 training algorithm 的目标就是 minimize 这个 cost $C(w,b)$，其被视为 as a function of 这些 weights 和 biases。 换句话说，我们想 find 一个 weights 和 biases 的 set，它们能 make 这个 cost as small as possible。我们将使用一个称为 _gradient descent_ 的 algorithm 来做到这一点。

为什么要 introduce 这个 quadratic cost？毕竟，我们主要关心的难道不是 被这个 network correctly classified 的 images 的 number 吗？为什么不尝试 directly maximize 那个 number，而要 minimizing 一个像 quadratic cost 这样的 proxy measure 呢？这样做的 问题是，被 correctly classified 的 images 的 number 并不是这个 network 中 weights 和 biases 的 smooth function。大多数时候， 对 weights 和 biases making small changes，并不会 cause 被 classified correctly 的 training images 的 number 有任何 change。这 让我们很难弄清楚，该如何 change 这些 weights 和 biases， 才能得到 improved performance。如果我们改用一个 smooth cost function， 比如 quadratic cost，就会很容易弄清楚，如何对 weights 和 biases make small changes，从而使这个 cost 获得 improvement。这就是为什么我们首先关注 minimizing 这个 quadratic cost，之后才会 examine 这个 classification accuracy。

即便我们已经决定使用一个 smooth cost function，你可能仍然 想知道，为什么我们选择了 Equation [(6)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn6) 中使用的 quadratic function。这难道不是一个相当 _ad hoc_ 的选择吗？也许，如果我们选择另一个 cost function，就会得到 一个完全不同的 minimizing weights 和 biases 的 set？这是一个 合理的担忧，后面我们会再讨论这个 cost function，并做出 一些 modifications。不过， Equation [(6)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn6) 的 quadratic cost function 完全适合用来 理解 neural networks 中 learning 的基础，所以我们 暂时继续使用它。

Recapping，我们在 training 一个 neural network 时的目标是 find weights 和 biases，使它们 minimize 这个 quadratic cost function $C(w, b)$。这 是一个 well-posed problem，但按目前 posed 的方式，它带有许多会分散注意力的 structure， 比如 $w$ 和 $b$ 作为 weights 和 biases 的 interpretation、潜藏在背景中的 $\sigma$ function、 network architecture 的选择、MNIST，等等。事实表明， 通过 ignoring 其中大部分 structure，并只关注 minimization 方面， 我们就能理解很多内容。所以， 现在我们先忘掉 cost function 的 specific form、 它与 neural networks 的 connection，等等。接下来， 我们设想，给我们的仅仅是一个具有多个 variables 的 function，而我们想 minimize 那个 function。我们将 develop 一种称为 _gradient descent_ 的 technique，它可以用来 solve 这样的 minimization problems。然后，我们再回到 我们想为 neural networks minimize 的那个 specific function。

好，假设我们正试图 minimize 某个 function $C(v)$。 这可以是任何具有多个 variables 的 real-valued function $v = v_1, v_2, \ldots$。注意，我已经 replaced $w$ 和 $b$ 的 notation by $v$， 以强调这可以是任何 function——我们已经不再 专门从 neural networks 的背景来考虑它。为了 minimize $C(v)$，可以先设想 $C$ 是一个只有两个 variables 的 function，我们将这两个 variables 称为 $v_1$ 和 $v_2$：

![](../raw/media/7668ad83c180f926271bf0e95d16a08c656cb31e92ad486d1cf68bbee78a9fac.png)

我们想要的是 find $C$ achieves 它的 global minimum 的位置。当然， 对于上面 plotted 的 function，我们可以 eyeball 这个 graph 并 find 这个 minimum。从这个意义上说，我展示的 function 或许稍微 _过于_ simple 了！一个 general function，$C$，可能是一个 complicated function of 许多 variables，而通常无法 仅凭 eyeball 这个 graph 来 find 这个 minimum。

解决这个问题的一种方法是使用 calculus，尝试 find 这个 minimum analytically。我们可以 compute derivatives，然后尝试使用 它们来 find $C$ 是一个 extremum 的位置。运气好的话， 当 $C$ 是一个 function of 仅一个或几个 variables 时，这或许行得通。但 当 variables 多得多时，这就会变成一场噩梦。而对于 neural networks，我们往往需要_多得多_的 variables—— 那些 biggest neural networks 的 cost functions depend on 数十亿个 weights 和 biases，方式极其 complicated。使用 calculus 来 minimize 它，根本行不通！

（我刚断言，想象 $C$ 是一个 function of 仅两个 variables 能帮助我们理解，却又在两 段里两次转过头来说：“嘿，但如果它是一个 function of 远多于 两个 variables 呢？”对此很抱歉。请相信我， 想象 $C$ 是一个 function of 两个 variables 确实有帮助。只不过这种图景有时会失效， 而前两段讨论的正是这种失效的情况。关于 mathematics 的良好 思考往往需要同时兼顾多个 intuitive pictures，学会什么时候适合使用每一种图景，以及什么时候 不适合。）

好吧，calculus 行不通。幸运的是，有一个美妙的 analogy，它启发了一个效果相当好的 algorithm。我们先 把我们的 function 想象成一种 valley。稍微眯起 眼睛看看上面的 plot，这应该不太难。接着，我们 想象一个 ball rolling down 这个 valley 的 slope。我们的日常 经验告诉我们，这个 ball 最终会 roll 到这个 valley 的 bottom。 或许我们可以用这个想法来 find 这个 function 的一个 minimum？我们会为一个想象中的 ball randomly choose 一个 starting point， 然后 simulate 这个 ball 的 motion，让它 rolled down 到这个 valley 的 bottom。我们只需 computing $C$ 的 derivatives（也许还有一些 second derivatives）， 就能完成这个 simulation——这些 derivatives 会告诉我们所需知道的一切， 包括这个 valley 的 local "shape"，以及我们的 ball 因而 应该如何 roll。

根据我刚才所写的内容，你或许会以为我们将 尝试为这个 ball write down Newton's equations of motion， 考虑 friction 和 gravity 的 effects，等等。实际上， 我们不会如此认真地对待这个 ball-rolling analogy ——我们是在 devising 一个 algorithm 来 minimize $C$，而非 developing 一个 关于 laws of physics 的 accurate simulation！从 ball 的视角出发， 是为了激发我们的想象力，而非限制我们的思考。所以， 与其深入 physics 的种种繁琐细节，不如直接 问问自己：如果我们能当一天上帝，并且能够制定 自己的 laws of physics，规定这个 ball 应该如何 roll， 那么我们可以选择什么 law 或 laws of motion，才能让这个 ball 始终 rolled 到这个 valley 的 bottom？

为了让这个问题更加 precise，我们来想想会发生什么， 当我们对这个 ball 进行 move，幅度为 small amount $\Delta v_1$、沿 $v_1$ direction，以及 small amount $\Delta v_2$、沿 $v_2$ direction 时。 Calculus 告诉我们，$C$ changes 如下： 

$$
\begin{array}{rcl} \Delta C \approx \frac{\partial C}{\partial v_1} \Delta v_1 + \frac{\partial C}{\partial v_2} \Delta v_2. \end{array}\tag{7}
$$

 我们要 find 一种 choosing $\Delta v_1$ 和 $\Delta v_2$ 的方法， 以便 make $\Delta C$ negative；也就是说，我们会 choose 它们，让这个 ball rolling down 进入这个 valley。为了弄清楚如何作出这样的选择， 可以先 define $\Delta v$ 为 $v$ 中的 changes 所构成的 vector， $\Delta v \equiv (\Delta v_1, \Delta v_2)^T$，其中 $T$ 仍然是 transpose operation，即 turning row vectors into column vectors。我们 还会 define $C$ 的 _gradient_ 为 partial derivatives 构成的 vector，$\left(\frac{\partial C}{\partial v_1}, \frac{\partial C}{\partial v_2}\right)^T$。我们 用 $\nabla C$ 来 denote 这个 gradient vector，也就是： 

$$
\begin{array}{rcl} \nabla C \equiv \left( \frac{\partial C}{\partial v_1}, \frac{\partial C}{\partial v_2} \right)^T. \end{array}\tag{8}
$$

 稍后我们会 rewrite 这个 change $\Delta C$，用 $\Delta v$ 和 gradient，$\nabla C$ 来表示。不过，在那之前，我想 澄清一点，有时人们会因为这一点而难以理解 gradient。初次遇到 $\nabla C$ notation 时， 人们有时会困惑，该如何理解这个 $\nabla$ symbol。$\nabla$ 究竟是什么意思？事实上，完全 可以把 $\nabla C$ 看作一个 single mathematical object——即 上面 defined 的 vector——它碰巧是用两个 符号 written 出来的。从这个角度看，$\nabla$ 只是一种 notational 的标示，告诉你：“嘿，$\nabla C$ 是一个 gradient vector。”还有一些更 advanced 的观点，在那些观点中，$\nabla$ 可以 被看作一个独立存在的 independent mathematical entity（例 如，一个 differential operator），但我们不需要这样的 观点。

有了这些 definitions，关于 $\Delta C$ 的 expression [(7)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn7) 可以 rewritten 为 

$$
\begin{array}{rcl} \Delta C \approx \nabla C \cdot \Delta v. \end{array}\tag{9}
$$

 这个 equation 有助于解释为什么 $\nabla C$ 被称为 gradient vector：$\nabla C$ relates $v$ 中的 changes 与 $C$ 中的 changes，正如 我们对一个叫作 gradient 的东西所期待的那样。但这个 equation 真正 令人兴奋的地方在于，它让我们看出如何 choose $\Delta v$，以便 make $\Delta C$ negative。具体来说，假设 我们 choose 

$$
\begin{array}{rcl} \Delta v = -\eta \nabla C, \end{array}\tag{10}
$$

 其中 $\eta$ 是一个 small、positive 的 parameter，称为 _learning rate_。 那么，Equation [(9)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn9) 告诉我们，$\Delta C \approx -\eta \nabla C \cdot \nabla C = -\eta \|\nabla C\|^2$。因为 $\| \nabla C \|^2 \geq 0$，这就 guarantees $\Delta C \leq 0$，也就是说，如果我们按照 [(10)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn10) 中的 prescription 来 change $v$，$C$ 就会始终 decrease，绝不会 increase。 当然，这只在 Equation [(9)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn9) 中的 approximation 的 limits 内成立。这 正是我们想要的 property！因此，我们会用 Equation [(10)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn10) 来 define 我们的 gradient descent algorithm 中 这个 ball 的 "law of motion"。也就是说，我们会使用 Equation [(10)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn10) 来 compute $\Delta v$ 的一个 value，然后 move 这个 ball 的 position $v$，幅度就是这个 amount： 

$$
\begin{array}{rcl} v \rightarrow v' = v -\eta \nabla C. \end{array}\tag{11}
$$

 接着，我们会再次使用这个 update rule，再进行一次 move。如果我们 不断重复这个过程，就会持续 decreasing $C$，直到——我们 希望如此——到达一个 global minimum。

总结一下，gradient descent algorithm 的工作方式是 repeatedly compute 这个 gradient $\nabla C$，然后沿着 _opposite_ direction 进行 move，沿这个 valley 的 slope "falling down"。 我们可以像这样 visualize 它：

![](../raw/media/a20dd60c3282ac645e7daa6069e41dc00793fd497cadd32365b94c01e8a3f085.png)

请注意，按照这个 rule，gradient descent 并不会 reproduce 真实的 physical motion。在现实生活中，一个 ball 具有 momentum，而这个 momentum 可能使它能够 roll across 这个 slope，甚至会短暂地 roll uphill。只有在 friction 的 effects 开始起作用之后，这个 ball 才 guaranteed 会 roll down 进入这个 valley。相比之下，我们用于 choosing $\Delta v$ 的 rule 只是说：“go down，立刻。”这仍然是一个 相当不错的、用于 finding 这个 minimum 的 rule！

为了让 gradient descent work correctly，我们需要 choose 这个 learning rate $\eta$，让它足够 small， 使 Equation [(9)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn9) 是一个良好的 approximation。如果 不这样做，最终可能会出现 $\Delta C > 0$，这显然 不妙！同时，我们也不希望 $\eta$ 过于 small， 因为那会让 changes $\Delta v$ 变得 tiny，从而使 gradient descent algorithm work 得非常 slowly。在实际的 implementations 中，$\eta$ 往往会 varied，以使 Equation [(9)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn9) 仍然是一个良好的 approximation，同时又让这个 algorithm 不至于太 slow。后面我们会看看这具体是如何 奏效的。

我已经解释了 $C$ 是一个 function of 仅两个 variables 时的 gradient descent。但事实上，即使 $C$ 是一个 function of 多得多的 variables，一切也同样行得通。具体来说，假设 $C$ 是一个 function of $m$ 个 variables，$v_1,\ldots,v_m$。那么，change $\Delta C$ 在 $C$ 中由一个 small change $\Delta v = (\Delta v_1, \ldots, \Delta v_m)^T$ produced，其值为 

$$
\begin{array}{rcl} \Delta C \approx \nabla C \cdot \Delta v, \end{array}\tag{12}
$$

 其中 gradient $\nabla C$ 是这个 vector 

$$
\begin{array}{rcl} \nabla C \equiv \left(\frac{\partial C}{\partial v_1}, \ldots, \frac{\partial C}{\partial v_m}\right)^T. \end{array}\tag{13}
$$

 与 two variable case 一样，我们可以 choose 

$$
\begin{array}{rcl} \Delta v = -\eta \nabla C, \end{array}\tag{14}
$$

 这样就能 guaranteed，我们关于 $\Delta C$ 的 approximate expression [(12)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn12) 会是 negative。 这给了我们一种 following 这个 gradient 到一个 minimum 的方法，即使 $C$ 是一个 function of 许多 variables，也可以通过 repeatedly applying 这个 update rule 

$$
\begin{array}{rcl} v \rightarrow v' = v-\eta \nabla C. \end{array}\tag{15}
$$

 你可以把这个 update rule 看作是在 _defining_ 这个 gradient descent algorithm。它给了我们一种 repeatedly changing 这个 position $v$ 的方法，以便 find 这个 function $C$ 的一个 minimum。这个 rule 并非总是奏效——有几种情况可能出错，并妨碍 gradient descent finding $C$ 的 global minimum，这一点我们会 在后面的章节中再来探讨。但在实践中，gradient descent 往往效果极好，而在 neural networks 中，我们会发现 它是 minimizing 这个 cost function 的一种强有力的方法，从而 帮助这个 net learn。

确实，甚至可以在某种意义上说，gradient descent 是 optimal strategy，用于 searching for 一个 minimum。假设我们正试着 在 position 上 make 一个 move $\Delta v$，以尽可能 decrease $C$。这 equivalent to minimizing $\Delta C \approx \nabla C \cdot \Delta v$。我们会 constrain 这个 move 的 size，使得对于某个 small fixed $\epsilon > 0$ 有 $\| \Delta v \| = \epsilon$。换句 话说，我们想要一个属于 fixed size 的 small step 的 move，而且正 试着 find 能够尽可能 decreases $C$ 的 movement direction。可以被 proved 的是，$\Delta v$ 的 choice 中 minimizes $\nabla C \cdot \Delta v$ 的那个是 $\Delta v = - \eta \nabla C$， 其中 $\eta = \epsilon / \|\nabla C\|$ 由这个 size constraint $\|\Delta v\| = \epsilon$ determined。因此，gradient descent 可以 看作一种 taking small steps 的方式，所沿的 direction 能够在 最大程度上 immediately decrease $C$。

#### [Exercises](http://neuralnetworksanddeeplearning.com/chap1.html#exercises_647181)

*   Prove 上一段的 assertion。 _Hint:_ 如果 你还不熟悉这个 [Cauchy-Schwarz inequality](http://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality)，你也许会觉得先熟悉一下 它会有所帮助。

*   我已经解释了当 $C$ 是一个 function of two variables 时，以及当它是一个 function of more than two variables 时的 gradient descent。 当 $C$ 是一个仅有 one variable 的 function 时会怎样？你能否 对 gradient descent 在 one-dimensional case 中所做的事提供一个 geometric interpretation 呢？

人们已经研究了 gradient descent 的许多 variations， 包括更 closely mimic 一个 real physical ball 的 variations。 这些 ball-mimicking variations 有一些 advantages，但也有一个 主要的 disadvantage：结果发现，必须 compute $C$ 的 second partial derivatives，而这可能相当 costly。要明白为什么 它会 costly，假设我们想 compute 所有 second partial derivatives $\partial^2 C/ \partial v_j \partial v_k$。如果有 million 个这样的 $v_j$ variables，那么我们就需要 compute 大约 trillion 个（即 million squared 个）second partial derivatives\* \*实际上，更接近 half a trillion，因为 $\partial^2 C/ \partial v_j \partial v_k = \partial^2 C/ \partial v_k \partial v_j$。不过，你已经明白意思了。！这会是 computationally costly 的。话虽如此，还是有一些 tricks 可以 avoiding 这类问题，而 finding gradient descent 的 alternatives 是一个活跃的研究领域。不过，在本书中，我们会使用 gradient descent（及其 variations）作为在 neural networks 中进行 learning 的主要 approach。

我们怎样才能 apply gradient descent，在一个 neural network 中进行 learn 呢？ 这个想法是使用 gradient descent 来 find 那些 weights $w_k$ 和 biases $b_l$，使它们 minimize Equation [(6)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn6) 中的 cost。要明白这是怎样起作用的，我们来 重新表述 gradient descent update rule，让 weights 和 biases replacing 那些 variables $v_j$。换句话说，我们的“position”现在 具有 components $w_k$ 和 $b_l$，而 gradient vector $\nabla C$ 具有 corresponding components $\partial C / \partial w_k$ 和 $\partial C / \partial b_l$。用 components 来 Writing out 这个 gradient descent update rule， 我们得到 

$$
\begin{array}{rcll} w_k & \rightarrow & w_k' = w_k-\eta \frac{\partial C}{\partial w_k} &\quad\text{(16)}\\ b_l & \rightarrow & b_l' = b_l-\eta \frac{\partial C}{\partial b_l}. &\quad\text{(17)}\end{array}
$$

 通过 repeatedly applying 这个 update rule，我们可以“滚下山坡”， 并有望 find 这个 cost function 的一个 minimum。换句话说， 这是一条可以用于在 neural network 中进行 learn 的 rule。

在 applying 这个 gradient descent rule 时会遇到不少挑战。我们将在后面的章节中深入探讨它们。但现在 我只想提到一个问题。要理解这个问题 是什么，我们来回顾一下 Equation [(6)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn6) 中的 quadratic cost。注意，这个 cost function has 如下 form $C = \frac{1}{n} \sum_x C_x$，也就是说，它是一个 average over 各个 individual training examples 的 costs $C_x \equiv \frac{\|y(x)-a\|^2}{2}$。在实践中，要 compute 这个 gradient $\nabla C$，我们 需要对每个 training input $x$ 分别 compute gradients $\nabla C_x$， 然后 average 它们，$\nabla C = \frac{1}{n} \sum_x \nabla C_x$。遗憾的是，当 training inputs 的 number 非常 large 时，这可能需要很长时间，因此 learning 会 slowly 发生。

一个称为 _stochastic gradient descent_ 的想法可以用于 speed up learning。这个想法是通过 computing 一小份 randomly chosen training inputs 的 sample 所对应的 $\nabla C_x$ 来 estimate 这个 gradient $\nabla C$。通过对这个 small sample 进行 averaging over，结果发现我们可以 quickly 得到 true gradient $\nabla C$ 的一个 good estimate，而这 有助于 speed up gradient descent，进而 speed up learning。

为了让这些想法更 precise，stochastic gradient descent 的做法是 randomly picking out 数量为 small number $m$ 的 randomly chosen training inputs。我们会 label 这些 random training inputs 为 $X_1, X_2, \ldots, X_m$，并称它们为一个 _mini-batch_。只要 sample size $m$ 足够 large，我们就预期 $\nabla C_{X_j}$ 的 average value 会 roughly equal to 所有 $\nabla C_x$ 的 average，也就是说， 

$$
\begin{array}{rcl} \frac{\sum_{j=1}^m \nabla C_{X_{j}}}{m} \approx \frac{\sum_x \nabla C_x}{n} = \nabla C, \end{array}\tag{18}
$$

 其中，第二个 sum 是 over training data 的整个 set。 通过 Swapping sides，我们得到 

$$
\begin{array}{rcl} \nabla C \approx \frac{1}{m} \sum_{j=1}^m \nabla C_{X_{j}}, \end{array}\tag{19}
$$

 这 confirming 了：我们可以仅通过 computing 这个 randomly chosen mini-batch 的 gradients 来 estimate 这个 overall gradient。

要明确联系到 neural networks 中的 learning，假设 $w_k$ 和 $b_l$ denote 我们的 neural network 中的 weights 和 biases。 那么，stochastic gradient descent 的做法是 picking out 一个 randomly chosen 的 training inputs 的 mini-batch，并用它们进行 training， 

$$
\begin{array}{rcll} w_k & \rightarrow & w_k' = w_k-\frac{\eta}{m} \sum_j \frac{\partial C_{X_j}}{\partial w_k} &\quad\text{(20)}\\ b_l & \rightarrow & b_l' = b_l-\frac{\eta}{m} \sum_j \frac{\partial C_{X_j}}{\partial b_l}, &\quad\text{(21)}\end{array}
$$

 其中，这些 sums 是 over 当前 mini-batch 中所有 training examples $X_j$ 的。然后，我们再 pick out 另一个 randomly chosen mini-batch， 并用它们进行 train。如此继续，直到我们 exhausted 这些 training inputs，这就称为 complete 一个 training 的 _epoch_。到了这时， 我们便以一个新的 training epoch 重新开始。

顺便说一下，值得注意的是，关于 cost function 的 scaling 以及 weights 和 biases 的 mini-batch updates，相关 conventions 会 vary。 在 Equation [(6)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn6) 中，我们对 overall cost function 做了 scaled，所用的 factor 为 $\frac{1}{n}$。人们有时会 omit 这个 $\frac{1}{n}$，对 individual training examples 的 costs 进行 summing over， 而不是 averaging。当 training examples 的 total number 事先未知时，这尤其有用。例如，如果 更多 training data 正在 real time 中被 generated，就可能出现这种情况。 类似地，mini-batch update rules [(20)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn20) 和 [(21)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn21) 有时会 omit 这些 sums 前面的 $\frac{1}{m}$ term。 Conceptually，这几乎没有区别，因为 它 equivalent to rescaling 这个 learning rate $\eta$。但在对不同工作进行 详细 comparisons 时，值得留意这一点。

我们可以把 stochastic gradient descent 想象成类似于 political polling：sample 一个 small mini-batch 比 对 full batch 进行 apply gradient descent 容易得多，就像 carrying out 一个 poll 比 running 一个 full election 更容易一样。例如，如果我们有一个 size 为 $n = 60,000$ 的 training set，就像 MNIST 中那样，并且 choose 一个 mini-batch size，比如 $m = 10$，这意味着我们在 estimating 这个 gradient 时会得到 factor 为 $6,000$ 的 speedup！当然，这个 estimate 不会是 perfect 的——会有 statistical fluctuations——但它 也不必是 perfect 的：我们真正关心的只是 moving，所沿的 general direction 能够帮助 decrease $C$，这意味着我们不 需要这个 gradient 的 exact computation。在实践中，stochastic gradient descent 是一种常用且 powerful 的 technique，用于 neural networks 中的 learning，而它也是本书将 develop 的大多数 learning techniques 的 basis。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap1.html#exercise_263792)

*   gradient descent 的一个 extreme version 是使用一个 mini-batch， 其 size 仅为 1。也就是说，given 一个 training input $x$，我们按照 rules $w_k \rightarrow w_k' = w_k - \eta \partial C_x / \partial w_k$ 和 $b_l \rightarrow b_l' = b_l - \eta \partial C_x / \partial b_l$ 来 update 我们的 weights 和 biases。然后，我们 choose 另一个 training input，再次 update 这些 weights 和 biases。如此 反复进行。这个 procedure 称为 _online_、 _on-line_ 或 _incremental_ learning。在 online learning 中， 一个 neural network 每次 learns from 仅 one training input（就 像人类那样）。请说出 online learning 的一个 advantage 和一个 disadvantage， compared to 采用比如 $20$ 这一 mini-batch size 的 stochastic gradient descent。

让我在结束这个 section 时，讨论一个有时会困扰 刚接触 gradient descent 的人的问题。在 neural networks 中，cost $C$ 当然是一个 function of many variables - 所有这些 weights 和 biases - 因而在某种意义上 defines 一个 surface，处于一个非常 high-dimensional space 中。有些人会纠结于这样的想法：“嘿，我必须能够 visualize 所有这些额外的 dimensions。”他们可能开始担心： “我没法 think in four dimensions，更不用说 five (或 five million)。”他们是不是缺少某种特殊能力，某种 “真正的” supermathematicians 拥有的能力？当然，答案 是否定的。即便是大多数 professional mathematicians，也无法很好地 visualize four dimensions，甚至根本做不到。他们采用的诀窍 是想出其他 representing 当前情况的方式。这 正是我们上面所做的：我们使用了 $\Delta C$ 的一个 algebraic (而非 visual) representation，来弄清如何 move，以便 decrease $C$。善于 thinking in high dimensions 的人 脑中储备着许多这类不同的 techniques；我们使用的 algebraic 小技巧 只是其中一个 example。这些 techniques 可能 不具备我们在 visualizing three dimensions 时习以为常的 simplicity，但一旦你积累起这些 techniques， 你就能相当擅长 thinking in high dimensions。我不打算在这里展开 更多细节，但如果你感兴趣，或许会喜欢阅读 [这篇 讨论](http://mathoverflow.net/questions/25983/intuitive-crutches-for-higher-dimensional-thinking)，其中介绍了 professional mathematicians 用来 think in high dimensions 的一些 techniques。虽然其中讨论的一些 techniques 相当 complex，但许多最精彩的内容都是 intuitive 而且 通俗易懂的，任何人都能掌握。

### [Implementing 我们的 network 来 classify digits](http://neuralnetworksanddeeplearning.com/chap1.html#implementing_our_network_to_classify_digits)

好，我们来 write 一个 program，让它 learns 如何 recognize handwritten digits，using stochastic gradient descent 和 MNIST training data。我们会用一个简短的 Python (2.7) program 来完成，只需 74 lines of code！我们首先需要 get MNIST data。 如果你是一个 `git` user，那么你可以通过 cloning 本书的 code repository 来 obtain 这些 data，

git clone https://github.com/mnielsen/neural-networks-and-deep-learning.git

如果你不使用 `git`，那么你可以从 [这里](https://github.com/mnielsen/neural-networks-and-deep-learning/archive/master.zip) download 这些 data 和 code。

顺便说一下，之前介绍 MNIST data 时，我说过它被 split into 60,000 training images 和 10,000 test images。这是 官方的 MNIST description。实际上，我们会以稍有不同的方式 split 这些 data。 我们会 leave 这些 test images 原样，但会 split 这个 60,000-image MNIST training set into two parts：一个 set of 50,000 images，我们会用它来 train 我们的 neural network，以及一个 separate 10,000 image _validation set_。我们不会 在这个 chapter 中使用 validation data，但在本书后面，我们会 发现它有助于弄清如何 set 这个 neural network 的某些 _hyper-parameters_ - 比如 learning rate 等，它们并不是由我们的 learning algorithm directly selected 的。虽然 validation data 并不属于 最初的 MNIST specification，但许多人都以这种方式使用 MNIST， 而且使用 validation data 在 neural networks 中很常见。今后，当我 提到“MNIST training data”时，指的将是 我们的 50,000 image data set，而不是最初的 60,000 image data set\* \*如前所述，MNIST data set 是 based on 两个 data sets，它们由 NIST collected，NIST 即 United States' National Institute of Standards and Technology。为 construct MNIST，这些 NIST data sets 被 Yann LeCun、Corinna Cortes 和 Christopher J. C. Burges stripped down 并 put into 一个更方便的 format。请参阅 [这个链接](http://yann.lecun.com/exdb/mnist/)，了解更多 详情。我的 repository 中的 data set 采用了一种 form，使得 在 Python 中 load 和 manipulate MNIST data 很容易。我 obtained 这些 data 的这个特定 form，来源是 LISA machine learning laboratory，位于 University of Montreal ([链接](http://www.deeplearning.net/tutorial/gettingstarted.html))。。

除了 MNIST data，我们还需要一个名为 [Numpy](http://numpy.org) 的 Python library，用于进行 fast linear algebra。如果你 还没有 installed Numpy，可以从 [这里](http://www.scipy.org/install.html) get 它。

在给出下面的完整 listing 之前，让我先解释 neural networks code 的核心 features。 其中的核心是一个 `Network` class，我们用它来 represent 一个 neural network。下面是我们 用于 initialize 一个 `Network` object 的 code：

class Network(object):

    def \_\_init\_\_(self, sizes):
        self.num\_layers \= len(sizes)
        self.sizes \= sizes
        self.biases \= \[np.random.randn(y, 1) for y in sizes\[1:\]\]
        self.weights \= \[np.random.randn(y, x) 
                        for x, y in zip(sizes\[:\-1\], sizes\[1:\])\]

在这段 code 中，list `sizes` contains 各个 layers 的 number of neurons。 因此，例如，如果我们想 create 一个 `Network` object，其 first layer 中有 2 neurons， second layer 中有 3 neurons，而 final layer 中有 1 neuron，我们会使用 下面的 code：

net \= Network(\[2, 3, 1\])

`Network` object 中的 biases 和 weights 都被 initialized randomly， using Numpy `np.random.randn` function 来 generate Gaussian distributions，其 mean 为 $0$，standard deviation 为 $1$。这种 random initialization 为我们的 stochastic gradient descent algorithm 提供了一个 起点。在后面的 chapters 中，我们会找到更好的 initializing 这些 weights 和 biases 的方法，但目前这样就够了。请注意， `Network` initialization code assumes，neurons 的 first layer 是一个 input layer，并 omits to set 那些 neurons 的任何 biases， 因为 biases 只会用于 computing 后续 layers 的 outputs。

还要注意，biases 和 weights 是 stored as lists of Numpy matrices 的。因此，例如，`net.weights[1]` 是一个 Numpy matrix， storing 那些 weights，它们 connecting 这些 neurons 的 second 和 third layers。 (这不是 first 和 second layers，因为 Python 的 list indexing starts at `0`。)由于 `net.weights[1]` 相当 verbose， 我们就 denote 那个 matrix 为 $w$。它是一个 matrix，such that $w_{jk}$ 是 second layer 中的 $k^{\rm th}$ neuron 与 third layer 中的 $j^{\rm th}$ neuron 之间 connection 的 weight。这种 $j$ 和 $k$ indices 的 ordering 可能显得奇怪 - 难道不应该 swap 这些 $j$ 和 $k$ indices 才更合理吗？使用 这种 ordering 的一大优点是，这意味着 third layer 的 neurons 的 vector of activations 是： 

$$
\begin{array}{rcl} a' = \sigma(w a + b). \end{array}\tag{22}
$$

 这个 equation 涉及不少内容，我们来 逐一解释。$a$ 是 second layer 的 neurons 的 vector of activations。为 obtain $a'$，我们 multiply $a$ by 这个 weight matrix $w$， 并 add 这个 vector $b$ of biases。随后，我们对 vector $w a +b$ 中的每个 entry apply 这个 function $\sigma$ elementwise。(这称为 _vectorizing_ 这个 function $\sigma$。)很容易 verify， Equation [(22)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn22) gives same result，正如我们 先前的 rule，即 Equation [(4)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn4)，用于 computing 一个 sigmoid neuron 的 output 时那样。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap1.html#exercise_717502)

*   Write out Equation [(22)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn22) 的 component form，并 verify 它 gives same result，与 rule [(4)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn4) 用于 computing 一个 sigmoid neuron 的 output 时一致。

考虑到这些，我们很容易 write 用于 computing 一个 `Network` instance 的 output 的 code。我们首先 defining 这个 sigmoid function：

def sigmoid(z):
    return 1.0/(1.0+np.exp(\-z))

请注意，当 input `z` 是一个 vector 或 Numpy array 时，Numpy automatically applies 这个 function `sigmoid` elementwise，也就 是以 vectorized form。

然后，我们向 `Network` class add 一个 `feedforward` method， 它在 given 这个 network 的一个 input `a` 后，returns 对应的 output\* \*这里 assumed，input `a` 是 一个 `(n, 1)` Numpy ndarray，而不是一个 `(n,)` vector。这里， `n` 是这个 network 的 number of inputs。如果你尝试使用 一个 `(n,)` vector 作为 input，就会得到奇怪的 results。虽然 使用一个 `(n,)` vector 看起来是更自然的选择，但使用 一个 `(n, 1)` ndarray 会使 modify 这些 code 以 feedforward multiple inputs at once 变得格外容易，而这有时 很方便。 。这个 method 所做的，只是在每个 layer 上 applies Equation [(22)](http://neuralnetworksanddeeplearning.com/chap1.html#eqtn22)：

    def feedforward(self, a):
        """Return the output of the network if "a" is input."""
        for b, w in zip(self.biases, self.weights):
            a \= sigmoid(np.dot(w, a)+b)
        return a

当然，我们希望这些 `Network` objects 做的主要事情是 learn。为此，我们会给它们一个 `SGD` method，它 implements stochastic gradient descent。下面是 code。有 几处可能有点令人费解，但在这份 listing 之后，我会在下面 逐一解释。

    def SGD(self, training\_data, epochs, mini\_batch\_size, eta,
            test\_data\=None):
        """Train the neural network using mini-batch stochastic
        gradient descent.  The "training\_data" is a list of tuples
        "(x, y)" representing the training inputs and the desired
        outputs.  The other non-optional parameters are
        self-explanatory.  If "test\_data" is provided then the
        network will be evaluated against the test data after each
        epoch, and partial progress printed out.  This is useful for
        tracking progress, but slows things down substantially."""
        if test\_data: n\_test \= len(test\_data)
        n \= len(training\_data)
        for j in xrange(epochs):
            random.shuffle(training\_data)
            mini\_batches \= \[
                training\_data\[k:k+mini\_batch\_size\]
                for k in xrange(0, n, mini\_batch\_size)\]
            for mini\_batch in mini\_batches:
                self.update\_mini\_batch(mini\_batch, eta)
            if test\_data:
                print "Epoch {0}: {1} / {2}".format(
                    j, self.evaluate(test\_data), n\_test)
            else:
                print "Epoch {0} complete".format(j)

这个 `training_data` 是一个 list of tuples `(x, y)`， representing 这些 training inputs 和对应的 desired outputs。 variables `epochs` 和 `mini_batch_size` 正如你所 预期的那样 - 分别是用于 train 的 number of epochs，以及 在 sampling 时使用的 mini-batches 的 size。`eta` 是 learning rate， $\eta$。如果这个 optional argument `test_data` 被 supplied，那么 program 就会在每个 training 的 epoch 之后 evaluate 这个 network， 并 print out partial progress。这对于 tracking progress 很有用， 但会 slows 整个过程 down substantially。

这个 code works 的方式如下。在每个 epoch 中，它首先 randomly shuffling 这些 training data，然后 partitions 它为 mini-batches ，其 size 适当。这是一种从 training data 中 sampling randomly 的简单方法。然后，对于每个 `mini_batch`，我们 apply 一个 single step of gradient descent。这由 code `self.update_mini_batch(mini_batch, eta)` 完成，它根据一次 single iteration 来 updates 这个 network 的 weights 和 biases，这次 iteration 属于 gradient descent，using 的只是 `mini_batch` 中的 training data。这里是 `update_mini_batch` method 的 code：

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

大部分工作由这一行完成：

            delta\_nabla\_b, delta\_nabla\_w \= self.backprop(x, y)

这 invokes 一个名为 _backpropagation_ 的 algorithm， 它是一种 computing 这个 cost function 的 gradient 的 fast 方法。 所以，`update_mini_batch` works 的方式只是 computing 这些 gradients， 针对 `mini_batch` 中的每个 training example，然后适当地 updating `self.weights` 和 `self.biases`。

我现在不打算展示 `self.backprop` 的 code。 我们会在下一章研究 backpropagation 如何 works，包括 `self.backprop` 的 code。现在，只需假设它 确实像所说的那样 behaves，returning 与这个 training example `x` associated 的 cost 所对应的适当 gradient。

我们来看看完整的 program，包括 documentation strings， 这些是我在上面省略的。除了 `self.backprop` 之外，这个 program 都不言自明——所有主要工作都在 `self.SGD` 和 `self.update_mini_batch` 中完成，而我们已经讨论过它们了。 `self.backprop` method makes use of 几个额外的 functions，来帮助 computing 这个 gradient，即 `sigmoid_prime`，它 computes 这个 $\sigma$ function 的 derivative，以及 `self.cost_derivative`，我在这里不作介绍。你只需看看 这些 code 和 documentation strings，就能了解它们的大意 (也许还能了解细节)。我们会在下一章详细介绍它们。 请注意，虽然这个 program 看起来很长，但其中许多 code 都是 documentation strings，目的是让 code 易于理解。 事实上，这个 program contains 的只有 74 lines 的 non-whitespace、 non-comment code。所有 code 都可以在 GitHub 的 [这里](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/network.py)找到。

"""
network.py
\~~~~~~~~~~

A module to implement the stochastic gradient descent learning
algorithm for a feedforward neural network.  Gradients are calculated
using backpropagation.  Note that I have focused on making the code
simple, easily readable, and easily modifiable.  It is not optimized,
and omits many desirable features.
"""

\#### Libraries
\# Standard library
import random

\# Third-party libraries
import numpy as np

class Network(object):

    def \_\_init\_\_(self, sizes):
        """The list \`\`sizes\`\` contains the number of neurons in the
        respective layers of the network.  For example, if the list
        was \[2, 3, 1\] then it would be a three-layer network, with the
        first layer containing 2 neurons, the second layer 3 neurons,
        and the third layer 1 neuron.  The biases and weights for the
        network are initialized randomly, using a Gaussian
        distribution with mean 0, and variance 1.  Note that the first
        layer is assumed to be an input layer, and by convention we
        won't set any biases for those neurons, since biases are only
        ever used in computing the outputs from later layers."""
        self.num\_layers \= len(sizes)
        self.sizes \= sizes
        self.biases \= \[np.random.randn(y, 1) for y in sizes\[1:\]\]
        self.weights \= \[np.random.randn(y, x)
                        for x, y in zip(sizes\[:\-1\], sizes\[1:\])\]

    def feedforward(self, a):
        """Return the output of the network if \`\`a\`\` is input."""
        for b, w in zip(self.biases, self.weights):
            a \= sigmoid(np.dot(w, a)+b)
        return a

    def SGD(self, training\_data, epochs, mini\_batch\_size, eta,
            test\_data\=None):
        """Train the neural network using mini-batch stochastic
        gradient descent.  The \`\`training\_data\`\` is a list of tuples
        \`\`(x, y)\`\` representing the training inputs and the desired
        outputs.  The other non-optional parameters are
        self-explanatory.  If \`\`test\_data\`\` is provided then the
        network will be evaluated against the test data after each
        epoch, and partial progress printed out.  This is useful for
        tracking progress, but slows things down substantially."""
        if test\_data: n\_test \= len(test\_data)
        n \= len(training\_data)
        for j in xrange(epochs):
            random.shuffle(training\_data)
            mini\_batches \= \[
                training\_data\[k:k+mini\_batch\_size\]
                for k in xrange(0, n, mini\_batch\_size)\]
            for mini\_batch in mini\_batches:
                self.update\_mini\_batch(mini\_batch, eta)
            if test\_data:
                print "Epoch {0}: {1} / {2}".format(
                    j, self.evaluate(test\_data), n\_test)
            else:
                print "Epoch {0} complete".format(j)

    def update\_mini\_batch(self, mini\_batch, eta):
        """Update the network's weights and biases by applying
        gradient descent using backpropagation to a single mini batch.
        The \`\`mini\_batch\`\` is a list of tuples \`\`(x, y)\`\`, and \`\`eta\`\`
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

    def evaluate(self, test\_data):
        """Return the number of test inputs for which the neural
        network outputs the correct result. Note that the neural
        network's output is assumed to be the index of whichever
        neuron in the final layer has the highest activation."""
        test\_results \= \[(np.argmax(self.feedforward(x)), y)
                        for (x, y) in test\_data\]
        return sum(int(x \== y) for (x, y) in test\_results)

    def cost\_derivative(self, output\_activations, y):
        """Return the vector of partial derivatives \\partial C\_x /
        \\partial a for the output activations."""
        return (output\_activations\-y)

\#### Miscellaneous functions
def sigmoid(z):
    """The sigmoid function."""
    return 1.0/(1.0+np.exp(\-z))

def sigmoid\_prime(z):
    """Derivative of the sigmoid function."""
    return sigmoid(z)\*(1\-sigmoid(z))

这个 program recognize handwritten digits 的效果有多好？好，我们 先 loading in MNIST data。我会 using 一个小型 helper program，也就是 `mnist_loader.py`，来完成这件事，稍后会介绍它。我们 在 Python shell 中 execute 以下 commands，

\>>> import mnist\_loader
\>>> training\_data, validation\_data, test\_data \= \\
... mnist\_loader.load\_data\_wrapper()

当然，这也可以在另一个 Python program 中完成，但 如果你正在跟着操作，那么在 Python shell 中完成可能最方便。

在 loading MNIST data 后，我们会 set up 一个 `Network`，它具有 $30$ hidden neurons。这是在 importing 上面列出的 Python program 之后进行的，该 program 名为 `network`，

\>>> import network
\>>> net \= network.Network(\[784, 30, 10\])

最后，我们会 use stochastic gradient descent，从 MNIST `training_data` 中 learn，历经 30 epochs，mini-batch size 为 10， learning rate 为 $\eta = 3.0$，

\>>> net.SGD(training\_data, 30, 10, 3.0, test\_data\=test\_data)

请注意，如果你一边阅读一边 running 这些 code，它会需要 一些时间来 execute——对于典型的 machine (截至 2015)，它 可能需要几分钟来 run。我建议你先让它 running， 继续阅读，并定期 check 这个 code 的 output。如果 你赶时间，可以通过 decreasing epochs 的 number、decreasing hidden neurons 的 number，或 using 仅仅 一部分 training data 来 speed things up。请注意，production code 会非常、 非常 faster：这些 Python scripts 的目的是帮助你理解 neural nets 如何 work，而不是成为 high-performance code！而且， 当然，一旦我们 trained 一个 network，它就确实可以非常 quickly 地 run， 几乎在任何 computing platform 上都如此。例如，一旦我们 为一个 network learned 一个好的 weights 和 biases 的 set，它就很容易 被 ported，以便在 web browser 中用 Javascript 来 run，或者作为 mobile device 上的 native app。无论如何，下面是一次 neural network 的 training run 所产生的 output 的部分 transcript。这个 transcript shows 每次 training 的 epoch 之后，被 neural network correctly recognized 的 test images 的 number。正如你所见，仅在一个 single epoch 之后，这就已经 reached 9,129，总共是 10,000，而这个 number 还在继续 grow，

Epoch 0: 9129 / 10000
Epoch 1: 9295 / 10000
Epoch 2: 9348 / 10000
...
Epoch 27: 9528 / 10000
Epoch 28: 9542 / 10000
Epoch 29: 9534 / 10000

也就是说，这个 trained network 给我们的 classification rate 大约是 $95$ percent——在 peak 时是 $95.42$ percent ("Epoch 28")！作为 第一次尝试，这相当令人鼓舞。不过，我应该提醒你， 如果你 run 这些 code，那么你的 results 不一定会 与我的完全相同，因为我们会 initializing 我们的 network， using 的是 (不同的) random weights 和 biases。为了 generate 本章中的 results，我采用了 best-of-three runs。

我们来 rerun 上面的 experiment，changing hidden neurons 的 number 为 $100$。和之前一样，如果你一边阅读一边 running 这些 code， 应该提醒你，它需要相当长的时间来 execute (在我的 machine 上，这个 experiment 的每个 training epoch 都需要 tens of seconds)，所以明智的做法是在 这些 code executes 的同时继续阅读。

\>>> net \= network.Network(\[784, 100, 10\])
\>>> net.SGD(training\_data, 30, 10, 3.0, test\_data\=test\_data)

果然，这 improves 这些 results，使其达到 $96.59$ percent。至少 在这种情况下，using 更多 hidden neurons 有助于我们得到更好的 results\* \*读者反馈表明，这个 experiment 的 results 存在相当大的 variation，而且有些 training runs 给出的 results 要差不少。Using 第 3 章介绍的 techniques 会 greatly reduce 我们的 networks 在不同 training runs 之间的 performance variation。。

当然，为了 obtain 这些 accuracies，我必须对 training 的 epochs 的 number、 mini-batch size，以及 learning rate，即 $\eta$，作出具体的 choices。正如我上面提到的，这些称为 我们的 neural network 的 hyper-parameters，目的是 distinguish 它们 与我们的 learning algorithm 所 learnt 的 parameters (weights 和 biases)。如果我们 choose 的 hyper-parameters 很糟糕，就可能得到不好的 results。例如，假设我们 chosen 的 learning rate 是 $\eta = 0.001$，

\>>> net \= network.Network(\[784, 100, 10\])
\>>> net.SGD(training\_data, 30, 10, 0.001, test\_data\=test\_data)

这些 results 就没那么令人鼓舞了，

Epoch 0: 1139 / 10000
Epoch 1: 1136 / 10000
Epoch 2: 1135 / 10000
...
Epoch 27: 2101 / 10000
Epoch 28: 2123 / 10000
Epoch 29: 2142 / 10000

不过，你可以看到，随着时间推移，network 的 performance 正在 getting slowly better。这提示我们 increasing 这个 learning rate， 比如到 $\eta = 0.01$。如果这样做，我们会得到更好的 results，这又 提示我们再次 increasing 这个 learning rate。(如果作出一次 change 会 improves 情况，就尝试多做一些！) 如果我们重复这样做几次， 最终会得到一个大约为 $\eta = 1.0$ 的 learning rate (并且 也许 fine tune 到 $3.0$)，这与我们之前的 experiments 很 close。因此，尽管我们最初的 hyper-parameters choice 不好，但至少得到了足够的 information，帮助我们 improve 我们对 hyper-parameters 的 choice。

一般来说，debugging 一个 neural network 可能很困难。这在 最初对 hyper-parameters 的 choice produces 不比 random noise 更好的 results 时尤其如此。假设我们尝试之前成功的 30 hidden neuron network architecture，但 learning rate changed 为 $\eta = 100.0$：

\>>> net \= network.Network(\[784, 30, 10\])
\>>> net.SGD(training\_data, 30, 10, 100.0, test\_data\=test\_data)

此时，我们实际上已经走得太远了，learning rate 过于 high：

Epoch 0: 1009 / 10000
Epoch 1: 1009 / 10000
Epoch 2: 1009 / 10000
Epoch 3: 1009 / 10000
...
Epoch 27: 982 / 10000
Epoch 28: 982 / 10000
Epoch 29: 982 / 10000

现在，想象一下我们是第一次遇到这个问题。 当然，从之前的 experiments 中，我们_知道_正确的 做法是 decrease 这个 learning rate。但是，如果我们是第一次 遇到这个问题，那么 output 中就没有多少 能指引我们该怎么做的内容。我们可能不仅担心 learning rate，还会担心 neural network 的其他每个方面。我们 可能会怀疑，我们 initialized 这些 weights 和 biases 的方式，是否 让这个 network 难以 learn？或者，也许我们没有足够的 training data 来获得有意义的 learning？也许我们还没有 run 足够的 epochs？又或者，具有 这种 architecture 的 neural network 根本不可能 learn 来 recognize handwritten digits？也许这个 learning rate 过于 _low_？或者，也许这个 learning rate 过于 high？当你第一次遇到一个问题时，你并不 总能确定。

从中得到的启示是，debugging 一个 neural network 并不是 trivial 的，而且就像普通的 programming 一样，其中自有 门道。你需要学会 debugging 的门道，才能从 neural networks 获得好的 results。更一般地说，我们需要 develop heuristics，来 choosing 好的 hyper-parameters 和好的 architecture。 我们会在全书中详细讨论这些，包括我如何 chose 上面的 hyper-parameters。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap1.html#exercise_420023)

*   尝试 creating 一个只有 two layers 的 network——一个 input 和一个 output layer，没有 hidden layer——具有 784 和 10 neurons， respectively。Train 这个 network，using stochastic gradient descent。 你能 achieve 什么 classification accuracy？

之前，我跳过了 MNIST data 如何被 loaded 的细节。 这很直接。为了完整起见，这里给出 code。 用于 store MNIST data 的 data structures，说明写在 这些 documentation strings 中——都是直接明了的内容，也就是 Numpy `ndarray` objects 的 tuples 和 lists。 (如果你不熟悉 `ndarray`s，可以把它们视为 vectors)：

"""
mnist\_loader
\~~~~~~~~~~~~

A library to load the MNIST image data.  For details of the data
structures that are returned, see the doc strings for \`\`load\_data\`\`
and \`\`load\_data\_wrapper\`\`.  In practice, \`\`load\_data\_wrapper\`\` is the
function usually called by our neural network code.
"""

\#### Libraries
\# Standard library
import cPickle
import gzip

\# Third-party libraries
import numpy as np

def load\_data():
    """Return the MNIST data as a tuple containing the training data,
    the validation data, and the test data.

    The \`\`training\_data\`\` is returned as a tuple with two entries.
    The first entry contains the actual training images.  This is a
    numpy ndarray with 50,000 entries.  Each entry is, in turn, a
    numpy ndarray with 784 values, representing the 28 \* 28 = 784
    pixels in a single MNIST image.

    The second entry in the \`\`training\_data\`\` tuple is a numpy ndarray
    containing 50,000 entries.  Those entries are just the digit
    values (0...9) for the corresponding images contained in the first
    entry of the tuple.

    The \`\`validation\_data\`\` and \`\`test\_data\`\` are similar, except
    each contains only 10,000 images.

    This is a nice data format, but for use in neural networks it's
    helpful to modify the format of the \`\`training\_data\`\` a little.
    That's done in the wrapper function \`\`load\_data\_wrapper()\`\`, see
    below.
    """
    f \= gzip.open('../data/mnist.pkl.gz', 'rb')
    training\_data, validation\_data, test\_data \= cPickle.load(f)
    f.close()
    return (training\_data, validation\_data, test\_data)

def load\_data\_wrapper():
    """Return a tuple containing \`\`(training\_data, validation\_data,
    test\_data)\`\`. Based on \`\`load\_data\`\`, but the format is more
    convenient for use in our implementation of neural networks.

    In particular, \`\`training\_data\`\` is a list containing 50,000
    2-tuples \`\`(x, y)\`\`.  \`\`x\`\` is a 784-dimensional numpy.ndarray
    containing the input image.  \`\`y\`\` is a 10-dimensional
    numpy.ndarray representing the unit vector corresponding to the
    correct digit for \`\`x\`\`.

    \`\`validation\_data\`\` and \`\`test\_data\`\` are lists containing 10,000
    2-tuples \`\`(x, y)\`\`.  In each case, \`\`x\`\` is a 784-dimensional
    numpy.ndarry containing the input image, and \`\`y\`\` is the
    corresponding classification, i.e., the digit values (integers)
    corresponding to \`\`x\`\`.

    Obviously, this means we're using slightly different formats for
    the training data and the validation / test data.  These formats
    turn out to be the most convenient for use in our neural network
    code."""
    tr\_d, va\_d, te\_d \= load\_data()
    training\_inputs \= \[np.reshape(x, (784, 1)) for x in tr\_d\[0\]\]
    training\_results \= \[vectorized\_result(y) for y in tr\_d\[1\]\]
    training\_data \= zip(training\_inputs, training\_results)
    validation\_inputs \= \[np.reshape(x, (784, 1)) for x in va\_d\[0\]\]
    validation\_data \= zip(validation\_inputs, va\_d\[1\])
    test\_inputs \= \[np.reshape(x, (784, 1)) for x in te\_d\[0\]\]
    test\_data \= zip(test\_inputs, te\_d\[1\])
    return (training\_data, validation\_data, test\_data)

def vectorized\_result(j):
    """Return a 10-dimensional unit vector with a 1.0 in the jth
    position and zeroes elsewhere.  This is used to convert a digit
    (0...9) into a corresponding desired output from the neural
    network."""
    e \= np.zeros((10, 1))
    e\[j\] \= 1.0
    return e

我上面说，我们的 program 得到了相当好的 results。这 是什么意思？compared to 什么才算好？有一些 simple 的 (non-neural-network) baseline tests 来 compare against，会很有帮助， 能让我们理解 perform well 是什么意思。当然，其中 simplest 的 baseline 就是 randomly guess 这个 digit。这样大约会在 ten percent 的情况下正确。我们做得比那好得多！

那么，不那么 trivial 的 baseline 呢？我们来尝试一个极其简单的 想法：看看一个 image 有多 _dark_。例如，一个 $2$ 的 image 通常会比一个 $1$ 的 image 明显 darker，只是因为更多 pixels 被 blackened out，正如下面的 examples 所示：

![](../raw/media/d4684241316e6bd812c486ef81516a12dcffab949d9aaf905dc72654b672a3ae.png)

这提示我们 using training data 来 compute average darknesses， 针对每个 digit，$0, 1, 2,\ldots, 9$。当 presented 一个新的 image 时， 我们 compute 这个 image 有多 dark，然后 guess 它是那个 具有 closest average darkness 的 digit。这是一个 simple procedure， 而且很容易 code up，所以我就不明确写出 code 了—— 如果你感兴趣，可以在这个 [GitHub repository](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/mnist_average_darkness.py) 中找到。不过，相较于 random guessing，这有很大的 improvement， 在 $10,000$ 个 test images 中 getting $2,225$ 个 correct，即 $22.25$ percent accuracy。

不难找到其他能 achieve accuracies 的想法，落在 $20$ 到 $50$ percent range 内。再多花一点功夫，就能 get up over $50$ percent。不过，要 get much higher accuracies，use 成熟的 machine learning algorithms 会有所帮助。我们来试试 using 最知名的 algorithms 之一，即 _support vector machine_ 或 _SVM_。如果你还不 熟悉 SVMs，不必担心，我们不需要 理解 SVMs 如何 work 的细节。我们会 use 一个 Python library，名叫 [scikit-learn](http://scikit-learn.org/stable/)， 它为一个 fast C-based library 提供了 simple Python interface，供 SVMs 使用，这个 library 名叫 [LIBSVM](http://www.csie.ntu.edu.tw/~cjlin/libsvm/)。

如果我们 run scikit-learn 的 SVM classifier，using default settings， 那么它会在 10,000 个 test images 中 gets 9,435 个 correct。（code 可以 在 [这里](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/mnist_svm.py)找到。） 相较于我们那个 classifying 一个 image、依据它有多 dark 的 naive approach，这是很大的 improvement。事实上，这意味着 SVM performing roughly as well as 我们的 neural networks，只是稍微 worse 一点。在后续章节中，我们将介绍新的 techniques，它们能 enable 我们 improve 自己的 neural networks，使它们 perform much better than 这个 SVM。

不过，事情还没有结束。这个在 10,000 个中得到 9,435 个的 result 对应的是 scikit-learn 为 SVMs 提供的 default settings。SVMs 有若干 tunable parameters，也可以 search for 那些能 improve 这种 out-of-the-box performance 的 parameters。我不会明确进行 这次 search，而是请你参阅 [这篇 博文](http://peekaboo-vision.blogspot.de/2010/09/mnist-for-ever.html)，作者是 [Andreas Mueller](http://peekaboo-vision.blogspot.ca/)，如果你想了解更多的话。Mueller 表明，只要花些 功夫 optimizing 这个 SVM 的 parameters，就有可能 get 其 performance up above 98.5 percent accuracy。换句话说，一个 well-tuned SVM 只会在大约每 70 个 digit 中的一个上 makes 一个 error。这 相当不错！neural networks 能做得更好吗？

事实上，它们能。目前，well-designed neural networks outperform 所有其他 solving MNIST 的 technique，包括 SVMs。 目前（2013）的 record 是在 10,000 个 images 中 classifying 9,979 个 correctly。这是由 [Li Wan](http://www.cs.nyu.edu/~wanli/)、[Matthew Zeiler](http://www.matthewzeiler.com/)、Sixin Zhang、[Yann LeCun](http://yann.lecun.com/) 和 [Rob Fergus](http://cs.nyu.edu/~fergus/pmwiki/pmwiki.php) 做到的。 本书后面会介绍他们使用的大多数 techniques。在那个 水平上，performance 已经 close to human-equivalent，甚至可以说 better，因为不少 MNIST images 即使对 人类来说，也很难 recognize with confidence，例如：

![](../raw/media/c5e4264c09c137c5527229df11dc996ba9d96a405d6b6fd07b1c03b8932b3bee.png)

我相信你会同意，那些很难 classify！MNIST data set 中有这样的 images， 而 neural networks 竟然还能 accurately classify 那 10,000 个 test images 中除 21 个以外的全部，这很了不起。 通常，在 programming 时，我们认为 solving 一个 complicated problem，比如 recognizing MNIST digits，requires 一个 sophisticated algorithm。不过，即使刚才提到的 Wan _et al_ paper 中的 neural networks， 也只 involve 相当 simple 的 algorithms，它们是 我们在本章见过的 algorithm 的 variations。所有 complexity 都是从 training data 中 learned 的， 而且是 automatically 的。从某种意义上说， 我们的 results，以及那些更 sophisticated 的 papers 中的 results，共同带来的启示是，对于 某些 problems：

sophisticated algorithm $\leq$ simple learning algorithm + good training data.

### [迈向 deep learning](http://neuralnetworksanddeeplearning.com/chap1.html#toward_deep_learning)

虽然我们的 neural network 有令人印象深刻的 performance，但这种 performance 有些神秘。这个 network 中的 weights 和 biases 都是 discovered automatically 的。这意味着我们无法 立即给出 network 如何完成其工作的 explanation。 我们能否找到某种方法，理解我们的 network 在 classifying handwritten digits 时所依据的 principles？而且，given 这些 principles，我们能否 做得更好？

把这些 questions 说得更尖锐一些，假设几十年后， neural networks lead to artificial intelligence (AI)。我们会 理解这样的 intelligent networks 如何 work 吗？也许这些 networks 对我们来说会是 opaque 的，其中的 weights 和 biases 我们无法理解， 因为它们是 learned automatically 的。在 AI research 的早期，人们希望 build 一个 AI 的努力也能帮助 我们理解 intelligence 背后的 principles，或许还能理解 human brain 的 functioning。但也许最终的结果是， 我们既不理解 brain，也不理解 artificial intelligence 如何 works！

为了解答这些 questions，让我们回想一下我在本章开头给出的 对 artificial neurons 的 interpretation，即把它们看作一种 weighing evidence 的方式。假设我们想 determine 一个 image 是否 shows 一张 human face：

图片来源：1。[Ester Inbar](http://commons.wikimedia.org/wiki/User:ST)。2。 未知。3。NASA、ESA、G. Illingworth、D. Magee 和 P. Oesch (University of California, Santa Cruz)、R. Bouwens (Leiden University)，以及 HUDF09 Team。点击图片查看更多 详情。

[![](../raw/media/bf115282c73d39267156cb7501a96401886b75a8ec2ca42f978beef26b0a490f.JPG)](http://commons.wikimedia.org/wiki/File:Kangaroo_ST_03.JPG) [![](../raw/media/58cd50d67940ac8752de02653845da8d51c5e069b4d184324965e4dbe761cf86.jpg)](http://commons.wikimedia.org/wiki/File:Albert_Einstein_at_the_age_of_three_\(1882\).jpg) [![](../raw/media/28102883d79747c710a7d361b87cb65698224da9ec79c98067bcedacbf71ae1d.jpg)](http://commons.wikimedia.org/wiki/File:The_Hubble_eXtreme_Deep_Field.jpg)

我们可以用处理 handwriting recognition 时的相同方式来处理这个 problem——通过 using 这个 image 中的 pixels 作为一个 neural network 的 input，而这个 network 的 output 是一个 single neuron，indicating “是的，这是一张 face”或“不，这不是一张 face”。

假设我们这样做，但并不 using 一个 learning algorithm。相反，我们要尝试 design 一个 network by hand， choosing appropriate weights 和 biases。我们可以怎样着手呢？ 暂时完全不考虑 neural networks，我们可以使用的一个 heuristic 是 decompose 这个 problem into sub-problems：这个 image 的 top left 有一个 eye 吗？它的 top right 有一个 eye 吗？它的 middle 有一个 nose 吗？它的 bottom middle 有一个 mouth 吗？top 有 hair 吗？诸如此类。

如果这些 questions 中有几个的 answers 是“是”，甚至只是 “可能是”，那么我们就会 conclude 这个 image 很可能是一张 face。反过来，如果大多数 questions 的 answers 是“否”， 那么这个 image 很可能就不是一张 face。

当然，这只是一个 rough heuristic，而且它有很多 缺陷。也许这个人是 bald，所以没有 hair。也许 我们只能看到 face 的一部分，或者 face 处于某个 angle，因而一些 facial features 被 obscured。尽管如此，这个 heuristic 提示我们， 如果我们能 using neural networks 来 solve 这些 sub-problems，那么 也许就能通过 combining 处理这些 sub-problems 的 networks，来 build 一个用于 face-detection 的 neural network。 这里给出一种可能的 architecture， 其中 rectangles denoting sub-networks。注意，这并不是 要作为 solving face-detection problem 的 realistic approach；而是为了帮助我们建立关于 networks 如何 function 的 intuition。下面就是这个 architecture：

![](../raw/media/a56e15ac6c53911fd11808a4b608aac73e1ae9038a86aa420ae1ee917ae779cb.png)

这些 sub-networks 也很可能可以被 decomposed。假设 我们正在考虑这个 question：“top left 有一个 eye 吗？” 它可以被 decomposed 为这样的 questions：“有一个 eyebrow 吗？”；“有 eyelashes 吗？”；“有一个 iris 吗？”；诸如 此类。当然，这些 questions 实际上也应 include positional information——“这个 eyebrow 是否在 top left，并且 above 这个 iris？”之类的——不过，我们还是保持 simple。现在， 用来 answer 这个 question“top left 有一个 eye 吗？”的 network 可以被 decomposed：

![](../raw/media/db41e793b9571ce53ab35ef9a96ca358db6ecd4625b6d93e95aa24bbeac04aea.png)

那些 questions 也可以被 broken down，越来越深入，经过 multiple layers。最终，我们处理的会是一些 sub-networks，它们 answer 的 questions 非常 simple，在 single pixels 的层面就能轻松 answered。例如，那些 questions 可能涉及 image 中 particular points 上非常 simple 的 shapes 的 presence 或 absence。这类 questions 可以由 single neurons 来 answered，它们 connected to 这个 image 中的 raw pixels。

最终结果是一个 network，它 breaks down 一个非常 complicated 的 question——这个 image 是否 show 一张 face——成为非常 simple 的 questions，能在 single pixels 的层面得到解答。它是通过 许多 layers 来完成这一点的，其中 early layers answering 非常 simple 而且 specific 的、关于 input image 的 questions，而 later layers building up 一个由越来越 complex 和 abstract 的 concepts 构成的 hierarchy。 具有这种 many-layer structure——two or more hidden layers——的 Networks 被称为 _deep neural networks_。

当然，我还没有说该如何进行这种 recursive decomposition into sub-networks。hand-design 这个 network 中的 weights 和 biases 肯定不切实际。相反，我们希望 use learning algorithms，使 network 能 automatically learn 这些 weights 和 biases——进而也就是 concepts 的 hierarchy——来源是 training data。 Researchers 在 1980s 和 1990s 尝试 using stochastic gradient descent 和 backpropagation 来 train deep networks。不幸的是， 除了少数 special architectures 之外，他们没有多少运气。 这些 networks 会 learn，但非常 slowly，而且 in practice 往往过于 slowly，以至于无法派上用场。

自 2006 以来，一组 techniques 已经被 developed，它们 enable deep neural nets 中的 learning。 这些 deep learning techniques 是 based on stochastic gradient descent 和 backpropagation 的，但也 introduce 新的 ideas。 这些 techniques 已经 enabled much deeper (并且 larger) 的 networks 被 trained - 人们如今通常 train networks， 其中有 5 到 10 个 hidden layers。 而且，事实证明，在许多 problems 上，它们比 shallow neural networks perform far better，后者也就是 networks， 其中只有一个 single hidden layer。 当然，原因是 deep nets 具有 build up 一个 complex hierarchy of concepts 的 ability。 这有点像 conventional programming languages use modular design 和关于 abstraction 的 ideas 来 enable complex computer programs 的 creation 的方式。 Comparing 一个 deep network 与一个 shallow network，有 点像 comparing 一个具有 make function calls 的 ability 的 programming language 与一个没有 make 这类 calls 的 ability 的 stripped down language。 Abstraction 在 neural networks 中 takes 的 form 与在 conventional programming 中有所不同，但它同样重要。
