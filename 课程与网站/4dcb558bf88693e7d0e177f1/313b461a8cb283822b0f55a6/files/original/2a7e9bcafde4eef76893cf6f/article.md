# What Does Sentry do?

Sentry is an error-tracking and performance-monitoring platform to help developers diagnose and fix issues in their code.

## The TL;DR

Sentry is an **error-tracking and performance-monitoring platform** to help developers **diagnose and fix** issues in their code.

-   Errors (think, any event causing an application to misbehave) are **inevitable facets** of commercial software development (it’s [true](https://37signals.com/podcast/software-has-bugs/) 😣)
-   Sentry provides a [**SDK**](https://technically.substack.com/p/ask-technically-4) that developers can plug into their codebase to **capture errors**, and a graphical interface to **contextualize and take action** on them
-   Sentry is best known for error tracking, but also provides **application performance monitoring** to better understand how well a team’s app is performing

Sentry is a well-regarded staple for many development teams, and [they know it](https://sentry.io/about/).

## Software Errors: 101

Bugs, errors, crashes, exceptions, defects, etc. WTF?

The world of software bugs is vast, and while there’s no established delineation between these pesky terms, we can assume the following for future reference:

**Software Error: Any event or condition during the execution of a program that disrupts the normal flow of the code.**

There are many classes of issues that may arise during development and execution (i.e. the actual running) of a software application, each with their own quirks and methods for handling. Some examples include:

-   Syntax Errors: Writing code is similar to prose - there are [rules](https://www.wikiwand.com/en/Syntax_\(programming_languages\)) of properly structured language. Syntax errors occur when the application contains mistakes or typos, like missing semicolons or misspellings of variable names. And unlike prose, these kinds of small errors can actually break the entire thing.
-   Language-specific errors: Programming languages and frameworks are built off distinct [APIs](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs/Introduction) and [objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects), meaning there are errors that are specific to the nuances of a specific [language](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors).
-   /[HTTP](https://technically.dev/universe/http) Errors: [HTTP](https://technically.dev/posts/whats-http) is the protocol for how internet resources talk to each other (and how you’re accessing this article right now). There are [error codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) associated with all HTTP request issues, and mistakes are common.
-   Performance Issues: Long-standing resource requests, slow times to page load, network bottlenecks, and other scary villains can make your app load slow, or worse, not load at all.

What happens when these errors pop up? Well it depends.

Syntax errors, for example, are likely to be caught before code gets “seen” (read: run) by the user; that is, during the initial [compilation](https://www.computerhope.com/jargon/c/compilat.htm) (translating the code to a computer-readable format). When the code doesn’t compile, the server will throw an error before the application makes it to an end user. In other words, there are lots of safeguards in place to make sure these kinds of errors don’t bring down the whole application.

Certain language-specific errors may occur at run-time (while being run by a user). These errors may contain code that compiles correctly but behaves unexpectedly. An example? Imagine a [web-app](https://technically.dev/posts/whats-a-web-app) built in Javascript that asks for a user’s name, though doesn’t account for a user erroneously entering a number instead of letters. If the developer wrote some code to capitalize the first letter using Javascript [String](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String) methods, the application would crash under other input types (like a number).

An HTTP error may result in a few outcomes - if the application tries to connect to an [API](https://technically.dev/universe/api) and can’t find the source (and receives a [404](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/404) error - resource not found), the app _may_ crash if there is no explicit handling of this scenario.

So, how does one minimize app crashes and bugs altogether?

### Error Handling

Developers are aware that errors can occur, and most languages provide some simple constructs to address potential issues. The most common is the [try-catch](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) block, which allows the application to **try** to execute some code, and if it doesn’t work, **catch** it in another code block to handle it gracefully in some specific way.

![javascript try catch](<media/82005613620e3dc7f9172952d52244a9495deb9f-1840x894.png>)

In this example, the code prompts the user for their full name. It then _tries_ to run some logic, first checking its data type (to ensure it’s not a number, or something else). If there are no errors identified, it displays the full name, capitalizing it using the String [`toUpperCase`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toUpperCase) method. If there are _errors_, it throws an error to be cau\_ght in\_ the catch block, allowing the developer to handle the issue as they’d like.

Companies are dependent on providing reliable services to their users. As these applications grow, code sprawl becomes natural and quality begins to falter - it becomes more and more difficult to enforce error handling and robust tests across all potential edge cases. With the [cost](https://www.atlassian.com/incident-management/kpis/cost-of-downtime#:~:text=For%20Fortune%201%2C000%20companies%2C%20downtime,a%20research%20report%20from%20IHS.) of downtime growing, and the time spent identifying root causes of issues consistently [high](https://sentry.io/resources/state-of-dev-happiness/), it created a space for a more encompassing solution.

Enter Sentry.

## Sentry Product Overview

Sentry is a platform for monitoring and tracking errors in software applications. By default, it handles and reports any **uncaught errors** (those not encapsulated in a try/catch block), while also allowing collecting the handled errors. Capturing the errors is just the first step: Sentry also does most of the dirty work in classifying, grouping, and visualizing errors to make them **legible and easy to take action on**.

Let’s break down some of the core Sentry concepts before getting into the nitty gritty.

### Sentry SDK

In order for Sentry to report errors, it needs access to the application runtime (that is, the environment where the code is actually running) . They provide a suite of [SDK](https://technically.substack.com/p/ask-technically-4)s for more popular web languages, which developers can simply wrap around their code. Each Sentry project also comes with a [Data Source Name](https://docs.sentry.io/product/sentry-basics/dsn-explainer/#:~:text=Sentry%20automatically%20assigns%20you%20a,monitoring%20events%20in%20your%20app.) (DSN, basically an ID to associate a codebase with a project).

Here’s a sample [React](https://technically.dev/universe/react) configuration:

![sentry init code](<media/32debd77d4753cb7c3b4c91043e3f806f51a6264-1840x1242.png>)

Essentially, this is just some boilerplate code to get the project up and running, and allow the ability to point Sentry at any web pages you want to start tracking.

### Issues

The **issues** page displays information about the errors and performance problems in your application. Most of the developers’ time will likely be spent here, triaging events and inspecting error details for diagnosis.

  
_Sample Issues Page_

![error tracking dashboard](<media/991ed22d296b59be07146ac77ca7d41dbc6a537e-1280x677.png>)

While applications can emit a large volume of events, Sentry groups them based on \_\_fingerprints, \_\_or \_\_set of characteristics that define an event. \_\_This allows for easy filtering of events based on properties like browser, device, and the impacted users.

Before we inspect a sample issue, a quick primer on the top-level classifications of Sentry issues:

[**Error Issues**](https://docs.sentry.io/product/issues/issue-details/error-issues/):

Error issues refer to events where your application code encounters uncaught exceptions or unhandled rejections. This would include issues like Javascript exceptions, network errors, and application crashes.

[**Performance Issues**](https://docs.sentry.io/product/issues/issue-details/performance-issues/)

Performance issues relate to problems with performance and responsiveness of an application. Sentry allows teams to set up performance monitoring to track metrics like [latency](https://www.ibm.com/blog/network-latency/) and [throughput](https://www.google.com/search?q=+what+is+throughput+software&sca_esv=556582188&rlz=1C5CHFA_enUS1038US1038&sxsrf=AB5stBix5gYmxVg6bNn_4Ezo3_8UCjVTBw%3A1691958530501&ei=Aj3ZZNCdHsqU0PEP3_SjyAQ&ved=0ahUKEwjQpr3ZvNqAAxVKCjQIHV_6CEkQ4dUDCBA&uact=5&oq=+what+is+throughput+software&gs_lp=Egxnd3Mtd2l6LXNlcnAiHCB3aGF0IGlzIHRocm91Z2hwdXQgc29mdHdhcmUyBhAAGBYYHjIGEAAYFhgeMgYQABgWGB4yCBAAGBYYHhgPMggQABgWGB4YDzIGEAAYFhgeMggQABiKBRiGAzIIEAAYigUYhgMyCBAAGIoFGIYDMggQABiKBRiGA0i5E1BiWKcScAN4AZABAJgB4QGgAdgLqgEGMTEuMS4yuAEDyAEA-AEBwgIKEAAYRxjWBBiwA8ICChAAGIoFGLADGEPCAgoQABgNGIAEGLEDwgIHEAAYDRiABMICBxAAGIoFGEPCAggQABiABBixA8ICBRAAGIAE4gMEGAAgQYgGAZAGCg&sclient=gws-wiz-serp) for common transactions (say, a common call to an API). When performance slows for a specific transaction, Sentry can help gain insight into the source and impact.

From the docs:

_Sentry detects performance issues by scanning incoming transaction events. First we check various properties of the transaction (span durations, span arrangement, span types, and so on) to detect likely problems._

![performance issue types](<media/4633898713fe0950a1ddf304efcc85cc45ddec3d-1280x1456.png>)

## Issue Details: the Main Entree

Making issues more accessible is Sentry’s bread and butter. Developers will likely spend most of their time in this area, triaging events to understand areas of concern.

  
_Sample Issue Details Page_

![integrity error screenshot](<media/a763711961d55ec40ef3854944e1f73a5cd9cfa5-1540x990.png>)

Sentry collects detailed information on errors and exceptions, making the issue details page a bit overwhelming! Let’s break down the individual sections:

#### 🔍 Deeper Look

In the world of software errors, the term **stack trace** will come up frequently. A stack trace is like when you lose something, and someone says "well where's the last place you saw it?" – you're essentially working your way back through all of the different things your code did, trying to find what went wrong. The trail includes names of functions that were executed, what order they were in, and the file names and line numbers where the functions are defined. Stack traces are indispensable tools for developers, as they help pinpoint the exact location and sequence of operations that led to an error, making debugging and diagnosing issues much more efficient. There’s a great example of the layers of a stack trace [here](https://stackoverflow.com/questions/3988788/what-is-a-stack-trace-and-how-can-i-use-it-to-debug-my-application-errors).

-   [**Suspect Commits**](https://docs.sentry.io/product/issues/suspect-commits/): \_\_Stack traces include references to functions defined in the code, and Sentry will show the most recent commit (or change submission to the codebase). This will include files observed in the stack trace, files included in the stack trace, and authors of those commits.

![suspect commit](<media/37cbb31673dbe1d4aa2718da09788dbe3735a1e0-2048x391.png>)

-   **Tags**: Key/Value pairs with metadata on the event, like browser and device type, environment, and user id. Developers can also customize their own tags.

![organization tags](<media/b6807ab41caa00740b5bb1f198736657aa21d7fc-1192x236.png>)

-   **Screenshot (only certain SDKs):** For certain applications with a [frontend](https://technically.dev/universe/frontend), screenshots at the time of exception can be attached
-   **Exception (Stack Trace):** Line of code that event errored on.

![code snippet](<media/53d0b3af4aba3c69a22f3413cb4d69b2f98d8e35-2048x449.png>)

-   **Breadcrumbs**: Trail of events that occured leading to an exception.

![error log](<media/8e6df8862e01488498963cc9bf996ecb70ec6422-868x515.png>)

-   **Trace Details:** Additional details on the issue, like user information + app/device context

![android device details](<media/dbe583430f26aea0b868ee6e3d25cb21e29787d9-2048x759.png>)

## Additional Features

Issues and Projects only make up two of the many sidebar tabs on the Sentry dashboard. Sentry does a lot more than aggregate and expose issues. They’ve continued to expand the platform to fully diagnose an application, including performance monitoring,

### /[performance](https://sentry.io/for/performance/)

The performance tab runs the performance monitoring described above: In this case, it creates a waterfall to break down each of the steps in

![transaction summary](<media/c9cf83fe9e6c9fc6590bcb0737628e64fc25f96e-2048x1065.png>)

### /[profiling](https://sentry.io/for/profiling/)

Profiling takes performance one step further by providing specific details on the execution (running) of a program. It allows developers to ‘zoom in’ on specific actions within an app and get a better understanding of individual transactions - this may include a specific page load, API call, or navigation to a specified page. It can drill down into the exact code that was executed during those transactions, allowing for closer inspection of the potential problem.

### /[replays](https://sentry.io/for/session-replay/)

Session replays show a video-like reproduction of the user sessions to inspect what happened before, during, and after an error occurred. While not an exact video recording, it mimics the behavior based on events taken on the [DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction) (basically, a structured map of the web page)

### /[crons](https://sentry.io/for/cron-monitoring/)

Monitoring of the uptime and performance of any scheduled, recurring job in Sentry.

### /[alerts](https://docs.sentry.io/product/alerts/)

Alerts provide visibility into problems with code and impact on users. Sentry allows for custom alerting rules, which will be triggered when conditions are met.

![send notification new](<media/420e8a29438c1ee8c17d2a0dca151ea6fbd542ed-1860x1176.png>)

The best way to get familiar with a product is to plat with it yourself. Fortunately, Sentry provides a complete [Sandbox](https://try.sentry-demo.com/organizations/sincere-python/issues/48029/?project=35295&query=is%3Aunresolved&referrer=issue-stream&stream_index=0) project, full of sample issues, projects and a showcase of other features in action.

## How Important is this, Really?

Well, by value, just north of $[3 Billion](https://news.crunchbase.com/enterprise/sentry-unicorn-funding-bond-accel/).

Why? Software errors are costly. Users have come to expect speed and reliability, so even the slightest of delays or menial of errors can induct lasting downstream effects on the businesses (at the scale of $[90](https://www.ccn.com/facebooks-blackout-90-million-lost-revenue/) million in lost revenues for a corporation like Facebook). In a world where ‘[everything is software driven](https://www.bnnbloomberg.ca/developer-software-maker-sentry-triples-valuation-to-3-billion-1.1760959)’, the needs for application related developer tooling are not going anywhere.
