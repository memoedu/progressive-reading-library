# Splunk 是做什么的？

Splunk 是一种用于 storing 和 searching logs 的 tool，尤其 focused on security。

Splunk 是一种用于 analyzing log data 的 tool。它能帮助把这样的东西：

![Splunk raw log data display](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/167b93f90cee06a29c42fc3b/media/0273f79018979542dfd874bb334755431a74fc6c-600x362.png>)

变成这样的东西：

![Splunk dashboard showing analyzed log data](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/167b93f90cee06a29c42fc3b/media/d09d27618da3f4e00ecd2c51a7322042cd7a8d82-800x450.png>)

[`$SPLK`](https://finance.yahoo.com/quote/SPLK/) 于 2012 年 went public，2023 年的 revenue 达到 $3.65B \[1\] 摘自 Splunk 最近的 10-K filing：fiscal year 2023 的 Total revenues 为 $3,653,708 thousand，fiscal year 2022 为 $2,673,664 thousand，fiscal year 2021 为 $2,229,385 thousand。因此，无论怎么看，它都不算一家小 company；相应地，它的 product suite 已经 expanded，如今覆盖范围相当广。将这一切串联起来的主题是对 machine data 进行 **analysis 和 visualization**，换句话说，就是把那堆看起来糟糕的 text 变成人能够理解、并用来作出决策的东西。

Splunk 所做之事的核心是 **log** 这个 concept——一堆关于你的 system 或 application 中所发生 events 的 unstructured data，比如 server failing、向 API 发出 request、某人的 access 被 revoked；确实可以是任何事情。那么，让我们深入看看 log 究竟是什么、它们如何被 generated，以及为什么它们很重要。

## 简要探索 log

![tree log](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/167b93f90cee06a29c42fc3b/media/3d8ba63ff41148e0ed718709b6bbc223c6950b42-640x640.png>)

> _“在理想的世界里，我的十根手指都会长在左手上，这样右手就只需要握成拳头来揍人。”——德怀特·施鲁特_

在一个_真正_理想的世界里，我们想要 analyze 的所有 data 都会神奇地待在精心整理的 tables 中，有漂亮的 column names，也没有 missing data。遗憾的是，现实并没有那么美好；data 的质量和 clean 程度取决于 generates 它的东西，而我们的 systems 可能相当 dirty。Data 其实（通常）只是对发生过的事情的 record，而如今 generating 和 storing 这些内容最常见的方式就是 **log**。log 只是一条 line，说明发生了什么、在哪里、什么时候发生，并 includes 其他任何必要的 information。

什么都有相应的 logs——server logs、access 和 authorization logs、event logs、availability logs、resource logs……还可以继续列下去。我们来看几个 examples。

## 不同 types 的 logs

下面这条 log 会在有人 **makes 一个 [HTTP request](https://technically.dev/posts/whats-http)**、请求对象是 web [server](https://technically.dev/universe/server) 时被 generated：

```
[Apr 9, 2022 11:21:23 AM ] – 10.5.1.218 : GET /publications/technically HTTPS/1.1 200
```

我们依次得到了 date 和 time、我们的 [IP address](https://technically.dev/universe/ip-address)、所使用的 HTTP method（GET）、URL、HTTP version，以及 response code。200 表示一切顺利。

下面这条 log 会在有人尝试 **access a server**、却输入了错误的 password 时被 generated：

```
[Apr 9, 2022 11:21:24 AM ] adc1 sshd[41458] : Failed password for root from 192.168.1.3
```

而下面这条 log 会在 [Docker](https://technically.dev/posts/whats-docker-and-what-are-containers) 无法正常 connect 到 socket 时被 generated：

```
[Apr 9, 2022 11:21:25 AM ] com.docker.osxfs Unexpected exception: Socket.Closed
```

你应该明白了——与 computer system 的每一次 micro interaction，通常都会以这样的 format 被 logged。这些 logs 究竟如何被 structured，其细微差别因 systems 而异，但基本原理相同。即便是 databases——我们拥有漂亮的 structured data 的最后堡垒——其中的一切实际上也都是[靠一本巨大的 logs 记录簿维系在一起的](https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying)。

### Log storage（日志存储）

当一条 log 被 generated 后，它会立即被 stored 到某个地方，以便团队稍后查看。这比你想象的简单得多：大多数 web servers 真的只是把 logs store 在 server 上一个叫作 `/logs` 或类似名称的 folder 中。就连 [Kubernetes](https://technically.dev/posts/whats-kubernetes)——把 orchestration frameworks 搞得过度复杂的老祖宗——也会 by default 将 logs stores 在一个很大的 `/var/logs` folder 中。如果这些东西正在 running locally，你甚至可以在 Finder window 中 navigate 到这些 logs，并在 text editor 中 open 它们。

不过，那个 folder 很少是这些 logs 的最终去处。你可以把 log storage 分为两类：

-   **Temporary log storage**——logs 只会被 stored 很短一段时间。通常用于那些只在某段工作期间有用的 logs（例如 installing software）。
-   **Persistent log storage**——logs 会被 [extracted](https://technically.dev/posts/the-details-etl) 到某种 long term storage 中，比如 database，以便稍后进行 analysis。

到了要 **analyze** 这些 logs 的时候，有趣的部分才开始。command line 是一种 powerful interface，但确实不是人人都适合：你要如何 search 数千条（数百万条？）logs，才能找到那条包含所需 information 的 log？你要如何查看随时间变化的 trends？这就轮到 Splunk 登场了。

## Splunk 帮助理解 logs

这是一个老掉牙的故事，Technically Inc. 以前也讲过很多次（例如 [New Relic](https://technically.dev/posts/what-does-newrelic-do)、[Datadog](https://technically.dev/posts/what-does-datadog-do)、[JFrog](https://technically.dev/posts/what-does-jfrog-do)）：Splunk 最初只有一种特定的 log analysis product，但后来以提供“platform”为名，expanded 到相邻的 product 领域，也就是用许多 products 帮助把 customers locked in。

他们还_围绕_这个 product 建立了一个令人印象深刻的 ecosystem，其 [Splunkbase marketplace](https://splunkbase.splunk.com/) 上有 ~2,800 个 apps \[2\] 摘自 Splunk 最近的 10-K filing：Splunkbase 上目前有超过 2,800 个 apps 和 add-ons，其中大多数由 third parties built 和 maintained。以及 add-ons 可供使用（负责起名的部门当时大概在休假）。其中大多数由 third parties built——例如，“Python for Scientific Computing”这个 add-on 让你能够针对 Splunk data write Python。围绕 [infrastructure](https://technically.dev/universe/infrastructure) products 的大型 ecosystems 往往会让 platform 更有价值，也让 customers 更不愿离开；Snowflake 通过 [Snowflake Marketplace](https://www.snowflake.com/en/product/features/marketplace/) 采取了完全相同的 strategy。

### Splunk 的 core product——ingest 和 analyze logs

从根本上说，Splunk 就是帮助理解海量的 logs。由于它如今是一家大型 company，而且只是大致以 developer 为中心，我在它的 documentation 中点击了_好几次_，才找到下面这段直白的英文说明：

> _“Splunk Enterprise 是一种 software product，让你能够 search、analyze 和 visualize 从你的 IT infrastructure 或 business 的 components 中 gathered 的 data。Splunk Enterprise 会 takes in 来自 websites、applications、sensors、devices 等的 data。”_

我们的旅程就从这里开始。记住：如果你想绕过那些抱着_我们希望 CIOs 正在读这个！_心态写出的 homepage 文案，**直接去看 documentation**。当 company 需要与 developers 对话时，他们就会去掉 marketing，说点实在的。

在[他们的 docs](https://docs.splunk.com/Documentation/Splunk/8.2.6/Overview/AboutSplunkEnterprise) 中，Splunk 将 core logs [analytics](https://technically.dev/universe/analytics) product 分为 7 个部分，但我们 Technically Inc. 认为，分成 2 个更简单的 categories 就够了：

-   **Logs infrastructure**——将 data getting 到 Splunk 中，并有效地 organizing 它。
-   **Analysis 和 visualization**——在 logs 中 searching、building visualizations 和 dashboards、scheduling 定期的 reports，以及 configuring alerts。

虽然第一类看起来可能不太有趣或重要，但想想看，Splunk 的 target user 是一家大型（enterprise）company 中的 developers 团队。而在那样的 scale 下，他们正以极快的速度从_大量_不同的 sources ingesting logs。要弄清如何把这些 data 放到一个 central location、对它进行 index、[choose a schema](https://technically.dev/posts/whats-a-relational-database) 等，并不简单。

Tesco 是美国以外的一家大型 food retailer，也是 [Splunk 的 customers 之一](https://www.splunk.com/en_us/customers/success-stories/splunk-at-tesco.html)——他们用它来 ingest 来自所有 devices（point of sale、warehouse、trucking 等）的 logs，并 build dashboards 和 alerting。

而且不止他们如此——超过 90% 的 Fortune 100 companies 已经 adopted 了 Splunk 的 products \[3\] 摘自 Splunk 最近的 10-K filing：截至 January 31, 2023，我们在超过 130 个国家拥有 customers，我们的 offerings 已被超过 90 家 Fortune 100 companies deployed。。

![security posture dashboard](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/167b93f90cee06a29c42fc3b/media/1ef05c2cf5bc553c7e488a9f0242558c5b46b40a-1903x895.png>)

不过别忘了，底层是 unstructured log data，而不是整齐 organized 的 [database](https://technically.dev/universe/database) tables。这也是这个 product 如此有用、又难以在内部 build 的部分原因。这个以 security 为重点的 use case 是 Splunk 最受欢迎的 use cases 之一，通常被称为 [SIEM](https://www.fireeye.com/products/helix/what-is-siem-and-how-does-it-work.html#:~:text=SIEM%20stands%20for%20security%20information,generation%20detection%2C%20analytics%20and%20response.)，如果你还想再认识一个 acronym 的话。

要在 Splunk 中 build 它们的一组 visualization（dashboard = 一组 visualizations），通常的 entry point 是 search [UI](https://technically.dev/universe/ui)：

![splunk cloud search](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/167b93f90cee06a29c42fc3b/media/694a8309a6da2795a4b2f60f67063e69c9dcc64c-800x401.png>)

Splunk 有一种自己 developed 的 native search language，叫作 [Search Processing Language](https://docs.splunk.com/Documentation/SplunkCloud/8.2.2201/Search/Aboutthesearchlanguage)，简称 SPL。上面那段 text——`categoryid=sports`——是一条 SPL [query](https://technically.dev/universe/query)，会针对那段特定的 string of text，对 ingested logs 进行 filters。Splunk 在右侧向你显示 results，并将你的 query 所产生的 matches highlighted。注意，它们看起来与我们之前讨论过的那些简单的 example logs 非常相似。

通过 Clicking visualization tab，你就能从这些 data build graphs：比如随时间变化的 results 数量、来自特定 devices 的 logs 百分比等。由于这些 logs 中的 data 确实可能涉及任何事情——security 和 access events、web page visits、device updates 和 restarts——因此，各家公司使用这个 product 的 use cases 相当广泛。

### Splunk ecosystem——其他一些东西

Splunk 一直在逐步 building out 这个 platform，以保持 customers 的 locked in 状态。下面是几个例子：

-   [Machine Learning](https://www.splunk.com/en_us/platform/machine-learning.html)——将 ML models apply 到你的 log data 上，以 identify anomalies 和 outlier events、进行更 effectively 的 forecast，等等。
-   [Security Orchestration](https://www.splunk.com/en_us/software/splunk-security-orchestration-and-automation.html)——让 teams 能在其 logs 之上 run security workflows（disable 这个、pull 那些 data，等等）
-   [On Call Automation](https://www.splunk.com/en_us/observability/on-call.html)——让 teams 能在 servers 或 applications go down 时 run [DevOps](https://technically.dev/universe/devops) workflows 来 remediate

这里开始显现出一个有趣的 pattern。Splunk 有几个 core use cases——也就是 security 和 DevOps——并且已经在这些 use cases 之上 built 了 automation suites。换句话说，他们可能正在尝试成为这样一个地方：你不仅能在那里 _analyze_ 和 _visualize_ 你的 data，还能针对你在那些 data 中看到的情况 **take action**。下面是他们试图解释其 On-Call product 的 diagram，它确实很 complex：

![alert remediation process](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/cb7721e8ed354ce032836db4/files/reading/167b93f90cee06a29c42fc3b/media/897500d5ecbfb46bc69b5dc7cf802b7739074de2-2048x993.png>)

通常，你会 sift through logs，并在 Splunk 中收到某种 alert，得知某个 server 已经 down；然后，你会转到其他 tools（如 PagerDuty 或 Slack）中告知你的 team，在 task management system 中 create 一个 ticket，让它保持 open，直到 issue 被 fixed，并 notify stakeholders。Splunk 希望你在他们的 product 中完成 _所有这些事_——这很可能是一项 strategic move，目的是 increase 他们的 surface area，让自己不再只是一个 analysis 和 alerting tool。