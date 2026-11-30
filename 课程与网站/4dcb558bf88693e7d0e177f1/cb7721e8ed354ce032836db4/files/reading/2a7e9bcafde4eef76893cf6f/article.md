# Sentry 是做什么的？

Sentry 是一个 error-tracking 和 performance-monitoring platform，帮助 developers diagnose 和 fix 其 code 中的 issues。

## 简而言之

Sentry 是一个 **error-tracking 和 performance-monitoring platform**，帮助 developers **diagnose 和 fix** 其 code 中的 issues。

-   Errors（可以理解为任何 causing application misbehave 的 event）是 commercial software development 中的 **inevitable facets**（这可是[真的](https://37signals.com/podcast/software-has-bugs/) 😣）
-   Sentry 提供了一个 [**SDK**](https://technically.substack.com/p/ask-technically-4)，developers 可以将它 plug into 自己的 codebase，以 **capture errors**，还提供了一个 graphical interface，以便对它们 **contextualize 和 take action**
-   Sentry 最为人熟知的是 error tracking，但它也提供 **application performance monitoring**，以便更好地了解团队的 app 的 performing 情况

对许多 development teams 而言，Sentry 是备受推崇的常备工具，而且[他们自己也知道这一点](https://sentry.io/about/)。

## Software Errors：入门 101

Bugs、errors、crashes、exceptions、defects，等等。这都什么鬼？

software bugs 的世界十分广阔，虽然这些恼人的 terms 之间并没有公认的 delineation，但我们可以先作如下假定，供后文参考：

**Software Error：program 的 execution 期间，任何 disrupts code 的 normal flow 的 event 或 condition。**

software application 的 development 和 execution（即实际的 running）期间，可能出现许多 classes 的 issues，每一类都有自己的特点和 handling methods。例如：

-   Syntax Errors：Writing code 和写文章类似——properly structured language 有其 [rules](https://www.wikiwand.com/en/Syntax_\(programming_languages\))。当 application contains mistakes 或 typos，比如 missing semicolons 或 variable names 的 misspellings 时，就会 occur Syntax errors。但与文章不同，这些小 errors 实际上可能 break 整个东西。
-   Language-specific errors：Programming languages 和 frameworks 是基于各不相同的 [APIs](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs/Introduction) 和 [objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects) built 的，这意味着，有些 errors 是某个特定 [language](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors) 的细微差别所特有的。
-   /[HTTP](https://technically.dev/universe/http) Errors：[HTTP](https://technically.dev/posts/whats-http) 是 internet resources 彼此通信所用的 protocol（也是你此刻 accessing 这篇文章所用的方式）。所有 HTTP request issues 都有与之 associated 的 [error codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)，而 mistakes 很常见。
-   Performance Issues：Long-standing resource requests、slow times to page load、network bottlenecks，以及其他可怕的反派，都可能使你的 app load slow，甚至更糟，根本无法 load。

这些 errors 出现时会发生什么？嗯，这得看情况。

例如，Syntax errors 很可能在 code 被 user “看到”（也就是 run）之前就被 caught；也就是说，在最初的 [compilation](https://www.computerhope.com/jargon/c/compilat.htm)（将 code translating 为 computer-readable format）期间。当 code 无法 compile 时，server 会在 application 到达 end user 之前 throw an error。换句话说，已经有许多 safeguards，确保这些 errors 不会 bring down 整个 application。

某些 language-specific errors 可能在 run-time（由 user run 时）occur。这些 errors 可能包含能够 compiles correctly、却 behaves unexpectedly 的 code。举个例子？想象一个用 Javascript built 的 [web-app](https://technically.dev/posts/whats-a-web-app)，它要求 user 输入姓名，却没有考虑到 user 错误地 entering number 而不是 letters 的情况。如果 developer 写了一些 code，使用 Javascript [String](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String) methods 来 capitalize first letter，那么在其他 input types（如 number）下，application 就会 crash。

HTTP error 可能 result in 几种 outcomes——如果 application 尝试 connect to 一个 [API](https://technically.dev/universe/api)，却无法 find source（并 receives 一个 [404](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/404) error——resource not found），那么，如果没有对此 scenario 的 explicit handling，app 就_可能_ crash。

那么，怎样才能整体上 minimize app crashes 和 bugs 呢？

### Error Handling：错误处理

Developers 知道 errors 可能 occur，而大多数 languages 都提供了一些 simple constructs 来 address potential issues。最常见的是 [try-catch](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) block，它允许 application **try** 去 execute 一些 code，如果行不通，就在另一个 code block 中 **catch** 它，以某种特定方式 handle it gracefully。

![javascript try catch](<media/82005613620e3dc7f9172952d52244a9495deb9f-1840x894.png>)

在这个例子中，code prompts user 提供 full name。随后，它会 _tries_ 去 run 一些 logic，首先 checking 其 data type（以确保它不是 number 或其他东西）。如果没有 identified 任何 errors，它就 displays full name，并使用 String [`toUpperCase`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toUpperCase) method 对其进行 capitalizing。如果存在 _errors_，它就 throws an error，让它在 catch block 中被 cau\_ght\_，使 developer 能按自己的意愿 handle issue。

公司依靠向 users 提供 reliable services。随着这些 applications 不断发展，code sprawl 逐渐成为常态，quality 开始下滑——要在所有 potential edge cases 中 enforce error handling 和 robust tests，变得越来越困难。随着 downtime 的 [cost](https://www.atlassian.com/incident-management/kpis/cost-of-downtime#:~:text=For%20Fortune%201%2C000%20companies%2C%20downtime,a%20research%20report%20from%20IHS.) 不断增长，而 identifying issues 的 root causes 所花费的时间始终[居高不下](https://sentry.io/resources/state-of-dev-happiness/)，这为更全面的 solution 创造了空间。

Sentry 就此登场。

## Sentry Product Overview（产品概览）

Sentry 是一个用于 monitoring 和 tracking software applications 中的 errors 的 platform。默认情况下，它会 handles 和 reports 任何 **uncaught errors**（即未被 encapsulated 在 try/catch block 中的那些），同时也允许 collecting 已 handled 的 errors。Capturing 这些 errors 只是第一步：Sentry 还承担了 classifying、grouping 和 visualizing errors 的大部分繁重工作，使它们**清晰易懂且便于采取行动**。

在深入细节之前，我们先逐一了解一些核心 Sentry concepts。

### Sentry SDK（软件开发工具包）

为了让 Sentry 能够 report errors，它需要 access application runtime（也就是 code 实际 running 的 environment）。他们为较流行的 web languages 提供了一套 [SDK](https://technically.substack.com/p/ask-technically-4)s，developers 可以直接将它们 wrap 在自己的 code 周围。每个 Sentry project 还附带一个 [Data Source Name](https://docs.sentry.io/product/sentry-basics/dsn-explainer/#:~:text=Sentry%20automatically%20assigns%20you%20a,monitoring%20events%20in%20your%20app.)（DSN，基本上就是用于将 codebase 与 project 进行 associate 的 ID）。

下面是一个 [React](https://technically.dev/universe/react) configuration 示例：

![sentry init code](<media/32debd77d4753cb7c3b4c91043e3f806f51a6264-1840x1242.png>)

本质上，这只是一些 boilerplate code，用于让 project up and running，并使你能够将 Sentry 指向任何你想开始 tracking 的 web pages。

### Issues（问题）

**issues** page 会 displays 有关你的 application 中的 errors 和 performance problems 的 information。developers 的大部分时间很可能都会花在这里，通过 triaging events 和 inspecting error details 来进行 diagnosis。

_Issues Page 示例_

![error tracking dashboard](<media/991ed22d296b59be07146ac77ca7d41dbc6a537e-1280x677.png>)

虽然 applications 能够 emit 大量 events，但 Sentry 会依据 \_\_fingerprints，\_\_也就是 \_\_define 一个 event 的 characteristics 的 set，来 groups 它们。\_\_这使得依据 browser、device 和受影响的 users 等 properties 对 events 进行 filtering 变得容易。

在 inspect 一个 issue 示例之前，先简要介绍 Sentry issues 的 top-level classifications：

[**Error Issues**](https://docs.sentry.io/product/issues/issue-details/error-issues/)（错误问题）：

Error issues 指你的 application code encounters uncaught exceptions 或 unhandled rejections 的 events。这包括 Javascript exceptions、network errors 和 application crashes 等 issues。

[**Performance Issues**](https://docs.sentry.io/product/issues/issue-details/performance-issues/)（性能问题）

Performance issues 涉及 application 的 performance 和 responsiveness 方面的 problems。Sentry 允许团队 set up performance monitoring，以便针对常见的 transactions（比如一次常见的对 API 的 call）track [latency](https://www.ibm.com/blog/network-latency/) 和 [throughput](https://www.google.com/search?q=+what+is+throughput+software&sca_esv=556582188&rlz=1C5CHFA_enUS1038US1038&sxsrf=AB5stBix5gYmxVg6bNn_4Ezo3_8UCjVTBw%3A1691958530501&ei=Aj3ZZNCdHsqU0PEP3_SjyAQ&ved=0ahUKEwjQpr3ZvNqAAxVKCjQIHV_6CEkQ4dUDCBA&uact=5&oq=+what+is+throughput+software&gs_lp=Egxnd3Mtd2l6LXNlcnAiHCB3aGF0IGlzIHRocm91Z2hwdXQgc29mdHdhcmUyBhAAGBYYHjIGEAAYFhgeMgYQABgWGB4yCBAAGBYYHhgPMggQABgWGB4YDzIGEAAYFhgeMggQABiKBRiGAzIIEAAYigUYhgMyCBAAGIoFGIYDMggQABiKBRiGA0i5E1BiWKcScAN4AZABAJgB4QGgAdgLqgEGMTEuMS4yuAEDyAEA-AEBwgIKEAAYRxjWBBiwA8ICChAAGIoFGLADGEPCAgoQABgNGIAEGLEDwgIHEAAYDRiABMICBxAAGIoFGEPCAggQABiABBixA8ICBRAAGIAE4gMEGAAgQYgGAZAGCg&sclient=gws-wiz-serp) 等 metrics。当某个特定 transaction 的 performance slows 时，Sentry 可以帮助深入了解其 source 和 impact。

以下摘自 docs：

_Sentry 通过 scanning 传入的 transaction events 来 detects performance issues。首先，我们会 check transaction 的各种 properties（span durations、span arrangement、span types 等），以 detect 可能存在的 problems。_

![performance issue types](<media/4633898713fe0950a1ddf304efcc85cc45ddec3d-1280x1456.png>)

## Issue Details：主菜登场

让 issues 更易于理解和处理是 Sentry 的看家本领。Developers 很可能会将大部分时间花在这个区域，通过 triaging events 来了解需要关注的方面。

_Issue Details Page 示例_

![integrity error screenshot](<media/a763711961d55ec40ef3854944e1f73a5cd9cfa5-1540x990.png>)

Sentry 会 collects 有关 errors 和 exceptions 的详细 information，使 issue details page 显得有些令人眼花缭乱！我们来逐一看看其中的各个部分：

#### 🔍 深入了解

在 software errors 的世界里，**stack trace** 这个术语会频繁出现。stack trace 就像你丢了东西，有人问：“那么，你最后一次看到它是在哪里？”——本质上，你正在回溯你的 code 做过的所有不同事情，试图找出哪里出了问题。这条轨迹包括已被 executed 的 functions 的 names、它们的 order，以及 functions 被 defined 的位置所对应的 file names 和 line numbers。Stack traces 是 developers 不可或缺的 tools，因为它们有助于 pinpoint 导致 error 的确切 location 和 sequence of operations，使 debugging 和 diagnosing issues 高效得多。[这里](https://stackoverflow.com/questions/3988788/what-is-a-stack-trace-and-how-can-i-use-it-to-debug-my-application-errors)有一个很好的示例，展示了 stack trace 的 layers。

-   [**Suspect Commits**](https://docs.sentry.io/product/issues/suspect-commits/)：\_\_Stack traces 包含对 code 中 defined 的 functions 的 references，而 Sentry 会展示最近一次 commit（或向 codebase 进行的 change submission）。这将包括 stack trace 中观察到的 files、stack trace 中包含的 files，以及这些 commits 的 authors。

![suspect commit](<media/37cbb31673dbe1d4aa2718da09788dbe3735a1e0-2048x391.png>)

-   **Tags**：带有 event 的 metadata 的 Key/Value pairs，例如 browser 和 device type、environment，以及 user id。Developers 也可以 customize 自己的 tags。

![organization tags](<media/b6807ab41caa00740b5bb1f198736657aa21d7fc-1192x236.png>)

-   **Screenshot（仅限某些 SDKs）：** 对于某些具有 [frontend](https://technically.dev/universe/frontend) 的 applications，可以 attached exception 发生时的 screenshots
-   **Exception (Stack Trace)：** event 发生 errored 的那一 Line of code。

![code snippet](<media/53d0b3af4aba3c69a22f3413cb4d69b2f98d8e35-2048x449.png>)

-   **Breadcrumbs**：在导致 exception 的过程中 occured 的 events 的 Trail。

![error log](<media/8e6df8862e01488498963cc9bf996ecb70ec6422-868x515.png>)

-   **Trace Details：** 有关该 issue 的更多 details，例如 user information + app/device context

![android device details](<media/dbe583430f26aea0b868ee6e3d25cb21e29787d9-2048x759.png>)

## 更多 Features

Issues 和 Projects 仅占 Sentry dashboard 众多 sidebar tabs 中的两个。Sentry 所做的远不止 aggregate 和 expose issues。他们一直在扩展这个 platform，以全面 diagnose 一个 application，包括 performance monitoring，

### /[performance](https://sentry.io/for/performance/)（性能）

performance tab 会 runs 上文所述的 performance monitoring：在这里，它会 creates 一个 waterfall，以 break down 其中的每个 steps

![transaction summary](<media/c9cf83fe9e6c9fc6590bcb0737628e64fc25f96e-2048x1065.png>)

### /[profiling](https://sentry.io/for/profiling/)（性能剖析）

Profiling 通过提供 program 的 execution（running）的具体 details，让 performance 更进一步。它让 developers 能够对 app 内的特定 actions 进行‘zoom in’，并更好地理解各个 transactions——这可能包括某个 page load、API call，或到指定 page 的 navigation。它可以 drill down 到这些 transactions 期间实际 executed 的 code，从而更仔细地 inspection 潜在的 problem。

### /[replays](https://sentry.io/for/session-replay/)（回放）

Session replays 会 show user sessions 的 video-like reproduction，以 inspect 在 error occurred 之前、期间和之后发生了什么。虽然它并非真正的 video recording，但它会根据 [DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction) 上发生的 events 来 mimics 相应的 behavior（基本上，DOM 就是 web page 的 structured map）

### /[crons](https://sentry.io/for/cron-monitoring/)（定时任务）

在 Sentry 中，对任何 scheduled、recurring job 的 uptime 和 performance 进行 Monitoring。

### /[alerts](https://docs.sentry.io/product/alerts/)（告警）

Alerts 提供了对 code 中的 problems 及其对 users 的 impact 的 visibility。Sentry 允许使用 custom alerting rules，当 conditions 得到满足时，这些 rules 就会被 triggered。

![send notification new](<media/420e8a29438c1ee8c17d2a0dca151ea6fbd542ed-1860x1176.png>)

熟悉一个产品的最好方式，就是亲自试用。幸运的是，Sentry 提供了一个完整的 [Sandbox](https://try.sentry-demo.com/organizations/sincere-python/issues/48029/?project=35295&query=is%3Aunresolved&referrer=issue-stream&stream_index=0) project，其中有丰富的 sample issues、projects，以及其他 features 的实际使用展示。

## 这究竟有多重要？

嗯，按 value 来看，略高于 $[3 Billion](https://news.crunchbase.com/enterprise/sentry-unicorn-funding-bond-accel/)。

为什么？Software errors 的代价很高。Users 已经习惯于期待 speed 和 reliability，因此，即使是最轻微的 delays 或最微不足道的 errors，也可能给企业带来持久的 downstream effects（对于 Facebook 这样的公司，lost revenues 的规模可达 $[90](https://www.ccn.com/facebooks-blackout-90-million-lost-revenue/) million）。在一个‘[一切都由 software driven](https://www.bnnbloomberg.ca/developer-software-maker-sentry-triples-valuation-to-3-billion-1.1760959)’的世界里，对 application related developer tooling 的需求不会消失。