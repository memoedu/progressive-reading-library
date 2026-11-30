# cloud 是什么？

Cloud 是 companies 通过 internet 来 rent infrastructure 的方式。

## 简而言之

[Cloud](https://technically.dev/universe/cloud) 让 companies 可以 _rent_ 用来 run 它们的 software 的 servers（giant computers），_而不必 buying 它们_。

-   像 AWS 这样的 Companies 会 buy **称为 servers 的 giant computers**，并将它们集中放在**称为 data centers 的 buildings** 中
-   你以 computer power 和 storage 的 **pre-defined pieces** 为单位，**rent 那些 computers 上的 space**，并**通过 internet** 来 access 它们
-   **Cloud 是 transformative 的**，因为你**按照 use 的多少来 pay**，例如按小时付费，而不必预先 buying expensive equipment
-   Cloud 通过 3 种主要方式 delivered：**IaaS、PaaS 和 SaaS**

Cloud 很可能是过去 20 年里 computing 领域最大的一次变化，而且它是你的 company 如何 operates 的核心。所以，读读这篇文章吧。

## cloud 是什么？

如果你_确实正在_读这篇文章，你很可能租住公寓或房屋，而不是自己拥有住房（顺便说一句，[美国全国的租房比例是 36%](https://ipropertymanagement.com/renters-vs-homeowners-statistics)）。你为什么选择租而不是买？

-   你买不起心仪地段的房产（抱歉了，得克萨斯州）
-   你每年都可以换一套公寓
-   你不必处理维护的麻烦（修缮、翻新、贴着“活着、欢笑、热爱生活™”的海报）

这些好处并非住房独有：租用_任何东西_基本都能享受到这些好处，比如自行车（[骑自行车是保持体形的好方法](https://www.youtube.com/watch?v=tY6ddgTUsYY)）、健身房会员资格或乐器。**也用同样的方式来理解 cloud**：你是在 renting computers，而不是 buying 它们。让我们看看为什么这件事很重要，而且并不无聊。

## 黑暗时代的 Running software（即 2006 年之前）

每一家 uses 或 sells software 的 company 都需要**一个能 run 它的地方**。

有时，这会发生在你自己的 laptop 上，不需要 internet，就像老式的 Microsoft Excel。但另一些时候（事实上，如今大多数时候都是如此），companies 会在 _[servers](https://technically.dev/universe/server)_ 上 run 那个 software；这不过是 very large、very powerful computers 的一种花哨说法——然后你通过 internet **access 那个 software**。Servers 不像 laptops：它们针对 commercial use cases 进行了 optimized，看起来大致是这样：

![server blade chassis](<media/4a6350acb253ec6d8eebf6e55e49744a5a47ab89-1100x670.jpg>)

一批 servers 被集中放进一个 **rack**，一批 racks 又被集中放进一栋非常冷、非常难看的建筑，称为 **data center**。这就是 software 在 hardware 上运行的入门知识，（希望）以后另一篇 Technically 文章会专门介绍它。但这与 cloud 有什么关系？

在过去这一二十年之前，当一家 company 需要在 servers 上 run 它的 software 时，就得 **purchase 它自己的 servers 和 racks**。就像在纽约市随便哪个地方买公寓一样，这贵得_惊人_。我们说的是，光是 set up 就要花上数百万美元，更不用说 maintenance 和 upgrades 带来的麻烦了。

![servers racks datacenters](<media/0ee9e7580e2489039d75e2d9f820c1b9afda71dd-1100x1118.jpg>)

## Rent 你的 servers，而不是 running 它们！

2006 年，Amazon（你记得它吧，就是卖书的那家）推出了 [Amazon Web Services](https://aws.amazon.com/?nc2=h_lg)。想法很简单：rent 你的 industrial computers，不要 buy 它们。AWS 在美国各地 set up 了 data centers——也就是庞大的 servers 群——并通过 internet 将它们 rented 出去，按小时收费。它叫 EC2，是 [Elastic Compute Cloud](https://en.wikipedia.org/wiki/Amazon_Elastic_Compute_Cloud) 的缩写，而且这只是众多[糟糕透顶、令人抓狂的产品名称](https://dev.to/ronsoak/let-s-have-a-look-at-how-aws-names-their-products-eye-twitch-44l2)中的第一个。

这是一次 transformative shift（这个说法是我在_商学院_学的），原因与租公寓完全相同：

-   Companies 可以 start up，而且只需为它们 used 的 computing 来 pay，从而 eliminated 数百万美元的 capital expenditures
-   Companies 可以随时 switch cloud providers 和 products，avoiding costly vendor lock-in
-   Companies 因为不必 maintain 和 upgrade 它们的 servers，而 saved 了 time 和 headcount

如今，你会听到人们把 non-cloud——也就是 companies running 它们自己的 data centers——称为 **on prem**，这是 on premises 的缩写。有趣的是，从长远来看，[cloud 实际上并不比 on prem 更便宜](https://blogs.gartner.com/marco-meinardi/2018/11/30/public-cloud-cheaper-than-running-your-data-center/)——区别在于将 cost 从 capital expenditures 转为 operating expenses（也就是人们所说的 CapEx 到 OpEx），并且 eliminating 了巨额 up front investments 的需要。

#### 🚨 注意，容易混淆

有时，人们会用“cloud”——比如“我们在自己的 cloud 上 run 这个”——来指他们的 company 已经 built 的 data centers 的 network，尽管我刚刚告诉过你，那叫 on prem。这种用法不常见，但可能让你摸不着头脑：所以，我们有时会用“public cloud”这个说法，确保我们谈的是像 AWS 这样 generally accessible 的 services，而不是你的 company 的 data centers。

![where to run](<media/058df4fd2c7d3cf6a05c2d805628cd7d7ad6f573-1100x1215.jpg>)

## cloud 的 3 种 types：IaaS、PaaS 和 SaaS

这里最后一块拼图，是理解 **cloud 如何 delivered 和 sold**。基本 models 有 3 种，当你听到人们冲着自己的直属下属喊“cloud”时，他们指的可能是_其中任何一种_。

__[Infrastructure](https://technically.dev/universe/infrastructure)_ as a Service_ ([IaaS](https://technically.dev/universe/iaas)) 指的是 vendors 向你 sell 对_非常 basic_ 的 computing elements 的 access：compute、storage 和 [networking](https://technically.dev/universe/networking)。你可以把它想象成一块空地；它会是最便宜的，但离能住进去还差得很远。_Examples：AWS EC2、AWS EBS、AWS Route 53_

_Platform as a Service_ ([PaaS](https://technically.dev/universe/paas)) 指的是 vendors 在那些 basic computing elements _之上_ add 几项 features，让你的 software deployment process 更容易。PaaS 比 IaaS 更 expensive，但可以节省时间和金钱，因此可能值得。把它想象成一套没有家具的公寓：要让它适合居住，还有不少工作要做，但总比什么都没有强。

有时，向你 sell IaaS 的 companies 也会向你 sell PaaS；有时，third party companies 会在另一家 company 的 IaaS _之上_ build PaaS。一个很好的 example 是 [Elastic](https://www.elastic.co/)，它 sells 自己的 Elasticsearch software，这个 software 是 [deployed on AWS](https://www.elastic.co/aws-elasticsearch-service) 的。_其他 Examples：_Heroku_、AWS RDS_

_Software as a Service_ (SaaS) 指的是 vendors built 了 fully featured、end user focused 的 software（可以理解为：专为你 use out of the box 而制作），而这些 software 是 built on cloud 的。除非你把我的通讯刻在了石板上（如果你真这么做了，请联系我），否则你可能正在 [Buttondown](https://buttondown.email/) 上读这篇文章，而它就是 SaaS。也是 SaaS 的还有：Twitter、Salesforce、Photoshop、Gmail 等等。SaaS 就像一套家具齐全、可以直接入住的公寓。

![types of cloud](<media/39339708e6f8cc2126a1ded7f5d7148dd3f09e09-1100x685.jpg>)

## 对话中的“Cloud”

> _“向 cloud 的 shift 对我们的 business 产生了 transformative 的影响”_

我们把所有钱都付给 AWS，而不是自己 building data centers，因此省下了大量时间。

> _“我们在 AWS 上 _[deploy](https://technically.dev/universe/deploy)_ 我们的 software，并为我们的 _[databases](https://technically.dev/universe/database)_ 使用他们的 PaaS”_

我们的 software 在 AWS 的 cloud 上 runs，而且我们使用他们的一些 value add PaaS services 来 store 我们的 data，为我们节省时间。

> _“我们的 CSO 害怕 public cloud，所以我们仍然在自己的 data centers 中 run 一切”_

我们 build 并 run 自己的 data centers，因为我们不信任像 AWS 这样的 cloud 的 security。顺便说件有趣的事：AWS 比你们公司将要 build 的任何东西都 [significantly more secure](https://www.reddit.com/r/aws/comments/7vvsnv/how_secure_is_aws/)。不过，这不关我的事。

> _“我们正在采用 hybrid cloud model，以 reduce 我们的 risk”_

我们既使用一些 public cloud，也使用一些自己的 data centers，借此分散押注，并获得两者的好处。

> _“我们从不在 cloud 中 store 你的 data，这样就能让它们保持 private 和 secure”_

我们不会通过 internet 向 cloud upload 你的任何 data：它们会留在你的 device（比如你的 phone）上。

## 涵盖的 Terms 和 concepts

```
Deploy (software)
```

```
Servers
```

```
Racks, Data Centers
```

```
Public Cloud
```

```
On-Prem
```

```
AWS
```

```
IaaS, PaaS, SaaS
```

## Further reading（延伸阅读）

-   Today, AWS is [the largest public cloud](https://en.wikipedia.org/wiki/Amazon_Web_Services) and Amazon’s [most profitable business segment](https://www.geekwire.com/2019/amazon-web-services-powers-tech-giants-profits-slower-growth-raises-new-questions/): Google and Microsoft are rushing to catch up
-   The majority of enterprises implement [multi-cloud strategies](https://www.gartner.com/smarterwithgartner/why-organizations-choose-a-multicloud-strategy/), where they use more than one IaaS or PaaS provider 
-   Companies with heavy regulatory overhead like insurers and banks [have been slow to move to public clouds](https://www.pwc.com/us/en/industries/financial-services/library/banks-public-cloud.html)