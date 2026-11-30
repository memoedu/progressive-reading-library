# How are companies using AI?

Enough surveys and corporate hand-waving. Let's answer the question by looking at usage data from an AI compute provider.

## How are companies using AI?

People love to talk about their pets, the weather, a recent vacation. But there’s one thing that people _love_ to talk about even more: what they’re using AI for.

-   I used [ChatGPT](https://technically.dev/universe/chatgpt) to build me a workout plan
-   I vibe coded a NYT cooking inspired recipe generator
-   I had AI write me a song about the Python 3.14 release notes

It’s not just people using AI anymore; corporations want to vibe code a ~recipe app~ customer support platform too. According to Menlo Ventures’s “2025: The State of Generative AI in Enterprise”, AI spend in 2025 was [$37 billion](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/), up 3.2x from the year before. $18 billion of that spend was on something called **AI [infrastructure](https://technically.dev/universe/infrastructure).**

### AI infrastructure spend

I happen to work at one of these providers called Modal. Thankfully, we can go deep with our data in a way you can’t with an industry report:

-   Actual (not self-reported) spend over time at the company level
-   We can infer detailed use cases from customer conversations and sales notes

In the spirit of [not letting AI replace me](https://read.technically.dev/p/ai-will-replace-you-at-your-job-if), I went through each one of our top 100 or so customers and bucketed them into one of the following use cases:

-   **[LLM](https://technically.dev/universe/llm) [inference](https://technically.dev/ai-reference/inference)**: running custom or open-source LLMs to build chatbots, document parsing, or low-latency code generation
-   **Computational biology:** predicting molecular structures or protein folding (thus concludes all the comp bio buzzwords in my arsenal tyvm)
-   **Audio inference**: transcription, text-to-speech, generative music
-   **Image / video inference**: running custom or [open source](https://technically.dev/universe/open-source) models to generate ghibli images of yourself and things like that
-   **Coding agents**: vibe-coding apps and tools

This methodology requires human judgment and isn’t perfect. It doesn’t take into account customers with multiple use cases. I’ve also taken some liberty in excluding some outlier customers that skew the data in an unhelpful way. Here's what I learned...

## Coding agents are (apparently) properly rated

Menlo’s report describes coding as AI’s first “killer use case”, and we’d have to agree. We’re seeing the fastest spend growth among coding agent companies like Cognition and [Lovable](https://www.linkedin.com/posts/fabian-hedin-2377b0144_lovable-is-running-30k-sandboxes-concurrently-activity-7414406842652782593-xb-T?utm_source=share&utm_medium=member_desktop&rcm=ACoAACXQE34BFT1HXpLThcz0iY5M2zwGh9UX8BE).

We’re also seeing other customers use the same technology that powers coding agents ([sandboxes](https://modal.com/docs/guide/sandboxes)) in new use cases like reinforcement learning. We expect this category to continue to grow.

## LLM inference is increasingly self-hosted

At Modal, we think of LLM inference as [three different types of workloads](https://modal.com/llm-almanac/workloads):

-   **Offline** - batch, analytical processing, asynchronous
-   **Online** \- interactive, low-latency, synchronous
-   **Semi-online** \- mix of the above two

Choosing OpenAI or another closed source provider is like choosing a Toyota Camry; a middle-of-the-road option where you may not want to think too hard about mpg or top speed or acceleration. You just want to get the job done reasonably well.

But if you’re building a business, customizing performance of your offline / online / semi-online workload matters more and more. These companies might choose the “OS stack”: pairing an open-source like Qwen with an open-source inference engine like vLLM that gives them that level of customization.

As you can see above, the spend we’re seeing from LLM inference companies using the OS stack has skyrocketed over the last 6 months. Reducto is solving the [PDF extraction problem](https://modal.com/blog/reducto-case-study) at scale (they [parsed the Epstein files](https://www.linkedin.com/posts/aditabraham_in-the-last-3-days-millions-of-people-activity-7409349225618128896-bCxy)). Decagon is using [online, low-latency voice chat](https://modal.com/blog/decagon-case-study) in their core AI customer service product.

## Science is still alive

The US may not be a [measles-free country](https://www.bbc.com/news/articles/clyezjke80jo) for long, but computational biology startups aren’t discouraged. A small, but steadily growing share of our spend is towards science use cases like [drug discovery](https://modal.com/blog/seamless-computational-bio-at-chai-discovery). And to think that all this time, I thought running reproducible experiments was only relevant in e-commerce (that’s what you get when you spend 10 years as a data scientist in tech).

## B2B is so back (even though it never left)

Even though Modal has thousands of paying customers, we are but a small slice of the AI infrastructure pie. Still, slicing spend by the categories above can give us a uniquely detailed view into how some of the fastest growing AI companies are spending that sweet sweet AI money.

Overall, the AI market has matured. It’s moved from generating AI spongebob memes to writing [30% of a $32 billion dollar company's code](https://builders.ramp.com/post/why-we-built-our-background-agent). If 2025 was AI’s experimental college phase, 2026 will be the year it’s going to start looking for jobs. Something tells me it’s going to ace the interview.
