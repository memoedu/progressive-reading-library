# 测试与非形式化推理｜Testing v. informal reasoning

---

## 正文

这是为 Hacker School 的每周论文共读系列中 [Out of the Tar Pit](https://github.com/papers-we-love/papers-we-love/raw/master/design/out-of-the-tar-pit.pdf) 一文写的一篇即兴评论。

我觉得这个想法本身相当有意思，它是在论文末尾的第 7-10 节中提出的。不过，对于这个想法的 motivation，我有一些异议，而这部分占了论文前 60% 的篇幅。

我不打算像博客上常见的那样逐条反驳，而只评论一个广为流传的想法；我认为它不仅错误，而且确实有害。

有一种说法认为，“informal reasoning” 比 “testing” 更重要[1](https://danluu.com/tests-v-reason/#fn:1)，主要依据是 Dijkstra 的这段话：

> testing 是无可救药地 inadequate 的....（它）可以非常 effectively 地用于 show bugs 的 presence，却永远不能 show 它们的 absence。

他们接着提出了许多相关说法，例如：“关键问题是，对处于某个特定 state 的 system 或 component 进行的 test（无论哪一种），完全不能告诉你这个 system 或 component 恰好处于另一个 state 时的 behavior。”由此得出的 conclusion 是，stateless simplicity 是唯一可能的 fix。不用说，他们 assume，simplicity 确实是可能的。

对于 testing 的那部分说法，我其实是同意的——如果你 create 的 system 太过 complex，以至于无法 formally verify，就没有办法 avoid bugs。

然而，许多 real systems 有着太多 irreducible complexity，无法使其变得 simple。根据我自己的经验，没有人可能指望把一个现代 high-performance CPU 理解得足够透彻，从而对它的 correctness 进行 informally reason。这不仅现在是 true，几十年来一直都是 true。只要有人 introduces 任何一种 speculative execution 或 caching，这就成为 true 了。这些东西是 inherently stateful 且 complicated 的。它们如此 complicated，以至于 model performance（为了 run experiments 来 design high performance chips）的唯一办法，就是 simulate precisely 将会发生什么，因为 exact results 太过 complex，人类无法对其 reason，而且太过 messy，无法做到 mathematically tractable。做出一个 simple CPU 是可能的，但做不出一个既 fast 又 simple 的 CPU。这不仅适用于 CPUs——performance complexity 会 [leaks all the way up the stack](http://duartes.org/gustavo/blog/post/performance-is-a-science/)。

而且，并非只有 high performance hardware 和 software 才是 complex 的。有些 domains 就是非常 complicated。tax code 有 [73k 页之长](http://finance.townhall.com/columnists/politicalcalculations/2014/04/13/2014-how-many-pages-in-the-us-tax-code-n1823832)。对于如此 complicated 的东西，根本不可能 reason effectively，而这么 complicated 的东西还有很多。

还有一个事实：我们是人。我们会犯错。Euclid's elements 在第一个 theorem 中就 contains 一个 bug。Andrew Gelman 喜欢用[这个例子](http://andrewgelman.com/2014/12/25/common-sense-statistics/)：一个已经 published 的 probability result “显然”是 bogus 的（但 authors 或 peer reviewers 并没有看出来）。据说，著名的 Intel CPU bugs 之一就是因为他们“知道”某个东西是 correct 的，所以没有对它进行 testing。无论多么聪明或知识渊博，人类都不可能始终 reasoning correctly。

那么，你该怎么办？你要 write tests！对于任何超过一定 complexity 水平的东西，它们都是 necessary 的。authors 的 argument 是，它们并不 sufficient，因为 state space 是 huge 的，而且对一个 state 的 test，确实完全不能告诉你对任何其他 state 的 test 会怎样。

如果你把自己的 system 看作某种不可知的 black box，这就是 true 的，但实际情况却并非如此。有很多 [unit testing tools](http://researcher.watson.ibm.com/researcher/view_group.php?id=2987) 会根据 similar inputs 如何 affect similar states 来进行 state space reduction，进行 symbolic execution，等等。事实证明，这样做效果相当好。

而且，即使不借助 formal methods，使用普通的 tests 也能看到这一点。John Regehr 曾指出，当 [Csmith](http://embed.cs.utah.edu/csmith/) finds 一个 bug 时，test case reduction 往往会 finds 一大批其他 bugs。事实证明，tests 经常能告诉你一些关于 nearby states 的情况。

这不仅仅是一个 theoretical argument。我在一家主要依靠 testing 的公司做了 7.5 年的 CPU design/verification/test。在那段时间里，我能想起由客户发现的 bugs 有两个（而不是由我们的 testing 发现的）。其中一个是 manufacturing bug，没有 software analogue。对应的 software equivalent 会是：software 正常 works 多年，随后经过大量 high temperature 下的 usage，1% 的客户突然再也无法使用他们的 software。这很糟糕，但并不是任何类似于 software testing 的环节的 failure。

另一个 bug 是一个真正的 logical bug（当然是在 cache memory hierarchy 中）。我们把带有真实 bug 的 chip samples 交给了客户，这相当令人尴尬，但我想，大多数公司对于七年半里只有一个 logical bug 的情况，都会相当满意。

Testing 也许不足以 find 所有 bugs，但它可以足以 achieve 比几乎任何 software company 愿意追求的水平都更好的 reliability。

感谢（或者也许该说反过来感谢）David Albert 激我写下这篇回应，也感谢 Govert Versluis 发现了一处笔误。

* * *

1.  讨论这类说法总有点别扭。就像 nature v. nurture 一样，如果我们把任意一个 quantity set 为 zero，显然都会得到 bad results，而且它们的 interact 方式使得 non-zero quantities 的 relative effect 很难 quantify。 [\[返回\]](https://danluu.com/tests-v-reason/#fnref:1)

---

## 原文

This is an off-the-cuff comment for Hacker School's Paper of the Week Read Along series for [Out of the Tar Pit](https://github.com/papers-we-love/papers-we-love/raw/master/design/out-of-the-tar-pit.pdf).

I find the idea itself, which is presented in sections 7-10, at the end of the paper, pretty interesting. However, I have some objections to the motivation for the idea, which makes up the first 60% of the paper.

Rather than do one of those blow-by-blow rebuttals that's so common on blogs, I'll limit my comments to one widely circulated idea that I believe is not only mistaken but actively harmful.

There's a claim that “informal reasoning” is more important than “testing”[1](https://danluu.com/tests-v-reason/#fn:1), based mostly on the strength of this quote from Dijkstra:

> testing is hopelessly inadequate....(it) can be used very effectively to show the presence of bugs but never to show their absence.

They go on to make a number of related claims, like “The key problem is that a test (of any kind) on a system or component that is in one particular state tells you nothing at all about the behavior of that system or component when it happens to be in another state.”, with the conclusion that stateless simplicity is the only possible fix. Needless to say, they assume that simplicity is actually possible.

I actually agree with the bit about testing -- there's no way to avoid bugs if you create a system that's too complex to formally verify.

However, there are plenty of real systems with too much irreducible complexity to make simple. Drawing from my own experience, no human can possibly hope to understand a modern high-performance CPU well enough to informally reason about its correctness. That's not only true now, it's been true for decades. It becomes true the moment someone introduces any sort of speculative execution or caching. These things are inherently stateful and complicated. They're so complicated that the only way to model performance (in order to run experiments to design high performance chips) is to simulate precisely what will happen, since the exact results are too complex for humans to reason about and too messy to be mathematically tractable. It's possible to make a simple CPU, but not one that's fast and simple. This doesn't only apply to CPUs -- performance complexity [leaks all the way up the stack](http://duartes.org/gustavo/blog/post/performance-is-a-science/).

And it's not only high performance hardware and software that's complex. Some domains are just really complicated. The tax code is [73k pages long](http://finance.townhall.com/columnists/politicalcalculations/2014/04/13/2014-how-many-pages-in-the-us-tax-code-n1823832). It's just not possible to reason effectively about something that complicated, and there are plenty of things that are that complicated.

And then there's the fact that we're human. We make mistakes. Euclid's elements contains a bug in the very first theorem. Andrew Gelman likes to use [this example](http://andrewgelman.com/2014/12/25/common-sense-statistics/) of an "obviously" bogus published probability result (but not obvious to the authors or the peer reviewers). One of the famous Intel CPU bugs allegedly comes from not testing something because they "knew" it was correct. No matter how smart or knowledgeable, humans are incapable of reasoning correctly all of the time.

So what do you do? You write tests! They're necessary for anything above a certain level of complexity. The argument the authors make is that they're not sufficient because the state space is huge and a test of one state tells you literally nothing about a test of any other state.

That's true if you look at your system as some kind of unknowable black box, but it turns out to be untrue in practice. There are plenty of [unit testing tools](http://researcher.watson.ibm.com/researcher/view_group.php?id=2987) that will do state space reduction based on how similar inputs affect similar states, do symbolic execution, etc. This turns out to work pretty well.

And even without resorting to formal methods, you can see this with plain old normal tests. John Regehr has noted that when [Csmith](http://embed.cs.utah.edu/csmith/) finds a bug, test case reduction often finds a slew of other bugs. Turns out, tests often tell you something about nearby states.

This is not just a theoretical argument. I did CPU design/verification/test for 7.5 years at a company that relied primarily on testing. In that time I can recall two bugs that were found by customers (as opposed to our testing). One was a manufacturing bug that has no software analogue. The software equivalent would be that the software works for years and then after lots of usage at high temperature 1% of customers suddenly can't use their software anymore. Bad, but not a failure of anything analogous to software testing.

The other bug was a legitimate logical bug (in the cache memory hierarchy, of course). It's pretty embarrassing that we shipped samples of a chip with a real bug to customers, but I think that most companies would be pretty happy with one logical bug in seven and a half years.

Testing may not be sufficient to find all bugs, but it can be sufficient to achieve better reliability than pretty much any software company cares to.

Thanks (or perhaps anti-thanks) to David Albert for goading me into writing up this response and to Govert Versluis for catching a typo.

* * *

1.  These kinds of claims are always a bit odd to talk about. Like nature v. nurture, we clearly get bad results if we set either quantity to zero, and they interact in a way that makes it difficult to quantify the relative effect of non-zero quantities. [\[return\]](https://danluu.com/tests-v-reason/#fnref:1)