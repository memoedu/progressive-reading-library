# HTTP: Hypertext Transfer Protocol

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Web technologies

###### HTTP: Hypertext Transfer Protocol

      - 什么是 HTTP

        - 每当你决定在社交网络上查看朋友们的照片或给他们留言、观看带小猫的有趣视频，或者在搜索引擎中查找一个未知术语的含义时，你用来上网的设备（client）都会向 server 发送一个 request，并从它那里接收一个 response。

        - 一个 **client** 是一项服务的客户，而一个 **server** 是为用户或其他计算机提供服务的计算机。它可以位于远程，距离你数万公里之外。网络负载在 servers 和服务客户之间进行分配的这种技术被称为 **Client-Server Architecture**。

        - ![](../../media/8de66598e7f5c2938bc2b8bb9a6c319d32d033ebc6341bcd9c18f7c0fe39ed1b.png)

        - client 与 server 之间的数据交换是通过 **HTTP** 进行的。HTTP 代表 **HyperText Transfer Protocol**。一个 **protocol** 是一组规则和约定，它们定义了在不同程序之间交换数据并处理错误的统一方式。就像餐厅里的服务员一样，它接受你的 requests，把它们带到 server 进行处理，然后带着一个 response 回到你这里。 

      - 简短的 HTTP 历史 

        - HTTP 是由科学家兼 CERN 员工 *Tim Berners-Lee* 开发的，他是 World Wide Web 的 发明者。

        - 对这个 protocol 的工作持续了两年，并且在 March 1991，HTTP 被用作一种 technology，用来帮助 access 互联网上的 documents 并 facilitate hypertext navigation。这是 Protocol version 0.9。它被设计用来 optimize 网络上 client 与 server 之间的 communication(request-response)。

        - 目前，该 Protocol 最新的版本是 **HTTP/3.0**，但最常见的版本仍然是 **HTTP/2.0**，它发布于 2015。在此之前，HTTP/1.1（发布于 1999）被使用了长达十六年。这个标准凭借其创新在多年里让所有人满意：随着 HTTP/1.1 的出现，requests 从 client 到 server 的 transfer 被大大加速了。

        - 并非所有站点都已切换到 HTTP/2，但 browsers 同时支持新标准和旧标准。

      - 什么是 HTTPS

        - 尽管 HTTP 功能强大且广受欢迎，但它有一个缺点：data 以不安全的 form 传输。当涉及在 Internet 上支付购物款项或发送 passport data 时，这个缺陷可能是 critical 的：没有用户希望自己的 confidential information 泄露。

        - 为了让 Internet 空间更安全，programmers 决定开发一个基于 HTTP 的 add-on，它通过 encryption 帮助避免 data interception。这个 HTTP 扩展被称为 **HTTPS**，代表 **HyperText Transfer Protocol Secure**。

        - HTTPS 在用户的 browser 与 web server 之间提供 secure connection。通常，browser 窗口会显示一个绿色地址栏或锁形图标，表示 encrypted data transfer。你也可以检查 web browser 的地址栏，看看自己是否拥有 secure connection。它应当以 "*https://*" 开头。

        - ![](../../media/6c4d183f10b70edadee99fff2a9245d6a449732e6cf0be9a3034f9448df35005.png)

      - 结论

        - 这个 protocol 充当你的设备与 server 之间的 translator，使 data exchange 成为可能。最常见的版本是 HTTP/2.0，不过 HTTP/1.1 仍在使用中。你现在已经可以应用 HTTP 的基础知识了！在浏览 web 时，注意你使用的是 HTTP 还是 HTTPS，后者更安全。它在 transfer 期间对你的 data 进行 encrypt。如果你计划构建 apps 或 websites，你将需要更深入地钻研 HTTP。

        - 那么，让我们来做一些 practice exercises，以巩固这些 foundational knowledge！
