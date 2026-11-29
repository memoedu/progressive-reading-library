# Introduction to machine learning

## Computer science

### Data science

#### Machine learning

##### Introduction to machine learning

###### Introduction to machine learning

      - 如今，当你 open 你的 mailbox 时，你不会看到那么多 spam emails，因为它们会被 automatically filtered 至一个单独的 folder。如果你收到一个使用 unknown language 的 document，只需一次 click，就能轻松 translate 它为你能理解的任何其他 language。在你甚至还没意识到你的 credit card 已被盗时，你的银行就会 based on 某些 suspicious activity 来 blocks 它。你最喜欢的 streaming service 总会 suggests 你会喜欢的电影，而你最喜欢的商店给你的优惠也总是恰好符合你的需要。

      - 这一切都要归功于 **Machine Learning (ML)**，它是如今蓬勃发展的 Artificial Intelligence (AI) 的一个 subfield。借助 ML 可以被 solved 的 problems 的 scope 非常广泛，我们这里只会简要介绍其中一些。Machine learning 不断在现实生活中帮助我们——clinicians 正在 partially automating diagnosing patients 的 process，还有多种 applications 通过 using optical character recognition (text recognition) 和 text-to-voice systems，为有 disabilities（例如 visual impairment）的 users provide assistance。ML algorithms 是许多 security systems 的核心，例如 credit card fraud detection，它 falls under 更广泛的 anomaly detection 这一 category。Facial recognition 被 applied 于从 automated law enforcement 到 phone screen unlocking 的各种 problems。我们甚至可能 based on historical data 来 predict 未来——weather forecasting、currency exchange rates prediction 或针对 items 的 demand estimation，都是由 time-series forecasting 提供的。

      - 这个主题将是对 machine learning 世界的一次简短 introduction。

      - ![](../../media/39e7f984019da810b53e5ea2ba5a92715e4f3f4265d7866a987ab2959779ebad.png)

      - 什么是 machine learning？

        - 你可能经常听到 **machine learning** 这个术语，但它究竟是什么意思？嗯，ML 的 goal 是 create 能够 learn from 过去的 experiences，并 transfer 这些 knowledge 至新的 cases 的 **algorithms**。我们来看一个 example。

        - 假设我们想 create 一个 ML-based spam filtering system。为此，我们需要 collect 一些过去 received 的 emails，既包括 informative 的，也包括被 marked as spam 的，并向 algorithm introduce 它们及其 labels。接着，algorithm 会尝试 learn 如何 distinguish between 这两个 types 的 mail。learning process 结束后，我们的 **model** 就能够 analyze 新的 incoming emails，并 filter out 其中属于 spam 的那些。ML 中的 model 是一个 algorithm 所 learned 内容的 representation——也就是在 data 上 running 一个 algorithm 的 result。model 与 ML algorithm 之间的主要 difference 在于，algorithm 只是 describes 这些 procedures，而 model 同时具有 data 和 procedures 的 set，以便 make predictions。

        - 这里的关键在于，我们并不 teach 这个 algorithm 这两个 types 的 emails 如何 彼此 differ——我们只是 show 一些过去的 examples，让 algorithm 自己 figure it out。挺酷的，对吧？

        - 需要提到的是，对同一个 mail client 的不同 users 来说，spam 的 notion 可能是 different 的。确实，虽然一封关于 machine learning 暑期学校的 email 可能让你感兴趣，但学习中世纪音乐的人可能会认为它是 spam。因此，如果你对不同的 datasets（例如你的 mailbox 和你朋友的 mailbox）apply 同一个 ML algorithm，最终就会得到完全 different 的 spam filters。

        - ML 可以被 applied 来 solve 许多不同的 problems。简而言之，主要有三种 ML settings，即 **supervised, unsupervised,** 和 **reinforcement learning**。

        - ![](../../media/32ee9149af78345c7dee7e36eed9daaae870256e30151afc05843cff8421a9a5.png)

        - 请注意，这个 classification 并不是 exhaustive，而且还有 mixed-setting approaches。

      - Supervised learning

        - 在 **supervised learning** 中，我们的 goal 是在已有 correct output 与之 associated 的 data 上 ran 一个 algorithm 之后，predict 一个 output——我们称这种 data 为 **labeled data**。model 的 goal 是 capture data 与 labels 之间的 underlying relationship，并在 given 一些 input 时，predict 这个 correct output。

        - 如果 label 只能 take on 少数几个 distinct values，这个 problem 就被 referred to as **classification**。上面介绍的 Spam filtering 是 classification problem 的一个典型 example。每封 email belongs to 两个 categories 中的一个：spam 或 general。我们来看另一个 scenario：我们想 train 一个能 recognizes hand-written digits 的 ML model。那么，每个 digit 的 image 都必须 associated with 10 个 classes 中的一个，范围为 from 0 to 9。

        - classification 的另一个 example 是 text categorization。有大量 pre-defined topics（例如 politics、economy、sports、culture、hobbies 等），而每个 text 都可以 cover 其中几个（例如 politics 和 economy、hobbies 和 sports）。那么，这个 task 就是为每个 text predict 其 correct topics。

        - 如果 label 是 numerical，这个 problem 就被 referred to as **regression**。regression problem 的一个 example 是 based on 一个人的 education、occupation、background 和其他 factors 来 predicting 其 yearly income，或者 based on property 的 location 和 size 来 predicting real estate prices。

      - Unsupervised learning

        - 另一种 machine learning setting 是 **unsupervised learning**。input data 并不 contains 关于我们想 predict 的 property 的任何 information。

        - unsupervised ML algorithm 的一个典型 example 是 **clustering**。它的 goal 是 based on 它们有多 similar，group 来自 data 的 examples 为所谓的 **clusters**，也就是 groups。Clustering 经常被 used 于 market research，以便 based on consumers 的 purchasing behavior 来 identify similar groups。在 bioinformatics 中，clustering 有助于 categorize 具有 similar functions 的 genes，并 gain insights into structures inherent to populations。

        - Unsupervised techniques 也常被 used 来 solve 所谓的 **anomaly detection** tasks，其 goal 是 automatically detect 那些 significantly different from 其余 data 的 suspicious events。Anomaly detection techniques 在 banks 中被广泛 used 来 detect fraudulent transactions，也用于 aviation、health monitoring systems 等领域。

        - supervised 和 unsupervised approaches 之间的 differences 在于 supervised setting 中对 labeled data 的 usage，以及确实 knowing 来自 model 的 expected results；而在 unsupervised approach 中，algorithm 必须在没有 correct label present 的情况下 find data 中的 underlying structures。

      - Reinforcement learning

        - 在 **reinforcement learning (RL)** 这个 setting 中，我们有一个 agent，它 interacts with 这个 environment，并且必须纯粹通过 trial and error 来 figure out 一个 optimal decisions 的 set。这个 problem 通常 formulated 为通过 taking 不同的 steps 和 forming strategies 来 maximizing 这个 reward。没有 pre-existing data 能事先 tell 这个 optimal strategy（也就是说，RL 中没有 ground truth labels）。

        - RL 的一些现实 applications 包括 finance——拥有 historical data 可能不足以 decide 何时 sell、buy 或 hold 这些 stocks，而在这个 setting 中，RL gives 这个 optimal strategy，以 maximize 这些 returns。RL applications 中最著名的例子之一或许是 AlphaGo，这是一个 combines supervised learning 与 RL 来 play 这个 board game Go 的 program，而且它是第一个 defeat professional player 的 Go program，那是在 2015。

      - Conclusions

        - Machine learning algorithms 能够从 collected data 中 learn，并 apply 这些 knowledge 到 unknown cases。

        - Supervised learning refers to 一种 setting，在这种 setting 中，我们希望从 data 中 learn，以 predict 某个特定 target variable 的 value。

        - 在 unsupervised learning 中，没有要 predict 的 target attribute。目标是 explore 这些 data 的 hidden structure。

        - 在 reinforcement learning 中，我们旨在通过 trial and error 来 find 一个 optimal strategy。
