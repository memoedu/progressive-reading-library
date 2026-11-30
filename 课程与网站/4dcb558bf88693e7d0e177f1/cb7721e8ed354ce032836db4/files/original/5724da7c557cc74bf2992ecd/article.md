# What does Elastic do?

Elasticsearch is a popular open source database for storing and searching unstructured data.

## The TL;DR

[Elastic](https://www.elastic.co/) is the commercial company behind Elasticsearch, a popular open source database for storing and searching unstructured data.

-   Companies collect loads of **unstructured data** in the form of logs, requests, sessions, server metrics, etc.
-   Elasticsearch is a **database** to store that data, and a **search engine** to easily comb through it
-   Unlike MongoDB or MySQL, Elasticsearch is an **analytical database**, not a production one
-   Elasticsearch is commonly used with **Kibana**, its sister **data visualization tool**

Elasticsearch is a highly popular option for use cases around log management, typically for larger companies. The company behind the open source software [went public](https://www.cnbc.com/2018/10/05/elastic-estc-ipo-stock-makes-debut-on-nyse.html) back in 2018 and has seen impressive growth, reaching $1.27 billion in revenue for 2024 — more than tripling their $400M figure from 2020 \[1\] From Elastic's most recent 10-K filing: Our total revenue was $1.267 billion, $1.069 billion, and $862.4 million for the years ended April 30, 2024, 2023 and 2022, respectively, representing year-over-year growth of 19% for the year ended April 30, 2024 and 24% for the year ended April 30, 2023..

## Another database? Some taxonomy

Yet another [database](https://technically.dev/universe/database)!? Yes, my dear readers, another database. But Elasticsearch isn’t like other databases; it’s **use case specific**, meaning it was designed for doing specific things with particular types of data. One of its flagship features is also **built-in search** (hence the name), which is now becoming common in the [NoSQL](https://technically.dev/universe/nosql) database world, but was novel when it first released. To understand _any database_, you first need to understand why teams use it, and it’s there we begin this installment of Technically.

### OLTP vs. OLAP databases

Broadly speaking, there are two [types of databases out there](https://technically.dev/posts/the-beginners-guide-to-databases). 

**(1)** The first category is used to **power the apps that we know and love**: they store information about us, our profiles, and any content related to us, like our Tweets on Twitter or our emails on Gmail. These are known as OLTP databases – an acronym for OnLine Transactional Processing – and they’re optimized for many small queries in quick succession with few joins. MySQL, PostgreSQL, Redis, and MongoDB are all (primarily) OLTP databases.

**(2)** The second category is used to **store long term data and analyze it**. That analysis can be business related – like wondering what revenue is this month – or operational, like figuring out which [Kubernetes node](https://technically.dev/posts/whats-kubernetes) is causing the app to keep crashing today. These are known as OLAP databases – an acronym for OnLine Analytical Processing – and they’re optimized for fewer, more complex queries with many joins. Snowflake, BigQuery, and Elasticsearch are all OLAP databases.

Elasticsearch fits into this latter category. Companies typically don’t use Elasticsearch as their primary data store backing their apps. It won’t store user information or anything mission critical to the actual app the company sells. It usually won’t interact with your [web app](https://technically.dev/universe/web-app) directly. Instead, it’s primarily for storing **performance-related data** and **analyzing it down the road**.

#### 🔍 Deeper Look

While Elasticsearch is _primarily_ used as an OLAP database, some teams do use it to power [user facing search experiences](https://www.elastic.co/app-search/) (think: searching your emails or past tweets). This use case is somewhere in between OLTP and OLAP.

### Structured vs. unstructured data

Data usually comes in two forms: **structured and unstructured**. Structured data is organized into familiar table structures, like you’d see in Excel, while unstructured can just be giant blobs of text or other similar data. A user in your [production database](https://technically.dev/universe/production-database) is structured:

![structured data](<media/8e96d35094a7ba5eba9eb0f8a7feb0696ca9c245-1328x210.jpg>)

While a log that your [server](https://technically.dev/universe/server) sent when there was an error can be unstructured, or even just a bunch of loose text:

```
[kafka.log][INFO] Retrying leaderEpoch request for partition logs-0 as the header reported an error: NOT_LEADER_FOR_PARTITION
```

Generally, [SQL](https://technically.dev/universe/sql) databases like MySQL or Snowflake are best for storing structured data (be it transactional or analytical), while NoSQL databases like MongoDB or Redis are best for storing unstructured data. Elasticsearch is an unstructured data store.

![nosql vs sql](<media/f17944807c02e7a73032bf1142241a2aef09d1f1-2048x1280.jpg>)

So with the above, admittedly rudimentary taxonomy in mind, and the understanding that Elasticsearch is an analytical database used for unstructured data, we can dive into what teams actually _use it for_. 

## Elasticsearch’s primary use cases

Elasticsearch’s primary use cases revolve around things that commonly need, you guessed it, search. One big theme centers around [infrastructure](https://technically.dev/universe/infrastructure) management, but teams also use it for security and even user facing search engines.

### 1) Application and server logs

Your application – as well as the server(s) that you run it on – shoot out tons and tons of logs. They’re basically just text that say what’s going on, like “we’re installing this” or “this thing failed” or “we’re starting up this program.” But in those logs, my friend, is gold. When things go wrong and you’re trying to figure out why, these are some of the first things engineers will turn to. 

With Elasticsearch, you can stream your logs from the source, store them indefinitely (or set a retention window), and search them granularly. In this screenshot, the user is searching for logs that relate to their [Kafka cluster](https://technically.dev/posts/whats-kafka-and-what-does-confluent-do) with the word “error” in them.

![metrics explorer](<media/a8dda68e9be4ee60aa577c53529e1b5e53a85151-1000x562.png>)

#### 🚨 Confusion Alert

Note that the screenshots in this section are actually of Kibana, not Elasticsearch. You can think of Elasticsearch as the backend that stores the data and powers search, while Kibana is the frontend for visualization and UI / filtering. They are almost always a package deal.

### 2) Infrastructure metrics

If you’re running your application on complex infrastructure like [Kubernetes](https://technically.dev/posts/whats-kubernetes), or really any distributed system, developers will collect [metrics](https://technically.dev/universe/metric) on the performance of each individual element in that system like [CPU](https://technically.dev/universe/cpu-processor) usage or utilization. Elasticsearch allows you to store that data and use Kibana to visualize it hierarchically.

![metrics explorer](<media/2f96fca727b1a0124024d6d4475692945e1542d8-1366x768.png>)

### 3) SIEM

SIEM stands for Security Information and Event Management, and it’s the practice of documenting and analyzing any access to your internal systems. At larger organizations, IT admins look at logins from external computers and other data points to find patterns and prevent breaches. You can store this type of data in Elasticsearch and easily visualize and filter it in Kibana:

![siem hosts](<media/f14c339efab0c3b584f9184447f7ce72fc127282-1000x562.png>)

These are 3 primary examples, but there’s so much more you can do with Elasticsearch. Elastic has a [great post on their blog](https://www.elastic.co/blog/found-uses-of-elasticsearch) explaining some of the cool stuff their users do with the product.

## The ELK Stack and Elastic’s business model

### The Elastic or ELK stack

While Elasticsearch is the database and search engine here, it’s meant to be used as part of a **stack** of other related, [open source](https://technically.dev/universe/open-source) tools. Elastic calls it the Elastic stack \[2\] From Elastic's most recent 10-K filing: Our platform is built on the Elastic Stack, a powerful set of software products that ingest data from any source, in any format, and perform search, analysis, and visualization of that data., but long time readers will recall that they used to call it the [**ELK Stack**](https://www.elastic.co/what-is/elk-stack) which is...a name. It used to stand for **Elasticsearch, Kibana, Beats, and Logstash**, or in other words their acronym department is out to lunch? Anyway, it’s worth understanding the 3 tools in there that aren’t Elasticsearch:

-   **Kibana**

[Kibana](https://www.elastic.co/kibana/) is an open source visualization tool meant to be used on top of Elasticsearch. It’s really most accurately described as the frontend for Elasticsearch, and makes it much more interactive. You can search and filter in the [UI](https://technically.dev/universe/ui), build visualizations and graphs, and even do [Machine Learning](https://technically.dev/universe/machine-learning) like anomaly detection. Most everyone using Elasticsearch is also using Kibana.

![web traffic dashboard](<media/9d85e0c652c976b4303f3d68437eef1378b03d55-1094x616.png>)

-   **LogStash**

[LogStash](https://www.elastic.co/logstash/) is a utility for helping you actually _get_ your data into Elasticsearch. You install it on the servers from which you desire to send data from, and it helps you collect that data, transform it, and then send it to your Elasticsearch cluster. It has pre-built connectors for common log formats and can infer structure that helps you store this stuff in Elasticsearch properly. No screenshots here, as it’s a [headless tool](https://technically.dev/posts/whats-headless-e-commerce).

-   **Beats (not by Dre)**

You can think of [Beats](https://www.elastic.co/beats/) as a lightweight version of Logstash. [It does the same thing](https://www.elastic.co/guide/en/beats/filebeat/current/diff-logstash-beats.html#:~:text=Beats%20are%20lightweight%20data%20shippers,of%20operational%20data%20to%20Elasticsearch.&text=Logstash%20has%20a%20larger%20footprint,from%20a%20variety%20of%20sources.) – help send data from your sources to Elasticsearch – but it’s a series of smaller, single purpose utilities instead of a bigger general purpose one. The smaller size and ease of use can be beneficial if the data you’re sending to ES is simple.

### Elastic’s business model

All of the ELK stack products are open source and free, if you so desire to run them on your own infrastructure. Elastic makes money in the same way as most commercial open source vendors like [Confluent](https://technically.dev/posts/whats-kafka-and-what-does-confluent-do) or [MongoDB](https://technically.dev/posts/what-does-mongodb-do) – by charging you to abstract the infrastructure and run it for you. There’s a lot of configuration that goes into self hosting this technology and [fine tuning it to your use cases](https://www.elastic.co/guide/en/elasticsearch/reference/current/size-your-shards.html), and a lot of teams don’t want the hassle.

![elastic pricing](<media/ad47e250841023a329ad9f6ccb89f534ea2217e8-1456x863.jpg>)

Using Elastic’s [cloud](https://technically.dev/universe/cloud) product, you pay for the infrastructure you use (more money for larger VMs, etc.). They have a few [tiers of plans](https://www.elastic.co/pricing/) that start at $20/mo or so and go way up to hundreds of thousands of dollars.

Elastic Cloud has grown significantly, now accounting for 43% of total revenue in 2024 — up from just 22% in 2020 \[3\] From Elastic's most recent 10-K filing: For the years ended April 30, 2024 and 2023, Elastic Cloud contributed 43% and 40% of our total revenue, respectively.. The majority of new customers are choosing Elastic Cloud rather than self-managed deployments. For enterprise customers, Elastic will [deploy](https://technically.dev/universe/deploy) these products on your own infrastructure or do a [hybrid managed cloud situation](https://www.elastic.co/ece/).

### Elastic's competition + license change

The search and [analytics](https://technically.dev/universe/analytics) space is a crowded one, and Elastic has a good deal of competition particularly from major cloud providers.

Most notably (and egregiously) is Amazon, who has a history of drama with Elastic, specifically free riding on Elastic’s open source software and contributing 0 back to it (which they also did with MongoDB et al). Essentially, AWS launched their own managed version of the open source Elasticsearch software and didn’t collaborate at all on it \[4\] From Elastic's most recent 10-K filing: Amazon has launched an open source project called OpenSearch based on a forked version of the Elastic Stack, which is licensed under Apache 2.0, and rebranded their existing Elasticsearch Service as OpenSearch Service..

Elastic sued them (!) for trademark infringement in 2021, and led Elastic to [change their license](https://www.elastic.co/blog/why-license-change-aws) to prevent things like this from happening in the future. Though Elastic recently decided to change their license back to a more permissive one, OSS license switches is a trend we’ve seen a lot of the past few years: Hashicorp, Redis, and MongoDB to name a few.
