# What is an HTTP server?

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Web technologies

###### What is an HTTP server?

      - 一个 web server 或一个 HTTP server 是计算机上的一个程序，它可以 process client requests 并把一个 answer 发回给 client。当一个 server starts 时，它总是 waits for requests，并通过发回 requested information 来 answer 每个 request。每当你访问一个网站时，你使用 World Wide Web 通过 HTTP protocol 向一个 server 发送一个 request。然后这个 server 发回一个 response（HTTP-response）。这就是整个 Internet 所基于的基本 request/response model。大多数 web applications 和 websites 都按这个 model 工作。一个 HTTP server 的主要功能是 storing、processing 和 delivering webpages 给 clients。

      - 什么是 HTTP server？

        - HTTP server 是 client-server model 的一部分。大多数 web applications 和 websites 都使用这个 model。一个 HTTP server 的主要任务是发送包含 HTML、CSS 和 JavaScript 的 text documents。一个 server 可以 serve 多个 clients。而 clients 通常是能读取 HTTP responses 和 web application files 的 browsers（Firefox、Safari、Google Chrome）。

        - ![](../../media/4319ef5f8bc2839e72f235ec761d04b17b113dccde4b7d9ce036694932d744e8.png) Client-server architecture。

        - 当你在一个 browser 的 address line 中输入一个 domain name 时，你向那个在该 domain name 上 listens for connections 的 server 发送一个 request。然后这个 HTTP server processes 这个 HTTP request 并发回一个 response。通常，这个 response 包含 headings 和 request 的 body（HTML document）。所以当你收到这个 response 时，你可以看到你想要进入的那个 site。

        - 一个 server stores **static**、**dynamic,** 或 **hybrid** web pages。Static pages 是 prebuilt 的。当一个 client requests 一个 page 时，这个 server returns 一个完全完整的 pre-built document。Dynamic pages 有一个 prebuilt 部分，server 可以把它发送给 client。然后，client side 上的 JavaScript 通过向另一个 server（比如一个 REST API server）requesting additional information 来 generates 这个 webpage 的其他部分。Hybrid pages（例如 server-side rendered pages）是在 client requests 一个 page 时 built 的。这意味着这个 server 没有 ready-to-use web pages。它需要 process 这个 request 并 collect 所有 required data（例如来自 API server 的 JSON）来基于 client 的 request build 一个 page。

      - Proxy

        - HTTP servers 不仅可以 respond to requests，还可以 redirect requests 到其他 servers。这样的 servers 被称为 proxy servers。如果你在一个 domain name 后面有多个 web servers，并且想要 redirect requests 到正确的 server，那么一个 proxy server 会是有益的。例如，你的 site 在主 web server 上。你在另一个 server 上还有你的 site 的一个 admin panel。你可以使用那个 admin panel 来 fill in 内容，并 edit 你 site 上的某些东西。Proxy servers 可以取决于 domain name 来控制哪个 server 将 receive client requests。

        - ![](../../media/c23ee120c40fa1da031e2a6b7ec2357ded71ca207a4c807531cf957c756a01e7.png) 一个 client 可以通过两个不同的 domain names 向一个 server 发送 requests。但它将从 proxy 后面的 server 收到一个 response。

      - Load balancing

        - 作为 proxy，HTTP servers 可以作为 load balancers 工作。一个 HTTP server 可以把 client 的 request 发送到 separate servers，以减少 end server 上的 load。所以如果一个 service 有许多 clients，最好放置一个 load-balancing server 来 decrease 那些 process client requests 的 servers 上的 load。HTTP servers 提供一个 administrator 来 configure balance settings，以实现 flexible balancing。

      - Encoding

        - 当你的 request 被发送到一个 server 时，它通常经过许多 nodes，然后才到达这个 server。而这些 nodes 上的任何人都可以查看你发送的 data。他们也可以读取 server 的 responses。所以，HTTP servers 可以通过使用 certificates 来 secure connections。如果你看 browser address line 中 domain name 的左边，你可以看到一个 "lock" symbol。当你点击它时，你可以看到这个 connection 是否 secure。一个 secure connection 意味着你向 server 发送和接收的所有 data 都是 encoded 的，没有其他人可以读取你的 data。

        - Secure HTTP connection 被称为 **HTTPS**（S 代表 Secure）。HTTPS protocol 并不是与 HTTP protocol 完全不同的一个 protocol。区别在于 HTTPS 通过 TLS 和 SSL transport mechanisms 工作。TLS – Transport Layer Security，基于 SSL（Secure Socket Layer）。TLS 给出 instructions 和 rules，以在 Internet 上创建真正 secure 和 safe 的 data transferring。

        - 你发送和接收的所有 data 都由 SSL certificates encoded。Certificates 由特殊组织和 certification authorities 签发。它们用自己的 digital signature 对 certificates 进行 sign。Browser 可以看到 certificate sign 并 verify 这个 certificate 是 valid 的。

        - 这是 Internet 上最常见的安全 schemes 之一。当你向一个 server 发送某些东西时，browser 首先 verifies 这个 certificate，然后你用 "public key" encode 你的 data。而 server 有一个 "private key"，它是 decode 你发送的 data 所需要的。当一个 server 发送一个 answer 时，它也用那个 "public key" encodes data。然后你的 browser 可以通过使用 "private key" 来 decode 它们。

        - 为了更加 secure，一个 HTTP server 可以 demand 你的 authentication。对于 authentication，你的 request headings 必须有一个 authenticate parameter，它包含 "login" 和 "password"。

      - Compressing

        - 没有人喜欢慢的 page download speeds。HTTP servers 可以 compress 被发送的 data。就像你可以把一个装有 documents 的 folder compress 成一个 "archive"，然后通过 email 用一个 file 把它发送给某人。这个 server compresses 所有发往 client 的 responses，然后 client（browser）decompresses 这些 data。Compressed data size 低于 decompressed，所以你需要 download 更少的 bytes 来 open 这个 web page。

      - Cookies

        - Web servers 也可以读取你的浏览器数据，比如 cookies。Cookies 是网站通过用户的 web browser 存储在用户计算机上的小型数据文件。它们让网站能够从一次访问到下一次访问记住关于用户的信息，比如用户的 preferences 或 login status。Cookies 有助于在使用某些 web applications 时改善 user experience。例如，它帮助 sellers/shops 根据你的 search history 知道可以向你推荐哪些 products。

        - Cookies 可能是不安全的，因为它们把信息存储在用户的计算机上，而这些信息可能被网站或获得用户计算机或网络访问权限的 attackers 访问。如果 cookie 包含敏感信息，比如用户的 login credentials，这些信息可能被窃取并用于 impersonate 该用户。除此之外，cookies 还可以被用来在 Internet 上 track user activity。这可能在许多用户中引起 privacy concerns。有些网站可能使用 cookies 存储关于 user preferences 的信息，并将这些信息用于 targeted advertising。这也可以被视为一种 invasion of privacy。重要的是要小心 cookies 中存储了什么信息，并定期 clear 它们，以同时维护 privacy 和 security。

      - Cache

        - Servers 可以 cache 最频繁的 requests。如果你当前的 request 与上一个相同，server 只是返回给你一份已保存的 answer 副本。此外，server 可以设置一个特殊的 heading property，把一些数据存储在你浏览器的 local cache 中。因此，如果你的 cache 中有针对你的 request 的 response，浏览器就不必向 server 发送任何 request。

      - Conclusion

        - HTTP servers 有大量工具来与 clients 和其他 servers 通信。HTTP server 是一个复杂的系统，用于与 clients 建立安全且优化的 connections。它还可以帮助存储和分发 static content 以及 dynamic web pages。HTTP server 是 Internet 及其中的 communication rules 的基础。在开发哪怕最简单的 applications 或 web pages 时了解 HTTP servers 如何工作将大有帮助。任何 developer 都应该具备为其目标创建基本 HTTP servers 的技能。
