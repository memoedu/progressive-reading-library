# What does dbt do?

dbt (no capitals) is a tool for transforming and organizing data in your warehouse.

## The TL;DR

[dbt](https://www.getdbt.com/) (no capitals) is a tool for **transforming and organizing data in your warehouse**. It helps data teams get raw data ready for analysis and impact.

-   **Data models** are the core of effective data teams – they map business concepts onto cleaned, organized data
-   dbt helps data teams use SQL to **build useful, documented data models** that the rest of the company can benefit from
-   Core concepts in dbt: **models**, **docs**, **seeds**, and **runs**
-   dbt isn’t quite like anything on the market, and they’ve **partnered with tools across the spectrum**

The [open source](https://technically.dev/universe/open-source) dbt product has seen almost fanatical levels of support from the engineering and data community; they also recently raised a [$150M Series C](https://technical.ly/philly/2021/06/30/dbt-labs-series-c/). 

## What’s a data model exactly?

#### 🔮 Dependencies

Understanding dbt will be _a lot_ easier if you get comfortable with [what ETL is](https://technically.dev/posts/whats-etl) and [what teams use for it](https://technically.dev/posts/the-details-etl). You’ll also want to be familiar with the concept of a [data warehouse](https://technically.dev/posts/whats-a-data-warehouse).

dbt is quite simply a tool for building data models. If you’re on a data team, you probably know what that means. But alas, my dear audience, if you’re not, it may be unfamiliar. You’ve heard of machine learning models, but what’s a data model?

### The age of the simple warehouse

First, the fundamentals. In [a previous post](https://technically.dev/posts/the-details-etl), we talked about data integration:

> _Every company has this idealized vision of a data science and analytics team, with full visibility into how the business is doing, how the product gets used, how experiments are performing, super good looking and funny people, etc. The problem with getting there (and this is part of why data teams don’t get hired until later in the company lifecycle) is that the actual, cold hard data that you need to answer important questions typically lies all over the place. And it needs cleaning._ 

The process and discipline of gathering data from original sources, cleaning it, and getting into a warehouse is a tedious, ongoing process, and it’s a lot (most?) of what early data teams spend their time on. 

Traditionally, there was a three step process for getting that done: you’d first **extract** the data from the source, then **transform** it in flight to clean and ready it for analysis, then **load** it into your data warehouse. Transformation was done in flight, because putting raw source data into the warehouse _first_ wasn’t financially or technically feasible.

Today, though, as data warehouses have gotten easier to use, cheaper, and we’ve [separated storage from compute](https://www.snowflake.com/blog/elasticitycomputeandstorageseparation/), the paradigm is changing – companies are just funneling source data directly into their warehouses, and then working with it there. This is called **ELT** (because the transformation is happening after the load). And this is _very important_, because it makes data transformation as simple as writing SQL in your warehouse. 

### “Analysis” ready data

Source data – or in other words, what your [production database](https://technically.dev/universe/production-database), events, or even Stripe customers look like – is usually very different than the format you’d want for analysis. You might be capturing event data that looks like this:

![resource event table](<media/0eac08b33145dcae6d0e9d1a33ca6319036686c7-1302x386.png>)

How do you get from _this_ to answering a question like “what’s our most popular product?” or “what do our retention numbers look like?” 

The answer is **transformation** – data teams write intermediate [SQL](https://technically.dev/universe/sql) queries that format this data in a way that makes it easier to answer those high level questions. A few examples of those kinds of transformations:

-   Aggregating all of the different types of product events into one table
-   Re-formatting your Stripe data to show MRR by month
-   Grouping website visits into “sessions” for easier analysis

Mature data teams will have hundreds of these kinds of transformations. When you group all of these together, you’ve got what we call a **data model**. Having a well thought out, accurate, documented data model is the eternal struggle for today’s data teams. And it’s very hard! Data constantly changes, the business constantly changes, and analysis needs do too. You can think of a model as consisting of a few things:

**A mapping from the business domain to data**. Businesses have concepts like users and revenue. But what do those actually _mean_? Is a user someone that signed up for the product, or someone that paid for the product? Does revenue include the startup credits that your marketing team gives out? 

**SQL queries that transform and clean data**. Data will often be dirty from the source, and need cleaning. That in addition to the queries that organize and name things into their business context will make up the bulk of your model SQL. 

**Documentation on what things mean**. How do I find how many users we have? What does “address\_redacted” mean? Why are there two tables that have data on our organizations? A good set of documentation helps analysts know where their queries should be pulling from and how. 

### Data team structure

Before diving into the dbt product, a final note on data team structure and who is actually using these models. Data teams are fluid, and there’s no one size fits all on how they’re structured. But here are a few profiles that might exist:

-   **Data engineer** – build complex data pipelines, connect [databases](https://technically.dev/universe/database), etc.
-   **Data scientist** – build predictive [machine learning](https://technically.dev/universe/machine-learning) models 
-   **Data analyst** – SQL based analysis, deeper questions
-   ****[Analytics](https://technically.dev/universe/analytics)** engineer** – build data models
-   **Business analyst** – build dashboards

Model-wise, it’s usually the analytics engineer and the data analyst working on building models, while (also) data analysts and business analysts might consume that model. You can think of the data model as a **defined interface** (or [API](https://technically.dev/universe/api)) built by the data team for consumption by the rest of the company. 

## The dbt product: core concepts

[dbt](https://www.getdbt.com/) is a toolset for building data models. It lets data teams run SQL to build models, add documentation to each table, run tests to ensure data quality, and many other nice things. The major _output_ of a dbt project is a command you can run (literally, `dbt run`) that runs your SQL and builds or updates tables in your warehouse.

![data warehouse diagram](<media/ebd7205255ce8d2eefd504672feb9727b6c70f9a-1854x1491.jpg>)

### The model

If there’s one thing to remember about dbt, it’s the model. A model is just a SQL file, usually for one big SQL [query](https://technically.dev/universe/query). You might have one model to format your Stripe data into monthly increments, and one to aggregate your marketing site events into a more readable format. Models can also build on top of each other – you might have a “core” model to do some lower level cleaning, and then another model that uses it to build the table you need.

Each dbt model has to end up creating something: either **a table** in your warehouse, or **materialized view**. If you’re not familiar with the latter, think of it as a saved query. Most teams will create a new project or [schema](https://technically.dev/universe/schema) in their warehouse, and have all of their dbt models result in new tables or views in that schema. Your “stripe\_monthly” model could be configured to create a table called analytics.stripe\_monthly. 

#### 🔍 Deeper Look

Even if you _could_ run this SQL elsewhere and store views directly in your warehouse, one of the benefits of dbt is having **all** of your data model code together in one place, versioned via git.

### Documentation

Your data model isn’t worth anything if people can’t use it. dbt gives you the ability to document each table, and even each column within each table, with names, descriptions, and data types. The output of [dbt’s docs command](https://docs.getdbt.com/reference/commands/cmd-docs/) is a big JSON blob, but if you pay for dbt’s [cloud](https://technically.dev/universe/cloud) product, they give you a nice [frontend](https://technically.dev/universe/frontend) to view and interact with those docs. You can also [serve them locally](https://docs.getdbt.com/reference/commands/cmd-docs/) on the open source version.

![dbt mrr model](<media/a64ac622ebc14f42afe98924f0c900ac62d08b4e-2500x1474.png>)

Writing SQL in dbt is great, because they provide some really convenient utilities. One example is a [**macro**](https://docs.getdbt.com/docs/building-a-dbt-project/jinja-macros/): you can use macros to templatize repetitive SQL, just like you would in code. Another one: dbt provides a magical little utility called a **reference**. If any of your models want to [reference other models](https://docs.getdbt.com/reference/dbt-jinja-functions/ref/), you can write ref(‘some\_table\_name’) and dbt will automatically figure out which order to run things in (see below).

### Tests

Like software, data needs to be unit tested to make sure everything is as expected, nothing is missing, there aren’t duplicates, etc. dbt lets you write [column by column tests](https://docs.getdbt.com/reference/commands/test) to check for null values, specify only certain allowed values, and validate unique primary keys. 

### Seeds

If you have external data that you need to bring into your warehouse – like a CSV that maps addresses to zip codes – you can do that with [dbt’s seed command](https://docs.getdbt.com/docs/building-a-dbt-project/seeds/). This is a pretty easy way to basically upload CSVs into your warehouse as tables.

### Runs

Everything in dbt culminates in a **run**, which is basically just a fancy way of running all of your SQL. When you type dbt run, it calculates that cool dependency graph we talked about above, and automatically figures out which SQL queries need to run in which order. 

![lineage graph](<media/057a6750921f20e24a72fd36c2f010462838bf00-2500x1332.png>)

In a more general purpose [ETL](https://technically.dev/universe/etl) tool like [Airflow](https://airflow.apache.org/), you’d need to build this ordering yourself.

Generally, teams will schedule dbt runs (i.e. run every model) to happen twice a day or so. [You can do that with cron](https://technically.dev/posts/the-details-etl), or if you’re paying for dbt cloud, they’ll do it for you.

## The dbt ecosystem and cloud model

One of the confusing things about dbt is where it fits into the broader data ecosystem. It’s not quite an ETL tool, it’s not a warehouse, so what is it? Who do they compete with? Let’s start with what dbt is _not_.

**dbt is not a data warehouse**. dbt doesn’t store any data, and it is not a database. It interacts with your [data warehouse](https://technically.dev/universe/data-warehouse), and pulls data from it to build new tables and views.

**dbt is not a full service ETL tool**. dbt is SQL only – you cannot write or schedule Python, Scala, etc. You can’t run Spark jobs. You don’t have granular control over the dependency graph. [You can use dbt together with Airflow](https://www.astronomer.io/blog/airflow-dbt-1) quite nicely.

**dbt is not Looker or Tableau**. dbt has no visualization capabilities, nor does it have a native language for exposing attributes to end users. Looker and dbt have partnered on [a bunch of content](https://info.looker.com/webinars/faster-data-modeling-with-looker-and-dbt-2).

<strong>dbt is not (yet) a full service testing</strong> [framework](https://technically.dev/universe/framework). While dbt does let you run tests against your data, it’s not a fully featured unit testing or data diff tool. Datafold [recently wrote about a dbt integration](https://www.datafold.com/blog/datafold-dbt-integration/). Having said that, they’re working on improving it, and a community member recently [built a package](https://hub.getdbt.com/calogica/dbt_expectations/latest/) that integrates with [Great Expectations](https://greatexpectations.io/).

Having said all of that, I doubt that this will all remain true forever. The nature of data tools has been to expand horizontally. Snowflake has been explicit in their goal to grow into a platform (not just a data warehouse), and my hunch is this will continue to be the norm – and so dbt, too, will likely end up needing to grow the product suite to match. 

Finally, two interesting tidbits for your amusement:

**dbt is open source**. They have a paid cloud product that gives you a few nice features – a frontend for docs, scheduled runs, etc. – for a fee. They’re still experimenting with it, and it’s definitely a little janky to use. 

**dbt is not actually a company**. dbt is actually made by a company called [Fishtown Analytics](https://www.fishtownanalytics.com/), a data consultancy that developed dbt internally while they were, well, consulting. _Edit: since I wrote this,_ _they renamed the company “_dbt labs_” and it is no longer a consultancy._
