# What does Postman do?

Postman is a suite of tools that helps developers build, test, and use internal and external API endpoints.

## The TL;DR

Postman is a suite of tools that helps developers **build, test, and use **[API](https://technically.dev/universe/api)** endpoints**. 

-   The whole world is pretty much made up of APIs, and **tons of developer hours** are spent working with them
-   The default way of working with APIs is via the **terminal in `cURL`**, or **client libraries** in your favorite programming languages
-   Postman gives developers a nice **UI for working with APIs**: making requests, authenticating, testing, and even permissions

At the time of writing, there are more than 20M developers on the platform (at least according to their site), so it’s pretty popular!

## It’s an API-First world

Pretty much everything in software is just a bunch of [APIs](https://technically.dev/universe/api) – so understanding Postman means understanding what those APIs are, what they do, and most importantly, how developers work with them.

#### 🔮 Dependencies

If you haven’t yet, check out the Technically posts on [API basics](https://technically.dev/posts/whats-an-api) and [working with APIs 101](https://technically.dev/posts/apis-for-the-rest-of-us). This section will touch on APIs briefly, but to go in depth you’ll want to read these.

Let’s start with a brief history of APIs. The oldest widely adopted API protocol is called SOAP, and it was released all the way back in 1998. Today, the most common protocol is REST, released in 2000. 

These are just protocols (blueprints), though; what really matters is what developers _did with them_. Amazon and eBay would create some of the first partner APIs in the early 2000s. In the mid-2000s Twitter and Facebook would release [public APIs](https://technically.dev/universe/public-api). But the release of [Amazon Web Services (AWS)](https://technically.dev/posts/aws-for-the-rest-of-us) and the launch of the iPhone are the two catalysts that would really help bring about an API-first world. AWS showed us that web APIs could be used to deploy [infrastructure](https://technically.dev/universe/infrastructure) – not just interact with a [database](https://technically.dev/universe/database) – which changed the way companies did business. The iPhone kicked off the “everything is mobile” phase, allowing products like [Twilio](https://technically.dev/posts/what-does-twilio-do) and Google Maps to emerge with APIs that would become essential for mobile development.

Every piece of software you use is a collection of internal, public, and partner APIs with varying degrees of “faces” or [frontends](https://technically.dev/posts/the-details-frontends-and-backends). If you’ve ever used Zapier to create a new record in your CRM every time a new email appears in your inbox, you’ve used a pretty [frontend](https://technically.dev/universe/frontend) to interact with those APIs. 

So how do developers actually _use_ these APIs? There are a few ways:

-   [`cURL`](https://curl.se/) is a popular command line tool for making API requests from your [terminal](https://technically.dev/universe/terminal)
-   [Client](https://technically.dev/universe/client) libraries written in specific programming languages like Ruby or [Javascript](https://technically.dev/universe/javascript)
-   UIs provided by the API provider (more rare)

With more non-developers at companies needing to interact with various APIs and existing tools not being the best when it comes to collaboration, there was a need arising for a dedicated toolkit for testing and working with APIs.

In [2012](https://blog.postman.com/how-we-built-postman-product-and-company/) Abhinav Asthana decided to release his API testing side project to the Chrome Web Store. It quickly racked up half a million users (!) and he promptly turned it from a side project into a real company. And that company is Postman!

## Postman the product

Postman is an “API platform” – admittedly not a very useful or specific description – with many different products that can help you design, build, test, and iterate on your APIs. You can think of it as a development environment for APIs. We’ll go over a few of Postman’s products and features here, but you get more depth if you want it from [their site here](https://www.postman.com/product/what-is-postman/).

### API Client

This was the product that got me the most excited when I first stumbled upon Postman. `cURL` was a great command line tool, but it was a bit intimidating to use and difficult to parse the output. With Postman’s client you can explore, debug, and test API requests for [HTTP](https://technically.dev/universe/http), REST, SOAP, [GraphQL](https://technically.dev/posts/whats-graphql), and even WebSockets. Everything is formatted in a way that is very easy to read and there is built in support for [authentication](https://technically.dev/universe/authentication). It’s a much nicer experience than writing `cURL` requests in the terminal, to say the least.

With [Postman Collections](https://www.postman.com/collection/) you can save your API requests for reuse and share them with your teammates. When I would build simple internal tools with my team, it was great being able to use the API Client to easily interact with different APIs. I could store my credentials and settings rather than always having to remember them when using the command line. The Postman [UI](https://technically.dev/universe/ui) also helped me understand what parameters were available to me, plus it has autocomplete for the request headers and body.

![twitter api single](<media/e3be3b74adb7be429b8f7279f41fb37c295beb86-1200x768.png>)

### API Documentation

Documentation is one of the first resources developers look at when they’re working with a new API (obviously), but _writing_ that documentation is usually a low priority on a developer’s to-do list. 

For example, when I was working at GitHub there was a [query](https://technically.dev/universe/query) param in one of our APIs, `?w=1`, that ignores white space in a diff view. It existed since 2011, but was never documented and it wasn’t until 2018 that it was finally [turned into a button](https://github.blog/2018-05-01-ignore-white-space-in-code-review/). If you are designing your API with the [OpenAPI specification](https://www.openapis.org/), Postman will automatically create documentation for you, making it that much easier to keep your documentation as up to date as possible.

![postman api overview](<media/e6bf245c33b6ea885cdafc40e281990bf3b7ff40-1200x768.png>)

### API Builder

Postman isn’t just for _using_ APIs that others have built – it also has functionality for helping you build and design your own. The [schema](https://technically.dev/universe/schema) editor will validate your specifications with its built-in linting engine (basically, code spell check) and the API Builder will allow you to manage the lifecycle from creation to [deployment](https://technically.dev/universe/deploy) by helping you with versioning, testing, and developing.

![slack web api](<media/7a534f7e968af58ee5aa458cf809862604f20204-1200x768.png>)

### API Testing

Part of building APIs is testing APIs, and making sure that requests return what they’re expected to, edge cases are properly handled, etc. Postman makes it easy to test your APIs and integrate those tests into your [CI/CD pipeline](https://technically.dev/posts/whats-cicd) with their [Newman command line Collection Runner](https://learning.postman.com/docs/running-collections/using-newman-cli/command-line-integration-with-newman/). 

![postman echo test](<media/d69d7af1fd81f6beff2fb05f2b183ef07ebd3601-1200x768.png>)

### API Network and permissions

As your company gets larger, who has access to what API starts to become a whole thing. Postman lets you granularly allocate permissions based on who the user is. You can give only employees access to your private network, foster a community with your public network, and soon Postman will allow you to give access to specific APIs to external partners.

![postman workspaces](<media/6f3af68c016ff230ade4ee5e534142ab677e8e30-1240x768.png>)

## Further Reading

-   Postman created a sweet [graphic novel](https://api-first-world.com/) that’s worth a read
-   The [explore section](https://www.postman.com/explore) of their site is a giant (interesting) public listing of APIs across the web
