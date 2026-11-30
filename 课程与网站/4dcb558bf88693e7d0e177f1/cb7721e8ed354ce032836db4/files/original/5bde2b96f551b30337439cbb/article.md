# What does Datadog do?

Datadog is monitoring software - developers use it to get operational visibility into their servers and applications.

Datadog is **monitoring software** - developers use it to get operational visibility (what’s broken? What’s taking too long?) into their servers and applications.

-   As applications and infrastructure have gotten more complex, developers need to know what’s **going on under the hood** so they can pre-empt and troubleshoot
-   Datadog provides a product and series of SDKs (little code libraries) that let you **instrument your application**, record your metrics, and analyze them visually
-   Generally, the Datadog platform has **4 major components**: server monitoring, application monitoring, logs, and Other Stuff™

The New York based (surprisingly enough) company IPOd back in 2019, and in 2024 hit $2.68 billion in revenue, growing 26% year-over-year \[1\] From Datadog's most recent 10-K filing: We have grown rapidly in recent periods, with revenues for the fiscal years ended December 31, 2024, 2023 and 2022 of $2,684.3 million, $2,128.4 million, and $1,675.1 million, respectively, representing year-over-year growth of 26% from the fiscal year ended December 31, 2023 to the fiscal year ended December 31, 2024 and 27% from the fiscal year ended December 31, 2022 to the fiscal year ended December 31, 2023.. So they're definitely onto something.

## Servers, apps, and metrics

This is the first time we’re writing about monitoring and observability, so it’s worth taking a step back to understand (a) why developers need this _visibility_ and all of these _[metrics](https://technically.dev/universe/metric)_, and (b) how we got here (why didn’t Datadog exist 10 years ago?). 

Every app that you use on the internet is [running on a server somewhere](https://technically.dev/posts/whats-cloud). Until recently, that used to literally mean one [server](https://technically.dev/universe/server) - a giant computer - so you had whatever computing power you had, and you had one place to look if you wanted to know why things were slow, and why your users were sending you infinite “fuck you” loops in Java. On [your server](https://technically.dev/posts/what-are-computers), there are a few metrics you want to keep an eye on to make sure everything is running smoothly:

-   **[CPU](https://technically.dev/universe/cpu-processor)** – how much processing your server is doing as a function of its total processing power (e.g. 3 out of 4 CPUs)
-   **RAM** - how much [memory](https://technically.dev/universe/ram-memory) your server is using (e.g. 3GB/4GB memory)
-   **[Disk](https://technically.dev/universe/disk-ssd-hdd)** - how much storage your server is using (e.g. 450GB/500GB stored)
-   **IO** - how fast your server is reading and writing things from memory and disk

There were basic utilities in [Linux](https://technically.dev/universe/linux) for monitoring a lot of this stuff, like [the htop command](https://www.geeksforgeeks.org/htop-command-in-linux-with-examples/#:~:text=htop%20command%20in%20Linux%20system,server's%20processes%20in%20real%20time.&text=htop%20supports%20mouse%20operation%2C%20uses,processor%2C%20memory%20and%20swap%20usage.) – which is still used a lot, mind you – but this was mostly a reactive process. Something would go wrong, and you’d check why. 

Then a few things changed:

### 1) Infrastructure got easier, but more complicated

Once [Docker and Kubernetes](https://technically.dev/posts/whats-docker-and-what-are-containers) entered the scene, things changed a lot - the concept of “servers” got a lot more complicated, because there was a thick layer of abstraction between your code and what [infrastructure](https://technically.dev/universe/infrastructure) it was running on. That meant more surface area for problems – you could be having an issue with Docker _or_ your server – but it also meant nicher things to worry about, like your [Kubernetes](https://technically.dev/universe/kubernetes) cluster having a hard time restarting pods and other things I don’t fully understand.

### 2) The internet got bigger

The other thing that happened is that the internet became widely available, so apps are now used by like, billions of people. So when 2 billion people are loading Facebook.com every hour as opposed to 200, a lot more things can go wrong, and critically, _it’s more important to fix them, and fix them quickly_.

#### 🔍 Deeper Look

Beyond servers, developers also needed to start monitoring their **application performance**. How long are requests to our backend taking to fulfill? Are users getting any errors on their profile page? Problems with any of these could be the server’s fault _or_ the application’s fault, which makes investigating all the more tedious.

These are the two big ones, but a lot of other stuff was happening behind the scenes too that contributed to an environment where Datadog could grow fast. The move into [microservices](https://technically.dev/universe/microservices) from monolithic apps created more individual entry points for monitoring. And as companies moved from on-prem to the [cloud](https://technically.dev/universe/cloud), building native [integrations](https://technically.dev/universe/integration) to save time became more feasible.

So in summary, developers were faced with more complex infrastructure _and_ more pressure to understand, monitor, and keep that infrastructure running smoothly. This is part of why [DevOps](https://technically.dev/universe/devops) (development operations) started to become its own discipline – companies were employing teams of developers _just to _[deploy](https://technically.dev/universe/deploy)_ and monitor infrastructure_. And from the ashes of 3AM pager buzzes and angry managers, a giant was born.

## The basic Datadog product

Datadog is a godsend for DevOps teams (and before you’re large enough to have a DevOps team, regular full stack developers). It hooks up to your infrastructure ([Docker](https://technically.dev/universe/docker), Kubernetes, plain Linux, etc.) and automatically pulls metrics like CPU and Disk usage.

![how datadog works](<media/df5fc5b34ff19aaa63d74c0b45891f9b24c752fd-1456x842.jpg>)

Here’s how the basic product works:

1.  Install Datadog on your servers (they call this the “agent”)
2.  Datadog collects your performance data and stores it
3.  You visualize and set alerts on that stored data as you please

Like most developer tools, the Datadog product is a combination of code libraries (SDKs) that you have to integrate with your application, as well as a web interface that you use for admin tasks, dashboarding, setting alerts, etc. Here’s what a basic Datadog dashboard might look like:

![rum performance overview](<media/e4c1d1cae1fde5915bf81a1571db6ab8f9c5aafa-2500x1417.png>)

You’ll notice that it’s tracking page views, [frontend](https://technically.dev/universe/frontend) errors, server errors, and long running server tasks - you can use the Datadog SDK to instrument these specific metrics in your app.

Though you can use it to monitor on-prem servers \[2\] From Datadog's most recent 10-K filing: Infrastructure Monitoring. Our Infrastructure Monitoring platform provides real-time monitoring of IT infrastructure across public cloud, private cloud and hybrid environments, as well as in containers and serverless architectures, ensuring performance, and availability of applications., Datadog itself _only works in the cloud_, which is interesting, because with their market cap and customer list, you'd assume they're selling into organizations for whom cloud is a non-starter. It's possible these companies are more comfortable using the cloud for monitoring since there's little/no PII involved, but this thread is worth following (note: big competitor [New Relic](https://newrelic.com/) [also doesn't deploy on prem](https://technically.dev/posts/[https://youtu.be/Tk0gGDsmUtQ?t=1656%20490]\(https://youtu.be/Tk0gGDsmUtQ?t=1656%20490\))).

## The Datadog product suite

No $34B enterprise software company has just one product, and Datadog is no exception. Generally, their product suite fits into 4 distinct buckets. Dashboards and alerting is sort of like a meta-layer that works on top of all of this stuff.

### 1) Infrastructure monitoring

Infrastructure monitoring is keeping an eye on your core infrastructure, _below_ the application level. Datadog has [agents](https://docs.datadoghq.com/agent/) (integrations) for Docker, Kubernetes, Heroku, Ubuntu, etc. – pretty much everything you’d ever use if you’re not stuck on some legacy data center run by a guy named Karl who wears cargo pants and a Slayer tee to work. For example, here are the metrics that Datadog collects by default for their [Docker agent](https://docs.datadoghq.com/agent/docker/?tab=standard):

![metrics table](<media/8fe23858395f03d06221dbcbf219e32cf6b9f905-1344x1042.png>)

Again, this data isn’t very valuable sitting around - the real oomph of Datadog is the ability to pull this into a dashboard, visualize it, and set alerts to let you know when something is wrong. 

### 2) Application monitoring (APM)

Application monitoring is one level above server monitoring - it’s how developers look at their frontend and backend performance. If you have an [endpoint](https://technically.dev/posts/whats-an-api) that returns user information that you use to populate a profile page, you might want to monitor how fast the request goes, and if it returns the kind of data you expect it to. 

![error graph](<media/3645e6faf87123bf2b0aa0ae9547e98ea89fe0fe-1920x1200.png>)

APM is a category in and of itself, and there are entire other companies like [AppDynamics](https://www.appdynamics.com/), [DynaTrace](https://www.dynatrace.com/), and [Sentry](https://sentry.io/welcome/) that make most of their money doing this.

### 3) Log management

Recently, Datadog released a [log management product](https://www.datadoghq.com/product/log-management/) - it gathers all of the logs that your server generates, stores them, and lets you analyze and search them. Using logs is generally the next step _after monitoring_ - if Datadog shows you that something is going wack with your server, you’ll find the logs the server is emitting, which should contain useful info on what’s happening. 

![log explorer pipelines](<media/7f67516ae25a5d93fcbc483a3405bd14565b8bf2-1500x900.png>)

This is directly competitive with what [Splunk](https://www.splunk.com/) and [Elastic](https://www.elastic.co/) make their money on, so it will be interesting to see where it goes. 

These first 3 categories - infrastructure metrics, APM, and logs - are often referred to as the [3 pillars of observability](https://www.oreilly.com/library/view/distributed-systems-observability/9781492033431/ch04.html#:~:text=Logs%2C%20metrics%2C%20and%20traces%20are,ability%20to%20build%20better%20systems.) (is in some greek pantheon or whatever).

### 4) Other Stuff™ 

Sort of like Segment, and to an extent all maturing developer focused companies, Datadog has continued to release new products that aren’t groundbreaking on their own, and probably represent a tiny percentage of revenue, but help build their ecosystem and make the entire Datadog suite that much more attractive. A few examples:

-   [Continuous Profiling](https://www.datadoghq.com/product/code-profiling/): analyzing code in [production](https://technically.dev/universe/production) automatically
-   [Security Monitoring](https://www.datadoghq.com/product/security-monitoring/): real time thread detection across your app
-   [Real User Monitoring](https://www.datadoghq.com/product/real-user-monitoring/): looking at user journeys across apps

Some of these are bound to sunset at some point; every enterprise software company eventually becomes an ecosystem, as the value of each individual product is a lot higher when they're integrated together into a single package (or at least that's what my strategy textbooks told me).

And Datadog's ecosystem strategy is clearly working — about 83% of customers use more than one product, 50% use more than four products, and 26% use more than six products. \[3\] From Datadog's most recent 10-K filing: Additionally, as of December 31, 2024, approximately 50% of our customers were using more than four products, up from approximately 47% a year earlier, and approximately 26% of our customers were using more than six products, up from approximately 22% a year earlier.

## Further reading

-   My friend Adam wrote [a great piece](https://napkinmath.substack.com/p/datadog) on the history of DevOps and how Datadog came to be
-   Datadog’s documentation is generally just ok, but [their getting started guide](https://docs.datadoghq.com/getting_started/application/) is useful for breaking down the different product lines

\---

## Update: Datadog’s new security products

Since the time of writing, Datadog has been investing heavily in new security products. Here’s a quick lowdown on what they are and what they do.

The way to think about these products is that they add a **security view** to the data that the product was already collecting. E.g. Datadog knows the commands running on your servers and what they’re doing because you installed it for performance monitoring: it’s easy for them to organize that data in a different way (different charts, different alerts, etc.) that help with _security_ stuff instead of performance stuff.

### 1) Cloud security management

Datadog CSM helps teams find any vulnerabilities in their infrastructure: unsecured [endpoints](https://technically.dev/universe/endpoint) that a hacker could get into, errant commands run on a machine that might be from a hacker, etc. The first thing you get is a dashboard that shows the status of each piece of your infrastructure, and how all of it relates to each other:

![cloud security management](<media/4c8744ddd3680e7b68bc913ce0efda6426f0c474-1456x819.jpg>)

For each piece of infrastructure (a server, a [database](https://technically.dev/universe/database), etc.) you get a view of what commands are running in it, status, etc. If a suspicious command gets run (e.g. changing permissions on a server), Datadog will notify you. There’s also a facility for managing **incidents** – when a breach actually happens, or infrastructure goes down.

### 2) Application security management

This product is similar to the above, but with respect to your _application_ instead of your _infrastructure_. The basic idea is that Datadog will detect when someone is trying to attack your application, and notify you about what’s happening and where.

![application security management](<media/99e5e074d278c6cb15897a496e5c32d20de662e5-1456x910.jpg>)

### 3) Cloud SIEM

This one is interesting, since Datadog is getting into a space with some big players in it (like Splunk). SIEM (Security Information and Event Management) is the tried and true practice of ingesting massive amounts of mostly useless logs from your infrastructure and seeing what the fuck is going on with them.

Every time _anything_ happens on a server, or in a more enterprise-focused SaaS product, a **log** is generated. That log is just a bunch of text – plus a timestamp – describing what happened. User logged in. Server restarted. Configuration changed. You get it. Anyway there are so many of these – and most are innocuous – that looking through them manually, especially for large companies, is all but impossible. SIEM products help teams ingest, transform, and analyze this big data to see what’s actually going on:

![cloud siem](<media/3b81980b1952b9e514034a5a7cbe7ba3ff110c70-1456x734.jpg>)

It’s beyond me to say if this is a _good_ SIEM product, but they seem to positioning it as a cost effective, simpler alternative to products like Splunk.
