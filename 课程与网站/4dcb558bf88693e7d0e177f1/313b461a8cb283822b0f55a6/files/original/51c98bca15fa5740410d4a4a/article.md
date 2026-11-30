# How does session replay work?

The magic behind the qualitative side of product analytics.

For software PMs, designers, and engineers in the audience, you’ll most likely be familiar with **session replay**. It does kind of what it sounds like it does: allows you to replay a user session in your product.

![checkout form](<media/d374199f2a08703f9221daadfe64c6182f4d933d-2048x1152.png>)

Session replay is incredibly valuable when you’re trying to improve your software product. It shows you (almost) exactly what a user did: what path or journey they took, what UI elements they interacted with, and what bugs or issues they may have run into. It gives you a granular, qualitative look in a quantitative world. Pretty much every company I’ve worked at has used it in one form or another.

[Watch on YouTube](https://www.youtube.com/watch?v=92P8Yvn4jOg)

Where session replay gets really powerful is when you _combine it_ with the quantitative data that you’d get in a [product analytics](https://technically.dev/posts/how-do-product-analytics-work) tool. Then you’re able to see the aggregate journeys your users are taking, _plus_ drill in for a qualitative look at any particular session.

![purchase funnel chart](<media/1d284d3a4059875a955e4d42c84fbc79b2067c70-2048x2048.png>)

But how does this work, exactly? To the naked eye, it might look like the user’s session was quite literally _recorded_ with a screen grabber – a method that would set off alarm bells for privacy and ethical concerns. Thankfully that’s not what’s going on; it’s actually much, much cooler.

## How session replay works conceptually

Instead of literally recording your screen during a session, session replay works by reconstructing the changes made to **the code** that represents the app you’re using. Allow me to explain.

### The DOM

When you use an app in your browser – let’s say Google Drive – what you’re really looking at [is a bunch of code](https://technically.dev/posts/whats-a-web-app). This is a Drive home page:

![google drive folders](<media/798c9bebbc860c3d609306852be89075eec0b0b8-1456x744.png>)

It’s made up of 3 types of code behind the scenes:

-   **HTML**: the text and structure of the elements on the page (a header, a paragraph, a table)
-   **CSS**: the styling of the words and structures in your [HTML](https://technically.dev/universe/html)
-   **JS** ([JavaScript](https://technically.dev/universe/javascript)): the interactivity of your HTML

The sum of all of these things is usually referred to by developers as the **DOM**, or [Document Object Model](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model). The DOM is all of the data that makes up a web page.

Any time you interact with a web page – by clicking on an element, dragging in a file upload, or scrolling around – what you are doing is _making changes to the DOM_. If you…

-   **Click on a Drive file** → takes you a to a new page, with new HTML/[CSS](https://technically.dev/universe/css)/JS
-   **Scroll down** → updates the DOM’s record of where you are vertically
-   **Upload a file** → brings up a new “file upload” modal with new HTML elements

Really, our view of things is backwards. What we see on a web page is a nicely [rendered](https://technically.dev/universe/render), styled version of the code that a developer wrote to create this. But it’s _that code_ that’s changing and interacting with you – the screen is just a painting of what’s going on inside.

### The car engine analogy

The best analogy I’ve found to help understand this is to think of it like a car. When you put your foot down on the gas, the car goes faster. But the pedal isn’t making the car go faster. It’s giving more gas (or electricity) to the engine, which is producing more power, and _that_ is making your car go faster.

![user input mechanical](<media/1ca9f4b2bd778b85bb5555d86a3ae14329c75945-2048x982.jpg>)

Now if you looked back on a road trip and wanted to understand when you were stuck in traffic and when you weren’t, you could of course just look at your car’s speed and when it was low or high. But you could _also_ look at how much gas your engine was given, which is the mechanical process _underlying_ your car’s speed. And that’s how session replay works.

![digital process](<media/7a59b701ef17bdd6c8ad7127ffa5aabeaeabeb4d-2048x973.jpg>)

### Reconstructing the view

Knowing what changes have been made to the DOM is only part of the equation. To build session replay, you need to know what those changes – and the DOM itself – actually _looked like_ to the user that was making them in the first place. Otherwise, you’ve just got a timeline of inscrutable code changes that aren’t useful to anyone, let alone a non-engineer.

The way this is done is by re-applying the CSS – that’s the code that styles a web page – to the HTML to rebuild a time capsule of what the app looked like at that particular time to the user. The end result is a video of what _looks like_ a screen recording of a user, but in reality is actually a code-generated rebuilding of what their HTML, CSS, and JS looked like at the time of the session. It’s pretty neat.

## Anatomy of a real session replay product

If the above sounds complicated to build, that’s because it is! Many modern session replay products – like Mixpanel's – owe their existence to a relatively unknown piece of [open source software](https://technically.dev/posts/whats-open-source) called [rrweb](https://www.rrweb.io/).

### rrweb: open source session replay

Teams building session replay products use rrweb to record changes to the DOM, store them in efficient formats for sending to a [server](https://technically.dev/posts/whats-cloud), rebuild them into something that looks like your app, and even in some cases provide play, pause, etc. functionality for the final product. rrweb has a [neat demo](https://www.rrweb.io/demo/checkout-form/) where you can see how their session replay works: you interact with a page, click Replay, and it will, well, replay.

### Everything else: surrounding UI

There’s a lot to build _outside_ of rrweb, though. Back to Mixpanel’s session replay [UI](https://technically.dev/universe/ui):

![avilon welcome page](<media/fcd468e45f8691e5095136107d147dc0e3ac5f31-2048x1285.png>)

Everything outside of the core replay functionality, like tracking which user events things correspond to, sorting and filtering replays, and sharing with teammates, are not a part of rrweb: each company needs to build those themselves.

### Privacy controls

Session replay _needs_ to be sensitive to user privacy. Besides the obvious stuff like scrubbing personally identifiable information (PII), modern session replay products like Mixpanel allow you to [configure pretty granularly](https://docs.mixpanel.com/docs/session-replay/session-replay-web#configuring-privacy-controls) what you do and don’t want to record. By default, Mixpanel disables recording inputs (what a user types in a form), all text on a page, and any images or videos. You can also block recording any individual element on a page by specifying it with code.
