# Twilio 是做什么的？

Twilio 制作了一套 products，帮助你通过 SMS、video、calls 等方式与 customers 进行 communicate。

![twilio developer billboard](<media/48d24ad422e93d248b4de9a83826cf9273d4e949-1200x675.png>)

有一阵子，Twilio ($TWLO) 在 San Francisco 各处竖起这些广告牌，引起了不少关注。其想法是，他们不需要宣传这个 product 的任何具体细节——它如此受欢迎，在 technical teams 中又如此普及，以至于你只需要“问问你的 developer”。

好吧，亲爱的读者们，我 _就是_ 你们的 developer。所以今天，我们要深入了解 Twilio，看看他们究竟做什么，以及为什么这些事情让他们值那么多真金白银。

## 简而言之（TL;DR）

Twilio 制作了一套 products，帮助你通过 SMS、video、calls 等方式**与 customers 进行 communicate**。

-   Web 和 mobile apps 需要**与 users 进行 communicate**：想想 SMS 和 email code confirmations 等。
-   在 [backend](https://technically.dev/universe/backend)，要 **getting a phone number set up**，以便 programmatically 通过它 send 和 receive texts / calls，是件极其麻烦的事
-   Twilio 最初只有一个 product——用于 programmatic SMS / calls 的 **simple SDK**
-   此后，他们把 product suite expanded 到了 **video、email 和 WhatsApp**

就像 [Stripe 对 payments 所做的那样](https://technically.dev/posts/what-does-stripe-do)，Twilio 从 developer workflow 中挑出一个有着一组特别繁琐的 constraints 的环节，通过精心 designed 的 [APIs](https://technically.dev/universe/api) 让它变得非常 simple，并靠它赚得盆满钵满。我是不是嗅到了某种 pattern？？

## 与 customers 进行 Communicating\`

这里的\`基本出发点是：你为什么会使用 Twilio？businesses 究竟在用 SMS / phone / video 做什么？答案是，他们做的事情**非常多**，而且 use cases 五花八门。下面几个 examples 或许能帮助理解：

### 1) Call centers（呼叫中心）

当你因航班延误而生气，决定 call 那条 customer support line 时，那个 phone number 背后有一整套 network，其中有用于 routing、leaving messages 和 putting people on hold（当然少不了这个）的 complex logic。setting 这些东西 up 需要投入大量工作。

_看看这些扮演 call center 工作人员的演员笑得多开心！_

![call center workers](<media/8a7d2657a77e86358877152d62591557acb1183b-1200x630.png>)

### 2) Verification / authentication（验证／身份认证）

如今，apps 比以往任何时候都更常使用你的 phone number 来 verify 你的 identity。通常的 flow 是，你在 phone 上 download 一个 app（或者在 web 上 access 一个），他们会询问你的 phone number，然后 send 一个 one time confirmation code，你需要把它 paste 到 app 中。有时，公司会在[你每次 authenticate 时都这样做，这就叫 MFA](https://technically.dev/posts/how-does-authentication-work)。

### 3) Text-based interfaces（基于短信的界面）

除了 [authentication](https://technically.dev/universe/authentication)，还有完全通过 text 存在的 apps。有些 examples 挺俏皮，比如一个 weather app，你每天早上向它 text，就能获得天气预报；但也有更正经的用途，比如 brands 通过 communicating 来告知新品发售、促销等消息。

所以，总而言之，公司有很多充分的理由，需要使用 text 和 phone 与 customers 交谈。但问题是，这件事做起来非常难！

## telephony 的 complex 世界

我忘了是谁说的（完全有可能是我自己编的），但我曾听过这样一句话：“凡是规模大的东西，都很复杂。”这句话恰如其分地描述了 **telephony** 的世界——这个词听起来有点滑稽，指的是 calls 和 texts、carriers、cell towers，以及所有这些有趣的东西。它至少以某种 primitive form，[确实从 1800’s 就已经存在](https://www.elon.edu/u/imagining/time-capsule/150-years/back-1870-1940/#:~:text=While%20Italian%20innovator%20Antonio%20Meucci,for%20the%20device%20in%201876.)了。

作为 consumer，我们主要通过 carriers 与这个 system 进行 interface。Verizon、AT&T，以及其他像它们一样受到所有人喜爱（笑）的 businesses，都拥有自己的 proprietary networks，其中包括地面上（cell towers）和地下的 [infrastructure](https://technically.dev/universe/infrastructure)。是啊，跟这些公司打交道确实很烦人（如果你试过 switching，就知道我在说什么）。但作为 business，情况会变得更加棘手。引用 [Twilio 自己关于这个话题的文章](https://www.twilio.com/blog/what-does-twilio-do)中的一段话：

> “_对你我而言，这个 connection 很 simple：一部 cell phone，或者一个 home internet connection。Consumers 不会接触到提供 global telephone network 所涉及的 languages、protocols 和 hardware 的 complex 世界。但对 businesses 而言，事情就没那么 simple 了。要在那个 connection 之上 build custom functionality，例如 company phone system (PBX) 或 call center，就需要许多不同的额外组成部分。完成这些工作需要 Specialized _[servers](https://technically.dev/universe/server)_ 和 software。容纳和 run 这些 equipment 需要 Specialized facilities。install 和 maintain 这些 equipment 同样需要 specialized workforce。”_

如果这个故事听起来很熟悉，那是因为它是一种常见的 pattern。当我们探讨 [cloud 是什么](https://technically.dev/posts/whats-cloud)时，讲述的也是类似的故事——building 自己的 data centers 和 maintaining servers，真的很昂贵、繁琐又耗时。internet 与 telephony 不同，但归根结底，道理是一样的：规模大的 networks 是 complicated 的，而且很难 run。

Twilio 的文章接着谈到了 protocols：

> _“telephony networks 还依靠大量 complex、而且往往是 proprietary 的 protocols 来 run。internet 主要使用一种 basic foundational protocol，即 HyperText Transport Protocol (_[HTTP](https://technically.dev/universe/http)_) 来 communicates。telephony networks 则 make use of 一组 diverse 的 protocols，每一种都专门针对当前任务进行了 tailored。Session Initiation Protocol (SIP) 用于 managing real-time voice、video 和 messaging sessions。Extensible Messaging and Presence Protocol (XMPP)，一种 specialized real-time messaging protocol（想想 IRC）。Real-time Transport Protocol (RTP) 用于 delivering voice and video over IP。Global System for Mobile Communications (GSM) 用于 connect mobile devices。”_

明白了——这些东西很难，很 resource intensive，而且肯定不在通常的 developer skill set 之内。

## Twilio 的 product——让 text 和 call 变得轻松

Twilio 的存在，就是为了让上述一切对 developers 而言变得非常、非常简单。他们负责 phone networks _背后_的所有 infrastructure，并 expose ergonomically designed APIs，让 developers 能够 create numbers，以及 send 或 receive texts 等。

Twilio 的一个常见 use case 是 sending a text message。假设你是一名 developer，正在为自己的 app building login screen，并希望新来的 users 能 verify 他们的 phones。为此，你需要向他们的 number send a text，其中包含一个 one time code，再让他们在 site 上 enter 那个 code。在 Twilio 中 Sending a text 就像[几行 code](https://www.twilio.com/docs/sms/api/message-resource#create-a-message-resource)一样简单：

```
client.messages.create({from: '+15017122661', body: 'Hi there', to: '+15558675310'})
```

这里的 `.create` method 就是赚钱的关键——你给它一个 “from” number、一条实际的 message，以及一个 “to” number，就可以了。当然，有些 configuration 必须事先完成——你需要[从 Twilio generate a number](https://www.twilio.com/docs/phone-numbers)，还要用你的 credentials set up 那个 [client](https://technically.dev/universe/client) object——但这些大多是 boilerplate（=straightforward）。我记得 [Fred Wilson 写过](https://avc.com/2016/06/best-seed-pitch-ever/)，Jeff Lawson（Twilio 的创始人）曾在一次推介中现场为他做这个 demo，而那是他见过的最出色的 demo 之一。

#### 🔍 深入看看

developers 不必与 carriers 打交道，并不意味着 carriers 不存在。这里 Twilio 的价值（除了 programmatic messaging 的 smart approaches 之外）在于，负责 creating 和 managing numbers 的是_他们_。我仍在试着确切弄明白[这在幕后是如何运作的](https://www.quora.com/How-do-technologies-like-Twilio-and-Plivo-work)。

和任何优秀的 SDK 一样，对于你围绕 SMS 需要做的_一切_，Twilio 都有相应的 APIs。举几个 examples：

-   [Tracking delivery status（跟踪送达状态）](https://www.twilio.com/docs/sms/tutorials/how-to-confirm-delivery)
-   [Getting 和 modifying message history](https://www.twilio.com/docs/sms/tutorials/how-to-retrieve-and-modify-message-history)
-   [从已有的 message 中 Redact content](https://www.twilio.com/docs/sms/api/message-resource)

而且，既然这些都只是 APIs，你就可以用它们做些有趣的事情。如果你开发的 app 能让人预约理发，你就可以每天 run a job，查看你的 [database](https://technically.dev/universe/database) 中的所有预约，并使用 Twilio 向你的 customers send text reminders。

Twilio 有自己的 [markup language](https://technically.dev/universe/markup-language)，用于 generating 这些 texts 中的实际 content，他们把它叫作 [TwiML](https://www.twilio.com/docs/messaging/twiml)（Twilio Markup Language 的简称）。你可以这样 author 一个包含两条 message 的 text：

```
<response>    <message>Hello. This is Vandelay Industries.</message>    <message>Are you interested in buying latex?</message></response>
```

这里最后要提的是，和大多数 “API companies”（我讨厌这个说法）一样，[Twilio maintains client libraries](https://www.twilio.com/docs/libraries)，因此你可以在自己喜欢的 programming languages 中使用它，例如 [JavaScript](https://technically.dev/universe/javascript)、Python 等。

## 扩展 product / acquisitions

Twilio 最初做的是 texts 和 calls，但他们已经 expanded product suite，将 email、video，以及 WhatsApp 等其他 messaging 也纳入其中。再深入一点：

### 1) Email（电子邮件）

2019 年初，[Twilio bought 一家名叫 Sendgrid 的公司](https://www.twilio.com/press/releases/twilio-completes-acquisition-sendgrid)。[Sendgrid](https://sendgrid.com/) 是一家 programmatic email 公司，和 [Mailgun](https://www.mailgun.com/) 一样——它们让 developers 能通过 APIs 从自己的 apps send email。你不必 setting up 一整套 email server，只需 write code，比如：

```
const message = {  to: 'kruger@krugerindustrialsmoothing.com'  from: 'art@vandelayindustries.com',   subject: 'Potential Latex Opportunities',  text: 'Is latex smoothing an option? Call me.'}
```

这显然简单多了（我自己就用过很多次 Sendgrid）。从 communications 的角度来看，这次 acquisition 显然很合理，也为 Twilio 的 communication APIs 套件又增加了一个 channel（email）。

### 2) Video（视频）

Twilio 提供了一套 APIs，用于[将 video building 到你的 app 中](https://www.twilio.com/docs/video)，既可以是 1<>1 video chats（想想与客服代表、医生等交谈的情形），也可以是规模更大的 live streams 和 meetings。在 Twilio 的说法里，一个 video chat 被称为一个 “Room”，你只需几行 code 就能 create 一个。

![smiling man glasses](<media/ad9551bb5c8af17ff25c4af4b91a210c481a2814-1000x712.png>)

### 3) WhatsApp / Multi-channel（多渠道）

它曾有一段时间处于 beta，但现在已经 generally available——除了 SMS，你现在也可以通过 Twilio send WhatsApp messages。它在美国确实没那么流行，但在国外，大量生意都是通过 WhatsApp 完成的，比如我曾用蹩脚得不行的西班牙语，试着买下这副我喜欢的眼镜：

![whatsapp bilingual chat](<media/63bc30b9be41cf4301d22ebf6675430bb078a015-1442x1084.png>)

使用 Twilio，就能让 Casa Maako 这样的 businesses automate 与我这种傻瓜的交谈。

### 4) Segment???（居然还有 Segment？）

在去年较为引人注目的 acquisitions 之一中，Twilio bought [Segment](https://segment.com/)。Segment 究竟做什么，有点复杂（所以当然，[我也写过它](https://technically.dev/posts/what-does-segment-do)）。不过，简而言之，它是一个用于 moving 你的 customer data 的 event platform——也就是 tracking 你的 customers 正在做什么，然后把那些 data moving 到你平常使用的 tools 中，比如 Salesforce。

至少从表面上看，这次 acquisition 比 Sendgrid acquisition（或者 Twilio 的其他一些 acquisitions）[更难理解一点](https://stratechery.com/2020/twilio-acquires-segment-what-is-segment-an-interview-with-twilio-ceo-jeff-lawson/)。我很想看看他们会如何 integrate 它，以及接下来会如何发展。

### 5) Twilio 的 AI strategy

Twilio 也在试着弄清自己的 AI strategy 是什么。他们有一个 landing page，通篇都在讲 AI 如何“infused 在 platform 的每一 layer”，并列出 “advanced predictions” 和 “smart identity resolution” 等 features。在我看来，这些内容大多像是 marketing 在试图用 “AI” 描述已有的 features，好让它们听起来更酷。

不过，有一件有趣的事值得聊聊，那就是 [Twilio 的 AI Assistants](https://www.twilio.com/en-us/blog/introducing-twilio-ai-assistants)。它们本质上是 basic AI agents，能够与 customers 交谈，并且已 integrated 到现有的 Twilio platform 中。Twilio 希望你用这些东西 automate support、替你 handle pre-sales，并 guide users 使用 product。