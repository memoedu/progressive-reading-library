# Okta 是做什么的？

Okta 是一家 enterprise-focused identity provider：他们负责 managing usernames、passwords 和 permissions。

## 简而言之

Okta 是一家 enterprise-focused identity provider：他们负责 managing usernames、passwords 和 permissions，让你可以专注于自己的 apps。

-   如果你曾使用“sign in with Google”来 log into 某个 app，你就已经使用过 **Single Sign On** (SSO)——一种将 identity outsource 给 third-party providers 的方式
-   当你将 SSO build 到自己的 app 中时，你会使用 Google 或 Okta 这样的 **Identity Providers** (IdPs)，来处理实际的 [authentication](https://technically.dev/universe/authentication)
-   除了 basic authentication，Okta 还帮助处理 provisioning user accounts、mobile device management 和 directory sync
-   Enterprises（规模非常大的公司）有 **tight security requirements**——它们通常不被允许与不 support SSO 的 vendors 签订合同

Okta 的 share price 自其 2017 年 IPO 以来一直 fluctuated，在 2021 年 reaching 约 $270 的 highs，随后 settling lower。随着更多 enterprises move 到 cloud apps，Okta 继续 [grow revenue 20%+ YoY](https://www.marketwatch.com/investing/stock/okta/financials)。

## Single Sign On 与 IdPs：单点登录与身份提供方

你使用的每个 app 都 requires authentication——你有一个 account，而且时不时需要证明你确实是你所声称的那个人，才能使用那个 account。最常见的 _implementing_ 方式是 username 和 password，它们 stored 在公司的 [servers](https://technically.dev/universe/server) 上。但对于任何与他人共用 Netflix account 的人来说，原因都显而易见，这种 auth method 并_不_ ideal：你需要为_你使用的每个 service_ 准备不同的 username/password，而且 passwords 非常 hackable。

换句话说，大多数 apps 都采用一种 **decentralized identity model**：

-   每个 app 都有自己的 usernames 和 passwords [database](https://technically.dev/universe/database)，而且 implemented 的方式各不相同
-   Adding 像 multi factor authentication 这样的 security features 需要 custom work

这种 model 的问题，嗯，就在于它是 decentralized——每家公司都需要重复造轮子，并且 independently implement security features。

#### ⛓️ 相关 concepts

顺带一提，这就是 [Auth0](https://auth0.com/) 这类公司赚钱的地方——它们提供 tooling，帮助公司在内部 build authentication。

**Single Sign On** 通过让公司将自己的 authentication outsource 给 Google 或 Okta 这样的 third party，solves 这个问题。当你尝试 log into New York Times 并点击“sign in with Google”时，NYT 就是在将 Google 用作 outsourced identity provider：你使用自己的 Google login 来 log in，这就证明了你确实是你所声称的那个人。将你的 username/password 与 database 中已有内容进行 checking 的整个 process 都发生在 _Google’s servers_ 上，而不是 NYT 的 servers 上。

![new york times](<media/3f85727aaeb9e26814aaf665348c5201c69473a5-1498x1550.png>)

要理解 SSO 的 basics，你需要了解 ecosystem 两端的 terminology：

-   **Service Provider** (SP)——你正在 building、需要 authentication 的 app。在我们的例子中，就是 New York Times。
-   **Identity Provider** (IdP)——你的 app 为了 outsourced authentication 而使用的 service。在我们的例子中，就是 Google（更准确地说，是 GSuite）。

当 user 尝试通过 SSO 来 log into New York Times site（我们的 SP）时，NYT site 会将其 redirects 到 Google’s servers（我们的 IdP），以进行 authenticate。如果该 user successfully signs on 到 Google，Google 就会向 NYT site 发回一条 message，说：“嘿，都没问题，让这个人进来吧。”如果这听起来很简单，那是因为它确实如此！难点在于实际 implementing 这些东西，不过谢天谢地，这还不是你的工作（至少目前不是）。

![regular auth vs](<media/e100f2059ab055dd0e4d270e0ca4b2c5d4130aa8-1688x1287.jpg>)

## Okta 实际上做什么

Okta 是一家 identity provider，所以它是其他公司将 identification outsource 给的公司之一。理解这一点最简单的方式，是从 user 的角度出发：假设今天是你在 FedEx 总部上班的第一天（FedEx 是 [Okta 的一家 customer](https://www.okta.com/video/how-fedex-delivers-zero-trust-security-at-scale/)）。FedEx 使用许多你需要 access 的 tools：用 Looker 处理 data，用 Salesforce 作为 CRM，用 Gmail 处理 email。

如果 FedEx 正在使用 SSO（它们确实在用），你就不必为每个 tool 各准备一套 username 和 password，而是拥有 **one Okta login**，用于所有这些 tools。当你 load Looker app 时，它会 prompt 你通过 Okta 来 sign in，随后你会被 redirected 到一个 Okta login screen。如果你 successfully 通过 Okta 进行 authenticate，你就会被送回 Looker，然后便可以开始使用。

我们刚才描述的这类 flow 称为 **SP-initiated**，因为你是从想要 log into 的 app（Looker，即 service provider）开始 sign in process，而不是从 identity provider（Okta）开始。但你也可以进行 **IdP-initiated** login：Okta 提供一个 portal，里面包含所有你有权 access 的 apps，你也可以从那里以 _already authenticated_ 的状态 launch app。

![Okta flow](<media/14d19fcbcece59a3ece2505293bab32e04b6ca3c-600x298.gif>)

#### 🔍 深入了解

这里困难的 engineering work，是将你的 system 与 Okta 以及 customers 想要使用的其他各种 IdPs（例如 [OneLogin](https://www.onelogin.com/)）进行 integrating。用于此目的最常见的 open source protocol 称为 [SAML](http://docs.oasis-open.org/security/saml/Post2.0/sstc-saml-tech-overview-2.0.html) (security assertion markup language)，它使用起来令人头疼，这一点是出了名的。

SSO 是 Okta 的主营业务，不过多年来，他们利用自己在 ecosystem 中的位置（作为 identity 的 central authority），build 了一套强大的 supporting feature set。和任何 enterprise-focused website 一样，要弄懂这些 features 几乎是不可能的。下面逐一解释其中几项：

### 1) Multi factor authentication：多因素认证

你已经见过足够多公开的 breaches，知道仅靠 username 和 password 并不特别 secure：通过 _multiple touch points_（发送到你手机上的 security code，或 authenticator app）进行 authentication，正变得越来越普遍。Okta 允许你要求所有 users 都这样做，并提供一个 mobile app（它在 app store 里只有 2 星！），用来 generate 2FA codes。

### 2) Directory sync（目录同步）

大型 organizations 有数百个具有不同 permission levels 的 internal user groups——engineering manager 可能拥有 databases 的 admin permissions，而 junior engineers 只能从那些 databases 中 read。Okta 允许你 build 这些 users 和 roles 的 directory，并将它们与 Github 等其他 apps 进行 sync，而且是 automatically 进行的。

### 3) Lifecycle management（生命周期管理）

User Lifecycle Management (ULM) 是随着人们加入你的 organization 而 creating 和 deleting user accounts 的 process。回到我们的 FedEx 例子，当你加入时，你的 IT Admin 将需要在 Looker、Gmail 等工具中为你 create accounts——而当你离开时，那些 accounts 需要被 deactivated，这样你就不能 access company data。Okta 提供 tooling，根据你已 configured 的 directory settings 来 automatically 完成这些操作。

#### 🔍 深入了解

open source **SCIM** protocol (system for cross-identity management) 是用于 building 这些 permissions 的“directories”以及 automating user lifecycles 的最受欢迎的选项。举个例子：如果一名员工离开你的公司，你可以 set up SCIM 和 Okta，以便 _automatically_ de-provision 他们的 accounts。

## 延伸阅读

-   For a more in depth introduction to SSO and SAML, I wrote a beginner’s guide for developers [here](https://workos.com/blog/the-developers-guide-to-sso)
-   Okta covered SCIM in a beginner’s introduction [here](https://www.okta.com/blog/2017/01/what-is-scim/), and you can find the actual spec (for the technically inclined) [here](http://www.simplecloud.info/)