# Databricks is apparently worth $100B. What do they even do?

What we should really be asking is “What does Databricks not do?”

If you’re like me, you are probably a little bit confused about Databricks.

To the innocent onlooker, it sometimes feels like they are _constantly_ announcing some new fundraising round, multiple times per year, each with a comically larger valuation than the next. Their most recent of these comically large valuations [is $100B](https://www.databricks.com/company/newsroom/press-releases/databricks-raising-series-k-investment-100-billion-valuation) (yes, one hundred billion), making them one of the 5 most valuable private companies in the world. At this point, Databricks has raised so many funding rounds that they are running out of letters in the alphabet to designate them (this is their Series K, by the way).

All of this begs the obvious question. **What does Databricks actually do?**

It’s not like their website headline clears things up at all.

![AI data platform ad](<media/c916d39dfd218886e614e190f3af5d9fe0faaf8f-1600x473.png>)

*Why are there three periods in the headline, but no period after the subhead?*

What is a data intelligence platform? Judging by the imagery, you’d be justified to believe Databricks somehow got a $100B valuation by selling these:

![Shape sorting toy](<media/32c048aa8d3b43667e42f0c3789a151bc1439590-894x894.png>)

The magic eight ball says: don’t count on it.

I [first wrote about](https://technically.dev/posts/what-does-databricks-do) this frankly very odd company back in 2020, when they were only worth a paltry $6B. Here’s the TL;DR that I put atop the post:

> _Databricks sells a data science and [analytics](https://technically.dev/universe/analytics) platform – i.e. a place to [query](https://technically.dev/universe/query) and share data – built on top of an [open source](https://technically.dev/universe/open-source) package called Apache Spark.  
>   
> \- Apache Spark is an open source engine for **running analytics and [machine learning](https://technically.dev/universe/machine-learning)** across distributed, giant datasets  
>   
> \- Spark is notoriously **hard to run on your own [infrastructure](https://technically.dev/universe/infrastructure)** and companies often don’t have the expertise to do that  
>   
> \- Databricks provides a **managed service for running Spark clusters**, as well as notebooks for visualization and exploration, plus the ability to schedule pipelines  
>   
> \- More recently, Databricks has been **expanding the product portfolio** to include ML and data warehousing  
>   
> This is a pretty big company, all things considered - $6.2B was [their most recent valuation](https://www.cnbc.com/2020/06/16/databricks-prepared-for-recession-with-fundraising-real-estate-cuts.html), and they’re planning on going public in 2021._

A lot has changed since then (except the fact that Databricks is still private. _Planning on going public in 2021_. We all fell for that one). The world is awash in [Generative AI](https://technically.dev/posts/what-is-generative-ai). The entire corporate universe is uprooting their playbooks and shifting towards AI, OpenAI and Anthropic are worth hundreds of billions of dollars\[1\] By this all I mean is that someone was willing to buy their shares at this price. They are not “worth” hundreds of billions in the sense that a Rolex, or say a bar of gold, is “worth” their respective prices., and NVIDIA is selling [GPUs](https://technically.dev/posts/whats-a-gpu) faster than they can make them.

This is all to say that Databricks is no longer just The Spark Company™. Over time, they’ve become simply a one stop shop for everything related to a company’s data, from [training](https://technically.dev/universe/training) models to storing data to building pipelines with it. Like Snowflake, they are positioning themselves as the **all-in-one “data universe”** where anything you’d conceivably want to do that involves any sort of data can be done, no other vendors required. And, of course, AI stuff.

What does this all-in-one magic playland consist of? One could break it up into 4 categories:

1.  **Storing** data
2.  **Moving** data
3.  **Analyzing** data
4.  **AI** stuff

I’ll go through each of these in more depth so we can figure out what this company actually does.

The thing that you have to understand about all of this, before we dive in, is that Databricks has quite literally dozens of SKUs. These are just the high-level categories, each containing several SKUs within:

![Databricks Platform snapshot](<media/04758a6100b65edf834fca9d3666591518f3e6ef-1600x653.png>)

Remember, anon, most of these do not matter. They are the corporate equivalent of lovebombing, aimed at overwhelming the Fortune 500 customer with so many gadgets, names, and features that they can’t help but think “wow, Databricks has it all.” Because that is why the Fortune 500 customer buys Databricks in the first place: it has it all.

## Moving data

This is the section I’ll spend the least time on, since it was covered in depth the [first time I wrote about Databricks](https://technically.dev/posts/what-does-databricks-do). This part of the business is essentially unchanged. Engineers need to move data from place to place, all the while transforming and cleaning it to make it useful. Databricks [does this for you](https://www.databricks.com/product/data-engineering) by taking a popular open source [framework](https://technically.dev/universe/framework) – Apache Spark – and making it a lot easier to use, plus eliminating the need for you to manage your own infrastructure.

## Storing data

This is an area where the Databricks product offering has evolved quite a bit since 2020. At the time, they were toting this sort of experimental thing called the “Lakehouse” – it was a combination of a [data lake](https://technically.dev/universe/data-lake) and a [data warehouse](https://technically.dev/universe/data-warehouse) that was supposed to be faster and cheaper than each individually:

> _Moving more into the analytics and BI realm, Databricks recently released a pretty interesting solution that lets you query your data lake as if it were a data warehouse. For a quick refresher, data lakes are big, unstructured places for you to store raw data really cheaply, while warehouses are for structured data that needs to be queried quickly. The new [Delta Lake](https://databricks.com/product/delta-lake-on-databricks) product purports to give you data warehouse speeds when querying your data lake, so you can keep storage costs really low._

Fast forward to today, and they are marketing it explicitly as a Snowflake-competitive [data warehouse](https://www.databricks.com/product/databricks-sql):

![Databricks SQL landing page](<media/c7e75b0a0bd0af2fa822955d016ed19604f2533e-1600x757.png>)

Just based on documented features alone, this product has come a long way since 2020 and is now an actually legitimate place to store your analytical data. If you believe [surveys like this](https://www.clouddatainsights.com/the-rise-of-data-lakehouses-in-an-ai-driven-era/), a majority of “IT leaders” (?) plan on moving to these kinds of Lakehouse architectures over time.

As of 2025, it is not only _analytical_ data that you can store in Databricks. Following [their $1B purchase](https://www.databricks.com/blog/databricks-neon) of managed [database](https://technically.dev/universe/database) company Neon in May, Databricks now offers a [production](https://technically.dev/universe/production) data store as well. Recall that production databases like Postgres power the day to day operations of your business and apps, while analytical data is more for analysis, training AI models, data science, things like that. I wrote about why [Databricks might have made this acquisition](https://read.technically.dev/p/technically-dispatch-why-databricks?r=44h0yc) a few months ago, if you’re curious.

Remember, all of these things feed into each other. Moving data in Databricks is easier if you store your data in Databricks. Both make it easier to analyze your data. Speaking of which:

## Analyzing data

This was another foundational area for Databricks in 2020 that I probably should have focused more on in my post. Here we are talking about Data Science: prepping, analyzing, and modeling data to help the business make better decisions (or even power product experiences, probably not but I said it). Anecdotally, several of the engineers in my network who use Databricks mostly think about it through the analyzing data lens.

![NYC taxi trips analysis](<media/5e74e1c77a5cdad5cdadf0e23a5a4205695af457-1532x964.png>)

Databricks provides a fully managed experience for doing day to day data science work. There are a few SKUs worth mentioning here:

-   [Notebooks](https://www.databricks.com/product/collaborative-notebooks), essentially an IDE for data science. Here you can write your Python/R/Scala code, see interactive visualizations, share with your teammates, all of those things.
-   [Dashboards](https://docs.databricks.com/gcp/en/dashboards/visualizations), where you can build and pin recurring views that are important to the business, like revenue, or things that exist solely to torture your marketing department, like MQLs.
-   [Apps](https://www.databricks.com/product/databricks-apps), so you can turn your data into interactive apps that your whole team can use. So they can just adjust the date range on the chart instead of Slacking you to do it.
-   All of this runs on servers they manage in the [cloud](https://technically.dev/universe/cloud), so you don’t need to deal with managing your own infrastructure.

The point is not that any of these products are unique (they’re not) or better than independent competitive alternatives (they’re not), but that all of this stuff is _together_, in one place. Where you store your data is where you move your data is where you analyze your data.

## AI stuff

The section you’ve all been waiting for, and if we’re being honest probably the bulk of why this latest valuation is what it is. _Databricks is an AI company, stupid._ In fact here is [their CEO’s tweet](https://x.com/alighodsi/status/1957795160416309717) explaining why they raised this most recent round:

![Ali Ghodsi Databricks tweet](<media/9aefb4c5cc8534e8a8a6fad48cc41c9a36f1e7da-1194x594.png>)

The current lens they want you to view their AI stuff through is that of **agents**. Which is, of course, a meaningless hype word, but let’s essentially call them somewhat autonomous pieces of software that use AI to do things for your customers. The quintessential example here is the customer support bot, etc.

![AI agent system landing page](<media/20b5407112e030bd9143710615e9d5d32c83abed-1600x677.png>)

So what do you get from Databricks to build these agents? Well they’ve quickly assembled a medley of minimum viable AI products:

-   [A solution](https://www.databricks.com/product/machine-learning/mosaic-ai-training) for **training and fine-tuning** custom AI models (built on top of [their purchase of Mosaic in 2023](https://www.databricks.com/company/newsroom/press-releases/databricks-completes-acquisition-mosaicml))
-   [A solution](https://www.databricks.com/product/model-serving) for **deploying** those models so customers can actually use them.
-   Their “[Agent Framework](https://www.databricks.com/product/machine-learning/retrieval-augmented-generation)” which is essentially just their RAG feature. This helps you build better models by getting more of your data into them.
-   Their [Vector Search](https://www.databricks.com/product/machine-learning/vector-search), because remember, every single company will eventually sell you a [vector database](https://technically.dev/universe/vector-database).
-   The rest of the Databricks platform that helps here too: storage, data prep / pipelines, notebooks, etc.

And then there’s this [Agent Bricks](https://www.databricks.com/product/artificial-intelligence/agent-bricks) thing. It’s confusingly marketed but I believe the best way to understand it is as an “agent platform” – essentially a lot of little tools that you might need to build a particular kind of agent.

![How Agent Bricks works](<media/8c45b6e39c2bd89fe4de325887e293fe1bb3d332-1600x796.png>)

I love this janky [video demo](https://www.youtube.com/watch?v=VEYYgy0HrqM) they put together where you can hear the cars rumbling in the background. If anyone from Databricks is reading this, please fix the vertical alignment here.

![Recommendation button](<media/74ce7f48b5f70929db7fc58f64cd5f5a3304992b-742x116.png>)

## So what does Databricks do?

I believe the question to be incorrect. What we should really be asking is **“What does Databricks _not_ do?”**
