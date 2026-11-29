# Introduction to neural networks

## Computer science

### Data science

#### Machine learning

##### Introduction to deep learning

###### Introduction to neural networks

      - Neural networks 是 loosely inspired by brain 的 machine learning models。它们 consist of 由 connected artificial neurons 组成的 layers，这些 neurons process data 并 produce 一个 prediction。

      - neural networks 如何 work

        - 一个 neural network 在 data 中 learns to recognize patterns。它是 made of 许多被称为 nodes 或 neurons 的 simple processing units 的。每个 connection 都位于两个 nodes 之间，并有一个 weight；在 training 期间，这个 network adjusts 这些 weights，使它的 predictions get closer to 那些 correct answers。

        - 在 **forward propagation** 中，input data passes through 这个 network 的 layers。每个 layer 对 data performs calculations，并 passes 这个 result 给下一个 layer。最后一个 layer produces 这个 prediction，例如一个 class label 或一个 set of values。

        - 在 **backward propagation**，也就是 backpropagation 中，这个 network compares 它的 prediction 与 correct answer，并沿着各个 layers works backward，以 find out 每个 weight 应当如何 change 才能 reduce 这个 error。

        - 一个常见问题是 **overfitting**：这个 network fits 它的 training data 如此 closely，以至于它 learns noise 和 specific to 该 data 的 details，随后在新的 data 上 makes worse predictions。

        - 另一方面，neural networks 能 handle 非常 large 且 complex 的 datasets，而且随着它们在更多 data 上被 trained，通常会 get better。

      - Neural networks 与 deep learning

        - 一个 neural network 是一种 made of 多个由 connected neurons 组成的 layers 的 machine learning model。Neural networks 被 used 于 image recognition、speech recognition、natural language processing 以及许多其他 tasks。

        - **Deep learning** 是 machine learning 的一个 subfield，它 uses 具有许多 layers 的 neural networks，这些 networks 被称为 deep neural networks。每个 layer works on 前一个 layer 的 output，因此这个 network 自行从 data 中 learns features：最初几个 layers 中的是 simple 的，后面几个 layers 中的是更 abstract 的。这使得 deep learning 很适合 images、audio 和 text，因为其中的 data 是 complex 且 unstructured 的。

      - neural networks 的 History

        - Neural network research 始于 1940s，当时 scientists 试图以 mathematical form 来 describe brain 的 neurons。在 1943，Warren McCulloch 和 Walter Pitts proposed 了 threshold logic unit (TLU)，这是一种 simple neuron model，它 outputs 1 或 0，取决于它的 input 是否 passes 一个 threshold。在 1950s 后期，Frank Rosenblatt proposed 了 perceptron，这是一种用于 simple linear classification 的 single-layer network。

        - Multi-layer networks 在 1960s 和 1970s 被 studied，但 computers 很 slow，而且没有实用的方法来 train 它们。在 1974，Paul Werbos 在他的 PhD thesis 中 described 了用于 training multi-layer networks 的 backpropagation algorithm。在 David Rumelhart、Geoffrey Hinton 和 Ronald Williams 的一篇 1986 paper 之后，这个 method 变得广为人知。在 1980s 和 1990s，neural networks 找到了最初的 practical uses，例如在 bank checks 上 reading handwritten digits。

        - 自大约 2012 起，得益于 large datasets 和 fast hardware，deep learning 已迅速 progressed。Deep networks 现在在 image 和 speech recognition 以及 natural language processing 中 give best results，ChatGPT 等 large language models 也同样是 neural networks。

      - neural networks 的 applications 和 implementations 的 Examples

        - 在 image recognition 中，neural networks 在 images 和 videos 中 identify objects、people 和 scenes，并且它们 power image search、tagging 和 captioning。在 speech recognition 中，它们 transcribe speech to text，并在 voice assistants、dictation software 和 speech-to-text services 中 recognize spoken commands。

        - 在 natural language processing 中，neural networks understand 并 generate text：它们 translate、summarize、analyze sentiment，并 answer questions。其他 applications 包括 self-driving cars、healthcare、recommendation systems、robotics、fraud detection 和 games。

        - 一个 neural network 可以通过 supervised、unsupervised 或 reinforcement learning 被 trained，而且它通常是一个 larger system 的一部分。

      - classic ML 与 NN 之间的 conceptual difference

        - Neural networks 在几个方面 differ from classic machine learning algorithms。

        - Classic ML algorithms，例如 linear regression、logistic regression 和 decision trees，都有一个 simple structure：一个带有少量 coefficients 的 formula，或一个由 if-then rules 组成的 tree。一个 neural network 有许多由 connected neurons 组成的 layers，这让它能够 model much more complex patterns。

        - Classic algorithms 通常需要 manual feature engineering：一个人决定从 raw data 中 compute 哪些 features，并以 algorithm 能够 use 的 form 来 prepares 它们。Neural networks 会自行从 data 中 learn 有用的 features。

        - Linear models 不能 capture non-linear relationships，除非你手动 add non-linear features。Decision trees 和其他 non-linear methods 表现更好，但它们仍难以应对 very complex relationships，例如 raw images 或 speech 中的那些。Neural networks 通过其 neurons 的 non-linear activation functions 来 model non-linearity。

        - 代价是 neural networks 比 classic algorithms 需要多得多的 computing power，而且要 explain 它们为何会 make 某个 prediction 也更难。

      - 为什么 NN 变得如此受欢迎

        - 当有了足够的 data 来 train deep networks 时，Neural networks 就变得受欢迎了；这些 deep networks 能够 learn complex patterns，但需要许多 examples 才能做到这一点。

        - Graphics processing units (GPUs) 也发挥了很大作用。GPUs 是为了 render graphics 而 built 的，这需要许多 simple calculations running in parallel。Training 一个 neural network consists of 同类 calculations，其中大多是 matrix multiplications，因此 GPUs train large networks 时比普通的 processors much faster。

        - Open-source libraries，例如 PyTorch、TensorFlow/Keras 和 JAX，让 researchers 和 developers 更容易 build、train 和 deploy neural networks。

      - Conclusion

        - 一个 neural network 通过 adjusting 其 neurons 之间 connections 的 weights 来从 data 中 learns patterns：forward propagation makes 一个 prediction，而 backpropagation corrects 这些 weights。

        - Deep learning uses 具有许多 layers 的 networks，这些 networks 会自行 learn data 的 features。

        - 与 classic ML algorithms 相比，neural networks 能够 model more complex、non-linear patterns，但它们需要更多 computing power，而且更难 interpret。

        - Large datasets、GPUs 和诸如 PyTorch 这样的 open-source libraries 让 neural networks 变得实用，而它们如今在 image 和 speech recognition 以及 language processing 中处于领先地位。
