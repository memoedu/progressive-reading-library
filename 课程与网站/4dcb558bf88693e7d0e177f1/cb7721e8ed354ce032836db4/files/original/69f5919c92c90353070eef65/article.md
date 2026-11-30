# What does Snyk do?

Snyk helps developers make sure that the code they're writing is secure.

## The TL;DR

Snyk helps developers make sure that the code they’re writing is secure and free of vulnerabilities.

-   A **code vulnerability** is when code has some sort of weakness that a hacker could potentially exploit
-   Snyk helps developers **find and fix these** code vulnerabilities
-   You can use Snyk for your **app** code, your **containers**, your **infrastructure** code, and your _[open source](https://technically.dev/universe/open-source)_ **libraries**
-   Snyk has a curiously large number of **ways to use it**, from [API](https://technically.dev/universe/api) to CLI to CI

Though it’s a private company, Snyk is big – they were last valued at [upwards of $7B](https://snyk.io/news/snyk-closes-196-5-million-series-g-funding-at-7-4-billion-valuation/). But before we can explain what Snyk really does, we need to understand what a vulnerability actually is, and why one might want to avoid it.

## What is a vulnerability, exactly?

The word “vulnerability” feels like one of those software engineering terms that I heard 100 times before actually understanding what it meant. I knew it had something to do with security, and I knew it was bad. But what _is_ a vulnerability, exactly?

A **vulnerability**, in the context of software, simply means that something isn’t fully protected from hackers. It’s a glitch, error, weakness, whatever you want to call it that means that an app or a system could get hacked. In the same sense that a city is vulnerable to attack without walls (or in the case of Minas Tirith, even if it does have walls), software is vulnerable to hackers without the proper protections in place. But who are these hackers, and what are they trying to do?

A hacker can be anyone trying to fuck with you and your app, but they’re most likely \[1\] Not all hackers are criminals – there's a cool company called \[HackerOne\](https://www.hackerone.com/) that operates bounty programs for companies to essentially hire hackers to figure out weaknesses in their apps. These people are operating legally to help companies get more secure. But they are the exception – generally, and culturally, the hacker is a faceless criminal trying to exploit you and your business.  
some sort of criminal trying to:

-   **Steal data** from you to sell, use as a ransom, or release for political reasons
-   **Take down your app** so people can’t use it
-   **Steal your money** by diverting payments or copying bank account info
-   …and other things of this nature

Back to vulnerabilities. There are a bunch of different ways in which hackers actually get into your systems and steal or mess with your application, too many to count and well beyond the scope of this post. To understand Snyk, we want to focus on **code vulnerabilities** – actual code that’s written in a way such that hackers can exploit it. Let’s run through a few examples.

### 1) A hacker finds a way to run code on your server

Your application is [deployed](https://technically.dev/universe/deploy) on a [server](https://technically.dev/universe/server) (or many servers) somewhere. Your server only runs the code that you want it to, the code that you wrote. But if a hacker was able to run _their own_ code on that server, they could get access to things they shouldn’t have access to. If your code isn’t written securely, there are ways for hackers to do just this: [SQL injection](https://owasp.org/www-community/attacks/SQL_Injection), [Cross-site scripting](https://www.synopsys.com/glossary/what-is-cross-site-scripting.html#:~:text=Definition,the%20user%20to%20click%20it.), and [Eval injection](https://owasp.org/www-community/attacks/Direct_Dynamic_Code_Evaluation_Eval%20Injection) are a few examples.

#### 🔍 Deeper Look

For the curious mind…imagine that you have a form on your site that when the user submits it, issues a SQL query to the database. And imagine that said query requires authentication, a username and password inside the query itself. If a hacker can inject their own code into that query, they can change it to something that doesn’t require a password at all, and then have free reign on your database.

### 2) A hacker steals your credentials

You’ve probably heard of hackers stealing usernames and passwords before, and the same thing can happen to developers. If any credentials to APIs, servers, or any type of developer accounts are accidentally hard-coded into the application, hackers can find those and use them.

### 3) A hacker sees data they shouldn’t

Many pages in your application are private – e.g. only you should be able to see your own settings page in Gmail. But if you don’t write your code good, hackers may be able to see user data by messing with the URL, sending fake requests to your server, and other things of that nature.

There are countless more to cover, but these are the main ones you need to know. And so with all of this information, and the seemingly endless ways that hackers can take advantage of weaknesses in your code, Snyk is here to save the day.

## What does Snyk do? The basic product

Snyk helps developers find vulnerabilities in their code, fix them, and keep track of how things are trending long term. You can think of it as a little code assistant that tells you when code you’ve written isn’t secure and might lead to getting hacked.

You can use Snyk through an unusual number of different acronyms – via CLI, API, [UI](https://technically.dev/universe/ui), CI, and IDE. Let’s look at the IDE experience. A developer writes code in an IDE like Visual Studio Code, and installs Snyk as an extension – it’s the little doberman icon on the left. Once you run an analysis on a particular project, it shows you all the vulnerabilities, how bad they are, and where they’re at.

![code screenshot](<media/565d58f1462cf462e41a4def8ca988ab526cc40c-1999x1249.png>)

For each vulnerability, you get a view of what’s wrong with it, and most importantly, suggestions for fixing it. Snyk pulls these suggestions from other projects ([open source](https://technically.dev/universe/open-source) ones) that have fixed this same vulnerability. As of recently, you can even have Snyk auto-fix things using AI (oooh, aaah).

It’s pretty much this simple (which is a good thing).

## The rest of the Snyk product

The example above is application code – it's either [your frontend, or your backend](https://technically.dev/posts/the-details-frontends-and-backends) – but Snyk has adjacent products that work for other _types_ of code too. You can use Snyk to scan your [Docker containers](https://technically.dev/posts/whats-docker-and-what-are-containers) and make sure they have no vulnerabilities. You can use Snyk to scan your [infrastructure](https://technically.dev/universe/infrastructure) configuration files and make sure they have no vulnerabilities. You can use Snyk to scan the software libraries that you use in your application to make sure that – you guessed it – they have no vulnerabilities. They talk about these ideas as separate products on the website, but the gist is the same across them all.

The last thing I want to mention is the Snyk UI. Every time Snyk finds a vulnerability, they keep a record of it permanently. So you can look back on how many vulnerabilities your codebase has had over time, how long it took to fix them, and how many of them are still outstanding. This is _very_ useful for senior executives looking for some sort of number to report on, etc.

![snyk dashboard](<media/4299fe9b80c88c3ac1e42bb58294ec80c3132e52-2048x1820.png>)

A thing that stood out to me when doing my research for this post was the sheer number of _ways_ that you can use the Snyk product. The example above shows Snyk in your IDE, alongside you as you _write_ code. But you can also use Snyk:

…**in the command line**, [via their CLI](https://docs.snyk.io/snyk-cli). You can write a command like `snyk code test` and it will run a test for your whole project.

…through [**their REST API**](https://snyk.docs.apiary.io/#introduction/rest-api). You can [send a request](https://technically.dev/posts/apis-for-the-rest-of-us) to a Snyk [endpoint](https://technically.dev/universe/endpoint) to check for vulnerabilities in software packages.

…in **your [CI process](https://technically.dev/posts/whats-cicd)**, via [their CI/CD integration](https://www.google.com/search?q=snyk+ci&oq=snyk+ci&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIMCAgQABgUGIcCGIAEMgoICRAAGIYDGIoF0gEIMTI3MmowajSoAgCwAgA&sourceid=chrome&ie=UTF-8). You can set up Snyk to run automatically every time you want to merge new code in Github, and show results right in your [pull request](https://technically.dev/posts/whats-version-control-and-github).

I guess it’s a “whatever works for you” sort of thing.
