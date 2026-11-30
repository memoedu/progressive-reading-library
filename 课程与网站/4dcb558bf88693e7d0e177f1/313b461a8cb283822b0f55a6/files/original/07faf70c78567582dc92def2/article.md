# The Vibe Coder's Guide to Deployment

How your app gets off your laptop and onto the real internet, and what to do when a deploy breaks.

_Lots of you are probably building apps with AI, and we want to do our part to make sure those apps can thrive when they make contact with real users._

_This 6-part series, **Software Engineering for Vibe Coders**, covers Art Vandelay's sisyphean journey to ship an app to manage Vandelay Industries' potato chip import & export business._

_Thanks to our friends at [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically), who help you peacefully deploy those vibe coded apps, for sponsoring this series. Spin up anything your vibe coded app might need at [railway.com/new](https://railway.com/new?utm_medium=sponsor&utm_campaign=technically)._

_ICYMI, check out:_

-   [_Part 1 (on frontends + backends)_](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)
-   [_Part 2 (on databases + storage)_](https://technically.dev/posts/databases-for-vibe-coders)
-   [_Part 3 (on auth + security)_](https://technically.dev/posts/security-for-vibe-coders)

## The TL;DR

Deployment is the moment your app leaves your laptop and moves onto the actual internet, where other people can use it. A graduation, if you will.

-   A [**server**](https://technically.dev/universe/server) is a computer whose whole job is being always on, like many have confessed to their therapists.
-   The [cloud](https://technically.dev/universe/cloud) industry, of which you’ve likely heard of, makes its money off buying giant servers and renting them piecemeal to people like us.
-   You (probably) don't configure servers by hand anymore: a [**PaaS**](https://technically.dev/universe/paas) (like Railway) builds and runs your code straight from your Git repo.
-   A deploy happens in two phases, at **build time** and [**runtime**](https://technically.dev/universe/runtime), and a bad deploy gets fixed with a **rollback**.

Your coding agent can deploy an app in a few minutes, but what is it actually doing under the hood?

This post covers what's actually happening when it does, and how to keep deployments running smoothly when real users are depending on you.

A poorly run deployment pipeline can bring down your whole app (and does all the time), so deploy responsibly friends.

## Previously, at Vandelay Industries

Art Vandelay is building an app that runs Vandelay Industries's potato chip import/export empire.

Over the last three posts, the app picked up a [frontend](https://technically.dev/universe/frontend) and a [backend](https://technically.dev/universe/backend) that talk through an [API](https://technically.dev/universe/api) ([Part 1](https://technically.dev/posts/software-eng-vibe-coders-frontends-backends)), a Postgres [database](https://technically.dev/universe/database) full of supplier applications ([Part 2](https://technically.dev/posts/databases-for-vibe-coders)), and auth that keeps Newman from stealing all the data ([Part 3](https://technically.dev/posts/security-for-vibe-coders)).

![Newman from Seinfeld in his postal uniform, mid-sentence behind a counter, holding a pen and a notepad.](<media/9301d94509ac75b87436dc3cfdb3e73a25f8e525-299x256.png>)

All of it works beautifully on Art's laptop, what we call local development. When a friend “from the biz” asked to check out the app, all Art had to offer was localhost:3000, the address where he accessed the app on his local machine.

![The Vandelay Industries homepage in a browser, with a red arrow drawn to the address bar reading localhost:3000.](<media/eb25d4945e9600f68ee26debd65790b8a1bae60d-2048x1790.png>)

## Your laptop is not the internet

localhost literally means "this computer, right here."

For other people to use the app, it has to run on a computer that isn't Art's laptop. That computer is called a **server**, and its one defining virtue is that it's always on: it doesn't close its lid, it doesn't drop off the coffee shop Wi-Fi.

It sits in the cloud, in a data center waiting to run your app for whichever authorized user requests it.

#### 🚨 Confusion Alert

"Host" and "server" get used interchangeably, and it mostly doesn't matter. A host is any device on a network (your phone counts), while a server is a host whose job is serving data to other devices. All servers are hosts; not all hosts are servers. I regret writing this alert.

## Getting off the laptop

"The cloud" just means [renting computers instead of buying them](https://technically.dev/posts/whats-cloud). There are tons of options for deploying your app to the cloud, and the real question is how much you want to setup and how much you want to manage:

[**IaaS**](https://technically.dev/universe/iaas) (Infrastructure as a Service) is like renting an empty plot of land. Amazon's EC2 is the classic example: you get a bare computer in a data center, and everything else (the [operating system](https://technically.dev/universe/operating-system), the web server, a word called "nginx" you'll learn against your will) is your problem.

**PaaS** (Platform as a Service) is renting an unfurnished apartment: the foundation is poured, the plumbing works, and you just move your stuff in. You point the platform at your code, and it handles the servers, [networking](https://technically.dev/universe/networking), and deploys. [Heroku pioneered the category](https://technically.dev/posts/the-details-platform-as-a-service); [Railway](https://railway.com/?utm_medium=sponsor&utm_campaign=technically), where the app’s Postgres database from Part 2 already lives, is a more “modern” PaaS.

Art is smart, and certainly doesn’t want to start from scratch. So all he’s going to do is connect the GitHub repo containing his app to Railway, let Railway pull and build the code, and get back a deployed URL that works from anywhere. The whole thing takes a few minutes, truly one of the modern marvels of app development. This shit rocks.

![Railway's Source settings for a service, showing the GitHub repo ReadTechnically/vandelay-industries-import-manager connected, with a Disconnect button.](<media/2c2c96022511d0d0251afea8660eb17696f6391d-1374x420.png>)

This deployment pattern – where any recorded change to your app automatically triggers a new version for your users – is called **continuous deployment.** The PaaS watches your repo, and when you [merge](https://technically.dev/posts/whats-version-control-and-github) a [pull request](https://technically.dev/universe/pull-request) to your main (production) [branch](https://technically.dev/universe/branch), it deploys whatever’s in the repo. So it better be good.

#### 🔍 Deeper Look

PaaS isn't strictly better than IaaS — you're paying somewhat more and giving up fine-grained control, in exchange for skipping a bunch of setup. Everything is a tradeoff, and Art would be lucky to have the problem of needing to decide to scale from PaaS -> IaaS.

## The stuff that can't come with you: environment variables

There's one catch in the move from laptop to cloud, and it is always mildly tedious. Even trained software engineers have been known to fall prey to a foible here.

The catch is that some of your app's settings are different depending on _where it runs_.

On the laptop, the app talks to a local test database, so it’s easy for you to prototype changes; in production though, it needs to connect to the [production database](https://technically.dev/universe/production-database). In our case that’s a Postgres instance on Railway, which has a completely different location and different address and password from the local version. The same goes for the Clerk secret key from [Part 3](https://technically.dev/posts/security-for-vibe-coders) – the Auth environment locally is not the same one your users are getting.

Luckily, switching between these actual pieces of infrastructure is as simple as swapping in the right keys from your providers like Railway. However, none of these values can simply be checked into your Git repo (for security), so secrets instead live in a special file called .env on your laptop, and in Railway’s Variables tab in production.

![Railway's Variables tab for the vandelay-industries-import-manager service, listing five masked variables: AUTHORIZED_EMAILS, BUCKET, CLERK_SECRET_KEY, DATABASE_URL and NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY.](<media/557176610e70da8beac2cda846c83f31ae66c37f-2048x785.png>)

You heard it here first, you will inevitably run into at least one problem related to this file and this tab.

Having your first deploy be broken due to missing or incorrect environment variables is a right of passage, like Art Vandelay cutting his broker’s ties after their first deal closes.

![A stock photo of a person in a suit cutting their own red polka-dot necktie in half with scissors.](<media/bd546208c23cb443bab4a915504de8d3a1a11d13-612x408.png>)

## What actually happens when you push

You have undoubtedly gotten a notification before telling you that your deploy failed (lame). A deploy happens in two phases, and knowing which one failed saves a lot of time staring at logs.

The **build** phase takes your raw code and makes it runnable: installing the software packages your app depends on, compiling the app, bundling the frontend into the files that the browser actually loads. These specifics are a bit obscure, but you can think of this as taking your messy app and tidying it up into a nice format for the server and your users.

Here, a few things can go wrong. A typo might stop the code from compiling, which breaks the build. Your coding agent in theory should’ve caught an error like this before committing to your repo, but we all make mistakes.

The good thing is that broken builds don’t actually go live, so it’s unlikely a user would run into a problem with this broken build.

**Runtime**, on the other hand, is everything _after_ a deployment is er, deployed: it’s the live app running on the server. Runtime errors are very unpleasant. They mean that the app built perfectly fine, but there’s something wrong with the running code itself.

To fix your runtime errors, you will want to read through the logs that your server has emitted about what’s going on. It might be tempting to have your coding agent do this for you, and it can certainly help - but with error logs, you build an intuition over time with what the issue might be, and the only way to build that intuition is to actually look at the errors. Sorry.

The good news is that logs are pretty human readable. Whichever deployment platform you’re using will display them to you – the good and the bad – and you can just read through them to see what happened. The actual error messages in the logs might be completely inscrutable, but pasting them into your agent(s) to explain them can help you build that ever-important intuition.

![Railway's Network Logs tab for the deployed app, listing HTTP requests by time, method and path, with two 502s at the top followed by a run of 200s and 307s.](<media/e89d335a8b594d52493c05dba878d2f33932411b-1823x1645.jpg>)

## How to not break prod

Vibe coding is a serious endeavor. The fear that stops new builders from ever hitting deploy is that there’s the slightest chance the app with go down for actual users. The thing is, it will happen eventually (failure comes for everyone), but like in life it’s all about how you recover.

Every deploy is a snapshot – think of this like a point-in-time picture of your whole app – and your hosting platform saves them for you. So when Art’s “small tweak” takes out the supplier applications page on Monday morning, he doesn’t have to frantically have his coding agent get to work. He just clicks to revert to the previous deploy, and the platform swaps the live app back to the prior, working, version, usually pretty quickly. Nothing to fear my friends.

![Railway's Deployments tab: an active deployment marked Deployment successful, above a history of earlier deploys marked REMOVED and one marked FAILED.](<media/e1f6cb6efea2f0c2660e8ebe871e2b57616732ba-2048x1122.png>)

*The deploy history in Railway. The rollback button is right there.*

[Version control](https://technically.dev/universe/version-control) helps here too. You can always undo a commit in Git, and roll your production branch back to a working state, which is another way to trigger a working deploy.

## What breaks when the suppliers show up

Real apps obviously aren't deployed just once. Art will be tokenmaxxing from the Saint Frank, pushing new features all the time. A couple things that he’ll need to watch out for:

**Code and [schema](https://technically.dev/universe/schema) don't land at the same instant.** A new feature often means new code and a database [migration](https://technically.dev/universe/migration) ([Part 2](https://technically.dev/posts/databases-for-vibe-coders)), and for a brief moment during the deploy, old code can be running against the new schema.

The workaround is to make schema changes additive: add the new column _while_ the old one keeps working, ship the code that uses it, and remove the old column in a later deploy once nothing depends on it.

Don’t learn this the hard way by renaming a column in one shot on a live app.

**Catching problems before users do.** Building with a coding agent means you're likely shipping far more changes than a human used to, which is exactly what [CI](https://technically.dev/posts/the-details-ci) (continuous integration) was built for.

CI (which coding agents are great at setting up) runs automated checks on every commit (does the app build, do tests pass). It won’t help much with frontend bugs, but browser use tools (like Playwright) can help and [LLMs](https://technically.dev/universe/llm) are great at using them.

One step further is a [staging environment](https://technically.dev/posts/whats-cicd), a full copy of the app that mimics production, where changes (including those database migrations) can land first and break harmlessly.

Do all of that, and shipping might someday stop being scary. Jk, it will always be scary. Sorry.

## Where that leaves Art (and you)

This is now a fully assembled app and actually live on the internet: a frontend suppliers can see, a backend holding it together, a database that remembers every application, auth deciding who gets in, and a server that's always awake at a real address.

The app isn't on a laptop anymore. It runs while Art sleeps, waiting for suppliers, buyers, and the occasional Newman who is absolutely not getting in. And the best part is, Art never had to learn what nginx is.

One question remains, and it's the subject of the next post: when something breaks at 3am (and something eventually will), how does Art find out before the suppliers do?
