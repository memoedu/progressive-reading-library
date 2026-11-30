# What's the Modern Data Stack?

The new set of tools data teams use to get their jobs done.

## The TL;DR

[The Modern Data Stack](https://technically.dev/universe/the-modern-data-stack)™ (MDS) is a new-ish set of tools that data teams are using to collect, transform, explore, and make use of their company’s data. 

-   Although the data team as we know it is a relatively modern concept, there’s a rich history of data-related software and stacks
-   _Older_ data stacks were run mostly on **[open source](https://technically.dev/universe/open-source)** data stores, hosted **on premises**, and required tons of configuration and maintenance
-   The _modern_ data stack focuses on **speed and simplicity**: [serverless](https://technically.dev/universe/serverless) cloud data warehouses, easy [cloud](https://technically.dev/universe/cloud)\-based SaaS tools for modeling, and native integrations with other tools
-   The MDS has become a bit of a meme in the data community for growing into an **overused marketing gimmick**

In this post we’ll cut through the marketing noise and focus on what’s _actually important_ about the MDS, how it helps data teams be more effective, and what specific tools people are using to do that.

## What is a data stack in the first place?

Data teams exist, more or less, to build knowledge at your company. It’s their job to figure out what’s going on with the business, what might happen next, and how that information can help teams like Product, Marketing, and Sales make more money and such. So when we talk about a **data stack**, it just means what tools these teams use to get their jobs done.

There are a million ways to cut the data stack, but generally it will fit into a few categories:

-   Something to **pull in data** from where it’s generated
-   A place to **store** your data
-   Something to **transform** your data with
-   Something to **visualize and analyze** your data with

Yes, it turns out there’s a lot of logistics involved with “simple questions” like [can you pull last month’s revenue for me](https://motifanalytics.medium.com/why-cant-you-pull-data-real-quick-318f90024712)? 

#### 🔍 Deeper Look

For a deeper dive into specific tools that data teams use for their data stacks, check out our “What Your Data Team Is Using” post here.

Let’s break these down a bit more.

### 1) Something to pull in data from where it’s generated

Problem number 1 when you want to analyze data is that the data is nowhere to be found. Typically, [analytics](https://technically.dev/universe/analytics) questions like “_how much revenue did we do this month?_” require integrating data from multiple sources – perhaps in our case Stripe and our [production database](https://technically.dev/universe/production-database) with user information. More generally, important data gets generated in a ton of tools your company might be using:

-   Salesforce
-   Hubspot
-   Stripe
-   Facebook Ads
-   Zendesk
-   …you get the idea

When you use these tools to categorize a lead or answer a support question, that’s generating data that sits in a [database](https://technically.dev/universe/database) owned by the SaaS provider. And to analyze that data _alongside_ other data, you need to get it out of there and into your [data warehouse](https://technically.dev/universe/data-warehouse). You’ve also probably got data that your company’s application is generating – like who your users are and what they’re doing – that you’ll want in there too.

### 2) A place to store your data

You need somewhere to put all of that nice, useful data we’ve been talking about. The simple answer here is a database: but what _kind_ of database? Generally there are two categories:

-   [**OLTP**](https://technically.dev/posts/the-details-production-databases) [**databases**](https://technically.dev/posts/the-details-production-databases): made for _applications_, small and quick queries
-   [**OLAP databases**](https://technically.dev/posts/whats-a-data-warehouse): made for _analytics_, long and multidimensional queries

You don’t want to use the same type of database for your application and you do for your analytics, because your queries for each are so different. Special purpose analytics databases help data teams run their queries faster and more efficiently, without having to worry about impacting whatever application their company sells.

You’re probably familiar with the “data warehouse” – a type of OLAP database that’s becoming increasingly standard. But let’s not get ahead of ourselves.

### 3) Something to transform your data with

The data you’re pulling in from your systems is rarely (read: never) in the exact format you want it to be in. From the [Technically post on ETL](https://technically.dev/posts/whats-etl):

> _Here’s what a typical transform workflow might look like:Remove dollar signs from the “order\_value” column (clean) →Fill in missing values in the “username” column with “anonymous” (clean) →Aggregate orders on a monthly basis (transform) →_ _Join order data to user data to get shipping location (transform)_ _Typical _[ETL](https://technically.dev/universe/etl)_ workflows can have tens or even hundreds of these kinds of transformations per dataset._

You can transform your data with [SQL](https://technically.dev/universe/sql), Python, or any other language – no matter what you use though, you’ll need some sort of system and [server](https://technically.dev/universe/server) for running this stuff, notifying you when it fails, [debugging](https://technically.dev/universe/debugging), etc.

### 4) Something to visualize and analyze your data with

Once your data is in the format and place it needs to be, it’s time to analyze it. There are a lot of different _types_ of analysis:

-   Exploratory, open ended analysis
-   Ad hoc question answering (“can you cut the data this way for me?”)
-   Dashboards and regular reporting
-   Building ML models
-   Building data apps

Each requires, or at least benefits from, some degree of specialized tooling. Data Scientists need somewhere to write one off SQL queries, but also a place to build and maintain charts, which might be a separate place from where they share experiment results, and so on and so forth.

The sum of all tools required for the above (plus maybe a few others) makes up **the data stack**.

## The old (legacy) data stack

To talk about a _modern_ data stack implies that there’s an _old_ data stack. Generally, the steps were the same but the tools were different. A few highlights (or lowlights, depending on if you were around):

-   **Oracle** – for storing and moving data around
-   **Teradata** – an on-premise data warehouse
-   **Hadoop** – a set of tech for storying and querying large datasets
-   **Trifacta** – [ETL](https://technically.dev/universe/etl) tool \[1\] Thank you to Technically reader Ashwin for pointing out that historically, Trifacta specifically marketed themselves as \*circumventing\* legacy ETL tools. Today, I think ETL has a much broader, looser meaning and it’s fair to include Trifacta’s main value prop – “data prep” – under that umbrella
-   **Informatica** – ETL tool

Outside of Oracle, you probably haven’t heard of any of these tools. And if you have, you are either an ancient data scientist, a disgruntled former stakeholder of an ancient data team, or worse, an equity research analyst. 

#### 🖇 Workplace Example

If you want to understand the kinds of companies we’re dealing with here…Teradata has an entire page on their website dedicated to headlines about their 40 year history. Here’s a particularly thoughtful, practical one from 2019: “Teradata celebrates 40 years of delivering technology innovation.” Riveting.

Anyway there are a few themes that tie these tools together:

-   **On premise**: the tools are software that you set up and run in your own data center, as opposed to accessing over the internet
-   [Open source](https://technically.dev/universe/open-source) <strong>(ish)</strong>: Hadoop is open source, and was one of the big building blocks of data from 2006-2015 (RIP)
-   **Highly complex**: getting these tools set up and configured was a real hassle

These themes touch on another important theme: _real_ analytics was mostly reserved for larger enterprises with significant resources to put towards data. Think banks, insurance companies, etc. This was also mostly before the cloud really existed…which brings us to the modern data stack.

## The modern data stack: all about cloud

The modern data stack basically just applied cloud philosophy to the data stack. Instead of large, highly configurable, on premise software, companies started using cloud-based, easy to get started with, more opinionated software. Tools in the modern data stack are:

-   **Cloud first** – your data sits on someone else’s servers in the cloud; no need to manage your own, deal with upgrades, etc.
-   **Simple** – products are designed to get started with quickly and require minimal configuration; you should be able to get something working in a single sitting

It’s worth noting that the old data stack didn’t suck because anyone _wanted_ it to: technology has just progressed, a lot.

So what does all of this mean in practice? Let’s run through our 4 pieces of the data stack again:

### 1) Something to pull in data from where it’s generated

[Fivetran](https://www.fivetran.com/) is the classic here, with open source competitor [Airbyte](https://airbyte.com/) up and coming. With Fivetran you just connect your source (let’s say Stripe) and your destination (let’s say your data warehouse), and then set up your syncs. You can configure how often you want your data to get moved, what you want to keep and throw out, and even configure alerts for when things go wrong.

![salesforce connection details](<media/75a7de7a989604662e555d8c525edd4df884710c-2048x926.png>)

Fivetran is entirely cloud based, which means you don’t need to set up or manage servers to do this data moving. Airbyte can be [deployed](https://technically.dev/universe/deploy) on premises, but also has a cloud option you can pay for.

### 2) A place to store your data

Gone are the days of Oracle and Teradata: in the modern data stack, teams use cloud based data warehouses. Quoting from the [Technically post about data warehouse details](https://technically.dev/posts/the-details-data-warehouses):

> __Snowflake_ probably has the lead in terms of enterprise adoption (according to my very scientific conjecture). Here’s what the basic _[UI](https://technically.dev/universe/ui)_ looks like:_Snowflake_ highlights (i.e. what make it unique) include:Support for diverse file types (Parquet, Avro, other random names)High quality permissioning and data sharing capabilitiesCredits-based pricing model, charging for _[query](https://technically.dev/universe/query)_ run time_

Getting started with Snowflake is literally as easy as signing up on their website – no [infrastructure](https://technically.dev/universe/infrastructure) required. You also get a nice query UI so you can write SQL in your browser. Everything is designed to be powerful, but also simple to get started with. 

  
_Credit: Carto_

![snowflake sql query](<media/f622e4e1507e0f0a6e402d74d49ccd8f0edf1c81-1100x632.png>)

Outside of Snowflake, [BigQuery](https://cloud.google.com/bigquery) and [Redshift](https://aws.amazon.com/redshift/) are also popular. There was a whole to-do about [data lakes as data warehouses](https://technically.dev/posts/whats-a-data-lake), but that hype seems to be dying down now.

### 3) Something to transform your data with

[dbt](https://technically.dev/posts/what-does-dbt-do), that’s it.

Speaking of which, if any of you are trying to write more, I gave [a talk at their conference](https://www.youtube.com/watch?v=_Qx8PYrVFNU) recently about how to write better blog posts.

### 4) Something to visualize and analyze your data with

There’s so much to cover here, and a lot of legacy baggage from old BI tools. Suffice it to say that there are a million ways to analyze and chart your data. My personal favorite is [Hex](https://hex.tech/) – like other tools in the modern data stack, it’s cloud based and incredibly easy to get started with. 

![querying writing python](<media/f88a5f19f0b254a73d44e7d950b710b80c99fa4f-1491x846.gif>)

You get a UI for querying and writing Python, collaboration via comments and multiplayer, beautiful charts, and more.

\---

**So to sum it all up**: the modern data stack is a new wave of tools that moves analytics to the cloud and focuses on simple, intuitive interfaces. 

But the line between new and old is blurry, and _many_ companies in the so-called modern stack have been _way_ overusing the term: just search “modern data stack” and you’ll see a truly remarkable amount of spam content and countless Google ads. Stay vigilant, my friends. Until next time.
