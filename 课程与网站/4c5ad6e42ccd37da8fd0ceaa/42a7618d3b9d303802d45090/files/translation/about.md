# What this book is about

[原课页](http://neuralnetworksanddeeplearning.com/about.html)

Neural networks 是有史以来发明的最美妙的 programming paradigms 之一。在 programming 的 conventional approach 中，我们告诉 computer 该做什么，breaking big problems up into 许多 small、 precisely defined tasks，让 computer 能够 easily perform。相 比之下，在一个 neural network 中，我们不会告诉 computer 如何 solve 我们的 problem。而是由它 learns from observational data，figuring out 它自己针对当前 problem 的 solution。

Automatically learning from data 听起来很有前景。不过，直到 2006，我们仍不知道如何 train neural networks 来 surpass 更 traditional approaches，只有少数 specialized problems 例外。 在 2006 发生的变化，是发现了用于 所谓的 deep neural networks 中的 learning 的 techniques。这些 techniques 如今被称为 deep learning。它们后来又被进一步 developed，如今 deep neural networks 和 deep learning 在许多 important problems 上 achieve outstanding performance，领域包括 computer vision、speech recognition 和 natural language processing。它们正以 large scale 被 deployed，使用它们的是 Google、Microsoft 和 Facebook 等公司。

这本书的目的是帮助你掌握 neural networks 的 core concepts，包括 deep learning 的 modern techniques。在 读完这本书后，你将已经 written code，这些 code uses neural networks 和 deep learning 来 solve complex pattern recognition problems。而且你将有基础，能够 use neural networks 和 deep learning 来 attack 你自己构想的 problems。

### [一种 principle-oriented approach](http://neuralnetworksanddeeplearning.com/about.html#a_principle-oriented_approach)

这本书所依据的一个信念是：对 neural networks 和 deep learning 的 core principles 有扎实的理解，要好于对一长串 ideas 只有模糊的理解。如果你已经充分理解 core ideas，就能很快 理解其他新内容。用 programming language 的术语来说，可以 将这看作掌握一种新 language 的 core syntax、libraries 和 data structures。 你可能仍然只“了解”整个 language 的一小部分 - 许多 languages 拥有庞大的 standard libraries - 但新的 libraries 和 data structures 可以很快而且 轻松地被理解。

这意味着，这本书绝对不是一本教你如何 use 某个 特定 neural network library 的 tutorial。如果你主要想熟悉一个 library，就不要读这本书！找到你想 学习的 library，然后通读它的 tutorials 和 documentation。但请 留意。虽然这能立即带来 problem-solving 的回报，但如果你 想理解 neural networks 中究竟发生了什么，如果你 想获得多年以后依然适用的 insights，那么 仅仅学习某个热门 library 是不够的。你需要理解那些 持久、经久不衰的 insights，它们构成了 neural networks 如何 work 的基础。 Technologies 来了又去，但 insight 永存。

### [一种 hands-on approach](http://neuralnetworksanddeeplearning.com/about.html#a_hands-on_approach)

我们将通过 attacking 一个具体的 problem，学习 neural networks 和 deep learning 背后的 core principles：也就是 teaching 一个 computer 去 recognize handwritten digits 的 problem。这个 problem 极其 难以 solve，若 using programming 的 conventional approach。 然而，正如我们将看到的，它却能被相当好地 solved，只需 using 一个 simple neural network，仅需几十 lines of code，而且不需要 special libraries。此外，我们还将通过许多 iterations 来 improve 这个 program，gradually incorporating 越来越多的 core ideas， 这些 core ideas 关乎 neural networks 和 deep learning。

这种 hands-on approach 意味着，你需要一些 programming experience 才能阅读这本书。但你不需要是 professional programmer。我已经用 Python (version 2.7) written 了 code， 即使你并不 program in Python，只要稍微花点功夫，应该也很容易理解。 在这本书的学习过程中，我们将 develop 一个小型 neural network library，你可以 use 它来 experiment，并 加深理解。所有 code 都可供 download，地址在 [这里](https://github.com/mnielsen/neural-networks-and-deep-learning)。 在读完这本书后，或者在阅读过程中，你都可以轻松 掌握某个更 feature-complete 的 neural network libraries，它们旨在供 use in production。

顺带一提，阅读这本书的 mathematical requirements 并不高。大多数 chapters 都有一些 mathematics，但通常 只是 elementary algebra 和 plots of functions，我想大多数 读者都能应付。我偶尔也会用到更 advanced mathematics，但已经安排好内容，即使 有些 mathematical details 让你不太明白，你也能跟上。唯一一个 uses heavier mathematics extensively 的 chapter 是 [Chapter 2](http://neuralnetworksanddeeplearning.com/chap2.html)，它 requires 一点 multivariable calculus 和 linear algebra。如果你对它们 不熟悉，我在 [Chapter 2](http://neuralnetworksanddeeplearning.com/chap2.html) 的开头安排了一段 discussion，讲述如何应对其中的 mathematics。如果你觉得 实在难以读下去，可以直接跳到 这个 chapter 的 main results 的 [summary](http://neuralnetworksanddeeplearning.com/chap2.html#the_backpropagation_algorithm)。 无论如何，都不必在一开始就为 此担心。

一本书很少会同时追求 principle-oriented 和 hands-on。但我相信，如果我们 build out neural networks 的 fundamental ideas，你就能学得最好。我们将 develop living code， 而不只是 abstract theory，这些 code 是你可以 explore 和 extend 的。这样 你就能在 theory 和 practice 两方面理解 fundamentals，并且 为进一步增长知识做好准备。
