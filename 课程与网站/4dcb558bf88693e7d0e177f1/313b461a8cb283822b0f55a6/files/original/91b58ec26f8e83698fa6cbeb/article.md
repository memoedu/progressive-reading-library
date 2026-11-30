# What does Cloudflare do?

Cloudflare provides networking tools that help companies distribute their apps globally and securely.

## The TL;DR

Cloudflare provides **networking tools** that help companies distribute their apps globally in a **secure way**.

-   To make sure your apps and sites are fast no matter where your users are, developers put copies of their site in data centers across the globe, called a **CDN**
-   Cloudflare provides a giant, super fast CDN with **built in security features** to prevent attacks on your site
-   Over time, they’ve added **adjacent products** like [serverless](https://technically.dev/universe/serverless) workers, load balancing, video streaming, and serverless storage

Cloudflare [IPO'd](https://www.sec.gov/Archives/edgar/data/1477333/000119312519222176/d735023ds1.htm) back in 2019, and has grown to generate over $1.67 billion in annual revenue in 2024 \[1\] Revenue $1,669,626 (Year Ended December 31, 2024) with nearly 238,000 paying customers \[2\] From Cloudflare's most recent 10-K filing: The number of paying customers was 237,714, 189,791, and 162,086 as of December 31, 2024, 2023, and 2022, respectively. - so they're doing something right. Let's figure out what it is!

## Why investors care about Cloudflare

Perhaps the most interesting part of Cloudflare's CDN is that while the _core_ responsibility is to serve static assets to users really quickly, they've also added a few killer features on top that make the product more compelling - the basis of which is **security**. Cloudflare's CDN protects your site against **DDoS**, or Distributed Denial of Service attacks, where attackers try to take down your site by hitting it with a ton of requests.

Over time, they've added **adjacent products** like serverless workers, load balancing, video streaming, and serverless storage. Cloudflare has proven there's massive demand for their platform approach to networking infrastructure.

## The basics: a Content Delivery Network

Every website or app can basically be broken down into two pieces:

1.  **Static assets** - things that don’t change
2.  **Dynamic assets** - things that do change

Static assets tend to include things like images (logos, product images, etc.), fonts, and the skeletons for most pages on the site - these things change very infrequently, hence the “static” denomination. 

Dynamic assets, on the other hand, are things that are constantly changing - and usually differ from user to user. To quote from the [What’s a Web App](https://technically.dev/posts/whats-a-web-app) post:

> _Think about your Twitter homepage:A lot of things here don’t change much. The order and the text of the tabs on the left, the logo, the search bar – all of this is the same for everyone. But what shows up in the feed, the little picture of me next to “profile” on the left, and the trending tweets on the right – those are all dynamic. If I had to guess, this is what the Twitter page looks like before the dynamic content gets put in:Once you log in, Twitter adds your profile photo (they stored it in their _[database](https://technically.dev/universe/database)_) to the two little gray circles, and populates your feed with the right tweets and trending topics based on what they think you’ll want._ 

![twitter interface](<media/1db4fe7e387efac5de65f6881374c508a7ca5847-1456x745.png>)

![twitter dark mode](<media/79d98f98f0590ce2b8b55a087c9a6eabf6fe14b9-1456x745.png>)

The separation between static assets and dynamic assets is _very important_ - because it dictates **how fast** you can make your site or app. Static assets are cheap and easy to distribute - you can put copies on [servers](https://technically.dev/universe/server) across the world, and when a user visits the site, send them the assets from whatever server is closest to them - be it in Singapore or Virginia. Dynamic assets, on the other hand, are _much harder_ to distribute geographically, and tend to sit on one or a few centralized servers. Dynamic content is backed by an [API](https://technically.dev/universe/api), which probably sits on top of a [database](https://technically.dev/universe/database), i.e. it’s much more complex than a bunch of [HTML](https://technically.dev/universe/html) or [CSS](https://technically.dev/universe/css). 

#### 🔍 Deeper Look

The fact that content can be dynamic doesn’t necessarily mean it gets _generated_ away from the server - different types of apps can use _server side rendering_ or _client side rendering_. The debate goes back and forth, but server side rendering is [coming back into vogue](https://nextjs.org/docs/basic-features/pages).

This is where the **Content Delivery Network** (CDN) comes in. It’s a network of geographically diverse servers across the world that you can store your static assets to instead of building data centers yourself. If that sounds like [public cloud](https://technically.dev/posts/whats-cloud), that’s because it is - AWS has their own CDN product ([Cloudfront](https://aws.amazon.com/cloudfront/)), as well as GCP and Azure. You just put your static assets there, and they take care of serving users from the data center that’s closest to them. Which means faster apps.

## The core Cloudflare product: CDN

Cloudflare’s core product is just that - [a big, fast CDN](https://www.cloudflare.com/cdn/). The kicker, though, is that they implement it in a kind of funky way - via a middleman tactic. 

Instead of giving Cloudflare direct _access_ to your static assets - like you might do with [Netlify](https://www.netlify.com/) or [Vercel](https://vercel.com/) - you use them as a [DNS](https://technically.dev/universe/dns), or a Domain Name System. That means that you trust them to route your _domain_ - something like [technically.dev](https://technically.dev/) - to your actual servers. The first time someone makes a request from their browser to your site, Cloudflare acts as a middleman, and _forwards_ that request to your servers. They then _[cache](https://technically.dev/universe/cache)_ the response (i.e. the static files) in their network, replicate it across their hundreds of data centers, and deliver that the next time a user asks for it. 

![cdn diagram](<media/30e7f75b519f53f31242a026ff58a72e78e021d2-1795x840.jpg>)

In layman’s terms (as we are all laypeople), it’s a bit like a franchise. The head office for McDonalds (the server) decides what the branding and product suite looks like, and all of the franchises (the servers on the CDN) copy that. When the head office wants to make a change, like adding the McRib (please god), all of the individual stores need to take down their menus and update them. That’s what it means to **invalidate the **[cache](https://technically.dev/universe/cache)**** - it tells Cloudflare’s servers that the static assets have changed, and they need to re-request them. 

![layman terms laypeople](<media/176a06366cb57c09af19e9ba814b9b91fc47a9ac-856x480.gif>)

If you’ve ever seen the above screen, you’ve used Cloudflare. While the _core_ responsibility of Cloudflare’s CDN is to serve static assets to users really quickly, they’ve also added a few killer features on top that make the product more compelling - the basis of which is **security**. Cloudflare’s CDN protects your site against **DDoS**, or Distributed Denial of Service attacks, where attackers try to take down your site by hitting it with a ton of requests. This is a notoriously high profile method of hacking, and Cloudflare even has [a list of newsworthy DDoS attacks on their site](https://www.cloudflare.com/learning/ddos/famous-ddos-attacks/).

## The Cloudflare product suite

Aside from a DDoS-protected CDN, Cloudflare offers _a lot_ of other stuff in the [networking](https://technically.dev/universe/networking) space. There’s too much to cover here, so we’ll tackle a few illustrative examples:

### Cloudflare Workers

[Cloudflare Workers](https://workers.cloudflare.com/) let you go beyond _static_ assets, and write _[scripts](https://technically.dev/universe/script)_ (think: [Javascript](https://technically.dev/universe/javascript), C+, etc.) that run on Cloudflare’s distributed network. This is similar to [AWS’s Lambda](https://aws.amazon.com/lambda/), and represents a lot of promise for having developers skip [infrastructure](https://technically.dev/universe/infrastructure) entirely and just worry about application code. As of recently, Cloudflare also supports [storing persistent data via a key-value store](https://www.cloudflare.com/products/workers-kv/).

![web app workers](<media/468aae2c6a8b890a4c5ac6cdce86b41340a5b9e2-2220x1586.png>)

### Video Streaming

[Cloudflare Stream Delivery](https://www.cloudflare.com/products/stream-delivery/) lets you stream video to anywhere in the world quickly, using Cloudflare’s CDN. This is actually a pretty difficult problem, especially if you remember the early days of [HQ Trivia](https://en.wikipedia.org/wiki/HQ_\(video_game\)). 

### Rate Limiting

The same technology that Cloudflare uses on their CDN to block DDoS attacks can also be used (at a price, of course) to [prevent other types of attacks](https://www.cloudflare.com/rate-limiting/), and in general be specific about who can access your site. 

### Load Balancing

If your website has too much traffic for one server to handle (🤞), you might have multiple. Load balancers act as an intermediary between your user and your servers - every request hits the Load Balancer, and _it_ decides which server to send the request to, usually based on a round robin sort of thing. Cloudflare [provides this as a service](https://www.cloudflare.com/load-balancing/), as does AWS and co.

Few of these products are super compelling in of themselves, but aggregated together in the same [UI](https://technically.dev/universe/ui) and billing platform, they start to make sense as an ecosystem.

One of Cloudflare's biggest advantages comes from their scale — because they handle so, so much internet traffic, they can negotiate good deals with Internet Service Providers (ISPs) to place equipment directly in their data centers \[3\] From Cloudflare's most recent 10-K filing: Given the large customer base we have and the immense amount of Internet traffic that we manage, we are able to negotiate mutually beneficial agreements with Internet service providers (ISPs) that allow us to place our equipment directly in their data centers, which drives down our bandwidth and co-location expenses.. Doing this dramatically reduces Cloudflare's bandwidth and hosting costs, which, you know, is good for the bottom line, and making new products that can operate on thinner margins.

\---

Cloudflare is in an interesting spot, strategically. I’d generally consider them a _boring_ company - everything in networking is boring, of course - but they’ve found themselves with a product suite that’s actually pretty compelling. This quote from @sperand\_io sums it up well:

![](<media/d33ff8fba2d985794fd224c273796a3d65c9cbae-1202x496.png>)

Nothing about Cloudflare is particularly exciting by itself, but they’ve set themselves up in a position where they own [distribution](https://technically.dev/universe/distribution) (i.e. the CDN), and so adding serverless (Cloudflare Workers) on top actually worked pretty well (and the product is popular, from my experience with engineering teams). Keep an eye out. 

## Further reading

-   [The Cloudflare S-1](https://www.sec.gov/Archives/edgar/data/1477333/000119312519222176/d735023ds1.htm) has good contextual information on how they view the business, and more financial info
-   Cloudflare has an [entire learning section on their site](https://www.cloudflare.com/learning/what-is-cloudflare/) dedicated to explaining what they do!
