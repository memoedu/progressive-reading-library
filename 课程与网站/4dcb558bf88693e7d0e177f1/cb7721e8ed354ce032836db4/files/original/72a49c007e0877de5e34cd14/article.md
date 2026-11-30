# What's DuckDB?

Meet the world's friendliest database (allegedly).

Data people are enamoured with DuckDB. The duck-themed database is suddenly everywhere–embedded in [analytics](https://technically.dev/universe/analytics) software and in the data pipelines of Fortune 500 companies. It’s downloaded over [40 million times per month](https://duckdb.org/library/duckcon-opening/).

The creators, a company by the name of DuckLabs, call it the “[world’s friendliest SQL database](https://youtu.be/L_lttD-d1wc?t=51).” So friendly, apparently, that [AWS](https://technically.dev/companies/aws) recently acquired DuckLabs to the tune of **<<redacted>>**.

So, what is it?

## Databases, served two ways

First, a recap. Broadly, there are two main types of [relational databases](https://technically.dev/universe/relational-database): transactional and analytical. Transactional databases are good at recording frequent changes to an application’s data–someone likes your post, the database updates. Transactional systems store rows together so you can grab or update a whole record cheaply.

Analytical databases are good at crunching large amounts of data–how many likes did Kim Kardashian get on her posts this year? That’s _a lot_ of data. Analytical systems excel at these types of questions because they store each column together, so a [query](https://technically.dev/universe/query) touching three columns out of two hundred reads only those three.

_(Please, send just a crumb of likes for this post…)_

Most databases you’ve heard of use a _[client](https://technically.dev/universe/client)\-server_ model: you, an application developer, fire up a database _server_ somewhere (often in the cloud) and connect to it using a _client_, like your application. The app connects to the remote database using its native protocol, then sends queries to the database server to execute.

_In-process_ databases run all the data storage and processing inside a host application’s process, rather than as a separate server; a remote connection to a client is not required.

![A two-by-two of database types. Columns transactional and analytical, rows client-server and in-process: PostgreSQL and MySQL top left, Snowflake, BigQuery and Redshift top right, SQLite bottom left, DuckDB bottom right.](<media/e04006056ba45c0c1d475d26f4439e8177eee83a-1288x872.png>)

## Enter the duck

This brings us to DuckDB– a whimsically named, in-process, analytical database. DuckDB is maintained by [DuckLabs](https://ducklabs.com/), a company with academic roots in the _Centrum Wiskunde & Informatica,_ a research institute in Amsterdam and the birthplace of Python. You can run it just about anywhere by downloading a single file, without the irritating setup. Listen closely, and you can hear DuckDB fans frothing with joy: “it just works!”

DuckDB has benefited _bigly_ from the rise of coding agents. From the AWS blog announcing their acquisition of DuckLabs:

“And what works for everyday queries also (unsurprisingly) works very well for agents because agents behave a lot like people when interacting with data. They poke. They experiment. They run exploratory analysis on small data sets before figuring out what they really want to do. DuckDB ends up being naturally optimized for [AI agents](https://technically.dev/universe/ai-agent) to use.”

Point Claude Code at a huge CSV file and you’re likely to see `installing duckdb` in your [terminal](https://technically.dev/universe/terminal). It’s fast, powerful, and simple for agents to use without much user direction.

Human or clanker, DuckDB users have a lot in common. Here are a few of the most popular use cases.

### Local analytics on files

DuckDB shines for local analytics, using the processing power of your local machine to explore and analyze datasets. DuckDB can query files directly in a variety of formats without requiring the user to load the file into a database first, making the analytics lifecycle faster than setting up a database server, building an ingestion pipeline, attaching your client, and _finally_ writing a query.

For example, say you have a file of events occurring in a web application:

![A ten-row table of raw web events with columns event_id, user_id, event_type, page and timestamp, the event_type cells colour-coded for page_view, click and signup.](<media/6efdc3fd51194eb5d72358fa43e6be97debc091d-1260x848.png>)

The data itself can exist in a wide variety of _tabular_ formats: comma-separated values (CSV), Parquet files, or good old-fashioned Excel. It could be physically on your local machine, served via an [API](https://technically.dev/universe/api), or hosted in cloud object storage like Amazon S3.

DuckDB doesn’t care. You can answer questions like “how many pageviews landed on the pricing page?” without moving data yourself–DuckDB handles it for you. This is a big ducking deal. You don’t need to run a database server and build an ingest pipeline just to start exploring a dataset.

Notice how in the query below, DuckDB reads directly from an S3 storage bucket. This is just one example of DuckDB’s simplicity: querying a remote dataset using the processing power already on your local machine.

```
SELECT COUNT(*) AS pricing_pageviews
FROM 's3://my-bucket/events.csv'
WHERE event_type = 'page_view'
  AND page = '/pricing';
```

“Where do I actually run this [SQL](https://technically.dev/universe/sql)?” you ask. You can use DuckDB just about anywhere, from Jupyter notebooks to the command line interface, or even in a [browser](https://shell.duckdb.org/#). Or, if you don’t want to think about installations or SQL syntax at all, just tell your coding agent to do it. Claude, Codex, and company are adept users of DuckDB.

In terms of scale, DuckDB can comfortably crunch through hundreds of gigabytes (Kim K’s Insta data, probably) on most modern MacBooks. Of course, a beefier machine helps, but it isn’t necessary. The DuckLabs team even completed some pretty gnarly benchmarks [running DuckDB on a MacBook Neo](https://duckdb.org/2026/03/11/big-data-on-the-cheapest-macbook)–Apple’s entry-level laptop with a meager 8GB of memory. Thanks to DuckDB’s excellent _larger-than-memory_ workload processing, it can tame files that are much larger than the memory on your local machine.

### In-browser queries with WebAssembly

Some web applications are slow, and some are fast. Historically, business intelligence tools are some of the slow ones.

Yes, older tools _can_ be fast, given the right tuning. But, it depends(™). In many cases, the query engine still lives on the server–no matter how fast it is, your experience of speed will always be capped by requests and responses flying back and forth over the network. Even fast systems like [Snowflake](https://technically.dev/companies/snowflake) and Google BigQuery can only return results as fast as the network will allow.

The über-fast, interactive [web apps](https://technically.dev/universe/web-app) you use nowadays (looking at you, Figma) often use WebAssembly. WebAssembly, or Wasm, lets you run code from fast languages like C++ or Rust directly in the browser, including DuckDB!

DuckDB-Wasm changes where query execution happens. Interactions like filtering and scrubbing run right on your machine instead of round-tripping to a server. These are real queries, run by DuckDB in the browser itself. This is only possible because DuckDB is an in-process analytical database—you cannot stuff Snowflake into the browser.

A common pattern is to run an initial query on the server-side database engine, persist the results as a table in DuckDB-Wasm, then wire up the front-end to run live queries against that copy—so new slices and pivots stay fast and local.

![Two architectures compared. Classic BI: the dashboard in the browser sends a query to a BI server and warehouse and waits on the network for results. With DuckDB-Wasm: one initial query loads the warehouse results into a DuckDB cache inside the browser, and the dashboard then filters and pivots against that copy locally.](<media/eeeb1d0c23968447af8d5c76973033748e37c372-2048x1190.png>)

Modern business intelligence tools like [Evidence](https://news.ycombinator.com/item?id=39385801) use DuckDB-Wasm to bring this kind of instant interactivity to the browser. There are practical limitations, of course, but who wants a Prius for a dashboard when you could drive a Ferrari?

### Running as a cloud data warehouse

If DuckDB is so fast and powerful, why not use it as a [data warehouse](https://technically.dev/universe/data-warehouse)? You know data warehouses; they store and process all of your data in the cloud to do the single most important thing in the modern workplace: _generating insights._

Turns out, several companies thought this was a clever idea. My former employer, [MotherDuck](https://motherduck.com/), is one of them (disclaimer). By building on DuckDB as the core engine of the cloud data warehouse, MotherDuck can do some very novel things with an incredibly old category of software.

One of these is the _hypertenancy_ architecture. Instead of many users sharing compute resources (“multitenancy”), MotherDuck users (or their agents) get their own dedicated DuckDB compute nodes. In short, this means that many users can query the same data without contending for compute resources. This model makes for superbly fast, cost-efficient analytics.

![MotherDuck's hypertenancy layout: an AI agent and two human users each routed to their own dedicated DuckDB compute node, with all three nodes reading the same shared storage.](<media/0659d032839d8867047a19b2708a4af0e1fb482f-2048x1203.png>)

Speaking of animal-themed software companies, [PostHog recently](https://posthog.com/blog/why-we-rebuilt-our-data-warehouse) shared their migration from ClickHouse (another analytical database) to DuckDB for their data warehouse product.

Challenges with ClickHouse’s tooling ecosystem and sharing resources across many users led them to implement DuckDB, offering their end users a much friendlier, more extensible data warehouse. They even built _DuckHog,_ a DuckDB extension that allows users to query data in the cloud data warehouse using compute power from their local machine.

PostHog implemented DuckDB without “forking the codebase or painful UDF deployments.” Translated: _this thing is way easier to build and maintain._

When such vaunted, zoological companies bet the farm on DuckDB, you can be sure there’s something worth quacking about (alright, that’s it). And if you don’t believe me, just ask your neighborhood coding agent.
