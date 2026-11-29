# HTTP URL

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Web technologies

###### HTTP URL

      - 什么是 URL？

        - 想象 Internet 上的所有 files 都位于一个 megalopolis 中，它们每一个都幸运地住在自己的 home 里。考虑到 Internet 的规模，在由此形成的 settlement 中，会有数量难以想象的 blocks 和 streets。例如，你有一篇有趣的文章，想分享给你的一位朋友，他住在 megalopolis 中某座房子里。你如何说明到底在哪里找到这篇文章？没错，你需要想出一个统一的标准，用它来命名城市中的所有 addresses，然后把 street name 和 house number 告诉你的朋友，就像在真实城市里一样！

        - Internet 上的所有 documents 都有一个个人地址。例如，JetBrains 网站的 URL 看起来是这样的：

        - 
          ~~~
          https://www.jetbrains.com/
          ~~~
          

        - 可以存储在计算机上的 Web pages、images、videos 和其他 documents 也有地址。为了让它们在 Internet 上看起来一致，在 1990 中，World Wide Web 的创建者制定了一个特殊标准，定义了 addresses 应该是什么样子。这个标准叫做 **URL，**它代表 **Uniform Resource Locator**。它代表了在 Internet 上记录 file addresses 的标准化方式。

        - 这个标准有一个具体特点：并非所有 characters 都能用在 URLs 中。允许的 characters 列表包括：

          - Latin alphabet（或 English alphabet symbols）；

          - An Internationalized Resource Identifier (IRI)，一种包含 Unicode characters 的 URL 形式；

          - Numbers；

          - 具有特殊含义的 Reserved characters `!#$&'()*+,/:;=?@[]`；

          - Unreserved characters：`-_.~`。

      - Basic URL Structure

        - 这里是一个 URL address 的示例：

        - ![](../../media/812aac6b001b3b7c1b2ebc80c955c879bc241baaedf5ec26cb1ebf21758f7f0d.png)

        - URL address 具有基于以下 template 的特定结构：

        - 
          ~~~
          <scheme>://<login>:<password>@<host>:<port>/<path>?<request parameters>#<anchor>
          ~~~
          

        - 现在让我们更详细地看看这个 template：

          - `<scheme>` 是一种与 resource 交换数据的方式。你可能最熟悉 http 和 https URL schemes，但还有其他的；

          - `<login>` 和 `<password>` 是前缀，在必要时为某些 protocols 传输 authentication data；

          - `<host>` 是站点所在的 domain name 或 IP address。**Domain** 是站点的名称，IP 是它在网络中的地址；

          - `<port>` 是在指定 host 内进行连接所需的。HTTP connections 的官方默认 port 是 80，替代的是 8080，但也可以使用任何其他 ports。HTTPS 的默认设置是 443；

          - `<path>` 指示 domain 内特定 file 或 page 的确切地址；

          - `<request parameters>` 是传输到 server 的 parameters。根据 request parameters，站点可能会略微改变其显示。例如，可以按不同顺序对 list 的 items 进行 sort；

          - `<anchor>` 允许你连接到 web page 或 document 的特定部分。

        - 这是大多数 URLs 的 general structure。大多数情况下，当访问位于 web server 上的 web pages 和 documents 时，大多数 parameters 不是 mandatory 的，并且是自动设置的。

        - 当你只想用浏览器查看 Internet 上的某个特定 page 时，URL template 看起来简单得多：

        - 
          ~~~
          <scheme>://<host>
          ~~~
          

        - 例如，它可以以如下形式记录：

        - 
          ~~~
          https://www.google.com
          ~~~
          

        - 这种简化是为了让普通 Internet users 的生活更轻松，但大多数 programmers 需要了解完整的 template，现在你了解了。

      - Absolute 和 relative URLs

        - 如我们所知，一个 URL 由若干 parts 组成，当你在同一个 site 中浏览时，它的某些 elements 保持不变。无论你想在 JetBrains 上阅读哪个 IDE，URL 的 scheme 和 host parts 总是匹配 [https://www.jetbrains.com](https://www.jetbrains.com/pycharm/)。例如，让我们看看这些 links：

          - 关于 PyCharm 的 [https://www.jetbrains.com/pycharm/](https://www.jetbrains.com/pycharm/)

          - 关于 GoLand 的 [https://www.jetbrains.com/go/](https://www.jetbrains.com/go/)

          - 关于 IntelliJ IDEA 的 [https://www.jetbrains.com/idea/](https://www.jetbrains.com/idea/)

        - 每个 link 中的新信息是它的 `<path>`。还存在另一种方式，仅通过 `<path>?<request parameters>#<anchor>` 来定位同一个 site 上的 resources。完整的 web address 称为 **absolute** URL，而它的较短版本称为 **relative** URL。这些 terms 如下图所示。

        - ![](../../media/68e4a5376e71d20185a0926e18a3e26408482c34a3acdb86639adb84179497e0.png)

        - 你应该记住，它只会在同一个 site 上有效，而你不能通过 relative path 引用另一个 site。

        - 我们知道，通过 absolute URLs 我们可以轻松地通过 Internet 找到 resource，但为什么我们需要 relative paths？以下是主要原因：

          - 它们很短，使用它们进行 coding 更加方便。

          - 我们可以轻松地将 site 移动到另一个 host，因为 relative paths 不依赖于特定的 domain。

          - 浏览器检索它们会稍微快一些。

      - Conclusion

        - 让我们总结一下你在本主题中学到的关于 URLs 的内容：

          - 我们可以通过 URL 定位 Internet 上的任何 resources。

          - 每个 URL 由若干 parts 组成，但其中一些是可选的。

          - 我们可以通过一个 absolute URL 来 retrieve resources，然后通过 relative paths 来 browse 它们。
