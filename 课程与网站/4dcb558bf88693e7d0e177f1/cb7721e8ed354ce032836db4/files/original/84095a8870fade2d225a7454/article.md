# When not to vibe code

Should I ship something myself, or call in engineering help?

Running growth experiments at Railway, I ship changes to our web properties and content all the time.

As a technical person, but by no means a [frontend](https://technically.dev/universe/frontend) engineer, I like to vibe code as much as I can - from growth experiments, to POCs, internal tooling, new designs, the list goes on.

It’s a balance, and I’m always trying to figure out what I should try to build myself, vs looping in the engineering team. We have a culture of being as independent as possible, without creating burden on other teams.

The most common use case I encounter is shipping a new landing page. I can open Claude Code (or any coding agent), describe the goal of the page, and voila, I have an MVP. However, the vibe coded result is just that: an MVP.

The dilemma then arises: should I ship it myself, or should I loop in engineering?

I’ve found that answering that requires considering two factors: **consequences** and **ownership**.

## You build it, you own it

Even if a coding agent wrote every line of code, I still own the resulting product. I own both the successes and the failures.

So I need to consider:

**What happens when what I shipped breaks?** A formatting bug on an internal dashboard is annoying, but a 404 on a live page serving millions of users is an incident.

You could call this the blast radius. Is an issue just a nuisance to me + my direct team, or does it extend to our users + customers?

**Who owns making the fix?** Whoever is paged at 2am needs to have all the context to fix the underlying issue. For most [production](https://technically.dev/universe/production) web [infrastructure](https://technically.dev/universe/infrastructure), this person is likely not me, the marketer.

## Ship internal tooling yourself

Some of the most useful tools I’ve built with coding agents don’t need an engineer, because they never touch production infrastructure. Internal tools for data analysis or customer research don’t need an immediate fix if they break.

For example, each of the tools below took less than 4 hours to create on my own, and could even be public on the web by being deployed to Railway. They save me + our customer engineers tons of manual research time.

While not perfect, internal tools help me both understand behavior and solve problems in a much more automated way than I would otherwise.

This type of tooling is internal, not a core part of the product, used weekly by a few people, and if it breaks, the blast radius is mostly just my own time.

A few examples of internal tools I’ve vibe coded:

### Template verification tool

Before admitting a company into Railway’s [partner program](https://railway.com/partners), we ensure they have a template that meets our best practices guidelines. Verifying this used to involve a support engineer launching the template and QAing it.

Now, I have an [app](https://template-best-practices-production.up.railway.app/) to verify whether templates meet the standards by just entering the URL. This enables me to be self-sufficient and makes verification fairly instant.

![](<media/26f7659a37c1286ac54ecbbbba3610db07cadb82-920x2048.png>)

*An example output from validating template structure*

### Awareness campaign metrics dashboard

In 2026, Railway is prioritizing broad-market awareness. This means sponsorships + brand campaigns. These are notoriously hard to track, particularly because they depend on metrics that we can’t directly collect, like YouTube views. I built a dashboard where I can enter links of YouTube videos and OSS tools we sponsor, and with the Youtube [API](https://technically.dev/universe/api) and public `npm` data, map their engagement metrics and release dates over our growth metrics to view correlation.

![](<media/dd678ab32f0d1df4311143b4f66a06aa7ce5d3a5-2048x1243.png>)

*Mapping Railway’s growth over the growth of open source projects we sponsor*

### Content quality checker app

Community is everything to us - which is why we’ve invested in our [affiliate program](https://railway.com/affiliate-program) to reward users who share about Railway.

As an exploration, I looked into what it would be like to automate monetary rewards (we call them bounties) for user-generated content.

This app takes a link or plain text and audits the content against a set of criteria to check for authenticity and accuracy. _Note: this isn’t live, and purely a POC._

![](<media/61b06e9fe2cfd82be21c0213d9952e4d83402c80-1616x1422.png>)

*Auditing user-generated content programmatically*

Claude Code has completely changed my workstream - by investing just a few hours into vibe coding a tool that’ll help me do my core work, I’m able to make more informed decisions while burdening adjacent teams less with new ideas.

### When you need engineering

Going back to vibe coding that landing page.

What if it’s not just a landing page, but a completely new section of the site, at a new subdomain, with new structure. That makes it a bit more complex.

I’d need to consider:

**Traffic and scale.** What happens to the site if it reaches 1M daily users? At Railway, our website infrastructure is maintained by our engineering team - so we have load handling, caching, CDN configuration, and graceful degradation already in place. These aren’t things as a marketer I’d want to setup or own.

**Security.** If the page collects user data or touches payments, this is particularly important. Even simple landing pages can be subject to attacks. There’s no way I would vibe code anything related to our Stripe [integration](https://technically.dev/universe/integration), for instance.

**Defensive thinking.** I caught a gnarly bug once where all the buttons on one marketing page broke, because we switched from capital case to sentence case, but button paths were hardcoded to capital case. An engineer might’ve caught this with defensive programming, but the coding agent did not.

**Monitoring.** Anything user-facing should have tests and checks in place so if there’s an issue, I know about it before our users do.

All of these combine to form the underlying **engineering system**.

Wherever possible, I much prefer to ship within existing systems that my engineering team has already set up, vs adding new systems myself. This allows me to iterate quickly, while leaving ownership to the engineers.

A few examples where I could implement improvements myself on top of existing engineering systems:

-   Implementing a new [landing page for partners](https://railway.com/partners) when launching our partner program in September 2025. It used existing design components, existing form integrations, and existing web infrastructure. The only truly new piece was the URL and copy.
-   Testing a new banner within the product experience that promotes Railway’s referral program. The banner design existed, and the [GraphQL](https://technically.dev/universe/graphql) [query](https://technically.dev/universe/query) for new users was already exposed to the frontend to show it to only a subset of users.

![](<media/89b2b649c217ad431f3b7c68df34e8bafa2d427d-2048x1620.png>)

*Railway’s partners page, mostly vibe-coded by me*

The key insight here: while I am no frontend or design engineer by any means, I could self-serve growth experiments both on the website and within the product that are visual and copy-based, without introducing new infrastructure complexity.

## How I choose when to vibe code

There’s a time and a place for non-engineers making code changes (in my case to web properties) with agents. For many of us, the time is now, so let’s pick the place.

**Start with tasks you own end to end**. If you own the outcome and have all the context for any fixes required, coding agents enable us to ship things we don’t have the skillset or time to do by hand. Research, internal tools, and analysis all fall into this bucket.

**For frontend (web) work, separate ownership**. Engineering maintains the systems, non-engineers build on top of those systems, with review. The key question is not “can I build this page”, it’s “does the system this page would live on already exist”.

**Engineering-heavy work**, like actual product implementation, should be owned by engineers. Non-engineers might implement MVPs to illustrate strategy and vision, but ultimately the user-facing stakes require engineering rigor in a production system.

The biggest shift coding agents have facilitated is where the handoff happens.

Non-engineers (in marketing, growth, dev rel, product, etc) have far more leverage today than we did a year ago. But for our use of coding agents to be sustainable, we have to work within the right boundaries, so we don’t get our friends in engineering paged at 2am.
