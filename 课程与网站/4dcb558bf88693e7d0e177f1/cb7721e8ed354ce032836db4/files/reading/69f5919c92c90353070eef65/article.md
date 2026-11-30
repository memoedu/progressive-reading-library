# Snyk 是做什么的？

Snyk 帮助 developers 确保他们正在 writing 的 code 是 secure 的。

## 简而言之（TL;DR）

Snyk 帮助 developers 确保他们正在 writing 的 code 是 secure 的，而且没有 vulnerabilities。

-   所谓 **code vulnerability**，就是 code 存在某种 weakness，而 hacker 有可能 exploit 它
-   Snyk 帮助 developers **find 并 fix 这些** code vulnerabilities
-   你可以将 Snyk 用于你的 **app** code、你的 **containers**、你的 **infrastructure** code，以及你的 _[open source](https://technically.dev/universe/open-source)_ **libraries**
-   Snyk 的**使用方式**多得出奇，从 [API](https://technically.dev/universe/api) 到 CLI，再到 CI

虽然 Snyk 是一家 private company，但它的规模很大——它最近一次的 valued 达到了[超过 $7B](https://snyk.io/news/snyk-closes-196-5-million-series-g-funding-at-7-4-billion-valuation/)。不过，在解释 Snyk 究竟做什么之前，我们需要先理解 vulnerability 到底是什么，以及为什么人们可能想要避免它。

## 究竟什么是 vulnerability？

“vulnerability”这个词，感觉就像那些我听过 100 遍之后才真正明白其含义的 software engineering terms 之一。我知道它与 security 有关，也知道它不是什么好事。但 vulnerability 究竟_是_什么？

在 software 的语境中，**vulnerability** 只是意味着某个东西没有得到充分的 protected，无法抵御 hackers。它是一个 glitch、error、weakness，随你怎么称呼，总之意味着某个 app 或 system 可能会 get hacked。就像一座没有城墙的城市容易遭受攻击一样（或者像 Minas Tirith 那样，即使有城墙也一样），如果没有适当的 protections，software 就会对 hackers 处于 vulnerable 状态。但这些 hackers 是谁，他们又想做什么？

hacker 可以是任何想搞你和你的 app 的人，但他们最有可能是 \[1\] 并非所有 hackers 都是罪犯——有一家很酷的公司，叫作 \[HackerOne\](https://www.hackerone.com/)，它为企业运营 bounty programs，实质上就是让企业雇用 hackers，找出其 apps 中的 weaknesses。这些人合法开展工作，帮助企业变得更加 secure。但他们是例外——一般而言，也就大众文化中的形象而言，hacker 是一个面目不明的罪犯，试图 exploit 你和你的企业。  
某种罪犯，试图：

-   从你这里 **Steal data**，以便出售、用于勒索，或出于政治原因将其公开
-   **Take down your app**，让人们无法使用它
-   通过 diverting payments 或 copying bank account info 来**窃取你的钱**
-   ……以及其他这类事情

回到 vulnerabilities。hackers 实际上有许多不同的方式可以 get into 你的 systems，并 steal 或破坏你的 application，多到数不清，也远远超出了本文的范围。要理解 Snyk，我们想重点关注 **code vulnerabilities**——也就是那些由于 written 方式而能被 hackers exploit 的实际 code。我们来看几个例子。

### 1) hacker 找到一种在你的 server 上 run code 的方法

你的 application 被 [deployed](https://technically.dev/universe/deploy) 在某处的一台 [server](https://technically.dev/universe/server)（或多台 servers）上。你的 server 只会 runs 你想让它运行的 code，也就是你 wrote 的 code。但如果 hacker 能够在那台 server 上 run _他们自己的_ code，他们就能 get access to 那些他们不应该 have access to 的东西。如果你的 code 没有 written securely，hackers 就有办法做到这一点：[SQL injection](https://owasp.org/www-community/attacks/SQL_Injection)、[Cross-site scripting](https://www.synopsys.com/glossary/what-is-cross-site-scripting.html#:~:text=Definition,the%20user%20to%20click%20it.) 和 [Eval injection](https://owasp.org/www-community/attacks/Direct_Dynamic_Code_Evaluation_Eval%20Injection) 就是几个例子。

#### 🔍 深入了解

如果你好奇的话……想象一下，你的 site 上有一个 form，当 user 对它进行 submits 时，它就会向 database 发出一个 SQL query。再想象一下，这个 query 需要 authentication，query 本身包含 username 和 password。如果 hacker 能把他们自己的 code inject 到那个 query 中，他们就可以把它 change 成完全不需要 password 的东西，然后便能在你的 database 中为所欲为。

### 2) hacker steals 你的 credentials

你以前可能听说过 hackers stealing usernames 和 passwords，而同样的事情也可能发生在 developers 身上。如果用于 APIs、servers 或任何类型的 developer accounts 的任何 credentials 被意外地 hard-coded 到 application 中，hackers 就能 find 它们并加以使用。

### 3) hacker sees 了他们不该看到的 data

你的 application 中有许多 pages 是 private 的——例如，Gmail 中你自己的 settings page 应该只有你才能 see。但如果你没有把 code write 好，hackers 就可能通过篡改 URL、向你的 server sending fake requests，以及其他类似手段，来 see user data。

还有无数其他情况可以介绍，但这些是你需要知道的主要情况。因此，面对所有这些信息，以及 hackers 利用你 code 中的 weaknesses 的看似无穷无尽的方式，Snyk 来救场了。

## Snyk 是做什么的？基本 product

Snyk 帮助 developers find 他们 code 中的 vulnerabilities、fix 它们，并长期跟踪情况的变化趋势。你可以把它看成一个小小的 code assistant，当你 written 的 code 不够 secure、可能导致 getting hacked 时，它就会告诉你。

你可以通过数量多得不寻常的各种 acronyms 来使用 Snyk——通过 CLI、API、[UI](https://technically.dev/universe/ui)、CI 和 IDE。我们来看看 IDE 中的使用体验。developer 在 Visual Studio Code 这样的 IDE 中 writes code，并将 Snyk 作为 extension 来 installs——它就是左侧那个小小的杜宾犬 icon。你对某个 project 进行 run an analysis 后，它就会向你显示所有 vulnerabilities、它们有多严重，以及它们在哪里。

![code screenshot](<media/565d58f1462cf462e41a4def8ca988ab526cc40c-1999x1249.png>)

对于每个 vulnerability，你都能看到它出了什么问题，以及最重要的，关于 fixing 它的建议。Snyk 从其他已经 fixed 同一个 vulnerability 的 projects（那些 [open source](https://technically.dev/universe/open-source) 的 projects）中 pulls 这些建议。最近，你甚至可以让 Snyk 使用 AI 来 auto-fix 问题（哦——哇——）。

基本上就是这么简单（这是件好事）。

## Snyk product 的其余部分

上面的例子是 application code——也就是[你的 frontend，或你的 backend](https://technically.dev/posts/the-details-frontends-and-backends)——但 Snyk 也有适用于其他 code _types_ 的 adjacent products。你可以用 Snyk 来 scan 你的 [Docker containers](https://technically.dev/posts/whats-docker-and-what-are-containers)，确保它们没有 vulnerabilities。你可以用 Snyk 来 scan 你的 [infrastructure](https://technically.dev/universe/infrastructure) configuration files，确保它们没有 vulnerabilities。你可以用 Snyk 来 scan 你在 application 中使用的 software libraries，确保它们——你猜对了——没有 vulnerabilities。他们在网站上将这些作为 separate products 来介绍，但它们的要旨都是一样的。

最后我想提的是 Snyk UI。每当 Snyk finds 一个 vulnerability，他们都会永久保留它的 record。因此，你可以回顾你的 codebase 随着时间推移曾有多少 vulnerabilities、fix 它们花了多长时间，以及其中还有多少仍是 outstanding。这对于想找些 number 来 report 等等的 senior executives 来说，_非常_有用。

![snyk dashboard](<media/4299fe9b80c88c3ac1e42bb58294ec80c3132e52-2048x1820.png>)

为这篇文章做研究时，让我印象深刻的一点是，使用 Snyk product 的_方式_竟然如此之多。上面的例子展示了你在 IDE 中 _write_ code 时，Snyk 如何在一旁协助你。但你也可以这样使用 Snyk：

…**在 command line 中**，[通过他们的 CLI](https://docs.snyk.io/snyk-cli)。你可以 write 一个像 `snyk code test` 这样的 command，它就会为你的整个 project 执行 run a test。

…通过[**他们的 REST API**](https://snyk.docs.apiary.io/#introduction/rest-api)。你可以 [send a request](https://technically.dev/posts/apis-for-the-rest-of-us)，发送到 Snyk 的一个 [endpoint](https://technically.dev/universe/endpoint)，以 check software packages 中是否有 vulnerabilities。

…在**你的 [CI process](https://technically.dev/posts/whats-cicd)** 中，通过[他们的 CI/CD integration](https://www.google.com/search?q=snyk+ci&oq=snyk+ci&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIMCAgQABgUGIcCGIAEMgoICRAAGIYDGIoF0gEIMTI3MmowajSoAgCwAgA&sourceid=chrome&ie=UTF-8)。你可以设置 Snyk，让它每次在你想要在 Github 中 merge 新的 code 时 run automatically，并直接在你的 [pull request](https://technically.dev/posts/whats-version-control-and-github) 中 show results。

我想，这大概就是“怎么顺手怎么来”吧。