# What does GitLab do?

A complete platform for building and deploying software.

## The TL;DR

GitLab is a somewhat contrarian take on [DevOps](https://technically.dev/posts/whats-devops): it’s basically one giant tool for literally anything you’d want to do relating to building and deploying software.

-   DevOps **spans the gamut** in software, from source control to performance monitoring
-   Traditionally, teams have used **different tools** for each part of the DevOps pipeline
-   GitLab brings the entire process together with a **single platform** for DevOps
-   **Product lines** include source control, issue tracking, CI/CD, and monitoring

GitLab is a _very_ non-traditional company – beyond their unusual approach to the market, they operate completely remotely with team members across 60 countries, publicly [publish their internal guidelines](https://about.gitlab.com/company/culture/), and are open source. They also [IPOd in 2021](https://www.cnbc.com/2021/10/14/gitlab-jumps-in-nasdaq-debut-after-pricing-ipo-above-expected-range.html), and have grown to over 50 million registered users with more than half of Fortune 100 companies as customers \[1\] From Gitlab's most recent 10-K filing: We have more than 50 million registered users. – so it's an organization worth understanding.

## Refresher: what’s DevOps?

Understanding GitLab means understanding [DevOps](https://technically.dev/universe/devops), which is thankfully the subject of [this recent Technically post](https://technically.dev/posts/whats-devops). Here’s a quick refresher if you can’t be bothered to click.

Much of the tedious process of building software is actually what happens _after_ you write working code: testing that code to make sure it’s going to work for your users, and then actually getting it out there into the wild, and monitoring it to make sure it’s performing well. These three pieces are often categorized as:

-   [**CI**](https://technically.dev/posts/whats-cicd), or Continuous [Integration](https://technically.dev/universe/integration) – testing your code frequently 
-   [**CD**](https://technically.dev/posts/whats-cicd), or Continuous Deployment – deploying your code frequently
-   [**APM**](https://technically.dev/posts/what-does-datadog-do), or Application Performance Monitoring – keeping an eye on your app’s performance

Imagine you’re an engineer building a new feature for your company. You get the code working on your laptop and acting as it’s supposed to. Now what? You’ve got two big steps left before your users can get a hold of it. First, you need to **merge that code** into the rest of the codebase, including testing it heavily across a few dimensions to make sure it doesn’t break anything. Second, you need to push that updated codebase to your application’s users. Finally, once it’s in the wild, you want to make sure it performs well and doesn’t break, for eternity.

This is basically what DevOps is, the operations of shipping software. And it’s really a cycle, since this process happens all the time:

![devops cycle](<media/ad855b5b5ecc77908070bdb20f31c8a99e703b9e-1450x639.png>)

A common “gotcha” when you hear the word “DevOps” – it could be referring to any number of permutations on the above idea: a philosophy, a series of tools, a process, you name it. The definition we’re using here relates to workflows and tooling, which is the one you need to understand GitLab.

## GitLab’s philosophy: one stop shop

With that in mind, it’s pretty easy to understand what GitLab does – they provide tools for **every step** of the DevOps process, from issue tracking to monitoring. 

The norm – for sure at small to medium size companies – is that each part of this DevOps workflow requires a disparate tool. A normal stack might look something like this:

### Issue tracking

-   **What it is**: project management software for software engineering. Keep track of bugs and new features to build.
-   **What companies use**: [JIRA](https://www.atlassian.com/software/jira), [Linear](https://linear.app/), [Shortcut](https://shortcut.com/)

### Source control

-   **What it is**: [hosting for your code](https://technically.dev/posts/whats-version-control-and-github), with features around branching and [merging](https://technically.dev/universe/merging).
-   **What companies use: [GitHub](https://github.com/), [Bitbucket](https://bitbucket.org/product)**

### CI/CD

-   **What it is**: [testing and deploying your code](https://technically.dev/posts/whats-cicd) frequently and securely.
-   **What companies use: (too many to name) [CircleCI](https://circleci.com/), [Jenkins](https://www.jenkins.io/), [TravisCI](https://www.travis-ci.com/), [Harness](https://harness.io/), [JFrog](https://technically.dev/posts/what-does-jfrog-do), etc.**

### Monitoring

-   **What it is**: monitoring your app’s performance and scalability.
-   **What companies use: [Datadog](https://technically.dev/posts/what-does-datadog-do), [Grafana](https://grafana.com/), etc.**

Phew, that’s a lot – and this is just for DevOps. Though there are benefits to customizing your stack with purpose-built tools for specific tasks, it’s not hard to see that this can become annoying over time: each piece of software requires its own integrations, maintenance, and billing scheme.

#### 🔍 Deeper Look

Buying, integrating, and maintaining software – especially in developer tools, and especially at larger companies – can be a surprisingly resource intensive endeavor. Integrating a tool like Datadog requires changes to your application code, e.g. [using tracers in Node](https://docs.datadoghq.com/tracing/setup_overview/setup/nodejs/?tab=containers). While the setup costs are usually up front, they can be non-negligible, hence GitLab’s pitch.

GitLab’s take is that you should be doing all of this in one, single tool to consolidate your stack. This comical visualization on their [homepage](https://about.gitlab.com/) puts things into perspective:

![streamlined work process](<media/ffc9a4f8176d14c321daa0e65f469461311fdf0d-2048x1144.png>)

With that in mind, let’s dive a bit deeper into what their product offerings look like.

## GitLab’s product lines

GitLab wants you to use them for everything you’d do that relates to DevOps, from tracking what you’re working on all the way to monitoring your application’s performance. We’ll cover the important ones:

### Issue tracking

You can use GitLab to [project manage software engineering](https://docs.gitlab.com/ee/user/project/issues/), like you’d use [Jira](https://www.atlassian.com/software/jira). Each feature you want to build, bug you need to fix, or even small cosmetic “let’s get to this when we have time” things get what’s called an _issue_ or a _ticket_. If you’ve heard the phrase “pick a ticket off the backlog” from an engineer, that’s what they’re referring to. 

![gitlab contribution analytics](<media/37729b4d7b100221d7503e47e3c365e17855356b-715x513.png>)

Like other tools, GitLab also gives you [analytics](https://technically.dev/universe/analytics) on top of your issues: how fast things are getting built, who is contributing the most, and things of that nature.

_Alternatives_: Jira, Linear, Shortcut

### Source / version control

You can use GitLab to [manage your code repositories](https://technically.dev/posts/whats-version-control-and-github) and handle merging in changes from your team, like you’d use [GitHub](https://github.com/). The actual application code is hosted on a GitLab [server](https://technically.dev/universe/server), and developers pull local copies to their laptops to develop new features or fix bugs. Once they’re ready to merge that new code in, you use what GitLab calls their [Merge Request feature](https://docs.gitlab.com/ee/user/project/merge_requests/), loosely comparable to a [GitHub pull request](https://docs.github.com/en/github/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests).

![gitlab repository](<media/383cff66adfd9a16931e26b1a5cf8125163a266b-950x692.png>)

_Alternatives_: GitHub, BitBucket

### Package / container registry

GitLab provides a utility for packaging and storing any **dependencies** that your application relies on. For example, if you’ve built your web application in [React](https://technically.dev/posts/whats-react), you need somewhere to store the actual code that Facebook wrote to build [React](https://technically.dev/universe/react). Most teams use a package manager like [npm](https://www.npmjs.com/), but for more mission critical applications with larger packages, teams will use something like GitLab to store and host those packages.

![container registry](<media/be1f5b67999c0e75ff4fecc5e03db4f6b927e47d-950x692.png>)

_Alternatives_: [JFrog](https://technically.dev/posts/what-does-jfrog-do), npm

### CI/CD

You can use GitLab to run your [CI/CD pipelines](https://technically.dev/posts/whats-cicd). For CI, you might use GitLab to run unit tests that make sure your code operates as intended when you create a merge request. For CD, you might use GitLab to run your app’s build steps and release it to your users.

![ci cd pipeline](<media/cca48da9248987d17079c84c453952fd112cb0ad-950x692.png>)

_Alternatives_: CircleCI, Harness, JFrog

### Monitoring

Once you’ve gotten your application out to your users, you can use GitLab to monitor its performance, like you might use [Datadog](https://technically.dev/posts/what-does-datadog-do). Teams commonly look at [metrics](https://technically.dev/universe/metric) related to speed, i.e. how quickly [APIs](https://technically.dev/universe/api) respond to requests, as well as reliability, i.e. how often requests return successful responses and if any errors are unusually frequent. 

![response metrics graph](<media/99eea83320ffd5f6b78d130078e5a8dcf74cec32-950x692.png>)

_Alternatives_: [Datadog](https://technically.dev/posts/what-does-datadog-do), Grafana, [Elastic](https://technically.dev/posts/what-does-elastic-do)

### AI-powered development

GitLab has jumped on the AI bandwagon too with their GitLab Duo suite of AI features \[2\] From Gitlab's most recent 10-K filing: We have implemented AI capabilities throughout GitLab's services, including as part of the GitLab Duo suite of AI features.. These tools help with everything from writing code to finding security vulnerabilities, essentially giving developers an AI pair programmer that works across the entire DevOps lifecycle.

For example, they’ve got a code assistant like Cursor or Windsurf. There’s AI-assisted root cause analysis when a code test fails or doesn’t go as intended. And an AI assistant for understanding vulnerabilities in your code. Each one of these individual products is (likely) far inferior to dedicated products out there (like Snyk for vulnerabilities), but alas, when put together in a PlAtFoRm, their sum is greater than their parts. Which is the entire GitLab philosophy in the first place.

\---

Finally, some closing notes on GitLab. This is an enterprise company who makes their money through large deployments at slow moving, massive companies — over 50% of Fortune 100 companies are GitLab customers \[3\] From Gitlab's most recent 10-K filing: More than 50% of the Fortune 100 companies are GitLab customers.. And this is why many people have a hard time understanding what they do.

If you’ve been reading Technically for a while, you’re familiar with the Technically Sniff Test™ – if the company’s website **does not** explain what their product does, they’re focusing on enterprises. And GitLab is certainly an offender here. The majority of the homepage speaks of faster iteration, business value, transformation, and innovation cycles (?).  Documentation is nested two levels deep in their navigation. There are webcasts (?) and e-books advertised above the fold. This is a company selling to executives, not developers.
