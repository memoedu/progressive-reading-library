# 面向 Vibe Coders 的 Software Eng：Auth + Security

如何确保 internet 上的任何人都不能随意 delete 你的 app 的 data，以及其他 security considerations。

_Vibe coding 很棒。但你真的理解自己 built 的东西，从而能在日后 maintain 和 improve 它吗？_

_这套共 6 篇的 Technically 系列，**面向 Vibe Coders 的 Software Engineering**，会教你所有需要了解的知识：你正在 vibe coding 的 apps 究竟如何在底层 work，以及（至关重要的是）随着你的 user base scales，它们可能如何 break。_

_感谢我们在 [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically) 的朋友赞助这个系列，他们帮助你安心地 deploy 那些 vibe coded apps。在 [railway.com/new](https://railway.com/new?utm_medium=sponsor&utm_campaign=technically) 上 Spin up 你的 vibe coded app 可能需要的任何东西。_

_如果你之前错过了，可以看看：_

-   [_第 1 篇（关于 frontends + backends）_](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)
-   [_第 2 篇（关于 database + storage）_](https://technically.dev/posts/databases-for-vibe-coders)

## 简要概述（TL;DR）

Auth 让你的 app 知道谁在使用它，以及他们被允许操作什么：

-   [**Authentication**](https://technically.dev/universe/authentication)（“Authn”）通过强制你 log in 来 proves _你是谁_。
-   **Authorization**（“Authz”）在你 logged in 后决定_你能做什么、不能做什么_。
-   Authorization 通常通过 **role-based access control**（RBAC）来 managed：permissions attach 到 roles（admin、staff、supplier），而不是具体的个人。它在盖尔语里还表示“一件维护起来非常烦琐的事”。
-   **Row-level security**（RLS）是在 [database](https://technically.dev/universe/database) level 上 enforcing authorization 的另一种方式，让你无法 view 别人的 data。

典型的 vibe-coded app security incident 其实并不是遭到“hacked”。而是一个 user 从你没关的门走了进来。充其量也就薄薄一层乳胶的防护。我们来把门锁上。

## 前情回顾：Vandelay Industries

Art Vandelay 正在 building 一个 app，用来 runs Vandelay Industries 的薯片进出口帝国。它让 suppliers 可以与 Vandelay 做生意，而不需要他打电话（不知为什么，他一打电话就会把生意搞砸）。

![George Costanza reclining in his underwear on a chaise longue against a mottled pink backdrop, the Seinfeld glamour-portrait gag.](<media/46aa3abe1dc40c5a840cccdfa9b36a580f5bbfe0-1451x998.png>)

在[第 1 篇](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)中，我们 built 了一个 [frontend](https://technically.dev/universe/frontend) 和一个 [backend](https://technically.dev/universe/backend)，它们通过一个 [API](https://technically.dev/universe/api) 相互通信。在[第 2 篇](https://technically.dev/posts/databases-for-vibe-coders)中，我们给它配上了记忆，也就是 Railway 上的一个 Postgres database，现在里面正不断填入 supplier applications。

但有一个小问题。这是 Art 的“private” dashboard：

![The Vandelay Industries supplier applications dashboard, listing five applicants with columns for company, contact, country, chip, monthly kg and status, three of them approved or rejected and two pending.](<media/92984daaae15ab58f29c5bb97025ce69b983165e-2048x1091.png>)

我给“private”加上引号，是因为它根本不 private，因为 Art 忘记 add 一个 login。任何拿到 URL 的人——竞争对手、无聊的青少年、Newman——都能 read 每一份 application + 每一笔 shipment。

所以现在 Art 需要把它 lock down。他希望 suppliers 能够 sign in，并且只能 check 他们自己的 application status。Art 还需要让 dashboard 仅限自己访问。而 Newman 在任何情况下都绝不能 see shipping schedule。

这些就是你听说过的那个神乎其神的“auth”，但它其实是两项独立的工作，正如从事 auth 工作的 engineers 总在指出的那样。

## Authentication 与 authorization 的对比

**Authentication** 就是 proving 你确实是你声称的那个人。任何人都可以_声称_自己是 marine biologist，但 [authentication](https://technically.dev/posts/how-does-authentication-work) 要求你 prove 这一点；如果我们谈的是 [web app](https://technically.dev/universe/web-app)，那就要通过 logging in 来证明。

![A hand-drawn diagram in two halves. Create account: an email and password form feeding a one-way arrow into a database table with name, email, password and created_at columns. Sign in: the same form with a two-way arrow to a table that now holds a row for justin.](<media/1a5764c2a53fc7090b731c3fc2efada99f6ced75-2004x1451.png>)

几年前，authentication 的 set up 确实很烦琐，但如今它已是一个 solved problem。Clerk 这样的 Providers（Art 的 app 用的就是它）让这件事变得非常简单。

你会看到 X 上有人贬低 auth providers，说自己完全可以“roll their own”。也许他们可以。但你不行。而且他们大概也不行。

Clerk 给你两个 API keys，你把它们 add 到你的 app 中（通过在 Railway 上，或在你的 local .env file 中 setting environment variables），你的 app 就有了可用的 login + signup pages（包括备受喜爱的“Sign in with Google”，毕竟谁还想再记一个 password）。

其中一个 keys（“publishable”的那个）可以安全地 expose 在你的 frontend 中。另一个（secret key）绝不能离开你的 environment variables，我们会将这些 environment variables securely store 在 Railway 中。

而且，既然做这些 wiring 的很可能是你的 coding agent，而不是你本人：Clerk 提供了一个 MCP server 和一套 agent Skills，让你的 agent 直接从源头 pulls 最新、正确的 patterns，而不是根据一年前的 [training](https://technically.dev/universe/training) data 来猜测 Clerk 的 API。Auth 是你最不希望 agent 出现 hallucinating 的地方。

![A Clerk sign-in component: a Continue with Google button, an email address field marked Last used, a Continue button, a Sign up link, and a Secured by Clerk footer in development mode.](<media/ceedce7b7965701b674b354861f101fa456e1d48-852x1028.png>)

但接下来才真正有意思：controlling 那些 log in 的 users _实际上能做什么_。

**Authorization** 就是一个 verified 的人_被允许做什么_。Puddy 可以 log in 到这个 app，但他不能 approve 自己的 supplier application。

Authorization 比 authentication 复杂得多，因为基本上有无限多种 roles（admin、user、superuser、superadmin）和 activity levels 的 permutations 需要考虑。

Authorization 是 auth 中真正会让 Art 这样的 vibe coders 栽跟头的那一半，具体有 2 种方式：

1.  **没有 blocking** 某个 user 本不应能够 accessible 的 pages + data
2.  **Blocking 得太多**，从而提供了糟糕的 user experience

#2 确实是一个风险。Authorization 要求你在作出决定前，认真推演各种选项，就像照着 Cheesecake Factory 的菜单点菜一样。

## authorization 的 plan

这种推演可以简单到让人不好意思，真的就是做一张 table，列出 roles + 那些 roles 应该有权 access 的 features，像这样：

![The authorization plan as a grid. Rows are features (submit an application, view applications, approve or reject, view shipping schedule, manage users and roles) and columns are roles (Admin, Staff, Supplier, Freight). Each cell is a check for every record, a half-filled circle for their own records only, or a dash for no access.](<media/23014fa2c553a5fe3f48126d1bb51d2a777b9943-2000x1700.png>)

*应用的授权方案*

每个 column 是一个 role，每个 row 是一个 feature。cells 表示 **ownership**：对于那个 feature，某个 role 可以 act on 谁的 data。

Kramer 可以 view applications，但只能 view Kramerica Industries 的。Coding agents 能弄清楚这些事情，但你最好还是明确自己在这里需要什么。而且随着你的 app 中的 feature set 日后不断 grows，这件事只会越来越重要。

你会对着 Cheesecake Factory 的菜单点一句“给我个惊喜”吗？

## 你在名单上吗？

这个系列的 [Part 1](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends) 中有一条 rule，值得纹在你妈妈看不到的地方：**绝不要 trust 这个 frontend**。

frontend 在 user 的 browser 中 runs，而 user controls 自己的 browser。你在那里“hide”的任何东西，都可以用 dev tools 来 un-hidden——或者通过 calling 你的 API 来直接将其完全 skipped。

当 user 在 Vandelay App 中做某件事（比如 view 一份 supplier application）时，request 会 passes through 三个 separate stages：他们 visit 的 **page route** (/applications/1002)、那个 page 为了 fetch data 而 calls 的 **API [endpoints](https://technically.dev/universe/endpoint)** (/api/applications/1002)，以及 backend 为了真正 get 相关 rows 而 runs 的 **database [query](https://technically.dev/universe/query)**。

你的 backend 沿途有两个地方（据我们所知）可以 enforce authorization：

**1\. 在 page route + API call 上。** 两者都 check 同样的两件事：a) authenticated user 的 _role_ 是否应该能够 view applications，以及 b) 所说的 application (id 1002) 是否 belongs to 该 user 的 organization (Kramerica Industries)。

如果你 skip 这第二项 check，那么任何 logged-in user 都能仅仅通过 changing URL 中的 number 来 read 任何其他 user 的 data。另一个 supplier 打开 /applications/1002，现在他就在读 Kramerica Industries 的提案了。而且还在做笔记。

#### 🚨 易混淆之处提醒

_微妙之处在于，pages 和 API endpoints 是 access 同一 data 的 separate ways，而 protecting 这个 page 并不会 protect 它下面的 endpoint。_

_这就是 [**middleware**](https://nextjs.org/docs/14/app/building-your-application/routing/middleware) 的用途：它会 by default 对每个 route applies authorization checks，因此新的 endpoint call 就不能在 unprotected 的情况下被 run。_

**2\. 在 database 中。** Postgres 提供 **row-level security** (RLS)，它会把 rule attaches 到 table 本身。Suppliers 只能 see 与他们的 org\_id matching 的 application rows，而这个 org\_id 是从 authentication 中 passed directly 过来的。

顺便说一句，这并不是假想。2025 年，一位 [security researcher](https://nvd.nist.gov/vuln/detail/CVE-2025-48757) scanned 了 1,645 个 vibe-coded apps，发现其中 170 个的 RLS 是 missing 或 unenforced 的。包含 emails、API keys 和 payment data 的 Tables，任何人都能 readable。

不过，好事也可能过头——如果你 over-configure 了太多 RLS rules，就没有人能够 see 任何 data 了。

## 当 suppliers 到来时，什么会 breaks

有些 auth problems，就像 [database problems](https://technically.dev/posts/databases-for-vibe-coders) 一样，在你 testing 时是 invisible 的，而一旦真正的 users 到来，就必然会出现。

**把某人踢出去。** 一位 supplier 给 Art 发邮件，说自己的 laptop 被偷了，Art 需要立即让那台 laptop 从 app 中 logged out。

他能否做到，取决于他从未想过的底层机制：当某人 logs in 时，app 会用 stored 在其 browser 中的 session token，让他们保持 logged in。

幸好，Clerk 这样的 auth providers 为每个 user 都提供了一个“sign out of all devices” button，但如果你用其他方式 managing auth，这件事可能就很困难。

**Feature creep（功能蔓延）。** 有了 coding agents，adding 新 features 看起来成本很低——你输入一条 instruction，就做好了。

但每个新 feature 也都会 expands 你的 authorization requirements，而你的 logic 可能很快就会变得难以理解。

一个月后，Art 请他的 coding agent 做一个 export button，以便他能把 applications pull 到 spreadsheet 中。agent adds 了一个新的 endpoint (/api/applications/export)，用于 generates CSV，但现在那个 endpoint 需要一个 authorization plan。是只有 admins 能 export，还是 bookkeepers 也可以？

这个决定并不是那么明确——这不是你想直接交给 coding agent 决定的事。

**要求提供更多 login methods**。如果这个 app 在较大的 Suppliers 中非常成功，他们可能会请 Art turn on SSO (single sign-on)，这样他们整个公司就可以 log in，而不必再为另一个 app manually create accounts。

有一整个 software category 就是为 solve 这个 problem 而存在的，包括 [Okta](https://technically.dev/companies/okta) 这样的公司，以及如今的 [WorkOS](https://workos.com/)；而 SSO 这样的 enterprise features 可以 unlock 更大的 revenue opportunities（但同样需要花精力来 implement properly）。

## Art（和你）现在到了哪一步

所以，auth（包括 authentication + authorization）现在已经处理好了，至少对于今天的 feature set 来说如此。

Clerk 告诉 app 谁在门口，而 Art 其实并不需要 build 太多东西（除了在 Railway 中放入一个 API key）。

app 现在知道 Art、bookkeeper、Kramer 和 Newman 之间的区别了。

你好，Newman。不行，你不能 see 那份 manifest。

![Newman from Seinfeld in a white lab coat, screwing up his face and crying.](<media/e516195ef68c7c6283d91cb13f252c1042d89d3b-825x413.jpg>)

*可恶的阿特·范德莱！你会为今天后悔的！*

