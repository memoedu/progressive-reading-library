# 2026 年 vibe coding tool comparison（工具比较）

对 Replit、v0、Lovable 和 Bolt 进行 Comparing，通过一场比试，决定谁将成为 Vandalay Industries 首选的 vibe coding tool。

2026 年快到了，你（大概）已经不需要 software engineer 来 build 梦想中的 app 了。我 tested 了 4 款最受欢迎的 vibe coding tools，看看哪一款最好。长话短说：

-   **Replit** 最为 feature rich、考虑最周全，也最 powerful
-   如果你已经是 developer，而且想要 technical interface，那么 **v0** 是最好的选择
-   **Lovable** 和 **Bolt** 基本上客观而言都比另外两款差

最重要的是，我认为，**vibe coding 中最初的 app building phase 在各款 tools 之间已经很大程度上 commoditized**，而某个 platform 是否比另一个更合适，主要取决于 pricing models 和 [integrations](https://technically.dev/universe/integration)。

在这篇文章中，我会逐一介绍自己使用这些 tools 的经历，内容包括：

-   它们如何 work，以及重要的 differentiating features
-   Pricing、[tokens](https://technically.dev/ai-reference/token)，以及使用 free plan 能做到什么程度（其中 2/4 我付了费）
-   它们在 fixing bugs 方面表现有多好（或多差）

整个过程中，我会使用一组非常严肃、非常真实的 prompts。作为 Vandelay Industries 的所有者兼 CEO Art Vandelay，我的团队需要一个 internal dashboard，来处理向美国 importing 和 exporting potato chips 的业务。

![](<media/5d72fd17a208b24b7b764b0e5196dec0b95f9c39-2048x1575.png>)

我给每款 tool 的起始 prompt 如下：

> _我是 Vandelay Industries 的 CEO，这是一家处理向美国 importing 和 exporting potato chips 业务的 global firm。我需要 build 一个 app，用于 managing 我公司的 internal operations。这个 app 应该有 3 个主要 views：_

> _1) 一个涵盖我们所有 potato chips shipments 的 inventory manager / CRM。这应该是一个由 [database](https://technically.dev/universe/database) 支持的 table view，其中的 columns 应包括每笔 shipment 的 potato chip brand、size、monetary value，以及收货人和 being shipped to 的地点等信息_

> _2) 关于我们 shipments 的 [Analytics](https://technically.dev/universe/analytics) 和 charts：top shippers、top brands、本月的 volume，诸如此类_

> _3) 一张显示当前 shipments 及其所在位置的 map_

之后，我 inspected 了每个 app，逐一检查每个 bug，并通过 prompting 让 model 去 fix 它。

## Replit（工具）

在我 tested 的所有 tools 中，Replit 最为 feature rich，感觉考虑得最周全，总体上 created 了最好、最 polished 的 finished app。但它耗时也远远最长，经常让自己陷入 doop loops，把 tokens 浪费在毫无意义、也不起作用的 testing 上，而且不付费就没法 publish 你的 app。

### Replit stat sheet（概况表）

![](<media/bd2bf3d47b659f36202e2d93ca3f80621da31404-1264x366.jpg>)

### 最初的 prompting 和 planning

当你 prompt Replit Agent 时，它会先 generating 一个 plan。在大多数 vibe coding tools 中，你要么可以开启 planning mode，要么 tool 会自动 defaults 到这个 mode。

![](<media/6aba717681d9860bedfe1362358205687b53e3af-1442x994.png>)

在我评估过的 vibe coding tools 中，另一个独特的 feature 是，Replit 在 building 任何东西之前给了我这样一个选择：

![](<media/88a835723f772dc683d37af5a767f3288c7b8587-1310x612.png>)

这就引出了我的第一个主要观点：尽管 Replit building 的 UI 与我试用的其他 vibe coding tools 基本相同，它却花了很长时间才 build 出来：大约 15 分钟。我的感觉是，其中很多时间都浪费在 model 犯迷糊、adding 然后又 removing 一些东西，以及不必要的 testing 上了。

![](<media/aaf299626cabbc56de8bb4bc9b619529da98b38a-906x480.png>)

看着一个 model 从零开始 create 一个 codebase，实在令人恍惚；它和人类相似得有些诡异，试试这个、遇到 errors，然后 fixing 那些 errors，再把整个过程重新来一遍。

### Pricing structure（定价结构）

app build 接近结束时，我碰到了付费门槛：

![](<media/8b7be741ede57c51635232505b6163eaba748e7d-914x664.png>)

Replit 的 pricing 并不是 credit based，而是根据 prompt 花了多长时间才 resolve，来 calculates 每个 prompt 的 cost。对于每个 prompt，你都会得到一份明细，列出它耗时多久、执行了多少 actions，以及你的 agent usage 最终 cost 多少。

![](<media/ca6e714ce9c26691108a115d0ec1f1e7c0d35b2f-896x362.png>)

这里你会注意到，我的 costs 中有 75% 花在了一项叫作“Automated UI Testing”的东西上——这绝对是 Replit 最差的 features 之一，不幸的是，它还是 enabled by default 的。它基本上是在尝试用某种 emulated browser 来 automatically test 你的 app：

![](<media/947cb9ff1505723c88ec1f0b966457ffb6001f19-908x900.png>)

问题在于，它实际上不怎么管用，花费的时间比你真正用于 app building 的 prompts 多出 orders of magnitude，最终还会在你根本不需要 testing 的 phases 让你额外花钱。而且它是 enabled by default 的，这实在不应该。

总体而言，这个 app 的最初 build 花了大约 $6，之后较小的 bug fixes 通常是 $0.50 或更少。

### 最终的 app

总之，最终的 app 是这个样子的：

![](<media/983cf2def8ead99057ad48e4db0799596acbac83-2048x1318.png>)

尽管我实际上没有为这个 page 指定多少 functionality，Replit 还是足够聪明，替我 add 了很多：sortable columns、add 一笔新 shipment 的能力、edit 和 delete 一笔 shipment 的能力，等等。

这个 app 起初没有任何 data，所以我需要 prompt Replit，让它制作一个 fake dataset，而它做得不错：

> _这个 app 没有 data。你能 generate 一个 potato chip shipments 的 mock dataset，使其 matches 这个 database 的 [schema](https://technically.dev/universe/schema) 吗？_

最初的 app 相当不错，但有一些 bugs 需要 fixing。例如，“destination” column 的 sorting 不起作用，所以我 prompted 这个 model 去 fix 它，而它第一次就正确完成了。

### Integrations（集成）

正如我上面所说，我认为（而且你也会看到），vibe coding 中最初的 app building phase 在各款 tools 之间已经很大程度上 commoditized。让我觉得 Replit 体验不错的，是其他那些东西。例如，它们用于 editing 这个 database 中 data 的 UI：

![](<media/cafdc286e7fa40621d24d97f90cfef4980b5417f-2048x1390.png>)

Replit UI 是通过不同的 **tabs** 来 built modularly 的。第一个 tab 中有 app 的 preview，而当你 open 一个新的 tab 时，你可以从各种各样的“features”中选择——姑且这么称呼吧：

![](<media/ea44b554acad8eaf75b20406bd29bf2aee2148b7-1566x1766.png>)

据我所知，这远远是 vibe coding tool 中最 comprehensive 的一套 features；但与此同时，对于典型的 end user 来说，它可能有些大材小用，也太 technical 了。

### Publishing 和 deployment（发布与部署）

Replit 像 [cloud](https://technically.dev/universe/cloud) provider 一样为 publishing 定价，而且 [deployment](https://technically.dev/universe/deploy) 没有免费的选项。要 publish，你需要选择 cloud 中的 machine configuration，以及是否需要 autoscaling 等等。还是那句话，对于典型的 non-developer，我不确定他们能否准确判断自己需要多少 [CPUs](http://technically.dev/universe/cpu-processor)，以及多少 GBs 的 [RAM](http://technically.dev/ram-memory)。

![](<media/e13637724d6cff4e3114585df4a5e87d98a0e9db-1176x654.png>)

如果非要把 Replit Agent 拟人化，它就像你那个古怪的 engineer 朋友，整晚忙得乱七八糟，为了 build 出东西东折腾西折腾，但不知怎么的，最终的 product 居然真的很棒。

## v0

我认为，如果你确实会 code，那么 v0 就是最好的 vibe coding tool。它试图在 ease of use 与 customization 之间取得一种很不一样的平衡，而且明显偏向后者。在这些 tools 中，它还拥有最顺畅、最快、最容易上手的 publishing / deployment flow。它出自 Vercel 团队，所以这一点丝毫不让我意外。

### v0 stat sheet（v0 概况表）

![](<media/bb572026af2cf1b0e670d88bb3fc938ed2a4d64a-1268x360.jpg>)

### 最初的 prompting 与 planning

与 Lovable 一样，我给出那条招牌式的 Vandelay Industries prompt 后，v0 就立即开干了。它唯一问我的，就是是否想与 Supabase 进行 integrate，Supabase 是它们的 default database provider（我回答说，是的，当然了，亲爱的）。稍后我会进一步聊聊这个 Supabase integration，以及为什么相比 Lovable 和 Replit 的做法，你可能更喜欢这种方式。

![](<media/e06a9d3ed25c607daf101bfb7530a9f92bd046df-1444x842.png>)

Supabase install 过程出现了一个小插曲：我完成 signup 后，model 并没有自动继续，而是需要我从 dropdown 中重新 select 刚刚 created 的 database。

v0 用了大约 4 分钟 built 整个 app，而且与 Replit 一样，它很聪明地领会到，应该 build 能够 add、edit 和 remove shipments 的功能。我在 analytics page 的 charts 上遇到了一些 overflow issues，经过几次 prompts 后，model 才终于能够 fix 它。

虽然一开始它没有自动使用这个功能，但 v0 _确实_有 **planning mode**，你也可以在 prompt 中明确告诉 v0 要 plan。否则，这个 feature 就藏在 prompt box 的某个 toggles 中：

![](<media/5d4ac4971c88282f5ac7bb75d5a12830fe15ea77-502x438.png>)

### Pricing structure（定价结构）

v0 的 [pricing](https://v0.app/pricing) 相当直截了当——有一个 free plan，每月提供 $5 的 credits；一个 $20/mo 的 premium plan，每月提供 $20 的 credits；一个 $30/user/mo 的 team plan，每月提供 $30 的 credits；再往上还有 business 和 enterprise plans，采用不同的 credit schemes。除了 monthly plan 提供的额度，你还可以额外购买任意数量的 credits。

Building 我的 app 加上之后的 fixes，一共用了 <2 credits，所以我得以免费 build 整个 app。

### 最终的 app

最终的 app 看起来与其他几个很像，只不过 navigation 位于顶部而不是侧边，而且 emoji 的使用方式有些古怪。

![](<media/dd6560e2b8f5d4eb860a6dc09993663facd18e71-2048x1432.png>)

v0 还 added 了 sample data，不需要我专门 prompt 它。

### Integrations（集成）

我前面提到过，v0 没有 built-in database，而是 defaults to 一个 Supabase integration，需要你在那里 create 一个 external account。虽然只是多几次 clicks，但你确实需要为 Supabase database 选择一个 configuration（既有 free，也有 paid options）。

乍看之下，你可能会认为 Replit 和 Lovable 的做法——building a database natively——就是更简单、更好。但这并不完全正确。正如我在开头所说，v0 是 engineer-leaning 的，相比纯粹的 ease of use，它更优先考虑 flexibility 和 customization。能够 _choose_ 自己想用哪个 database——既包括 database 本身，也包括这个 database 的 power、size 和 configuration——对很多人来说都很重要（比如我本人）。

所以，如果你想用一个不同的 database——比如 Neon、Redis，甚至 Vercel 的 Blob storage，它们都有 native integrations，让你只需几次 clicks 就能做到。v0 还为 Grok（以及与之无关的 Groq）、fal、Stripe 等其他东西提供只需几次 clicks 的 [integrations](https://vercel.com/changelog/vercel-marketplace-integrations-now-available-in-v0)。

![](<media/fc728385afda66a9c75f447b7cbe02ba2cd8fbf0-914x1722.png>)

### Publishing 与 deployment

这也是 v0 表现出色的一个方面。Vercel 凭借让 deploy 你的 app 变得尽可能简单而打响名声，而你在 v0 中得到的正是这种体验。

![](<media/e25f1cdadad7ab8fe7cf4f85b3b331e9a5da6e80-876x756.png>)

当你 click publish 时，你的 v0 app 会自动成为一个完整的 Vercel project；你会获得所有那些手动 built app 时也能获得的 advanced features，例如 automatic deploys、detailed logging、analytics 等。

![](<media/2c957e07862a92de99c3a70e91cf18887e6885a7-2048x1151.png>)

## Lovable

相比 Replit，Lovable 顺畅得多，initial build 更快，也更容易使用；我还得以免费 create 整个 app，并对它进行 iterate。但最终成品明显不够精致，存在很显眼的 security issues（完全是 Lovable 的错），而且整个 platform 给人的感觉，远不如我测试过的其他几个那么……成熟？……

### Lovable stat sheet（Lovable 概况表）

![](<media/e7386b5fb19ef61c44231d9a87cd6e531c387023-1270x362.jpg>)

### 最初的 prompting 与 planning

与 Replit 一样，我要求 Lovable 为 Vandelay Industries build 一个 dashboard。不同于 Replit，它几乎什么都没问就直接开始干了，没有问我的偏好，没有 planning，也没有别的什么。它唯一反过来问我的，就是是否想使用 Lovable Cloud，这是它们的 out of the box [backend](https://technically.dev/universe/backend)（我说想）：

![](<media/0d40096268a27df72c90caa3525b8edb10e851c6-1028x1074.png>)

Lovable 将它们所有的 backend services——database、[authentication](https://technically.dev/universe/authentication) 和 models——都包装成一个名为“Cloud”的产品；而在 Replit 中，这些每一个都是单独的 add-on，被当作独立产品。

几分钟内，我就有了自己的 app，但这个 V1 远不如 Replit 的精致。一个显眼的例子是：Lovable 给 sidebar 用错了 font color，导致根本看不清该如何在 shipments panel、analytics panel 和 map panel 之间 navigate。

![](<media/06023aa246220112ccd2cdb5feeb7ecc16cd2472-500x500.png>)

*也许分析数据会显示，根本没人点过其余标签页。*

我让 Lovable fix 它，一共用了两次 prompts：第一次，它以为自己已经 fixed，但其实没有。第二次 prompt 时，它陷入了某种 doom loop，导致我不得不 reload 这个 page，再重新开始这次 prompt。另外，Lovable generated 的那个“map”，按照我能想到的大多数 definitions，都不能算是一个 map：

![](<media/63c41894f7d8d3ade8feca9e6cfa2467f112913f-1940x1738.png>)

我觉得 Lovable 就是带着 guardrails 的 vibe coding。它是一个明显 _simpler_ 的 platform，更多事情会替你处理好，提供给你的细节更少，整体感觉也更_柔软舒适_，更_像托儿所_。如果你要 building 的东西很 simple，这倒不错；但如果你更 technical，或者有更 complex 的需求，就没那么好了。

### Pricing structure（定价结构）

我得以免费 build 整个 app，这很好……但研究 Lovable 实际的 pricing 后，我的问题反而比答案还多。看看它们最便宜的 Pro Plan：

![](<media/c93d4737973b57e1e20997b05c6d6dc94751632d-598x1520.png>)

首先，你每月有 100 credits。但随后，你每天还会得到 5 credits，最多能累积到 150/month；可这包含了每月那 100 吗？然后，Cloud，也就是它们的 backend package，又有一套完全不同的 billing system，每月提供最高 $25 的“usage”（不是 credits？）。_但是_，这个 usage 优惠只持续到 2025 年底，之后就会变成……别的什么。Credits 也可以 roll over，但只能按你的 plan 周期来，所以如果你按月订阅，它们就只能 roll over 1 个月。

那么，一个 credit 到底_是_什么？嗯，这完全要看情况。Lovable 的 pricing page 说有两种 modes——**default** 和 **chat**——每种消耗 credits 的方式都不同。但等等，截至 2025 年 7 月，**agent** 现在才是 default mode，它取代了 **legacy** mode。现在已经有 4 种不同的 modes 了，你还跟得上吗？

![](<media/9da70de24e464484c2fba99fdd497058378199f2-1894x1274.png>)

这帮 pricing 团队的人抽了什么，我也想来点。

### 最终的 app（Final app）

最终的 app 看起来和其他所有 vibe coding tools 做出来的都很相似。简直像是它们底层用的都是同样的 models……

![](<media/61ba425e31f29e48b0c18dccb5d5afef29356eb4-2048x1447.png>)

与 Replit 不同，Lovable _并没有_在我明确要求的内容之外，自行想到任何 features。所以在这个 shipments page 上，根本没办法 edit、add 或 remove data。

![](<media/4efc8db7a6f7f53a3f8457ead9df048a6de540b7-2048x1451.png>)

这些 analytics 算不上有用，不过话说回来，所有这些 data 都是 fake……说到这里，Lovable 是我用过的第一个会 _automatically_ generated 一个 fake dataset 来 populate 这个 app 的 vibe coding tool。我觉得这相当救场，不用再去 prompt 这个 model 做这件事，确实很好。

### 集成（Integrations）

就像我之前提到的，Lovable 把你通常会需要的所有 backend 部件 bundles 成一个它们称为 Cloud 的 product。Cloud 有自己的 pricing 和 usage mechanism，与实际进行 vibe coding 时使用的 credits system 不同。另外还有一个“[native Supabase integration](https://docs.lovable.dev/integrations/supabase)”，但它与 Lovable 自己的 Lovable Cloud 有什么关系，并不清楚。而且，也许只有我自己对此感到失望：它没有像 Replit 那样流畅的 UI，可以用来 editing 这个 database 中的 data。

此外还有许多其他 integrations：它们有 [Stripe](https://docs.lovable.dev/integrations/stripe)、[GitHub](https://docs.lovable.dev/integrations/github) 等等。对于不同的 vibe coding tools，“Integration”的含义并不一样。这就要说到 Lovable 的 **security advisor** 了。这个东西——毫无疑问，是一次勇敢的尝试——会尝试 scan 你的 app，并告诉你它是否存在任何 vulnerabilities。而且它实际用起来还挺不错。例如，它 scanned 了我的 app，并指出我的 database——没错，就是我信任 Lovable、让它帮我 set up 的那个——完全没有任何 security measures，任何 hacker 都能 log in 并乱动我的 data：

![](<media/a7211437d5c63371d199ddaa58bee9414a72306a-2048x1258.png>)

一方面，这很好，因为大多数进行 vibe coding 的 non-technical 人根本不知道这是个问题。另一方面，这又不好，因为最初 BUILT 这个 APP 的就是 LOVABLE 自己。 如果这个 model 知道 database 没有任何 protections 是不好的，那它为什么没有在第一次就正确地 build 这个 app 呢？？？？

![](<media/060f1bde4813ebb9d65540d34e92f4632fdbf97e-750x500.png>)

### 发布与部署（Publishing and deployment）

对你的 Lovable app 进行 Publishing 本身并不会 consume 任何 credits，所以，如果你和我一样，能够免费 build 整个 app，那你也可以把它 publish 给全世界。

## Bolt

Bolt 大致处在 Replit 和 Lovable 之间。它遵循“先 plan，后 build”的理念（和 Replit 一样），但不太擅长遵循自己的 plans。Pricing 是 token based 的，而且非常不透明，让人困惑。总体来说，感觉它们的 model 还算擅长完成你要求的事情，但随后又会 create 某种你并不想要的 side effect。

### Bolt 概况表（stat sheet）

![](<media/b25196f517fb55bc73398603d6b468eb72dbc8b4-1266x362.jpg>)

### 最初的 prompting 与 planning（Initial prompting and planning）

网站上的 Bolt prompt box 有一个“plan” toggle，可以让 model 先 plan 你的 app，然后由你 review 那个 plan，而不是直接进入 implementation。对于较大的 builds，我强烈建议始终采用某种 planning；不管是什么原因，models 在采用这样的 two step process 时，表现都会好得多。

![](<media/ad0a6c895e29b234eeaa19be43bdce3623dff2cf-1412x642.png>)

一个 generated plan 看起来是这样的：

![](<media/d84a99704005f309c682c375cf6b639710e294e3-848x1240.png>)

这个 model 尝试为我相当模糊的 prompt 补充细节，勾勒出一份初步的 requirements document。接下来，你就可以告诉它哪些 functionality 对你重要、哪些不重要（例如，我无法 access shipment location data）。

另外还有一个用来 choosing 不同 models 的 dropdown——起初这让我挺兴奋——但随后我意识到，你……其实没得选。

![](<media/d989a77cd77ca8a4c82a3d6dafb2c43d6b98e5a5-430x358.png>)

等你对 model generated 的 plan 满意后，就可以 click 那个“为我 implement” button——不过这个 button 在我这里从来没出现过，我只能手动 prompt 这个 model 去 implement 那个 plan（行吧）。它有一个不错的专用 UI，用来展示 model 执行 plan 的进度：

![](<media/364c768c468057862e8c4327ba70041e9a1fd950-836x918.png>)

这一切听起来都很不错，本来也确实应该不错，可问题是 Bolt 实际上并没有遵循它自己的 plan。例如，在 model 制订的 plan 中，它 specified：

> _3\. Inventory Manager 与 CRM Table View_

-   _为所有 shipment fields，Build 带有 sortable columns 的 interactive data table_
-   _在 multiple columns 上 Implement search 和 filter functionality_
-   _Add pagination，以便 efficiently handling large datasets_
-   _Create modal forms，用于在带有 validation 的情况下 adding 新的 shipments_
-   _Enable inline editing，用于 updating 现有的 shipment records_
-   _Add bulk actions，以便同时 managing 多个 shipments_
-   _Include export functionality，以便将 shipment data download 为 CSV_

嗯，没错，sortable columns、一个用于 adding 新的 shipments 的 modal、inline editing，很好，很好。结果这些它一个都没 build，只给了我一个 read-only table：

![](<media/57d32deefd4f687f57d6e8f03afc138dad9c4a31-2048x1321.png>)

又经过一轮 prompting、planning 和 implementing，才 add 了那些 features。这也不是不行，但就是说，如果你要制订 plan，那就第一次执行时便照着 plan 来。

接着是 analytics dashboard，基本上完全不知所云：

![](<media/613edfaeb2a64b3aeebfbc757d00af6240cd7a47-2048x1334.png>)

对于这些莫名其妙的 charts，我都得逐个 prompt 这个 model 去 fix。然后还有 map。这个 map 可真让人头疼。

![](<media/95731ce2df84e3c7e7d220b3a361dcf19831c353-2048x1395.png>)

我真没瞎扯，为了尝试 fix 这个东西，我来来回回进行了 5 轮 prompting，最后还是放弃了，因为看起来实在没戏。

### 定价结构（Pricing structure）

Bolt 的 [pricing](https://bolt.new/pricing) 并不直观。它是本文中唯一按 tokens 收费、而不是按 credits 或某种笼统的 dollar value 收费的 vibe coding tool。支付 $25/mo，你每个月可以获得 10 Million tokens，未使用的 tokens 会 roll over 到下个月（但不能再往后）。那么，token 究竟是什么？

问得好。Bolt 的回答基本上就是：我们其实没法确切知道。

![](<media/0901c7e5eb2beb83b970e6f64371352b43ff2978-1616x394.png>)

（你很幸运，我们已经写过 tokens 是什么，以及它们如何工作）

好吧，tokens 很难解释，行。但至少，你应该很容易看到自己在 Bolt app 里的工作到底要花费多少 tokens，对吧？也不行。与本文中其他所有 vibe coding tools 不同，你根本没办法知道自己在 Bolt 中的 prompts 和 responses 要花多少钱，哪怕以 tokens 来衡量也不行。我猜，它们是指望你只管 prompt，然后时不时 check 一下自己 account 的 token balance？

### 最终的 app

经历了 planning 的混乱，以及随后为将众多 columns 进行 compress、放进能 fits on one screen 的 layout 而付出的工作后，最终的 app 看起来相当不错：

![](<media/31bc0bc73715e9d6259396e517f9c8d959902971-2048x1334.png>)

![](<media/c7fe1e811c98ffe347ef48e35326ea462a1e4485-2048x1330.png>)

### Integrations（集成）

Bolt 与 Replit 和 Lovable 一样，有 native database。它提供了一个不错的 UI，虽然有点简陋，但可以用来 viewing 和 editing 你的 database 中的 data：

![](<media/bb392baecc25bcd988f0ac25e000f230624c0189-2048x955.png>)

与 Lovable 一样，database 的 use 与 model 的 use 是 separately priced 的。而更让 pricing 显得混乱的是，database 的 priced 与 compute use 有关，因此，你能获得的 VM 的具体 size 和 compute 的 hours 取决于你使用的 plan。

除了它们的 native database（以及 authentication）之外，Bolt 的 integrations ecosystem 不如本文中的其他工具成熟——就你实际的 app 而言，基本上只有 [Stripe](https://support.bolt.new/integrations/overview)（其余都与 hosting 有关）。

### Publishing 与 deployment

你可以免费 [publish](https://support.bolt.new/cloud/hosting) 你的 Bolt app，它们会 support 最多 333k web requests；如果你 upgrade 到 $25/mo 的 plan，就能获得 1M web requests。这个数量限制真的会被 enforced 吗？我不确定。

## 哪个 vibe coding tool 将一统天下

总结一下，在我试过的 vibe coding tools 中：

-   **Replit** 最为 feature rich、考虑最周全，也最 powerful
-   如果你已经是 developer，而且想要 technical interface，那么 **v0** 最好
-   **Lovable** 和 **Bolt** 基本上客观而言都比另外两个差

如果我要从零开始一个新的 project，我会使用 Replit 或 v0，并花更多时间关注如何做好 plan，而不是直接让 model 自行去做它认为最好的事。

不同 tools 的 Pricing models 差异极大，不付费能做到什么程度，以及 deploy 完成的 app 要花多少钱（如果需要付费的话），也都很不一样。总体而言，对于像我这样 low/medium complexity 的 app，预计花费 ~$10-$15，就能得到一个不错的 finished product，而且你也已经有一些时间对它进行 iterate。