# How to build apps with AI

All about Vercel’s v0

For years, Technically has covered the software engineering side of building apps: everything developers need to do to get something like Spotify or Gmail up and running. But with recent advances, _anyone_ can build an app in literally a few minutes. The same [frameworks](https://technically.dev/universe/framework) and code are getting used behind the scenes, but by _AI_, not just developers.

This post is going to be all about [**v0**](https://v0.dev/) (pronounced **v-zero**) the AI assistant that helps you build + code websites and apps, from [Vercel](https://technically.dev/posts/what-does-vercel-do). It’s a way for anyone – whether you’re a developer, a marketer, or operations specialist – to build a real working app with AI, no coding experience required (although code is welcome).

#### Thanks to our sponsor

Thanks to [Vercel](https://vercel.com/) for sponsoring the new writing we’re adding to the [AI, it’s not that Complicated](https://technically.dev/knowledge-bases/working-with-ai) knowledge base this year, covering 1) how AI products are built and 2) what they can help you get done.

## Getting started – building a Technically app

This is the [v0](https://v0.dev/) [homepage](https://v0.dev/):

![V0 homepage interface showing chat input and options](<media/bae0c2b031dfff6ac0ec5962b981512a25dab350-2048x1047.png>)

It’s got the familiar chat interface for AI, where you can just tell it what you want to build. But you can also:

-   Pick an existing template from the community to riff on
-   Upload a screenshot of an app that you want to build
-   Import a Figma file
-   Pick a pre-defined _kind_ of app, like a landing page or signup form

Basically, there are a bunch of ways to start.

The word “app” means a lot of things to a lot of people. When I think about v0 as someone with a marketing job, I think of a tool that can help me build websites quickly. If I have a product launch coming up and don’t want to wait on engineering for a new landing page, I could use v0 for that. Or even for something as specific as a mini-site (complete with a lead intake form) for a conference I’m running.

While writing this post, I dug through the annals of Technically history and found some old designs from an OG Technically website:

![Original Technically website design with computer icon](<media/d29906142c3c0556ae48a92ee9d143497f68fba4-2048x1166.png>)

When you upload your screenshot, the model reads back to you what it’s seeing, then starts generating code. The first version was alright, but definitely needs some tweaks:

![V0 first version of recreated Technically website](<media/e0415e27428c32109e99debe2455ed5beed5acef-2048x1196.png>)

You can chat with the model directly to iterate on the app. I want the header logo to be the Technically computer icon, not the entire original screenshot, so I told the model that:

![V0 updated version with computer icon header](<media/41222c220edf880395cf0792e4982cca0a524446-2048x1193.png>)

It made its own illustration instead, but not bad! I also want to add some navigation, so I prompted the model in pretty simple natural language:

![V0 interface showing navigation bar addition](<media/565bd9698a4b882a06650bd2d337f42a4199d49e-2048x1134.png>)

Solid.

No matter what adjustments you make, the same thing is happening under the hood: v0 is rewriting and adding code to the project to match your prompt. It shows you this happening in real time, which is pretty cool. You can see the project code too:

![V0 code editor showing the project code](<media/b92aec6e2405df9931c9272ed68df42ca5c98173-2048x1275.png>)

All of the code is editable and version controlled – v0 might be building the apps for you, but it’s all happening via transparent code and you can shift into developer mode whenever you want more fine grained control.

If you’re curious about the models under the hood: Vercel uses an ensemble of foundation models and their own post-trained models so that v0 is able to use libraries and frameworks from the Vercel cinematic universe like [React](https://technically.dev/posts/whats-react), [Next.js](https://nextjs.org/), and [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/introduction) and [GLSL](https://www.khronos.org/opengl/wiki/Core_Language_\(GLSL\)) for 3D graphics. But you can also tell v0 explicitly to use whatever framework or library you want.

Whenever you’re happy with how your app looks and works, you can use Vercel’s [infrastructure](https://technically.dev/universe/infrastructure) to actually [deploy](https://technically.dev/universe/deploy) it out to the world:

![Vercel deployment status showing ready state](<media/b929f4ad6124766bac2eea3200c78daf7db91d06-1012x378.png>)

And [here it is](https://v0-recreate-ui-from-screenshot-nmo86k.vercel.app/), live on the web for all to see.

v0 obviously isn’t the only way to use AI to generate code. You could use a model interface itself (like [ChatGPT](https://technically.dev/universe/chatgpt)) or an IDE (like [Cursor](https://www.cursor.com/)), or any number of other tools. But v0 is about building _apps_, and the features they’ve built to support that like previews, forking, and one click deploys (the Vercel team used the term “code-last” to describe v0 in contrast to code-gen tools that are code-first). In my experience there’s no faster way to get from idea to live app or website than this.

## Some more advanced v0 stuff

This little Technically site is, admittedly, a simple app. But what if it wasn’t…

### Setting up a [backend](https://technically.dev/universe/backend)

![Technically website with newsletter subscription form](<media/eef708c4ba5793255dfcfefed66d378ef639acb2-2048x1448.png>)

Let’s say I want to add a subscribe form to the page. The data that people enter here needs to get stored somewhere (a [database](https://technically.dev/posts/the-details-production-databases)). Now we’re moving from a purely [frontend](https://technically.dev/posts/the-details-frontends-and-backends) app to a full stack one. How does v0 handle that? It’s pretty slick:

![V0 database integration options dialog](<media/c056415951ec85e978abd410a458286e0b23157b-778x1440.png>)

Vercel has [built-in storage integrations](https://vercel.com/marketplace) with a few different providers (like Supabase, Neon, and Redis) that we can use instead of going through the trouble of setting up our own [database](https://technically.dev/universe/database). Clicking on any of them takes you through a flow to create an account and then configure the data:

![Supabase account creation screen](<media/889e21b095054a4e0b0d17c80507f0d657e89b95-1646x1084.png>)

Once you finish creating the database, you get redirected back to v0 and the model prompts you for what you want to do next (in our case, create that subscribers table).

![V0 confirmation of Supabase integration with next steps](<media/2ddd596e361f561da2cb0323ff96efd5e032d56e-778x1400.png>)

With v0 [integrations](https://technically.dev/universe/integration) like this, even app backends are easy to deal with.

### Customizing v0

You can customize v0 to better match whatever project you’re working on. First, v0 lets you use “sources” (basically, your own data) that you want the model to reference and pull from when generating code. You could include documentation for your app, visual references, even existing code that you want v0 to model things after.

![V0 sources panel for adding reference materials](<media/936828a76bd3b424b2a92b97bc3ceda8796b4665-980x442.png>)

You can also mess with the instructions that the model gets. You can tell the model to only use specific libraries and frameworks, always use the color blue, avoid certain [UI](https://technically.dev/universe/ui) patterns (like no scroll animations, please), or even just default to specific styles.

![V0 instructions input field for customizing model behavior](<media/2fa7e3673930572c12d66633159cdd254b7f3833-986x394.png>)

### Working with your team

v0 has a bunch of slick collaboration features so you can work on these apps with the rest of your team. You can share a project with a team member (or anyone), including all of your chat history with v0 so they can see how you got to where you are:

![V0 sharing options dialog showing privacy settings](<media/6615ac24d10a3167313ec24c858e55a86faa124c-1106x704.png>)

You can also use this handy “fork” button to make a copy of a teammate’s project and riff on it without editing their original work:

![V0 fork button in the interface header](<media/6f46fa6e726acfaad2b1080e40ed5291a02cf3c5-1150x964.png>)

All of the code here is [version controlled](https://technically.dev/universe/version-control), and soon (release in 2 weeks) you’ll be able to connect it to [a GitHub repo](https://technically.dev/posts/whats-version-control-and-github) so it fits into the version control flow of the rest of your team’s work.

### v0 community

![V0 community page showing various user-created projects](<media/1029f5ca9efa9806e7290ceb0d06203e6118e551-2048x1164.png>)

v0 has a community section, where users can upload their own apps. Internal Vercel sources tell me that 1.3M people have used v0 so far, so there’s a lot to choose from. You can fork any app and turn it into your own, plus see an actual deployed version and interact with it:

![Financial dashboard example from V0 community](<media/6fbf493715e9e2733f5a307a1aff8ba7283c17db-2048x1181.png>)

### Other very serious projects v0 can do

All generated by v0:

![Kramerica Industries landing page created with V0](<media/9dc71a9d65ae1f5cd3ed803b3383fe0e566b2a5b-2048x1393.png>)

![Luigi-themed hobbit adventure tour page created with V0](<media/2aaf9c56ffb78b30d69585fd2479a8d0e2d43a2a-2048x794.png>)

I am not sure why the model picked this photo of Luigi but hey.

## Using v0 yourself

You can [start with v0 for free](https://v0.dev/pricing) with messaging limits and up to 5 projects. Everything works nicer if you already have a Vercel account that you can integrate and deploy projects to. Check out some projects from [the community](https://v0.dev/chat/community), and get…imagining?
