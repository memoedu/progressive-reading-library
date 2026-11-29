# Deep learning

[原课页](http://neuralnetworksanddeeplearning.com/chap6.html)

在[上一章](http://neuralnetworksanddeeplearning.com/chap5.html)中，我们了解到，deep neural networks 的 train 通常比 shallow neural networks 要 much harder。 这很遗憾，因为我们有充分理由相信， _如果_我们能够 train deep nets，它们就会比 shallow nets 要 much more powerful。 不过，尽管上一章的消息令人 气馁，我们也不会因此停下。 在本章中，我们会 develop techniques，用来 train deep networks，并在 实践中 apply 它们。 我们还会看看更广阔的图景，简要 reviewing 最近在 using deep nets 进行 image recognition、speech recognition 以及其他 applications 方面的进展。 此外，我们还会简短地、 带着推测地看看 neural nets 以及 artificial intelligence 的未来可能会怎样。

本章篇幅很长。 为了方便你阅读，我们先浏览一下。 各节之间的联系并不紧密，所以只要你对 neural nets 有一些基本的 了解，就可以直接跳到自己最感 兴趣的部分。

[本章的主要部分](http://neuralnetworksanddeeplearning.com/chap6.html#convolutional_networks)是一个 introduction，介绍最 widely used 的 deep network types 之一： deep convolutional networks。 我们会详细讲解一个 example - 包括全部 code -，展示如何 using convolutional nets 来 solve 这个 problem， 即 classifying 来自 MNIST data set 的 handwritten digits：

![](../raw/media/7cd50939daad8e476cdba5a0616f0ce81e8e53eaec89baeab03e3f019ad26305.png)

我们对 convolutional networks 的介绍，会从本书前面用于 attack 这个 problem 的 shallow networks 开始。 经过 多次 iterations，我们会 build up 越来越 powerful 的 networks。 在这个 过程中，我们会探索许多 powerful techniques：convolutions、pooling、 使用 GPUs 来进行远多于先前 shallow networks 的 training、training data 的 algorithmic expansion（用来 reduce overfitting）、dropout technique 的使用（同样用来 reduce overfitting）、ensembles of networks 的使用，等等。 最后的 result 将是一个 offers near-human performance 的 system。 在 10,000 个 MNIST test images 中 - 这些 images 在 training 期间没有被 seen！ - 我们的 system 会 classify 其中的 9,967 个，而且是 correctly。 下面先看看那 33 个 misclassified 的 images。 请注意，correct classification 在 右上角；我们 program 的 classification 在右下角：

![](../raw/media/6d5580a2a611731c804188b8fcd1fd548c389810eaff82f8bb960bfad6485e2b.png)

这些 images 中有许多，即使对人来说也很难 classify。 例如，请 Consider 最上面一行的第三个 image。 在我看来，它更像 "9"，而不是官方 classification 所认定的 "8"。 我们的 network 也认为它是 "9"。 这种 "error" 至 少可以理解，甚至也许值得称赞。 我们以一个 [survey 来结束对 image recognition 的讨论，介绍最近一些 引人瞩目的进展](http://neuralnetworksanddeeplearning.com/chap6.html#recent_progress_in_image_recognition)，这些进展是 using networks（尤其是 convolutional nets）进行 image recognition 取得的。

本章剩余部分会从更广阔、 细节较少的视角讨论 deep learning。 我们会 [简短地 survey neural networks 的其他 models](http://neuralnetworksanddeeplearning.com/chap6.html#things_we_didn't_cover_but_which_you'll_eventually_want_to_know)，例如 recurrent neural nets 和 long short-term memory units，以及这些 models 如何能够 被 applied 于 speech recognition、natural language processing 和其他领域的 problems。 我们还会 [推测 neural networks 和 deep learning 的未来](http://neuralnetworksanddeeplearning.com/chap6.html#on_the_future_of_neural_networks)，涉及的想法 从 intention-driven user interfaces，一直到 deep learning 在 artificial intelligence 中的作用。

本章建立在本书前面各章的基础上，运用 并整合 backpropagation、regularization、 softmax function 等思路。 不过，阅读本章并不 需要你已经详细学完前面所有章节。 但 读过介绍 neural networks 的 basics 的[Chapter 1](http://neuralnetworksanddeeplearning.com/chap1.html) 会有所帮助。 当我用到 Chapters 2 至 5 中的 concepts 时， 我会提供链接，方便你在需要时了解它们。

有必要说明本章不涉及哪些内容。 它并不是介绍 最新、最出色的 neural networks libraries 的 tutorial。 我们也不会 training 具有几十个 layers 的 deep networks，来 solve 最 前沿的 problems。 相反，重点在于理解 deep neural networks 背后的一些 core principles，并 applying 它们于 MNIST problem 这个简单、容易理解的情境中。 换句话 说：本章不会直接带你走到研究前沿。 本章以及前面各章的目的，是着重介绍 fundamentals，从而为你理解各种 当前的研究工作做好准备。

### [Introducing convolutional networks](http://neuralnetworksanddeeplearning.com/chap6.html#introducing_convolutional_networks)

在前面几章中，我们 taught 我们的 neural networks，让它们相当出色地 recognizing handwritten digits 的 images：

![](../raw/media/7cd50939daad8e476cdba5a0616f0ce81e8e53eaec89baeab03e3f019ad26305.png)

我们此前使用的 networks 中，adjacent network layers 彼此 fully connected。 也就是说，network 中的每个 neuron 都 connected to adjacent layers 中的每个 neuron：

![](../raw/media/e2c498bbd219c6a0971b8d3b6a11156a5915e02ed69c8946302f01e2f70407ad.png)

具体来说，对于 input image 中的每个 pixel，我们 encoded 这个 pixel 的 intensity as 一个 corresponding neuron 在 input layer 中的 value。 对于我们一直使用的 $28 \times 28$ pixel images，这 means 我们的 network 有 $784$（$= 28 \times 28$）个 input neurons。 然后，我们 trained 这个 network 的 weights 和 biases，使 network 的 output 能够 - 但愿如此！ - correctly identify 这个 input image：'0'、'1'、 '2'、...、'8' 或 '9'。

我们先前的 networks work 得相当好：我们已经 [obtained 一个 classification accuracy，better than 98 percent](http://neuralnetworksanddeeplearning.com/chap3.html#98percent)，using 来自 [MNIST handwritten digit data set](http://neuralnetworksanddeeplearning.com/chap1.html#learning_with_gradient_descent) 的 training and test data。 但仔细想想，使用具有 fully-connected layers 的 networks 来 classify images，其实很奇怪。 原因是 这种 network architecture 并没有 take into account images 的 spatial structure。 例如，它 treats 那些 input pixels 时，对 far apart 和 close together 这两种情况完全一视同仁。 这些 spatial structure 的 concepts 反而必须 inferred from training data。 但如果我们不是从一个 _tabula rasa_ 的 network architecture 开始，而是使用一种 architecture， 尝试利用 spatial structure，会怎样呢？ 在本 节中，我会介绍 _convolutional neural networks_\* \* convolutional neural networks 的起源可以追溯到 1970 年代。 不过， 奠定 convolutional networks 这一现代研究领域的开创性 paper，是 1998 年的 paper， ["Gradient-based learning applied to document recognition"](http://yann.lecun.com/exdb/publis/pdf/lecun-98.pdf)，作者是 Yann LeCun、 Léon Bottou、Yoshua Bengio 和 Patrick Haffner。 此后，LeCun 曾针对 convolutional nets 的 terminology 发表过一个有趣的 [评论](https://www.facebook.com/yann.lecun/posts/10152348155137143) ："像 convolutional nets 这样的 models 中，\[biological\] neural inspiration 非常 tenuous。这就是为什么我称它们为 'convolutional nets'，而不是 'convolutional neural nets'，也解释了为什么我们称 nodes 为 'units'，而 不是 'neurons' "。 尽管有这番评论，convolutional nets 仍 use 许多 与我们迄今研究过的 neural networks 相同的思路： 例如 backpropagation、gradient descent、regularization、 non-linear activation functions，等等。 因此，我们会遵循 通常的做法，认为它们是 neural network 的一种 type。 我会 use 术语 "convolutional neural network" 和 "convolutional net(work)" interchangeably。 我也会 use 术语 "\[artificial\] neuron" 和 "unit" interchangeably。。 这些 networks use 一种特殊的 architecture，它尤其 well-adapted，能够 classify images。 Using 这种 architecture，会让 convolutional networks 的 train 很 fast。 这进而帮助我们 train deep、 many-layer networks，它们非常擅长 classifying images。 如今，deep convolutional networks 或某种 close variant 被 used 于 大多数用于 image recognition 的 neural networks。

Convolutional neural networks use 三个基本思路：_local receptive fields_、_shared weights_ 和 _pooling_。 我们 依次看看这些思路。

**Local receptive fields:** 在前面 shown 的 fully-connected layers 中，inputs 被 depicted as neurons 的一条 vertical line。 对于 convolutional net，把 inputs 想成一个由 neurons 组成的 $28 \times 28$ square 会更有帮助，其中的 values correspond to 我们 using as inputs 的 $28 \times 28$ pixel intensities：

![](../raw/media/836bf585ffe032aef331d943bb4d29632a352e0431e75462ca6eb4a83b02c8ee.png)

和往常一样，我们会 connect input pixels to 一层 hidden neurons。 但我们不会 connect 每个 input pixel to 每个 hidden neuron。 相反，我们只会在 input image 的 small, localized regions 中 make connections。

更准确地说，first hidden layer 中的每个 neuron 都会 connected to input neurons 的一个 small region，例如，一个 $5 \times 5$ region，corresponding to $25$ input pixels。 因此，对于一个 特定的 hidden neuron，我们可能会有如下这样的 connections ：

![](../raw/media/826a49949de66c6dbdd4846910f11e387a60701eaeab56c47cfd9b7ea54433c1.png)

input image 中的那个 region 称为这个 hidden neuron 的 _local receptive field_。 它是 input pixels 上的一个 little window。 每个 connection learns 一个 weight。 而 hidden neuron 也 learns 一个 overall bias。 你可以把那个特定的 hidden neuron 理解为 learning to analyze 它的那个特定 local receptive field。

我们接着 slide 这个 local receptive field across 整个 input image。 对于每个 local receptive field， first hidden layer 中都有一个 different hidden neuron。 为了具体说明这一点，我们先从 位于 top-left corner 的一个 local receptive field 开始：

![](../raw/media/be42d59bfbfffa286f411ece15fb16506d34f3b4919b21b33bcfca6155b1fe0d.png)

然后，我们 slide 这个 local receptive field，幅度为 one pixel to the right （即 one neuron），以 connect 到 second hidden neuron:

![](../raw/media/875870bc4c337f48c9efd1ffca306abc97bb57de1efa4b4952c7bbda15a97479.png)

依此类推，building up 这个 first hidden layer。 注意，如果我们有一幅 $28 \times 28$ input image，以及 $5 \times 5$ local receptive fields， 那么这个 hidden layer 中就会有 $24 \times 24$ neurons。 这 是因为我们只能 move 这个 local receptive field，幅度为 $23$ neurons across（或 $23$ neurons down），再往前就会 colliding with 这个 input image 的 right-hand side（或 bottom）。

我已经展示了 local receptive field 每次 moved one pixel 的 情况。 事实上，有时会使用不同的 _stride length_。 例如，我们可能 move 这个 local receptive field $2$ pixels to the right（或 down），这种情况下，我们会说使用了 $2$ 的 stride length。 在这个 chapter 中，我们大多会坚持使用 stride length $1$，但 值得知道的是，人们有时会 experiment with 不同的 stride lengths\* \*和之前的 chapters 一样，如果我们 有兴趣 trying 不同的 stride lengths，那么就可以使用 validation data 来 pick out 那个 gives best performance 的 stride length。 更多细节请参阅 [之前的 discussion](http://neuralnetworksanddeeplearning.com/chap3.html#how_to_choose_a_neural_network's_hyper-parameters)，其中介绍了如何在 neural network 中 choose hyper-parameters。 同一 approach 也可以用于 choose 这个 local receptive field 的 size - 当然，使用 $5 \times 5$ local receptive field 并没有什么特别之处。 一般而言，当 input images significantly larger than 那些 $28 \times 28$ pixel MNIST images 时，larger local receptive fields 往往会有帮助。。

**Shared weights 和 biases:** 我说过，每个 hidden neuron 都有一个 bias 和 $5 \times 5$ weights，后者 connected to 它的 local receptive field。 我还没提到的是，我们将为 这 $24 \times 24$ hidden neurons 中的每一个使用 _same_ weights 和 bias。 换句话说，对于 $j, k$th hidden neuron，output 是: 

$$
\begin{array}{rcl} \sigma\left(b + \sum_{l=0}^4 \sum_{m=0}^4 w_{l,m} a_{j+l, k+m} \right). \end{array}\tag{125}
$$

 这里，$\sigma$ 是 neural activation function - 也许就是我们在 之前的 chapters 中使用过的 [sigmoid function](http://neuralnetworksanddeeplearning.com/chap1.html#sigmoid_neurons)。 $b$ 是这个 bias 的 shared value。 $w_{l,m}$ 是 一个 $5 \times 5$ shared weights 的 array。 最后，我们用 $a_{x, y}$ 来 denote 位于 position $x, y$ 的 input activation。

这意味着 first hidden layer 中的所有 neurons 都 detect exactly same feature\* \*我还没有 precisely defined feature 这个 notion。 Informally，可以把某个 hidden neuron 所 detected 的 feature 理解为会 cause neuron to activate 的那种 input pattern: 例如，它可能是 image 中的一条 edge， 也可能是其他某种 shape。 ，只不过位于 input image 中不同的 locations。 要理解这为什么合理，假设 weights 和 bias 使得这个 hidden neuron 能够 pick out，比如某个 local receptive field 中的一条 vertical edge。 这种能力在 image 的其他地方也 很可能有用。 因此，在 image 的每一处 apply same feature detector 都会有用。 用稍微 more abstract 的话说，convolutional networks 与 images 的 translation invariance 是 well adapted 的: 比如，move 一张猫的 picture 一小段距离，它仍然是一张猫的 image\* \*事实上， 对于我们一直研究的 MNIST digit classification problem， 这些 images 是 centered 和 size-normalized 的。 因此，MNIST 具有 less translation invariance than 那些可以说是在 "in the wild" 找到的 images。 不过，像 edges 和 corners 这样的 features，仍可能 在 input space 的大部分区域都有用。 。

因此，我们有时会把从 input layer 到 hidden layer 的 map 称作 _feature map_。 我们把 defining 这个 feature map 的 weights 称作 _shared weights_。 我们还把以这种方式 defining 这个 feature map 的 bias 称作 _shared bias_。 人们常说，这些 shared weights 和 bias define 一个 _kernel_ 或 _filter_。 在 literature 中，人们有时会以 略有不同的方式使用这些 terms，因此我不打算说得 more precise；稍后我们会看一些具体的 examples。

我目前描述的 network structure 只能 detect single 种 localized feature。 要进行 image recognition，我们需要 more than one feature map。 因此，一个 complete convolutional layer consists of 多个不同的 feature maps:

![](../raw/media/c10d1caba9bf1ca8487b5abcf857679dfa5f734c321abbd868f47f0b7b9e10c8.png)

在展示的 example 中，有 $3$ feature maps。 每个 feature map 都是 defined by 一个 $5 \times 5$ shared weights 的 set，以及 single shared bias。 结果就是，这个 network 能够 detect $3$ 种不同的 features，而且每个 feature 在整个 image 中都是 detectable 的。

为了让上面的 diagram 保持简洁，我只展示了 $3$ feature maps。 不过，在实践中，convolutional networks 可能使用 more（也许是 many more）feature maps。 早期的 convolutional networks 之一， LeNet-5，使用了 $6$ feature maps，每个都 associated to 一个 $5 \times 5$ local receptive field，以 recognize MNIST digits。 因此，上面展示的 example 实际上已经与 LeNet-5 相当接近。 在这个 chapter 后面 展开的 examples 中，我们会使用具有 $20$ 和 $40$ feature maps 的 convolutional layers。 我们快速看一下 其中一些 learned 的 features\* \*展示的 feature maps 来自我们最后 train 的 convolutional network，参见 [这里](http://neuralnetworksanddeeplearning.com/chap6.html#final_conv)。:

![](../raw/media/cc676f4e3959da827c55f8313710e076170c1c892f89bb386eeba04de2808a4c.png)

这 $20$ images correspond to $20$ 个不同的 feature maps（或 filters， 或 kernels）。 每个 map 都是 represented as 一个 $5 \times 5$ block image， corresponding to 这个 local receptive field 中的 $5 \times 5$ weights。 Whiter blocks mean 一个 smaller（通常是 more negative）的 weight，因此这个 feature map 对 corresponding input pixels 会 responds less。 Darker blocks mean 一个 larger weight，因此这个 feature map 对 corresponding input pixels 会 responds more。 非常粗略地 说，上面的 images 展示了这个 convolutional layer 所 responds to 的 features 的 type。

那么，我们能从这些 feature maps 中 conclude 什么呢？ 显然，这里有 超出我们对 at random 情况预期的 spatial structure: 许多 features 都有清晰的 sub-regions，呈现 light 和 dark。 这说明我们的 network 确实在 learning 某些 related to spatial structure 的内容。 但除此之外，很难看出这些 feature detectors 正在 learning 什么。 当然，我们并不是在 learning，比如， [Gabor filters](http://en.wikipedia.org/wiki/Gabor_filter)，它们 曾用于许多传统的 image recognition approaches。 事实上，现在已经有大量工作致力于更好地理解 convolutional networks 所 learnt 的 features。 如果你有兴趣 继续了解这些工作，我建议从 Matthew Zeiler 和 Rob Fergus 的 paper [Visualizing and Understanding Convolutional Networks](http://arxiv.org/abs/1311.2901)（2013）开始。

sharing weights 和 biases 的一大优势是，它会 greatly reduces 一个 convolutional network 中所涉及的 parameters 的 number。 对于每个 feature map，我们需要 $25 = 5 \times 5$ shared weights，plus 一个 single shared bias。因此，每个 feature map requires $26$ parameters。 如果 我们有 $20$ feature maps，那么 total 就是 $20 \times 26 = 520$ parameters，它们 defining 这个 convolutional layer。 相比之下，假设 我们有一个 fully connected first layer，其中有 $784 = 28 \times 28$ input neurons，以及相对不多的 $30$ hidden neurons，就像我们在 本书前面许多 examples 中使用的那样。 这就是 total $784 \times 30$ weights，plus 额外的 $30$ biases，得到 total $23,550$ parameters。 换句话说，这个 fully-connected layer 会有 more than $40$ times as many parameters as 这个 convolutional layer。

当然，我们实际上无法对 parameters 的 number 进行 direct comparison，因为这两个 models 在本质上有所不同。 不过，intuitively 来看，convolutional layer 对 translation invariance 的使用，似乎很可能会 reduce 它为获得 与 fully-connected model 相同的 performance 所需的 parameters 的 number。 这又会 result in 这个 convolutional model 的 faster training，并最终帮助我们 build deep networks， 使用 convolutional layers。

顺便说一下，_convolutional_ 这个名称来自这样一个事实: Equation [(125)](http://neuralnetworksanddeeplearning.com/chap6.html#eqtn125) 中的 operation 有时被称作 _convolution_。 稍微更 precisely 地说，人们有时会 write 那个 equation 为 $a^1 = \sigma(b + w * a^0)$，其中 $a^1$ denotes 来自某个 feature map 的 output activations 的 set，$a^0$ 是 input activations 的 set，而 $*$ 被称作 convolution operation。 我们 不会深入使用 convolutions 的 mathematics，因此 你不必太担心这种联系。 但至少知道这个名称的由来 还是值得的。

**Pooling layers:** 除了刚刚描述的 convolutional layers， convolutional neural networks 还 contain _pooling layers_。 Pooling layers 通常紧接在 convolutional layers 之后使用。 pooling layers 的作用是 simplify 来自 convolutional layer 的 output 中的 information。

具体来说，一个 pooling layer takes 每个 feature map\* \*这里的 nomenclature 使用得比较 loosely。 尤其是，我在这里用 "feature map" 指的不是这个 convolutional layer 所 computed 的 function，而是这个 layer 所 output 的 hidden neurons 的 activation。 这种 mild abuse of nomenclature 在 research literature 中相当常见。，它们 output from 这个 convolutional layer，而这个 pooling layer prepares 一个 condensed feature map。 例如， pooling layer 中的每个 unit 都可以 summarize 之前那个 layer 中 比如 $2 \times 2$ neurons 的一个 region。 作为一个具体的 example，pooling 的一种常见 procedure 被称作 _max-pooling_。 在 max-pooling 中，一个 pooling unit 只是 outputs $2 \times 2$ input region 中的 maximum activation，如 下方的 diagram 所示:

![](../raw/media/5d5341308453800924ee46213706066f65a0df172b5237b702491bfaf8b31937.png)

注意，由于我们有 $24 \times 24$ neurons 从这个 convolutional layer output，在 pooling 后，我们有 $12 \times 12$ neurons。

如上所述，convolutional layer 通常 involves more than 一个 single feature map。 我们对每个 feature map apply max-pooling separately。 所以，如果有 three feature maps，那么 combined convolutional 和 max-pooling layers 会如下所示：

![](../raw/media/cfa4da2827e7943f5bd21db40b6c51abff2858d4c8128ddbf3163be47875b50f.png)

我们可以把 max-pooling 理解为 network 用来询问某个 given feature 是否在 image 的某个 region 内的任何位置被 found 的一种方式。随后它会 throws away exact positional information。这里的 intuition 是， 一旦某个 feature 被 found，它的 exact location 就不如 它的 rough location relative to 其他 features 那么重要。一个很大的好处是 会有 many fewer 的 pooled features，因此这有助于 reduce 后续 layers 中 needed 的 parameters 的 number。

Max-pooling 不是为 pooling 而 used 的唯一 technique。另一种常见的 approach 被称为 _L2 pooling_。这里，我们不是 taking 一个 $2 \times 2$ region 内的 neurons 的 maximum activation，而是 take 这个 $2 \times 2$ region 中的 activations 的 squares 的 sum 的 square root。虽然细节 different，但 intuition 与 max-pooling 是 similar 的：L2 pooling 是一种 condensing information 的方式，来源是 convolutional layer。在实践中，这两种 techniques 都已经被 广泛 used。有时人们也会 use 其他类型的 pooling operation。如果你确实在尝试 optimize performance，你可以 use validation data 来 compare 几种 different approaches，以进行 pooling，并且 choose 其中 works best 的 approach。不过，我们不 打算操心那种细致的 optimization。

**把这些都放在一起：**我们现在可以把所有这些想法 放在一起，form 一个完整的 convolutional neural network。它与 我们刚才看到的 architecture 是 similar 的，不过还有 一个包含 $10$ output neurons 的 layer 的 addition，它们 corresponding 于 $10$ 个 MNIST digits 的 possible values ('0', '1', '2', _等等_)：

![](../raw/media/c294f0fd622989f0504cc877787f265cb14b75caaad8abf4ba764f6a6095ac81.png)

这个 network begins with $28 \times 28$ input neurons，它们被 used 来 encode MNIST image 的 pixel intensities。接下来，它被 一个 using $5 \times 5$ local receptive field 和 $3$ feature maps 的 convolutional layer followed。其 result 是一个包含 $3 \times 24 \times 24$ hidden feature neurons 的 layer。下一步是一个 max-pooling layer，它被 applied 到 $2 \times 2$ regions，遍及这 $3$ 个 feature maps 中的每一个。其 result 是一个包含 $3 \times 12 \times 12$ hidden feature neurons 的 layer。

这个 network 中最后一个 connections 的 layer 是一个 fully-connected layer。也就是说，这个 layer connects _每个_来自 max-pooled layer 的 neuron 到这 $10$ 个 output neurons 中的每一个。这种 fully-connected architecture 与我们在之前 章节中 used 的是 same 的。不过请注意，在上面的 diagram 中，为了简单起见，我 used 一个 single arrow，而没有 showing 所有 connections。 当然，你可以很容易地想象出这些 connections。

这种 convolutional architecture 与 前面章节中 used 的 architectures 很 different。不过，整体图景是 similar 的：一个由许多 simple units made 的 network，其 behaviors 是由 它们的 weights 和 biases determined 的。而整体目标仍然 相同：use training data 来 train 这个 network 的 weights 和 biases，让这个 network 很好地 classifying input digits。

尤其是，和本书前面一样，我们将 train 我们的 network， using stochastic gradient descent 和 backpropagation。这主要 按照与之前章节完全一样的方式进行。不过，我们 确实需要对 backpropagation procedure make 一些 modifications。 原因是，我们之前的 [关于 backpropagation 的 derivation](http://neuralnetworksanddeeplearning.com/chap2.html) 是针对具有 fully-connected layers 的 networks 的。 幸运的是，为 convolutional 和 max-pooling layers 而 modify 这个 derivation 很直接。如果你想理解 细节，那么我邀请你 work through 下面的 problem。请 注意，这个 problem 会需要一些时间来 work through，除非 你确实已经内化了 [之前关于 backpropagation 的 derivation](http://neuralnetworksanddeeplearning.com/chap2.html)（这种情况下就很容易）。

#### [Problem](http://neuralnetworksanddeeplearning.com/chap6.html#problem_366128)

*   **一个 convolutional network 中的 Backpropagation** backpropagation 的核心 equations， 对于具有 fully-connected layers 的 network 而言， 是 [(BP1)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP1)\-[(BP4)](http://neuralnetworksanddeeplearning.com/chap2.html#eqtnBP4) ([link](http://neuralnetworksanddeeplearning.com/chap2.html#backpropsummary))。Suppose 我们有一个 network，它 containing 一个 convolutional layer、一个 max-pooling layer，以及一个 fully-connected output layer，就像上面讨论过的 network。 backpropagation 的 equations 是如何 modified 的？

### [实践中的 Convolutional neural networks](http://neuralnetworksanddeeplearning.com/chap6.html#convolutional_neural_networks_in_practice)

我们现在已经了解了 convolutional neural networks 背后的核心思路。 让我们通过 implementing 一些 convolutional networks，并 applying 它们来处理 MNIST digit classification problem，看看它们在实践中如何 work。我们为此要 use 的 program 叫做 `network3.py`，它是 programs `network.py` 和 `network2.py` 的一个 improved version，后两者是在前面 章节中 developed 的\* \*还要注意，`network3.py` incorporates 一些思路， 它们来自 Theano library 关于 convolutional neural nets 的 documentation （尤其是对 [LeNet-5](http://deeplearning.net/tutorial/lenet.html) 的 implementation）、来自 Misha Denil 的 [dropout 的 implementation](https://github.com/mdenil/dropout)， 以及来自 [Chris Olah](http://colah.github.io)。。如果你想 跟着做，可以找到 code， [在 GitHub 上](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/network3.py)。注意，我们会在下一节 work through `network3.py` 本身的 code。在本节中，我们会 use `network3.py` 作为一个 library 来 build convolutional networks。

programs `network.py` 和 `network2.py` 被 implemented， using Python 和 matrix library Numpy。那些 programs worked from first principles，并且直接深入了 backpropagation、stochastic gradient descent 等内容的细节。不过，既然 我们已经理解了这些细节，对于 `network3.py`，我们将 use 一个被称为 [Theano](http://deeplearning.net/software/theano/) 的 machine learning library\* \*参见 [Theano: 一个 Python 中的 CPU 和 GPU Math Expression Compiler](http://www.iro.umontreal.ca/~lisa/pointeurs/theano_scipy2010.pdf)，作者是 James Bergstra、Olivier Breuleux、Frederic Bastien、Pascal Lamblin、Ravzan Pascanu、Guillaume Desjardins、Joseph Turian、David Warde-Farley， 以及 Yoshua Bengio (2010)。Theano 也是流行的 [Pylearn2](http://deeplearning.net/software/pylearn2/) 和 [Keras](http://keras.io/) neural networks libraries 的 basis。其他 在撰写本文时流行的 neural nets libraries include [Caffe](http://caffe.berkeleyvision.org) 和 [Torch](http://torch.ch)。 。Using Theano 让 为 convolutional neural networks implement backpropagation 变得容易，因为它 会 automatically computes 所有 involved 的 mappings。Theano 也 比我们之前的 code faster 很多（之前的 code 被 written 成容易 理解，而不是 fast），这使得 train more complex networks 变得可行。尤其是，Theano 的一个很好的 feature 是， 它可以在 CPU 上 run code，或者在有 GPU 时用 GPU。在 GPU 上 Running 会 provides 一个 substantial speedup，而且同样有助于让 train more complex networks 变得可行。

如果你想跟着做，那么你需要 get Theano running 于 你的 system 上。要 install Theano，请遵循 这个 project 的 [homepage](http://deeplearning.net/software/theano/) 上的 instructions。 接下来的 examples 是 run using Theano 0.6 的\* \*在我 发布这一章时，Theano 当前的 version 已经 changed 到 version 0.7。事实上，我已经在 Theano 0.7 下 rerun 这些 examples，并 get 与正文中 reported 的 results 极为 similar 的 results。。其中一些 在没有 GPU 的 Mac OS X Yosemite 下 run。一些在 配有 NVIDIA GPU 的 Ubuntu 14.04 上 run。还有一些 experiments 被 run， 在这两种环境下都有。要 get `network3.py` running，你需要 set 这个 `GPU` flag 为 `True` 或 `False`（视情况而定），位置是在 `network3.py` source 中。除此之外，要 get Theano up and running 于 GPU，你可能会发现 [这里的 instructions](http://deeplearning.net/software/theano/tutorial/using_gpu.html) 很有帮助。web 上也有 tutorials， 通过 using Google 很容易找到，可以帮助你 get 一切 working。如果 你没有 available locally 的 GPU，那么你也许想了解一下 [Amazon Web Services](http://aws.amazon.com/ec2/instance-types/) 的 EC2 G2 spot instances。注意，即使有 GPU，code 仍会需要 一些时间来 execute。许多 experiments 需要从 minutes 到 hours 来 run。在 CPU 上，run 那些 most complex 的 experiments 可能需要 days。和之前的章节一样，我建议 setting 一切 running，然后继续阅读，偶尔回来 check code 的 output。如果你在 using CPU，你也许想 reduce 那些 more complex 的 experiments 的 training epochs 的 number，或者 也许完全 omit 它们。

为了得到一个 baseline，我们先从一个 shallow architecture 开始，它只 using 一个 single hidden layer，其中 containing $100$ hidden neurons。我们会 train 共 $60$ epochs，using 一个 learning rate 为 $\eta = 0.1$、mini-batch size 为 $10$ 的设置，而且不使用 regularization。开始吧\* \*本节 experiments 的 Code 可以在 [这个 script 中](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/conv.py)找到。请注意，script 中的 code 只是 duplicates 并 parallels 本节的 discussion。  
  
还请注意， 在本节中，我一直 explicitly specified training epochs 的 number。这样做是为了说清楚我们是如何 training 的。在实际操作中，值得 use [early stopping](http://neuralnetworksanddeeplearning.com/chap3.html#early_stopping)，也就是， 在 validation set 上 tracking accuracy，并在 我们确信 validation accuracy 已 stopped improving 时 stopping training。：

\>>> import network3
\>>> from network3 import Network
\>>> from network3 import ConvPoolLayer, FullyConnectedLayer, SoftmaxLayer
\>>> training\_data, validation\_data, test\_data \= network3.load\_data\_shared()
\>>> mini\_batch\_size \= 10
\>>> net \= Network(\[
        FullyConnectedLayer(n\_in\=784, n\_out\=100),
        SoftmaxLayer(n\_in\=100, n\_out\=10)\], mini\_batch\_size)
\>>> net.SGD(training\_data, 60, mini\_batch\_size, 0.1, 
            validation\_data, test\_data)

我 obtained 的 best classification accuracy 为 $97.80$ percent。这是 在 `test_data` 上的 classification accuracy，其 evaluated 时所处的 training epoch，是我们在 `validation_data` 上得到 best classification accuracy 的那个。Using validation data 来决定何时 evaluate test accuracy，有助于避免 overfitting 到 test data （参见这段关于 validation data 用法的[先前的 discussion](http://neuralnetworksanddeeplearning.com/chap3.html#validation_explanation)）。下面我们会沿用这种做法。你的 results 可能会 vary slightly，因为 network 的 weights 和 biases 是 randomly initialized 的\* \*事实上，在这次 experiment 中，我实际做了三次 separate runs，每次都在 training 一个 采用这种 architecture 的 network。随后，我 reported 的 test accuracy corresponded to 这三次 runs 中任何一次的 best validation accuracy。Using multiple runs 有助于 reduce results 的 variation，这 在 comparing 许多 architectures 时很有用，我们现在做的正是如此。 除非另有说明，下面我一直沿用这个 procedure。实际操作中， 它对 obtained 的 results 影响很小。。

这个 $97.80$ percent accuracy 与先前在 [Chapter 3](http://neuralnetworksanddeeplearning.com/chap3.html#chap3_98_04_percent) 中 得到的 $98.04$ percent accuracy 是 close 的， 当时 using 的是 similar network architecture 和 learning hyper-parameters。 具体来说，两个 examples 都 used 一个 shallow network，其中有一个 single hidden layer，containing $100$ hidden neurons。两者也都 trained 了 $60$ epochs，used 的 mini-batch size 为 $10$，learning rate 为 $\eta = 0.1$。

不过，先前的 network 有两处 differences。首先， 我们 [regularized](http://neuralnetworksanddeeplearning.com/chap3.html#overfitting_and_regularization) 了先前的 network，以帮助 reduce overfitting 的 effects。Regularizing 当前的 network 确实会 improve accuracies，但 gain 很小，因此我们会暂且搁置 regularization，稍后再考虑。其次，先前 network 的 final layer used sigmoid activations 和 cross-entropy cost function，而当前的 network uses 一个 softmax final layer，以及 log-likelihood cost function。正如 Chapter 3 中[explained](http://neuralnetworksanddeeplearning.com/chap3.html#softmax) 的那样，这个 change 并不大。我做这个 switch 并没有什么特别深刻的理由 ——主要是因为 softmax plus log-likelihood cost 在 现代的 image classification networks 中更常见。

我们能否 using 一个 deeper network architecture，do better than 这些 results？

我们先来 inserting 一个 convolutional layer，就放在 network 的最开头。我们会 use $5$ by $5$ local receptive fields、stride length 为 $1$ 的设置，以及 $20$ feature maps。我们还会 insert 一个 max-pooling layer，它 using $2$ by $2$ pooling windows 来 combines features。 所以，整体的 network architecture 看起来很像上一节 讨论的 architecture，但多了一个 fully-connected layer：

![](../raw/media/4c293833f6ad54334ec1f35252c5727e54aedf99c243aef661134f8f93367847.png)

在这个 architecture 中，我们可以认为 convolutional 和 pooling layers 在 learning 关于 input training image 中 local spatial structure 的内容，而后面的 fully-connected layer 则在一个 more abstract level 上 learns，integrating 来自整个 image 各处的 global information。这是 convolutional neural networks 中一种常见的 pattern。

我们来 train 这样一个 network，看看它如何 performs\* \*我在这里 继续 use 了 $10$ 的 mini-batch size。事实上，正如我们 [先前讨论的](http://neuralnetworksanddeeplearning.com/chap3.html#mini_batch_size)，或许可以 using larger mini-batches 来 speed up training。我继续 use 相同的 mini-batch size，主要是为了与 前面各章的 experiments 保持一致。：

\>>> net \= Network(\[
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 1, 28, 28), 
                      filter\_shape\=(20, 1, 5, 5), 
                      poolsize\=(2, 2)),
        FullyConnectedLayer(n\_in\=20\*12\*12, n\_out\=100),
        SoftmaxLayer(n\_in\=100, n\_out\=10)\], mini\_batch\_size)
\>>> net.SGD(training\_data, 60, mini\_batch\_size, 0.1, 
            validation\_data, test\_data)   

这样我们就得到了 $98.78$ percent accuracy，相比之前的任何 results，这都是相当大的 improvement。事实上，我们已经 reduced 了 error rate，幅度为 better than a third，这是很大的 improvement。

在 specifying network structure 时，我曾 treated convolutional 和 pooling layers 为一个 single layer。它们究竟被 regarded 为 separate layers，还是一个 single layer，在一定程度上取决于 个人偏好。`network3.py` treats 它们为一个 single layer，因为这 让 `network3.py` 的 code 稍微更 compact。不过， 如果愿意，可以很容易地 modify `network3.py`，使这些 layers 能够被 specified separately。

#### [Exercise](http://neuralnetworksanddeeplearning.com/chap6.html#exercise_683491)

*   如果你 omit fully-connected layer，而只 use convolutional-pooling layer 和 softmax layer，你会得到怎样的 classification accuracy？fully-connected layer 的 inclusion 有帮助吗？

我们能否 improve on 这个 $98.78$ percent classification accuracy？

我们来试试 inserting 一个 second convolutional-pooling layer。我们会让 这个 insertion 位于现有的 convolutional-pooling layer 与 fully-connected hidden layer 之间。同样，我们会 use 一个 $5 \times 5$ local receptive field，并在 $2 \times 2$ regions 上 pool。我们来看看， 当我们 using 与之前 similar 的 hyper-parameters 来 train 时，会发生什么：

\>>> net \= Network(\[
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 1, 28, 28), 
                      filter\_shape\=(20, 1, 5, 5), 
                      poolsize\=(2, 2)),
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 20, 12, 12), 
                      filter\_shape\=(40, 20, 5, 5), 
                      poolsize\=(2, 2)),
        FullyConnectedLayer(n\_in\=40\*4\*4, n\_out\=100),
        SoftmaxLayer(n\_in\=100, n\_out\=10)\], mini\_batch\_size)
\>>> net.SGD(training\_data, 60, mini\_batch\_size, 0.1, 
            validation\_data, test\_data)        

我们又一次得到了 improvement：现在达到了 $99.06$ percent classification accuracy！

此时，自然会想到两个问题。第一个 问题是：apply 一个 second convolutional-pooling layer 究竟是什么意思？事实上，你可以认为这个 second convolutional-pooling layer 的 input 是 $12 \times 12$ 个 “images”，其中的“pixels” represent 原始 input image 中 特定 localized features 的 presence（或 absence）。因此，你可以 认为这个 layer 的 input 是原始 input image 的一个版本。这个版本是 abstracted 且 condensed 的，但仍有许多 spatial structure，因此 use 一个 second convolutional-pooling layer 是合理的。

这个看法令人满意，但也引出了第二个 问题。前一个 layer 的 output 涉及 $20$ 个 separate feature maps，因此 second convolutional-pooling layer 有 $20 \times 12 \times 12$ 个 inputs。 这就好像有 $20$ 个 separate images input 到 convolutional-pooling layer，而不是像 first convolutional-pooling layer 那样只有一个 single image。second convolutional-pooling layer 中的 neurons 应该如何 respond to 这些 multiple input images？事实上，我们会允许这个 layer 中的每个 neuron learn from 它的 local receptive field 中 _all_ $20 \times 5 \times 5$ 个 input neurons。 说得更通俗些：second convolutional-pooling layer 中的 feature detectors 可以 access 前一个 layer 的 _all_ features，但仅限于它们各自的 特定 local receptive field 内\* \*如果 input images 是 color 的， first layer 中就会出现这个问题。在这种情况下，每个 pixel 会有 3 个 input features，corresponding to input image 中的 red、green 和 blue channels。因此，我们会允许 feature detectors access 全部 color information，但仅限于 给定的 local receptive field 内。。

#### [Problem](http://neuralnetworksanddeeplearning.com/chap6.html#problem_834310)

*   **Using tanh activation function** 在本书前面， 我曾几次提到一些 arguments，认为 [tanh function](http://neuralnetworksanddeeplearning.com/chap3.html#other_models_of_artificial_neuron) 可能是比 sigmoid function 更好的 activation function。我们一直没有按那些建议去做，因为 使用 sigmoid 已经取得了很多进展。但现在，我们来 试着做一些 experiments，以 tanh 作为 activation function。试着 training 这个 network，在 convolutional 和 fully-connected layers 中采用 tanh activations\* \*请注意，你可以 pass `activation_fn=tanh` 作为一个 parameter 给 `ConvPoolLayer` 和 `FullyConnectedLayer` classes。。 开始时采用与 sigmoid network 相同的 hyper-parameters，但 train $20$ epochs，而不是 $60$。你的 network perform 得怎么样？如果继续到 $60$ epochs 呢？试着 plotting tanh- 和 sigmoid-based networks 两者的 per-epoch validation accuracies，一直到 $60$ epochs。如果你的 results 与我的 similar，你会发现 tanh networks 的 train 会稍微 faster，但 final accuracies 非常 similar。你能解释 为什么 tanh network 可能 train faster 吗？你能否让 sigmoid 达到 similar 的 training speed，也许可以通过 changing learning rate，或者做一些 rescaling\* \*回想一下 $\sigma(z) = (1+\tanh(z/2))/2$， 或许能给你一些启发。？ 试着对 learning hyper-parameters 或 network architecture 做 half-dozen iterations，寻找能让 tanh superior 于 sigmoid 的方法。_Note：这是一个 open-ended problem。 就我个人而言，我在 switching 到 tanh 时没有发现太多 advantage， 不过我尚未 experimented exhaustively，也许你能 找到一种方法。无论如何，稍后我们会发现 switching 到 rectified linear activation function 的一个 advantage，因此我们 不会再更深入地探讨 tanh 的 use。_

**Using rectified linear units:** 我们到 目前 developed 的 network，实际上是以下 seminal 1998 paper\* \*["Gradient-based learning applied to document recognition"](http://yann.lecun.com/exdb/publis/pdf/lecun-98.pdf)，作者是 Yann LeCun、 Léon Bottou、Yoshua Bengio 和 Patrick Haffner (1998)。细节上有许多差异，但总体而言， 我们的 network 与这篇 paper 中 described 的 networks 相当 similar。 中 used 的 networks 之一的 variant；这篇 paper introducing 了 MNIST problem，那个 network known as LeNet-5。 它是进一步 experimentation，以及逐步建立 理解和直觉的良好基础。尤其是，我们有许多方式 可以 vary 这个 network，以尝试 improve 我们的 results。

首先，让我们 change 我们的 neurons，使其不再 using 一个 sigmoid activation function，而是 use [rectified linear units](http://neuralnetworksanddeeplearning.com/chap3.html#other_models_of_artificial_neuron)。也就是说，我们会 use activation function $f(z) \equiv \max(0, z)$。我们会 train $60$ epochs，learning rate 为 $\eta = 0.03$。我还发现，use 一些 [l2 regularization](http://neuralnetworksanddeeplearning.com/chap3.html#overfitting_and_regularization) 会有一点帮助，其中 regularization parameter 为 $\lambda = 0.1$:

\>>> from network3 import ReLU
\>>> net \= Network(\[
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 1, 28, 28), 
                      filter\_shape\=(20, 1, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 20, 12, 12), 
                      filter\_shape\=(40, 20, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        FullyConnectedLayer(n\_in\=40\*4\*4, n\_out\=100, activation\_fn\=ReLU),
        SoftmaxLayer(n\_in\=100, n\_out\=10)\], mini\_batch\_size)
\>>> net.SGD(training\_data, 60, mini\_batch\_size, 0.03, 
            validation\_data, test\_data, lmbda\=0.1)

我 obtained 了 $99.23$ percent 的 classification accuracy。这相比 sigmoid results ($99.06$) 是一个 modest improvement。不过， 在我的所有 experiments 中，我发现 networks based on rectified linear units consistently outperformed networks based on sigmoid activation functions。对于这个 problem，moving to rectified linear units 似乎确实有 gain。

是什么让 rectified linear activation function better than sigmoid 或 tanh functions？目前，我们对这个问题的答案 还理解不足。事实上，rectified linear units 直到过去几年才开始 widely used。它们最近被采用的原因 是 empirical：有几个人 tried rectified linear units，往往是凭直觉或 heuristic arguments\* \*一个 常见的 justification 是：与 sigmoid neurons 不同，$\max(0, z)$ 在 limit of large $z$ 下不会 saturate，这有助于 rectified linear units continue learning。这个 argument 就其所述而言 是合理的，但它很难算是详细的 justification，更像是一个自圆其说的 故事。请注意，我们此前已经在 [Chapter 2](http://neuralnetworksanddeeplearning.com/chap2.html#saturation) 中 discussed 过 saturation 带来的 problems。。他们在 classifying benchmark data sets 时得到了好的 results，这种做法也就传播开来了。 在理想的世界里，我们会有一个 theory，告诉我们针对哪种 application 该 pick 哪种 activation function。但目前，我们离这样的世界还 很远。如果通过更好地选择 activation function，能够 obtained 进一步的重大 improvements，我一点也不会惊讶。 我也期待在未来几十年里， activation functions 的强大 theory 会得到 developed。如今，我们 仍然不得不依靠理解尚不充分的 rules of thumb 和经验。

**Expanding 这些 training data:** 另一种我们可以寄希望于 improve 我们的 results 的方式，是 algorithmically expanding 这些 training data。 一个简单的 expanding 这些 training data 的办法，是 displace 每张 training image，幅度为一个 single pixel，可以 up one pixel、down one pixel、 left one pixel 或 right one pixel。我们可以通过在 shell prompt 中 running program `expand_mnist.py` 来做到这一点\* \*`expand_mnist.py` 的 code 可以在 [这里](https://github.com/mnielsen/neural-networks-and-deep-learning/blob/master/src/expand_mnist.py)找到。:

 
$ python expand\_mnist.py

Running 这个 program 会 takes 那 $50,000$ 张 MNIST training images，并 prepares 一个 expanded training set，其中有 $250,000$ 张 training images。我们 随后可以 use 这些 training images 来 train 我们的 network。我们会 use 与上面相同的 network，其中使用 rectified linear units。在我最初的 experiments 中，我 reduced 了 number of training epochs——这很 合理，因为我们正在 training，所用的是 $5$ times as much data。但事实 证明，expanding 这些 data 会 considerably reduce overfitting 的 effect。 因此，在一番 experimentation 后，我最终又 恢复了 training $60$ epochs。不管怎样，让我们 train:

\>>> expanded\_training\_data, \_, \_ \= network3.load\_data\_shared(
        "../data/mnist\_expanded.pkl.gz")
\>>> net \= Network(\[
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 1, 28, 28), 
                      filter\_shape\=(20, 1, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 20, 12, 12), 
                      filter\_shape\=(40, 20, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        FullyConnectedLayer(n\_in\=40\*4\*4, n\_out\=100, activation\_fn\=ReLU),
        SoftmaxLayer(n\_in\=100, n\_out\=10)\], mini\_batch\_size)
\>>> net.SGD(expanded\_training\_data, 60, mini\_batch\_size, 0.03, 
            validation\_data, test\_data, lmbda\=0.1)

Using 这些 expanded training data，我 obtained 了 $99.37$ percent 的 training accuracy。因此，这个近乎微不足道的改动带来了 classification accuracy 的 substantial improvement。事实上，正如我们此前 [discussed 过的](http://neuralnetworksanddeeplearning.com/chap3.html#other_techniques_for_regularization)，algorithmically expanding 这些 data 的思路还可以 进一步延伸。这里稍微提醒一下此前 discussion 中某些 results 的大致情况：在 2003，Simard、Steinkraus 和 Platt\* \*[Best Practices for Convolutional Neural Networks Applied to Visual Document Analysis](http://dx.doi.org/10.1109/ICDAR.2003.1227801)，作者是 Patrice Simard、Dave Steinkraus 和 John Platt (2003)。 improved 他们的 MNIST performance 至 $99.6$ percent， using 一个在其他方面与我们的非常 similar 的 neural network，using two convolutional-pooling layers，followed by 一个 hidden fully-connected layer，其中有 $100$ neurons。他们的 architecture 在细节上有一些 差异——例如，他们没有 using rectified linear units 的优势——但他们的 improved performance 的关键在于 expanding 这些 training data。他们通过 rotating、translating 和 skewing 这些 MNIST training images 做到了这一点。他们 还 developed 了一个 "elastic distortion" 的 process，这是一种 emulating 人在写字时 hand muscles undergo 的 random oscillations 的方式。 通过 combining 所有这些 processes，他们 substantially increased 了 其 training data 的 effective size，也正是这样，他们 achieved 了 $99.6$ percent accuracy。

#### [Problem](http://neuralnetworksanddeeplearning.com/chap6.html#problem_437600)

*   convolutional layers 的思路，是在各个 images 上以 invariant 的 方式 behave。因此，可能令人惊讶的是，我们的 network 能够 learn 得更多，而我们所做的仅仅是 translate 那些 input data。你能 explain 为什么这其实很合理吗？

**Inserting 一个额外的 fully-connected layer:** 我们还能做得 更好吗？一种可能是 use 与 上面完全相同的 procedure，但 expand 这个 fully-connected layer 的 size。我 tried $300$ 和 $1,000$ neurons，obtaining 的 results 为 $99.46$ 和 $99.43$ percent，respectively。这很有意思，但相比此前的 result ($99.37$ percent)， 还算不上真正令人信服的胜出。

adding 一个额外的 fully-connected layer 怎么样？让我们试试 inserting 一个额外的 fully-connected layer，这样我们就有了 two $100$\-hidden neuron fully-connected layers:

\>>> net \= Network(\[
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 1, 28, 28), 
                      filter\_shape\=(20, 1, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 20, 12, 12), 
                      filter\_shape\=(40, 20, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        FullyConnectedLayer(n\_in\=40\*4\*4, n\_out\=100, activation\_fn\=ReLU),
        FullyConnectedLayer(n\_in\=100, n\_out\=100, activation\_fn\=ReLU),
        SoftmaxLayer(n\_in\=100, n\_out\=10)\], mini\_batch\_size)
\>>> net.SGD(expanded\_training\_data, 60, mini\_batch\_size, 0.03, 
            validation\_data, test\_data, lmbda\=0.1)

这样做之后，我 obtained 了 $99.43$ percent 的 test accuracy。这个 expanded net 再次没有带来多大帮助。Running 类似的 experiments，使用 fully-connected layers containing $300$ 和 $1,000$ neurons，会 yields $99.48$ 和 $99.47$ percent 的 results。这很鼓舞人心，但仍然 算不上真正决定性的胜出。

这是怎么回事？难道 expanded 或额外的 fully-connected layers 确实对 MNIST 没有帮助？还是说， 我们的 network 有做得更好的 capacity，但我们进行 learning 的方式不对？例如，也许我们可以 use stronger regularization techniques 来 reduce 这种 tendency to overfit。 一种可能是 [dropout](http://neuralnetworksanddeeplearning.com/chap3.html#other_techniques_for_regularization) technique，它此前在 Chapter 3 中 introduced 过。回想一下， dropout 的基本思路，是在 training 这个 network 时 at random 地 remove individual activations。这使这个 model 对 individual pieces of evidence 的 loss 更 robust，因此更不容易 rely on training data 的特定 idiosyncracies。让我们试试 applying dropout 于最后的 fully-connected layers:

\>>> net \= Network(\[
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 1, 28, 28), 
                      filter\_shape\=(20, 1, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        ConvPoolLayer(image\_shape\=(mini\_batch\_size, 20, 12, 12), 
                      filter\_shape\=(40, 20, 5, 5), 
                      poolsize\=(2, 2), 
                      activation\_fn\=ReLU),
        FullyConnectedLayer(
            n\_in\=40\*4\*4, n\_out\=1000, activation\_fn\=ReLU, p\_dropout\=0.5),
        FullyConnectedLayer(
            n\_in\=1000, n\_out\=1000, activation\_fn\=ReLU, p\_dropout\=0.5),
        SoftmaxLayer(n\_in\=1000, n\_out\=10, p\_dropout\=0.5)\], 
        mini\_batch\_size)
\>>> net.SGD(expanded\_training\_data, 40, mini\_batch\_size, 0.03, 
            validation\_data, test\_data)

Using 这个方法，我们 obtain 了 $99.60$ percent 的 accuracy，相比我们此前的 results， 这是一个 substantial improvement，尤其是相比我们的主要 benchmark，即那个有 $100$ hidden neurons 的 network，我们在其中 achieved 了 $99.37$ percent。

有两处改动值得注意。

首先，我 reduced number of training epochs 至 $40$：dropout reduced 了 overfitting，因此我们 learned faster。

其次，这些 fully-connected hidden layers 有 $1,000$ neurons，而不是 此前 used 的 $100$。当然，dropout 在 training 时 effectively omits 了许多 neurons，因此有一些 expansion 是预料之中的。事实 上，我 tried 了同时涉及 $300$ 和 $1,000$ hidden neurons 的 experiments， 并 obtained 了 (very slightly) better validation performance，使用的是 $1,000$ hidden neurons。

**Using 一个 ensemble of networks:** 要进一步 improve performance，一个简单的办法是 create 几个 neural networks，然后 让它们 vote 来 determine best classification。例如，Suppose， 我们按照上面的 prescription trained 了 $5$ 个不同的 neural networks， 每个都 achieving accuracies near to $99.6$ percent。尽管这些 networks 都会有 similar accuracies， 它们却很可能 make 不同的 errors，因为它们有不同的 random initializations。以下想法似乎是合理的：在我们的 $5$ networks 之间 taking a vote，或许能够 yield 一个 classification better than 任何 individual network。

这听起来好得令人难以置信，但这种 ensembling 是 neural networks 和其他 machine learning techniques 中都很常见的 trick。而且，它确实 yield 了进一步的 improvements：我们最终 有了 $99.67$ percent accuracy。换句话说，我们的 ensemble of networks classifies all but $33$ of 这 $10,000$ 张 test images correctly。

test set 中剩余的 errors 在下方 shown。位于 右上角的 label 是 correct classification，依据是 MNIST data；而右下角则是我们的 ensemble of nets output 的 label:

![](../raw/media/6d5580a2a611731c804188b8fcd1fd548c389810eaff82f8bb960bfad6485e2b.png)

值得仔细看看这些。前两个 digits，一个 6 和一个 5，确实是我们 ensemble 的 genuine errors。不过，它们也是 可以理解的 errors，是人也完全可能犯的那种。那个 6 真的很像一个 0，而那个 5 很像一个 3。第三幅 image 据说是一个 8，但在我看来其实更像一个 9。所以 这里我站在 network ensemble 这一边：我觉得它做得 比最初写这个 digit 的人更好。另一方面，第四幅 image，也就是那个 6，看起来确实被我们的 networks classified badly。

诸如此类。在大多数情况下，我们 networks 的 choices 看起来至少 是合理的，而在某些情况下，它们 classifying 的表现 比原本写这个 digit 的人还要好。总体而言，我们的 networks 提供了 exceptional performance，尤其是考虑到它们还 正确地 classified 了没有展示出来的 9,967 幅 images。在这样的 背景下，这里的少数明显 errors 看起来相当可以理解。即便 是细心的人，偶尔也会犯错。因此，我认为只有 极其细心而且做事有条不紊的人才能做得好得多。我们的 network 正在接近 human performance。

**为什么我们只对 fully-connected layers applied dropout：**如果 你仔细看上面的 code，就会注意到，我们 applied dropout 的对象只有 network 的 fully-connected section，而不是 convolutional layers。原则上，我们也可以对 convolutional layers apply 类似的 procedure 。但实际上没有必要：这些 convolutional layers 具有 considerable inbuilt resistance to overfitting。原因是 shared weights mean， convolutional filters 被迫从整个 image 中 learn。这使它们不太容易 pick up on training data 中的 local idiosyncracies。 因此，apply 其他 regularizers 的必要性就更小了， 例如 dropout。

**更进一步：**在 MNIST 上仍然可以进一步 improve performance 。Rodrigo Benenson 整理了一个 [信息丰富的 summary 页面](http://rodrigob.github.io/are_we_there_yet/build/classification_datasets_results.html)，展示了这些年来的进展，并附有 papers 的链接。其中许多 papers use deep convolutional networks， 思路与我们一直在使用的 networks 类似。如果你深入阅读 这些 papers，就会发现许多有趣的 techniques，而且你可能会喜欢 implementing 其中一些。如果你这样做，明智的做法是从 一个可以 trained quickly 的 simple network 开始 implementation， 这会帮助你更快地理解究竟发生了什么。

对于这些近期工作，我基本上不打算作 survey。但我 忍不住要破例介绍一个。这是一篇 2010 年的 paper，作者是 Cireșan、 Meier、Gambardella 和 Schmidhuber\* \*[Deep, Big, Simple Neural Nets Excel on Handwritten Digit Recognition](http://arxiv.org/abs/1003.0358)，作者为 Dan Claudiu Cireșan、Ueli Meier、Luca Maria Gambardella 和 Jürgen Schmidhuber（2010）。。我喜欢这篇 paper 的地方在于它非常 simple 。这个 network 是一个 many-layer neural network，只使用 fully-connected layers（没有 convolutions）。他们最成功的 network 具有分别 containing $2,500$、$2,000$、$1,500$、 $1,000$ 和 $500$ 个 neurons 的 hidden layers。他们使用了与 Simard _et al_ 类似的想法来 expand 他们的 training data。但除此 之外，他们几乎没用其他技巧，也没有 convolutional layers： 它是一个 plain、vanilla network；只要有足够的 耐心和 computing power，在 1980 年代就可以 trained 这样的 network （如果那时 MNIST data set 已经存在的话）。他们 achieved 了 $99.65$ percent 的 classification accuracy，与我们的结果大致相同 。关键在于使用一个 very large、very deep network，并使用 一个 GPU 来 speed up training。这使他们能够 train 许多 epochs。 他们还利用较长的 training times 来 gradually decrease learning rate，使其从 $10^{-3}$ 变为 $10^{-6}$。尝试使用与 他们类似的 architecture 来 match 这些 results，是一个有趣的 exercise。

**为什么我们能够 train？**我们在[上一个 chapter](http://neuralnetworksanddeeplearning.com/chap5.html)中看到，在 deep、many-layer neural networks 中，training 存在 fundamental obstructions。 具体来说，我们看到 gradient 往往相当 unstable：当我们从 output layer 移向更早的 layers 时，gradient 往往会 vanish（也就是 vanishing gradient problem）或 explode（也就是 exploding gradient problem）。由于 gradient 是我们用来 train 的 signal，这就会引发问题。

我们是如何避开那些 results 的？

当然，答案是我们并没有避开这些 results。 而是做了几件有助于我们继续推进的事情。 具体来说：(1) Using convolutional layers greatly reduces 这些 layers 中 parameters 的 number ，使 learning problem 变得 much easier；(2) Using 更 powerful 的 regularization techniques（尤其是 dropout 和 convolutional layers）来 reduce overfitting，否则它在 more complex networks 中 会成为更严重的问题；(3) Using rectified linear units 而非 sigmoid neurons，来 speed up training——empirically，往往能 by a factor of $3$\-$5$；(4) Using GPUs 并且愿意花很长时间 train。具体来说， 在我们最后的 experiments 中，我们使用一个比 raw MNIST training data 大 $5$ 倍的 data set，trained 了 $40$ epochs。在这本 书前面的部分，我们大多只用 raw training data，trained 了 $30$ epochs。Combining factors (3) 和 (4)，就好像我们 trained 的时长相较以前有一个 factor，可能达到 $30$ times longer。

你的反应可能是：“就这样？要 train deep networks，我们只需要做这些？那还有什么好大惊小怪的？”

当然，我们也用了其他想法：利用 sufficiently large data sets（以帮助 avoid overfitting）；使用合适的 cost function（以 [avoid 一个 learning slowdown](http://neuralnetworksanddeeplearning.com/chap3.html#the_cross%5C-entropy_cost_function)）；使用 [good weight initializations](http://neuralnetworksanddeeplearning.com/chap3.html#weight_initialization) （同样是为了 avoid 由 neuron saturation 导致的 learning slowdown）； [algorithmically expanding training data](http://neuralnetworksanddeeplearning.com/chap3.html#other_techniques_for_regularization)。我们在 前面的 chapters 中讨论过这些及其他想法，而在这个 chapter 中，我们基本上 都能够直接 reuse 这些想法，无须多作说明。

话虽如此，这确实是一组相当 simple 的想法。它们很 Simple， 但一起使用时就很 powerful。事实证明，开始学习 deep learning 相当容易！

**这些 networks 到底有多 deep？**Counting 这些 convolutional-pooling layers as single layers，我们最终的 architecture 有 $4$ 个 hidden layers。这样的 network 真的配得上 被称为 _deep_ network 吗？当然，$4$ 个 hidden layers 已经比 我们之前研究的 shallow networks 多得多。那些 networks 大多只有一个 single hidden layer，偶尔有 $2$ 个 hidden layers。另一方面，截至 2015，state-of-the-art deep networks 有时具有几十个 hidden layers。我偶尔听到 有人摆出一种比谁的 network 更 deep 的态度，认为如果你在 hidden layers 的 number 上没有跟上别人， 就算不上真正在做 deep learning。我并不赞同这种 态度，部分原因在于，它使 deep learning 的 definition 变成了取决于当时最新结果的东西。deep learning 中真正的 breakthrough，是意识到超越 直到 -2000 年代中期仍然占主导地位的 shallow $1$\- 和 $2$\-hidden layer networks 是 practical 的 。那的确是一次重大的 breakthrough， 让探索 much more expressive models 成为可能。但除此 之外，layers 的 number 并不具有首要的 fundamental interest。 相反，使用 deeper networks 是帮助实现 其他目标的一种工具——例如更好的 classification accuracies。

**关于 procedure 的一点说明：**在这个 section 中，我们顺利地从 single hidden-layer shallow networks 过渡到了 many-layer convolutional networks。一切看起来都那么容易！我们作出一个 change，大多数时候就能得到 improvement。如果你开始 experimenting，我可以 保证，事情不会总是这么顺利。原因在于，我 呈现的是经过整理的叙述，省略了许多 experiments—— 其中包括许多 failed experiments。希望这份整理后的叙述 能帮助你弄清 basic ideas。但它也 有可能传达一种不完整的印象。得到一个 good、working network，可能需要很多 trial and error，偶尔也会 令人沮丧。实际操作时，你应该预期需要进行相当多 的 experimentation。为了 speed up 这个过程，重新看看 Chapter 3 中关于 [如何 choose 一个 neural network 的 hyper-parameters](http://neuralnetworksanddeeplearning.com/chap3.html#how_to_choose_a_neural_network's_hyper-parameters) 的 discussion，可能会有帮助；或许还可以 看看那个 section 中推荐的一些 further reading。

### [我们 convolutional networks 的 code](http://neuralnetworksanddeeplearning.com/chap6.html#the_code_for_our_convolutional_networks)

好，我们来看看这个 program 的 code， `network3.py`。Structurally，它 similar to `network2.py`， 也就是我们在 [Chapter 3](http://neuralnetworksanddeeplearning.com/chap3.html) 中 developed 的 program，不过 由于 Theano 的 use，细节有所不同。我们先来看看 `FullyConnectedLayer` class，它 similar to 本书前面 研究过的 layers。下面是 code（discussion 在后面）\* \*十一月 2016 添加的 Note：几位读者指出， 在 initializing `self.w` 的那一行，我 set 了 `scale=np.sqrt(1.0/n_out)`，而 Chapter 3 中的 arguments suggest，一个更好的 initialization 可能是 `scale=np.sqrt(1.0/n_in)`。这只是我的一个失误。 理想情况下，我会用 correct code 来 rerun 本 Chapter 中的所有 examples。 不过，我已经开始做其他项目了，所以 打算让这个 error 就这样保留。：

class FullyConnectedLayer(object):

    def \_\_init\_\_(self, n\_in, n\_out, activation\_fn\=sigmoid, p\_dropout\=0.0):
        self.n\_in \= n\_in
        self.n\_out \= n\_out
        self.activation\_fn \= activation\_fn
        self.p\_dropout \= p\_dropout
        \# Initialize weights and biases
        self.w \= theano.shared(
            np.asarray(
                np.random.normal(
                    loc\=0.0, scale\=np.sqrt(1.0/n\_out), size\=(n\_in, n\_out)),
                dtype\=theano.config.floatX),
            name\='w', borrow\=True)
        self.b \= theano.shared(
            np.asarray(np.random.normal(loc\=0.0, scale\=1.0, size\=(n\_out,)),
                       dtype\=theano.config.floatX),
            name\='b', borrow\=True)
        self.params \= \[self.w, self.b\]

    def set\_inpt(self, inpt, inpt\_dropout, mini\_batch\_size):
        self.inpt \= inpt.reshape((mini\_batch\_size, self.n\_in))
        self.output \= self.activation\_fn(
            (1\-self.p\_dropout)\*T.dot(self.inpt, self.w) + self.b)
        self.y\_out \= T.argmax(self.output, axis\=1)
        self.inpt\_dropout \= dropout\_layer(
            inpt\_dropout.reshape((mini\_batch\_size, self.n\_in)), self.p\_dropout)
        self.output\_dropout \= self.activation\_fn(
            T.dot(self.inpt\_dropout, self.w) + self.b)

    def accuracy(self, y):
        "Return the accuracy for the mini-batch."
        return T.mean(T.eq(y, self.y\_out))

`__init__` method 的大部分内容都不言自明，不过几条 remarks 或许有助于理解 code。和往常一样，我们 randomly initialize weights 和 biases，使其成为具有 合适 standard deviations 的 normal random variables。执行这些操作的 lines 看起来有些 吓人。不过，大部分复杂之处只是 loading weights 和 biases into Theano 所称的 shared variables。这 确保了这些 variables 可以在 GPU 上被 processed，如果有 GPU 可用的话。我们不会过多深入这方面的细节。如果你 感兴趣，可以深入阅读 [Theano documentation](http://deeplearning.net/software/theano/index.html)。还要注意，这个 weight and bias initialization 是为 sigmoid activation function 而 designed 的（正如 [前面讨论过的](http://neuralnetworksanddeeplearning.com/chap3.html#weight_initialization)）。 理想情况下，我们会以略有不同的方式 initialize weights 和 biases， 用于 activation functions，例如 tanh 和 rectified linear function。下面的 problems 会进一步讨论这一点。 `__init__` method 以 `self.params = [self.w, self.b]` 结束。这是一种方便的方式，可以 bundle up 所有 associated to 这个 layer 的 learnable parameters。稍后， `Network.SGD` method 会使用 `params` attributes 来 确定 `Network` instance 中哪些 variables 能够 learn。

`set_inpt` method 用于 set 这个 layer 的 input，并 compute corresponding output。我使用 `inpt` 这个 name， 而不是 `input`，因为 `input` 是 Python 中的一个 built-in function， 而 messing with built-ins 往往会导致 unpredictable behavior 和 difficult-to-diagnose bugs。注意，我们实际上以 两种不同方式 set 这个 input：作为 `self.inpt` 和 `self.inpt_dropout`。这样做是因为在 training 期间，我们可能 想要使用 dropout。如果是这样，我们就想 remove 一个 fraction `self.p_dropout` 的 neurons。这正是 `set_inpt` method 倒数第二行中的 function `dropout_layer` 所做的。因此，`self.inpt_dropout` 和 `self.output_dropout` 用于 training，而 `self.inpt` 和 `self.output` 用于所有其他 用途，例如，在 validation 和 test data 上 evaluating accuracy。

`ConvPoolLayer` 和 `SoftmaxLayer` 的 class definitions 都 similar to `FullyConnectedLayer`。事实上，它们非常接近， 所以我不会在这里摘录 code。如果你感兴趣，可以看看 本 section 后面 `network3.py` 的完整 listing。

不过，有几处细节上的小差别值得一提。 最明显的是，在 `ConvPoolLayer` 和 `SoftmaxLayer` 中， 我们都会以适合相应 layer type 的方式 compute output activations。幸好，Theano 让这变得很容易，它提供了 built-in operations 来 compute convolutions、max-pooling 和 softmax function。

不那么明显的是，当我们[介绍 softmax layer](http://neuralnetworksanddeeplearning.com/chap3.html#softmax) 时，从未讨论过如何 initialize weights 和 biases。在其他地方，我们曾论述过，对于 sigmoid layers，我们应该 initialize weights，using suitably parameterized normal random variables。但那个 heuristic argument 是 specific to sigmoid neurons 的（稍作 amendment 后，也适用于 tanh neurons）。不过，并没有 什么特别的理由说明这个 argument 应该 apply to softmax layers。因此， 没有任何 _a priori_ 的理由再次 apply 那个 initialization。 我不会那样做，而是会 initialize 所有 weights 和 biases，使其 为 $0$。这是一个颇为 _ad hoc_ 的 procedure，不过在实践中 效果已经足够好。

好，我们已经看过所有 layer classes。那么 `Network` class 呢？我们先来看看 `__init__` method：

class Network(object):
    
    def \_\_init\_\_(self, layers, mini\_batch\_size):
        """Takes a list of \`layers\`, describing the network architecture, and
        a value for the \`mini\_batch\_size\` to be used during training
        by stochastic gradient descent.

        """
        self.layers \= layers
        self.mini\_batch\_size \= mini\_batch\_size
        self.params \= \[param for layer in self.layers for param in layer.params\]
        self.x \= T.matrix("x")  
        self.y \= T.ivector("y")
        init\_layer \= self.layers\[0\]
        init\_layer.set\_inpt(self.x, self.x, self.mini\_batch\_size)
        for j in xrange(1, len(self.layers)):
            prev\_layer, layer  \= self.layers\[j\-1\], self.layers\[j\]
            layer.set\_inpt(
                prev\_layer.output, prev\_layer.output\_dropout, self.mini\_batch\_size)
        self.output \= self.layers\[\-1\].output
        self.output\_dropout \= self.layers\[\-1\].output\_dropout

这里的大部分内容都不言自明，或者差不多如此。这一行 `self.params = [param for layer in ...]` bundles up 每个 layer 的 parameters into 一个 single list。正如前面所预期的， `Network.SGD` method 会使用 `self.params` 来确定 `Network` 中哪些 variables 能够 learn。这几行 `self.x = T.matrix("x")` 和 `self.y = T.ivector("y")` define 了 named `x` 和 `y` 的 Theano symbolic variables。它们 将用来 represent 这个 network 的 input 和 desired output。

这里并不是一篇 Theano tutorial，因此我们不会过于深入地讨论 这些是 symbolic variables 意味着什么\* \*[Theano documentation](http://deeplearning.net/software/theano/index.html) 对 Theano 提供了很好的介绍。如果你 遇到困难，看看网上其他 tutorials 中的某一篇也许会有帮助。例如， [这篇 tutorial](http://nbviewer.ipython.org/github/craffel/theano-tutorial/blob/master/Theano%20Tutorial.ipynb) 涵盖了许多基础内容。。不过，大致的意思是，它们 represent mathematical variables，_而不是_ explicit values。我们可以 对这样的 variables 做所有通常会做的事情：add、 subtract 和 multiply 它们，apply functions，等等。事实上， Theano 提供了许多 manipulating 这类 symbolic variables 的方式， 可以做 convolutions、max-pooling 等事情。不过，最大的 好处是能够进行 fast symbolic differentiation，using backpropagation algorithm 的一种非常 general form。这对于 applying stochastic gradient descent 到各种各样的 network architectures 极其有用。具体来说，接下来的几行 code define 了这个 network 的 symbolic outputs。我们首先 setting input to 这个 initial layer，使用这一行

        init\_layer.set\_inpt(self.x, self.x, self.mini\_batch\_size)

注意，inputs 每次按一个 mini-batch 来 set，这就是为什么 那里会有 mini-batch size。还要注意，我们 pass 这个 input `self.x` in 两次：这是因为我们可能以两种 不同方式使用这个 network（使用或不使用 dropout）。随后，`for` loop propagates 这个 symbolic variable `self.x` forward，经过 `Network` 的 layers。这让我们能够 define final `output` 和 `output_dropout` attributes，它们 symbolically represent `Network` 的 output。

现在我们已经理解了一个 `Network` 如何被 initialized，接下来 看看它如何通过 `SGD` method 被 trained。这个 code 看起来很长，但它的 structure 实际上相当简单。 解释性的 comments 在 code 后面。

    def SGD(self, training\_data, epochs, mini\_batch\_size, eta, 
            validation\_data, test\_data, lmbda\=0.0):
        """Train the network using mini-batch stochastic gradient descent."""
        training\_x, training\_y \= training\_data
        validation\_x, validation\_y \= validation\_data
        test\_x, test\_y \= test\_data

        \# compute number of minibatches for training, validation and testing
        num\_training\_batches \= size(training\_data)/mini\_batch\_size
        num\_validation\_batches \= size(validation\_data)/mini\_batch\_size
        num\_test\_batches \= size(test\_data)/mini\_batch\_size

        \# define the (regularized) cost function, symbolic gradients, and updates
        l2\_norm\_squared \= sum(\[(layer.w\*\*2).sum() for layer in self.layers\])
        cost \= self.layers\[\-1\].cost(self)+\\
               0.5\*lmbda\*l2\_norm\_squared/num\_training\_batches
        grads \= T.grad(cost, self.params)
        updates \= \[(param, param\-eta\*grad) 
                   for param, grad in zip(self.params, grads)\]

        \# define functions to train a mini-batch, and to compute the
        \# accuracy in validation and test mini-batches.
        i \= T.lscalar() \# mini-batch index
        train\_mb \= theano.function(
            \[i\], cost, updates\=updates,
            givens\={
                self.x:
                training\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\],
                self.y: 
                training\_y\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        validate\_mb\_accuracy \= theano.function(
            \[i\], self.layers\[\-1\].accuracy(self.y),
            givens\={
                self.x: 
                validation\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\],
                self.y: 
                validation\_y\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        test\_mb\_accuracy \= theano.function(
            \[i\], self.layers\[\-1\].accuracy(self.y),
            givens\={
                self.x: 
                test\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\],
                self.y: 
                test\_y\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        self.test\_mb\_predictions \= theano.function(
            \[i\], self.layers\[\-1\].y\_out,
            givens\={
                self.x: 
                test\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        \# Do the actual training
        best\_validation\_accuracy \= 0.0
        for epoch in xrange(epochs):
            for minibatch\_index in xrange(num\_training\_batches):
                iteration \= num\_training\_batches\*epoch+minibatch\_index
                if iteration 
                    print("Training mini-batch number {0}".format(iteration))
                cost\_ij \= train\_mb(minibatch\_index)
                if (iteration+1) 
                    validation\_accuracy \= np.mean(
                        \[validate\_mb\_accuracy(j) for j in xrange(num\_validation\_batches)\])
                    print("Epoch {0}: validation accuracy {1:.2
                        epoch, validation\_accuracy))
                    if validation\_accuracy \>= best\_validation\_accuracy:
                        print("This is the best validation accuracy to date.")
                        best\_validation\_accuracy \= validation\_accuracy
                        best\_iteration \= iteration
                        if test\_data:
                            test\_accuracy \= np.mean(
                                \[test\_mb\_accuracy(j) for j in xrange(num\_test\_batches)\])
                            print('The corresponding test accuracy is {0:.2
                                test\_accuracy))
        print("Finished training network.")
        print("Best validation accuracy of {0:.2
            best\_validation\_accuracy, best\_iteration))
        print("Corresponding test accuracy of {0:.2

前几行很直观，separating datasets 为 $x$ 和 $y$ components，并 computing 每个 dataset 中使用的 mini-batches 的 number。 接下来的几行更有意思，展示了 Theano 的一些使用乐趣。我们在这里专门摘出 这些 lines：

        \# define the (regularized) cost function, symbolic gradients, and updates
        l2\_norm\_squared \= sum(\[(layer.w\*\*2).sum() for layer in self.layers\])
        cost \= self.layers\[\-1\].cost(self)+\\
               0.5\*lmbda\*l2\_norm\_squared/num\_training\_batches
        grads \= T.grad(cost, self.params)
        updates \= \[(param, param\-eta\*grad) 
                   for param, grad in zip(self.params, grads)\]

在这些 lines 中，我们 symbolically set up regularized log-likelihood cost function，compute gradient function 中的 corresponding derivatives，以及 corresponding parameter updates。Theano 让 我们仅用这几行就能完成所有这些事情。唯一隐藏的 事情是，computing `cost` 涉及对 output layer 的 `cost` method 的一次 call；那部分 code 在 `network3.py` 的其他地方。不过，那部分 code 也很短且简单。在 这些内容都已 defined 后，就可以 define `train_mb` function 了，它是一个 Theano symbolic function，uses `updates` 来 update `Network` parameters，given 一个 mini-batch index。同样，`validate_mb_accuracy` 和 `test_mb_accuracy` compute `Network` 在 任意 given mini-batch 的 validation 或 test data 上的 accuracy。通过 averaging over 这些 functions，我们就能够 compute 整个 validation 和 test data sets 上的 accuracies。

`SGD` method 的其余部分不言自明 - 我们 只需 iterate over epochs，在 training data 的 mini-batches 上 repeatedly training 这个 network，并 computing validation 和 test accuracies。

好，现在我们已经理解了 `network3.py` 中最重要的 code 部分。我们来简要看看整个 program。 你不必详细通读这些内容，不过浏览一下， 也许再深入看看任何让你 感兴趣的部分，可能会很有趣。当然，真正理解它的最好方式是， modifying 它、adding 额外的 features，或者 refactoring 任何你认为 可以做得更优雅的部分。code 后面有一些 problems， 其中包含一些关于可以做什么的入门建议。下面是 code\* \*在 GPU 上 Using Theano 可能有些棘手。 尤其是，很容易犯 pulling data off GPU 的错误，这可能会 slow 它们 down 很多。我已经尽量避免这种情况。 话虽如此，通过仔细 optimization Theano 的 configuration，这个 code 肯定还可以被 sped up 很多。 更多细节请参阅 Theano documentation。：

"""network3.py
\~~~~~~~~~~~~~~

A Theano-based program for training and running simple neural
networks.

Supports several layer types (fully connected, convolutional, max
pooling, softmax), and activation functions (sigmoid, tanh, and
rectified linear units, with more easily added).

When run on a CPU, this program is much faster than network.py and
network2.py.  However, unlike network.py and network2.py it can also
be run on a GPU, which makes it faster still.

Because the code is based on Theano, the code is different in many
ways from network.py and network2.py.  However, where possible I have
tried to maintain consistency with the earlier programs.  In
particular, the API is similar to network2.py.  Note that I have
focused on making the code simple, easily readable, and easily
modifiable.  It is not optimized, and omits many desirable features.

This program incorporates ideas from the Theano documentation on
convolutional neural nets (notably,
http://deeplearning.net/tutorial/lenet.html ), from Misha Denil's
implementation of dropout (https://github.com/mdenil/dropout ), and
from Chris Olah (http://colah.github.io ).

Written for Theano 0.6 and 0.7, needs some changes for more recent
versions of Theano.

"""

\#### Libraries
\# Standard library
import cPickle
import gzip

\# Third-party libraries
import numpy as np
import theano
import theano.tensor as T
from theano.tensor.nnet import conv
from theano.tensor.nnet import softmax
from theano.tensor import shared\_randomstreams
from theano.tensor.signal import downsample

\# Activation functions for neurons
def linear(z): return z
def ReLU(z): return T.maximum(0.0, z)
from theano.tensor.nnet import sigmoid
from theano.tensor import tanh

\#### Constants
GPU \= True
if GPU:
    print "Trying to run under a GPU.  If this is not desired, then modify "+\\
        "network3.py\\nto set the GPU flag to False."
    try: theano.config.device \= 'gpu'
    except: pass \# it's already set
    theano.config.floatX \= 'float32'
else:
    print "Running with a CPU.  If this is not desired, then the modify "+\\
        "network3.py to set\\nthe GPU flag to True."

\#### Load the MNIST data
def load\_data\_shared(filename\="../data/mnist.pkl.gz"):
    f \= gzip.open(filename, 'rb')
    training\_data, validation\_data, test\_data \= cPickle.load(f)
    f.close()
    def shared(data):
        """Place the data into shared variables.  This allows Theano to copy
        the data to the GPU, if one is available.

        """
        shared\_x \= theano.shared(
            np.asarray(data\[0\], dtype\=theano.config.floatX), borrow\=True)
        shared\_y \= theano.shared(
            np.asarray(data\[1\], dtype\=theano.config.floatX), borrow\=True)
        return shared\_x, T.cast(shared\_y, "int32")
    return \[shared(training\_data), shared(validation\_data), shared(test\_data)\]

\#### Main class used to construct and train networks
class Network(object):

    def \_\_init\_\_(self, layers, mini\_batch\_size):
        """Takes a list of \`layers\`, describing the network architecture, and
        a value for the \`mini\_batch\_size\` to be used during training
        by stochastic gradient descent.

        """
        self.layers \= layers
        self.mini\_batch\_size \= mini\_batch\_size
        self.params \= \[param for layer in self.layers for param in layer.params\]
        self.x \= T.matrix("x")
        self.y \= T.ivector("y")
        init\_layer \= self.layers\[0\]
        init\_layer.set\_inpt(self.x, self.x, self.mini\_batch\_size)
        for j in xrange(1, len(self.layers)):
            prev\_layer, layer  \= self.layers\[j\-1\], self.layers\[j\]
            layer.set\_inpt(
                prev\_layer.output, prev\_layer.output\_dropout, self.mini\_batch\_size)
        self.output \= self.layers\[\-1\].output
        self.output\_dropout \= self.layers\[\-1\].output\_dropout

    def SGD(self, training\_data, epochs, mini\_batch\_size, eta,
            validation\_data, test\_data, lmbda\=0.0):
        """Train the network using mini-batch stochastic gradient descent."""
        training\_x, training\_y \= training\_data
        validation\_x, validation\_y \= validation\_data
        test\_x, test\_y \= test\_data

        \# compute number of minibatches for training, validation and testing
        num\_training\_batches \= size(training\_data)/mini\_batch\_size
        num\_validation\_batches \= size(validation\_data)/mini\_batch\_size
        num\_test\_batches \= size(test\_data)/mini\_batch\_size

        \# define the (regularized) cost function, symbolic gradients, and updates
        l2\_norm\_squared \= sum(\[(layer.w\*\*2).sum() for layer in self.layers\])
        cost \= self.layers\[\-1\].cost(self)+\\
               0.5\*lmbda\*l2\_norm\_squared/num\_training\_batches
        grads \= T.grad(cost, self.params)
        updates \= \[(param, param\-eta\*grad)
                   for param, grad in zip(self.params, grads)\]

        \# define functions to train a mini-batch, and to compute the
        \# accuracy in validation and test mini-batches.
        i \= T.lscalar() \# mini-batch index
        train\_mb \= theano.function(
            \[i\], cost, updates\=updates,
            givens\={
                self.x:
                training\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\],
                self.y:
                training\_y\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        validate\_mb\_accuracy \= theano.function(
            \[i\], self.layers\[\-1\].accuracy(self.y),
            givens\={
                self.x:
                validation\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\],
                self.y:
                validation\_y\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        test\_mb\_accuracy \= theano.function(
            \[i\], self.layers\[\-1\].accuracy(self.y),
            givens\={
                self.x:
                test\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\],
                self.y:
                test\_y\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        self.test\_mb\_predictions \= theano.function(
            \[i\], self.layers\[\-1\].y\_out,
            givens\={
                self.x:
                test\_x\[i\*self.mini\_batch\_size: (i+1)\*self.mini\_batch\_size\]
            })
        \# Do the actual training
        best\_validation\_accuracy \= 0.0
        for epoch in xrange(epochs):
            for minibatch\_index in xrange(num\_training\_batches):
                iteration \= num\_training\_batches\*epoch+minibatch\_index
                if iteration % 1000 \== 0:
                    print("Training mini-batch number {0}".format(iteration))
                cost\_ij \= train\_mb(minibatch\_index)
                if (iteration+1) % num\_training\_batches \== 0:
                    validation\_accuracy \= np.mean(
                        \[validate\_mb\_accuracy(j) for j in xrange(num\_validation\_batches)\])
                    print("Epoch {0}: validation accuracy {1:.2%}".format(
                        epoch, validation\_accuracy))
                    if validation\_accuracy \>= best\_validation\_accuracy:
                        print("This is the best validation accuracy to date.")
                        best\_validation\_accuracy \= validation\_accuracy
                        best\_iteration \= iteration
                        if test\_data:
                            test\_accuracy \= np.mean(
                                \[test\_mb\_accuracy(j) for j in xrange(num\_test\_batches)\])
                            print('The corresponding test accuracy is {0:.2%}'.format(
                                test\_accuracy))
        print("Finished training network.")
        print("Best validation accuracy of {0:.2%} obtained at iteration {1}".format(
            best\_validation\_accuracy, best\_iteration))
        print("Corresponding test accuracy of {0:.2%}".format(test\_accuracy))

\#### Define layer types

class ConvPoolLayer(object):
    """Used to create a combination of a convolutional and a max-pooling
    layer.  A more sophisticated implementation would separate the
    two, but for our purposes we'll always use them together, and it
    simplifies the code, so it makes sense to combine them.

    """

    def \_\_init\_\_(self, filter\_shape, image\_shape, poolsize\=(2, 2),
                 activation\_fn\=sigmoid):
        """\`filter\_shape\` is a tuple of length 4, whose entries are the number
        of filters, the number of input feature maps, the filter height, and the
        filter width.

        \`image\_shape\` is a tuple of length 4, whose entries are the
        mini-batch size, the number of input feature maps, the image
        height, and the image width.

        \`poolsize\` is a tuple of length 2, whose entries are the y and
        x pooling sizes.

        """
        self.filter\_shape \= filter\_shape
        self.image\_shape \= image\_shape
        self.poolsize \= poolsize
        self.activation\_fn\=activation\_fn
        \# initialize weights and biases
        n\_out \= (filter\_shape\[0\]\*np.prod(filter\_shape\[2:\])/np.prod(poolsize))
        self.w \= theano.shared(
            np.asarray(
                np.random.normal(loc\=0, scale\=np.sqrt(1.0/n\_out), size\=filter\_shape),
                dtype\=theano.config.floatX),
            borrow\=True)
        self.b \= theano.shared(
            np.asarray(
                np.random.normal(loc\=0, scale\=1.0, size\=(filter\_shape\[0\],)),
                dtype\=theano.config.floatX),
            borrow\=True)
        self.params \= \[self.w, self.b\]

    def set\_inpt(self, inpt, inpt\_dropout, mini\_batch\_size):
        self.inpt \= inpt.reshape(self.image\_shape)
        conv\_out \= conv.conv2d(
            input\=self.inpt, filters\=self.w, filter\_shape\=self.filter\_shape,
            image\_shape\=self.image\_shape)
        pooled\_out \= downsample.max\_pool\_2d(
            input\=conv\_out, ds\=self.poolsize, ignore\_border\=True)
        self.output \= self.activation\_fn(
            pooled\_out + self.b.dimshuffle('x', 0, 'x', 'x'))
        self.output\_dropout \= self.output \# no dropout in the convolutional layers

class FullyConnectedLayer(object):

    def \_\_init\_\_(self, n\_in, n\_out, activation\_fn\=sigmoid, p\_dropout\=0.0):
        self.n\_in \= n\_in
        self.n\_out \= n\_out
        self.activation\_fn \= activation\_fn
        self.p\_dropout \= p\_dropout
        \# Initialize weights and biases
        self.w \= theano.shared(
            np.asarray(
                np.random.normal(
                    loc\=0.0, scale\=np.sqrt(1.0/n\_out), size\=(n\_in, n\_out)),
                dtype\=theano.config.floatX),
            name\='w', borrow\=True)
        self.b \= theano.shared(
            np.asarray(np.random.normal(loc\=0.0, scale\=1.0, size\=(n\_out,)),
                       dtype\=theano.config.floatX),
            name\='b', borrow\=True)
        self.params \= \[self.w, self.b\]

    def set\_inpt(self, inpt, inpt\_dropout, mini\_batch\_size):
        self.inpt \= inpt.reshape((mini\_batch\_size, self.n\_in))
        self.output \= self.activation\_fn(
            (1\-self.p\_dropout)\*T.dot(self.inpt, self.w) + self.b)
        self.y\_out \= T.argmax(self.output, axis\=1)
        self.inpt\_dropout \= dropout\_layer(
            inpt\_dropout.reshape((mini\_batch\_size, self.n\_in)), self.p\_dropout)
        self.output\_dropout \= self.activation\_fn(
            T.dot(self.inpt\_dropout, self.w) + self.b)

    def accuracy(self, y):
        "Return the accuracy for the mini-batch."
        return T.mean(T.eq(y, self.y\_out))

class SoftmaxLayer(object):

    def \_\_init\_\_(self, n\_in, n\_out, p\_dropout\=0.0):
        self.n\_in \= n\_in
        self.n\_out \= n\_out
        self.p\_dropout \= p\_dropout
        \# Initialize weights and biases
        self.w \= theano.shared(
            np.zeros((n\_in, n\_out), dtype\=theano.config.floatX),
            name\='w', borrow\=True)
        self.b \= theano.shared(
            np.zeros((n\_out,), dtype\=theano.config.floatX),
            name\='b', borrow\=True)
        self.params \= \[self.w, self.b\]

    def set\_inpt(self, inpt, inpt\_dropout, mini\_batch\_size):
        self.inpt \= inpt.reshape((mini\_batch\_size, self.n\_in))
        self.output \= softmax((1\-self.p\_dropout)\*T.dot(self.inpt, self.w) + self.b)
        self.y\_out \= T.argmax(self.output, axis\=1)
        self.inpt\_dropout \= dropout\_layer(
            inpt\_dropout.reshape((mini\_batch\_size, self.n\_in)), self.p\_dropout)
        self.output\_dropout \= softmax(T.dot(self.inpt\_dropout, self.w) + self.b)

    def cost(self, net):
        "Return the log-likelihood cost."
        return \-T.mean(T.log(self.output\_dropout)\[T.arange(net.y.shape\[0\]), net.y\])

    def accuracy(self, y):
        "Return the accuracy for the mini-batch."
        return T.mean(T.eq(y, self.y\_out))

\#### Miscellanea
def size(data):
    "Return the size of the dataset \`data\`."
    return data\[0\].get\_value(borrow\=True).shape\[0\]

def dropout\_layer(layer, p\_dropout):
    srng \= shared\_randomstreams.RandomStreams(
        np.random.RandomState(0).randint(999999))
    mask \= srng.binomial(n\=1, p\=1\-p\_dropout, size\=layer.shape)
    return layer\*T.cast(mask, theano.config.floatX)

#### [Problems](http://neuralnetworksanddeeplearning.com/chap6.html#problems_269956)

*   目前，`SGD` method 要求 user manually choose 要 train 的 epochs 的 number。本书前面我们 讨论过一种 automated 的方式，用于 selecting 要 train 的 epochs 的 number，称为 [early stopping](http://neuralnetworksanddeeplearning.com/chap3.html#early_stopping)。Modify `network3.py` 以 implement early stopping。

*   Add 一个 `Network` method，用来 return 一个 arbitrary data set 上的 accuracy。

*   Modify `SGD` method，使 learning rate $\eta$ 可以是一个 function of 这个 epoch number。_Hint：在做 这个 problem 一段时间后，你可能会发现，看看 [这个 链接](https://groups.google.com/forum/#!topic/theano-users/NQ9NYLvleGc)处的 discussion 会有帮助。_

*   本章前面，我介绍过一种用于 expanding training data 的 technique，方法是 applying (small) rotations、skewing 和 translation。Modify `network3.py`，以 incorporate 所有这些 techniques。_Note: 除非你有极大量的 memory，否则 explicitly generate 整个 expanded data set 并不现实。因此，你应该考虑其他 approaches。_

*   为 `network3.py` Add load 和 save networks 的能力。

*   当前 code 的一个不足是，它 provides 很少的 diagnostic tools。你能想到哪些可以 add 的 diagnostics， 让人更容易理解一个 network 在多大程度上 overfitting 吗？Add 它们。

*   我们一直 used 相同的 initialization procedure，用于 rectified linear units，也用于 sigmoid (和 tanh) neurons。我们 [针对那个 initialization 的 argument](http://neuralnetworksanddeeplearning.com/chap3.html#weight_initialization) 仅适用于 sigmoid function。考虑一个 完全由 rectified linear units 构成的 network (包括 outputs)。 请 Show：rescaling 这个 network 中所有的 weights by constant factor $c > 0$，只会 rescales outputs by factor $c^{L-1}$， 其中 $L$ 是 number of layers。如果 最后一层 layer 是 softmax，这会有什么变化？你认为对 rectified linear units 使用 sigmoid initialization procedure 怎么样？你能 想到更好的 initialization procedure 吗？_Note: 这是一个 非常 open-ended 的 problem，并没有简单的 self-contained answer。不过，思考这个 problem 会帮助 你更好地理解包含 rectified linear units 的 networks。_

*   我们针对 [analysis](http://neuralnetworksanddeeplearning.com/chap5.html#what's_causing_the_vanishing_gradient_problem_unstable_gradients_in_deep_neural_nets) 所讨论的是 sigmoid neurons 的 unstable gradient problem。对于由 rectified linear units 构成的 networks， 这个 analysis 会有什么变化？ 你能想到 modifying 这种 network 的好方法，使它 不受 unstable gradient problem 困扰吗？_Note: 这里 第二部分中的“好”这个词，使这个 problem 成了 research problem。其实，要想到进行这种 modifications 的方法很容易。但我还没有进行足够深入的研究，因而不知道 什么才是真正好的 technique。_

### [近期 image recognition 的 progress](http://neuralnetworksanddeeplearning.com/chap6.html#recent_progress_in_image_recognition)

在 1998，也就是 MNIST 问世的那一年，需要数周才能 train 一台 state-of-the-art workstation，来 achieve accuracies，其水平 substantially worse than 我们能够 achieve 的水平，后者只需 using 一块 GPU 和 less than 一小时的 training。因此，MNIST 已经不再是挑战现有 technique 极限的 problem；training 的 speed 意味着，它是一个 适合教学和学习的 problem。与此同时，research 的重点 已经转移，如今的工作涉及更有 挑战性的 image recognition problems。在本节中，我会简要 介绍近期 using neural networks 进行 image recognition 的一些工作。

这一节与本书的大部分内容不同。整本书中，我一直 着重介绍可能具有持久价值的思想，例如 backpropagation、regularization 和 convolutional networks。我一直 尽量避免介绍那些在我写作时很流行、但其 长期价值尚不清楚的 results。在 science 中，这类 results 往往 只是昙花一现，逐渐淡出，几乎没有持久影响。考虑到 这一点，持怀疑态度的人可能会说：“那么，近期 image recognition 的 progress 难道不就是这种昙花一现的例子吗？再过两三 年，事情又会向前发展。所以，这些 results 难道不是只会让 少数希望在最前沿竞争的专家 感兴趣吗？为什么还要讨论它？”

这样的怀疑者说得没错，近期 papers 中某些细节在人们眼中的重要性会逐渐降低。不过， 过去几年里，using deep nets 来 attack 极其困难的 image recognition tasks，取得了非凡的 improvements。 想象一位 historian of science 在 2100 年撰写关于 computer vision 的历史。他们会把 2011 到 2015 年 (很可能还包括 之后几年) 视为取得巨大 breakthroughs 的时期，其推动力来自 deep convolutional nets。这并不意味着 deep convolutional nets 到了 2100 年还会被 used，更不用说 dropout、 rectified linear units 等具体思想了。但这确实意味着，在思想史上， 一个重要转变此刻正在发生。这 有点像观看 atom 的 discovery，或 antibiotics 的 invention：历史规模的 invention 和 discovery。因此， 虽然我们不会深入细节，但值得对 当前正在发生的激动人心的 discoveries 有所了解。

**2012 年的 LRMD paper：**让我先从 2012 年的 一篇 paper\* \*[Building high-level features using large scale unsupervised learning](http://research.google.com/pubs/pub38115.html)，作者为 Quoc Le、Marc'Aurelio Ranzato、Rajat Monga、Matthieu Devin、Kai Chen、Greg Corrado、Jeff Dean 和 Andrew Ng (2012)。请注意， 这篇 paper 所使用的 network 的具体 architecture，在 许多细节上 differed 于我们一直在 学习的 deep convolutional networks。不过，总体而言，LRMD 是 based on 许多相似的 思想。 说起，它来自 Stanford 和 Google 的一组 researchers。我会 根据前四位作者的姓氏， 称这篇 paper 为 LRMD。LRMD used 一个 neural network 来 classify 来自 [ImageNet](http://www.image-net.org) 的 images，这是一个非常有挑战性的 image recognition problem。他们所使用的 2011 年的 ImageNet data 包括 16 million 张 full color images，分属 20 thousand 个 categories。这些 images 是从 open net crawled 而来的，并由来自 Amazon's Mechanical Turk service 的工作人员 classified。下面是几张 ImageNet images\* \*这些来自 2014 年的 dataset，它与 2011 年的相比 有所 changed。不过，Qualitatively，这个 dataset 极其 similar。有关 ImageNet 的详细信息，可以参见最初的 ImageNet paper， [ImageNet: 一个 large-scale hierarchical image database](http://www.image-net.org/papers/imagenet_cvpr09.pdf)，作者为 Jia Deng、Wei Dong、 Richard Socher、Li-Jia Li、Kai Li 和 Li Fei-Fei (2009)。：

![](../raw/media/5a42d8bc3a2a822018c6961cc4b49c50e8a488438c4c0618e2fd91864540cbc3.jpg)![](../raw/media/927e10ae67b0dc862c4e7203c67d4d109d5eb06bee2cc9c2b32814e73e4a7bbb.jpg)![](../raw/media/9178c55a88133edb829c0ecec196222f852cc347f1e2b46c31a2956e5a5c6548.jpg)![](../raw/media/81eb4d7b63f24194d1207275618a8e17820a9ecafdd4b1803bf3aa63e81283e4.jpg)

这些分别属于 beading plane、brown root rot fungus、scalded milk 和 common roundworm 的 categories。如果你 想挑战一下，我鼓励你访问 ImageNet 的 [hand tools](http://www.image-net.org/synset?wnid=n03489162) 列表， 其中 distinguishes between beading planes、block planes、chamfer planes 和大约另外十几种 plane，以及其他 categories。我不知道你怎么样，但我无法有把握地 在所有这些 tool types 之间 distinguish。这显然是一个比 MNIST 更有挑战性的 image recognition task！LRMD 的 network 在 correctly classifying ImageNet images 时 obtained 了不错的 $15.8$ percent accuracy。这听起来可能不太惊人，但它 相较于此前最好的 $9.3$ percent accuracy 的 result，已经是巨大的 improvement。这次飞跃表明，neural networks 可能提供一种 强有力的 approach，用于极具挑战性的 image recognition tasks，例如 ImageNet。

**2012 年的 KSH paper：**LRMD 的工作之后，是 Krizhevsky、Sutskever 和 Hinton 在 2012 年发表的 一篇 paper (KSH)\* \*[ImageNet classification，使用 deep convolutional neural networks](http://www.cs.toronto.edu/~fritz/absps/imagenet.pdf)，作者为 Alex Krizhevsky、Ilya Sutskever 和 Geoffrey E. Hinton (2012)。。KSH 使用 ImageNet data 的一个 restricted subset，trained 和 tested 了一个 deep convolutional neural network。 他们使用的 subset 来自 一项广受欢迎的 machine learning competition——ImageNet Large-Scale Visual Recognition Challenge (ILSVRC)。使用 competition dataset 让他们有了一个很好的方法，comparing 他们的 approach 与其他领先的 techniques。ILSVRC-2012 training set contained 大约 1.2 million 张 ImageNet images，drawn from 1,000 个 categories。validation 和 test sets 分别 contained 50,000 和 150,000 张 images，drawn from 相同的 1,000 个 categories。

举办 ILSVRC competition 的一个难点在于，许多 ImageNet images contain 多个 objects。Suppose 一个 image shows 一只 labrador retriever 在追逐一个 soccer ball。这个 image 所谓的“correct” ImageNet classification 可能是 labrador retriever。如果 一个 algorithm labels 这个 image 为 soccer ball，它应该被 penalized 吗？ 由于这种 ambiguity，只要实际的 ImageNet classification 是 among 这个 algorithm considered most likely 的 $5$ 个 classifications，这个 algorithm 就被视为 correct。按照这个 top-$5$ criterion，KSH 的 deep convolutional network achieved 了 $84.7$ percent 的 accuracy， 远好于比赛中第二名的参赛方案，后者 achieved 的 accuracy 为 $73.8$ percent。如果使用更严格的 metric，要求 label 完全正确，KSH 的 network achieved 的 accuracy 则为 $63.3$ percent。

值得简要介绍一下 KSH 的 network，因为它启发了 后续的许多工作。而且，正如我们将看到的，它 closely related to 我们在本章前面 trained 的 networks，尽管它更为 elaborate。KSH used 一个 deep convolutional neural network，trained on 两块 GPUs。他们 used 两块 GPUs，是因为他们 所使用的特定 GPU 型号 (NVIDIA GeForce GTX 580) 没有足够的 on-chip memory 来 store 他们的整个 network。因此，他们 split 这个 network into 两个部分，partitioned across 这两块 GPUs。

这个 KSH network 有 $7$ 个由 hidden neurons 构成的 layers。前 $5$ 个 hidden layers 是 convolutional layers (有些带有 max-pooling)，而 接下来的 $2$ 个 layers 是 fully-connected layers。这个 output layer 是一个 $1,000$\-unit softmax layer，corresponding to 那 $1,000$ 个 image classes。这里是这个 network 的一个 sketch，取自 KSH paper\* \*感谢 Ilya Sutskever。。细节会在 下面解释。请注意，许多 layers 被 split into $2$ 个 parts，corresponding to 那 $2$ 个 GPUs。

![](../raw/media/0c38cf96d15bc4e73297705cd1c76ebccd7abf64772f2af8f9f492ac2b930c77.jpg)

这个 input layer contains $3 \times 224 \times 224$ 个 neurons， representing 一个 $224 \times 224$ image 的 RGB values。回想一下， 正如前面提到的，ImageNet contains 具有 varying resolution 的 images。这带来了一个问题，因为 neural network 的 input layer 通常有 fixed size。KSH 通过 rescaling 每个 image 来应对这个问题，使 shorter side 的 length 为 $256$。随后他们 cropped out 一个位于 rescaled image 的 center 的 $256 \times 256$ area。最后， KSH extracted random $224 \times 224$ subimages (以及 horizontal reflections)，来源是那些 $256 \times 256$ images。他们采用这种 random cropping 方式来 expanding 这些 training data，从而 reducing overfitting。这对于 large network 尤其有帮助，例如 KSH 的那个。对于这个 network，正是这些 $224 \times 224$ images 被 used as inputs 。在大多数情况下，cropped image 仍 contains 来自 uncropped image 的 main object。

接下来看 KSH 的 network 中的 hidden layers，第一个 hidden layer 是一个 convolutional layer，带有一个 max-pooling step。它 uses size 为 $11 \times 11$ 的 local receptive fields，以及 stride length 为 $4$ pixels。总共有 $96$ 个 feature maps。这些 feature maps 被 split into 两个 groups，每个有 $48$ 个，其中前 $48$ 个 feature maps residing on 一个 GPU，后 $48$ 个 feature maps residing on 另一个 GPU。这个及后续 layers 中的 max-pooling 是在 $3 \times 3$ regions 中 done 的，但这些 pooling regions 可以 overlap，而且 彼此仅 $2$ pixels apart。

第二个 hidden layer 也是一个 convolutional layer，带有一个 max-pooling step。它 uses $5 \times 5$ local receptive fields， 总共有 $256$ 个 feature maps，被 split into 每个 GPU 上各 $128$ 个。 请注意，这些 feature maps 只 use $48$ 个 input channels，而不是前一个 layer 的 full $96$ output (通常应是这种情况)。 这是因为任意一个 feature map 都只 uses 来自同一 GPU 的 inputs。从这个意义上说，这个 network departs from 我们前面在本章中介绍的 convolutional architecture，不过显然， 基本想法仍然相同。

第三、第四和第五个 hidden layers 是 convolutional layers， 但与之前的 layers 不同，它们不 involve max-pooling。 它们各自的 parameters 是: (3) $384$ 个 feature maps，带有 $3 \times 3$ local receptive fields，以及 $256$ 个 input channels；(4) $384$ 个 feature maps，带有 $3 \times 3$ local receptive fields，以及 $192$ 个 input channels；以及 (5) $256$ 个 feature maps，带有 $3 \times 3$ local receptive fields，以及 $192$ 个 input channels。请注意，第三个 layer involves 一些 inter-GPU communication (如 figure 所示)，以便 这些 feature maps use 全部 $256$ 个 input channels。

第六和第七个 hidden layers 是 fully-connected layers， 每个 layer 中有 $4,096$ 个 neurons。

这个 output layer 是一个 $1,000$\-unit softmax layer。

这个 KSH network 利用了许多 techniques。KSH 没有 using 那些 sigmoid 或 tanh activation functions，而是 use rectified linear units，从而 sped up training significantly。KSH 的 network 有 roughly 60 million learned parameters，因此，即使有这个 large training set，它仍然 susceptible to overfitting。为了克服这个问题， 他们 expanded 这个 training set，using 我们上面讨论过的 random cropping strategy 。他们还进一步 addressed overfitting，方法是 using 一种 [l2 regularization](http://neuralnetworksanddeeplearning.com/chap3.html#regularization) 的 variant，以及 [dropout](http://neuralnetworksanddeeplearning.com/chap3.html#other_techniques_for_regularization)。 这个 network 本身是 trained using [momentum-based](http://neuralnetworksanddeeplearning.com/chap3.html#variations_on_stochastic_gradient_descent) mini-batch stochastic gradient descent 的。

以上是 KSH paper 中许多 core ideas 的 overview。我 省略了一些细节，这些细节需要你查阅该 paper。你还可以 看看 Alex Krizhevsky 的 [cuda-convnet](https://code.google.com/p/cuda-convnet/) (及其 successors)，它 contains code，implementing 其中许多 ideas。一个 Theano-based implementation 也已经被 developed\* \*[Theano-based 借助 multiple GPUs 的 large-scale visual recognition](http://arxiv.org/abs/1412.2302)，作者是 Weiguang Ding、Ruoyan Wang、Fei Mao 和 Graham Taylor (2014)。，其 code 可在 [这里](https://github.com/uoguelph-mlrg/theano_alexnet)获取。可以看出，这些 code 的思路与本 章中 developed 的 code 相似，不过 multiple GPUs 的 use 使事情 稍微复杂了一些。Caffe neural nets framework 也 includes 一个 KSH network 的 version，详情请参见它们的 [Model Zoo](http://caffe.berkeleyvision.org/model_zoo.html) 。

**2014 ILSVRC competition:** 自 2012 以来，快速进展 仍在继续。来看一下 2014 ILSVRC competition。与 2012 时一样，它 involved 一个包含 $1.2$ million images 的 training set，涵盖 $1,000$ 个 categories，而 figure of merit 是 top $5$ predictions 是否 included 那个 correct category。winning team 主要位于 Google\* \*[Going deeper 借助 convolutions](http://arxiv.org/abs/1409.4842)，作者是 Christian Szegedy、Wei Liu、Yangqing Jia、 Pierre Sermanet、Scott Reed、Dragomir Anguelov、Dumitru Erhan、 Vincent Vanhoucke 和 Andrew Rabinovich (2014)。，used 一个 deep convolutional network，其中有 $22$ 个由 neurons 构成的 layers。他们 called 自己的 network GoogLeNet，以此向 LeNet-5 致敬。GoogLeNet achieved 的 top-5 accuracy 为 $93.33$ percent，相较于 2013 年的 winner ([Clarifai](http://www.clarifai.com)，为 $88.3$ percent)，以及 2012 年的 winner (KSH，为 $84.7$ percent)，这是一个巨大的 improvement。

GoogLeNet 的 $93.33$ percent accuracy 究竟有多好？在 2014，一个 研究团队写了一篇关于 ILSVRC 的 survey paper competition\* \*[ImageNet large scale visual recognition challenge](http://arxiv.org/abs/1409.0575)，作者是 Olga Russakovsky、 Jia Deng、Hao Su、Jonathan Krause、Sanjeev Satheesh、Sean Ma、 Zhiheng Huang、Andrej Karpathy、Aditya Khosla、Michael Bernstein、 Alexander C. Berg 和 Li Fei-Fei (2014)。。他们探讨的一个问题 是 humans 在 ILSVRC 上 perform 得怎样。为此，他们 built 一个 system，让 humans classify ILSVRC images。正如其中一位 作者 Andrej Karpathy 在一篇内容详尽的 [博客 文章](http://karpathy.github.io/2014/09/02/what-i-learned-from-competing-against-a-convnet-on-imagenet/)中解释的那样，要让 humans 达到 GoogLeNet 的 performance，需要费很大力气:

> ...使用 5 out of 1000 categories 来 labeling images 这个 task 很快就显得极具挑战性，即使对于 实验室里一些已经研究 ILSVRC 及其 classes 一段时间的朋友，也是如此。起初，我们想把它放到 \[Amazon Mechanical Turk\] 上。然后，我们想可以付钱招募 本科生。接着，我只在我们实验室的 (expert labelers) 之间组织了一场 labeling 聚会，大家进行了密集的 labeling 工作。然后，我 developed 一个 modified interface，它 used GoogLeNet predictions 来 prune categories 的 number: 从 1000 到仅约 100。这仍然太 难了 - 人们不断 missing categories，而且 error rates 不断 getting up to 13-15% 的 ranges。最后我意识到，要达到 与 GoogLeNet 相近、足以竞争的程度，最有效的办法是我自己坐 下来，经历痛苦而漫长的 training process，以及 随后仔细的 annotation process……labeling 进行时的 rate 大约是 1 per minute，但这随着 时间推移而 decreased……有些 images 能被 easily recognized，而有些 images (例如 fine-grained breeds of dogs、birds 或 monkeys 的那些) 则可能 需要 multiple minutes 的专注努力。我变得非常擅长 identifying breeds of dogs……根据我 处理过的 images 的 sample，GoogLeNet classification error 结果是 6.8%……我自己的 error 最终是 5.1%， approximately 1.7% better。

换句话说，一位 expert human 费尽心血，付出巨大 努力后才得以 narrowly beat 那个 deep neural network。事实上， Karpathy 报告说，另一位 human expert 在 trained on 一个由 images 构成的 smaller sample 后，也只能 attain 一个 $12.0$ percent 的 top-5 error rate，significantly below GoogLeNet 的 performance。大约 half 的 errors 是因为这位 expert “未能 spot 并 consider 这个 ground truth label 作为一个 option”。

这些 results 令人惊讶。事实上，自这项工作以来，已有几个团队 报告了某些 systems，其 top-5 error rate 实际上比 5.1% _better_ 。媒体有时会把这报道为 这些 systems 拥有 better-than-human vision。尽管这些 results 确实令人兴奋，但有许多 caveats，使得 把这些 systems 视为拥有 better-than-human vision 会产生误导。ILSVRC challenge 在很多方面是一个相当 limited 的 problem - 对 open web 的 crawl 未必 representative of 出现在 applications 中的 images！当然，top-$5$ criterion 也相当 artificial。我们距离 solving image recognition 的 problem，或者更广泛地说，computer vision，还很遥远。不过，仅仅 几年的时间，就在如此困难的 problem 上取得了这么多进展，这极其令人鼓舞。

**其他工作:** 我一直关注 ImageNet，但还有 大量其他工作在 using neural nets 来 do image recognition。让我简要介绍一些最近有趣的 results，只是为了让大家感受一下当前一些工作的面貌。

一组令人鼓舞的 practical results 来自 Google 的一个团队， 他们 applied deep convolutional networks 于 recognizing street numbers 这一 problem，所用的是 Google 的 Street View imagery\* \*[来自 Street View Imagery 的 Multi-digit Number Recognition，using Deep Convolutional Neural Networks](http://arxiv.org/abs/1312.6082)，作者是 Ian J. Goodfellow、Yaroslav Bulatov、Julian Ibarz、Sacha Arnoud 和 Vinay Shet (2013)。。在 他们的 paper 中，他们 report detecting 和 automatically transcribing 接近 100 million 个 street numbers，其 accuracy 与一名 human operator 的 similar。这个 system 很 fast：他们的 system transcribed 了 Street View 在法国的全部 street numbers 的 images，耗时 less than 一 hour！ 他们说：“拥有这个新 dataset significantly increased 了 Google Maps 在几个国家的 geocoding quality，尤其是那些 此前还没有其他 good geocoding 来源的国家。”而且， 他们还提出了一个更广泛的 claim：“我们相信，借助这个 model，我们 已经 solved \[optical character recognition\]，针对的是许多 applications 中的 short sequences \[由 characters 构成\]。”

我也许给人留下了这样的印象：这里全是一连串 令人鼓舞的 results。当然，一些最有意思的 work reports 的是我们还不理解的根本问题。例如， 一篇 2013 paper\* \*[neural networks 的奇特 properties](http://arxiv.org/abs/1312.6199)，作者是 Christian Szegedy、Wojciech Zaremba、Ilya Sutskever、Joan Bruna、Dumitru Erhan、Ian Goodfellow 和 Rob Fergus (2013) showed，deep networks 可能 suffer from 一些实际上相当于 blind spots 的问题。请 Consider 下方这几行 images。 左边是一个 ImageNet image，由他们的 network classified correctly。右边是一个 slightly perturbed image（perturbation 在中间），它会被这个 network classified _incorrectly_。作者们 found，每一个 sample image 都有这样的 “adversarial” images， 而不仅仅是少数特殊的情况。

![](../raw/media/dd33f07a62e7da05ee0afa1a3b7576b1d335917e6c3196e6f519670747373568.jpg)

这是一个令人不安的 result。这篇 paper used 一个 network，它 based on KSH 的 network 所用的 same code - 也就是那个 type 的 network，它 正被越来越广泛 used。虽然这样的 neural networks compute 的 functions 原则上是 continuous，但这样的 results suggest，实际中它们很可能 compute 那些 very nearly discontinuous 的 functions。更糟的是，它们会以某些方式 discontinuous， 而这些方式 violate 我们对于什么是 reasonable behavior 的直觉。这 令人担忧。此外，我们尚未充分理解到底是什么在 causing 这种 discontinuity：是 loss function 的某个方面吗？是 used 的 activation functions 吗？是 network 的 architecture 吗？ 还是别的什么？我们还不知道。

不过，这些 results 并没有听起来那么糟糕。虽然这样的 adversarial images 很 common，但它们在实践中也很 unlikely。正如 这篇 paper 所指出的：

> adversarial negatives 的 existence 看来 in contradiction with 这个 network achieve high generalization performance 的能力。确实，如果这个 network 能 generalize well，它怎么会被这些 adversarial negatives confused，而这些 adversarial negatives 又 indistinguishable from 那些 regular examples 呢？其 explanation 是， adversarial negatives 的 set 具有 extremely low probability，因此在 test set 中从未（或很少）被 observed， 然而它是 dense（非常像 rational numbers），所以它会被 found near 几乎每一个 test case。

尽管如此，令人难过的是，我们对 neural nets 的理解竟然如此 不足，以至于这种 result 最近才成为一个 discovery。当然， 这些 results 的一大好处是，它们激发了 大量 followup work。例如，最近的一篇 paper\* \*[Deep Neural Networks 会被 Easily Fooled: 对 Unrecognizable Images 的 High Confidence Predictions](http://arxiv.org/abs/1412.1897)，作者是 Anh Nguyen、Jason Yosinski 和 Jeff Clune (2014)。 shows，在 given 一个 trained network 的条件下，可以 generate 一些 images，它们在人看来像 white noise，但这个 network classifies 它们为一个 known category，且有 very high degree of confidence。这又是一个 demonstration，说明我们在 理解 neural networks 及其在 image recognition 中的 use 方面，还有很长的路要走。

尽管有这样的 results，总体情况仍令人鼓舞。我们 看到，在 ImageNet 这样 extremely difficult 的 benchmarks 上，正在取得 快速进展。我们也看到，在 real-world problems 的 solution 方面， 例如 StreetView 中的 recognizing street numbers，也正在取得快速进展。 但虽然这令人鼓舞，仅仅看到 benchmarks 上的 improvements， 甚至 real-world applications 中的 improvements，仍然不够。有些根本的 phenomena 我们仍理解不足，例如 adversarial images 的 existence。当这样的根本 problems 仍在被 discovered（更不用说 solved）时，要说我们已经接近 solving image recognition 的 problem，还为时过早。与此同时，这些 problems 也为进一步的 work 提供了令人兴奋的动力。

### [deep neural nets 的其他 approaches](http://neuralnetworksanddeeplearning.com/chap6.html#other_approaches_to_deep_neural_nets)

在这本书中，我们一直专注于一个 problem：classifying 这些 MNIST digits。这是个很有嚼头的 problem，迫使我们理解 许多强大的 ideas：stochastic gradient descent、backpropagation、 convolutional nets、regularization，等等。但它也是一个范围很窄的 problem。如果你阅读 neural networks 的 literature，就会遇到 许多我们没有讨论过的 ideas：recurrent neural networks、Boltzmann machines、generative models、transfer learning、reinforcement learning，等等，等等 $\ldots$，还有更多！Neural networks 是一个 广阔的领域。不过，许多重要的 ideas 都是我们已经讨论过的 ideas 的 variations， 稍加努力就可以理解。 在这一节中，我会带你一瞥这些尚未见过的景象。 这里的讨论并不详细，也不全面 - 那样会 大大增加这本书的篇幅。这里采用的是写意式的描述，试图 展现这个领域在思想上的丰富性，并联系其中的一些内容 与我们已经见过的东西。在这一节中，我会 提供一些通向其他资料的 links，作为深入学习的入口。当然， 这些 links 中有许多很快就会被取代，你也许会希望 寻找更新的 literature。尽管如此，我 相信其中许多根本的 ideas 会具有持久的吸引力。

**Recurrent neural networks (RNNs):** 在我们一直 using 的 feedforward nets 中，有一个 single input，它 completely determines 其余 layers 中所有 neurons 的 activations。这是 一幅非常 static 的图景：network 中的一切都是 fixed 的，带着一种 冻结般、晶体般的质感。但 suppose 我们 allow network 中的 elements 以 dynamic 的方式持续 changing。例如， hidden neurons 的 behaviour 可能不仅由 previous hidden layers 中的 activations determined，还由 earlier times 的 activations determined。确实，一个 neuron 的 activation 可能由自身在 earlier time 的 activation determined in part。这当然不是 feedforward network 中会发生的情况。 或者，hidden 与 output neurons 的 activations 也许不仅由 network 的 current input、还由 earlier inputs determined。

具有这种 time-varying behaviour 的 Neural networks 被称为 _recurrent neural networks_ 或 _RNNs_。有许多 不同的方式可以 mathematically formalizing 上一段给出的 recurrent nets 的 informal description。你可以浏览 [这篇 关于 RNNs 的 Wikipedia 条目](http://en.wikipedia.org/wiki/Recurrent_neural_network)，来感受其中一些 mathematical models。 在我写作时，该页面列出了 no fewer than 13 种不同的 models。但先不谈 mathematical details，大体上的 idea 是，RNNs 是 neural networks，其中存在某种 随 time 发生 dynamic change 的概念。而且，不出所料，它们对于 analysing 那些随 time change 的 data 或 processes 特别有用。这样的 data 和 processes 会 arise naturally 于 speech 或 natural language 等 problems 中。

目前 RNNs 被 used 的一种方式，是 connect neural networks， 使其与关于 algorithms 的传统思考方式联系得更紧密，这些思考方式 based on Turing machines 和 (conventional) programming languages 等 concepts。[一篇 2014 paper](http://arxiv.org/abs/1410.4615) developed 一个 RNN，它能 take as input 一份 关于一个 (very, very simple!) Python program 的 character-by-character description，并 use 这份 description 来 predict 其 output。Informally， 这个 network 正在 learning 去 "understand" 某些 Python programs。 [另一篇同样来自 2014 的 paper](http://arxiv.org/abs/1410.5401)， used RNNs 作为起点，来 develop 他们 called 的 neural Turing machine (NTM)。这是一个 universal computer，其整个 structure 都能被 trained using gradient descent。他们 trained 他们的 NTM 来 infer 几个 simple problems 的 algorithms，例如 sorting 和 copying。

就目前而言，这些都是 extremely simple toy models。Learning 去 execute 这个 Python program `print(398345+42598)`，并不会让一个 network 成为一个 full-fledged Python interpreter！目前还不清楚 这些 ideas 还能推进多远。不过， 这些 results 很有意思。从历史上看，neural networks 在 pattern recognition problems 上一直表现很好，而 conventional algorithmic approaches 在这些 problems 上会遇到困难。Vice versa，conventional algorithmic approaches 擅长 solving 那些 neural nets 不太擅长的 problems。 如今没有人会 implements 一个 web server 或一个 database program using 一个 neural network！如果能 develop unified models，让它们 integrate neural networks 以及更传统的 面向 algorithms 的 approaches 的 strengths，那就太好了。RNNs 和由 RNNs inspired 的 ideas 或许能帮助我们 做到这一点。

近年来，RNNs 也被 used 来 attack 许多其他 problems。它们在 speech recognition 中尤其有用。 例如，Approaches based on RNNs 已经 [在 phoneme recognition 的 accuracy 方面 set records](http://arxiv.org/abs/1303.5778)。它们还被 used 来 develop [人们 speaking 时 use 的 language 的 improved models](http://www.fit.vutbr.cz/~imikolov/rnnlm/thesis.pdf)。更好的 language models 有助于 disambiguate 那些否则会 sound alike 的 utterances。例如，一个 好的 language model 会告诉我们，"to infinity and beyond" 要 much more likely than "two infinity and beyond"，尽管 事实上这些 phrases sound identical。RNNs 已被 used 来 set 某些 language benchmarks 的新 records。

顺便说一句，这项 work 是在 speech recognition 中更广泛地 use deep neural nets 的一部分，涉及所有类型，而不只是 RNNs。例如，一种 approach based on deep nets 已 achieved [在 large vocabulary continuous speech recognition 上的出色 results](http://arxiv.org/abs/1309.1501)。另一个 system based on deep nets 已被 deployed 在 [Google 的 Android operating system](http://www.wired.com/2013/02/android-neural-network/)（相关 technical work 请参见 [Vincent Vanhoucke 的 2012-2015 papers](http://research.google.com/pubs/VincentVanhoucke.html)）。

我已经简单介绍了 RNNs 能做什么，但还没怎么介绍它们如何 work。你也许不会惊讶地了解到，许多 在 feedforward networks 中 used 的想法也能在 RNNs 中被 used。尤其是， 我们可以 train RNNs，方式是 using 对 gradient descent 和 backpropagation 的简单 modifications。许多其他在 feedforward nets 中 used 的想法，从 regularization techniques 到 convolutions，再到所 used 的 activation 和 cost functions，也都 对 recurrent nets 有用。因此，我们在本书中 developed 的许多 techniques 都可以被 adapted，以便在 RNNs 中 use。

**Long short-term memory units (LSTMs):** 一个影响 RNNs 的挑战是，早期 models 后来发现非常难以 train， 甚至比 deep feedforward networks 更难。原因就是 [Chapter 5](http://neuralnetworksanddeeplearning.com/chap5.html) 中讨论的 unstable gradient problem。 回想一下，这个 problem 通常的表现是：当 gradient 经由 layers 被 propagated back 时，它 gets smaller and smaller。这使 early layers 中的 learning extremely slow。这个 problem 在 RNNs 中实际上会更严重，因为 gradients 不只是 propagated backward through layers，它们还会 propagated backward through time。如果这个 network runs 了很长时间，就可能使 gradient 变得 extremely unstable，也很难从中 learn。幸运的是， 可以在 RNNs 中 incorporate 一种称为 long short-term memory units (LSTMs) 的想法。这些 units 由 [Hochreiter 和 Schmidhuber 在 1997 年](http://dx.doi.org/10.1162/neco.1997.9.8.1735) introduced，明确目的是帮助 address 这个 unstable gradient problem。LSTMs 使得在 training RNNs 时更容易 get 好的 results，而许多近期 papers（包括许多 我在上面链接的 papers）都会 make use of LSTMs 或相关想法。

**Deep belief nets, generative models 和 Boltzmann machines:** 当代对 deep learning 的兴趣始于 2006，当时有些 papers 解释了 如何 train 一类被称为 _deep belief network_ 的 neural network (DBN)\* \*参见 [一种用于 deep belief nets 的 fast learning algorithm](http://www.cs.toronto.edu/~hinton/absps/fastnc.pdf)，作者是 Geoffrey Hinton、 Simon Osindero 和 Yee-Whye Teh (2006)，以及相关 work， 见 [借助 neural networks 来 Reducing data 的 dimensionality](http://www.sciencemag.org/content/313/5786/504.short)，作者是 Geoffrey Hinton 和 Ruslan Salakhutdinov (2006)。。DBNs 曾在 数年间颇具影响力，但此后受欢迎程度有所下降，而 feedforward networks 和 recurrent neural nets 等 models 已经 流行起来。尽管如此，DBNs 仍有若干 properties，使得 它们值得关注。

DBNs 值得关注的一个原因是，它们是所谓的 _generative model_ 的一个例子。在 feedforward network 中，我们 specify 这些 input activations，而它们 determine 这个 network 后续 feature neurons 的 activations。像 DBN 这样的 generative model 可以按类似方式被 used，但也可以 specify 部分 feature neurons 的 values，然后“run 这个 network backward”，为 input activations generating values。更 具体地说，一个在 handwritten digits 的 images 上 trained 的 DBN 也可以（可能如此，并且需要谨慎处理）被 used 来 generate 那些 look like handwritten digits 的 images。换句话说，这个 DBN 在某种 意义上会是在 learning 如何 write。在这一点上，generative model 很像 human brain：它不仅能 read digits，还能 write 它们。 用 Geoffrey Hinton 那句令人难忘的话来说， [要 recognize shapes，先 learn 如何 generate images](http://www.sciencedirect.com/science/article/pii/S0079612306650346)。

DBNs 值得关注的第二个原因是，它们能 do unsupervised 和 semi-supervised learning。例如，当用 image data trained 时，DBNs 能 learn 对 understanding 其他 images 有用的 features， 即使这些 training images 是 unlabelled。能够 do unsupervised learning 这一点极其值得关注，无论是出于基础 科学方面的原因，还是——如果能让它 work 得足够好—— 出于 practical applications 的需要。

既然有这些吸引人的特点，为什么 DBNs 的受欢迎程度在其 作为 deep learning 的 models 时却下降了呢？部分原因是，某些 models，例如 feedforward 和 recurrent nets，已 achieved 许多惊艳的 results，比如它们在 image 和 speech recognition benchmarks 上的突破。如今有大量 关注投向这些 models，这并不令人惊讶，也完全合理。不过，这有一个不幸的 后果。这个 marketplace of ideas 往往以 winner-take-all 的方式运作，几乎所有关注都会投向 某个领域当下最流行的思路。这可能使 人们极难研究暂时不流行的 想法，即使这些想法显然确实具有长期价值。 我个人认为，DBNs 和其他 generative models 很可能 值得获得比目前更多的关注。而且，如果 DBNs 或某个相关 model 有朝一日 surpass 目前 流行的 models，我也不会惊讶。关于 DBNs 的 introduction，请参见 [这个 overview](http://www.scholarpedia.org/article/Deep_belief_networks)。我还觉得 [这篇 article](http://www.cs.toronto.edu/~hinton/absps/guideTR.pdf) 很有帮助。它主要讨论的并不是 deep belief nets _per se_，但确实包含许多关于 restricted Boltzmann machines 的有用信息，而它们是 DBNs 的关键 component。

**其他想法:** neural networks 和 deep learning 还有哪些进展呢？还有大量其他引人入胜的 work。 活跃的 research 领域包括 using neural networks 来 do [natural language processing](http://machinelearning.org/archive/icml2008/papers/391.pdf)（也参见 [这篇信息丰富的 review paper](http://arxiv.org/abs/1103.0398)）、 [machine translation](http://neuralnetworksanddeeplearning.com/assets/MachineTranslation.pdf)，以及 也许更令人意外的 applications，例如 [music informatics](http://yann.lecun.com/exdb/publis/pdf/humphrey-jiis-13.pdf)。当然，还有许多其他领域。在许多 情况下，读过本书之后，你应该就能开始跟进 近期 work，尽管（当然）你还需要填补 预期具备的 background knowledge 中的空白。

最后，让我用一篇特别有趣的 paper 来结束本节。它 combines deep convolutional networks 和一种称为 reinforcement learning 的 technique，以便 learn 如何 [play video games well](http://www.cs.toronto.edu/~vmnih/docs/dqn.pdf)（另见 [这个 followup](http://www.nature.com/nature/journal/v518/n7540/abs/nature14236.html)）。其思路是 use 这个 convolutional network 来 simplify 来自 game screen 的 pixel data，从而 turning 成一个 simpler set of features，这些 features 可以被 used 来 decide 要 take 哪个 action："go left"、"go down"、"fire" 等等。 尤其有趣的是，一个 single network learned 如何 play seven 种不同的经典 video games，而且达到 pretty well 的水平，并在其中 three 个 games 上 outperforming human experts。听起来，这一切像是在作秀，而且 毫无疑问，这篇 paper 的宣传很成功，标题是“通过 reinforcement learning 来 Playing Atari”。但如果透过表面的 包装，请想一想，这个 system 正在 taking raw pixel data——它 even 不 know 这些 game rules！——并从这些 data 中 learning 如何 在若干非常不同而且 very adversarial environments 中 do high-quality decision-making，每个都有自己的 complex set of rules。 这真是很棒。

### [关于 neural networks 的未来](http://neuralnetworksanddeeplearning.com/chap6.html#on_the_future_of_neural_networks)

**Intention-driven user interfaces:** 有个老笑话，说的是 一位不耐烦的教授对一名困惑的学生说：“不要听 我说了什么；要听我_想表达什么_。”过去， computers 常常就像那个困惑的学生一样，不明白 它们的 users 想表达什么。但这正在改变。我仍然记得 第一次 misspelled 一个 Google search query 时的惊讶： Google 居然说“你想说的是 \[corrected query\] 吗？”，并 offer 相应的 search results。Google CEO Larry Page [曾经 将理想的 search engine 描述为 understanding exactly \[your queries\] mean 什么，并 giving 你 back exactly 你想要的东西](http://googleblog.blogspot.ca/2012/08/building-search-engine-of-future-one.html)。

这是一个关于 _intention-driven user interface_ 的构想。 在 这个构想中，search 不再 responding to users' literal queries， 而是会 use machine learning 来 take vague user input、discern precisely 用户的意思，并基于这些 insights 来 take action。

intention-driven interfaces 这个想法可以 applied far more broadly，而不局限于 search。 在未来几十年，数千家 companies 将 build products，这些 products 会 use machine learning 来 make user interfaces，能够 tolerate imprecision，同时 discerning 并 acting on 用户的 true intent。 我们已经看到了一些早期的 这类 intention-driven interfaces：Apple's Siri；Wolfram Alpha；IBM's Watson；能够 [annotate photos 和 videos](http://arxiv.org/abs/1411.4555) 的 systems；以及 更多。

这些 products 大多数都会 fail。 富有创意的 user interface design 很 难，我预计许多 companies 会采用 powerful machine learning technology，并用它来 build 乏味的 user interfaces。 世界上最好的 machine learning 也无济于事，如果你的 user interface concept 很糟糕。 不过，总会剩下一些 products 能够 succeed。 随着时间推移，这将深刻改变我们如何 relate to computers。 就在不久前 - 比如说，2005 - users 还觉得 在大多数与 computers 的 interactions 中需要 precision 是 理所当然的。 的确，computer literacy 在很大程度上意味着 internalizing 这样一个想法：computers 是 extremely literal 的；单个 misplaced semi-colon 就可能 completely change 一次 与 computer 的 interaction 的 nature。 但在未来几十年，我预计 我们会 develop 许多成功的 intention-driven user interfaces，而 这会极大改变我们在 interacting with computers 时的预期。

**Machine learning、data science 与 virtuous circle of innovation：** 当然，machine learning 并不只是被用来 build intention-driven interfaces。 另一个值得关注的 application 是在 data science 中，machine learning 被用来 find 隐藏在 data 中的“known unknowns”。 这已经是一个热门领域， 相关论述也已经很多，所以我不再多说。 不过，我确实想 提到这种热潮的一个不太常被提及的 consequence： 从长远来看，machine learning 中最大的 breakthrough 可能不会是某个单独的 conceptual breakthrough。 相反， 最大的 breakthrough 将是 machine learning research 变得 profitable，通过它在 data science 和其他领域中的 applications。 如果 一家 company 能在 machine learning research 中 invest 1 dollar，并 get 1 dollar 和 10 cents back reasonably rapidly，那么大量 money 将 最终进入 machine learning research。 换句话说，machine learning 是一个引擎，推动几个重大的新 markets 的 creation，以及 technology 中的 growth 领域的形成。 结果将是大型的 teams，其中的人员拥有 deep subject expertise，并拥有 非凡 resources 的 access。 这会进一步推动 machine learning 向前发展，creating 更多 markets 和 opportunities，形成一个 virtuous circle of innovation。

**neural networks 和 deep learning 的 role：** 我一直在 广泛讨论 machine learning 如何为 technology 创造新的 opportunities。 在这一切当中， neural networks 和 deep learning 的 specific role 会是什么？

要回答这个问题，回顾历史会有所帮助。 早在 1980s，人们对 neural networks 充满兴奋与乐观，尤其是在 backpropagation 广为人知之后。 这种 热情后来消退了，到了 1990s，machine learning 的接力棒交给了 其他 techniques，例如 support vector machines。 今天，neural networks 再次风头正盛，setting 各种 records， 在许多 problems 上击败所有对手。 但谁能保证 明天不会有某种新 approach 被 developed，再次取代 neural networks 呢？ 又或者，neural networks 的进展会 停滞，而没有什么会立即出现来取代它们？

因此，广泛思考 machine learning 的未来， 要比专门思考 neural networks 的未来容易得多。 这个 problem 的一部分在于，我们对 neural networks 的理解太少。 为什么 neural networks 能够 generalize so well？ 为什么它们 avoid overfitting 的表现会如此 well，尽管它们 learn 的 parameters 的 number 非常 large？ 为什么 stochastic gradient descent works 的表现会如此 well？ 当 data sets 被 scaled 时，neural networks 会 perform 得 多么 well？ 例如，如果 ImageNet expanded by 一个 factor of $10$，neural networks 的 performance 会 improve 得比 其他 machine learning techniques 更多还是更少？ 这些都是 simple、 fundamental questions。 而目前，我们对这些 questions 的答案 理解得非常不足。 在这种情况下，很难 说 neural networks 在 machine learning 的未来会扮演什么 role。

我会作出一个 prediction：我相信 deep learning 会持续存在。 learn hierarchies of concepts、building up multiple layers of abstraction 的能力，似乎对于理解 世界是 fundamental 的。 这并不意味着明天的 deep learners 不会与今天的 radically different。 我们可能会看到所用的 constituent units、architectures 或 learning algorithms 发生重大变化。 这些变化可能非常剧烈，以至于我们不再将 resulting systems 视为 neural networks。 但它们仍然会 doing deep learning。

**neural networks 和 deep learning 是否很快会 lead to artificial intelligence？** 在这本书中，我们一直重点关注 using neural nets 来 do specific tasks，例如 classifying images。 让我们扩大 目标，并问一问：general-purpose thinking computers 又如何呢？ neural networks 和 deep learning 能帮助我们 solve (general) artificial intelligence (AI) 这个 problem 吗？ 而且，如果能，鉴于 deep learning 的 rapid 近期 progress，我们能期待 general AI 很快出现 吗？

Addressing 这些 questions comprehensively 将需要另写一本书。 这里，我只提出一个 observation。 它基于一个想法，称为 [Conway's law](http://en.wikipedia.org/wiki/Conway%27s_law):

> 任何 designs 一个 system 的 organization... 都将 inevitably produce 一个 design，其 structure 是该 organization 的 communication structure 的一个 copy。

因此，例如，Conway's law suggests，Boeing 747 aircraft 的 design 将 mirror Boeing 及其 contractors 在 747 被 designed 时的 extended organizational structure。 或者，举一个 简单、具体的例子，考虑一家正在 building 一个 complex software application 的 company。 如果这个 application 的 dashboard 应该 被 integrated with 某个 machine learning algorithm，那么 building 这个 dashboard 的人最好与这家 company 的 machine learning expert 交谈。 Conway's law 无非是这个 observation 的放大版本。

第一次听到 Conway's law 时，许多人的反应要么是“嗯， 这不是平庸又显而易见的吗？”，要么是“这不是错的吗？” 让我先从 认为它错了的 objection 说起。 作为这个 objection 的一个例子， 考虑这个 question：Boeing 的 accounting department 在 747 的 design 中哪里 show up 了？ 他们的 janitorial department 呢？ 他们的 internal catering 呢？ 答案是，organization 的这些 parts 大概并不会在 747 的任何地方 show up explicitly。 所以，我们应当将 Conway's law 理解为 referring 仅仅那些 concerned explicitly with design 和 engineering 的 organization 的 parts。

那么，另一个 objection，也就是 Conway's law 平庸又 显而易见，又如何呢？ 这也许是对的，但我不这么认为，因为 organizations 在行动时太经常无视 Conway's law。 正在 building 新 products 的 Teams 常常因为 legacy hires 而臃肿，或者， 反过来，lack 某个具备关键 expertise 的人。 想想所有 具有 useless complicating features 的 products。 或者想想 所有存在显而易见的重大 deficiencies 的 products - 例如， 一个糟糕的 user interface。 这两个 classes 中的 Problems 往往 caused by 这样一种 mismatch：为了 produce 一个好的 product 所需要的 team， 与实际被 assembled 的 team 并不匹配。 Conway's law 也许 显而易见，但这并不意味着人们不会经常忽视它。

Conway's law applies to 这样一些 systems 的 design 和 engineering：我们 一开始就对可能的 constituent parts 以及如何 build 它们有相当好的理解。 它不能被 applied directly 到 artificial intelligence 的 development，因为 AI 还不是这样的 problem：我们不知道 constituent parts 是什么。 事实上，我们 甚至不确定应该提出哪些 basic questions。 换句话说， 此时 AI 更像是 science 的 problem，而非 engineering 的 problem。 想象一下，在不了解 jet engines 或 aerodynamics 的 principles 的情况下，就开始 747 的 design。 你不会知道应该 hire 哪些类型的 experts 进入你的 organization。 正如 Wernher von Braun 所说，“basic research 就是当我不知道自己在 做什么时，我正在 doing 的事”。 是否有一个 Conway's law 的 version applies to 那些 更偏向 science 而非 engineering 的 problems？

为了深入理解这个问题，请考虑 history of medicine。 在早期，medicine 是 Galen 和 Hippocrates 这样的 practitioners 的领域，他们 studied 整个 body。但随着我们的 knowledge grew，人们不得不 specialize。我们 discovered 许多新的 deep ideas\* \*抱歉，这里又在 overloading "deep"。我不会 define "deep ideas" precisely，但 loosely 来说，我指的是那种 idea， 它是一个 rich field of enquiry 的 basis。backpropagation algorithm 和 germ theory of disease 都是很好的 examples。： 比如，想想 germ theory of disease 这样的东西，或者 关于 antibodies 如何 work 的 understanding，或者关于 heart、lungs、veins 和 arteries form 一个 complete cardiovascular system 的 understanding。这些 deep insights formed 这些 subfields 的 basis，例如 epidemiology、immunology，以及围绕 cardiovascular system 的 inter-linked fields 组成的 cluster。因此，我们的 knowledge 的 structure 已经 shaped medicine 的 social structure。这一点 在 immunology 中尤其引人注目：意识到 immune system exists，而且是一个值得 study 的 system，是一个极其 non-trivial 的 insight。因此，我们有了整整一个 field of medicine - 有 specialists、conferences，甚至 prizes 等等 - organized around 某种东西，它不只是 invisible，甚至可以说根本不是一个 distinct thing。

这是一个常见的 pattern，已经在许多 well-established sciences 中被 repeated：不仅是 medicine，还有 physics、 mathematics、chemistry 等等。各个 fields 起初都是 monolithic， 只有少数 deep ideas。早期的 experts 能够 master 所有那些 ideas。 但随着时间推移，那种 monolithic character 会 changes。我们 discover 许多新的 deep ideas，多到任何一个人都无法真正 master。因此， 这个 field 的 social structure 会 re-organizes 并 divides， 围绕着那些 ideas。我们不再有一个 monolith，而是有 fields 内的 fields 内的 fields，一个 complex、recursive、self-referential 的 social structure，它的 organization mirrors 我们 deepest insights 之间的 connections。_因此，我们的 knowledge 的 structure shapes science 的 social organization。但这种 social shape 又反过来 constrains 并帮助 determine 我们能够 discover 什么。_这就是 Conway's law 的 scientific analogue。

那么，这与 deep learning 或 AI 有什么关系？

从 AI 的早期开始，就一直有这样的 arguments： 一方说：“嘿，这不会有多难，我们有 \[super-special weapon\]”，另一方则反驳：“\[super-special weapon\] 不够。”Deep learning 是我听说在这类 arguments 中使用的最新超级特殊 武器\* \*有意思的是，这些说法往往 并非出自 deep learning 领域的 leading experts，他们一直相当 克制。例如，可以看看 Yann LeCun 的这篇 [深思熟虑的 帖子](https://www.facebook.com/yann.lecun/posts/10152348155137143)。这一点与这个 argument 早先的许多 版本有所不同。；这个 argument 早先的版本 used logic，或 Prolog，或 expert systems，或者当时最 powerful 的任何 technique。这类 arguments 的问题在于， 它们没有提供任何好办法，让你判断任何 给定的 candidate 超级特殊武器究竟有多 powerful。当然，我们刚刚花了 一章 reviewing evidence，表明 deep learning 能够 solve extremely challenging problems。这确实看起来非常令人兴奋，也很 promising。 但 Prolog 或 [Eurisko](http://en.wikipedia.org/wiki/Eurisko) 或 expert systems 这样的 systems， 在它们当年也同样如此。因此，仅仅是一组 ideas 看起来很 promising，并不能说明太多。我们怎么判断 deep learning 是否 确实与这些早先的 ideas 不同？有没有某种办法，能够 measuring 一组 ideas 有多 powerful、多 promising？Conway's law suggests，我们可以用一个 rough、heuristic 的 proxy metric 来 evaluate associated to 那些 ideas 的 social structure 的 complexity。

因此，有两个问题要问。首先，这一组 associated to deep learning 的 ideas 有多 powerful，按照这个关于 social complexity 的 metric 来看？其次，我们需要多 powerful 的 theory， 才能 build 一个 general artificial intelligence？

关于第一个问题：当我们审视今天的 deep learning 时，它是一个 令人兴奋、进展迅速，但也相对 monolithic 的 field。这里 有少数 deep ideas，以及少数主要的 conferences，其中几个 conferences 之间有 substantial overlap。而且，paper 接着 paper，都在 leveraging 同一组 basic ideas：using stochastic gradient descent (或一个 close variation) 来 optimize 一个 cost function。 这些 ideas 如此 successful，实在太好了。但我们尚未 看到的是大量 well-developed subfields，每个都在 exploring 各自的一组组 deep ideas，在许多方向上 pushing deep learning。因此， 按照 social complexity 的 metric 来看，deep learning，如果 你能原谅这个双关，仍然是一个相当 shallow 的 field。现在 一个人仍有可能 master 这个 field 中大多数 deepest ideas。

关于第二个问题：为了 obtain AI，需要一组多 complex、多 powerful 的 ideas？ 当然，这个问题的答案是： 没人确切知道。但在[附录](http://neuralnetworksanddeeplearning.com/sai.html)中，我 examine 关于这个问题的一些现有 evidence。我的 conclude 是，即使 相当乐观地看，也需要许多、许多 deep ideas 才能 build 一个 AI。因此，Conway's law suggests，为了达到那一步， 我们将 necessarily 看到许多 interrelating disciplines 的 emergence，它们有着 complex 而惊人的 structure，mirroring 我们 deepest insights 中的 structure。在 neural networks 和 deep learning 的 use 中，我们尚未看到这种 rich social structure。因此，我 认为，我们距离 using deep learning 来 develop general AI 还有若干 decades (至少)。

我费了很大力气来 construct 一个 argument，它是 tentative，或许显得相当显而易见，而且有一个 indefinite conclusion。这无疑会让渴望确定性的人感到沮丧。 在网上到处阅读时，我看到许多人大声宣称他们对 AI 有非常 确定、极为坚定的看法，却往往基于 flimsy reasoning 和 non-existent evidence。我坦率的看法是： 现在下判断还太早。正如那个老笑话所说，如果你问一个 scientist 某个 discovery 还有多久，而对方说“10 years” (或更久)， 他们的意思就是“我根本不知道”。AI，就像 controlled fusion 和其他几项 technologies 一样，距离实现还有 10 years 的说法已经持续了 60 多 years。另一方面，在 deep learning 中，我们确实拥有 一个 powerful technique，它的 limits 尚未被 found，还有许多 wide-open fundamental problems。这是一个令人兴奋的创造性 机会。
