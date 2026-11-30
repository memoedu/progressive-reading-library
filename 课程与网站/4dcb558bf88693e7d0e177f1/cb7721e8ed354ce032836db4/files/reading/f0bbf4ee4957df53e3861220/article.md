# 如何用 AI 来 build apps

关于 Vercel 的 v0 的一切

多年来，Technically 一直介绍 building apps 的 software engineering 方面：developers 为了让 Spotify 或 Gmail 之类的东西 up and running 而需要做的一切。但随着最近的进展，_任何人_都能在短短几分钟内 build 一个 app。幕后使用的仍是同样的 [frameworks](https://technically.dev/universe/framework) 和 code，但使用它们的是 _AI_，而不只是 developers。

这篇文章将全面介绍 [**v0**](https://v0.dev/)（读作 **v-zero**），它是来自 [Vercel](https://technically.dev/posts/what-does-vercel-do)、帮助你 build + code websites 和 apps 的 AI assistant。它让任何人——无论你是 developer、marketer，还是 operations specialist——都能用 AI 来 build 一个真正 working 的 app，不需要 coding experience（当然，也欢迎使用 code）。

#### 感谢我们的赞助商

感谢 [Vercel](https://vercel.com/) 赞助我们今年为 [AI, it’s not that Complicated](https://technically.dev/knowledge-bases/working-with-ai) knowledge base 新增的文章，内容涵盖 1) AI products 是如何 built 的，以及 2) 它们能帮你完成哪些事情。

## 开始上手——building 一个 Technically app

这是 [v0](https://v0.dev/) 的 [homepage](https://v0.dev/)：

![V0 homepage interface showing chat input and options](<media/bae0c2b031dfff6ac0ec5962b981512a25dab350-2048x1047.png>)

它有大家熟悉的 AI chat interface，你只要告诉它想 build 什么就行。但你还可以：

-   从 community 中选一个已有的 template，在此基础上发挥
-   Upload 一张你想 build 的 app 的 screenshot
-   Import 一个 Figma file
-   选择一种 pre-defined 的 app _kind_，比如 landing page 或 signup form

基本上，开始的方式有很多。

“app”这个词对不同的人有很多不同的含义。作为一个从事 marketing 工作的人，我想到 v0 时，想到的是一个能帮我快速 build websites 的 tool。如果我即将开展一次 product launch，不想为了一个新的 landing page 等待 engineering，我就可以用 v0 来做。甚至可以用它来做更具体的东西，比如为我举办的一场会议制作一个 mini-site（还配有 lead intake form）。

写这篇文章时，我翻了翻 Technically 的历史资料，找到了一些早期 Technically website 的旧 designs：

![Original Technically website design with computer icon](<media/d29906142c3c0556ae48a92ee9d143497f68fba4-2048x1166.png>)

当你 upload 自己的 screenshot 后，model 会向你复述它看到的内容，然后开始 generating code。第一个 version 还行，但肯定还需要一些 tweaks：

![V0 first version of recreated Technically website](<media/e0415e27428c32109e99debe2455ed5beed5acef-2048x1196.png>)

你可以直接与 model 进行 chat，来 iterate 这个 app。我希望 header logo 是 Technically 的 computer icon，而不是整张原始 screenshot，所以我把这一点告诉了 model：

![V0 updated version with computer icon header](<media/41222c220edf880395cf0792e4982cca0a524446-2048x1193.png>)

它反而做了自己的 illustration，不过还不错！我还想 add 一些 navigation，所以用很简单的 natural language 向 model 发出了 prompted 的内容：

![V0 interface showing navigation bar addition](<media/565bd9698a4b882a06650bd2d337f42a4199d49e-2048x1134.png>)

挺好。

不管你做什么 adjustments，幕后发生的都是同一件事：v0 正在对 project 进行 rewriting 和 adding code，以 match 你的 prompt。它会实时向你展示这个过程，这很酷。你也可以查看 project code：

![V0 code editor showing the project code](<media/b92aec6e2405df9931c9272ed68df42ca5c98173-2048x1275.png>)

所有 code 都是 editable 且 version controlled 的——v0 或许在替你 building 这些 apps，但这一切都通过 transparent code 完成，只要你想要更 fine grained control，就可以切换到 developer mode。

如果你好奇幕后的 models：Vercel 使用由 foundation models 和他们自己的 post-trained models 组成的 ensemble，让 v0 能够使用 Vercel 电影宇宙中的 libraries 和 frameworks，比如 [React](https://technically.dev/posts/whats-react)、[Next.js](https://nextjs.org/)，以及用于 3D graphics 的 [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/introduction) 和 [GLSL](https://www.khronos.org/opengl/wiki/Core_Language_\(GLSL\))。不过，你也可以明确告诉 v0 使用你想用的任何 framework 或 library。

只要你对 app 的外观和运行方式满意，就可以使用 Vercel 的 [infrastructure](https://technically.dev/universe/infrastructure)，真正把它 [deploy](https://technically.dev/universe/deploy) 到外界：

![Vercel deployment status showing ready state](<media/b929f4ad6124766bac2eea3200c78daf7db91d06-1012x378.png>)

而[它就在这里](https://v0-recreate-ui-from-screenshot-nmo86k.vercel.app/)，已在 web 上 live，所有人都能看到。

显然，v0 并不是使用 AI 来 generate code 的唯一方式。你可以直接使用 model interface（比如 [ChatGPT](https://technically.dev/universe/chatgpt)），或者 IDE（比如 [Cursor](https://www.cursor.com/)），也可以使用其他各种 tools。但 v0 关注的是 building _apps_，以及他们为此 built 的 features，比如 previews、forking 和 one click deploys（Vercel 团队用“code-last”这个术语来描述 v0，以区别于 code-first 的 code-gen tools）。根据我的经验，没有比这更快的方式，能从一个想法走到 live app 或 website。

## 一些更 advanced 的 v0 内容

诚然，这个小小的 Technically site 是一个 simple app。但如果它不是呢……

### 为一个 [backend](https://technically.dev/universe/backend) 进行 Setting up

![Technically website with newsletter subscription form](<media/eef708c4ba5793255dfcfefed66d378ef639acb2-2048x1448.png>)

假设我想在 page 上 add 一个 subscribe form。人们在这里 enter 的 data 需要被 stored 在某个地方（一个 [database](https://technically.dev/posts/the-details-production-databases)）。现在，我们正从一个纯粹的 [frontend](https://technically.dev/posts/the-details-frontends-and-backends) app 转向一个 full stack app。v0 如何 handle 这一点？它做得相当利落：

![V0 database integration options dialog](<media/c056415951ec85e978abd410a458286e0b23157b-778x1440.png>)

Vercel 与几家不同的 providers（比如 Supabase、Neon 和 Redis）有 [built-in storage integrations](https://vercel.com/marketplace)，我们可以使用它们，而不用费力 setting up 自己的 [database](https://technically.dev/universe/database)。对其中任何一个进行 Clicking，都会带你经过一个 flow，先 create 一个 account，再 configure 这些 data：

![Supabase account creation screen](<media/889e21b095054a4e0b0d17c80507f0d657e89b95-1646x1084.png>)

完成 creating 这个 database 后，你会被 redirected 回 v0，model 会 prompts 你说明接下来想做什么（在我们的例子中，就是 create 那个 subscribers table）。

![V0 confirmation of Supabase integration with next steps](<media/2ddd596e361f561da2cb0323ff96efd5e032d56e-778x1400.png>)

有了这样的 v0 [integrations](https://technically.dev/universe/integration)，连 app backends 都很容易处理。

### 对 v0 进行 Customizing

你可以 customize v0，使它更好地 match 你正在做的任何 project。首先，v0 允许你使用“sources”（基本上就是你自己的 data），让 model 在 generating code 时 reference 并从中 pull。你可以加入 app 的 documentation、visual references，甚至是你希望 v0 仿照的已有 code。

![V0 sources panel for adding reference materials](<media/936828a76bd3b424b2a92b97bc3ceda8796b4665-980x442.png>)

你还可以调整 model 收到的 instructions。你可以告诉 model 只使用特定的 libraries 和 frameworks，始终使用 color blue，avoid 某些 [UI](https://technically.dev/universe/ui) patterns（比如，拜托，不要 scroll animations），甚至只是 default to 特定的 styles。

![V0 instructions input field for customizing model behavior](<media/2fa7e3673930572c12d66633159cdd254b7f3833-986x394.png>)

### 与你的团队一起工作

v0 有许多出色的 collaboration features，让你能够与团队的其他成员一起开发这些 apps。你可以向一位团队成员（或任何人）share 一个 project，包括你与 v0 的全部 chat history，这样他们就能了解你是如何做到目前这一步的：

![V0 sharing options dialog showing privacy settings](<media/6615ac24d10a3167313ec24c858e55a86faa124c-1106x704.png>)

你还可以使用这个方便的“fork” button，为队友的 project 制作一个 copy，并在此基础上自由发挥，而不必 editing 他们原来的作品：

![V0 fork button in the interface header](<media/6f46fa6e726acfaad2b1080e40ed5291a02cf3c5-1150x964.png>)

这里所有的 code 都是 [version controlled](https://technically.dev/universe/version-control)，而且很快（将在 2 周后 release），你就能够将它 connect 到[一个 GitHub repo](https://technically.dev/posts/whats-version-control-and-github)，使它融入团队其他工作的 version control flow。

### v0 社区

![V0 community page showing various user-created projects](<media/1029f5ca9efa9806e7290ceb0d06203e6118e551-2048x1164.png>)

v0 有一个社区版块，users 可以在那里 upload 自己的 apps。Vercel 内部人士告诉我，到目前为止，已有 1.3M 人使用过 v0，因此有很多可供选择。你可以 fork 任何 app，将其变成自己的，还能查看一个实际 deployed version 并与它 interact：

![Financial dashboard example from V0 community](<media/6fbf493715e9e2733f5a307a1aff8ba7283c17db-2048x1181.png>)

### v0 还能做的其他非常正经的 projects

全部由 v0 generated：

![Kramerica Industries landing page created with V0](<media/9dc71a9d65ae1f5cd3ed803b3383fe0e566b2a5b-2048x1393.png>)

![Luigi-themed hobbit adventure tour page created with V0](<media/2aaf9c56ffb78b30d69585fd2479a8d0e2d43a2a-2048x794.png>)

我不确定为什么 model 选中了这张 Luigi 的照片，不过，随它吧。

## 亲自使用 v0

你可以[免费开始使用 v0](https://v0.dev/pricing)，但有 messaging limits，且最多可有 5 个 projects。如果你已经有一个 Vercel account，可以将 projects integrate 并 deploy 到其中，一切都会更顺畅。去看看[社区](https://v0.dev/chat/community)里的一些 projects，然后开始……发挥想象力？