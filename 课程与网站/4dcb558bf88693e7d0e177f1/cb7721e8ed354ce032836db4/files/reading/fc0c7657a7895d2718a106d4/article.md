# Heroku 是做什么的？

Heroku 过去是、现在也仍是最早的 cloud platforms as a service (PaaS) 之一。

## 简而言之（TL;DR）

Heroku 成立于 2007，过去是（现在也仍是）最早的 ****[cloud](https://technically.dev/universe/cloud)** platforms as a service** 之一。Heroku 让你可以轻松地在 cloud 中 build 和 run applications，而不必 set up 或 manage 自己的 infrastructure。

-   虽然比过去容易，但如今 setting up 你的 application 仍需要大量的 **configuration 和 maintenance**
-   Standard infrastructure as a service offerings（AWS EC2 等）有非常多的旋钮和按钮需要逐一敲定（flexibility 是有代价的！）
-   Heroku（以及类似的 PaaS）为 developers 大大 simplify 了这一切，让 **deploy 和 run apps 变得容易** 
-   **主要的 Heroku features**：从 GitHub 进行 auto deploy、straightforward CLI、simple pricing、plugin ecosystem

Heroku 在许多方面都走在了时代前面：它们[于 2010 被 Salesforce acquired](https://techcrunch.com/2010/12/08/breaking-salesforce-buys-heroku-for-212-million-in-cash/)，此后大体上一直在走下坡路。很难找到像 Heroku 一样深受 developers 喜爱（又同样令人惋惜）的产品，因此值得了解它们究竟做什么。

## 先交代背景：AWS EC2

理解 Heroku 最容易、也可能最重要的方法，是先了解 [deploy](https://technically.dev/universe/deploy) 一个 app 是怎样的过程，所用的是 EC2 这类普通的 [infrastructure](https://technically.dev/universe/infrastructure) as a service offerings。EC2 代表 elastic compute [cloud](https://technically.dev/universe/cloud)，坦白说，全是些生造出来的词。

#### 🔮 先备知识（Dependencies）

如果你不熟悉 AWS，那么在继续阅读之前，至少值得浏览一下 Technically 的 [AWS for the rest of us 文章](https://technically.dev/posts/aws-for-the-rest-of-us)。

created 你的 AWS account 后，你可以选择以 [Root user 或 IAM user](https://docs.aws.amazon.com/general/latest/gr/root-vs-iam.html) 的身份 logging in。以具备适当 permissions 的 IAM user 身份 login 是更好的 security practice，但 Root user 提供的 unrestricted access 让使用该 user 进行 login 容易得多，我们接下来就会这样做。

### Launch 一个 EC2 instance

进入 EC2 console dashboard 后，你就可以点击 _Launch Instance_ 按钮开始。你会注意到，灰色文字提示你将在弗吉尼亚州北部 launching。如果你在美国其他地区或其他国家，就应该更改右上角的 location，并在那里 launch 你的 instance。

![aws launch instance](<media/ae9b8ae26822c7858324b9e4542a52b63ebb7bf9-2002x1015.png>)

### Select 一个 Machine Image

你需要 choose 一个 Amazon Machine Image (AMI)，它是 Amazon 的一种特殊 virtual appliance，用于在 EC2 中为你 create 一个 virtual machine。这个 AMI 将包含你想使用的 [operating system](https://technically.dev/universe/operating-system)、可以 access 它的 AWS accounts，以及 storage device。

![amazon machine image](<media/d9fe26cc1bdcfd264821fad9f3547c7f46b7b3e8-796x351.png>)

### Choose 一个 Instance Type

接下来，你可以根据 application 所需的 [CPU](https://technically.dev/universe/cpu-processor)、[memory](https://technically.dev/universe/ram-memory)、storage 和 network performance，pick 一个合适的 instance type。

![instance types table](<media/e16b686e8972be33319f08a3de75a2de696ae27a-796x384.png>)

还跟得上吗？

### 对 Instance Details 进行 Configure

这里，在继续 adding storage 之前，你需要确保正确的 network、role 和其他 settings 都已 configured correctly。

![configure instance details](<media/dfc91e0875964136062ef2b5f3f8fd43e62441b2-796x387.png>)

### 进行 Add Storage

你需要 choose 一个满足 application 需求的 storage size。例如，如果你的 application 需要 image file storage，那么与不需要 store 任何 data 的 application 相比，你就需要更多 storage space。

![ebs volume details](<media/47998b07a136dd442b7d531bd48d79a8a7f9550a-796x138.png>)

### 安全组（Security Groups）

如果你想通过 [SSH](https://technically.dev/universe/ssh) 进入 machine，可以在这一步的 Type dropdown 中 choose SSH。不过，对于 [production](https://technically.dev/universe/production) application，你需要 open up [ports](https://technically.dev/universe/port) 80 来 handle [HTTP](https://technically.dev/universe/http)，为 HTTPS open up port 443；如果你恰好有一个 admin dashboard，还可能 open 一个像 8080 这样的 Custom TCP port。

![security group configuration](<media/d8727ccb4d78b08e3c5bb6ca45c6de8f51721940-796x164.png>)

### 通过 SSH 进入你的 machine

你需要 run chmod 600 ./Ec2keypair.pem，以 restrict 该 file 的 read and write permissions，然后使用 ssh-add ./Ec2keypair.pem 来 set up SSH environment，之后才能通过 SSH 进入 machine。

做这么多，只是为了让一个 basic [server](https://technically.dev/universe/server) 在 cloud 中 running。这比自己购买并 running hardware 更简单吗？是的。但它一点也不算简单。

## basic Heroku 产品及其工作原理

因此，要使用 EC2 并使其 running，需要做大量工作，尽管这已经比过去（从零开始购买 servers）好得_多_了。而且 Heroku 本身实际上就是 built on top of EC2 的！但这里的关键在于 simplicity，这也是 Heroku 向 developers 出售的东西。

我开始使用 Heroku 时，它们还有 [Heroku Garden](https://blog.heroku.com/whats_up_at_heroku)——这是该产品的第一个 version——并且只专注于 Ruby programming language。除了 infrastructure 之外，主要的价值主张是一个 web based code editor。那时候，并不是每个人的 machines 上都有 Ruby，也不是每个人都能轻松 install 它。因此，在 cloud 中拥有一个 development environment 听起来棒极了。2009 年它们 sunset Heroku Garden 时，我既激动又难过。

![heroku garden](<media/277dc7432372b60214d1bb373eaa0b2e40add799-1588x812.png>)

如果说关于 developers 为什么觉得 Heroku 如此神奇，有一件事你应该记住，那就是：

```
git push heroku main
```

只用这一个 command（诚然，事先要做一点 configuration），你就可以用 GitHub repository 中全新的 code 来 completely redeploy 你的 application。要用 EC2 做到这一点，你首先需要确保 add 一个 key pair，以便通过 SSH 进入 EC2 instance。通过 SSH 进入 instance 后，你还要经历 installing 所需 packages 的过程，才能让 application running。在此之前，你还需要 install Git，以便从 GitHub account 中 clone 你的 repository。

Heroku gem 提供的 CLI experience 确实非同凡响。要 create 一个 application：

```
sudo gem install herokuheroku create myapp
```

就这样。要 deploy 上述 application：

```
git push heroku main
```

你还有各种 commands，可以用来操作你的 application：

```
// Add a domainheroku domains: add danishkhan.org 
```

```
// View real time logs from your application so you can debugheroku logs
```

```
// Execute shell commands on the remote machine for more in depth stuffheroku run
```

```
// View the status of remote processes running (like an installation)heroku ps
```

这么多有用的 commands 都能通过 [terminal](https://technically.dev/universe/terminal) 轻松使用，让 developers 可以了解自己的 application 正在发生什么，同时将 server maintenance 和 upgrades 交给 Heroku。因此，当你仔细分析付费使用 Heroku 时自己_真正得到的东西_，就会发现，除了 infrastructure 本身（那很便宜）之外，你得到的还有这种非常出色、经过精心设计的 developer experience，它能节省时间，省去烦恼。

## Buildpacks 和 addons，以及 pricing（定价）

除了核心的 Heroku experience，他们在 ecosystem 中做过的几个部分也值得一提。

第一个是 [**Buildpacks**](https://elements.heroku.com/buildpacks)——它们通过帮助 automate 任何 language 或 [framework](https://technically.dev/universe/framework) 的 build process，持续 improving developer experience，让 developers 不必再担心如何 package 他们的 applications 以进行 deployment。

你可能会觉得这听起来像 [Docker](https://technically.dev/posts/whats-docker-and-what-are-containers)，你想得没错。但使用 Heroku 或 community supported Buildpacks，意味着你不必 _学习_ [Docker](https://technically.dev/universe/docker)，也不必 maintain 那个用于 install libraries 和 packages 的 tool，而这些 libraries 和 packages 是用来 build 他们的 application 的。每当旧的 tools 被新的 tools replaced，Heroku 或 community 就会在 Buildpacks 中 updated 它们。Developers 可以放心：如果他们正在 spinning up 一个 testing 或 development environment，他们的 application 就能 run，而他们也能直接开始自己的工作。

![buildpacks](<media/c77b2dd278c490e9dac605ed857538c3cf4195d5-918x1360.png>)

第二个是 Heroku **add-on marketplace**。有了 [add-ons](https://elements.heroku.com/addons)，只需点击一次，就能 add 各种 services——例如一个 [database](https://technically.dev/universe/database)——让 developer 不必担心 manually configuring 它们。点击下方截图右侧的按钮，你就能轻松 install 一个 PostgreSQL database。当你需要 scale 时，既可以通过选择一个更大的 plan 来 vertically 实现，也可以通过 adding read-only followers 来 horizontally 实现。

![second heroku marketplace](<media/903024866397f3a7c839d25dc9b6f2acf0bb0724-1182x1326.png>)

让某件事显得像魔法一样，可不便宜。[Dynos](https://www.heroku.com/dynos/) 是 [isolated virtualized Linux containers](https://technically.dev/posts/whats-docker-and-what-are-containers)，也是 power 一个 Heroku app 的 building blocks。如果你遇到了由 Product Hunt 带来的 traffic 激增，你可以 run heroku ps:scale web=8，将你的 web Dynos scale 到 8（极其轻松），但这当然是有代价的。

与一个 Heroku Dyno 相比，具有 equivalently sized 和 powered 的 EC2 instance 要便宜得 _多_，也就是说，就你获得的 infrastructure 而言，Dynos 非常昂贵：

![heroku cost](<media/59482f0759d8cb66d33d7ee7102a931fce937e6c-1288x528.jpg>)

这些 products 之间的 Price comparisons 充其量也并不完善，不过你明白我的意思。

对于一家 startup，Heroku 很有意义，因为它让他们能够专注于那些能让他们达到 [ramen profitable](http://www.paulgraham.com/ramenprofitable.html) 的事情——换句话说，他们可以不再担心 infrastructure，转而专注于 features。等他们为自己的 application added 了更多 dynos，就会开始算账，并发现雇一个团队来 migrate 他们的 application、并在 EC2 上 run 它，似乎相当有吸引力。但在那之前——Heroku 能让你有力地摆脱这些破事。

当 infrastructure costs 随着 usage 一起增长时，developers 就会开始寻找其他方法来 improve application 并 cut costs。Heroku 通过迫使 developers 以特定方式 build 他们的 applications 来实现它的魔法，因此，一旦你想尝试不同的做法，可能就必须 migrate away 才能做到。

## 延伸阅读

-   [2010 Introduction to Heroku](https://www.youtube.com/watch?v=3FhcROr0XdM) video by Heroku’s Co-founder, James.
-   [The decline of Heroku](https://www.infoworld.com/article/3614210/the-decline-of-heroku.html) is an excellent article about what Heroku was and whether it can rise again.
-   Adam, the Co-founder and CTO of Heroku, coined the term [12-factor app](https://12factor.net/). This became how developers would build for the web and is still relevant today.