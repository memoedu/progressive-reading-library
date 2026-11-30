# What does Snowflake do?

Snowflake sells a powerful cloud data warehouse for analytics and data science teams.

Snowflake is a cloud [data warehouse](https://technically.dev/universe/data-warehouse). Data teams use it to store and query their analytical data.

You may have noticed that Snowflake now calls themselves the “AI Data Cloud.” 2 years ago it was called just the “Data Cloud” and before then I’m sure some other name. Do not let any of this marketing distract you from what Snowflake actually is, which is a data warehouse with several fun toys attached to it.

## Refresher: what’s a Data Warehouse?

A data warehouse is a specially designed [database](https://technically.dev/universe/database) that holds analytical data. It’s built to handle long, complicated queries written by data scientists, analysts, and machine learning engineers. 

If you’re iffy on what data warehouses do, now would be a good time to read [the original post here](https://technically.dev/posts/whats-a-data-warehouse). It covers:

-   Why we use separate databases for our apps vs. analytics
-   How data gets into a warehouse via [ETL or ELT](https://technically.dev/posts/whats-etl)
-   Typical types of analytical queries

Part of where data warehouses get confusing is what they actually are. And the answer is that a data warehouse involves both:

-   A different place to store your data (a separate database server)
-   A different way of storing data (new data sources, structures, etc.)

Most companies with data teams will have at least two separate places where they work with data: their [production database](https://technically.dev/universe/production-database), and a data warehouse. The production database only has data that’s relevant to the core operations of their app (users, business concepts, etc.). The data warehouse, on the other hand, might have copies of their production data, payment data, website traffic data, and lots of other stuff - [whatever the data team wants to analyze](https://technically.dev/posts/how-do-product-analytics-work). 

![transactional vs analytical](<media/7add6b0fea9300b9e74e1ea3a8a894ab529b4b9e-1267x826.png>)

There’s a rich history to data warehouses, and the state of the art has been in constant change. For a while, teams ran their data warehouses on top of the same database software that powered their [production databases](https://technically.dev/posts/the-details-production-databases), like PostgreSQL. For the past 10 years, the Hadoop ecosystem was all the rage (from personal experience, a very thorny proposition).

Today, most startups (and increasingly big companies) are using **cloud native, fully managed data warehouses**. When you buy something like Snowflake or BigQuery, they take complete care of infrastructure, and you don’t need to manage any servers whatsoever. 

The basic highlights:

-   Fully managed infrastructure (don’t need to touch servers, automatic scale, etc.)  
-   Pay per use model: usually $/storage and amount of data queried
-   Slick browser-based user interfaces for managing permissions and data

These are completely taking over the market –  Snowflake was [the largest tech IPO literally ever](https://edition.cnn.com/2020/09/16/investing/snowflake-ipo/index.html) (lol). 

## Selling storage and compute

At its core, Snowflake is just a data warehouse as a service, and there are many of them (BigQuery, Redshift, etc.). We’ll run through the major components of it but just keep in mind that a very similar set of paragraphs could be written about BigQuery too.

When you get right to it, the “product” that Snowflake offers is really just a place to store your analytical data, and then [query](https://technically.dev/universe/query) it. Here’s how they break down their product offering:

![Snowflake architecture diagram showing compute and storage separation](<media/8686ec7cde19248043c7bb9b8481f8b54160ffb4-1154x1132.png>)

### The separation of storage and compute

One of the major innovations of modern [cloud](https://technically.dev/universe/cloud) data warehouses is the separation of storage and compute. Recall that what makes a data warehouse unique is that it’s built for big ass, complex, long queries. As such, having those queries _run_ on their own [servers](https://technically.dev/universe/server), servers separate from the servers that the data is stored on, can improve performance by quite a bit.

In Snowflake, storage is separated from compute:

-   **Storage**: Snowflake takes care of how your data is stored: they optimize it, compress it, deal with [metadata](https://technically.dev/universe/metadata), etc. all behind the scenes
-   **Compute**: Snowflake allows you to create any number of “virtual warehouses” to run your queries on

A “virtual warehouse” in Snowflake is basically a dedicated server for running analytical queries. You can create and configure any number of them right in the Snowflake [UI](https://technically.dev/universe/ui):

![new warehouse dialog](<media/8686ec7cde19248043c7bb9b8481f8b54160ffb4-1154x1132.png>)

It’s obviously a bit confusing that Snowflake chose to name these “warehouses” since Snowflake itself is a data warehouse, and for that their marketing team deserves a slap on the wrist. If you’re wondering what those _credit_ things are, stay tuned.

In summary, the thing to keep in mind here is that your queries are running on different servers than your data is stored on. That allows Snowflake to:

-   **Optimize how your data is stored** behind the scenes without worrying how they expose it to you (cheaper for them, faster for you)
-   **Scale up your query resources infinitely**. Need to run a huge giant massive query? Just create a new virtual warehouse or two. Don’t need them anymore? Shut them down!
-   **Separate individual query performance, so that long running queries don’t affect the performance of other ones you’re running**

In practice, not every Snowflake user will ever create multiple virtual warehouses, but the architecture here is what’s important.

## Accessing your Snowflake data

Snowflake gives you a lot of different ways to query and access the data you’ve got stored in their systems. Here are a few of the major ones. To reiterate, these aren’t necessarily differentiated from other warehouses.

### 1) Through the Snowflake UI

Snowflake has a web interface that you can access through your browser. Among other things, it lets you create worksheets where you can write [SQL](https://technically.dev/universe/sql) against your warehouse. We’ll go more in depth on this UI in the next section.

### 2) Through the [Snowflake Python SDK](https://docs.snowflake.com/en/user-guide/python-connector.html)

If you’re using Python for Data Science, you can access your Snowflake data through [their Python package](https://pypi.org/project/snowflake-connector-python/). Like most database wrappers for programming languages, it’s not all that impressive: it’s mostly just a few functions for [authentication](https://technically.dev/universe/authentication) and then executing queries. Here’s an example of a simple query:

```
conn = snowflake.connector.connect( ... )cur = conn.cursor()cur.execute('select * from products')
```

### 3) Through their command line interface (SnowSQL)

Though this is apparently technically built on top of the Snowflake Python package, [SnowSQL](https://docs.snowflake.com/en/user-guide/snowsql.html) is Snowflake’s command line interface (CLI) for interacting with your Snowflake data. If you want to use your [Terminal](https://technically.dev/universe/terminal) to write queries, this is how you’d do it. 

![terminal warehouse created](<media/b54e797f5c137d24f8b9b6a7c7e3c59e9d5b6e2a-680x327.png>)

### 4) Other connectors and drivers

Outside of just the Python connector (probably the most developed option among connectors), Snowflake provides others for [JavaScript](https://technically.dev/universe/javascript), Go, .NET, PHP, Java, etc. The use cases for those programming languages are a bit more up in the air – it’s possible you might need to access Snowflake data as part of an operational [Machine Learning](https://technically.dev/universe/machine-learning) model in more application focused languages like these, but I’m not sure.

#### 😰 Don’t sweat the details

If any of these specifics go over your head, just keep in mind that there are several different ways to actually access your Snowflake data, from good ‘ol SQL to native programming language packages.

## Snowsight, the Snowflake UI

One of the best parts of Snowflake vs. old data warehouses is how rich and powerful the web interface is. From snowflake.com you can log into your account and do so many things.

You can look through your data, down to specific tables and columns:

![snowflake table view](<media/13b20178bc6abefacca28b0d4a526faf18a8197c-2048x1250.png>)

You can write SQL queries in a Snowflake feature called Worksheets:

![snowflake sample data](<media/9086000edc2c23300b846bcec4d9f1f0cdde83db-2048x1261.png>)

Looking through and adjusting administrative information settings, like analyzing your usage, is simple:

![aws usage dashboard](<media/fe0c06ec9c9c8ee58f01eb045017d9c80722d707-2048x1248.png>)

## The Snowflake marketplace

One of the more interesting features of Snowflake is it's marketplace. It's a place where Snowflake users can find interesting datasets, data applications, and other data products that can be easily used in their Snowflake environment.

There are basically two main types of data in the marketplace:

-   **Public, free datasets** – like lookup tables (finding zip codes and such), medical data, weather, public stuff like that.
-   **Proprietary connections with other tools** – like connections to Hubspot and Mixpanel.

The public datasets are whatever, they’re not that hard to find and upload yourself. But the second category here is pretty interesting, and hints and Snowflake starting to make its way into the data moving business. The basic idea is that if you’re using something like Hubspot, they’re storing your marketing data in their internal databases; connecting it with Snowflake makes some carbon copies of that data in your warehouse, no configuration required.

![hubspot crm platform](<media/e9a505413cb0fc62addba831e971b3578213faf7-2048x1432.png>)

Outside of the data marketplace, there’s a confusingly similar Snowflake feature called **partner connect**. Based on the [documentation](https://docs.snowflake.com/en/user-guide/ecosystem-partner-connect.html), it seems like partner connect is a way to get free trials of related software like [dbt](https://www.getdbt.com/) or [Domo](https://www.domo.com/), while automatically integrating those accounts into Snowflake.

![partner connect categories](<media/d027b914e4197ce5d88a9fa80f2e3acd36215817-2048x1228.png>)

## Snowflake's AI capabilities

As I've always said, no company is immune from the overwhelming urge to put AI into their products. And Snowflake is no exception. In 2024, they launched [Snowflake Intelligence](https://www.snowflake.com/en/news/press-releases/snowflake-unveils-snowflake-intelligence-the-future-of-data-agents-for-enterprise-ai/): it lets business users create 'data agents' that can analyze their Snowflake data and take actions on it using natural language, without requiring technical knowledge or coding skills. TBD on how well these actually work. But it is interesting to note Snowflake's desire to reach a wider audience within organizations - not just data scientists and engineers, but also business analysts and other non-technical users who need insights from data.

TBD on how well these actually work. But it is interesting to note Snowflake’s desire to reach a wider audience within organizations - not just data scientists and engineers, but also business analysts and other non-technical users who need insights from data.

## Snowflake pricing

A quick, small note on [how Snowflake prices](https://www.snowflake.com/pricing/), as it’s a bit of a topic in the community. In theory, one of the great benefits of a cloud data warehouse is that you only pay for what you actually use, instead of having to outlay millions of dollars in fixed costs on a farm of servers. Snowflake, though, charges you for a unit called **a credit**: 

![snowflake edition comparison](<media/b75efc1a70d156c996166b0c124567699bcc15a6-2048x1255.png>)

So what are you buying here exactly? 

Each resource in Snowflake – be it storing data, querying it, or using the cloud services around it – costs you in terms of [credits per hour](https://docs.snowflake.com/en/user-guide/credits.html). For example, if you’ve set up a virtual warehouse to query your data (recall: this is what Snowflake calls their servers used for compute), and you choose the “X-Small” size, this will cost you 1 credit per hour. If you’re on the standard plan, that comes out to $2/hr, which seems reasonable.

The credit model is somewhat controversial. Some would prefer that Snowflake just charge you directly for the resources you’re using, and price each one out in its own specific way.
