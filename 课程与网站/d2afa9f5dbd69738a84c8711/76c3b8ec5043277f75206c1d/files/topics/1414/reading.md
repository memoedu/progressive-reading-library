# IP

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Networking

###### IP

      - 你可以从任何 device 连接到 Internet：computer、laptop、tablet、smartphone 等。这是可能的，因为它们的 software executes network protocols，即规定 devices 如何 across networks exchange data 的规则集合。这些重要 protocols 之一是 IP。

      - 本主题将让你理解这个 protocol 是什么以及为什么需要它。你还将了解 IP versions、IP addresses，以及什么帮助 programmers check devices 的 speed 并 test programs 和 web applications。

      - IP 和 IP addresses

        - 可以说，我们所知的 Internet 之所以存在，要归功于 IP，因为它成为了世界各地不同 computer networks 之间的 link。 **IP (Internet Protocol)** defines information 在网络上传输时的 addressing，并 ensures 将这些 information transport 到特定 destinations 的组织。它 specifies 其 forwarding 的方式、时间和地点。

        - 为了正确确定将 information deliver 到哪个 address，存在一个 IP address。当一台 computer 连接到 Internet 时，它被分配一个称为 **IP address** 的唯一编号。

        - 拥有 IP addresses 的不只是 computers。Internet 上的每个 site 都有自己的 IP address。它等同于托管该 site 的 server 的 IP address。知道你所感兴趣的 sites 的 IP addresses，你就可以通过将 IP addresses 输入 address bar 来 visit 它们。诚然，这相当不方便。人们很难记住 IP addresses，因为它们的特定格式，而将这些 addresses 与 sites 关联起来就更难了。这就是为什么 sites 的 IP addresses 被分配像 [hyperskill.org](http://hyperskill.org/) 这样的 domain names。

        - IP protocol 有两个 versions：**IPv4** 和 **IPv6**。Internet 上的一个 IP address 可以以这两种 formats 之一表示，取决于使用这两种 IP protocol versions 中的哪一个。

      - IPv4

        - 我们将从 IPv4 开始，因为这是目前 Internet 上最常见的 protocol version。遵循这种 format 的任何 address 由四个从 `0` 到 `255` 的数字组成，以点分隔。这里是一个 IP address 的示例：

        - 
          ~~~
          132.245.4.216
          ~~~
          

        - 这是一个 IP address 的 human-readable version。在 computers 中，这样的 address 用 $4$ 个 $8$ bits 的 sequences 表示，总共等于 $32$ bits。一个 $8$ bits 的 information sequence 通常称为 **octet**。这里是用 binary format 写出的同一个 Internet address 示例：

        - ![](../../media/a8cb0da2bc649e815ccc06ca1b63b5bb74dff5d4f50c26307bfa87ca27469cf7.png)

        - IPv4 中的 IP addresses 很短且相对容易记住，但它们有一个不便之处。IP addresses 的数量非常有限，其中许多被保留用于 technical needs。由于 IPv4 为其 Internet addresses 使用 32-bit value，这意味着该 protocol 总共可以提供对 $2^{32}$ 个 IP addresses 的支持，等于大约 $4.29$ 亿个不同的 addresses。尽管相当大，但即使这个值也不足以在不久的将来为所有可能的 users 提供 addresses。

      - IPv6

        - 尽管 IPv4 简单方便，但有一个重大问题阻止其继续使用——address range 的 depletion。IPv6 的开发就是为了解决这个问题。

        - 这个 IP protocol version 使用 $128$ bits 来表示一个 address，这允许 $2^{128}$ 个不同的 addresses。在这个 version 中，一个 address 由八组四个 hexadecimal digits 组成，以冒号分隔。

        - 这里是一个 IPv6 address 的示例：

        - 
          ~~~
          0de2:041a:7d43:65ab:9a63:a63e:aa78:34c2
          ~~~
          

        - 要 shorten 一个 IPv6 address，我们可以 omit leading zeros。例如，address `0000:0000:0000:0000:0000:0000:0000:0001` 可以简化为 `0:0:0:0:0:0:0:1`。在此过程之后，你可以再次 shorten 该 address。为此，选择最长的连续 hexadecimal zeros 行并将其替换为两个冒号（`::`）。因此，`0:0:0:0:0:0:0:1` 转换为 `::1`。

        - 尽管这个新 format 允许存储数量巨大的 addresses，但它有一个显著缺点：这个 version 不向后兼容 IPv4。不过仍然可以开始使用 IPv6，所以如果你决定在一个 network 内使用这个 protocol，你需要升级你的 infrastructure 和所有 devices 以支持这个 IPv6 version。

      - Loopback addresses

        - 存在指向本地 computer 的特殊 IP addresses，也就是你此刻正在使用的 computer。它们被称为 **loopback addresses**。当你想连接到你自己 computer 上的 server 时，它们很有用。

        - Loopback addresses 通常用于 testing 目的。它们可用于 devices 的 speed testing，或用于减少 network resources 的 load。你可以使用 loopback addresses 来 test 你的 programs 和 web applications，以确保在将它们发布到 Internet 之前一切按预期工作。

        - 最常用的用于连接你本地计算机上服务器的 IP addresses 是 IPv4 的 `127.0.0.1` 和 IPv6 的 `::1`。

        - Interestingly, no website on the Internet can have an IP address that starts with `127`. That's because the first part of the address, `127`, is reserved only for when you want to connect to your own computer.

        - In addition to loopback addresses, there are other reserved addresses that are useful to know. For example, addresses starting with `192.168` are reserved for local networks. Usually, the IP address of your router is `192.168.1.1`. It is used to control the router's settings.

      - Conclusion

        - 所以，正如你现在所知，IP 是一个 protocol，它 defines 信息在网络上传输时的 address。它还 arranges 这些信息到其目的地的 transport。在本主题中，你已经了解了这个 protocol 的两个 versions，取决于 IP address 表示格式的不同。你还了解了 loopback addresses，它们用于连接你自己计算机上的服务器。现在让我们把这些知识付诸实践。
