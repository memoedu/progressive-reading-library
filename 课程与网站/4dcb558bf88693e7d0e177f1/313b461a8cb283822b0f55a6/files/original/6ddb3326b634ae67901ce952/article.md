# What's an API?

APIs take inputs and give you predictable outputs.

## The TL;DR

Application Programming Interfaces ([APIs](https://technically.dev/universe/api)) are like drive-thru windows, but in code: they **take inputs and give you predictable outputs**. 

-   At its core, an API is a **bunch of code** that takes an **input** and gives you an **output**
-   Most **modern applications** (like Excel) are a bunch of **APIs working together**
-   Sometimes, companies will make parts of their APIs **publicly available**, like [Twitter](https://developer.twitter.com/en/docs) or [Google Maps](https://developers.google.com/maps/documentation)
-   APIs are one of the **more confusing concepts** in software, because they can mean a lot of different things

APIs power most of modern software development, and are a key part of being able to talk intelligently about code. So read this!

## What’s an API (theoretically)?

If you want to understand APIs, there’s an important separation to make: there’s the **technical definition** of an API, and then there’s how people actually use the concept **in conversation**. They’re _very_ different, which is why this stuff can get so confusing. Let’s tackle the technical definition first.

![api black box](<media/528d1fb1bd3c395ecd1e3b96bc0908f3bffbfee2-1476x942.jpg>)

An API is a group of logic that takes a specific input and gives you a specific output. A few examples:

-   If you give the **Google Maps API** an address as an _input_, it gives you back that address’s lat / long coordinates as an _output_
-   If you give the [**Javascript Array.Sort API**](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort) a group of numbers as an _input_, it sorts those numbers as an _output_
-   If you give the **Lyft Driver API** a start and finish address as an _input_, it finds the best driver as an _output_ (I’m guessing)

When engineers build modules of code to do specific things, they clearly define what inputs those modules take and what outputs they produce: that’s all an API really is. When you give an API a bunch of inputs to get the outputs you want, it’s called **calling the API**. Like calling your grandma.

### Inputs

An API will usually tell you _exactly_ what kind of input it takes. If you tried putting your name into the Google Maps API as an input, that wouldn’t work very well; it’s designed to do a very specific task (translate address to coordinates) and _henceforth_ it only works with very specific types of data. Some APIs will get _really_ into the weeds on inputs, and might ask you to format that address in a specific way. 

### Outputs

Just like with inputs, APIs give you really specific outputs. Assuming you give the Google Maps API the right input (an address), it will _always_ give you back coordinates in the exact same format. There’s also very specific error handling: if the API can’t find coordinates for the address you put it, it will tell you exactly why. 

That’s all of the _technical, theoretical_ stuff. 

#### ⛓️ Related Concepts

It’s hard to separate anything that talks about APIs from _how_ you actually call those APIs: we’ll cover the **architecture of APIs** (REST, gRPC, HTTP requests) in some other posts.

## Your favorite apps are just collections of APIs

The most empowering thing to understand about modern software is that your favorite apps are _just a bunch of APIs_ with a pretty face on top of them called a **[frontend](https://technically.dev/universe/frontend)**. Most apps you use are built on [this frontend / backend paradigm](https://technically.dev/posts/the-details-frontends-and-backends).

### The backend

Companies start by building APIs for all of the important things that users are going to need to do in their app. For Gmail, Google started with APIs that receive, show, send, and forward emails; but those are all called through code. These APIs, and the logic for when they get used and how, is the application’s [backend](https://technically.dev/universe/backend). It’s like what’s going on under the car hood. If you’re heard of a _backend engineer_, it’s a developer who’s working mostly on these internals.

### The frontend

All of those backend APIs are only usable through code, which isn’t really something you want to deal with to check email on your iPhone. That’s why companies build _[frontends](https://technically.dev/universe/frontend)_ for their apps: graphical user interfaces that make apps pretty and usable without having to write code. Here’s how that works in Gmail:

-   Your inbox shows rows of emails and subject lines: the frontend is taking that backend email data and formatting it nicely
-   You can click on the star icon to flag an email: on the backend, that’s triggering a “mark email as flagged” API

Most interactions on the frontend get _translated_ into an API call on the backend, and that’s application software 101. Once I started to understand this model, it was easier to understand how developers actually _use_ “API” in conversation.

![app frontend backend](<media/4a22717dff2c5ad907e45ca9bc709087510f0bde-1668x1405.jpg>)

## What’s an API (practically)?

In practice, I’ve found that people use “API” in three different contexts, and they all mean different things. In theory, though, they’re all the same and fit the definition we worked through. _They’re all the same, but different._

### 1) Internal company APIs

When companies build their applications, they design them as a group of interacting APIs. The easiest example to understand is Lyft (or Uber, if you’re evil. kidding, relax). There are a few things you might want to do in the Lyft app, and they all trigger different APIs behind the scenes.

![lyft internal api endpoints](<media/87bfaaf1c29058638d26fef2dde4f38ee33f0038-1390x823.png>)

This pattern holds for almost any app you use: actions that you take in the app will trigger internal company APIs that actually do the work to get your request fulfilled. Internal company APIs are also _layered_: even though there’s probably a broad “book a ride” API, there are a bunch of smaller APIs under _that_ hood that get it done: find a driver, book the driver, verify credit card, communicate with users, etc.

### 2) Public APIs

None of those Lyft APIs are publicly available: they’re just the way that Lyft actually provides their service to you on the backend. But sometimes, companies will make a few of their APIs available, and give you instructions on how to use them. A great example is [the Twitter API](https://developer.twitter.com/en/docs/basics/getting-started).

Normally, you’d use the Twitter app, which makes a bunch of [API calls](https://technically.dev/universe/api-calls) to internal Twitter APIs like show feed, send reply, and search (this is what we just spoke about: frontend and backend). But you can also call those APIs yourself, with code, _outside_ of the Twitter app. For example, there’s a [get user timeline API](https://developer.twitter.com/en/docs/tweets/timelines/api-reference/get-statuses-user_timeline) that you can use to see a user’s timeline (their tweets) – that API returns those tweets in JSON, which is a special text format.

Now if you’re wondering _who the hell cares_, it’s because these kinds of [public APIs](https://technically.dev/universe/public-api) let people build apps on top of Twitter. There’s some really basic stuff, like [this school project I did](https://gage-justin.shinyapps.io/master_app/) that gets tweets about NYU and analyzes their sentiment, but there’s also some pretty advanced stuff like [Flock](https://medium.com/aaronn/flock-twitter-insights-e2d2e983b01), which lets you search your followers.  

### 3) Code interfaces

The first two types of APIs that we just looked at are _functional_ – they usually accomplish something that’s practical and easy to understand, like giving you coordinates or booking a ride. But developers also use “API” to refer to much _lower level_ inputs and outputs, like functions in code. _(this is the type of API that took me the longest to understand)_

A good example is [Javascript](https://technically.dev/universe/javascript)**’s array.sort() method**. It’s an API that takes a list of numbers or letters as an input, and then sorts them and gives them back to you as an output. There are other APIs related to arrays, like for adding (array.push) and removing (array.pop) things, filtering (array.filter), and getting an array’s size (array.length). You use these when you’re writing in Javascript.

![api types](<media/36da8e72e4f56833b29898de6e631c3c739cf6e6-1505x969.jpg>)

#### 🚨 Confusion Alert

It’s not always going to be clear what exactly people are talking about when APIs come up, especially because developers use the word for _a ton_ of different things. If you’re confused, just ask! Chances are the answer will fit into one of these three categories.

## Further reading

-   Over the past 5 years or so, the idea of building your application _purely_ as a series of interacting APIs has gotten much more popular, and [it’s called microservices](https://martinfowler.com/articles/microservices.html)
-   There are a bunch of different ways to work with public APIs in practice, and some even work [through your browser](https://stackoverflow.com/questions/29105007/how-to-make-basic-rest-api-calls-using-a-browser)
-   How engineers decide which APIs to build, how they should interact, and when they get called is exactly what [software architecture](https://en.wikipedia.org/wiki/Software_architect) is
