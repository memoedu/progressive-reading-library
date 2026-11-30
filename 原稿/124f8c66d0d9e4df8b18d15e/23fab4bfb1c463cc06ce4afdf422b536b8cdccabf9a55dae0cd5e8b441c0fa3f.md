# What does Vercel do?

Vercel builds a frontend-as-a-service product – they make it easy for engineers to deploy and run the user facing parts of their applications.

## The TL;DR

[Vercel](https://vercel.com/) builds a **frontend-as-a-service** product – they make it easy for engineers to deploy and run the user facing parts of their applications.

-   Applications have two parts: the frontend and the backend (have I [mentioned this before](https://technically.dev/posts/the-details-frontends-and-backends)???)
-   The frontend is usually **deployed with the backend** on a single server (or set of servers), which means infrastructure to set up and manage
-   Vercel lets teams **deploy their frontend stupidly easily**, separately from their backend
-   Deploying with Vercel gives you **nice features** like deploy previews, functions as a service, analytics, and more
-   Beyond just the frontend, Vercel has been adding cloud-like features like **storage and databases**

While how you deployed your frontend was nobody’s business a few years ago, tools like Vercel are now (maybe?) the standard for how teams get their frontends up on the web. The [Technically website](https://technically.dev/) is even built with Vercel!

You may notice unusual enthusiasm for this product from me in this post, but it is not sponsored  – I’ve just been using the product for years and really like it.

## What does deploying mean? Why do I need to do it with my frontend?

The [frontend of your application](https://technically.dev/posts/the-details-frontends-and-backends) is the part that your users see. But it’s actually a bit more than that. Your typical [frontend](https://technically.dev/universe/frontend) codebase does a bunch of things:

-   Builds the visual element of what you’re seeing on a web page, with [HTML](https://technically.dev/universe/html) and [CSS](https://technically.dev/universe/css)
-   Handles interactivity and animations via [JavaScript](https://technically.dev/universe/javascript)
-   Makes calls to internal and external [APIs](https://technically.dev/universe/api) to fill pages with data (like a user profile page)

Frontends are usually organized as a series of files representing which pages exist, what their structure is, and accompanying JavaScript for handling interactivity, logic, and [API calls](https://technically.dev/universe/api-calls). We’ve used the analogy of the front of the house (yes, chef) vs. the back of the house, and this sort of works. The FOH is the customer’s interface to the back, making sure orders get to the kitchen, the right food gets back to the customer, etc. 

#### 🔍 Deeper Look

Some engineering teams stick to what’s called a **monorepo**, where all of the application code – the entire frontend and backend – are all in one giant repository, i.e. one master folder. Others have separate repositories for the frontend and backend, and others yet several repositories for different parts of the backend. Which setup teams choose depend on their priorities and how complex their application is.

However you want to understand the frontend, the important takeaway here is that the frontend code needs to _sit_ somewhere. Developers build the frontend on their laptop and need to put it up on a [server](https://technically.dev/universe/server) somewhere so users on the web can access it. So how do they do that? There are a few options:

-   Put it up on a dedicated server, separate from your [backend](https://technically.dev/universe/backend)
-   Put it up on the same server as your backend
-   Put it up (with or without your backend) on [IaaS](https://technically.dev/universe/iaas) like AWS or a [PaaS](https://technically.dev/universe/paas) like Heroku, Railway, etc.

All of these options require a good deal of setup and configuration. The basic requirements include setting up [authentication](https://technically.dev/universe/authentication) / [networking](https://technically.dev/universe/networking) to your local setup and (possibly) the backend server(s), caching your frontend across the world so it’s close to your users, handling [DNS](https://technically.dev/universe/dns) so you can have a nice URL to access, and plenty of fun other stuff. I’m not trying to scare you here with terms or concepts you don’t know, there’s just a lot to do.

Vercel, and products like it (i.e. [Netlify](https://www.netlify.com/), which I have also used and like), are **specifically built for deploying frontends** and making all of the above work as easy as possible.

## The basic Vercel product

Vercel makes it as easy as possible to [deploy](https://technically.dev/universe/deploy) and use your frontend. Like any software project, I have my frontend code for technically.dev in a GitHub repository. All I need to do to get it up and running on the web is create a Vercel account, give it permissions to my technically.dev repository, and configure the domain name. Boom, your site is live:

![technically software engineering](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/original/124f8c66d0d9e4df8b18d15e/media/dea6699c5abd0d16d6c9197636825fe83bbf1d5e-1436x1001.png>)

Behind the scenes, Vercel has taken that code of mine, put it on servers around the world, put a URL in front of it, and optimized it to run and load fast. But this is just the start!

If I want to make changes to my website, all I need to do is push those changes to my Github repo, and Vercel _automatically_ redeploys the site and puts the new code on the server. You get this nice dashboard for each site you have deployed that gives you information on status, recent deploys, and what domains it’s sitting at.  

![deployment dashboard](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/original/124f8c66d0d9e4df8b18d15e/media/abe483d65ab1a2639cb8b7d290fc6beba28114cf-2048x1232.png>)

If anything went wrong during your build and the code isn’t working on the server, you can look at the server logs to debug (something you’d normally need to do in your [terminal](https://technically.dev/universe/terminal)):

![node js version](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/original/124f8c66d0d9e4df8b18d15e/media/e4857bf409dc24631967a85500547f7c08a5f621-1968x1297.png>)

Another really nice feature is deploy previews. When you open a new [pull request](https://technically.dev/posts/whats-version-control-and-github) with changes to your frontend codebase that you’re considering [merging](https://technically.dev/universe/merging) / applying, Vercel automatically tries to deploy that code on a _new_ server so you can see how it looks before agreeing to apply those changes. I’m considering a name change for Technically (not really) so I’ve opened up a PR to change the name on the site:

![github pull request](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/original/124f8c66d0d9e4df8b18d15e/media/02b4beda63414def1d95886a32d4626eff309677-2048x1091.png>)

Vercel automatically pre-deployed the new code and created a deploy preview that I can access on the web. Let’s take a look:

![rektnichally software engineering](<../../%E8%AF%BE%E7%A8%8B%E4%B8%8E%E7%BD%91%E7%AB%99/4dcb558bf88693e7d0e177f1/313b461a8cb283822b0f55a6/files/original/124f8c66d0d9e4df8b18d15e/media/e55f09c8f243224291b8528b6a431cf447c1865f-1294x489.png>)

Alright this looks dumb as shit, we should not do this. I knew that already since I developed this locally on my laptop, but this deploy preview made it simple to see on web and confirm. The same holds true for my teammates, who can easily see what this looks like live, and even leave me a comment on the [UI](https://technically.dev/universe/ui), instead of me sending them screenshots. If I _did_ merge this PR though, Vercel would then take the new code and put it on the [production](https://technically.dev/universe/production) server. This deploy preview feature makes testing new changes incredibly easy and requires basically no configuration whatsoever.

#### 🚨 Confusion Alert

If your code is hosted on the Github website, why isn’t it “deployed” there? Why can’t my users just access the code on Github directly? The answer is complicated, but the basic gist is just that this isn’t what Github is set up to do. You’re missing domain handling, exposing the server externally, preview functionality, and all the other nice things Vercel and others provide. There _is_ a seldom talked about feature called [Github Pages](https://pages.github.com/) where you can sort of do this, but it’s not feature-rich enough for a real application.

Finally, by default, Vercel assigns a random URL to your project so you can access it on the web right away. But you can easily buy/add your own custom domains, like I’ve done here with technically.dev. Fun fact though, you can access an old version of the site at [https](https://technically.dev/universe/http)://technically-app.vercel.app/.

## The Next.js situation

Perhaps the most interesting part of Vercel is that they’re the creators and maintainers of [Next.js](https://nextjs.org/), one of the most popular web [frameworks](https://technically.dev/universe/framework) on the planet right now for [React](https://technically.dev/posts/whats-react). Next.js is [open source](https://technically.dev/universe/open-source) and free, and probably a lot more popular than the strictly commercial Vercel product.

A web framework is a set of little facilities that make it easier to build a web server – especially frontends – without having to write a ton of custom code. The details are beyond the scope of this post, but suffice it to say that basically every modern web application is using some sort of web framework. A few popular ones you may have heard of: 

-   [Django](https://www.djangoproject.com/) or [Flask](https://flask.palletsprojects.com/en/2.3.x/) for Python
-   [Ruby on Rails](https://rubyonrails.org/) for Ruby
-   [Laravel](https://laravel.com/) for PHP
-   [Spring](https://spring.io/) for Java

As [React](https://technically.dev/universe/react) has gotten a lot more popular, Next.js popped up as a React-specific web framework (others are [Create React App](https://create-react-app.dev/), [Gatsby](https://www.gatsbyjs.com/), etc.).

Because Vercel is the owner / maintainer of Next.js, they’re able to natively integrate it into their commercial frontend-as-a-service product in a few interesting ways. Along with some nifty performance optimizations, every function in the “api” folder automatically gets deployed as a [serverless function](https://technically.dev/posts/whats-serverless) in Vercel, which is at least _one_ way to build an easy backend.

## Vercel as a frontend cloud

Beyond the frontend-as-a-service offering, Vercel has consistently released supporting features to make it a legitimate place to build your entire application:

-   [**Edge Functions**](https://vercel.com/features/edge-functions) – run server side / backend code serverlessly to handle things like authentication, [experimentation](https://read.technically.dev/p/what-is-ab-testing-and-what-did-linkedin-do-wrong), etc. 
-   [**Analytics**](https://vercel.com/analytics) – statistics and dashboards on your site’s performance and accessibility
-   [**CLI / API**](https://vercel.com/docs/rest-api) – interact programmatically with Vercel to do things like run deployments, run performance checks, etc.

The Edge Function stuff is probably the most important to keep an eye on. Though [Serverless](https://technically.dev/universe/serverless) and functions as a service aren’t a new concept, Vercel’s implementation is interesting. While your functions on a service like AWS Lambda are typically deployed in one place (a single geographical region), Vercel has those functions running across the globe in multiple locales. According to their team, it’s both faster and cheaper than other providers.

Today, significant applications are still usually deployed manually on servers somewhere (even if via PaaS) – serverless is picking up steam but still not for core backend stuff. Will that change? Maybe!

Taking all of these features into account, it’s probably more accurate today to call Vercel a <strong>frontend</strong> [cloud](https://technically.dev/universe/cloud), meaning a collection of services centered on the frontend that make building apps easier. At their [conference](https://vercel.com/ship) last week, they announced a bunch of new features that support this story:

-   **Storage**: simple object storage – think files, videos, etc. – but embedded at “the edge” i.e. on servers across the world close to your users (called “Vercel Blob” which is fun to pronounce)
-   **[Databases](https://technically.dev/universe/database)**: managed [databases](https://technically.dev/universe/database), starting with a [key-value store and Postgres](https://technically.dev/posts/the-beginners-guide-to-databases)
-   **Visual editing**: the ability to edit your frontend by just clicking and typing \[1\] Sort of. Behind the scenes it’s an integration with your content management system, so \*some\* work needs to happen. Nevertheless, it’s cool.

If you’re thinking “wow, this sounds like a [cloud](https://technically.dev/universe/cloud)” you’d be right. A cloud provides managed [infrastructure](https://technically.dev/universe/infrastructure) for developers so they can build faster; Vercel is definitely a cloud at this point, but a cloud focused on the [**frontend**](https://technically.dev/posts/the-details-frontends-and-backends) and abstracting the backend.

There are a few other small announcements around security and code management, but the ones above are the big ones. Over the time I’ve been using it (back when it was called Zeit), it’s been cool to see Vercel evolve from a simple frontend deployer to a proper way to build and run a whole app.
