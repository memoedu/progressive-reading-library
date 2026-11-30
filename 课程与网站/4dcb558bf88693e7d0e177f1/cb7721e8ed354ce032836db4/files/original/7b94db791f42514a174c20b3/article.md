# What does OpenAI do?

OpenAI is the most popular provider of generative AI models like GPT-4.

## The TL;DR

OpenAI researches and builds Machine Learning models, and sells access to them.

-   Building ML models yourself to use day in and day out is **really hard** for companies without specialized expertise
-   For years, big companies (Google, AWS, etc.), and smaller startups too, have built businesses on **selling access** to their **home grown models**
-   OpenAI does the same: researches, builds, and sells access to **powerful ML models** like [GPT](https://openai.com/product/gpt-4) and [DALL-E](https://openai.com/product/dall-e-2)
-   The company is a bit strange: they’re a combination of a **non-profit and for-profit** corporation

OpenAI has obviously been all over the news over the past few years, and is probably one of the most important companies in the world right now.

## The business of wheeling and dealing ML models

While OpenAI _is_ a unique case study of a company, what most people forget (or don’t know) is that their business model is not particularly novel. Companies have been selling access to ML models for a while (probably 5+ years?), ranging from your typical big company stuff to smaller, more specialized startups.

![frequently bought together](<media/e329d9a6fbdde89c75fe56ed264947c1b3103b22-819x541.png>)

Imagine you’re a software engineer at an e-commerce company, and you want to build a basic recommendation engine to recommend relevant products after someone buys something. What are your options?

-   **You can do it manually** for each product. This can work early on, but doesn’t really scale.
-   **You could try and build it yourself**, but you don’t have a Data Science background. You could \_probably \_pick it up in a few weeks? But then you wouldn’t be doing other work your team needs.
-   **You could hire a Data Scientist**, but how much would that cost? How long would it take? You’re probably looking at at least 6 months before you’d see anything ready to test.

Many teams _do_ opt for one of these options. But your most straightforward bet is to **buy** a model from someone instead of building it yourself. Even for something as specific as a recommendation system, you’ve got a few options in the market:

-   [Algolia Recommend](https://www.algolia.com/products/recommendations/)
-   [Recombee](https://www.recombee.com/)
-   [Shopify Recommendations](https://shopify.dev/docs/themes/product-merchandising/recommendations#recommendation-intents)

So what are you actually \_buying \_here?

When you buy an ML model, you’re not really getting the model itself – the provider needs to keep that proprietary so they can (a) make money on it, and (b) continually improve it. What you’re _really_ getting is **access to that model**, usually via an [API interface](https://technically.substack.com/p/whats-an-api). Here’s what it looks like to use Algolia’s Recommend [API](https://technically.dev/universe/api):

1.  You need to [train the model on your data](https://www.algolia.com/doc/guides/algolia-recommend/overview/#events-requirements-for-the-models). Algolia gives you guidelines for what they need; it’s basically all of your order events and which products people bought together in the past.
2.  You pick which type of algorithm you want to use: they provide a few different options, each optimized for a different use case.
3.  You preview the results and make sure they look half decent.
4.  You integrate the model into your app.

#### 🚨 Confusion Alert

If you’re buying this model, why do you need to train it? Doesn’t that defeat the purpose? Good question. Algolia has trained the model to be good at recommending things, but it needs to know _your_ sales history to recommend _your_ items. In other words, the core ability to recommend things based on other things is what you’re paying for, but the specifics of which things need to be inputted into the model.

The end result of this process is a series of API endpoints that you use in your app to display recommended products. After someone adds something to their cart – or maybe just when they’re viewing an item – you might make a request to the Recommend API\[^1\] that looks like this:

```
GET [https://api.algolia.com/recommend/v2](https://api.algolia.com/recommend/v2){# the product the user is currently viewingproduct_id: “23o8hri3u2tr8721yg”}
```

And you might get back something like this:

```
{recommended_product_ids: [2,45,68,211]}
```

And then you’d take those product IDs, get the necessary information about them (name, pictures, price, etc.), and display them in the “you should check these out” section. In case you were curious, [pricing](https://www.algolia.com/pricing/) is something like $0.60 per 1,000 requests.

This is the basic gist of what buying an ML model is like. Beyond recommendation systems, you can buy models for computer vision, natural language processing, and a lot more.

## OpenAI as an ML selling business

OpenAI sells ML models, just like [Google](https://cloud.google.com/automl), or [Algolia](https://www.algolia.com/), or [AssemblyAI](https://www.assemblyai.com/), or any other number of startups in this space. Very simple! The main difference (outside of the research thing – see below) is that OpenAI’s models are really, really good. There are 3 “big” models they advertise but more are available when you dive into the documentation.

### OpenAI GPT

You’ve most likely [heard of this one](https://technically.substack.com/p/whats-gpt-3). GPT is a text generation model – you give it a prompt, and it gives you back a sentence, paragraph, essay, whatever you ask for. The most recent version is [GPT-4](https://openai.com/product/gpt-4), released a few weeks back.

![rihanna superbowl performance](<media/af6f524f26f93ec8ed4b2ba4bb6d5b3bd4d07902-1440x934.png>)

You can use GPT-4 through OpenAI’s [ChatGPT interface](https://chat.openai.com/) – where you write a prompt almost as if you were sending the model a text message – or [via API](https://platform.openai.com/docs/guides/chat).

### OpenAI DALL-E

Instead of generating text, DALL-E generates images. Like GPT, you prompt it and it responds in kind.

![astronaut riding horse](<media/02d802e527eecdcce108ab71a350ab84a3cee9ab-1308x1534.png>)

Also like GPT, DALL-E is available both as a simple UI from OpenAI, or as [an API for developers](https://openai.com/blog/dall-e-api-now-available-in-public-beta). I asked DALL-E to generate a new logo for Technically…not great.

![technically dev logos](<media/1fd2d43d7038e2c34f35791ce38761bb8b2eaf78-2048x983.png>)

### OpenAI Whisper

[Whisper](https://openai.com/research/whisper) is OpenAI’s third and final model available to the public – it’s built for **transcribing audio to text**. It works for a bunch of different languages, and can even transcribe from a language other than English _to_ English. Whisper seems to be a lot less popular than GPT or DALL-E – I even noticed a sort of “advertisement” for GPT within the Whisper UI:

![text davinci playground](<media/984b49e3f7ca7548a41d5103069354f93cffac2a-2048x1207.png>)

Whisper is the only major OpenAI model that’s [open source](https://technically.substack.com/p/whats-open-source). You can [check](https://github.com/openai/whisper) [out the GitHub](https://github.com/openai/whisper) [here](https://github.com/openai/whisper).

### Other OpenAI models

Beyond the big 3 advertised on their homepage, there are a few more OpenAI models you can use via API:

-   [Embeddings](https://platform.openai.com/docs/models/embeddings) – a sort of “middleware” model to convert text into numbers you can use in other models.
-   [Moderation](https://platform.openai.com/docs/models/moderation) – a set of models to detect whether text is threatening, sexual, stuff like that.
-   [Codex](https://platform.openai.com/docs/models/gpt-3) – a now deprecated (read: old and unsupported) model for generating code for software engineers. Now part of GPT.

OpenAI has also open sourced a bunch of models for anyone to use, including Whisper above.

## OpenAI as a research company

A confession: I’ve slightly misrepresented OpenAI thus far. Because while they _are_ at least _technically_ a company that makes money by selling ML models, there’s a lot more to the puzzle. Consider how OpenAI describes themselves:

![openai mission statement](<media/de92b4ed884ec4fed1974c15d14d25742e82af28-1302x260.png>)

Or the [Wikipedia](https://en.wikipedia.org/wiki/OpenAI) description of OpenAI:

![openai description](<media/22b24f41ee0912444ad251ca3274816793a08da3-1346x212.png>)

A bit of history: back in 2015, a combination of researchers, entrepreneurs, and companies like AWS formed a non-profit called OpenAI, with the goal of doing **AI research**. The group committed $1B in donations; here’s the [original blog post](https://openai.com/blog/introducing-openai). From then on, they basically focused on recruiting the best possible talent in AI research, competing with other labs like [Google Brain](https://research.google/teams/brain/), [The Allen Institute](https://en.wikipedia.org/wiki/Allen_Institute_for_AI), and [Deepmind](https://www.deepmind.com/) (now also part of Google). It’s a popular adage that AI researchers are more expensive than NFL quarterbacks (I cannot verify this statistically).

Every few months, OpenAI would release some sort of free playground to work with the research they were doing, like [OpenAI Gym](https://openai.com/research/openai-gym-beta) for reinforcement learning back in 2016. GIFs from Gym would go viral because they were this hilarious stick figure who often looked like he was hurtling across space and time:

![every months openai](<media/47b78647bc4012885160af3aa60783ab3308da97-545x469.gif>)

Their primary cost started to become compute power: these state of the art models were just incredibly expensive to train. They spent $8M just on [training](https://technically.dev/universe/training) in 2017! Anyone who was in the AI scene around this time can tell you that the “OpenAI vibes” were very unique: tech hadn’t really seen a research lab this well funded that had attracted such powerful talent. Maybe since Bell Labs?

Things started to change in 2019 when a few things happened:

-   Microsoft announced they were investing $1B into OpenAI (!)
-   OpenAI transitioned from a non-profit to something called a “capped-profit company”
-   They announced that they were going to start commercializing their models

In other words, they began transitioning – or at least expanding – from a research company to a company company. The capped profit thing basically stipulates that investments into OpenAI can only start making you once they’ve generated 100x returns _for_ OpenAI. In other words, if you invest $1M, once that $1M makes OpenAI $100M, _then_ you can start earning returns on that $1M. It’s an unusual structure, but it allowed OpenAI to start raising a lot more money.

The Microsoft relationship was key, because it allowed OpenAI to manage their compute spend. We don’t know the figures, but the assumption is they had really steep discounts on Azure, Microsoft’s [cloud](https://technically.dev/universe/cloud) platform. In January of this year, there was a _really_ big announcement: Microsoft was [investing a lot more money](https://www.theverge.com/2023/1/23/23567448/microsoft-openai-partnership-extension-ai) (maybe $10B, nobody is sure) into OpenAI, a lot in the form of Azure credits so OpenAI could keep spending tons on training.

Today, most of OpenAI’s new releases aren’t [open source](https://technically.dev/universe/open-source), and there’s a clear focus on commercialization. [Pricing](https://openai.com/pricing) is generally on a per use basis, and they’ve even got a page focused on [customer case studies](https://openai.com/customer-stories). Oh and by the way, if all of this wasn’t interesting enough: Elon Musk was on the board.

So what does OpenAI do? Well, it’s sort of a research company, sort of an ML model provider, and some other things too.
