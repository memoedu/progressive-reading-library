# What's open source?

Understanding the open source software movement and its impact on modern development

## The TL;DR

[Open source](https://technically.dev/universe/open-source) _technically_ means that an app’s code is publicly available, but more _generally_ refers to the movement of **communities of developers** building **transparent, open codebases** free for everyone to use.

-   If an application is **open source**, its code is freely readable and usable
-   Many of the **everyday basics** that our applications use are open source, like [Linux](https://technically.dev/universe/linux), PostgreSQL, Nginx, Node, and [React](https://technically.dev/universe/react)
-   Open source codebases are supported by **communities of developers** who improve and **contribute** to them for free
-   Open source faces a significant **“tragedy of the commons” problem**: people use it without giving back to the community
-   New business models **built on open source** are becoming a popular way of selling software as a service

Open source might be going through its midlife crisis right now, but it’s powerful and it’s here to stay. There’s a lot to cover, so sit tight and scroll!

## What’s open source?

All of the applications that we use (and pay handsomely for!) are just a bunch of [code](https://technically.dev/posts/whats-code). To understand what open source means, let’s start with explaining what the dominant software model has been for the past 20 years: **closed source**.

### What does closed source mean?

In most cases, if you have access to an application’s code, you have the application: that’s why application code is usually _private_ and even classified as intellectual property. The best example of this is Microsoft Windows; it’s _by far_ the most popular desktop [operating system](https://technically.dev/universe/operating-system), and it’s **closed source**. That means that Microsoft keeps the Windows code private, and _licenses_ it to businesses, who pay for it. If you somehow got access to the Microsoft Windows codebase and used it without licensing it, that would be **pirating, and it’s illegal**. Bill Gates is angry at you now.

Most applications that you use today are closed source: Twitter, Gmail, Google Docs, Excel, TikTok, whatever. Engineers at those companies work very hard on writing the code that powers those apps, and it’s understandably not publicly available.  

### What does open source mean?

Surprise surprise, open source means that an application’s code is _not_ private: anyone can read and use it. It’s harder to point to examples of **user facing** applications that are open source, because very few apps like Excel are; the model is much more popular for **developer tooling**. A lot of the tools that our apps are built on, like Linux (operating systems) and Homebrew (package managers), are all open source. 

To make this a little more concrete, let’s dive deeper into [**Homebrew**](https://brew.sh/). It’s a package manager for Mac – a tool that developers use to install things and manage versions – and it’s completely open source. Homebrew’s code is freely available on Github [here](https://github.com/Homebrew), and anyone can make suggestions or write code to improve it and add new features.  

![closed source vs](<media/82c3a47bb441193812d8677914c851a89e2636e9-1454x1330.jpg>)

#### 😰 Don’t sweat the details

Because most popular open source projects are developer tools, it’s sometimes hard for non-developers to understand what the deal is. You don’t need to understand what Homebrew does to understand open source: just think of it as an application like Gmail. 

## Open source is all about community

So far, I’ve given you the _technical_ definition of open source: publicly available, free code. But that’s only the tip of the iceberg. What open source _really_ means today is an **active, engaged community of supporters**. Once an open source application gets big enough, there are usually 3 groups of these kind of supporters helping it out:

-   **Core committers** – people spending significant time on building the codebase and managing what needs to get done
-   **Contributors** – people who occasionally help out by completing tasks that core committers outline, or making their own suggestions
-   **Sponsors** – companies and individuals that _financially_ support the open source application

Let’s walk through another good example – **Apache Airflow** – and identify who all of these people are. [Airflow](https://airflow.apache.org/) is a developer tool for running certain programs at certain times (I used it a lot at my last job). There’s a group of 20 on the [Project Management Committee](https://airflow.apache.org/community/): they’re the core committers. If you head over to [Airflow’s Github](https://github.com/apache/airflow/graphs/contributors) though, you’ll see that there are over 1,000 (!) committers: most of these are contributors. Finally, Apache (the parent organization) has [big name sponsors](https://www.apache.org/foundation/thanks) like Google, Facebook, and Microsoft.

Most of the time, contributors are developers working on the application’s core codebase. But sometimes they’re less technical folks; you can also contribute to an application’s **documentation**, or even **marketing site**. My former employer [DigitalOcean](https://www.digitalocean.com/) runs a great yearly program called [Hacktoberfest](https://hacktoberfest.com/) that encourages people from all professional backgrounds to contribute to open source in whatever ways they can.

## The ugly parts of open source

Not everything is rosy in open source land. Because open source libraries and apps are free to use, they often face a “tragedy of the commons” problem: most users never contribute anything back to the communities that they take from. This is a [well documented problem](http://dtrace.org/blogs/bmc/2018/12/14/open-source-confronts-its-midlife-crisis/), and not a new one; but it continues to place a strain on core committers who are expected to produce a high quality, functioning application with **almost nothing in return**. 

One thing that compounds this problem is **corporate use** of open source. Companies build their applications on hundreds of open source packages, but often give nothing back to those packages because they’re free. Forward thinking software organizations make sure to set aside budget for sponsoring the software that they use, and let their developers take work time to contribute code to these open source repositories. DigitalOcean uses an open source technology called Ceph to build [one of their storage products](https://www.digitalocean.com/products/spaces/), and gives back by [sponsoring the Ceph Foundation](https://ceph.io/foundation/).

![sponsor contribute diagram](<media/d93d4e3be1c9920c381e2b26a5434433609dc24d-1363x1255.jpg>)

The problem isn’t one sided: contributing to open source can often be a complex, frustrating, and even hostile process. Jumping into someone else’s codebase is a daunting task, and it’s difficult for developers to _really_ add value to an open source repository without spending significant time gaining context and getting comfortable. And open source communities can, at times, be toxic towards new members. Most developers are familiar with Linus Torvalds, the creator of Linux and Git – he’s famous for [being a colossal asshole](https://www.newyorker.com/science/elements/after-years-of-abusive-e-mails-the-creator-of-linux-steps-aside). This is rare – most open source communities are welcoming and kind – but it happens.

## Open source as a business

All of the open source projects that we’ve covered so far are **not for profit** – they’re often managed by foundations, and nobody is getting rich off of them. But that’s not the only model in open source: some companies keep their applications open source, but offer **value-add services and support** on top of that software for a hefty fee. [MongoDB](https://www.mongodb.com/), [Elastic](https://www.elastic.co/), and [Confluent](https://www.confluent.io/) are examples of billion dollar companies built on this business model.

To get a better sense of what this means, let’s walk through Elastic’s core product. It’s called [Elasticsearch](https://www.elastic.co/what-is/elasticsearch), and it’s a developer tool for storing and searching unstructured data. Elasticsearch is [open source and free on Github](https://github.com/elastic/elasticsearch), and you can run it on [servers](https://technically.dev/universe/server) yourself. But that’s difficult and takes a bunch of developer time. Instead, [you can pay Elastic](https://www.elastic.co/elasticsearch/service?baymax=rtp&elektra=home&storm=sub1&rogue=default&iesrc=ctr) to ****[deploy](https://technically.dev/universe/deploy)** Elasticsearch for you**; they’ll take care of the tedious work and include value-add services like plugins and support. 

Not all open source business models are created equal, and some companies have struggled to make this arrangement work. MongoDB famously [changed their license](https://techcrunch.com/2018/10/16/mongodb-switches-up-its-open-source-license/) and stopped developing their open source offering. Sentry had to [do the same](https://blog.sentry.io/2019/11/06/relicensing-sentry). The best example of this is probably [Docker](https://technically.dev/universe/docker); [30% of developers use it](https://insights.stackoverflow.com/survey/2019), but the parent company was [never able to figure out](https://techcrunch.com/2019/11/13/mirantis-acquires-docker-enterprise/) a business model that made money. The pattern seems to be that paid open source works well when the software is difficult to deploy [infrastructure](https://technically.dev/universe/infrastructure)\-wise, but the book is still open.

## Terms and concepts covered

```
Closed source
```

```
Open source
```

```
Committers
```

```
Contributors
```

```
Sponsors
```

## Further reading

-   It’s not realistic to support every piece of open source software you use, but [contributing is a lot easier than you might think](https://opensource.guide/how-to-contribute/)
-   Open source as a business model is still in its relatively early stages, and [companies are still figuring things out](https://stratechery.com/2019/aws-mongodb-and-the-economic-realities-of-open-source/)
-   [A first person account](http://antirez.com/news/129) of the struggles of being an open source maintainer
