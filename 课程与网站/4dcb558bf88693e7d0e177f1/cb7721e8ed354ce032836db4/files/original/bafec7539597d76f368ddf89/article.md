# What happens when an app goes down? All about outages

Death, taxes, and outages: why being a software engineer isn't always so cushy.

A wise engineer once said that only 3 things are for sure: death, taxes, and outages. And when an app goes down, it’s a colloquial Titanic event for a company – all hands on deck, engineers getting paged at odd hours of the night, and frantic Slack Huddles until they find the culprit (it’s usually DNS). But what exactly _is_ an outage? What does it mean for an app to go down? And why can’t teams just build apps that _never_ go down?

Please enjoy the following 2,000 words on every engineer’s greatest nightmare.

## The magical inner workings of cloud apps

The best way to understand what’s happening when an app goes _down_ is to first understand what’s happening when an app _isn’t_ down. What needs to go _right_ for you to be able to open Twitter, scroll through your home page, click on a tweet, and send a reply? It turns out that _a lot_ needs to go right.

Technical readers will be very familiar with the common engineering trope, “what happens when you type a URL into your browser?” – it’s a classic coding 101 interview question that is a lot more complicated than it seems. Instead let’s focus on all of the different _components_ that a functioning app needs to have. All of these are hard at work, doing their jobs, when you use an app like Twitter:

### 1\. A [frontend](https://technically.dev/universe/frontend)

[The frontend](https://technically.dev/posts/the-details-frontends-and-backends) of an app is like the front of the house in a restaurant. The FOH’s job is to be the [client](https://technically.dev/universe/client) interface: taking reservations, sitting you down, bringing you your food, etc. And an app frontend’s job is also to be the client interface: this is the part of the app that you actually see and interact with, click on, etc.

The frontend needs to sit on a [server](https://technically.dev/universe/server) somewhere in the [cloud](https://technically.dev/posts/whats-cloud), so that when you type that URL into your browser, there’s some nicely formatted, sleek looking [HTML](https://technically.dev/universe/html) pages that get sent back to you. There’s not usually much raw processing power required for the stuff that the frontend does, so popular hosting options like [Vercel](https://technically.dev/posts/what-does-vercel-do) will [cache](https://technically.dev/posts/whats-a-cache) your frontend in data centers around the world so they’re closer to your users → load faster.

### 2\. A [backend](https://technically.dev/universe/backend) (two parts)

The backend is like the back of the house in the restaurant. The BOH’s job is to prep and make the food, which is ([maybe](https://www.amazon.com/Unreasonable-Hospitality-Remarkable-Giving-People/dp/0593418573)) the most important part of keeping the joint open in the first place. All of the data you see on Twitter – tweets, usernames, like counts, etc. – that’s all food that was prepped and cooked in the Twitter backend.

When it comes to understanding outages, I like to think of the backend as having **two parts**: the [database](https://technically.dev/universe/database), and everything else. The **database** stores the actual data in question: the number of likes

, the text of the tweet, etc. The **“everything else”** takes care of retrieving that data, formatting it, and getting it ready for the frontend to use. Developers are big on separating data and logic; think of the “everything else” as all of the supporting code that makes the data that the database stores useful.

The backend is usually the performance bottleneck for an application: how fast you can retrieve and format data is the biggest difference between fast apps and slow apps. So backend [infrastructure](https://technically.dev/universe/infrastructure) is \_very \_important. This is why you have complicated app deployment [frameworks](https://technically.dev/universe/framework) like [Kubernetes](https://technically.dev/posts/whats-kubernetes), to make sure that complex backends are running smoothly and quickly.

### 3\. Networking

[Networking](https://technically.dev/universe/networking) is how all of your different app components talk to each other. Back in the day networking for apps was fairly simple, because your entire app ran on one big server. All a client (you on your laptop) needed to do was make requests to this server and get back a response.

Alas, for we have strayed from the simplicity of our fathers. Apps today, even ones that aren’t huge, can get incredibly complicated with tens, or even hundreds of different servers communicating with each other ([“microservices”](https://technically.dev/posts/what-are-microservices)). Each of those servers needs permission to access those other servers on the right [ports](https://technically.dev/universe/port). In fact, this stuff has gotten so complicated that there are entire frameworks (like [Envoy](https://www.envoyproxy.io/)) that are just about _managing the communication between_ your huge [microservice](https://technically.dev/universe/microservices) fleet.

…

So you want to know what happens when an app goes down? Any _single_ one of these things doesn’t work in a bad enough way, and your app is toast.

## What happens when \[\] doesn’t work?

So what exactly happens when one of those app components doesn’t work? First, it’s worth mentioning that there are actually three types of major outages you can run into:

1.  **The obvious one,**

Where an app literally won’t load at all for you,

2.  **The less obvious one,**

Where an app loads, but some of the functionality is running into errors, like you try and tweet and it says “sorry, our servers are busy right now,” and

3.  **The most subtle, sinister one,**

Where everything _appears_ to be working fine, but on the backend, something is going horribly wrong and your data is getting messed up. A common manifestation of this one is you tweet, the app says everything went great, but in reality your tweet never actually got tweeted.

So with the fact that outages can manifest themselves in a bunch of different ways in mind…

### 1) Frontend outages

These are generally pretty rare, since frontends are relatively simple to run and tend to be [cached](https://technically.dev/posts/whats-a-cache) on servers around the world these days. Occasionally, some innocuous frontend code trying to format a date correctly will misfire, and an entire page won’t load. But most likely, if your frontend is going to cause issues, it will be smaller, annoying things like a button not working, a [UI](https://technically.dev/universe/ui) not acknowledging an action, etc.. I think of these as bugs, not outages.

But there’s a thin line. Suppose the Twitter frontend is broken, so that when you write a tweet and click tweet, it doesn’t actually work. The backend is working completely fine, but the frontend won’t let you press that button; so everyone in the world is blocked from tweeting. I think most people would call this downtime or an outage.

The way I think about it is that the frontend is your interface to the backend. And if it’s sufficiently broken such that you can’t use the backend normally, then that’s an outage.

### 2) Backend outages

Unlike frontend outages, backend outages / downtime happen all the time. The most common culprit is the **database**. A few common scenarios:

#### Data is accidentally deleted from the database

This was the reason behind the [massive Atlassian outage in 2022](https://newsletter.pragmaticengineer.com/p/scoop-atlassian): a [script](https://technically.dev/universe/script) accidentally deleted customer data. An innocent bystander might wonder: how dumb would you have to be to delete customer data from your database? It’s actually a lot easier than you think it might be. Consider the following [SQL query](https://technically.dev/posts/sql-for-the-rest-of-us) that deletes a _single user’s_ data from a users table, which is a common use case if you need to comply with GDPR regulations:

```
DELETE FROM usersWHERE user_id = ‘123’
```

See that clause at the end with the `WHERE`? That tells the database to _only_ delete the row for that particular customer. If you accidentally deleted that single line from the [query](https://technically.dev/universe/query), you’d have this:

```
DELETE FROM users
```

And, you guessed it, this would [delete your entire users table](https://www.postgresql.org/docs/8.1/sql-delete.html). Nowadays most companies backup their data, etc. etc., but my point is that this kind of fat finger is not impossible at all.

A variation on the deletion theme is accidentally rewriting data that needs to be in a specific format, like [Retool did a few years ago](https://retool.com/blog/running-safe-database-migrations-using-postgres).

#### The database is under too much load and doesn’t work

If things are going well, your app grows and more users sign up every day. Which is great! But if your database isn’t equipped to handle all of that new data and new traffic, it can get so overwhelmed that it stops responding to requests normally. This happened when I was working at Retool several times. It’s also what caused a short [AWS Lambda outage last year](https://aws.amazon.com/message/061323/).

To fix the issue, you usually just need to size up the database. But it takes a while to figure out your app is down, find out _why_, and then actually fix it. Just because fixes are obvious or basis does _not_ mean things will get resolved quickly (but more on that later).

> <strong>🔍 Deeper Look 🔍</strong>There are a bunch of different reasons that databases can struggle to scale to higher amounts of traffic. The obvious one is just storage size: when you [deploy](https://technically.dev/universe/deploy) a database, you pick how much storage you want. And if you get a lot of users, you can run out of that storage (just like on an SD card in your camera). But your database can also run into issues with speed: if you have tons and tons of requests coming in, you might need to [scale your database horizontally](https://technically.dev/posts/whats-serverless).

#### Database migrations

Database [migrations](https://technically.dev/universe/migration) (Technically post on this topic forthcoming) are a normal part of growing companies. At some point, you’ll want to move your [production database](https://technically.dev/posts/the-details-production-databases) to another vendor with a faster, cheaper, or otherwise better solution for you. And if you’re ever doing a database migration, statistically it seems like you’re more likely to experience downtime than not. Examples in the past couple of years include [Slack](https://slack-status.com/2023-08/8ec13e4962a9bf43) and [Google Cloud](https://www.crn.com/news/cloud/the-15-biggest-cloud-outages-of-2022?page=2).

### 3) Networking outages

Perhaps the _most_ common type of outage is a networking outage, or when the different parts of your application fail to talk to each other properly. There are about a million ways for networks to mess up (e.g. [this Microsoft outage](https://www.crn.com/news/cloud/the-15-biggest-cloud-outages-of-2022?page=10)), but the far and away most common cause of network outages for software is **DNS**. This was the cause of the big Facebook/Instagram outage back in 2021, which I [wrote about here](https://technically.dev/posts/what-happened-to-facebook):

> The final piece you need to understand what happened to Facebook is called BGP routing. BGP stands for _Border Gateway Protocol_, and it’s commonly referred to as [the “postal service” of the internet](https://www.cloudflare.com/learning/security/glossary/what-is-bgp/). Its job is simple: find the most efficient route for data to travel between two points on the internet.  
>   
> When you load [www.facebook.com](http://www.facebook.com/), BGP is responsible for finding the quickest, most efficient path to Facebook’s servers (and back), via the crazy, disorganized network of computers that is the internet.The wacky thing about BGP is that it’s basically autonomous – there’s no central body controlling it, even though it’s seemingly one of the most important parts of internet bedrock. What that means is that misconfiguring anything related to BGP can take entire swaths of the internet offline, because traffic _can’t find them_.  
>   
> This is what many people believe seems to have happened to Facebook. Big Blue operates its own data centers – thousands or even more interconnected servers – that store all of your data, host the app, and also carry internal Facebook services like email and internal tools. They seem to have (accidentally?) removed the BGP routes that connect their [DNS](https://technically.dev/universe/dns) – the mapping of Facebook domains to their server [IP addresses](https://technically.dev/universe/ip-address) – to the rest of the web. There was nothing _wrong_ with Facebook’s servers or their apps; it’s just that we can’t access them via the internet.

DNS-related things like BGP are responsible for so many outages that it has become a meme at this point.

![it was dns](<media/f55df8b3286a7fc1eecbc9be9529016bf8e621f6-1475x879.png>)

For more examples see [Square](https://squareup.com/us/en/press/an-update-on-last-weeks-outage), [Microsoft](https://www.networkworld.com/article/971873/global-microsoft-cloud-service-outage-traced-to-rapid-bgp-router-updates.html), and [Virgin Media](https://blog.cloudflare.com/virgin-media-outage-april-4-2023).

### 4) \[bonus\] Misc. outages

The most fun part of outages is that they come up with new reasons to happen every day. Though most will in some part relate to the 3 groups we’ve covered, there are more (many more). For example, Cloudflare had a [big outage last year](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage) because one of their data centers lost power (like literally, electricity) from the utility company doing unscheduled maintenance. Or it can be too hot in the summer, and [your data center cooling systems break](https://www.crn.com/news/cloud/the-15-biggest-cloud-outages-of-2022?page=11). Who knows!!

## OK, but why do they take so long to resolve?

If you’ve read this far, hopefully you feel a decent degree of confidence in understanding why outages _happen_. But something that always bothered me is this: why does it sometimes take _so long to fix these things_? The Atlassian outage last year lasted _9 days_, and you can bet your bank account that as many engineers as possible were all hands on deck trying to fix it. Are they dumb? No.

The first thing is that most outages are resolved extremely quickly. But in the same sense that no local news channel has ever reported on no murders happening, you don’t hear much about small, quickly resolved outages (unless you’re a tool’s power user or something). So that’s important to mention. Having said that…

The reason that **most** outages take a while to fix is that it takes a while to figure out what has actually gone wrong. Developers have relatively sophisticated infrastructure to alert them that _something_ has gone wrong – like [Datadog](https://technically.dev/posts/what-does-datadog-do), [PagerDuty](https://www.pagerduty.com/), etc. – but that’s just step 1. When you know your app is down, you need to look for what in particular caused it to go down. And then once you know that it’s one thing (frontend, backend, database), you need to figure out which particular _part_ of that thing caused it to go down. And then you need to figure out _why_ that happened, so you can fix it and make sure it doesn’t happen again. All of this takes time! And sometimes the things that cause an app to go down are so comically niche and unrepeatable that it can be a genuine whodunit.

But that’s not always the reason that outages can take a while to resolve. Sometimes the treatment isn’t entirely obvious from the diagnosis. Let’s use the Atlassian example again: it seems like they quickly realized _why_ their apps were down, but [the situation was so complicated](https://newsletter.pragmaticengineer.com/p/scoop-atlassian) that _fixing that_ required a customer-by-customer, bespoke process:

> So why is the backup taking weeks? On their “How Atlassian Does Resilience” page Atlassian confirms they can restore data deleted in a matter of hours:  
>   
> “Atlassian tests backups for restoration on a quarterly basis, with any issues identified from these tests raised as Jira tickets to ensure that any issues are tracked until remedied.”  
>   
> There is a problem, though: Atlassian can, indeed, restore all data to a checkpoint in a matter of hours.  
>   
> However, if they did this, while the impacted ~400 companies would get back all their data, everyone else would lose all data committed since that point.  
>   
> So now each customer’s data needs to be selectively restored. Atlassian has no tools to do this in bulk.  
>   
> They also confirm this is the root of the problem in the update:  
>   
> “What we have not (yet) automated is restoring a large subset of customers into our existing (and currently in use) environment without affecting any of our other customers.”  
>   
> For the first several days of the outage, they restored customer data with manual steps. They are now automating this process. However, even with the automation, restoration is small, and can only be done in small batches:  
>   
> “Currently, we are restoring customers in batches of up to 60 tenants at a time. End-to-end, it takes between 4 and 5 elapsed days to hand a site back to a customer." Our teams have now developed the capability to run multiple batches in parallel, which has helped to reduce our overall restore time.”

So there you have it, folks. To resolve an outage quickly you need to know it’s happening, find the culprit, and fix it, all within a matter of hours (or ideally quicker). Sometimes being a software engineer isn’t as cushy as people think it is!
