# What's cloud?

Cloud is how companies rent infrastructure over the internet.

## The TL;DR

[Cloud](https://technically.dev/universe/cloud) lets companies _rent_ the servers (giant computers) they run their software on _instead of buying them_.

-   Companies like AWS buy **giant computers called servers** and put them together in **buildings called data centers**
-   You **rent space on those computers** in **pre-defined pieces** of computer power and storage, and access them **through the internet**
-   **Cloud is transformative** because you **pay for how much you use**, like by the hour, instead of buying expensive equipment up front
-   Cloud gets delivered in 3 major ways: **IaaS, PaaS, and SaaS**

Cloud has probably been the single biggest change in computing over the past 20 years, and it’s core to how your company operates. So read this.

## What’s cloud?

If you indeed _are_ reading this, chances are you rent an apartment or house instead of owning ([the national rental rate in the U.S. is 36%](https://ipropertymanagement.com/renters-vs-homeowners-statistics), by the way). Why do you lease instead of buy?

-   You can’t afford to buy property in the location of your choice (sorry, Texas)
-   You can change apartments every year
-   You don’t need to deal with the hassle of maintenance (repairs, renovations, Live Laugh Love™ posters)

These benefits aren’t unique to housing: they pretty much apply to renting _anything_, like a bike ([which is a great way to stay in shape](https://www.youtube.com/watch?v=tY6ddgTUsYY)), a gym membership, or a musical instrument. **Think about cloud in the same way**: you’re renting computers instead of buying them. Let’s look at why that’s important, and not boring.

## Running software in the dark ages (i.e. before 2006)

Every company that uses or sells software needs **somewhere to run it**. 

Sometimes that happens on your actual laptop, without the internet, like regular old Microsoft Excel. But other times (most of the time today, in fact) companies will run that software on _[servers](https://technically.dev/universe/server)_, which is fancy talk for very large, very powerful computers – you’ll then **access that software** over the internet. Servers aren’t like laptops: they’re optimized for commercial use cases, and look something like this:

![server blade chassis](<media/4a6350acb253ec6d8eebf6e55e49744a5a47ab89-1100x670.jpg>)

A bunch of servers get put together in a **rack**, and a bunch of racks get put together in a very cold, very ugly building called a **data center**. That’s software on hardware 101, which will (hopefully) be the subject of another Technically post. But what does this have to do with cloud?

Before the past decade or two, when a company needed to run their software on servers, they’d need to **purchase their own servers and racks**. Like buying an apartment literally anywhere in New York City, this was _astronomically_ expensive. We’re talking in the millions of dollars to get set up, not to mention the hassle of maintenance and upgrades. 

![servers racks datacenters](<media/0ee9e7580e2489039d75e2d9f820c1b9afda71dd-1100x1118.jpg>)

## Rent your servers instead of running them!

In 2006, Amazon (you remember them, they sell books) launched [Amazon Web Services](https://aws.amazon.com/?nc2=h_lg). The idea was pretty simple: rent your industrial computers, don’t buy them. AWS set up data centers across the U.S. – giant groups of servers – and rented those out over the internet, charging by the hour. It was called EC2, short for [Elastic Compute Cloud](https://en.wikipedia.org/wiki/Amazon_Elastic_Compute_Cloud), and would be the first of many [awful, horrible product names](https://dev.to/ronsoak/let-s-have-a-look-at-how-aws-names-their-products-eye-twitch-44l2).

This was a transformative shift (I learned that phrase in _business school_) for the exact same reasons that renting apartments is:

-   Companies could start up and only pay for the computing they used, which eliminated million dollar capital expenditures
-   Companies can switch cloud providers and products whenever they want, avoiding costly vendor lock-in
-   Companies saved time and headcount from not having to maintain and upgrade their servers

Today, you’ll hear people refer to non-cloud – i.e. companies running their own data centers – as **on prem**, short for on premises. The funny thing is that in the long run, [cloud isn’t really any cheaper than on prem](https://blogs.gartner.com/marco-meinardi/2018/11/30/public-cloud-cheaper-than-running-your-data-center/) – the difference is in shifting cost from capital expenditures to operating expenses (CapEx to OpEx, as they say), and eliminating the need for giant up front investments.

#### 🚨 Confusion Alert

Sometimes, people will use “cloud” – e.g. we run this on our cloud – to refer to the network of data centers that their company has built, even though I just told you that that’s called on prem. This is uncommon, but it can trip you up: that’s why we’ll sometimes use the phrase “public cloud” to make sure we’re talking about generally accessible services like AWS, not your company’s data centers.

![where to run](<media/058df4fd2c7d3cf6a05c2d805628cd7d7ad6f573-1100x1215.jpg>)

## 3 types of cloud: IaaS, PaaS, and SaaS

The last piece of the puzzle here is understanding **how cloud is delivered and sold**. There are 3 basic models, and people can be referring to _any of them_ when you hear them shout “cloud” at their direct reports.

__[Infrastructure](https://technically.dev/universe/infrastructure)_ as a Service_ ([IaaS](https://technically.dev/universe/iaas)) is when vendors sell you access to _very basic_ computing elements: compute, storage, and [networking](https://technically.dev/universe/networking). You can think of this as an empty piece of land; it’s going to be the cheapest, but it’s not even close to ready to live in. _Examples: AWS EC2, AWS EBS, AWS Route 53_

_Platform as a Service_ ([PaaS](https://technically.dev/universe/paas)) is when vendors add a few features _on top of_ those basic computing elements that make your software deployment process easier. PaaS is more expensive than IaaS, but can save time and money, so it might be worth it. Think of this as an unfurnished apartment: there’s still a bunch of work to do to make it livable, but it’s better than nothing.

Sometimes, the same companies that sell you IaaS will sell you PaaS, and sometimes third party companies will build PaaS _on top of_ another company’s IaaS. A great example is [Elastic](https://www.elastic.co/), which sells their Elasticsearch software [deployed on AWS](https://www.elastic.co/aws-elasticsearch-service). _Other Examples: _Heroku_, AWS RDS_

_Software as a Service_ (SaaS) is when vendors built fully featured, end user focused software (think: made for you to use out of the box) that’s built on cloud. Unless you’ve etched my newsletter into a stone tablet (if you’ve done this: get in touch), you might be reading this on [Buttondown](https://buttondown.email/), which is SaaS. Also SaaS: Twitter, Salesforce, Photoshop, Gmail, etc. SaaS is like a fully furnished apartment, ready to go.

![types of cloud](<media/39339708e6f8cc2126a1ded7f5d7148dd3f09e09-1100x685.jpg>)

## “Cloud” in conversation

> _“The shift to the cloud has been transformative to our business”_

We’ve saved a bunch of time by paying AWS all of our money instead of building our own data centers.

> _“We _[deploy](https://technically.dev/universe/deploy)_ our software on AWS and use their PaaS for our _[databases](https://technically.dev/universe/database)_”_

Our software runs on AWS’s cloud, and we use some of their value add PaaS services to store our data and save us time.

> _“Our CSO is afraid of public cloud, so we still run everything in our own data centers”_

We build and run our own data centers, because we don’t trust the security of a cloud like AWS. Fun sidebar: AWS is [significantly more secure](https://www.reddit.com/r/aws/comments/7vvsnv/how_secure_is_aws/) than anything your company is going to build. But that’s none of my business.

> _“We’re doing a hybrid cloud model to reduce our risk”_

We’re using some public cloud and some of our own data centers to hedge our bets and get the benefits of both.

> _“We never store your data in the cloud so we can keep things private and secure”_

We don’t upload any of your data to the cloud over the internet: it stays on your device (like your phone).

## Terms and concepts covered

```
Deploy (software)
```

```
Servers
```

```
Racks, Data Centers
```

```
Public Cloud
```

```
On-Prem
```

```
AWS
```

```
IaaS, PaaS, SaaS
```

## Further reading

-   Today, AWS is [the largest public cloud](https://en.wikipedia.org/wiki/Amazon_Web_Services) and Amazon’s [most profitable business segment](https://www.geekwire.com/2019/amazon-web-services-powers-tech-giants-profits-slower-growth-raises-new-questions/): Google and Microsoft are rushing to catch up
-   The majority of enterprises implement [multi-cloud strategies](https://www.gartner.com/smarterwithgartner/why-organizations-choose-a-multicloud-strategy/), where they use more than one IaaS or PaaS provider 
-   Companies with heavy regulatory overhead like insurers and banks [have been slow to move to public clouds](https://www.pwc.com/us/en/industries/financial-services/library/banks-public-cloud.html)
