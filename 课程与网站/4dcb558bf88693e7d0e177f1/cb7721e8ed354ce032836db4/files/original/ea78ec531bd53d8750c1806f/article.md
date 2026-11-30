# What does MongoDB do?

MongoDB is a highly popular unstructured, NoSQL document database for powering your applications.

## The TL;DR

MongoDB is a highly popular **document database** (i.e. NoSQL) for powering your applications.

-   **Every app** (give or take a few) is powered by a **production database**
-   These days, you can choose between something **structured** (SQL) or **unstructured** (NoSQL)
-   Document databases use **flexible schemas** – you just throw data in, and worry about structure later
-   MongoDB provides an **ecosystem** around its document DB – managed services, an IDE, analytics, search, and even vector search (among other things).

MongoDB is one of the OGs of what I consider the modern tech ecosystem (IPOd back in 2017), and powers apps at over 57,000 customers. But they're not a stodgy shop. Their cloud product ([Atlas](https://www.mongodb.com/products/platform/atlas-database?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)) has been growing like a weed recently , and their website actually (gasp) explains what the product does. So let's dive in and see what they're all about.

## A refresher – what’s NoSQL?

Although their marketing has moved away from the NoSQL moniker in recent years, the key to understanding MongoDB – and why they had such a major impact on the ecosystem – is to understand NoSQL.

#### 🔮 Dependencies

> If you haven’t yet, check out the Technically posts on relational databases and then NoSQL. This section will jog your memory, but to go in depth you’ll want to read these bad boys.

For most of technical history, apps were powered by relational databases. A relational database is all about **structure** – before you put any data into it, you plan out what your data is going to look like. What are my column names going to be? How will my tables relate to each other? What type of data will each column store? All of that information together is called a **schema**, and it’s the _sine a qua non_ of relational data. You’ll usually hear relational databases referred to as **SQL databases**.

(By the way, **SQL** stands for Structured Query Language, and it’s a category of mini-programming languages that people use to get data in and out of these databases. Rigid structure means that querying data is easy and straightforward.)

NoSQL, on the other hand, is exactly what you think it is – **unstructured**. Instead of rigidly defining what your data looks like before storing it, you just kind of throw it in there and worry about it later. Querying it is more difficult, but it’s a lot easier to scale horizontally to multiple servers. Here’s a quick snapshot of how these storage patterns differ:

![](<media/1ac937d4035b4c24985266d9d4dd86b5fbd08907-1415x1152.png>)

The thing about NoSQL is that those two people (Justin and Selin) don’t even need to have the same attributes. Justin can have a “favorite food” value, while Selin has a “hair color” one. In SQL, if one record has a column, all records in the table need to have that same column. You can imagine how that **flexibility** that NoSQL offers is convenient – but it also means that down the road, you have less predictability around what your data will look like Lately, more NoSQL databases have added the ability to create a schema – or add rigidity to your data – after the fact. More on this later. .

There are all different kinds of NoSQL databases – key value stores, wide column stores, etc. The most popular type, though, is called a **document store**, and it’s the core of how MongoDB works. The canonical “unit” – the main thing at play – is a document, which is just a collection of different keys and values. Here’s a document that represents my band:

```
{
```

```
    guitar_players: {
```

```
        justin_gage: {
```

```
            height: 5"3,
```

```
            weight: "wouldn't you like to know"
```

```
            },
```

```
        jake_mendel: {
```

```
            height: 5"11,
```

```
            weight: 170,
```

```
            axe: “mary kaye”
```

```
            }
```

```
        },
```

```
    drum_players: {
```

```
        chris_behrens: {
```

```
           height: 6"0,
```

```
           weight: 185,
```

```
           cymbal: “zildjian”
```

```
        }
```

```
    }
```

```
}
```

Each entry has a key (what does this data mean?) and a value (the actual data). For Jake, height is a key, and 5”11 is a value. At a higher level, guitar\_players is a key, and the entire entries for both Justin and Jake are the values. Notice how there’s really no structure at all to this – values and keys can be anything, data types don’t need to match, etc. This is the double edged sword of NoSQL.

## The basic MongoDB product

MongoDB [originally started as a company called 10gen](https://petedejoy.com/writing/mongodb) – and when they open sourced their document database in 2008, the idea of using a NoSQL database in production was still not quite widely accepted. It took until 2013 for them to rebrand to MongoDB, and by then, they had built out a proper product suite with cloud, backups, monitoring, and an enterprise offering. And that’s the MongoDB you’ve probably heard of today. We’ll start by running through the basic open source product, and then explore the broader suite and where MongoDB fits into the ecosystem.

## MongoDB is a document database

MongoDB basically invented the modern document database as we know it (commercially, at least). So let’s dive into what that is.

Like we covered above, a document database is just a series of keys and values. MongoDB has their own terminology for the **taxonomy** of data (i.e. what contains what):

-   A **document** is a series of keys and values. This might correspond to a single user.
-   A **collection** is a group of multiple documents. This might correspond to all of your users. It’s like a table in a SQL database.
-   A **database** is a group of collections, like the same name means in SQL databases.

You can read more about the information hierarchy in [their docs here](https://www.mongodb.com/docs/manual/core/databases-and-collections/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant).

## Interacting with MongoDB

Once you’ve got your database provisioned and ready to go, there are a few different ways you can actually interact with it. This is true of most databases (SQL too), but we’ll cover it here too:

-   [**The mongo Shell**](https://www.mongodb.com/docs/manual/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant) – you can write commands directly via your terminal, in JavaScript. Generally useful for setup, quick commands, and administrative tasks.
-   [**Drivers**](https://www.mongodb.com/docs/drivers/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant) – drivers let you write MongoDB queries in your favorite programming languages like Python and JavaScript. Synonymous with _client libraries_ (if you’ve seen that term around).
-   **GUIs** – you can interact with your MongoDB data through a graphical user interface on your local machine. MongoDB provides a free GUI called [Compass](https://www.mongodb.com/products/tools/compass?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant), but there are [other popular ones](https://retool.com/blog/the-best-mongodb-guis-in-2020/) like [Studio3T](https://studio3t.com/).

It’s all the same data behind the scenes, but depending on what context you’re interacting with your database in (testing, production, etc.) you might use one or all of these methods.

## What using MongoDB looks like

The lifecycle of a basic app is usually called **CRUD** – it stands for **Create**, **Read**, **Update**, **Delete**. These are the 4 things that most apps do, give or take. For the utmost simplicity, imagine a note taking app backed by MongoDB. Notes are stored in the database, and the app lets you:

-   **C**reate a new note (insert a new value into MongoDB)
-   **R**ead an existing note (find an existing value in MongoDB)
-   **U**pdate an existing note (edit an existing value in MongoDB)
-   **D**elete an existing note (remove an existing value in MongoDB)

To actually _interact_ with your MongoDB instance, you can use their CLI directly from your Terminal, or use a client library in your favorite programming language like JavaScript. If we’re building our note taking app, here’s a sample of Mongo commands we might use:

-   **C**reate a new note with \`[insertOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.insertOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\`
-   **R**ead an existing note with \`[findOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.findOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\`
-   **U**pdate an existing note with \`[updateOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\`
-   **D**elete an existing note with \`[deleteOne()](https://www.mongodb.com/docs/manual/reference/method/db.collection.deleteOne/?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant)\`

There are [hundreds of these commands](https://docs.mongodb.com/manual/introduction/) with all different types of filters and parameters, and these are just scratching the surface.

#### 🔍 Deeper Look

Mongo has commands for aggregating data, too. If you want to find how many documents you have in a collection that match some criteria, or you want to add up revenue for products sold in the past 3 months, you’d build what they call an aggregation pipeline. This is analogous to GROUP BY in SQL.

## The MongoDB ecosystem

So now that you understand the _database_ that is MongoDB, we can get into what makes the company so valuable – all of the supporting products they’ve built around that database. Like most mature companies in developer tools, Mongo makes most of their money off of managed services (hosting your database for you), and use ancillary services like monitoring to make the product suite more compelling as a whole.

## Atlas

Atlas is Mongo’s fully managed cloud database – it’s MongoDB, but you don’t need to host it yourself. When you set up Atlas, you choose between 3 different plans and any additional services you want to add on. And when you’re deploying, you can choose which cloud you want to use (along with any specific regions in those clouds) – AWS, GCP, or Azure. You can read [more about pricing here](https://www.mongodb.com/pricing?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant).

When MongoDB started, they made most of their money off of deploying the DB in their customers’ data centers (e.g. enterprise deals). But since Atlas was officially released in 2016, it has been growing like a weed, and now [represents more than 70% of their revenue](https://www.fool.com/earnings/call-transcripts/2025/06/04/mongodb-mdb-q1-2026-earnings-call-transcript/) (!). It’s a testament to a great product and tides shifting towards more workloads in the cloud.

Atlas gives you a lovely management console on the web for interacting with your MongoDB data. Here’s an overview of a test cluster I set up for work:

![](<media/4e23a51b50fdbd629551632abeeae521866593bc-2048x1005.png>)

You can click into any of your collections to see your data and write basic queries, too:

![](<media/160456ed92483f1027c36cdffd90875e34a3ae16-2048x1136.png>)

I only used it for a basic project, but setting up and using Atlas was, personally, a smooth experience. And it was free!

If you’re a larger enterprise and you want to deploy MongoDB in your own data center, you can use [their Enterprise Advanced product](https://www.mongodb.com/products/self-managed/enterprise-advanced?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant). It’s a package of the MongoDB software, support, and services meant for truly giant companies.

## Compass

For more fully featured querying, MongoDB has an IDE (integrated development environment) called [Compass](https://www.mongodb.com/products/tools/compass?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant) that you can download locally to your Mac or PC. It’s completely free and, in my experience, the best (and most feature rich) way to query your MongoDB data locally.

![](<media/e9eb914a6110902a422c923e4cb602df19351181-2048x941.png>)

## Search

One of the great problems among document databases is **search** – teams need what Google built for themselves internally. The usual state of the art is [Elasticsearch](https://www.elastic.co/), another document database optimized for search and usually used by teams for storing performance data like logs. The normal workflow was for teams to basically duplicate their MongoDB data into a separate Elasticsearch cluster (which, by the way, is also hard to run and thus a public-company-selling-a-managed-service exists).

Since 2019, MongoDB offers [a search product for your data in Atlas](https://www.mongodb.com/products/platform/atlas-search?utm_campaign=devrel&utm_source=third-party-content&utm_medium=cta&utm_content=what-does-mongodb-do&utm_term=megan.grant).

## Some other stuff too

Beyond Atlas, MongoDB on prem, Compass, and Search, MongoDB has a few other product lines aimed at making MongoDB your single, go to place for data. A few examples:

-   [Realm](https://www.mongodb.com/realm) – basically Firebase, a suite of services for building mobile apps
-   [Realm Sync](https://www.mongodb.com/realm/mobile/sync) - out-of-the-box data synchronization service for building mobile apps
-   [Charts](https://www.mongodb.com/products/charts) – service for visualizing your MongoDB data (and sharing that viz)
-   [Atlas Data Lake](https://www.mongodb.com/atlas/data-lake) – lets you join your MongoDB and S3 data

I hinted at this before, but if you take a look at MongoDB’s site, you’ll see that they’re slowly moving away from the “NoSQL” branding and more towards just being a good database for developers. And the buildup of these products around the ecosystem helps with that story.

## MongoDB: competitive landscape

MongoDB is a database, so there are _tons_ of angles of competition:

-   **Most direct**: other [production](https://read.technically.dev/p/the-details-production-databases) [NoSQL](https://read.technically.dev/p/whats-nosql) databases like Couchbase, Firebase, and Cassandra
-   **Less direct**: [production](https://read.technically.dev/p/the-details-production-databases) [SQL](https://technically.dev/posts/sql-for-the-rest-of-us) databases like PostgreSQL, MySQL, and [Oracle](https://retool.com/blog/why-is-oracle-worth-260b)
-   **Indirect**: other database formats like Graph

Database companies are in competition with directly substitutable products (like NoSQL databases), but also adjacent products that could conceivably, for the right reasons, be used as replacements (like Graph databases). Read our [beginner’s guide to databases](https://read.technically.dev/p/the-beginners-guide-to-databases) to get a sense of all the different types of databases out there.

Another point of view: all of the major cloud providers have extensive database offerings – in AWS’s case, literally a direct copy of MongoDB – so they are in this discussion too. Just within the AWS ecosystem, you could use [DocumentDB](https://aws.amazon.com/documentdb/), [RDS](https://aws.amazon.com/rds/) (many flavors), [DynamoDB](https://aws.amazon.com/dynamodb/), [Neptune](https://aws.amazon.com/neptune/), and so on and so forth. You also have a whole slew of database as a service providers like [Heroku](https://read.technically.dev/p/what-does-heroku-do), [DigitalOcean](https://www.digitalocean.com/), [Aiven](https://aiven.io/), as well as startups like [Supabase](https://supabase.com/) and [Planetscale](https://planetscale.com/). Everyone needs a database…so there are a lot of options out there.

To get in a buyer’s shoes, why would you pick any particular database over another? It really depends on what your app looks like. Do you need colossal scalability? It is the author’s opinion, [expressed elsewhere too](https://planetscale.com/blog/nonesql-all-the-devex), that there is not much differentiation left in databases. It’s generally a good rule in databases that most companies could, in theory, be happy with multiple vendors.

This is why you see MongoDB (like other databases at their stage) marketing the “all in one” message: one database to rule them all. The idea is that if you can get your customers using MongoDB for more than just powering your user and app data, they are more likely to stick around and less likely to churn to other products, even if they’re objectively better for a particular use case.
