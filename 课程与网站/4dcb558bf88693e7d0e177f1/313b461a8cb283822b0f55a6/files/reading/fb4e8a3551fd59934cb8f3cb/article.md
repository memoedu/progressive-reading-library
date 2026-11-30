# authentication 如何 work？

Authentication 是 accounts、logins 和 signups 的 logistics：也就是 app 如何知道你是谁。

## TL;DR（太长不看版）

[Authentication](https://technically.dev/universe/authentication) 就是你使用的 apps 如何**知道你确实是你所声称的那个人**：可以通过 password 这样简单的东西，也可以通过 biometrics 这样复杂的东西。

-   在 web 上 Accessing 你的 apps 和 data 依赖于 identity：应该**只有你**才能看到自己的东西！
-   最流行的 authentication method 是 **username and password**，不过 **single-sign-on** 和 **magic links** 这样的 schemes 正变得越来越流行
-   在 _[backend](https://technically.dev/universe/backend)_ 上，authentication 可以通过 **cookies**、**session tokens**，以及／或者其他晦涩的 cryptography combinations 来 work

几乎每个 app developer 如果想让别人使用自己做的东西，就都得 build authentication。让 developers 能够 outsource authentication 的 [Auth0](https://auth0.com/)，[刚刚 exited](https://techcrunch.com/2021/03/03/okta-acquires-cloud-identity-startup-auth0-for-6-5b/)，金额达 $6.5B（！）。所以，这个领域大概值得了解一下。

## 为什么一开始就需要 user accounts

如果你在使用 app 或 service，大概就需要 create 一个 account 并 log in。但当你输入 username and password 时，背后究竟发生了什么？“用 Google 来 log in”是什么意思？developers 到底又是如何 build 这些东西的？

Authentication 就是**对某人确实是其声称的那个人进行 verifying** 的 process（是吗？）。在 app 的 context 中，它意味着 creating 一个 account，然后在你 log in 时，proving 你就是 created 该 account 的那个人。值得退一步谈谈，为什么 authentication，或者说白了就是 user accounts，需要存在。

你用过的大多数 apps 都是为你 customized 的——你在 Gmail 中的 emails、在 Twitter 上的 timeline，以及在 Google Drive 中的 spreadsheets，都是_你的_。这些 apps 将 specific data 与你 associate——你 follow 谁、你 muted 了哪些词，等等——并在你 log in 时 apply 这些 data。没有 account，在 Twitter 上 following 某人这件事就没有什么意义——因为并没有一个“你”（当然，是从实际意义上说。自我是否真的存在，超出了这份通讯的讨论范围）。

实际中，当你在 Twitter 上 follow 某人时，Twitter 会把这件事 stores 在某处的 [database](https://technically.dev/universe/database) 中——你可以想象某种看起来像这样的 table：

![create account database](<media/88a6fcd0fbe113ddbd50e7f46e76d856cafd2ceb-2004x1451.jpg>)

这显然过度简化了，不过总的来说，apps 就是这样 work 的——data 被 stored 在 database 中，并在你 load 不同的 pages 时被 queried。一旦我以 justin 的身份 logged in，Twitter 就可以 [query](https://technically.dev/universe/query) 这个 table，知道我 follow 谁，并在我的 browser 中 show 我已经 follow 了他们。我在 Twitter 上的整个体验都由 specific 于我的 data 来 powered，这就是我需要 account 的原因。

## authentication 如何在 backend 上 works

既然我们已经理解了 user accounts 为什么存在，下一步就是对这些 accounts **protecting access**。如果你的 account 中 saved 了 financial information（例如你的 Amazon account），拥有 create（会留下不利证据的）content 的能力（例如 Twitter），或者存在其他任何重要的东西，那么确保你，而且只有你，能够 access 它，最符合你的利益。

这种 security check 最常见的 implementation 是 username and password。这里的 basic steps 如下：

1.  当你 create 一个 account 时，你的 username（或 email）和 password 会被 stored 在 database 中
2.  之后，当你尝试 log in 时，系统会 prompted 你 enter 你的 username and password——如果它们与 database 中的内容 match，你就可以继续了

!\[sign in database（登录数据库示意图）\](/images/posts/how-does-authentication-work/sign-in-database.jpeg)

仔细想想，这其实挺简单——和往常一样，让事情变复杂的是细节。不过，你来这里就是为了了解这些。

## Sessions、cookies 和 tokens（天哪）

你大概已经注意到，一旦 log in，你就会在一段时间内 _stay logged in_——具体取决于 app，甚至可能过几个月才需要再次 enter 你的 credentials。你处于 logged in 状态、而没有被要求 re-authenticate 的这段时间，通常称为 **session**。

最流行的 building 方式是通过 **browser cookies**。你大概以前听说过它们（说实话，我不知道为什么它们叫 cookies）——它们不过是 attached 到你的 browser 的 data。如果你使用的 app 正通过 cookies 来 running authentication，那么当你 log in 时，会发生两件事：

-   在 [server](https://technically.dev/universe/server)（database）上，app created 一个“token”——不过是一段很长的 random characters string——并将它与你的 user information 一起 stores
-   在 [client](https://technically.dev/universe/client)（你的 browser）上，app sets 一个 attached 了该 token 的 cookie

![cookies table](<media/728c032178e24a57ecec8b773a83629ff32c0dab-1548x1300.png>)

每当你 load 一个需要 verify 你确实是你本人的 page 时，app 就会尝试将 cookie 中的 token 与 database 中存在的 token 进行 compare。如果它们 match，你就可以继续了。

经过预定的一段时间（几天、几周，多久都行）后，app 会 _destroy_ server 上的 token，可能也会 destroy browser 中的 cookie——之后，没有 tokens 来 verifying 你的身份有效，你就需要再次 log in，整个过程也就 restarted 了。

你可以查看自己的 browser cookies。只需打开 browser 的 inspector（right click，然后选择“inspect”），找到“application”，接着你应该就能看到 cookies 的 tab。点击其中一个，你会看到一份 data list——每个 entry 都有 name、value 和 expiration date（还有其他几样东西）。这里需要稍作权衡——一方面，总是需要 log in 真的烦得要命。但你让 session cookies persist 得越久，你的 account 就越 vulnerable——如果有人获得了对你 computer 的 access，他们也就获得了对你 accounts 的 access，甚至不需要 log in。另一种让 sessions 保持 live 的 approach 叫作 。它不是由 server creating 一个 token 和一个 cookie 并 matching 它们，而是在你 sign in 时，由 app 通过 cryptography 来 signs 一个 token（另一种 token）。实现这一点的一种常见方式是通过 。

## Single Sign On（单点登录）

过去几年里，我们喜爱的许多 apps 开始提供一些选项，让你可以通过 Google、Facebook、Github，如今甚至是 [Apple](https://developer.apple.com/documentation/authenticationservices) 来 log in。这被称为 Single Sign On（简称 SSO），虽然它通常是为较大的 enterprises 及其 identity providers（如 Okta）保留的 feature，但它也能让我们这样的普通人更方便。那么，它是如何 work 的呢？

其实很简单——如果 authentication 的目的只是 prove 你确实是你所声称的那个人，以便 app 能向你 show 你的 data，那么你可以把这件事 **outsource** 给其他 _已经知道你的 identity_ 的 services。当你 log into Google，并 verify 你确实是“[coolboy69@gmail.com](mailto:mamasboy@gmail.com)”的 owner 后，你就可以在其他地方_带着那个 identity 一起使用_。

更具体地说，当你前往 Dropbox 并 click“login with Google”时，你会被 redirected 到 Google 的 site，在那里 log into 你的 Google account。一旦你 successfully authenticated，你就会被 redirected 回 Dropbox——而且，由于你的 Google account 与某个 specific email 是 associated 的，Dropbox 现在就知道你确实是你所声称的那个人了。它们仍然需要在 backend 为你 create 一个 account，并处理诸如此类的事情，但这大大 simplifies 了 developer 为 implement auth 所需要做的工作。

如果你想深入了解，[我在 WorkOS blog 上写了更多关于 SSO 的内容](https://workos.com/blog/the-developers-guide-to-sso)（提醒一下——那篇文章面向 developer 读者）。

## 给潮人们的新 methods

Usernames 和 passwords 有点糟糕。主要有两个原因：

1.  **Ease of use**——必须 create 并记住 username 和 password 很烦人。尤其是在你忘记 password 的时候。
2.  **Security**——passwords 是 easily hackable 的，尤其是在你使用的 apps 对 encryption 不够谨慎的情况下。

这个 ecosystem 开始意识到这一点，我们也看到大量新公司涌现，提供 password-less alternatives。下面是几种流行的 methods：

-   **Magic links**——通过 email 或 SMS 来 verify 你的 identity，而不是使用 password（例如 [Magic.link](https://magic.link/)）。
-   **SSO**——上面已经介绍过。将 identification 进行 Outsource，交给 Google 这样的 trusted third party（例如 [WorkOS](https://workos.com/)）。
-   **Authenticator apps**——使用 [Google Authenticator](https://apps.apple.com/us/app/google-authenticator/id388497605) 或 [Authy](https://authy.com/) 这样的 apps 来 generate one-time codes，以便 sign in。
-   **Push**——通过发送到你的 phone 或 computer 的 push notifications 来 authenticate（例如 [Stytch](https://stytch.com/)）。
-   **Biometric**——即 biological authentication，例如 TouchID 和 FaceID。

其中许多方式比 passwords 更 faster，_而且_更 secure，这对所有人来说都是双赢。

最后要注意的是：越来越多的公司正在涌现，让 developers 可以 **outsource** authentication，而不必自己 building 它。这里最好的例子——如今也实现了价值极高的 exit——是 [Auth0](https://auth0.com/)，它最近被 [Okta](https://www.okta.com/) acquired。Auth0（从基本层面来说）就是为你完成所有这些工作——提供好用的 [APIs](https://technically.dev/universe/api) 来进行 authenticating，以及一个 basic [UI](https://technically.dev/universe/ui)，用于 entering username/password，或通过 SSO 来 connecting 到 Google 之类的服务。

不过，除了 Auth0，现在还有一些**很棒的新选项**：[Firebase](https://firebase.google.com/docs/auth)（其实算是老前辈了）、[Supabase](https://supabase.io/)、[Stytch](https://stytch.com/)、[Magic.link](https://magic.link/)，以及许多其他选项。而像 [WorkOS](https://workos.com/) 这样的公司则在更高一个层面 operate，也让 developers 能轻松地将 SSO build 到自己的 apps 中。