# building 一个 app 中那些并非 app-building 的部分

Large customers 要求 engineers 去 build 好几个 acronyms 所代表的功能。

当你想到 software engineering 时，你会想象 developers 正在 customer facing features 上努力工作。但出人意料的是，developer 的大量时间实际上花在了**让 apps 对 large companies 而言 usable** 上，而这类公司有一份 rigorous、有时还具体得有些奇怪的 requirements 清单。如果你听说过 SSO、RBAC 或 SIEM，那就来对地方了——本文将逐一说明 developers 如何让 apps 达到 enterprise-ready，以及为什么这些看似 niche 的 features 会占用 disproportionate 的时间。

## 为 larger customers 进行 Developing applications

你未必会想到，你在 build 自己的 app 时，会因为试图将它卖给的公司的 _size_ 不同而采用显著不同的方式——但如果这样想，你就错了。Enterprises——以及如今越来越常见的，仅仅是 large startups 的公司——对于它们购买并承诺使用的 applications，有 specific、rigid 的 requirements。公司越大，customers 就越多，牵涉的利益也越大：它们要求 vendors 在 security、support 和 ease of integration 方面达到更高的 standards。

当我听到 enterprise sales 时，我的第一反应是想到戴着 Rolexes 的 IBM reps，在高尔夫球场上 selling 价值数千万美元的 multi-year contracts。

![golf sales reps](<media/b0746817a8886c4adfc02a7265b0d523d574f181-500x626.png>)

但随着我在 startups 工作的经历越来越多，我开始意识到，enterprise sales 是_大多数_ business-to-business startups 最终都会以某种方式面对的事情。“真正”的钱——recurring、yearly、multi-million dollar contracts——来自 larger companies。几乎我工作过的每家公司，甚至包括那些高度 developer-focused、community oriented 的公司，都依赖这样的 business models：大部分 revenue 来自这些“enterprise-esque” contracts。

顺便说一句，“enterprise”这个词并不一定意味着 Fortune 500 companies——甚至像 Airtable、AirBnB、Stripe 之类的 larger startups，也开始向它们的 vendors 要求这些 features。你可能在使用并且喜欢的 Tools，都把 enterprise 作为其 strategy 的一部分（至少部分如此）：

-   **Notion**（[这里](https://www.notion.so/enterprise)）
-   **Airtable**（[这里](https://www.airtable.com/enterprise)）
-   **Slack**（[这里](https://workos.com/blog/how-being-enterprise-ready-helps-slack-land-big-deals)）
-   **Dropbox**（[这里](https://workos.com/blog/how-dropbox-used-land-and-expand-to-move-upmarket-and-close-big-enterprise-customers)）

这些公司相当明显地建立了 teams、features 和 marketing motions，以迎合 enterprises。换句话说，这是大多数 B2B startups 最终都需要弄明白、并为之投入 engineering time 的事情。

我们来讲得更实际一点。作为一名 developer，如果你正在开发一个希望（最终）卖给 larger company 的 app，你就有几件主要的事情需要考虑（这里有大量 acronyms）：

-   **SSO 和 SAML**——你的 customers 如何对你的 tool 进行 log in / authenticate
-   **SCIM**——与你的 customers 的 directory data 进行 integrating，让你的 app 知道每个人是谁，以及他们应该有哪些 permissions
-   **RBAC –** 你的 app 中详细的 permissions levels（谁能在何时做什么）
-   **SIEM –** 对 users 在你的 app 中所做的一切进行 recording audit logs

我们来逐一深入看看：它们是什么，为什么公司需要它们，以及 developers 如何 build 它们。

## Authentication：SSO 和 SAML

在向 enterprise 销售时，developers 被要求 building 的第一组 features 是 [authentication](https://technically.dev/posts/how-does-authentication-work)——本质上就是 users 如何 log into 你的 app。default 是 username 和 password（这还用说），但 enterprises 经常要求一种称为 **SSO**，或 **Single Sign-On** 的东西。简而言之，SSO 让你能将自己的 [authentication](https://technically.dev/universe/authentication) _outsource_ 给 [Okta](https://technically.dev/posts/what-does-okta-do) 或 [Azure AD](https://azure.microsoft.com/en-us/products/active-directory/) 这样的 third party app。公司越大，就越不可能接受其 vendors 提供的 traditional username/password。

想象你是一家 SaaS startup 的 developer，正在为自己的 app building basic login。完成这件事的简单办法是使用 username 和 password：

-   当一个 user 进行 creates an account 时，你将其 username 和 password 进行 store，存入一个 [database](https://technically.dev/universe/database)
-   当他们想要 log in 时，你向他们 prompt，要求提供其 username 和 password
-   如果他们给你的 username 和 password 与你在 database 中保存的内容 matches，你就让他们进入
-   （当他们 reset 自己的 password 时，你在 database 中对它进行 update）

使用 username/password login 时，你是在 **providing** identification：用于 log in 的 credentials 存在于_你的_ system（即 database）中。但使用 SSO 时，你使用的是_已经存在于别处_的 credentials——最常见的是 Google、Facebook、GitHub，或面向 enterprises 的 Okta——而不是在别处再进行 collecting 和 storing。如果你见过“Log in with Google” button，那就是 SSO。identity provider——这里不妨以 Google 为例——会 provides [一系列 APIs](https://developers.google.com/identity/sign-in/web/sign-in)，让你这样的 startups 可以将它们的 accounts 用于你的 app。最受 enterprises 欢迎的 identity provider 是 [Okta](https://technically.dev/posts/what-does-okta-do)，因此当你 implementing SSO 时，它是一个重要的考虑对象。

#### 🖇 Practical Example（实际示例）

顺便说一句，这不只是 B2B 的事情。如果你最近不得不从 HBO Max 换到 Max，并使用自己的 Verizon 或 Hulu login 进行 re-authenticate，那正是 SSO 和 SAML 在发挥作用。

要将 SSO build 到你的 app 中，你需要针对你想合作的每个 identity providers，develop custom [integrations](https://technically.dev/universe/integration)。这些 integrations 大多使用一种名为 **SAML** 的 protocol 来工作，其全称是 Security Assertion [Markup Language](https://technically.dev/universe/markup-language)。它提供了一种方式，让你的 systems 能以 secure、standardized 的方式与 identity provider systems 进行 communicate。

![saml authentication flow](<media/1367b2db80d9bc50d716cbd9be0784739cdb4f2f-2048x1760.png>)

和我们将在本文中看到的其他一些 protocols 一样，SAML 相当晦涩。它 uses XML（一种相当古老的 markup language），requires 一个 dedicated [server](https://technically.dev/universe/server)，而且对于你想 support 的每个 identity provider，都必须做 custom work。这个 protocol 有多个 versions，也有不同的 commercial implementations，彼此都略有差异。

如果你不想自己 implement SSO，可以使用 third party provider，而且如今这方面的选择比过去多得多。你可能听说过 [Auth0](https://auth0.com/)，颇具讽刺意味的是，它如今归 Okta 所有。AWS 有一个名为 [Cognito](https://aws.amazon.com/cognito/) 的 service。它们同时 provide (a) identity as a service，以及 (b) 与其他 identity providers 的 integrations。如果你想找一个 purpose built tool 来为你处理 SSO，可以看看 [WorkOS](https://workos.com/)。

## Directory Sync：SCIM（目录同步）

还有一些你可能没听过的 terms：Directory Sync 和 SCIM，也就是 System for Cross Identity Management。

**Directory Sync** 其实很简单。较大的公司会 maintain 一个 internal directory——就像通讯录（或者对读者中的成年人来说，像旋转名片架）——记录谁在公司工作、属于哪个 team、email 是什么，等等。它是一个 organization 中 identity 的 single source of truth。如果你用过 Bamboo 或 Rippling，这大致是同一回事，不过是为 _programmatic access_ 而 built 的。公司 defines 自己的 users 和 groups，而 standard [API endpoints](https://technically.dev/posts/whats-an-api) 让 applications 能够使用这些 data。

回到我们那位 SaaS 公司的 developer。你的 enterprise customer 拥有的这个 directory 和你有什么关系？关系有几方面，但最主要的是 **user lifecycle management**，而且这真的很简单。有人入职，有人被解雇，有人辞职，有人换团队，也有人去世。如果你公司的每个 developer 都需要一个 GitHub account（他们确实需要），那么 IT admins 就有大量工作要做：为每个新员工 manually creating 一个 account，并在有人离职时 removing accounts。只有 10 人时还算容易，有 1,000 人时就不可能了。

![directory provider diagram](<media/adc23083cc83a658af51d3d32999d1669176c4d3-2002x842.png>)

这就是 directory 发挥作用的地方。它有一份最新的 snapshot，记录谁在职以及他们的 email 是什么：作为 app developer，你可以 **ingest** 这些 information，并据此 _automatically_ create / destroy accounts。如果有人离职，你的 app 可以收到那个 directory system 的通知，而你就可以 automatically deprovision 他们的 account。这有几方面的帮助：

-   enterprise 的 Users 会在你的 tool 中 automatically get accounts → 可能会有更多人使用它 → 长远来看，你能赚到更多钱
-   不再在 users 已经离职后仍保留他们的“ghost accounts” → 更少的 vulnerabilities 和 security risks

这些 directories 是以各种不同方式 built 和 maintained 的，这让作为 developer 的你在与它们 integrate 时颇感头疼。[open source](https://technically.dev/universe/open-source) 的 [SCIM protocol](https://en.wikipedia.org/wiki/System_for_Cross-domain_Identity_Management) 让任何人都能 create 自己的 directory server，但许多团队使用的是 managed service，比如 [Rippling](https://www.rippling.com/user-provisioning)、[Azure AD](https://azure.microsoft.com/en-us/products/active-directory/)、[GSuite Directory](https://developers.google.com/admin-sdk/directory/v1/guides)……这样的例子还有很多。作为 developer，你需要在 app 中为每一种服务 build 一个 custom integration，从中 pulls data，并在你的 tool 中 takes the appropriate actions。

和 SSO 一样，你可以使用 third party tools 来与你的 customers 的 directories 进行 integrate。[Aquera](https://www.aquera.com/identity-lifecycle-management.html) 为你提供适用于 SCIM 和其他 directory providers 的 out of the box connectors。虽然 Okta 并不 _直接_ 提供这一能力，但它让你更容易与 SCIM [endpoints](https://technically.dev/universe/endpoint) share 你的 Okta data。[WorkOS](https://workos.com/) 让你只用几行 code 就能为 app add support for Directory Sync，并且 support SCIM、Okta、Azure AD，以及其他大多数流行的 directory providers。

## Authorization：RBAC（授权）

如果 _authentication_ 是你用来确定谁应该、谁不应该拥有对 tool 的 access 的方式，那么 **authorization** 处理的就是他们进入之后应该拥有什么类型的 access 和 power。RBAC 代表 **Role Based Access Control**，它是 implementing authorization 的一种特定方式。

想想像 [Looker](https://www.looker.com/) 这样的 tool，你的 team 在其中为 [analytics](https://technically.dev/universe/analytics) creates dashboards。哪些 team members 应该拥有 _create_ 新 dashboards 的 access？哪些应该只能 _view_ dashboards？marketing team 中的人应该能够 view financial data 吗？像 Looker 这样的 Tools 拥有 authorization systems，让你的 admin 能对上述问题作出决定并 enforce 这些决定。

_Google Cloud 中的 RBAC_

![new model set](<media/df8475b1508836eac0e3b8b351a8a2570761b235-2048x1952.png>)

像 Looker 所拥有的那种 Granular access controls，是任何有一定规模的公司使用你的 app 的基本门槛。那么，你该如何 build 它呢？

大多数公司都从零开始处理。你先 building 一个关于不同 types 的 roles 的 basic data model——简单的可能只有 viewers、editors 和 admins——以及一个让 admins 能 create 和 adjust 那些 roles 的 [UI](https://technically.dev/universe/ui)。Developers 通常还会 implement _groups_ 这一 concept，这样你就不必 set 每个 user 的 individual permissions。然后，对于 app 中的每个 page，甚至每个 action，你都要 check 那个 logged in user 是否具有一个 role，允许他们 see 那个 page 或 do 那个 action。这是[大量的 custom work](https://www.osohq.com/post/why-authorization-is-hard)，而且会因你的 product 的具体形态而有很大差异。

过去几年，有不少 startups 将 RBAC products 推向市场。[Oso](https://www.osohq.com/) 是一个用于向 app adding RBAC 的 SDK，并提供一个精巧的 [cloud](https://technically.dev/universe/cloud) UI 来 manage 它。AWS 最近推出了一个叫 [Cedar](https://www.cedarpolicy.com/en) 的产品。[Zanzibar](https://research.google/pubs/pub48190/) 是 Google 的 authorization system，它并不是 open source，但你可以通过 [Authzed](https://authzed.com/) 使用基于它的 product。另见 [Warrant](https://warrant.dev/)、[Styra](https://www.styra.com/) 和 [Aserto](https://www.aserto.com/)。

## Audit logging：SIEM（审计日志记录）

CIOs 和 IT admins（其实还有任何参与 security 工作的人）都需要对他们的 teams 正在使用的 apps 拥有 full visibility：谁正在 logging in、resetting 他们的 password，以及 accessing 哪些 data。回到我们的 Looker example：每当一个 user views 一个 dashboard、runs 一个 [query](https://technically.dev/universe/query)、edits 一个 view，或进行其他任何操作，这都会被 recorded 并 stored 在 database 中。Admins 可以查看这些 data，来 audit 哪些 data 在什么时候被谁 accessed。这种关于 user activity 的 security-focused log 被称为 **audit log**。

_WorkOS 中的 Audit Logging_

![audit logs](<media/5f12a43e50aca464f249607efad974ce38a9a52b-1439x905.png>)

这些 audit logs 中的 data 确实[对你的 customers 的 IT teams 很重要](https://workos.com/blog/the-developers-guide-to-audit-logs-siem)。某些 industries（比如 finance）有特定的 regulations，要求公司在 app 中 store behavior history。但通常，事情很简单，就是仔细查看 logs，以确保正确的人拥有对正确事物的 access，并且他们没有 mistakenly seeing 或 using 不该接触的 data。

在你的 app 中 Building audit logs 并不是什么大工程，尤其是如果你[已经在 sending](https://technically.dev/posts/how-do-product-analytics-work) [_analytics_](https://technically.dev/posts/how-do-product-analytics-work) [events](https://technically.dev/posts/how-do-product-analytics-work)，通过的是像 [Segment](https://technically.dev/posts/what-does-segment-do) 这样的 tool。难点在于弄清具体细节：send 哪些 events、什么时候 send，以及 events 中的 information 应该是什么。你可能还需要在这些 events 之上 build 某种 UI，让 users 能查看、filter 和 analyze 它们。请注意，你的 users 经常会想把这些 logs export 到像 [Splunk](https://www.splunk.com/) 这样的 SIEM（Security Information and Event Management）tool 中。因此，你还需要考虑 building 与这类 tools 的 integrations，以便将 events 从你的 systems 转移到他们的 systems 中。

大多数 engineering teams 都从零开始在自己的 products 中 build audit logging。有些提供帮助的 tools（通常与 analytics bundled）已经存在一段时间了：举两个例子，就是 [Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/overview) 和 [IBM QRadar](https://www.ibm.com/qradar)，而像 [Panther](https://panther.com/) 这样较新的 startups 也正在引起关注。WorkOS 的 audit logging tools 允许你将 logs 以 in real time 的方式 send 到所有不同的 SIEM vendors，比如 Splunk（这样你就不必自己 build 那些 connectors）。

\---

SSO、SAML、RBAC 等等，是 developers 为 support enterprise customers 而最常处理的东西，但并不只有这些。看看 Slack 就知道了——你可能经常使用这个 tool，却没怎么想过“enterprise”——看看他们在自己的 [“enterprise grid” solution](https://slack.com/resources/why-use-slack/slack-enterprise-grid) 上投入了多少。这些东西正变得越来越常见，而你的 developers 很可能也正在考虑它们。