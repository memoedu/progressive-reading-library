# 什么是 data science notebook？

Data Science Notebooks 帮助 data teams 用 code 来 explore data。

想象一下，你是一名 data scientist，需要 pull in 一些关于你的 user churn 的 data，并对其进行 analyze。

Data Science notebooks——或者简称为“code notebooks”——帮助你从这样一团 code：

![pandas sql code](<media/39f528c286d58f9fb2da0ba8fcd5edb4c2f56e4f-1362x1004.png>)

变成这样一组 nicely formatted、iterative、visual 的 code blocks：

![pandas churn data](<media/6a9912e43aff262800706147189555d663a3b219-2048x943.png>)

我认识的几乎每一位 data scientist 都 uses notebooks，包括我本人（人能认识自己吗？我看不懂黑格尔）。这篇文章会带你了解 code notebooks 是什么，为什么这么多 data teams 和 developers 都 use 它们，以及它们如何 work。

## code 通常如何 works，以及 notebooks 为什么不同

我们来看看如今一般的 developer 是如何 writes code 的。

## Code 是一团 organized 在 files 中的 instructions

如果你如今是一名正在开发 application 的 developer，你写的大部分 code 都放在一组组 **files** 中。当你 **run the file** 时，所有 code 都会 executed sequentially，逐 line 执行，并且理想情况下会 produces 一些 output——它可以是一个 image、一个 [HTML](https://technically.dev/universe/html) page、启动一个 [server](https://technically.dev/universe/server) 并使其位于 [cloud](https://technically.dev/universe/cloud) 中、changing 一个 [database](https://technically.dev/universe/database) 中的 entry——什么都可以。当你 run 一个 file 时，该 file 中的所有 code 都会被 run（除非你写了与此相反的 specific logic）。下面是一个 Python code 的 file，它会从 Amazon.com homepage [scrapes](https://technically.dev/universe/scrape) product listings，并 prints out 每个 listing 的 URLs：

![import requests beautiful soup](<media/b707167740954b307563d85aa0d2f43a6d027bef-2048x1091.png>)

要 run 这个 file，我会打开 laptop 上的 [terminal](https://technically.dev/universe/terminal)，navigate 到该 file 所在的 folder，然后输入：

```
python scrape.py
```

整个 file 都会 run，并 print out file names。我也可以不让它 printing，而是 programmed 它将 results save 到 database、将它们 send 到 [API](https://technically.dev/universe/api)，诸如此类。

注意，**这里没有 intermediate feedback**。所有 code 都会 runs，一次一 line，而我需要 design 我的 file，使其 produce 一个 single output，即使我可能会在它 running 时 print 一些用于交代运行情况的内容。但基本上，你要么 run 全部，要么不 run。

### Data teams 的 requirements 与 developers 的很不相同

当你在 building _applications_ 时，上述 code writing 的 format 相当好用（web servers 是以 files 来看待事物的），但 data analyst 或 scientist 所做的工作很不一样。他们写的大部分 code 都是为了 [query](https://technically.dev/universe/query) data 或对其进行 model；你可以更多地把它理解为_提出问题_：

-   **一个 [SQL](https://technically.dev/universe/sql) query**：上个月我们从南美洲获得了多少 revenue？
-   **在 Python 中 Cleaning data**：我们能从 database 中的这些 amounts 里 remove “$”吗？
-   **在 Python 中 Fitting 一个 ML model**：这个 [linear regression](https://technically.dev/universe/linear-regression) 是否 fit？residuals 看起来是什么样的？
-   **Charting（绘图）**：过去 12 个月的 user growth trend 是什么？

data team 的 code 的典型 use case，比 software engineer 的要 **iterative** 得多。你每写一 line code，都希望看到 output，以 check 它是否做到了你的预期。

还有一点：data science 和 [analytics](https://technically.dev/universe/analytics) 工作往往是 **exploratory** 的：其 goal 不是 create 某种 artifact（一个 app、一个 file），而是看看情况——提出几个问题、make 一个 chart、make 一个 transformation。Exploratory 工作本来就是 iterative 的！

#### 🔍 深入看看

我并不是说 software engineers 在 write code 时不是 iterative 的——当然是！——只是方式很不一样。Exploratory data 工作有大量实质性的 intermediate outputs，teams 需要 see 和 visualize 它们；application 和 infrastructure code 则不是这么回事。

不过，在相当长的一段时间里，data teams 和我们其他人一样，都在 files 中 wrote code。但在 2011 年，iPython Notebook 的首个 release 问世了，简直令人惊叹。

## 拆解 notebook

notebook 背后的想法是：你先 write 一个 block of code，run 它，然后看看 output 是什么。_然后_再继续下一个 block，如此反复。我们可以把 notebooks 出色的原因分成几个大类：

-   Notebooks 是 **iterative** 的：你不必把所有 code 一起写完，而是可以逐块 run，看看 output 是什么样的。
-   Notebooks 是 **visual** 的：integrated tables、charts 和 text 让你更容易 visualize 你的 code 中发生的事情。
-   Notebooks 是 **organized** 的：一个出色的 notebook 就像一份 presentation。你可以 name 每个 cell，对它们进行 reorder，并 add [markdown](https://www.markdownguide.org/getting-started/) 来构建一个 story。

让我们回到最初那个 queries 一些 churn data 的 code block。下面就是这位 data scientist 脑海里的想法：

_好，首先，我需要 import Pandas，也就是用于 data analysis 的 basic Python software library。_

![import pandas pd](<media/906801b10140a34571b0a7f2e7acc71825a96e68-2048x220.png>)

_不错，成功了，所以所有东西都已 installed properly。接下来，我需要 upload 我在 Excel 中的 churn data：_

![churn data read](<media/65918c350d8890bba57516ea9c975b1da09674f4-2048x912.png>)

_靠，看来我把 file name 拼错了。_

![read churn data](<media/8a57257a8a972a18a1777935e846eedfcdc2c8c2-2048x213.png>)

_这下好多了。现在 `churn_data` variable 里有了我的 data。这些 data 到底长什么样来着？_

![churn data table](<media/ceff46290e65bc4d5866536e1b8dac2fedefe308-2048x923.png>)

_对了。我们来 filter 这些 accounts，选出 talk time 为 at least 200 minutes，并且 international talk time 为 more than 0 minutes 的那些。_

![filtering data](<media/79bc772de365bae61fc7cec5a4241fc8fcd9cee9-2048x915.png>)

_太好了，看起来差不多就是这样。_

你_本可以_把所有这些 code 放到一个 file 中——它也能 work——但你会失去 exploratory 工作的 iterative 特性。有了 notebook，你就可以逐步推进 project，run 当前这一步，确保它 works，然后再继续下一步。

#### 🔍 深入看看

Notebooks 也并非十全十美：有几篇论述充分的 critiques 认为，它们很适合 exploration，但除此之外就没那么合适了。Joel Grus 有一个[著名演讲](https://www.youtube.com/watch?v=7jiPeIFXb6U)，谈他为什么不喜欢 notebooks：值得浏览一下。

notebooks 之所以出色，很大程度上是因为它们是 **visual** 的。我们可以像上面那样获得 nicely formatted table output 来查看 data，甚至可以 write 一些 code，在 chart 中 visualize 我们的 data：

![total talk minutes](<media/75f6ba5ca5445229555688779e08aa494433281e-2048x1103.png>)

用 terminal 几乎不可能做到这样的事情。

最后，能够在 cells 之间 add text，可以帮助你把一堆 code 变成一个 story；而 storytelling 是 data teams 最重要的工作之一。

![churn data table](<media/ceff46290e65bc4d5866536e1b8dac2fedefe308-2048x923.png>)

由于这些以及其他许多原因，notebooks 如今几乎已成为 data teams 开展 exploratory 工作的 standard。Data teams 用 notebooks 来：

-   对 data 进行 Clean up 和 categorize
-   在 charts 和 tables 中 Visualize data
-   Build ML models 的 prototypes
-   为其 stakeholders Create presentations 和 data stories
-   借助 dashboards，定期对 [metrics](https://technically.dev/universe/metric) 进行 Report
-   ……以及更多事情

那么，内部究竟发生了什么？这些东西是如何 work 的？

## 一点 notebook 的历史、internals 如何 work，以及 deployment models

我提到过，第一个 iPython Notebook 是在 2011 年 released 的。这确实如此——而且很重要——但 computational notebooks 有着[相当丰富的历史](https://ep2020.europython.eu/media/conference/slides/7UBMYed-a-brief-history-of-jupyter-notebooks.pdf)，早在那之前就开始了。这个叫作 [Mathematica](https://www.wolfram.com/mathematica/scrapbook/) 的东西于 1988 年推出（！），我们大概可以说，它就是第一个 commercially available notebook interface。它并不是 Python-based——它 used 的是 proprietary language（Wolfram）——但思路是一样的：在 code 之上提供一个 visual interface。

![mac graphing calculator](<media/d2c4519273fb6435c18c0b64d3f4904d1bc460e5-620x461.png>)

任何在大学学过 calculus 而且学得很差的人（显然，我说的就是自己），都熟悉 [Wolfram Alpha](https://www.wolframalpha.com/)，也就是这个 notebook 后来演变成的那个令人惊叹的 online calculator。

那么，这个神奇的 notebook 实际上是如何 work 的？要理解 notebook 究竟 _是_ 什么，最简单的办法就是把它看作 basic code 之上的某种 [frontend](https://technically.dev/posts/the-details-frontends-and-backends)。Code 本身只是 letters，而不是 tables 或 charts。

![jupyter notebook diagram](<media/8c7ba2fd685b113d4e7346c34f85fa39cbbb7dbb-633x357.png>)

真正的核心是所谓的 **[kernel](https://technically.dev/universe/kernel)**——它是一个 [“computational engine”](https://jupyter-notebook-beginner-guide.readthedocs.io/en/latest/what_is_jupyter.html)，负责 running 你在 notebook 中 write 的 code。当你在 notebook cell 中 write code 并 run 那个 cell 时，那段 code 就会被 sent 到 [kernel](https://technically.dev/universe/kernel)，由它 executes，再将 results sends 回 notebook；随后 notebook 会以只有 notebooks 才能做到的、赏心悦目且 organized 的方式 formats 那些 results。

kernels 很酷的一点在于，它们是 **swappable** 的。在很长一段时间里，notebooks 主要被 used 来 write Python。但后来，人们 developed 了一个 R kernel，所以现在你也可以 use 同样出色的 notebook interface 来 write R。这就是为什么如今大家使用的 notebook 叫作 **Jupyter** notebook（这是 project 的名字，算是编出来的），而不再沿用以前的 **iPython** 这个名字。因为它已经不再是 Python-specific 的了。

#### 🤔 未定义的术语（Undefined Terms）

如果你还没听说过 [R](https://www.r-project.org/about.html)，它是一种流行的 programming language，专门用于 statistics 和 data manipulation。它在 software engineering 圈子里并不出名，但曾是我 Data Science 学习中的重要组成部分。

如今，越来越多的 kernels 正在被 developed：你可以在 [Jupyter 的官方列表](https://github.com/jupyter/jupyter/wiki/Jupyter-kernels)中数出大约 100 个。虽然 notebook concept 最初主要面向 exploratory data work，但常规的 software engineering 也开始接受它，把它作为某些类型的 projects 的一种有用的 format。Java、[JavaScript](https://technically.dev/universe/javascript)、Scala、Go 等 languages 都有相应的 kernels，还有很多 _并非_ 用于 data science 的 programming languages 也是如此。真让人期待接下来会如何发展！

最后，稍微说说实际该如何 run 这些东西。Jupyter 是一个 [open source](https://technically.dev/posts/whats-open-source) project，这意味着它是 open 的，而且可以免费 use。对于有技术基础的人来说，在自己的笔记本电脑上 install 并 locally run 它很容易。但如果你希望自己的 kernel 更 powerful，或者希望与队友 collaborate，通常的做法则是在 [server in the cloud](https://technically.dev/posts/whats-cloud) 上 install notebook。而如今，像 [Hex](https://hex.tech/?utm_campaign=technically&utm_medium=newsletter&utm_source=justin) 这样的 tools 并不少见（我的 screenshots 就来自这里），它们提供 cloud hosted、managed notebooks，以及其他有用的 features。

## 延伸阅读

-   [Netflix engineering uses notebooks](https://netflixtechblog.com/notebook-innovation-591ee3221233) heavily as part of their [machine learning](https://technically.dev/universe/machine-learning) systems, perhaps more seriously than anyone else
-   Jupyter has a [plugin ecosystem](https://towardsdatascience.com/jupyter-notebook-extensions-517fa69d2231) that lets you install little extensions for things like formatting or highlighting