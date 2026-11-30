# What's React

The most popular way to build interactive web apps.

## The TL;DR

React is a philosophy and framework for building web applications that use client side rendering.

-   Web apps are increasingly using **client side rendering instead of server side** (scary words!)
-   Web developers use React to build **dynamic web applications** like Twitter
-   React’s philosophy emphasizes **components** so you don’t rewrite code
-   The **must-know basics** of the React ecosystem: props, JSX, state, and React Native

Unless you live under a rock (which, given San Francisco rents, is becoming a legitimate housing option), you’ve probably heard about React. It’s at the center of _a lot_ of hot topics right now, like “are frontend engineers really engineers” (hint: yes, yes they are) and my personal favorite, “what’s the most complicated way I could possibly build this one page website.” So what is React, and why should you care?

## Client side rendering vs. server side rendering

#### 🔮 Dependencies

To get the most out of this post, you’ll want to understand [how a web app works and what dynamic content looks like](https://technically.substack.com/p/whats-a-web-app).

Hopefully you’ve been reading some Technically in your free time, and you’re familiar with the client-server model. It’s how the whole web works: companies host their websites and apps on fancy, powerful servers, and you download files from those servers to look at in your browser. When these files are _dynamic_, their content changes based on who’s logged in, what’s going on, what screen you’re on, and stuff like that. This section is about _how_ that actually happens.

When an app or website needs to send you dynamic content, there are (surprise!) two places they can _create_ that content: on the server side, or on the client side. The server side means they populate and configure the page _before_ they send it to you; the client side means they send you the basic HTML, and the dynamic logic happens _in your browser_.

![client server rendering](<media/0e00a46abbdee19693cc5b4091551f78a9330a4c-1668x1548.jpg>)

In practice, the difference is in where the backend logic happens: all on the server, or mostly in the browser calling APIs on the server.

**The benefit of doing things server side** – in a lot of cases, it’s faster. That’s because files only need to make one trip – from the server to you – as opposed to Javascript in your browser hitting multiple APIs on the server over time to load one page.

**The benefit of doing things client side** – you don’t need to reload the same HTML and other boilerplate stuff every time you load a page; all that needs to change is the dynamic parts of whatever you’re loading.

Traditionally, server side rendering was the dominant form of building web applications. But as Javascript has gotten better and web apps have gotten more complicated, client side rendering is getting more popular, to the point where it’s now pretty much the default for most tech startups building their stuff from scratch. React is the poster child of that movement.

_(Nowadays, things aren’t completely black and white: a new class of applications is [**combining server side and client side rendering into hybrid models**](https://www.toptal.com/front-end/client-side-vs-server-side-pre-rendering) that take advantage of the benefits of both.)_

## React’s philosophy: components

React is a _framework_ for building these kinds of client side rendering apps. A few engineers at Facebook built it almost 10 years ago – [it was present in the 2011 News Feed](https://en.wikipedia.org/wiki/React_\(web_framework\)#History) – and it slowly got more popular over time. A framework is just a bunch of code that helps you write other code, so let’s explore exactly what React is about and what it helps you do.

The core philosophy of React is **all about components**. If you take a look at popular web apps that you use – Twitter, Google Drive, or even Wikipedia – there’s a lot of _repetition_ going on. Each tweet that you see in the web app looks pretty much the same; it’s a box of a certain width and color with some text in it and a border. All Google Drive files look pretty similar when you load your homepage, too. In React, these are components, and they’re built to repeat, a lot.

Instead of writing the same HTML for every single file icon in your Google Drive, the Google engineering team might build a \_React Component \_called a file. That file has a basic HTML structure (box, border, shadow, etc.), but the rest is dynamic: it will show the green icon if it’s a spreadsheet, and the blue icon if it’s a doc. The name of the file, as well as the time it was last updated, is also dynamic (it changes from component to component).

![react components tweet](<media/8c0e7db24df819637d341b47275378f1da67cce3-1408x1118.jpg>)

In your typical web app, you might have anywhere from a few to several hundred components. The important thing to understand here is that this is a _fundamental pattern shift_ – people used to build their sites very differently than this. Part of React’s popularity is tied to the paradigm shift, not just how useful it is as a framework.

## React 101 for non-coders

Let’s run through a few key parts of the React ecosystem so you can get a better sense of what developers are doing. If some of these don’t click the first time, that’s totally OK; it’s more important to get the broader ideas at play.

_Props_

Each component is a combination of things that don’t change (sometimes color, size, etc.) and things that do change (text, images, etc.). When you write React components, you pass the things that do change – the dynamic elements – to the component through _props_. The word might be short for properties. I don’t know.

_JSX_

HTML and Javascript are separate languages with separate goals. But one of React’s innovations was to sort of combine them: [JSX](https://reactjs.org/docs/introducing-jsx.html) is a React syntax extension that lets you write HTML _within_ Javascript so you define what your components should look like all in one place.

_State_

Sometimes your React components need to remember things. If you’re building a little timer, you add and display a second every second; so you need to remember what second we’re at. React has special [built in functionality](https://reactjs.org/docs/state-and-lifecycle.html) for storing data like that, and there’s even an [entire framework for managing React state](https://react-redux.js.org/).

#### ☕️ Dev Culture

React might be popular, but it’s not perfect. It has a bit of a reputation in the developer world of being difficult to get started with, and kind of “overkill” for simpler projects.

_React Native_

The main “part” of React is a Javascript framework used for building _web_ applications. But there is a version of React that you can use to write _native apps_ – applications that run on your laptop or mobile phone, not on the web. [React Native](https://facebook.github.io/react-native/) is also built and maintained by the Facebook team.

## “React” in conversation

_“Just take it from our component library.”_

We have a bunch of components that we’ve built and use across the app: instead of creating something from scratch, use one of those components.

_“You could turn it into a component if you want, but I’m not sure how reusable it’s going to be.”_

It’s only worth making a bunch of HTML into a component if you’re going to reuse it across the site; if it’s a one off thing, don’t bother.

_“We moved our mobile app over to React Native because our developers were more familiar with it.”_

We were building our iOS app in Swift, but ended up moving it over to React native because our developers already knew React.js.

## Terms and concepts covered

```
Client side rendering
```

```
Server side rendering
```

```
React
```

```
Components
```

```
Props
```

```
JSX
```

```
State
```

## Further reading

-   React is the most popular client side rendering framework, but it’s not the only one; Google pioneered the idea with [Angular in 2010](https://en.wikipedia.org/wiki/AngularJS), and [Vue.js](https://vuejs.org/) is getting some traction too
-   [Redux](https://redux.js.org/) is a popular library for managing application state, and there’s a special React version called [React Redux](https://react-redux.js.org/)
