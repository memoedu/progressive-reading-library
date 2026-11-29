# REST

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Web technologies

###### REST

      - **REST (Representational State Transfer)** 是 client applications 与 Internet 上的 services 之间一种相当常见的 interaction 方式。它是一组在创建 applications 和 web services 时考虑的 restrictions。这种 architectural style 是为了帮助轻松构建便捷的 web services 而开发的。按照 REST rules 编写的 service 称为 **RESTful**。

      - **REST** 既不是 protocol 也不是 standard。REST 通常工作在 HTTP 之上，是使用 HTTP 的可能方式之一。它不是 standard，而是一组有用的 recommendations。

      - 简短历史

        - 在 2000 年，*Roy Fielding* 发表了他的博士论文 *"Architectural Styles and Network Architecture Design"*。在这篇论文中，他提出了这样一个想法：如果一个 system 满足特定的六个 conditions，它就会变得更便于使用。他把这个概念称为 REST。

        - 凭借这个想法，Roy 成为了他那个时代的革命者。让我们看看这些 conditions，了解它们讲的是什么。

      - 六条 REST principles

        - 遵守以下六条重要 principles 可以保证你编写出 RESTful service：

          - **Client-server interaction model。**通过将 user interface 与 data warehouse server 分离，我们改进并简化了 application operations。

          - **Stateless。**从 client 到 server 的每个 request 都必须包含所有必要信息，并且不能依赖 server 端存储的任何 state。根据 REST，service 不存储前一次 operation 的结果。简单来说，它按照 *"Asked, answered, forgotten"* 概念工作。

          - **Cacheable。**一个 request-response pair 可以被标记为 cached 并存储在用户端。可以类比 web page caching：如果一个 page 曾被下载过一次，就可以在不再次寻址 server 的情况下访问它。

          - **Uniform interface。**REST architecture 规定，任何 REST service 都必须在其 developer 缺席的情况下也能被理解。

          - **Layered system。**client 无法仅凭自身判断它是直接连接到 end server，还是连接到途中的 intermediary。

          - **Code on demand \[Optional\]**。在 request 时，service 必须以 applet 或 script 的形式给出 executable code，以便在 client 端执行。在实践中，它很少被使用。

      - 用于 RESTful services 的 HTTP methods

        - 在 REST 概念中，与 resources 的 interaction 通过调用 resource 的 URL 以及四个基本 HTTP methods 来完成：`GET`、`POST`、`PUT`、`DELETE`。让我们详细考虑它们在哪些情况下被使用。

          - `POST` 用于创建新的 resources。如果 resource 成功创建，则返回 HTTP code *201 (Created)*，同时将所创建 resource 的 address 传入 header `Location`。

          - `GET` 用于 retrieve 或 read resource。如果 `GET` method 成功且不包含 address errors，它会返回 resource 的 XML 或 JSON representation，并附带 HTTP *200 (OK)* status code。在出现 errors 的情况下，通常返回 code *404 (NOT FOUND)* 或 *400 (BAD REQUEST)*。

          - `PUT` method 要么按指定的 ID 创建 resource，要么更新已有的 resource。如果 update 成功，code 为 *200 (OK)*；如果 response body 中没有传输任何 content，则返回 *204 (NO CONTENT)*。

          - `DELETE` method 用于 remove 由特定 URI (ID) 标识的 resource。如果 deletion 成功，则返回 *200 (OK)* HTTP code，并附带包含 remote resource 数据的 response body。也可以使用不带 response body 的 HTTP code *204 (NO CONTENT)*。

        - 假设我们有一个假想的 book web service，它使用所描述的方法将 books 作为 resource 来管理。存储在 service 中的每本 book 都有自己的 numeric identifier。那么：

          - `POST https://example.com/books/` adds 一本新的 book

          - `GET https://example.com/books/1` gets 一本已有的 book

          - `PUT https://example.com/books/1` creates 或 updates 一本由给定 ID 指定的 book

          - `DELETE https://example.com/books/1` deletes 一本由给定 ID 指定的已有 book

        - 这就是使用一个典型的 RESTful web service 时的样子。

        - 在 Hyperskill Blog 上阅读更多关于这个主题的内容：[Beginners Guide to REST API Testing](https://hyperskill.org/blog/post/beginners-guide-to-rest-api-testing) 。

      - Conclusion

        - REST 是一个丰富却简单的 concept。它是组织 client/server connections 最常见的方式之一。使用它的六个 basic principles 可以让你的工作更轻松，并将帮助你避免 web service building 中的常见问题。
