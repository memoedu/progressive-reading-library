# What Does Algolia do?

Algolia provides a set of tools that helps engineers build search functionality into their apps.

## The TL;DR

Algolia provides a set of tools that helps engineers **build search functionality into their apps**. Think: literal search bars.

-   Many of the most commonly visited websites (think Amazon, Netflix, Youtube, Lululemon) are dependent on a **frictionless search experience**
-   Search is based on **crawling** and **indexing** your data, kind of like the index in the back of a book
-   Building search and discovery from scratch is **complicated** and requires a good degree of specialized expertise
-   Algolia provides ‘**search as a service**’ through a suite of developer tools, plus a dashboard to configure settings and track usage

Algolia claims almost 2T searches a year and 17,000 customers, so it’s definitely a company worth diving into.

## How does search actually work?

To understand how you _outsource_ search for your app, we must first understand what search _is_ in the first place. Let’s take the example of Google Search, a small search engine you may have heard of.

Most search is reliant on a concept called **indexing**. If you’ve ever scoured a large scientific textbook, you may have skipped to the end index to find the keywords you needed before flipping back to the associated pages. The same principle applies on the web. Google maintains an index (think, [database](https://technically.dev/universe/database)) with relevant information on most web pages.

  
[_A sample book index_](https://www.pdfindexgenerator.com/what-is-a-book-index/)

![index page](<media/a1370087cddf105b738ea828c329d6308b8a226b-500x364.png>)

How is the index created? 

### Web Crawlers

Web crawlers (aka spiders, robots, agents) are programs that scan website links and learn what they’re all about. The crawlers start at a known list of websites before recursively traversing through page links. They pick up relevant webpage information, including content text, title, and descriptions, and add these to the associated index. Because [HTML](https://technically.dev/universe/html) is so structured and rigid, these crawlers can learn everything they need to know about what’s on a site programmatically. If you’ve ever heard of SEO, a big part of it is optimizing your site so that it’s easy for these crawlers to find what they need.

When it’s time to search, Google will apply a [ranking algorithm](https://www.geeksforgeeks.org/page-rank-algorithm-implementation/) on the index to serve the most relevant results. That algorithm – and the decades spent improving it – is arguably their “secret sauce” and why their results seem to be more relevant than other search engines.

So how does this relate to your app? With Google, the **data** that you’re searching through is all of the websites (and images, videos, etc.) in the world. But with your app, you likely are trying to build something that lets your users search through your **app data**. For Netflix that would be shows and movies, for Amazon it would be products, etc. 

So just as Google crawls the public web, Algolia indexes the data you provide to it. In both cases, similar complexities arise:

-   How do you handle synonyms (e.g. user types ‘satchel’ instead of ‘bag’)?
-   What do you do when there are no results?
-   How do you handle searches written in different languages or stemming from specific geographies?
-   How do you personalize results to certain user types?
-   How do you glean context from less defined searches?

And of course, all of this has to be done _fast_. A typical [query](https://technically.dev/universe/query) on Google will take less than a tenth of a second – and that traverses the entire internet!

Rather than having to scope, prototype, and handle each of these (and many more) bespoke conditions, Algolia makes it easy to address these out of the box. 

## Algolia’s core product: search

Algolia’s bread and butter product is website search, which they break into three steps: **configure**, **observe**, and **enhance**. Let’s take a look at each.

![empty index](<media/a81bee1b6fd6026945f3aa57fdbb3d71566c1350-2048x1515.png>)

**Upload/Configure:** The first step is uploading your data and configuring the search functionality. In order for Algolia to run their search, you first must give them the data you want users to run search on. Most engineers opt to send their data to Algolia via [API](https://technically.dev/universe/api), but data can also be added manually or via CSV/JSON files, which I chose.

#### 🧠 Jog your memory

**What's JSON?**JSON **J**ava**S**cript **O**bject **N**otation)is a lightweight, simple form of storing data. The data is comprised of **objects**, which are are made up of simple **key\_value pairs**. Due to its readability and versatility, many APIs and web servers output data in JSON format.

Here’s an actual example of a JSON Kindle object from our sample dataset.

![amazon kindle paperwhite](<media/bd1b6d69972c3dc9d5d5b4ef957a3dcf6105ba84-1840x1614.png>)

Teams can then configure the specific search settings through the [UI](https://technically.dev/universe/ui), with most of those complex scenarios handled in just a few clicks. In this example, we set the properties that users can search on and added a synonym to be applied to user searches.

There’s no shortage of configuration options, including how results are sorted, how tolerant the search is to typos, and how to handle no results.

**Observe:** Search is only as helpful as the value it provides for end users. Algolia makes it easy to track the ways users interact with your search via usage [analytics](https://technically.dev/universe/analytics). 

In order for Algolia to properly track product usage and clicks, it needs some telemetry into the ways that users are interacting with your search. This requires [event tracking](https://technically.dev/posts/what-does-segment-do). 

![events sending methods](<media/96dcd7145343ddf4aa6a57d84c51356213019a40-1186x1344.png>)

There are few ways to add events: 

-   [InstantSearch](https://www.algolia.com/doc/guides/building-search-ui/what-is-instantsearch/js/): Algolia has built and maintains a [Javascript](https://technically.dev/universe/javascript) library which provides a prebuilt set of UI components (search bar, filter sidebar, item-list) that teams can use out of the box. If teams use these components to build their Search UI, event collection is as easy as setting a property to ‘true’. 
-   API [Client](https://technically.dev/universe/client): Teams can also use Algolia’s API client, to which they must manually send events when a user clicks on specific items. These can be sent in bulk or individually, and a sample ‘click’ API call might look like this:

![algolia click api](<media/041e3cdaceb2682d4bbf4399573fb69fda17e191-1194x894.png>)

This request specifies that it was a click event, sent to a specific index, by a specific user.

As events are triggered, Algolia logs and analyzes them to create helpful [metrics](https://technically.dev/universe/metric) like total searches, trends over time, and even user click properties (which item did users who searched for ‘iPad’ click on?). 

**Enhance:** Enhance provides tools to improve the search experience based on usage and user patterns. While the initial search configuration is unlikely to be the most optimized, Algolia has added AI functionality to auto-improve the experience, including automatic creation of common synonyms, dynamic re-rankings of items, and user personalization strategies.

  
_Example of AI Synonyms_

![dynamic synonym suggestions](<media/e98cd01162b624209c970db2dc37da993534cd07-1862x698.png>)

## Algolia's other products

While product search is Algolia’s main offering, they’ve expanded further into product recommendations and discovery. Users might understand what they’re initially looking for, but Recommend augments the experience through tailored suggestions.

There’s a few common recommendation patterns Algolia offers:

![casual clay ceramic](<media/4eee637a76b1b268a3b5818f7a76192d5b8a63d7-1790x1248.png>)

-   Complementary Recommendations (Products that are frequently bought together)
-   Alternative recommendations (Products that users switch between)
-   Trends Recommendations (Products that have been searched more frequently)

The recommendations rely on supervised [machine learning](https://technically.dev/universe/machine-learning) models that are trained on product data and user interactions. They analyze user events to create tables with interactions, from which they can pull patterns and showcase recommendations. You can read more [here](https://www.algolia.com/doc/guides/algolia-recommend/overview/).

## Who uses Algolia?

If you’ve never noticed a site using Algolia, that’s probably a good thing! Search is meant to just ‘work’ - you shouldn’t really notice it unless you hit a snag. Algolia is used broadly across startups and enterprises, including some well-known brands like [Lacoste](https://www.algolia.com/dg/customer-stories-lacoste) and [Coursera](https://resources.algolia.com/customer-stories/coursera).

Once a company hits a certain size and volume of offerings, it can make more sense to build the functionality in-house. With search being such a critical aspect of user experience, certain teams begin to lean on owning the algorithms powering their rankings themselves (including most of those mentioned in our TL;DR). There’s a nice read on how Doordash manages this [here](https://doordash.engineering/2017/07/06/powering-search-recommendations-at-doordash/).
