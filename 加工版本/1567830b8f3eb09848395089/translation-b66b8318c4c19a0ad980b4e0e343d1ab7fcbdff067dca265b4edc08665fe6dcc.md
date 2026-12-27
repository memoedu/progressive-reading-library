亲爱的 [David](http://dpb.bitbucket.org/)：

恐怕我前几天脱口而出的回应没有经过充分考虑；当你说起要修读 calc III 和 linear algebra，却因为“wolfram alpha 现在就能完成所有这些事情”而遭到一位朋友的反对时，我的第一反应是惊恐——所以我才回答说，虽然我经常后悔没有认真对待某门课，因为后来遇到过本可以充分运用那些 skills 的情形，但我从未对自己说过：“[learn 那个 fundamental mathematical concept，并且充分 use 它，直到我真正 understand 它，真是浪费时间](http://www.dartmouth.edu/~matc/MathDrama/reading/Wigner.html)。”

但这会不会是 selection bias？比起我没有 use 的 math，我更容易想起自己 use 的 math。为了核实，我们来看看我在本科期间修读的九门 math 课。如果排除我做过的那些显然以 math 为导向的工作（pure math 和 CS theory，再加上 femtosecond optics），只考虑我是否在非 math 导向的工作中 use 过 math skills，那么我发现：有三门课的内容，我曾经连续几个月乃至几年每天都 use（Calc I/II、Linear Algebra 和 Calc III）；有三门课在一些短暂时期发挥过无可替代的作用（Combinatorics、Error Correcting Codes 和 Computational Learning Theory）；有一门课，如果在需要的时候我还记得任何相关信息，本来会派上用场（Graduate Level Matrix Analysis）；有一门课的内容，我只依靠过一次（Mathematical Economics）；只有一门课，我想不起曾经将它 directly applying 到任何非 math 性质的工作中（Real Analysis）。下面就是我后来如何 use 这些内容的：

**Calculus I/II[1](https://danluu.com/math-bias/#fn:1)**：对于处理真实的 physical things 以及 physically inspired algorithms 至关重要。此外，我最有效的技巧之一，就是在 error bounds 不太高而又需要很高 speed 的情况下，用 Taylor 或 Remez series（或其他某种 approximation function）来 substituting 一个 complicated function。

**Linear Algebra**：虽然我曾经好几年没有用到它，但由于 [matrices 是多么 general](http://walpurgisriot.github.io/blog/2014/01/03/matrix-meditation.html)，很难想象自己能在余下的职业生涯中一直避开 linear algebra。

**Calculus III**：与 Calc I/II 相同。

**Combinatorics**：即使没有其他用处，至少也能在面试中给人留下深刻印象。我在面试之外 use combinatorics，大多是因为看出了那些看似 complicated 的 problems 的 simplifications；它与 probability 和 [randomized algorithms](https://danluu.com/randomize-hn) 能很好地 combines。

**Error Correcting Codes**：当你需要 [ECC](http://en.wikipedia.org/wiki/Error-correcting_code) 时，没有什么能替代它。更 generally 地说，information theory 的价值无可估量。

**Graduate Level Matrix Analysis**：从学到这些内容，到从事能够用上这些知识的工作，中间隔了十年。不过，这仍然值得，原因与 Linear Algebra 之所以重要的原因相同。

**Real Analysis**：想不起任何 direct applications，不过这些内容有助于 understanding topology 和 measure theory。

**Computational Learning Theory**：有助于让 machine learning 中人们觉得可怕的那些部分变得相当容易，也能为 ML 中那些更像 alchemy 而非 engineering 的 areas 提供 intuition。

**Mathematical Economics**：[Lagrange multipliers](http://en.wikipedia.org/wiki/Lagrange_multiplier) 有时确实派上了用场，不过更多是在 engineering 中，而不是 programming 中。

九门里面有七门。不错。所以，我不太确定该如何使自己的经历与一种常见看法相协调：除了 computer graphics 和 machine learning 等少数冷门 areas 之外，[没有](https://news.ycombinator.com/item?id=6949849) [必要](https://news.ycombinator.com/item?id=519928) [去](http://www.catb.org/~esr/faqs/hacker-howto.html#mathematics) [understand](https://news.ycombinator.com/item?id=3040286) [textbook](https://news.ycombinator.com/item?id=571090) [algorithms](http://www.reddit.com/r/programming/comments/1250eg/how_to_crack_the_toughest_coding_interviews_by/c6sb39l)，更不用说 math 之类更加 abstract 的 concepts 了。

一部分原因是我找到的工作存在 selection bias；从事 math 性质工作的公司更有可能愿意和我聊聊。几周前，我与我们以前在 [Hacker School](https://www.hackerschool.com/) 的一群朋友长谈了一番，他们现在经常在招聘会上招人；其中几位朋友的公司并不在 research 与 engineering 的 intersection 开展业务，他们提到，遇到像我这样的人时，他们会礼貌地设法结束交谈，因为他们知道我不会接受他们公司的工作[2](https://danluu.com/math-bias/#fn:3)。

但这不可能全是 selection bias。即使在性质完全不是 mathematical 的工作中，math 也给我带来了很多实际帮助。即便是与 math 几乎毫不相干的 low-level systems 工作，也常常能找到一个 simple combinatorial proof，来 show 一个看起来愚蠢得不可能 correct 的 solution，实际上是 optimal 的，或者是 correct with high probability；即使所做的工作远远超出 numerical methods 的范围，有时也会遇到这样的情况：bottleneck 是某个 function，而使用 Taylor expansion 或 Newton's method 之类大一程度的 approximation technique，就能使它被 more quickly computed。

回顾我的职业生涯，understanding algorithms 和 computer architecture 给我的回报比 understanding math 更多，但我确实喜欢 math，也很高兴稍微懂一点 math，让我的职业生涯偏向了更多 mathematical 的工作，并在一些极其 non-mathematical 的工作中，给我带来了一些 mathematical 的小插曲。

综合考虑，我真正的立场比自己原先想的要宽松一些：如果你喜欢 math，那么纯粹为了 solving problems 的乐趣而多修一些课是值得的；但如果你的主要目标是从 academic career 转向 programming，那么修读 math 课并不是利用时间的最佳方式。

祝好，  
Dan

[此处有俄语译文](http://itmozg.ru/news/1232/)

* * *

1.  一位才华横溢却又疯狂的讲师，把以 theorem/proof 为导向的 [Apostol text](http://www.amazon.com/gp/product/0471000051/ref=as_li_qf_sp_asin_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=0471000051&linkCode=as2&tag=abroaview-20) 两个学期的内容压缩进两个月里讲完，等我们把书讲完之后，他便开始讲 complex analysis。直到上了这门课，我才意识到 math 很有趣。这条 footnote 其实应该放在课程名称上，但 rdiscount 不允许你把 footnote 放在 bolded text 上或其中。 [\[返回\]](https://danluu.com/math-bias/#fnref:1)
2.  顺便说一句，这完全不是事实。能看看 product oriented role 是什么样子，会是件特别棒的事。就目前而言，我与任何实际 customer 之间都隔着五个 teams。唉，好吧。我比上一份工作时又近了一步。 [\[返回\]](https://danluu.com/math-bias/#fnref:3)