# 什么是 web app？

你通过 browser access 的 apps 究竟如何 work。

## 简而言之（TL;DR）

web application 是一系列组合在一起、通过你的 browser accessed 的 interactive web pages。

-   一个 **web page 是一组 files**，你从 server download 它们
-   有些 websites 是 static，但 **dynamic sites 会在不同情况下 change 它们的 content**
-   像 Google Drive 这样的 Web apps 是一系列 dynamic web pages，通常需要经过 login 才能进入

你在 internet 上使用的任何 software 很可能都是 web app，而且你使用的几乎每一个 application 都 follows 同一个总体 pattern。所以，请读下去！

_（我在学会如何 code 多年之后，才明白 web app 究竟是什么。）_

## 首先：什么是 website？

理解 web applications 的关键是理解 websites，因为 apps 不过是大型的、self contained 的 sites。而且，与普遍的看法不同，website 并不是什么真正的魔法。

#### 🔮 先备知识（Dependencies）

为了充分读懂这篇文章，你需要理解 [cloud 的 basics](https://technically.substack.com/p/whats-cloud)（web servers 是什么），以及 [frontend / backend 的 distinction 和什么在 powering 我们的 apps](https://technically.substack.com/p/whats-an-api)。

当你在 loading 一个 site 时，你实际上是在从一个 web [server](https://technically.dev/universe/server)——它位于 [cloud](https://technically.dev/universe/cloud) 中——\_downloading files \_。仅此而已！你的 browser 中的 URL 告诉 web server 该 send 哪些 files 给你，然后你的 browser 将它们 displays 给你。这些 files 有 3 种基本 types，它们 create 了你在 screen 上看到的内容：

1.  [HTML](https://technically.dev/universe/html)：page 上的 elements 的 **text 和 structure**（一个 header、一个 paragraph、一个 table）
2.  [CSS](https://technically.dev/universe/css)：HTML-defined elements 的 **styling**
3.  JS（[Javascript](https://technically.dev/universe/javascript)）：HTML-defined elements 的 \_\_interactivity \_\_

如果你正在 Gmail application 中阅读这篇文章，那么你现在就在与这 3 种 types 的 files interacting。有一个 HTML file 在 defining 你所见内容的 structure：email 的 text、左侧的 tabs，以及顶部的 search bar。CSS adds fonts、borders、coloring 和 sizes。而 Javascript 会在你 hover 时 changes tab color，adds 小小的 tooltips，并 animates transitions。实际中，websites 可以有数百个这样的 HTML 和 Javascript files，以及几个 CSS files。

尽管这篇文章的语气很权威，但对于这里的任何说法，你都不必只听我的一面之词。在你的 computer 上 Load 一个 website（这在你的 phone 上行不通），然后 save 它（File → Save Page As）。前往你的 downloads folder（或者你 saved 它的地方），并 open 那个 file，你应该会看到与输入 URL 后所看到的非常接近的内容。即使你 disconnect 了 internet 也是如此！

当你在一个 site 中 navigate，并 click 进入另一个 page 时，你正在 loading 一个 _不同的_ file（这就是 URL changes 的原因！）。一个现代 website 不过是这些不同 files 的 collection，它们通过 links 相互 connected（这些 links embedded 在 buttons、arrows 等各种地方），每当你 request 它们时，它们就会被 sent 到你的 computer。事情变得复杂的地方在于，这些 files 究竟是_如何_被 built 的。

## 动态网页内容（Dynamic web content）

许多 websites 对每个 loads 它们的人来说都几乎一样：例如，New York Times 的 front page 看上去就相当一致。但当你 load Twitter 时，你的 feed 与其他人在自己的 account 上可能看到的完全不同。而且，新的 tweets 似乎总会不断出现，而你并没有 reloading 那个 page。这一切是怎么发生的？

Websites 可以 _dynamically_ load 和 display content。Twitter 并不会向每个人 send 相同的 files：它们会根据你是以谁的身份 logged in、你 follow 谁、你 muted 了哪些 words 等情况，customize send 给你的内容。幕后发生的事情如下：

-   你通过在 browser 中输入 twitter.com，告诉 Twitter web server 向你 send 你的 homepage 所需的 files
-   Twitter checks 你是谁——你以自己的身份、使用一个 username logged in
-   Twitter 前往它们的 [database](https://technically.dev/universe/database)，并根据你的 information generates 一个 tweets 的 feed
-   Twitter 将那些 content puts 到 HTML file 中，然后将它 sends 到你的 computer

_（如果要细究，很多时候它们会先向你 send files，然后再 add dynamic content，不过这留待以后再说）_

在大多数 web pages 上，一些 content 是 _static_，另一些则是 _dynamic_。想想你的 Twitter homepage：

![twitter interface dark](<media/299a683cd2a2ed1e58e796b0db9964173d4a3137-2500x1280.png>)

这里的许多东西不太会 change。左侧 tabs 的 order 和 text、logo、search bar——这些对每个人来说都一样。但是 feed 中显示的内容、左侧“profile”旁边我的小图片，以及右侧的 trending tweets——这些都是 dynamic。如果让我猜的话，在 dynamic content 被放入_之前_，Twitter page 看起来会是这样：

![twitter user interface](<media/19b46815227625632ca000c91e1ef32673dddf3a-2500x1280.png>)

一旦你 log in，Twitter 就会将你的 profile photo（它们将其 stored 在自己的 database 中）adds 到那两个灰色的小圆圈中，并根据它们认为你会想看的内容，用相应的 tweets 和 trending topics populates 你的 feed。

## Google Drive 的 web app

一个 [web app](https://technically.dev/universe/web-app) 实际上就是这样：它是一系列 dynamic web pages。你使用的每一个 software 都 follows 这个 paradigm。让我们看看一个很棒的 example（容我自夸一下）——Google Drive——并逐步看看，当你以提高生产力为名被迫使用它时，会发生什么。

1.  _登录（Login）_

如果你有一阵子没有 logged in，或者你的 preference 是在每次 page load 时都 require credentials，Google Drive 就会 prompt 你提供 login information。当你 set up 你的 account 时，你选择了一个 username 和 password；Google 将那些 information stored 在一个 database 中。当你 click“login”时，Google 会取得你提供的 username 和 password，并将其与它们的 database 中已有的内容进行 checks：如果它 matches，它们就让你进入。

2.  _主页（Home page）_

每个人的 Google Drive homepage 看起来都不同，因为与 Twitter 一样，几乎整个 page 都是 dynamic。既然你已经 logged in，而且 Google 知道你是谁，它们就会进入自己的 database，find 你过去 created 的所有 content（Google Docs、Sheets 和 Slides）。然后，它们会 format 那些 content，并将其放入在你的 browser 中显示的 HTML。

![google drive screenshot](<media/70adacb05ee51800f34ec2af057822d586f174ba-2500x1278.png>)

如果没有从 [backend](https://technically.dev/universe/backend) served 的 dynamic content，这个 page 看起来大概会是这样：

![google drive empty](<media/b3e1b0194ac383aba1f10a676272337fd78f0566-2500x1278.png>)

3.  _创建和编辑电子表格（Creating and editing a spreadsheet）_

Google Sheets 中的一个 spreadsheet 不过是一堆 data，而 Google 一直在 _storing 和 retrieving_ 所有这些 data。当你 create 一个新的 Sheet 时，Google 会将其 records 在自己的 database 中。当你 edit 一个 cell、create 一个 formula，或者 create 一个新的 sheet 时，Google 也会 records 这些操作。所有 information 都存放在 Google 的 servers 中，并被 sent 到你的 computer 上 displayed；这就是为什么你也可以从任何其他 computer access 它（cloud！）。

#### ⛓ Related Concepts（相关概念）

关于 web apps 如何被 built 和 served 的细节，还有许多值得探索的内容，比如 client side rendering (React, Angular, Vue)、HTTP、caching、CDNs，以及许多其他内容。我们会分别用专门的文章介绍它们。总有一天。

## 对话中的“Web app”

_“我更喜欢 Excel 的 Desktop version。那个 cloud web app 有点 janky。”_

Excel 有一个在 cloud 中 works 的 web app，但在我的 laptop 上 runs 的 version 更容易 use，也更 reliable。

_“那次 outage 使我们的 web app 被 brought down，所以我们收到了 paged 通知。”_

我们的 cloud provider 发生了 service outage，因此我们的 servers 无法 working：它们无法向 users send 他们需要的 files，所以我们的 app 就 went down 了。

_“几个月前，我们开始为我们的 web app 使用 React”_

我们一直在使用 React [framework](https://technically.dev/universe/framework)（哦！啊！）来 build 我们的 web apps，并向我们的 users [render](https://technically.dev/universe/render) dynamic content。

## 延伸阅读

-   People write web app backends in all different languages, but [Javascript is really having a moment](https://insights.stackoverflow.com/survey/2019#most-popular-technologies)
-   Rendering dynamic content to your users can happen on the server side or on the [client](https://technically.dev/universe/client) side, and [the latter has been getting a lot of love](https://www.freecodecamp.org/news/yes-react-is-taking-over-front-end-development-the-question-is-why-40837af8ab76/) through React and Vue
-   It’s much easier to get a website up and running than it used to be, and static site builders like [Jekyll](https://jekyllrb.com/) and [Hugo](https://gohugo.io/) are hitting the mainstream