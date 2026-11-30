# What does UIPath do?

UIPath helps people automate rote manual tasks like updating spreadsheets and creating documents.

## The TL;DR

UIPath helps people **automate rote, repetitive manual tasks** like updating spreadsheets, creating documents, and sending emails. 

-   Work that we do tends to be **repetitive and manual** – pretty much anything with a _process_ like forms, compliance, etc.
-   Traditional approaches to automation use **exposed APIs from software** to hack together scripts – but many apps don’t have those [APIs](https://technically.dev/universe/api) available
-   UIPath literally **records the work you do** (click here, scroll there) and then lets you replay it, automatically, whenever you want
-   You can also build basic **forms**, **workflows** based on conditions, make **HTTP requests** – pretty much anything 

UIPath is _definitely_ enterprise-first (just check out their [website](https://www.uipath.com/)), and it's working – they [went public](https://www.marketwatch.com/story/uipath-stock-surges-in-trading-debut-pushing-value-past-35-billion-11619024351) in April 2021. To give you an idea of how enterprise-focused they are: as of January 2025, just 317 customers paying $1 million+ annually generated 51% of their total revenue \[1\] From UIPath's most recent 10-K filing: As of January 31, 2025, we had 2,292 customers with ARR of $100 thousand or more and 317 customers with ARR of $1 million or more, which accounted for approximately 87% and 51% of our revenue, respectively, for the period then ended..

## How automation generally works

Automation is the buzziest of buzzwords, so it’s worth getting into what it actually means, and more importantly, how people (developers?) tend to make it happen. 

Software (well, most software) is [built on top of APIs](https://technically.dev/posts/whats-an-api). There’s a nice user interface with buttons and fields and text, but every time you actually do something (load a page, submit a form, move things around), there’s probably a [server](https://technically.dev/universe/server) involved, and your app is interacting with it via APIs. 

![app backend frontend](<media/31e18013d6aba448d28cf10aceaab5b7be93d6da-1456x1227.png>)

_(Stolen from the original [What’s an API post](https://technically.dev/posts/whats-an-api))_

Companies design their user interfaces around what problems they think they’re solving, and what they think their users want to do. When Google designed Gmail, they figured that people would usually want to send emails, adjust their settings, and search their inbox – and so that’s what the Gmail app lets you do. 

But the APIs that _power_ the Gmail app are much more robust than that – developers tend to design them very granularly, and they can be more powerful than what the Gmail [UI](https://technically.dev/universe/ui) lets you do with them. The Gmail UI, for example, doesn’t really let you **mail merge** (send the same email to multiple people and templatize content) – but the APIs that power Gmail can do it very easily. The problem is just that you’re limited to _interacting with those APIs_ via the Gmail user interface.

With that distinction in mind, automation is usually just **interacting with APIs directly**. If there’s a Gmail API that sends an email to an intended recipient, you could just write a simple Python [script](https://technically.dev/universe/script) that hits that API in a loop until all email addresses in a list have an email sent to them. The key is just being able to write code (lol), since APIs are programmatic interfaces, and as such, they require programming. 

**The problem** with API-first automation is that not every app gives you access to the APIs that you need! That can manifest in two different ways:

1.  **The app doesn’t give you access to its APIs** – this is more common than not, and happens for many legitimate reasons (e.g. they’re not secure enough). 
2.  **The app doesn’t really work via APIs** – apps like Excel build most of the application logic into the [frontend](https://technically.dev/universe/frontend) itself, so there are few or no APIs so speak of.

So if you’re working in Excel, moving files around on your Mac, or filling out a document, how do you automate that?

#### 🔍 Deeper Look

While companies may not _officially_ expose their APIs for general use, you can often **reverse engineer them** and [work with them anyway](https://medium.com/better-practices/reverse-engineering-an-api-403fae885303). You won’t know much about how they’ll behave and won’t have documentation to read, but it’s worth noting that some developers do this anyway.

## RPA and the “robot” concept

The other side of automation doesn’t use APIs at all – instead, it basically **mimics exactly what you would be doing** inside of an app or [operating system](https://technically.dev/universe/operating-system). If you’ve ever recorded an Excel macro, this will sound familiar; there are basically a couple of steps:

1.  Open up your recording app (like UIPath)
2.  Click “record”
3.  Do the manual task
4.  Stop recording
5.  “Play” the task whenever you want

It’s sort of like recording a “how to” video, but for your computer – and it’s much different than using APIs, because _anyone can do this_. The hot acronym for this these days is **Robotic Process Automation**, or **RPA**.

[Watch on YouTube](https://www.youtube.com/watch?v=uyj_OljPlcU)

_(Recording an Excel macro)_

If you’ve had a job before (sorry), you can probably think of one or two things that you’ve that really, _probably_, should be automated by now – and how you’d be able to do it with robots. At my first startup job, I was in charge of our **monthly **[metrics](https://technically.dev/universe/metric)** report** – I needed to run a basic [SQL](https://technically.dev/universe/sql) [query](https://technically.dev/universe/query), copy the results, paste them into an Excel spreadsheet, update a bunch of column names, and email the sheet to a few people on the leadership team. Would have been a great candidate for RPA. But alas, I was young and dumb – and now I’m just dumb.

This, in a nutshell, is most of what UIPath does – it’s a product (sorry, a _platform_) that helps teams robotically automate their tasks.

## The UIPath product

The _main_ value proposition of UIPath – and their core product – is the ability to record your manual tasks, save them as a **process**, and replay them whenever you want, instantly. Here’s their app for recording tasks ([UIPath Studio](https://www.uipath.com/blog/introducing-uipath-studiox)):

![value proposition uipath](<media/a96785892a368cbb2e82331a24d8f60d820c7b72-1018x604.gif>)

You can read a [basic tutorial on how to do recordings here](https://www.guru99.com/uipath-tutorial.html#:~:text=UiPath%20is%20a%20robotic%20process,automation%20process%20using%20multiple%20tools.). And beyond recording, you can also build workflows visually by choosing available apps and options and _chaining them together_ on certain conditions.

But where UIPath gets really interesting is the ability to **add other shit** (this is the technical term) to automations. A couple of big ones:

### 1) Forms

You can create basic web forms in UIPath and then work with that data in a process. There’s a [good example on their site](https://www.uipath.com/solutions/industry/banking-automation) about how banks use it to automate KYC (know your customer) processes – they’ll make customers fill out a form, then automatically create templated documents for them to fill out and sign.

### 2) Business logic

UIPath lets you [loop through lists of things](https://forum.uipath.com/t/uipath-loop-an-sequence/103827), set conditions [based on the current date](https://docs.uipath.com/studio/docs/date-and-time-variables), and set processes to [run on a schedule](https://docs.uipath.com/orchestrator/v2018.2/docs/about-schedules). So once you’ve got the basics of your automation done, you can fine tune the specifics easily. 

### 3) Working with external data

You can read and write data from external sources in UIPath: you can [get emails from an inbox](https://docs.uipath.com/activities/docs/office365-get-mail), [read data from a database](https://www.uipath.com/kb-articles/how-to-query-data-from-sql-database), and even [make an HTTP request](https://docs.uipath.com/activities/docs/http-client). And when you combine this with something like a form, that gives you the ability to create (admittedly rudimentary) UIs on top of data – which makes UIPath start to look more and more like an app builder.

#### 🚨 Confusion Alert

UIPath lets you build workflows in two ways – via recording your actions, _and_ visually through their UI workflow builder. For more custom work like logic, loops, and working with data, recording doesn’t quite cut it.

These days, I think it’s fair to say that UIPath ends up combining **both types of automation** – working with data and APIs, as well as RPA and good ol’ recording what you’re doing. And that’s their marketing pitch, pretty much – automate everything, no matter how or why. And like with every generic “builder” they face the core problem of people like me showing up to the website and wondering “what would I actually _do_ with this” – which is why they put so much time into [diving into use cases](https://www.uipath.com/solutions/industry).

## UIPath or AIPath?

UIPath is making a pretty big bet on AI. At the last update, their [entire homepage](https://www.uipath.com/) is about AI:

![agentic hero fold on website](<media/648521345b8c82cb79360eeec9f24586c7eebd92-2048x928.png>)

There's something called the "[Agentic AI Summit](https://www.uipath.com/events/agentic-ai-summit)" which I guess is their conference about UIPath and AI. Cutting through this extensive noise, there are two important products to focus on here.

The first is [AgentPath](https://www.uipath.com/agentpath), which is UIPath's take on AI agents. It's a graphical interface for building agents that do clerical work for you like processing invoices, researching a topic, or matching HR codes in a hiring process. One way to think about this is that UIPath's core product gave you the ability to record what you usually do, and then automate it exactly; agents are just a much more sophisticated version of this that can pull in data from other sources and make semi-independent decisions.

The second is called "Agentic Orchestration" and it's the more interesting one to me. It's a product that helps _integrate_ agents into the normal automation workflows that some of these very large enterprises have. For example, UIPath agents now play nice with an industry standard "language" for (nerds) modeling business decisions and rules called [DMN](https://www.omg.org/dmn/). It also lets you decide when to escalate things to humans (like when an agent is struggling with a decision).

Also some top quality cringe, for those interested.

![cringe call to action](<media/8ab229cee57a610afa40ac5899ca818f3106b22d-1652x610.png>)

For more depth on UIPath financials and comps, check out [John’s newsletter](https://blog.publiccomps.com/ui-path-s-1-ipo-teardown/).
