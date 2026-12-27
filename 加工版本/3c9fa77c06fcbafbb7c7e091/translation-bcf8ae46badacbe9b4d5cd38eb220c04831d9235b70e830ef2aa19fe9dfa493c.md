当你在一个 open source project 中发现 bug 或看到缺失的 feature 时，你做的第一件事是什么？查看 project page，然后 submit 一个 patch！

![给我们 Send 一个 pull request！（116 个 open pull requests）](https://danluu.com/images/discourage-oss/send-us-116-pull-requests.webp)

哦。也许他们的话太鼓舞人心，以至于他们每周都会收到数百个 pull requests，而 backlog 并没有那么糟。

![多个人询问为什么这个 bug fix 一直被忽视。没有回应。](https://danluu.com/images/discourage-oss/why-is-this-ignored.webp)

也许不是。我这个大傻瓜，即使看到了这些，还是 submitted 了一个 pull request。综合考虑，我应该庆幸自己至少还能[submit pull requests](http://www.jwz.org/blog/2013/02/wow-remember-when-people-tracked-bugs-welcome-to-the-next-level/)。如果我真的幸运，也许他们终于会在[某一天看一看它](http://www.jwz.org/doc/cadt.html)。

我并不是想针对这一个 project。我能理解这种情况是怎么发生的。你是一个能够 merge pull requests 的 dev，但你并不负责 triaging bugs 和 pull requests；你有一份日常工作，有自己 own 的 projects，也有 coding 之外的生活。也许你偶尔会看看 repo，把好的 pull requests merge in，并对那些还需要更多工作的 pull requests 发表评论，但你不会查看全部 116 个 open pull requests；谁有那么多时间？

这种行为对任何个人来说都极其合理，却造成了 systemic failure，给新的 open source contributors 增添了负担。我经常被问到如何开始参与 open source。我很容易忘记，起步可能很难，因为我最初 contributed 的那些 projects，对 issues 和 pull requests 的 response time 是以小时计的[1](https://danluu.com/discourage-oss/#fn:1)。但很多人的经历并没有那么好。他们向几个 projects contribute 了几个 patches，却被忽视，之后便不知道该何去何从。即使没有[极其恶劣的个人行为](http://lostechies.com/derickbailey/2012/12/14/dear-open-source-project-leader-quit-being-a-jerk/)，也可能造成 hostile environment。

这让我没有向某些 projects contributing。在上一份工作中，我致力于让一个知名的 open source project 达到 production quality，在几个月里 fixing 了数百个 bugs。有空的时候，我研究过如何将这些 changes pushing 回 open source community。但当我查看这个 project 的 mailing list 时，我看到的却是一片荒地：许多好的 patches 完全无人理会，submitter 会 ping 这个 list 几次，然后放弃。为了 submit 一组很可能被忽视的 patches，花上一周时间将我们的 IP 从这个 project 中 disentangle 出来，值得吗？不值得。

如果你对一个有这种问题的 project 拥有 commit access，请为收到的 pull requests [own the process](http://en.wikipedia.org/wiki/Diffusion_of_responsibility)（或者不要在你的 repo description 中征求 pull requests）。你不必永远这样做；只需坚持到你建立起一套 system 为止[2](https://danluu.com/discourage-oss/#fn:2)。这样不仅会让你的 project 获得更多 contributors，还会帮助消除成为 open source contributor 的一道障碍。

![joewiz 回复了一条一个月前的 comment。几个月后请求 review。没有回复。](https://danluu.com/images/discourage-oss/plz-review.webp)

想了解这篇文章所介绍的 repo 的后续情况，请[看看这条针对 breaking change 的回应](https://danluu.com/everything-is-broken/#github)。

* * *

1.  感谢 [OpenBlas](https://github.com/xianyi/OpenBLAS)、[Rust](https://github.com/mozilla/rust)、[jslinux-deobfuscated](https://github.com/levskaya/jslinux-deobfuscated) 和 [np](https://github.com/softprops/np)，它们对新的 contributors 极其友好。 [\[返回\]](https://danluu.com/discourage-oss/#fnref:1)
2.  我并不是想暗示这件事轻而易举。如果你的 project 没有一种接纳他人的文化，这可能很难，但也有[广受欢迎、high traffic 的 projects 做到了这一点](http://paulmillr.com/posts/github-pull-request-stats/)。如果其他办法都失败了，你总还可以试试 [pull request hack](http://felixge.de/2013/03/11/the-pull-request-hack.html)。 [\[返回\]](https://danluu.com/discourage-oss/#fnref:2)