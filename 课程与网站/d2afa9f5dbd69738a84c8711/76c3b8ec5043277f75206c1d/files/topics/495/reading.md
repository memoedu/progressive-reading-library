# HTTP messages

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Web technologies

###### HTTP messages

      - HTTP 依赖于建立在 messaging 基础上的 "client-server" architecture。HTTP messages 是在 Web 上 clients 与 servers 之间 exchange data 的一种方式。messages 有两种类型：**requests** 和 **responses**。

      - **request** 是 client 想要在 server 上执行的一种 operation，而 **response** 是 server 对传入 request 的 answer。通常，programmers 不需要担心创建 HTTP messages，因为它们由 browsers、applications 和 web servers 产生。

      - messages 的 format

        - 在 HTTP protocol 中，所有 messages 都由 text strings 组成。requests 和 responses 都有大致相同的 standardized format：

          - **Start line**，它可能有所不同：

            - 对于 requests，它指示 request 的类型（**method**）以及发送到的 URL（**target**）；

            - 对于 responses，它包含一个 status code，用于确定 operation 是否成功。

          - **Headers**，它们描述 message 并传递各种 parameters。

          - **Body**，message data 位于其中。

        - **start line** 和 **header** 是 required attributes，因此其他部分可能为空。

        - 完整的 format 对初学者来说可能相当复杂，因此我们只考虑了其中对理解 general principles 最重要的部分。

      - 简化的 HTTP interaction

        - 这里是一个 browser client 与 server 之间简化的 HTTP interaction。client 和 server 通过遵循所学 format 的 requests 和 responses 进行交互：

        - ![](../../media/caaedebb0845ffdf5208c709e62900d0af38c7f1e0bfb6e23d914c3c1e7dde68.png)

        - 注意，除了 browser 之外，还有其他可能的 client programs 类型。你甚至可以编写自己的 HTTP client 并与 servers 交互。唯一的要求是此类 program 应始终遵循 message format。

      - Methods

        - HTTP 定义了一组 request methods，它们指定对给定 resource 的 desired action 将是什么。尽管它们的名称可以是 nouns，这些 query methods 有时被称为 *HTTP verbs*。

        - 让我们看看最常用的 query methods：

          - `GET` method 仅用于从 server retrieve data；

          - `POST` method 用于向 server send data；

          - `HEAD` 以与 `GET` method 相同的方式从 server requests data，但没有 response body。

        - 每次你点击一个链接时，你基本上是在向你的 browser 传达你想要 `GET` 这个 page。当你想要登录你最喜欢的 site 时，你 `POST` 你的 login 和 password 以获得对它的 access。

        - 还有 [更多可用的 verbs 可供学习](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)。你现在不需要把它们全部记住。

      - Status codes

        - 对于通过 HTTP 工作的 computer programs 和 web pages 的正常运行，除了 page 的 content 之外，server 还会返回一个三位数的 code，它指定了针对该 request 的 response。借助这个 code，可以将 client redirect 到另一个 site，或指示 page 的 change，以及检测 data processing 中的 error。

        - 目前，这些 standards 定义了五类 status codes：

        - **1xx: Informational**	以 "1" 开头的 codes 被称为 information codes。它们报告 client requests 是如何被处理的。
          **2xx: Success**	这一类的 messages 告知：client 所请求的 action 已被成功接受处理。
          **3xx: Redirection**	它意味着必须采取进一步 action 才能完成该 request。
          **4xx: Client Error**	它报告 client 一侧的 errors。
          **5xx: Server Error**	这个 code 表明该 operation 由于 server 的 fault 而未能成功。

        - 举个例子，如果你成功加载了一个 website，你收到的 response 的 code 是 `200`。你可以通过打开你的 browser 的 developer tools，并点击 Networking 标签来检查这一点。然后尝试重新加载该 web page，你就会看到 status codes。打开 developer tools 的按键组合可能有所不同。举例来说，在 Windows 和 Linux 上可能是 `Ctrl + Shift + I` 或 `F12`，在 macOS 上可能是 `Cmd + Opt + I`。

        - 你大概也遇到过这样的情况：当你输入一个不存在的 page 的 address 时，你的 browser 会显示 **"404 Not Found"** message。这些 failure messages 通常看起来是这样的：

        - ![](../../media/1daf1e972f6ac6a1c0a94964dc0acbe86a6c7ac02f41c812953af482490d8747.jpg)

        - Browsers 显示 error messages，是为了让 users 能够明白出了某种问题，而不是在等待 content 下载时继续盯着 blank page。

      - Conclusion

        - 让我们强调一下我们刚刚在这里讨论的要点：

          - HTTP messages 可以是两种类型：requests 和 responses。

          - 它们由 start line、headers 和 body 组成。requests 中的 start line 包含 method 和 target，而在 responses 中它包含 status code。

          - request messages 中常用的 methods 是 `GET`、`POST` 和 `HEAD`。

          - Status code 以三位数字表示来自 server 的 response。它可以是 5 个 classes 之一：Informational、Success、Redirection、Client Error 和 Server Error。

        - 现在，当你读完这个 topic 后，你可以在浏览器中访问各种站点，并试着从技术角度猜测你的操作看起来是什么样的。
