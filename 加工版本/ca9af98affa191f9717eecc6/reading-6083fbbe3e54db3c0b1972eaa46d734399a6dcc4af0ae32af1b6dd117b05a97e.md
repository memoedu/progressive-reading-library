# Algolia 是做什么的？

Algolia 提供一套 tools，帮助 engineers 在他们的 apps 中 build search functionality。

## 简而言之（TL;DR）

Algolia 提供一套 tools，帮助 engineers **在他们的 apps 中 build search functionality**。想想看：就是字面意义上的 search bars。

-   许多最常被访问的 websites（想想 Amazon、Netflix、Youtube、Lululemon）都依赖 **frictionless search experience**
-   Search 基于对你的 data 进行 **crawling** 和 **indexing**，有点像书末的 index
-   从零开始 Building search 和 discovery 是 **complicated** 的，而且需要相当程度的 specialized expertise
-   Algolia 通过一套 developer tools 提供‘**search as a service**’，另外还提供一个 dashboard，用于 configure settings 和 track usage

Algolia 声称每年有近 2T 次 searches 和 17,000 家 customers，因此它绝对是一家值得深入了解的公司。

## search 究竟是如何 work 的？

要理解如何为你的 app _outsource_ search，我们首先必须理解 search 究竟_是什么_。让我们以 Google Search 为例，这是一个你或许听说过的小 search engine。

大多数 search 依赖一个叫作 **indexing** 的 concept。如果你曾翻查过一本厚厚的科学教科书，你可能会先跳到末尾的 index，找到所需的 keywords，再翻回 associated pages。同样的 principle 也适用于 web。Google maintains 一个 index（可以把它想成 [database](https://technically.dev/universe/database)），其中包含大多数 web pages 的 relevant information。

[_一个书籍 index 的示例_](https://www.pdfindexgenerator.com/what-is-a-book-index/)

![index page](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/ca9af98affa191f9717eecc6/media/a1370087cddf105b738ea828c329d6308b8a226b-500x364.png>)

index 是如何 created 的？

### Web Crawlers（网络爬虫）

Web crawlers（也称 spiders、robots、agents）是一些 programs，它们 scan website links，并了解这些 links 对应的内容。crawlers 从一个已知的 websites list 开始，然后沿 page links 进行 recursively traversing。它们获取 relevant webpage information，包括 content text、title 和 descriptions，并将这些信息 add 到 associated index。由于 [HTML](https://technically.dev/universe/html) 非常 structured 且 rigid，这些 crawlers 可以 programmatically 了解一个 site 上它们需要知道的所有内容。如果你听说过 SEO，它很大一部分就是 optimizing 你的 site，使这些 crawlers 很容易找到所需内容。

需要 search 时，Google 会在 index 上 apply 一个 [ranking algorithm](https://www.geeksforgeeks.org/page-rank-algorithm-implementation/)，以 serve 最 relevant 的 results。可以说，这个 algorithm，以及几十年来对它的 improving，就是他们的“独门秘方”，也是他们的 results 似乎比其他 search engines 更 relevant 的原因。

那么，这与你的 app 有什么关系？对于 Google，你正在 searching 的 **data** 是全世界所有的 websites（以及 images、videos 等）。但对于你的 app，你很可能是想 build 一个东西，让你的 users 能够 search 你的 **app data**。对 Netflix 来说，这些是剧集和电影；对 Amazon 来说，则是 products，等等。

因此，正如 Google crawls public web 一样，Algolia indexes 你提供给它的 data。在这两种情况下，都会出现类似的 complexities：

-   你如何 handle synonyms（例如，user types 的是‘satchel’而不是‘bag’）？
-   没有 results 时，你会怎么做？
-   对于用不同 languages 写成、或来自特定 geographies 的 searches，你如何 handle？
-   你如何针对某些 user types 来 personalize results？
-   你如何从不太 defined 的 searches 中 glean context？

当然，所有这些都必须做得 _fast_。Google 上一次典型的 [query](https://technically.dev/universe/query) 耗时不到十分之一秒——而且它 traverses 的是整个 internet！

你不必逐一对这些（以及更多）bespoke conditions 进行 scope、prototype 和 handle，Algolia 让你能够轻松地开箱即用地应对它们。

## Algolia 的 core product：search

Algolia 的主打 product 是 website search，他们将其分为三个 steps：**configure**、**observe** 和 **enhance**。让我们逐一看看。

![empty index](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/ca9af98affa191f9717eecc6/media/a81bee1b6fd6026945f3aa57fdbb3d71566c1350-2048x1515.png>)

<strong>Upload/Configure：</strong>第一个 step 是 uploading 你的 data 并 configuring search functionality。为了让 Algolia run 它们的 search，你首先必须把你希望 users 对其 run search 的 data 交给它们。大多数 engineers 选择通过 [API](https://technically.dev/universe/api) 将 data send 给 Algolia，但也可以手动或通过 CSV/JSON files added data，我选择了后者。

#### 🧠 帮你回忆一下

**JSON 是什么？**JSON **J**ava**S**cript **O**bject **N**otation)是一种 lightweight、simple 的 storing data 形式。这些 data 由 **objects** 组成，而这些 objects 又由 simple **key\_value pairs** 组成。由于它的 readability 和 versatility，许多 APIs 和 web servers 都以 JSON format 来 output data。

下面是我们 sample dataset 中一个 JSON Kindle object 的实际 example。

![amazon kindle paperwhite](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/ca9af98affa191f9717eecc6/media/bd1b6d69972c3dc9d5d5b4ef957a3dcf6105ba84-1840x1614.png>)

随后，Teams 可以通过 [UI](https://technically.dev/universe/ui) 来 configure 具体的 search settings，其中大多数 complex scenarios 只需点击几下即可 handled。在这个 example 中，我们 set 了 users 可以 search 的 properties，并 added 一个将 applied 于 user searches 的 synonym。

configuration options 相当丰富，包括 results 如何 sorted、search 对 typos 有多 tolerant，以及如何 handle 没有 results 的情况。

<strong>Observe：</strong>Search 是否有帮助，取决于它为 end users 提供的 value。Algolia 让你能够通过 usage [analytics](https://technically.dev/universe/analytics) 轻松 track users 与你的 search 进行 interact 的方式。

为了让 Algolia 能够 properly track product usage 和 clicks，它需要一些关于 users 如何与你的 search 进行 interacting 的 telemetry。这需要 [event tracking](https://technically.dev/posts/what-does-segment-do)。

![events sending methods](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/ca9af98affa191f9717eecc6/media/96dcd7145343ddf4aa6a57d84c51356213019a40-1186x1344.png>)

有几种 add events 的方式：

-   [InstantSearch](https://www.algolia.com/doc/guides/building-search-ui/what-is-instantsearch/js/)：Algolia 已经 built 并持续 maintains 一个 [Javascript](https://technically.dev/universe/javascript) library，它提供一套 prebuilt UI components（search bar、filter sidebar、item-list），teams 可以开箱即用。如果 teams 使用这些 components 来 build 它们的 Search UI，那么 event collection 就像把一个 property setting 为‘true’一样简单。 
-   API [Client](https://technically.dev/universe/client)：Teams 也可以使用 Algolia 的 API client，在 user clicks 特定 items 时，它们必须向该 client 手动 send events。这些 events 可以 in bulk 或 individually 地 sent，一个‘click’ API call 的 sample 可能如下所示：

![algolia click api](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/ca9af98affa191f9717eecc6/media/041e3cdaceb2682d4bbf4399573fb69fda17e191-1194x894.png>)

这个 request specifies：这是一个由特定 user sent 到特定 index 的 click event。

随着 events 被 triggered，Algolia 会 logs 并 analyzes 它们，以 create 有用的 [metrics](https://technically.dev/universe/metric)，例如 total searches、随时间变化的 trends，甚至 user click properties（searched 的是‘iPad’的 users 最后 click 了哪个 item？）。

<strong>Enhance：</strong>Enhance 提供 tools，以便根据 usage 和 user patterns 来 improve search experience。尽管最初的 search configuration 不太可能是最 optimized 的，Algolia 还是加入了 AI functionality，以 auto-improve 这一 experience，包括对常见 synonyms 的 automatic creation、items 的 dynamic re-rankings，以及 user personalization strategies。

_AI Synonyms 的 Example_

![dynamic synonym suggestions](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/ca9af98affa191f9717eecc6/media/e98cd01162b624209c970db2dc37da993534cd07-1862x698.png>)

## Algolia 的其他 products

虽然 product search 是 Algolia 的主要 offering，但他们已进一步拓展到 product recommendations 和 discovery。Users 可能清楚自己最初在寻找什么，但 Recommend 会通过 tailored suggestions 来 augments 这种 experience。

Algolia 提供了几种常见的 recommendation patterns：

![casual clay ceramic](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/reading/ca9af98affa191f9717eecc6/media/4eee637a76b1b268a3b5818f7a76192d5b8a63d7-1790x1248.png>)

-   Complementary Recommendations（经常被 bought together 的 Products）
-   Alternative recommendations（users 会在其间 switch between 的 Products）
-   Trends Recommendations（被 searched 得更频繁的 Products）

这些 recommendations 依赖于 supervised [machine learning](https://technically.dev/universe/machine-learning) models，它们以 product data 和 user interactions 进行 trained。它们会 analyze user events，以 create 包含 interactions 的 tables，再从中 pull patterns 并 showcase recommendations。你可以在[这里](https://www.algolia.com/doc/guides/algolia-recommend/overview/)进一步阅读。

## 谁在 uses Algolia？

如果你从未注意到某个 site 在 using Algolia，那可能是件好事！Search 本来就应该能直接‘work’——除非遇到问题，否则你其实不该注意到它。Algolia 被广泛 used 于 startups 和 enterprises，包括一些知名品牌，如 [Lacoste](https://www.algolia.com/dg/customer-stories-lacoste) 和 [Coursera](https://resources.algolia.com/customer-stories/coursera)。

一旦一家公司的规模和 offerings 的数量达到一定程度，在内部 build 这种 functionality 可能就更合理了。由于 search 是 user experience 中如此关键的一环，一些 teams 开始倾向于自行 owning 为其 rankings 提供支持的 algorithms（包括我们在 TL;DR 中提到的大多数公司）。[这里](https://doordash.engineering/2017/07/06/powering-search-recommendations-at-doordash/)有一篇不错的文章，介绍了 Doordash 如何处理这个问题。