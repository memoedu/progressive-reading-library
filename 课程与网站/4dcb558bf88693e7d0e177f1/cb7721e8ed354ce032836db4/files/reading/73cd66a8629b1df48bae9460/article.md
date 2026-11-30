# 关于 Infrastructure as Code 的一切

这些看似简单的 text files，能帮你在 shipping software 时避免重大失误。

在我的第一份科技行业工作中，我试图改变自己那近乎种姓般的身份。从地位低下、几乎不被当人看的“implementation consultant”，跃升为一个有身份的人：engineer（哇，哦）。具体来说，我争取的是一个 entry-level [DevOps](https://technically.dev/universe/devops) engineer 职位，负责 systems administration、[infrastructure](https://technically.dev/universe/infrastructure) provisioning 和 access requests 这些苦活。

拿到 offer 后，我和 hiring manager 推心置腹地聊了一次，他说的一番话一直留在我心里。我以为这是自己光荣跻身 engineer 行列的首次亮相，而他想确保我明白，这本质上是一份高风险的体力活。无论付出多少努力，成功都可能让人觉得吃力不讨好；但更重要的是，我犯错的后果会多么严重——而且会暴露在所有人面前。

“DevOps 是一把利刃。”他说。

他的意思是，一旦失手，比如不小心 remove access、overload 一个 [database](https://technically.dev/universe/database)，或 delete 一个 S3 bucket，就会伤得很深。Netflix 或 GitHub 一旦 goes down，通常不是因为某个 [front-end](https://technically.dev/universe/frontend) engineer 把 button 的 color 弄错了，也不是因为某个 [backend](https://technically.dev/universe/backend) engineer 忘了 daylight savings。说来总是如此，通常都是 infrastructure level 上捅了娄子。这些错误是灾难性的。

Infrastructure as Code (IAC) [frameworks](https://technically.dev/universe/framework) 仅用几年就从超级极客的业余项目变得无处不在，帮助那些 build 和 maintain infrastructure 的人少犯这些代价高昂又令人难堪的错误。随着 AI-powered tooling 兴起，code shipped 的数量爆炸式增长，拥有 dependable infrastructure 来 run 这些 code 只会变得更加重要。因此，它在我心中有着特殊的位置，这也是我写这篇文章的原因。

在深入讨论 IAC 如何提供帮助之前，我们先退一步，重温 provisioning [cloud](https://technically.dev/universe/cloud) infrastructure 的基础，以及在 AWS console 中惹出麻烦究竟有多容易。

## 老派做法：变得无法治理

如今，你常见的 application 都 runs 在由 AWS 和 Azure 这样的 cloud service providers 所 hosted 的 infrastructure 上。大多数 applications 需要一个 database 来 store 和 retrieve data，一个 web [server](https://technically.dev/universe/server) 来 host 你点来点去的 [web app](https://technically.dev/universe/web-app)，另一个 server 来 host [API](https://technically.dev/universe/api)，以及一长串其他东西，例如 file storage、search indexes、network load balancers 等等。如此繁多的 infrastructure 需求，正是 AWS 生意做得这么大的原因；他们的客户需要的东西实在很多。

你需要一个 database？没问题，我给你建一个 database。在 AWS 上，spin up 一个 database 就是这个样子。

![](<media/268f1677e1a66499414e2237a5ca10f3788f264e-1278x1406.png>)

我们需要的其他 server types 也有类似的 menus，还有更多 menus，用来确保它们能通过 network 彼此 talk，并且 securely open to the internet，好让你的 users 能够……使用它们。这些 menus 之所以存在，是因为 infrastructure 本质上是 **infinitely configurable** 的。之所以有这么多 knobs 和 buttons，只是因为每个客户的需求都有些不同。于是，你最终面对的就是这样的 screen。

如果你的 application requirements 从不 change——你从不需要 handle 更多 traffic，从不 add 更多 features，也从不需要 fix bugs 或 patch security vulnerabilities——这套 system 就运作得相当好。我的那个[能 predicts 芝加哥火车延误会持续多久的 app](https://chicaghost.app/)，用的正是这种方法！我逐个点击 menus，拿到所需的 infra，之后就再也没碰过它。

但现实中的 applications 与我的火车延误 app 相比，（至少）有两个关键区别。

**它们会 evolve**。新的 features、growth 和 software updates 都要求对 infrastructure 进行 changes。我最近聊过的一家 series C 公司说，他们的 infrastructure _每周_大约要做五次 changes。

**参与的人很多**。不同 teams 需要在不同时间做 infrastructure changes。我聊过的那家公司，其八个 engineering teams _各自_都有一名 infra team member。

如果这个 infra team 要为 8 个不同 teams，每周 5 次 log into AWS console，来 create、change 和 maintain infrastructure，就会有一些环节严重出问题。而且我们都知道，infra layer 一旦出问题，就会发生非常、非常糟糕的事。如果你坚持使用 click-driven infra management，以下就是你可以预见的情况：

**Collisions 与混乱**：如果没有一个 centralized 且 auditable 的地方来做 infra decisions，人们就会彼此妨碍。对一个 team 而言可能只是例行的 database version bump，却可能 break 另一个 team 的 features 中的 core functionality。你无从判断某些 configurations depend on 什么，也没有什么能阻止两名 engineers 各自进去做出对_自己_的 team 而言 optimal 的 changes，却让_另一个_ team 付出代价。

**Quality 问题**：在 application code 中，[pull request](https://technically.dev/universe/pull-request) 是一项 change 的正式 proposal，几乎总要经过 review 和 approval 才能 [merging](https://technically.dev/universe/merging) 进去。通过 console 进行 Provisioning infrastructure 缺乏任何 review process，因此糟糕的 configs 可能悄悄混进来，直接进入 [production](https://technically.dev/universe/production)。你距离灾难只有一次 click。考虑到这一 layer 上的错误可能有多危险，这实在很反常。

**Cost drift:** 人们往往会迫不及待地 create 自己需要的 infrastructure，却懒得 tear down 不再需要的 infrastructure（向我那个早已闲置的 Google Cloud API server 致意，我每个月还在为它付 53 cents，爱你哟）。如果没有一套 system 来 track 究竟需要什么，resources 就容易 accumulate，而这都要花钱。

**Unrecoverable disasters（无法恢复的灾难）:** 当事情真的出了问题——而且迟早会出问题——click-driven infra 缺乏一种 coherent 的方式，让你沿着已经做过的 changes 一步步退回去，return to a stable state。如果运气好，会有人写下了 plan，并记下了自己做过什么。但让我问问你。你觉得自己运气好吗？

这里的重点是，在那些老日子里（对某些公司来说也是今天），infrastructure 缺乏 **governance**。也就是说，没有一个 central system，能以 cost-efficient 的方式来 review 和 approve 提议的 changes、implement 这些 changes、observe 它们，并在需要时 roll them back。为 solve 这个 problem，infrastructure engineers 向他们所服务的那些主人借鉴了方法：coders。

## 新式做法：Infrastructure as Code

上述问题并非 infrastructure 所独有；只是对 infrastructure teams 而言，它们格外令人 _painful_。同样的 governance 需求，包括 centralized management、observability、deployment 和 rollbacks，也存在于普通的老式“code’中，而且比 cloud infrastructure 的 management 早了几十年。

当多名 engineers 在同一套 shared code 上工作时，事情就会变得 complex。因此，write code 的人需要在这些 code 进入 production 之前，对其 changes 进行 review 和 approve。他们还需要了解 change history，并在出问题时 roll back。他们通过发明和使用 Git 做到了这一点；Git 让 users 能够在 text files 中对 code 进行 collaborate 和 govern。而且这确实行得通！Git 当然也有自己的问题，但它已经成为 engineers 共同处理 code 的事实标准方式，而世界依然安然无恙。

很好，很简单。那么我们对 infrastructure 也照着做不就行了，对吧？

问题在于，infrastructure _并不是_你 write 的 code；它是**现实世界中**的东西，位于 data centers。它是实实在在的 physical items。Git 只能处理 text、处理 code。这下没路可走了，对吧？

不对。根本性的转变，是开始将 **infrastructure _视为_ code**。通过将 infrastructure requirements 确立于 text files 中，你让 infrastructure 变得 tangible、unambiguous，并且成为多人可以共同 collaborate 的对象。

## Terraform 登场

IAC 存在的时间远比它流行的时间长。在最纯粹的形式下，IAC 可以是一个用 command-line commands 来 spins up servers 的 [script](https://technically.dev/universe/script)。不过，HashiCorp 于 2014 年创建的 Terraform，才真正发明了 modern IAC；凭借 strong community support 和 cloud-agnostic approach（它可用于 AWS、GCP 和 Azure），它至今仍是最受欢迎的 framework。

它的核心想法很简单：如果你可以在一个 text file 中 describe 你的 application 所需的全部 infrastructure，再让一个 tool 去将其变成现实，会怎么样？

具体就是这样。假设你仍然需要 AWS 上的那个 Postgres database。你不再逐个点击 console 中的菜单，而是 write 以下内容：

```
resource "aws_db_instance" "my_database" {

  engine = "postgres"
  engine_version = "15.4"
  instance_class = "db.t3.micro"
  allocated_storage = 20
  db_name = "my_app_db"
  username = "admin"
  password = var.db_password

}
```

就这样。这就是你的 database。你打开 [terminal](https://technically.dev/universe/terminal)，run terraform apply，Terraform 就会与 AWS 通信，几分钟后，你就有了一个 running Postgres instance。需要 bump engine version？你在 file 中将 `15.4` change 为 `16.2`，再次 run apply，Terraform 就会弄清楚哪些内容需要 change，并将其 changes。

这里有三个 layers 需要理解。

**Terraform 本身**就是 framework。它是那个 reads 你的 `.tf` files、弄清楚当前存在哪些 infrastructure、将其与你所 described 的内容进行 compares，并制定 plan 来 reconcile 两者的 engine。它本身并不了解 AWS、Google Cloud 或 Azure；它只知道如何理解现实的 state，并 orchestrate changes。

**Terraform Providers** 是教 Terraform 如何与特定 platforms 通信的 plugins。AWS maintains AWS provider。Google maintains Google provider。当你 write `resource "aws_db_instance"` 时，AWS provider 才是真正知道如何 call AWS API 并 create 那个 database 的部分。

**Terraform code 本身**由 infrastructure engineers（或 DevOps engineers，或 platform engineers，取决于当时是哪一年，以及你的公司如何看待 titles）来 written。他们 write `.tf` files，将其 commit 到 git，open pull requests，获得 reviews，然后 merge。就像 application code 一样。`.tf` file 一旦被 merged，就可以由某个人来 apply，不过更常见的是由 CI/CD 中的 GitHub action 来完成。

这种 setup 解决了我们上面讨论过的若干问题：

**Collisions** 会消失，因为 infrastructure changes 如今要经过 pull requests，仔细 specify 哪些东西 depends on 哪些东西。当 Team X 想要 bump database version 时，那会成为 file 中的一个 diff，Team Y 可以在它 goes live 之前看到、review 并 flag 它。

**Quality** 会提高，因为 changes 会得到 reviewed。senior engineer 可以查看 proposed config，并在它接触 production 之前说：“嘿，你让这个 database 对 public internet open 了。”

**Cost drift** 变得更容易 manage，因为你的 .tf files 就是 source of truth。如果某个 resource 没有在 code 中被 defined，它就不应该存在。Teams 可以 audit 已 declared 的内容，将其与 running 的内容进行 compare，并 kill 那些没人要求的东西。（我那个花费 53-cent 的 Google Cloud server 可过不了这一关。）在 highly automated 的公司里，Terraform 不仅会 flag 它不认识的 infrastructure，还真的会替你 destroy 它。

**Rollback** 变得可行，因为你在 Git 中拥有 version history。如果上一次 apply 后出了问题，你可以准确看到哪些内容 changed，revert 那个 commit，然后再次 apply。

人们特别喜欢 Terraform 的一点是，**它是 declarative 的**。你 describe 你想要的 end state，而不是达到它所需的 steps。你说“我想要一个具有这些 properties 的 database”，Terraform 就会弄清楚这意味着 creating 一个、modifying 一个，还是 destroying 后再 recreating 一个。一个 file 统管一切。如果它不在 `.tf` file 中，它就不应该存在。

说到这里，我其实有点不够坦诚。海量的 options 菜单和点击，并不是在 cloud providers 中处理 infrastructure 的唯一方式。它们也提供 APIs、CLIs，甚至有自己的 cloud-specific IaC tools，比如 AWS 的 CloudFormation。但这些会将你 lock 到单一 provider 的 ecosystem 和 syntax 中。Terraform 在设计之初就力求覆盖广泛，为你提供一种适用于所有这些平台的 declarative language，以及一种让 community 能够将其 extend 到几乎任何 API-driven service 的 plugin model。

# 万事万物，处处皆入 code

到目前为止，我们一直在讨论真正的、“大写 I”的 infrastructure：databases、servers、networks。但事实证明，engineers 很喜欢 Terraform 为他们提供的 declarative、centralized governance。越来越多的公司正在 shipping Terraform providers，让 engineers 能够通过 Terraform 对 app 中的_任何东西_进行 manage declaratively，而不只是 servers。

warehouse 中的 Database tables 就是一个例子。通常，你可能会看到 infra engineer 用 Terraform 来 create 一个 database，却让 data engineers 通过 connecting directly 到 database，并在 [SQL](https://technically.dev/universe/sql) 中 running “create table order…”来 create tables。这种方式可行，但同样要承受 ungovernable 带来的全部后果。通过让 data team 使用 Terraform，最接近 data 的人可以在 code 中确立并 evolve table definitions，让 warehouse 保持井井有条。

Terraform 的 utility 还有一个非常有意思的演变，涉及 **permissions**。Permissions——哪些 engineers 对哪些 infrastructure resources 拥有什么类型的 access——出了名地处于 ungoverned 状态。人们急需 permissions 时，就会在 Slack 上找最容易办成这事的人，索要公司大范围 data 的 admin access。他们在不再需要 permissions 时，也很少放弃它们；而一个想弄清楚谁对什么拥有 access 的 admin，则有得受了。你肯定猜不到我接下来要说什么，但在 Terraform 中 managing permissions，确实能带来更 orderly、auditable 和 safe 的 operating model。

当然，通过 Terraform 来 managing infrastructure 和其他 application objects，也有一些缺点。

**Centralization 可能 kill local velocity。** 如果你过去能够在 SQL 中 create database tables，而现在有人告诉你，必须请 infra team 来 make 一个 .tf PR，那就会拖慢你的速度，而且很烦人。归根结底，使用 IAC 的好处是一种更 global 的好处，会在公司层面慢慢积累；因此，对于较小的 application objects 来说，它可能显得 heavy。

最好的 system 会在重要的地方 centralized（databases、k8s clusters），在不那么重要的地方 delegated（你应该能够 create 和 manage 自己的 GitHub repos，因为它们出问题的潜在影响很小）。介于两者之间的部分，才是需要认真斟酌的地方。

**你必须学习 Terraform。** 如果你的 org 很开明，允许你通过 Terraform 来 manage 自己的 domain resources，你仍然需要学习一种新的 language：[Hashicorp Configuration Language](https://developer.hashicorp.com/terraform/language/syntax/configuration)（HCL）。同样，从整体和长远来看，这是件好事，但短期内确实有点烦人。而且，取决于你之前使用的是什么，你可能还得学习 git。Pulumi 是一家 series C startup，正在这方面取得进展，让 engineers 可以用几乎任何 language 来 write infrastructure specs；不过，如果它想与 Terraform 直接竞争，还有一些差距需要弥补。

# 别怕这把刀

我在 [Prefect](https://www.prefect.io/) 为我们的 search functionality 做 PM’d 工作时，正值 AI-coding tools 真正兴起之前。我们为此组建了一支相当典型的 eng team：一名 backend engineer、一名 front-end engineer，以及一名 platform team 成员；他严格来说不在这个 squad 中，但我们有 infrastructure-related requests 时都会找他。早期，我们发现需要 spin up 一些 search infrastructure，便告诉了我们那位 platform 同事。随后大约一个月里，我们一边 built 这个 feature，他一边用约 20% 的时间 setting up Elasticsearch。毕竟，application code 是整个过程中进展最慢的部分；他还有几周时间，才真正需要上心。

AI 正在 changing 工作场所中 infrastructure、platform teams 和 Terraform 的 role。如果我们今天 built 同一个 feature，front end 和 back end 几天内就能完成，甚至可能只需几个小时，而 bottleneck 就会转移到 infra team。这正在每一家认真 adopting AI programming tools 的公司发生。

我觉得，在不久的将来，这件事可能有几种发展方式。

**Hire 更多 platform engineers**。当某些 capabilities 成为 bottleneck 时，这是默认的答案。有人推测 infra 会是 [最后四种工作](https://www.latent.space/p/ainews-the-last-4-jobs-in-tech)之一，在我看来，这说得通。

**让 AI write Terraform**。这会 close 那个 productivity gap，而且说到底，它不就是 code 吗？这种情况很可能会在一定程度上发生，但它也很危险（你知道这把刀很锋利吗？？）。如果 platform teams 这样做，就必须配备适当的 guardrails 和 review steps。

<strong>进一步的 job collapse（或者说，DevOps 的 democratization）。</strong>我们已经看到，AI 将 product manager 和 engineer 这两种 jobs collapse 为一体。对于头衔为 Product managers 的人，人们越来越期望他们能够 vibe code MVPs，并直接 contribute 到 codebases；而对于 engineers，人们则期望他们通过 prompt 让 LLMs 生成 Product Requirement Documents。我认为，我们会继续看到 LLMs 让敏锐的 engineers 得以吞并昔日邻居的领地。随着这一 evolution，engineers 不仅要负责自己的 application code，还要负责 infrastructure 及相关的 .tf code。Platform teams 将转向更高层次的 strategic 和 enabling role，而不再直接 authoring 所有 `.tf` code。

随着 AI 将超乎我们以往想象的大量 code 涌入 production，坚实的基础比以往任何时候都更重要。DevOps 依然令人害怕。在 Terraform 出现之前，它就令人害怕；只要 infrastructure 上的失误仍会造成深重伤害，它就依然会令人害怕。但如今，我们有了 **governance**，能帮助我们避开往日那些最可怕的噩梦。