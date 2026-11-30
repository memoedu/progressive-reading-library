# What's Serverless?

A catch-all term for apps and products that don’t require you to manage your own servers.

## The TL;DR

[Serverless](https://technically.dev/universe/serverless) is a catch-all term for apps and products that **don’t require you to manage your own servers**.

-   Every app runs on a set of servers somewhere, and there’s **high overhead** involved in managing them
-   Serverless just means that your app – or the infrastructure you pay for – **doesn’t require server management**
-   In practice, people use the term to refer to a **function-based architecture** instead of an app-based one
-   Each major [cloud](https://technically.dev/universe/cloud) has a serverless platform, the most notable being ****AWS**’s Lambda**

People mean a million different things when they talk about serverless, so we’ll explore it from a few different angles. The important thing is that it’s getting wildly popular, and may be how everyone ships apps in the future. The **future**.

![people mean million](<media/cdc0ede6efd37a935826cf1cc221679ddbc07c76-200x200.gif>)

## Quick reminder: backends today

If you’re a developer building your app, how do you [deploy](https://technically.dev/universe/deploy) your [backend](https://technically.dev/universe/backend) today? 

Remember, most apps you use have two major components:

-   A **[frontend](https://technically.dev/universe/frontend)** – the user interface, usually in a web browser or phone app 
-   A **backend** – the logic and data of the app, usually in a [database](https://technically.dev/universe/database) and [APIs](https://technically.dev/universe/api) on top of it

A good example is [Substack](https://substack.com/), the lovely folks who help me send out these emails and posts. Substack has a [frontend](https://technically.dev/universe/frontend) and a backend:

-   The Substack **frontend** is the [web app](https://technically.dev/universe/web-app) I use to write posts, look at [analytics](https://technically.dev/universe/analytics), and send emails. It’s written in [HTML](https://technically.dev/universe/html), [CSS](https://technically.dev/universe/css), and [Javascript](https://technically.dev/universe/javascript)
-   The Substack **backend** stores text, recipients, and stats, as well as has APIs for sending mail and adding subscriptions. It uses a database and a backend language (which could also be Javascript, but that’s neither here nor there)

The frontend and backend work together to give you what you see when you load a page in your favorite app. The backend is usually the part of the app that’s the most _complex_ to build and deploy, because it undergoes the most “stress” and needs to scale appropriately. If 1,000 people are using your app at the same time, your database is going to need to be able to handle 1,000 queries every few seconds – so you can see how it quickly gets out of hand.

#### 🔮 Dependencies

If you’re still a bit iffy on how this works, read up on what DevOps is and how engineering teams deploy high performing apps.

When you’re trying to make sure your database and APIs can keep up with your app’s traffic, you have a few options:

-   [Scaling](https://technically.dev/universe/scaling) **vertically** – whatever [server](https://technically.dev/universe/server) you’re running your database on, make it bigger, faster, stronger
-   Scaling **horizontally** – create copies of your server, and let each shoulder a bit of the load

Scaling vertically is really easy (you just tell AWS to suck out more of your money), but not fully sustainable or cost efficient; scaling horizontally, though, is notoriously difficult.

And if that devil’s bargain wasn’t enough, scaling isn’t the only problem you’ll face when running your backend. Making sure your servers are performant is highly stack dependent, but will likely involve:

-   Setting up the servers in the first place, installing things, etc.
-   Monitoring your app to make sure requests are running smoothly
-   Monitoring your hardware to check [CPU](https://technically.dev/universe/cpu-processor), [RAM](https://technically.dev/universe/ram-memory), and [Disk](https://technically.dev/universe/disk-ssd-hdd) utilization

These are just a few of the things that engineers deal with (especially if you have a [DevOps](https://technically.dev/universe/devops) focused team) when managing their own servers.

#### 🚨 Confusion Alert

Scaling needs apply to frontends too. And pieces of the stack that are glue for the frontend and backend – like if you’re using a web framework like NextJS – need to run on a server somewhere. So while we’re covering mostly backend here, this is a bit of an oversimplification.

## Some definitions of serverless

So if the above is working with servers, serverless – in _theory_ – should just mean anything that _doesn’t_ require you to use servers. But that’s kind of a stupid definition, because a lot of things don’t require you to interact with servers. If you’re paying GitHub to manage your code repositories, is that serverless? Is Gmail serverless? 

[View original post on X](https://x.com/i/web/status/1379553278363631621)

To navigate through such murky waters, I’m going to propose 3 definitions of serverless below. The 3rd and final one is the most important, because it’s what developers generally mean when they talk about it. 

### 1) Serverless as SaaS

When you (i.e. developers) outsource any piece of the software stack to a third party via SaaS, that’s technically serverless. A few examples:

-   Using [GitHub](https://github.com/) for hosting code repositories
-   Using [Auth0](https://auth0.com/) for your app’s [authentication](https://technically.dev/universe/authentication)
-   Using [Datadog](https://technically.dev/posts/what-does-datadog-do) for monitoring
-   Using [Stripe](https://technically.dev/posts/what-does-stripe-do) for payments

While it _is_ useful to appreciate that all of these SaaS solutions obviate the need for developers to build and maintain their own [infrastructure](https://technically.dev/universe/infrastructure), it’s not usually what we mean when we say serverless. I call this the MBA definition – i.e. it’s useless.

### 2) Serverless as PaaS

Moving further down into the infrastructure layer, outsourcing parts of your infrastructure to managed services from our favorite neighborhood cloud providers can be referred to as serverless. A few examples:

-   [Vercel](https://vercel.com/) and [Netlify](https://www.netlify.com/) for frontends and very light backends
-   [Confluent](https://www.confluent.io/) for event busses
-   [S3](https://aws.amazon.com/s3/) for object storage

This is where terms like “serverless database” or “serverless frontend” apply.

### 3) Serverless as functions

Finally, the most specific definition of serverless is what developers are talking about most of the time: it’s a method of deploying your app via **functions** instead of monolithic apps and [endpoints](https://technically.dev/universe/endpoint). Each major cloud provider has their own product for it:

-   AWS has [Lambda](https://aws.amazon.com/lambda/)
-   GCP has [Cloud Functions](https://cloud.google.com/functions)
-   Azure has [Functions](https://azure.microsoft.com/en-us/services/functions/)

So in other words, you don’t just not manage servers – you **deploy your app as a series of separate functions**, which is _quite_ different than how it’s normally done. In that sense, serverless is an architecture decision as much as it is a product.

\---

So basically to sum up here, when you see the word “serverless” it’s all about context. People also try and co-opt the term to sound more sophisticated – but as we’ve seen, plenty of “serverless” products don’t necessarily _replace_ what you _would_ have used a server for. So be skeptical 🙂

## AWS Lambda and its malcontents

Platforms like Lambda are what developers usually mean when they say serverless. So what does Lambda (and the other equivalent offerings from cloud homies) do?

-   In Lambda, you deploy your code as separate, logically independent **functions**
-   You can **trigger** those functions manually, or via defined **events** in the AWS ecosystem

You might have a single function in your app that inserts a new user into the database. Instead of running this, along with all of your other functions, on a central server, you can upload them all separately to Lambda, and trigger them from your frontend. Literally, the Lambda [UI](https://technically.dev/universe/ui) lets you just paste code in there as a function:

![aws lambda function](<media/3857564b071cca407975c7951b54cc8b83cda383-1334x646.png>)

_(h/t to [Daniel for the screenshot](https://itnext.io/creating-aws-lambda-applications-with-sam-dd13258c16dd))_

Once you trigger that Lambda function, AWS takes care of spinning up a server or allocating it to an existing one. Hence, serverless.

But it’s deeply ironic that this is what we’ve come to define serverless as, because Lambda is _barely_ actually serverless. That’s because:

1.  **Lambda is not a database**. You still need a database, and need to worry about it scaling, etc.
2.  **You need to size Lambda functions**. You have to [allocate a specific amount of RAM](https://aws.amazon.com/lambda/pricing/) to Lambda functions in advance. Idk, sounds like a server…

This is why in practice, most uses of Lambda and its siblings tend to be for **non-core parts of the app**. Most of the [customer case studies](https://aws.amazon.com/lambda/resources/customer-case-studies/) on the site talk about things like image pipelines, analytics, or general [machine learning](https://technically.dev/universe/machine-learning). High growth startups are usually not running their core app logic on Lambda (until I’m proven wrong, at least).

#### 🔍 Deeper Look

Literally, AWS built a proxy service for their managed database service, RDS, so it can connect to functions running via Lambda. So on their features page for their “serverless” product, they’re telling you about how to work with the “server-full” parts of your app. Which is kind of weird?

This is a problem with function-driven architectures these days – the developer experience isn’t quite there, especially as it relates to developing functions locally and then uploading them to the cloud. Personally, I was working on a project using [GCP Cloud Functions](https://cloud.google.com/functions), and it was _infuriating_ – I needed to test passing a specific data type, and there’s basically no tooling to mock or run that on my laptop. That’s why we’re seeing [frameworks](https://technically.dev/universe/framework) like [SST (Serverless Stack)](https://docs.serverless-stack.com/) try to improve DevEx for platforms like Lambda. 

Meanwhile, we’re seeing a lot more interesting stuff in the database space. [Fauna](https://fauna.com/pricing) purports to be serverless, and charges you exclusively for usage (not based on server size or anything like that). BigQuery, a [popular data warehouse](https://technically.dev/posts/the-details-data-warehouses), is definitely serverless. Consensus is that we’re still on the cusp here, but it’s definitely something to keep an eye out for.
