# What's a Data Lake?

A Data Lake is an unstructured place to put data.

## The TL;DR

A **[Data Lake](https://technically.dev/universe/data-lake)** is an **unstructured place to put data**. It’s usually meant for long term storage and infrequent querying. 

-   Companies are collecting more data than ever before (yada yada), but not all of it gets used immediately
-   A data lake is a place to **drop data**, in an unstructured format, usually for long term storage
-   Data lakes are easiest to understand **in contrast to data warehouses**, where schemas are defined in advance
-   A new trend is seeing data lakes **act as quasi data warehouses**, and it’s possible the categories might...merge?

You’ll often see data lakes as part of those infamous infrastructure diagrams that nobody (myself included) understands. So it’s worth understanding why companies use them, and where they fit into the [modern data stack](https://technically.dev/posts/what-your-data-team-is-using).

## Use cases and background

To get into why a company might use a [data lake](https://technically.dev/universe/data-lake) – and how it’s different than a [data warehouse](https://technically.dev/universe/data-warehouse) – we need a better sense of what kinds of data companies are working with. _Generally_, you can think of companies as generating and working with two broad categories of data:

### 1) Structured operational data

Most companies generate relatively simple data from their day to day operations. A few examples:

-   Data about your users (for [authentication](https://technically.dev/posts/how-does-authentication-work) and beyond) and organizations
-   Data about products you’re selling and orders your customers make
-   Every SaaS app has a [production database](https://technically.dev/posts/whats-a-web-app) with useful information to analyze
-   Invoicing and payment data for your products

This kind of data is generally **structured**, generated at a **reliable cadence**, and not massive. It’s likely already being stored in a system that’s either your own (a [production database](https://technically.dev/universe/production-database)) or a 3rd party’s (e.g. if you’re using [Stripe](https://technically.dev/posts/what-does-stripe-do) for payments).

### 2) Unstructured data

Beyond the basic structured operational data you’re capturing, you might have other data that gets generated through the course of business that’s interesting to analyze. A few examples:

-   If your product involves any sort of text generation, you might want to store that text (e.g. Twitter stores the content of tweets)
-   Log data for any [server or application performance monitoring](https://technically.dev/posts/whats-devops)
-   Website click and pageview data
-   Granular product usage data

These types of data are generally unstructured and don’t necessarily fit well into a [relational data structure](https://technically.dev/posts/whats-a-relational-database) like a [SQL](https://technically.dev/universe/sql) database. And even if it _can_ fit into a structured [schema](https://technically.dev/universe/schema), the data might be either (a) too voluminous, or (b) being generated too quickly to go in your data warehouse (more on this later).

Once you’ve stored all this data, what do you do with it? Analytical use cases generally split into two categories (which, conveniently, can map to the categories of data above):

### 3) Operational, regular cadence, reporting

Companies have day to day questions they need to answer on a regular cadence:

-   How many users do we have?
-   How much revenue did we make this month?
-   What’s our churn rate?

The answers to these questions make their way to a graph on a dashboard somewhere, and get checked regularly by the data team, management team, and whoever cares about the answers. 

The _data_ that answers these questions usually comes from our first category of data in the Technically Taxonomy™, **structured data**. Knowing how many users you have will probably rely on your users table, revenue will come from a revenue table, etc. It’s unlikely that unstructured data has a bearing on your company’s core [metrics](https://technically.dev/universe/metric) \[1\] As companies get larger and teams get more specialized, this can change. For example, there might be a team at Twitter whose main KPI is increasing the number of words in each tweet, and as such, a core metric of theirs <em>will</em> rely on unstructured data (tweet text). But I can’t be worrying about that nonsense in this newsletter..

### 4) Project basis, ML, real-time 

Beyond regular reporting, there’s a lot more that companies do with their data! Teams might want to do a deeper analysis on a particular metric, build a [Machine Learning](https://technically.dev/universe/machine-learning) model to better understand the user base, or funnel real-time data that personalizes a piece of the product experience. 

Sometimes, the data that teams need to do this kind of deeper work is structured. When I was at my last job, I was tasked with building a model for understanding the churn profile of our customers, and it turned out that most of the useful data was the basic operational stuff that we already had stored. 

But a lot of times, it relies on that deeper, more detailed, unstructured data that companies collect. Twitter does something like this to surface trending topics: 

![afghanistan taliban kabul](<media/96bdc22ddac547cdbc6ef04862f0404e4083916f-782x1212.png>)

To do this (I’d guess), they’re looking through tweet content in real time.

## Data warehouses vs. data lakes

Now that we’ve got a better grounding around what data teams are doing to generate and use company data, the whole “data warehouse vs. data lake” discussion is going to make a lot more sense. The TL;DR is that:

-   **Data warehouses** are good fits for structured, regularly occurring data
-   **Data lakes** are good fits for unstructured, special use case data

#### 🧠 Jog your memory

[Data warehouses](https://technically.dev/posts/whats-a-data-warehouse) are special purpose databases built for storing and querying analytical data.

Let’s start with the technical definition that differentiates these two products, and then dive into why each is a good fit for its respective use case.

### 1) Schema on write vs. schema on read

When you adopt [a data warehouse like Snowflake, BigQuery, etc.](https://technically.dev/posts/the-details-data-warehouses) you need to define your schema up front (this is a general feature of any [relational database](https://technically.dev/universe/relational-database)). For example, if you want a table in your data warehouse that tracks information about your users, you need to decide in advance what the columns are, what data types they contain, etc. This is **schema on write**, e.g when you write (put) the data into the warehouse.

In a data lake, on the other hand, you can just throw data in there without any specific structure. It’s when you get data _out_ of the data lake that you need to define its schema so you can actually use the data. This is **schema on read**. 

#### 🔍 Deeper Look

Under the hood, most data lakes use **object storage** as the mechanism for storing data. It treats each “unit” of data as an independent object, with associated metadata and an identifier. That less structured mechanism makes it easier to scale and replicate across different data centers.

By the way, schema on read doesn’t refer to any specific product feature – it just means that you need to deal with your “messy” data when you pull it out of the data lake, as opposed to before you put it in. 

### 2) Regular reporting vs. special projects

The tradeoff between schema on write and schema on read is about **reliability vs. flexibility**. When you’re pulling data for your daily reports – and the [query](https://technically.dev/universe/query) you’re writing today looks awfully similar to the one you wrote yesterday, and the day before – the structure that the data warehouse provides is nice. But if you’re gathering and working with data for a one-off ML project, that overhead might not be worth your time. 

Schema on read is a tradeoff like any other. It means it’s easier to store data – because you don’t need to clean or structure it when you drop it in – but it leaves you with more work to do when analysis time comes. Having unstructured data sitting around without any schema can also lead to longer term data hygiene and governance issues. 

![data warehouse data](<media/74dc84a56ad52eaa6b3c109dfec2aacdee808c19-1643x1049.jpg>)

This is why – like most technology choices – the decision between warehouses and lakes comes down to use cases. If there’s one piece of wisdom I can leave you with, dear readers, it is this.

This is why in general, the question for most companies isn’t “data warehouse _or_ data lake” – instead, it’s about **how to use the two in tandem most effectively**. In SaaS at least, most startups will start with a data warehouse, and then potentially invest in a data lake once they’re generating more unstructured data and the company grows.

#### 🚨 Confusion Alert

If you’re seeing that “unstructured” keyword and wondering…isn’t this just [NoSQL](https://technically.dev/posts/whats-nosql) NoSQL is still a database – it’s _specifically_ for unstructured data, and usually supports production use cases. Data lakes are really just giant buckets for storing analytical stuff – they’re not made for running apps.

## Popular data lakes + DeltaLake

What data lakes do people actually use?

The most popular data lakes are just the native object storage products that each major [cloud](https://technically.dev/universe/cloud) provider offers. [AWS’s](https://technically.dev/posts/aws-for-the-rest-of-us) object storage solution – [S3](https://aws.amazon.com/s3/) (Simple Storage Service) – is probably the most widely used data lake right now. S3 is a general purpose product – your favorite apps probably use it to store profile pictures – but AWS has some [ancillary products and services](https://aws.amazon.com/big-data/datalakes-and-analytics/) that format it for use as a data lake, e.g. [LakeFormation](https://aws.amazon.com/lake-formation/?whats-new-cards.sort-by=item.additionalFields.postDateTime&whats-new-cards.sort-order=desc) lets you set data access policies for your data in S3.

In the [open source](https://technically.dev/universe/open-source) world, [HDFS](https://hadoop.apache.org/docs/r1.2.1/hdfs_design.html) – the Hadoop Filesystem – was one of the first data lakes to hit mainstream popularity. It’s a [framework](https://technically.dev/universe/framework) for setting up distributed file systems across multiple [servers](https://technically.dev/universe/server), and teams used it for storing unstructured data too. 

#### 🖇 Workplace Example

At DigitalOcean, we used HDFS as our data lake before eventually migrating to Snowflake. To manage the schema part, we used another piece of the Hadoop ecosystem, [Hive](https://hive.apache.org/), to organize the raw data into partitions and write SQL against it. The end result was chunks of data stored as objects in HDFS, and a system on top to query them as if they were a series of database tables.

![dfs health summary](<media/d2a65c4f75f3d9fed7488dd14f485977049fcc49-1301x744.png>)

Recently, some open source tech from [Databricks](https://technically.dev/posts/what-does-databricks-do) has been making waves. They call it [DeltaLake](https://databricks.com/product/delta-lake-on-databricks), and it purports to give you the best of data warehouses (structure) _and_ data lakes (unstructured, flexible). To quote myself:

> _“The new [Delta Lake](https://databricks.com/product/delta-lake-on-databricks) product purports to give you data warehouse speeds when querying your data lake, so you can keep storage costs really low. Logistically, Delta Lake is an open source layer that sits on top of your typical data lakes, like S3 or HDFS. I think [the open source version](https://delta.io/) is from _Databricks_ originally, but they seem to be deliberately obscuring that fact under the guise of a shell company called [LF Projects](https://lfprojects.org/). If only I ran a true crime podcast…”_

Whether this will last remains to be seen (see [this post about migrating from DeltaLake to Snowflake](https://www.netlify.com/blog/2021/08/10/how-the-netlify-data-team-migrated-from-databricks-to-snowflake/)), but it’s something to keep an eye on.
