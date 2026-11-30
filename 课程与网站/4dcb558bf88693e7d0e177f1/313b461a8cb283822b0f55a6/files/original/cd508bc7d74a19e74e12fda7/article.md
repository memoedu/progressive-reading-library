# What's a web app?

How the apps you access in your browser actually work.

## The TL;DR

A web application is a series of interactive web pages put together and accessed through your browser.

-   A **web page is a group of files** that you download from a server
-   Some websites are static, but **dynamic sites change their content** under different circumstances
-   Web apps like Google Drive are a series of dynamic web pages, usually behind a login

Any software you use on the internet is probably a web app, and almost every application you use follows the same general pattern. So read this!

_(I didn’t understand what a web app really was until years after I learned how to code.)_

## First: what’s a website?

The key to understanding web applications is understanding websites, because apps are just big, self contained sites. And contrary to popular belief, a website is not actual magic.

#### 🔮 Dependencies

To get the most out of this post, you’ll want to understand [the basics of cloud](https://technically.substack.com/p/whats-cloud) (what web servers are), as well as [the frontend / backend distinction and what’s powering our apps](https://technically.substack.com/p/whats-an-api).

When you’re loading a site, you’re actually \_downloading files \_from a web [server](https://technically.dev/universe/server) in the [cloud](https://technically.dev/universe/cloud). That’s it! The URL in your browser tells the web server which files to send you, and then your browser displays them to you. There are 3 basic types of these files that create what you see on your screen:

1.  [HTML](https://technically.dev/universe/html): the **text and structure** of the elements on the page (a header, a paragraph, a table)
2.  [CSS](https://technically.dev/universe/css): the **styling** of the HTML-defined elements
3.  JS ([Javascript](https://technically.dev/universe/javascript)): the \_\_interactivity \_\_of the HTML-defined elements

If you’re reading this in the Gmail application, you’re interacting with these 3 types of files right now. There’s an HTML file defining the structure of what you see: the text of the email, the tabs on the left, and the search bar on the top. The CSS adds fonts, borders, coloring, and sizes. And the Javascript changes tab color when you hover, adds little tooltips, and animates transitions. In practice websites can have hundreds of these HTML and Javascript files, and a few CSS files too.

Contrary to the authoritative tone of this piece of writing, you don’t need to just take my word for any of this. Load a website on your computer (this won’t work on your phone) and save it (File → Save Page As). Head over to your downloads folder (or wherever you saved it) and open the file, and you should see something pretty close to what you’d get if you’d put in the URL. Even if you disconnect from the internet!

When you navigate around a site and click on to a different page, you’re loading a _different_ file (that’s why the URL changes!). A modern website is just a collection of these different files, connected to each other through links (embedded in buttons, arrows, you name it), being sent to your computer whenever you request them. Where things get complicated is _how_ these files get built.

## Dynamic web content

A lot of websites are pretty much the same for everyone who loads them: the front page of the New York Times looks pretty standard, for example. But when you load Twitter, your feed is completely different from what someone else might see on their account. Plus, new tweets seem to show up all the time, without you reloading the page. How is all of that happening?

Websites can load and display content _dynamically_. Twitter doesn’t send the same files to everyone: they customize what they send you based on who you’re logged in as, who you follow, what words you’ve muted, and other stuff like that. Here’s what’s happening behind the scenes:

-   You tell the Twitter web server to send you the files for your homepage by putting twitter.com in your browser
-   Twitter checks who you are – you’re logged in as yourself, with a username
-   Twitter goes to their [database](https://technically.dev/universe/database) and generates a feed of tweets based on your information
-   Twitter puts that content in the HTML file, and sends it over to your computer

_(To get into the nitty gritty, a bunch of times they’ll send you the files and then add the dynamic content, but that’s for another time)_

On most web pages, some content is _static_ and some is _dynamic_. Think about your Twitter homepage:

![twitter interface dark](<media/299a683cd2a2ed1e58e796b0db9964173d4a3137-2500x1280.png>)

A lot of things here don’t change much. The order and the text of the tabs on the left, the logo, the search bar – all of this is the same for everyone. But what shows up in the feed, the little picture of me next to “profile” on the left, and the trending tweets on the right – those are all dynamic. If I had to guess, this is what the Twitter page looks like _before_ the dynamic content gets put in:

![twitter user interface](<media/19b46815227625632ca000c91e1ef32673dddf3a-2500x1280.png>)

Once you log in, Twitter adds your profile photo (they stored it in their database) to the two little gray circles, and populates your feed with the right tweets and trending topics based on what they think you’ll want.

## The Google Drive web app

That’s all a [web app](https://technically.dev/universe/web-app) really is: it’s a series of dynamic web pages. Every piece of software you use follows this paradigm. Let’s take a look at a great example (if I might say so myself) – Google Drive – and walk through what happens when you’re forced to use it under the guise of productivity.

1.  _Login_

If you haven’t logged in in a while or your preference is to require credentials on every page load, Google Drive will prompt you for your login information. When you set up your account, you chose a username and password; Google stored that information in a database. As you click “login” Google takes the username and password you supplied, and checks it against what they have in their database: if it matches, they let you in.

2.  _Home page_

Everyone’s Google Drive homepage looks different, because like Twitter, almost the entire page is dynamic. Now that you’ve logged in and Google knows who you are, they head into their database and find all of the content (Google Docs, Sheets, and Slides) that you’ve created in the past. They then format that content and slide it into the HTML that shows up in your browser.

![google drive screenshot](<media/70adacb05ee51800f34ec2af057822d586f174ba-2500x1278.png>)

Without the dynamic content served from the [backend](https://technically.dev/universe/backend), the page would probably look something like this:

![google drive empty](<media/b3e1b0194ac383aba1f10a676272337fd78f0566-2500x1278.png>)

3.  _Creating and editing a spreadsheet_

A spreadsheet in Google Sheets is just a bunch of data, and Google is _storing and retrieving_ all of that data constantly. When you create a new Sheet, Google records that in their database. When you edit a cell, create a formula, or create a new sheet, Google records that too. All of the information sits in Google’s servers, and is sent and displayed to your computer; which is why you can access this from any other computer too (cloud!).

#### ⛓ Related Concepts

There’s a lot to explore around the details of how web apps get built and served, like client side rendering (React, Angular, Vue), HTTP, caching, CDNs, and lots of other stuff. We’ll cover those in their own posts. One day.

## “Web app” in conversation

_“I like the Desktop version of Excel better. The cloud web app is kind of janky.”_

Excel has a web app that works in the cloud, but the version that runs on my laptop is easier to use and more reliable.

_“The outage brought down our web app, so we got paged.”_

Our cloud provider had a service outage, so our servers weren’t working: they weren’t able to send users the files they needed, so our app went down.

_“We started using React a few months ago for our web app”_

We’ve been using the React [framework](https://technically.dev/universe/framework) (ooh! aah!) to build our web apps and [render](https://technically.dev/universe/render) dynamic content to our users.

## Further reading

-   People write web app backends in all different languages, but [Javascript is really having a moment](https://insights.stackoverflow.com/survey/2019#most-popular-technologies)
-   Rendering dynamic content to your users can happen on the server side or on the [client](https://technically.dev/universe/client) side, and [the latter has been getting a lot of love](https://www.freecodecamp.org/news/yes-react-is-taking-over-front-end-development-the-question-is-why-40837af8ab76/) through React and Vue
-   It’s much easier to get a website up and running than it used to be, and static site builders like [Jekyll](https://jekyllrb.com/) and [Hugo](https://gohugo.io/) are hitting the mainstream
