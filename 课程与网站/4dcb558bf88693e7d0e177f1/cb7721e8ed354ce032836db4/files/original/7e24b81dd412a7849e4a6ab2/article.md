# What does Zapier do?

Zapier is a tool that helps business people make custom integrations between their favorite tools, without needing to write any code.

## The TL;DR

[Zapier](https://zapier.com/) is a tool that helps business people **make custom integrations** between their favorite tools, without needing to write any code.

-   Most SaaS tools rely on some sort of **integration** to get the data you need in the place you need it (e.g. Salesforce data in Hubspot)
-   Tools have native, built-in integrations for popular stuff, but building **custom ones** for what you need requires developer time
-   Zapier lets you create custom integrations – to share data, trigger workflows, and more – **without having to code** or rely on your engineers
-   Recently, Zapier has been **expanding their product line** with a tool to create custom forms + a no-code database

Zapier claims that almost 70% of the Fortune 1,000 use the tool in some capacity, so it’s pretty popular. But to understand Zapier, one must first understand the humble integration.

## What’s an integration?

Just about every SaaS tool’s website will, at some point, mention their “[integrations](https://technically.dev/universe/integration)” – what _are_ those? 

In short, an integration is just **when one system or tool works with another one**. In the context of SaaS tools, more often than not integrations fall into one of two categories:

### 1) Data sharing – tool #1 automatically sends data to tool #2

A simple, and common, example of a data sharing integration is between [Hubspot](https://www.hubspot.com/) and [Salesforce](https://www.salesforce.com/). Hubspot is marketing’s system of record, and Salesforce is sales’s system of record – and those teams often need to share data. Marketing might want to run a campaign against existing customers with contracts up for renewals; Sales might want to know who has engaged most with marketing emails so they can reach out for upsells. So Hubspot data needs to be in Salesforce, and Salesforce data needs to be in Hubspot.

And indeed, Hubspot has a [Salesforce integration](https://www.hubspot.com/products/salesforce) that in their words lets you “Sync HubSpot with Salesforce for a fast, reliable, and powerful integration between your two platforms.” I.e. business speak for the above. Now, in your Hubspot CRM, you can see which customers are up for renewal, and trigger an automated email campaign to them.

### 2) Triggers – tool #1 makes something happen in tool #2

Beyond just sharing data, you might need to _take action_ based on data in one tool, inside of another tool. A common one at startups I’ve worked at is sending automatic Slack messages any time something important happens in marketing or sales. At Retool, we had a #big-fish channel where any time a new contact got added to Hubspot who worked at a big company, a message got sent to the channel (as if to say, go get ‘em salespeople). 

The funny thing about integrations is that they’re **two-sided** – in other words, it would equally make as much sense for Hubspot to build an integration to get Salesforce data into Hubspot as it would for _Salesforce_ to build an integration to get Salesforce data into Hubspot. So you’ll often see double integrations – different ones built by respective engineering teams at the integrating companies – with different designs and priorities.

## How integrations work under the hood

At its core, when a company “builds” an integration, what they’re _really_ doing is creating automation around another tool’s available [APIs](https://technically.dev/universe/api). A developer could conceivably use those APIs themselves and built an identical integration; it’s just nicer to not have to do that. In other words, there’s rarely any “secret access” that a tool has to another tool’s data. 

I’ll prove this to you. Let’s take a look at that Hubspot <> Salesforce integration we talked about earlier. If you were a developer, how might you get Salesforce data into your Hubspot CRM without the native Hubspot integration? After several hours of sifting through their inanely-organized API docs, I found a [simple query](https://developer.salesforce.com/docs/platform/graphql/guide/graphql-about.html) to retrieve Salesforce contacts using [GraphQL](https://technically.dev/posts/whats-graphql):

```
    query contacts {      uiapi {        query {          Contact {            edges {              node {                Id                Name {                  value                }              }            }          }        }      }    }
```

Armed with plentiful contact data from Salesforce, you’d then use Hubspot’s [Contacts API](https://developers.hubspot.com/docs/api/crm/contacts) to insert a new contact (or update an existing one) into Hubspot for each one from Salesforce. You could put this code on a [server](https://technically.dev/universe/server) and set it to run every hour, day, whatever suits your fancy. This is admittedly a simplification, but you get the gist – an integration is just APIs from two tools working in tandem. 

You’d never actually write this code, because Hubspot has a **native integration** that does this for you. A native integration is just an integration built by the tool you’re using that does the integrating you need, without requiring you to write any code or [query](https://technically.dev/universe/query) APIs yourself. Over time, these integrations usually get better and better to the point where you’d be an idiot to do it yourself, barring some intense need for customization. 

But in many cases, the tools you’re using simply won’t have the integrations that you need to use them properly. But they _will_ have the APIs that let you build those integrations yourself if you’re so inclined. All in all, this can be a good deal of work and is likely not as high priority for your engineering team as customer facing stuff. So what’s a Marketer or Salesperson (or anyone else) to do when they need a custom integration?

# The Zapier product: integrations for the people

The Zapier product is very simple – it lets you connect a tool to another tool without writing code. The easiest way to explain it is to show you what it looks like. 

As many of you know, we have a **paid tier** here at Technically. Inexplicably, for reasons beyond my understanding, sometimes, occasionally, every now and then, subscribers cancel their subscriptions. I’d like to understand _why_ they’re canceling, so I want to automatically send an email to whoever cancels asking them what I could have done better. I can do that in Zapier pretty easily.

Stripe is my payment provider, so they have the data on when people cancel. And I’ll use Gmail to send emails from my account. Getting this done is as simple as picking the apps you want to integrate, choosing which events or data you want to trigger based on, and adding the steps you want to take. 

I start by choosing Stripe as my trigger app (and [authenticate](https://technically.dev/posts/how-does-authentication-work) to it, which is not shown here) and pick from a list of different events that Zapier recognizes.

![canceled subscription stripe](<media/81f09445833869d04a1a06eecf72e06168e82f5d-2048x1234.png>)

In the screenshot below, I’m adding the customer email field from Stripe into the “to” of the email. Zapier takes care of automatically populating these fields so you just need to choose them from a simple dropdown.

![select customer email](<media/b9201bcdced81374a5286dd669d8c0ae1ad106a9-1456x865.jpg>)

Then, I’ll fill in who to send the email from, the subject, and the body, and I’m ready to go.

![send cancellation email](<media/28ada5bd9cd560d3f08b9bd419fa58f7373bf0bd-2048x1215.png>)

This is a simple two step workflow, from Stripe to Gmail. But you can add as many steps as you want, using as many tools as you want. You can also format your data in between steps, and add in filters. If we wanted to limit this workflow to only customers in the US, I can add a filter step that limits the currency type to USD:

![zapier test setup](<media/54416128213aa2f1bbb2085639f4b25640846f3d-2048x1232.png>)

There are something in the range of 5,000 different apps on Zapier, some popular and well supported like Stripe and Gmail, and others less so. Some of these apps are built and maintained by Zapier themselves, while others are created by the developers of those apps, and the community. Speaking of which…

One thing I would be remiss not to mention is [Zapier’s community](https://community.zapier.com/). They have an active mix of events, [help forums](https://community.zapier.com/get-help-50), [show and tell](https://community.zapier.com/show-tell-5), and even [learning courses](https://learn.zapier.com/). There’s also a [directory of contractors](https://zapier.com/experts) for outsourcing your Zapier usage. 

To the keen observer, there seems to be a good deal of **marketing fluff** in this automation space, not from Zapier themselves but from these so-called “experts” who make money off of it. A perusal through LinkedIn and Twitter reveals no shortage of people claiming to save you 20+ hours a week by creating simple automations, “10x automation guys”, etc. I find that there’s a lot of exaggeration – especially on social media – as to what you’d realistically use a tool like Zapier for and how much time it can actually save you. Some have dubbed this the Notion Effect™.

# Other Zapier things

Like many of the companies that we cover here at Technically, Zapier started out as a specific tool for a specific thing, but over time they’ve expanded their scope into adjacent product areas. 

### 1) Interfaces – forms and frontends for your automations

Zapier interfaces let you put basic forms and webpages up, without writing code, for you to gather data to use in your zaps. Here’s a simple of example of a lead capture form that I’m working on in their form editor:

![contact us form](<media/4488394c0c3124a680092f57961c166d78d59fa4-2048x1211.png>)

Because this form is native to Zapier, it’s easy to take the data people put into it and send it right to whatever automations you want (although it wouldn’t have been that much harder to create a simple Zap to do that with whatever other form provider you’re using).

### 2) Tables– a no-code database

[Zapier Tables](https://zapier.com/tables) let you store data from and for your Zaps in an easy to use interface. Think of it like a [database](https://technically.dev/universe/database), but you don’t need to write code to view or edit your data. If any of your automations generate new data that you want to store, or in cases where a table is the best interface for what you’re doing (like a CRM), this might work.

![data table](<media/2833b65bd01ecf25fe07a8649fbd53d64ae6ad74-1340x882.png>)

Both of these products are in “beta” at the time of writing so they’re not fully available or ready to go yet.

You’ll notice that both interfaces and tables expand Zapier’s reach beyond just the “automation” part of their world, and into adjacent product areas. For interfaces, they’re competing with products like Retool, Hubspot’s form builder, Webflow, etc. For tables, you’re looking at Airtable, Google Sheets, etc. But the bet is that because you’re doing your automation in Zapier, it’s a lot more convenient to do some other things there too.
