# Domains

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Networking

###### Domains

      - 想象一下，如果人们彼此称呼时不用名字，而是用与他们的生日或电话号码对应的一个 numerical value，沟通会有多不方便。如果没有名字，人们肯定会试着给彼此想出名字来。

      - 当一台 computer 连接到 Internet 时，它会被分配一个唯一的 number，称为 **IP Address**。每个 web resource 也有一个。例如，让我们看看地址 `74.125.131.113`。如果你把它写在 address bar 里，browser 就会打开搜索引擎 Google 的 site。除非你有非凡的记忆力，否则要记住很长的 numeric values 来访问多个 site 实在太难了，这就是 domain names 被发明出来的原因。写 `google.com` 比写一长串 numbers 要容易得多。**The domain name** 充当 Internet 上的唯一名称，是一种更直接、更 human-friendly 的记录 IP addresses 的方式。

      - 关于 domain names 的所有 information 都存储在一个 distributed database 中，即 **DNS (Domain Name System)**，它是一个散布在世界各地的 computers 组成的 network。

      - Domain name structure

        - Domains 按层次排列：它们由 levels 组成。这种 hierarchical structure 让 browser 能够快速找到并打开 site。默认情况下，每个 domain 由两个 levels 组成，但也可以有更多 levels（三个、四个等）。

        - ![](../../media/008677ea0f18224433b291574b1173c11e49afe541f368741b10657c2757a60d.png)

        - 让我们更仔细地看看从 root 到 third level 排列的 domains。

      - Root domain

        - **root** domain，即 top（zero）level domain，用一个 **dot** 标记。在日常使用中，这个 dot 不会作为 domain name 的一部分显示出来。

        - ![](../../media/78c2d0e0588769d3a162251a6b570fdcd22a42c713056a6f97f4a8f22337a152.png)

        - 你可以跳过 root domain，因为它不会妨碍对 site 的访问。

      - Top-level domain

        - **top-level domains** 分为 **national domain names** 和 **public domains**。

        - 第一组定义了 site 的 region 及其 geographical location：`.us` 用于 United States，`.eu` 用于 European Union。

        - 第二组不反映 resource 的 geographical characteristics，而是反映它归属于某个特定领域。例如，一个 information site 会有 `.info` endpoint，一个 commercial site 会有 `.com`，而一个 non-profit site 会有 `.org`。

        - ![](../../media/456b5268efe91e09d10da245908c9605537e81dc7f396d12ec9c303c724513b4.png)

        - 还有一些更具体的 domains。domain `.net`（来自 *network*）最初是为 network technology organizations 准备的。例如，Internet service providers。domain `.edu` 由美国附属的高等教育机构使用。

        - 如今，domains `.com`、`.org` 和 `.net` 的使用几乎没有任何限制。你可以找到在这些 domain names 下注册的任何类型的 organization。但 `.edu` domain 在使用上仍然非常受限。

      - Second-level domain

        - **second-level domain** 是一个唯一的 website address，人们记住它并像 `google`、`facebook`、`uber` 等一样用它来 surfing the Internet。

        - ![](../../media/ef15f79eb0e704aa071c73277e43475fcc03db9f9bdb64b85c1d76b81eef4b5e.png)

        - 这个 domain name 可以在 Internet 上向 registrars 注册时取得。值得记住的是，你只能在一定的期限内使用这个 resource，通常大约是一年。要使用名称的这一部分，你必须每年 renew 用于 hosting 的 application。

      - Third-level domain

        - Third-level names 可供拥有 second-level domain name 的公司注册 resources。second-level domain 的 owner 有能力在具有共同 domain name 的 site 上一次性创建多个 resources。例如，如果 site 叫做 `google.com`，那么 news blog 将是 `news.google.com`。

        - ![](../../media/e00ce36817deb84bd1d10cfb42d618c6bf06846009f9e7fafbfb563a3c592880.png)

        - 并非所有 organizations 都使用 third-level domains，因为它不是组织 resources 的唯一方式。

        - 我们不会考虑更深的 domain levels（4th、5th 等），但它们也可以存在于 Internet 上。我们希望所呈现的信息足以用于练习以及成功完成 interviews。

      - Localhost

        - 你可能会想，是否可以在 network 中按名称引用你自己的 computer。用于此目的的常见 alias 是 *localhost*。**Localhost** 是指向你正在使用的 computer 的 hostname。Localhost 也是 DNS 的保留 top-level domain，但它唯一的目的是访问当前 machine。

        - 除了 localhost，你还可以在 host files 中设置其他 aliases 来访问当前 computer，甚至访问像 Hyperskill 这样的 sites：在 Unix 上位于 */etc/hosts*，在 Windows 上位于 *C:\\Windows\\System32\\driver\\etc\\hosts*。注意，此信息可能被 malware 利用，因为它允许通过修改你的 host files 将你从 *goodsite.com* redirect 到 *evilsite.com*。

        - 从 `127.0.0.0` 到 `127.255.255.255` 的 addresses 保留给 localhosts。在由单台 PC 组成的 network 中，也就是在你的 machine 上，localhost 位于地址 `127.0.0.1`。当你在浏览器的地址栏中输入此 address 或 `localhost` 时，你将自动被 rerouted 到你的 machine。此过程最常见的用途是在本地环境中 run 和 test web services。这允许 developers 模拟 internet connection，同时保持 security 和 speed。

      - Conclusion

        - 总之，domain names 是与特定 IP address 关联并保存在 DNS 的 distributed databases 中的一种 labels。Domain names 由 hierarchical levels 组成，至少两级。这样 browser 更容易找到特定 website。这两个基本级别是 top-level domain，如 `.eu` 或 `.com`，以及 second-level domain——一个专属 website name，如 `google` 或 `uber`。
          另外，不要忘记 network 中的 localhost 指的是你正在使用的 computer。
