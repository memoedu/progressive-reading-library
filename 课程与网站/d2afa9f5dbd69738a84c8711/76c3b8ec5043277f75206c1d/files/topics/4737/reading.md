# How the web works: clients, servers, and browsers

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Web technologies

###### How the web works: clients, servers, and browsers

      - 这个 internet 是一个由相互连接的计算机组成的 global network，是一个由 cables 和 routers 构成的物理系统，它把 data 发送到世界各地。但这个 infrastructure 是如何把一个具体的、可交互的 webpage 送到你的屏幕上的？当你把一个 web address 输入到你的 browser 中并按下 `Enter` 时，实际发生了什么？

      - 本主题将拆解整个中间过程。我们会看 clients 和 servers 的角色、它们用来通信的 rules，以及你的 browser 把 raw code 变成你看到的最终 website 所采取的步骤。这是开发者构建我们每天使用的 applications 的那一层，理解它就能解释一次简单的 click 如何导致一个复杂的、可交互的 site 出现在你的屏幕上。

      - Client 和 Server

        - 从本质上讲，浏览 web 是两种不同类型的计算机之间的对话，各自承担特定的 job。它们被称为 client 和 server。

          - **The Client** 是你用来访问 web 的东西。这几乎总是你的 web browser，无论是运行在你的 phone 还是 laptop 上的 Chrome、Safari 还是 Firefox。它的主要 job 是请求 information。

          - **The Server** 是 website "lives" 所在的计算机。它是一台被设置用来存储一个 website 的所有 files 的机器，例如 code、images 和 text。它的主要 job 是等待并响应来自 clients 的 requests。

        - 这种关系中的一条关键 rule 是：client 总是 initiates 对话。server 不会发送 data，直到 client 先 asks for 它。这种交换遵循一个简单而强大的模式：client 发送一个 **Request**，server 发回一个 **Response**。

        - ![](../../media/0ed00ec09017e00af75f947c347e2d40c4da2c6a6f2f528ae3347ead20892c46.png)

        - 餐馆的类比在这里很适用。你的 browser（client）向 server（kitchen）发送一个 Request（你的 order）。然后 server 准备好 webpage 并把它作为 Response（你的 food）发回。

        - 归根结底，两者都只是计算机，但它们针对这些不同的 tasks 进行了优化。client 被设计为擅长显示 graphics、播放 videos 以及响应你的 clicks。另一方面，server 被设计为擅长存储海量 data、同时处理成千上万的 requests，并保持在线 24/7。

      - URL

        - 当你的 browser 需要从 web 上获取某些东西时，它使用一个 URL（Uniform Resource Locator）。它不只是一个 website name；它是一个完整的、具体的 address，告诉 browser 找到单个 resource 所需知道的一切，无论它是一个 webpage、一个 image 还是一个 video file。

        - 让我们拆解一个完整的 URL：[https://www.jetbrains.com/idea/](https://www.jetbrains.com/idea/)

        - ![](../../media/c996c298102f28d14bb19044ff387d6895fc2d344643d805ae7ec88f14ab740c.png)

          - **Protocol**（https://）：protocol 是 browser 和 server 将用来通信的约定俗成的 rules 或 "language" 集合。https 代表 **H**ypertext **T**ransfer **P**rotocol **S**ecure。其中的 'S' 很重要；它意味着你的 browser 和 server 之间交换的 data 将被 encrypted。可以把它想象成寄一封密封的、机密的 letter，而不是一张任何人都能读的 postcard。（关于 HTTP 的更多内容见下文）。

          - **Domain Name**（[www.jetbrains.com](https://www.jetbrains.com)）：这是 website 的 server 的、对人类友好的 name。它标识出你想连接到 internet 上的哪台具体 server。DNS system 把这个 name 转换成 server 实际的 IP address，即用于在 internet 上定位和标识那台具体 server 的唯一数值 address。

        - **Path**（/idea/）：如果 domain name 是一栋大楼（server）的 address，那么 path 就像里面具体的房间号或 folder。它告诉 server 你在 [jetbrains.com](https://jetbrains.com) website 内寻找的是哪个具体的 page、subpage 或 file。

      - HTTP

        - 一旦 URL 告诉 browser 去哪里，HTTP 就告诉它到了那里该说什么。从本质上讲，HTTP 是一个简单的、基于 text 的 protocol，它为 clients 和 servers 之间交换的 request 和 response messages 定义了一种标准化的 format。这确保了世界上任何地方的任何 browser 都能与任何 server 通信。HTTP 多年来不断演进，像 HTTP/1.1、HTTP/2 和 HTTP/3 这样的 versions 各自引入了对 speed 和 efficiency 的改进。

        - 让我们继续用我们的餐馆类比。HTTP 为不同的 scenarios 提供了脚本：

          - 一位顾客（client）可能会说："Can I get the menu?"

          - 之后，他们可能会说："Here is my order for a burger."（提交 information）

          - kitchen（server）可能会 respond，“Here is your burger，”或者“Sorry，we're out of burgers。”

        - 这段 conversation 总是分为两部分：the request 和 the response。

          - **The HTTP Request**

        - client（你的 browser）会 sends 一个 HTTP Request，它只是一段具有特定结构的 plain text。每个 request 的第一行都很关键，因为它包含 Method。method 是一个 verb，用来告诉 server 这个 request 的 intent——即 client 想要做什么。这是必要的，这样 server 才知道如何处理传入的 message。例如，browser 只是在 asking for information，还是试图 submit new information？

        - 最常见的两个 methods 是：

        - Method	Purpose	Example of Use
          **GET**	用于从 server retrieve data。	点击一个 link、输入一个 URL、加载一张 image。
          **POST**	用于 submit 要由 server process 的 data。	提交一个 login form 或一个 search query。

        - 当你在 browser 中输入一个 URL 并按下 `Enter` 时，browser 默认会 sends 一个 `GET` request。这个 request 还包含 headers（例如 browser version 之类的额外说明），并且对于 `POST` requests，还包含一个 body，其中含有提交的 data。

        - 你可以在实际操作中看到这一点。在大多数 browsers 中，右键点击一个 webpage，选择“Inspect”，然后打开“Network”标签页。当你 reload 这个 page 时，你会看到 browser 为 fetch 该 page 的 HTML、images 和其他 files 而 sends 的所有单个 `GET` requests。

        - ![](../../media/5fec459a81fc15221c73a37f6d4f71576de1745490c36222a81d5c5cba88be82.png)

          - **The HTTP Response**

        - 在 server processes 完这个 request 之后，它会 sends back 一个 HTTP Response。在你的 browser 查看 webpage content 之前，它需要知道这个 request 是否 successful。server 通过一个 Status Code 来传达这一点。这些是必要的，这样 browser 才知道接下来该做什么：display 这个 page、尝试一个不同的 address，或者显示一个 error。

        - status code 的第一位数字表示这个 response 的 category：

          - 2xx（例如 200 OK）：Success！这个 request 是 successful 的。

          - 3xx（例如 301 Moved Permanently）：Redirection。这个 resource has moved。

          - 4xx（例如 404 Not Found）：Client Error。这个 request is bad，或者这个 resource doesn't exist。

          - 5xx（例如 500 Internal Server Error）：Server Error。在 server's end 上 something went wrong。

        - 和 request 一样，response 也有 headers，并且如果 successful，还有一个 body（或 payload）。这个 body contains 你请求的那个 resource。对于 webpage 来说，它就是 HTML code。对于 image request 来说，它就是 image data 本身。

        - 这个 '2' 和 '3' 在 HTTP/2 和 HTTP/3 指的是这个 protocol 的主要新版本，它们旨在让 web 更快。最大的变化是一个叫做 multiplexing 的 feature。在较旧的版本（HTTP/1.1）中，如果一个 page 需要 10 个 images，你的 browser 不得不一个接一个地发出 10 个 separate requests。有了 multiplexing，你的 browser 可以通过 single connection 同时请求全部 10 个 images。这极大地减少了 waiting time，也是现代、media-rich websites 感觉如此之快的一个关键原因。

      - Browser 如何 Renders 一个 Webpage

        - server's HTTP response 不会仅仅作为 webpage 出现在你的屏幕上。一个 successful response 的 body 通常只是一个用 **HTML**（**H**yper**t**ext **M**arkup **L**anguage）写成的 text document。在其核心，HTML 是用来 define 一个 webpage 的 content 和 structure 的语言。它告诉 browser 要 display 哪些 elements——比如 headings、paragraphs、images 和 links——但它并不 specify 它们应该看起来怎样。把它想成是提供 raw ingredients 和这个 page 的 skeleton。

        - 你的 browser 的工作是充当 interpreter，把这个 raw HTML 变成 visual 和 interactive 的体验。这发生在一系列称为 rendering process 的快速步骤中。

          - **DOM**

          - ![](../../media/ce592dd0a6b585d1149cba3b0209a059b1bcf86f5fd219eb261327b6758d7236.png)

        - browser 做的第一件事是从上到下 read，或者说 parse，这个 HTML document。当它 read 每个 HTML tag 时，它构建一个 internal、tree-like 的 map，包含这个 page 上所有 elements。这个 map 叫做 DOM（Document Object Model）。你可以把它想象成这个 page's structure 的一个 organized blueprint 或一个 live model。browser 理解一个 `<h1>` heading 和一个 `<p>` paragraph 是 `<body>` element 的 "children"，而后者是主 `<html>` element 的一个 "child"。这个 DOM 不只是 static blueprint；它是一个 dynamic model，JavaScript 之后可以与之交互，从而 change 这个 page's content，而无需 reload。

          - **Adding Style and Interactivity（CSS 和 JavaScript）**

        - 在构建 DOM 的同时，browser 会发现链接到其他必要 files 的 tags。它立即向 server 发出新的 GET requests 来 fetch 它们。

          - **CSS** （**C**ascading **S**tyle **S**heets）：当 browser 找到一个指向 .css file 的 `<link>` tag 时，它知道需要 fetch 这个 page 的 styles。CSS 是 describe 这些 HTML elements 的 presentation 的语言。它控制一切让一个 page 看起来好的东西，包括 colors、fonts、spacing、layout 和 animations。browser parse 这个 CSS 并构建一个 **CSS Object Model（CSSOM）**，另一个 tree-like structure，把 styles map 到对应的 DOM elements。

          - **JavaScript（JS）**：当 browser 遇到一个指向 .js file 的 `<script>` tag 时，它 fetch 这个 JavaScript code。JavaScript 是 behavior 和 interactivity 的语言。正是它让一个 webpage dynamic，使它能够 respond to 用户操作，比如 button clicks、validate forms，或者 fetch 新 data 并 update 这个 page，而无需 full reload。

        - 一旦 browser 有了 DOM（structure）和 CSSOM（styles），它就把它们 combine 起来创建 **Render Tree。**这个 tree 只 contains 那些实际会在 page 上 visible 的 elements，并 includes 每个 element 的所有 style information。然后 browser 执行两个最后的步骤：

          - Layout：它 calculates Render Tree 中每一个 element 的精确 size 和 position，弄清楚所有东西应该放在屏幕上的哪里。

          - Painting：最后，它取用 layout information，并把实际的 pixels "paints" 到你的屏幕上，让这个 styled、interactive 的 webpage 活起来。

      - Client-Side vs. Server-Side

        - 这个 rendering process 凸显了对 developer 来说最重要的概念之一：在 client 上运行的 code 与在 server 上运行的 code 之间的根本分离。

          - Client-Side Code 是 browser 在你的设备上下载并执行的 code。这包括 HTML、CSS 和 JavaScript。它的主要目的是 build 你看到的 User Interface（UI），并 handle 你对它的直接交互。当你 click 一个 button 并出现一个 menu，或者你在填写 form 时立即得到 "Invalid email" 消息，那就是 client-side JavaScript 在起作用。

          - Server-Side Code 只在 server computer 上运行，永远不会被发送到你的 browser。它用 Node.js、Python、Java 或 PHP 这样的语言编写。对于任何需要 security、访问 central database 或 heavy computation 的任务，这段代码都是必不可少的。

        - 那么，为什么这种分离如此重要？让我们用一个实际的例子：登录一个网站。

          - 当你访问 login page 时，你的 browser（即 client）会发送一个 `GET` request。server 用 login form 的 HTML/CSS/JS 来响应，然后你的 browser 会渲染它。

          - 你输入 username 和 password，然后点击 "Log In"。这会触发你的 browser 向 server 发送一个包含你 credentials 的 `POST` request。

          - 现在，server-side code 接管了。它接收你的 login data。在 browser 中检查你的 password 会是一个巨大的 security risk，因为正确的 password 必须被发送到 client，在那里任何人都能看到它。相反，server-side code 连接到它私有的 database，安全地比较你的 credentials，并判断 login 是否 valid。

          - 如果 login 成功，server-side code 会生成一个全新的 HTML page（比如你的个人 dashboard），并把它作为 response 发送回你的 browser。如果不成功，它可能会再次发送 login page，但这次 HTML 中会包含一条 "Invalid password" 消息。

        - 这种分工对于构建现代 web applications 至关重要。server 负责安全的重活，并充当数据的 single source of truth，而 client 则负责呈现这些数据，并为用户创造快速、交互式的体验。

      - 结论

        - 当你输入一个 URL 并按下 `Enter` 时，你的 browser 作为 client，使用 HTTP protocol 发起一次对话。它向目标 server 发送一个结构化的 HTTP Request，通常请求 `GET` 一个 resource。server 处理这个 request 并发送回一个 HTTP Response，其中包含一个指示结果的 status code，如果成功，还包含页面的 HTML code 作为其 body。然后你的 browser 承担最后的角色：它解析该 HTML 以构建一个 DOM，获取必要的 CSS 用于 styling、JavaScript 用于 interactivity，最后将完成的页面绘制到你的屏幕上。

        - 这整个过程，从 request 到 render，是 web development 的基本原理。理解 client-server model 有助于你决定代码应该放在哪里，放在 server 上以实现 security 和 data management，还是放在 client 上以实现响应式的 user interface。了解 HTTP 如何工作对于构建高效的 applications 以及在 request 失败或 response 缓慢时进行 debugging 至关重要。而理解 browser 如何 render 一个页面，是优化 performance 并创造用户所期望的流畅、快速体验的关键。
