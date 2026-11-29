# Project: Landing Page

[原课页](https://www.theodinproject.com/lessons/foundations-landing-page)

### [Introduction](https://www.theodinproject.com/lessons/foundations-landing-page#introduction)

在这个 project 中，你将根据我们为你提供的 design，creating 一个完整的 web page。如果你一直跟着学，应该已经具备完成它所需的 skills，但这可能并不容易！

我们提供给你的 design 是完整 website 的一张 image，下面的 assignment section 中还有关于 fonts 和 colors 的详细信息。

请_不要_害怕 use Google，或回头查阅之前的 lessons 来查找信息。**在现实中，professional developers 会_不断地_ use Google，查询他们已经做了多年的事情。**现在并不要求你记住所有内容，所以不用担心。此外，还有一些小细节，你可能尚未在我们的 lessons 中遇到过。_这是有意为之的。_这些细节都很小，也很容易被 searched（例如 Google `css rounded corners`）。

尽可能让你的 project 接近 design，但不用担心是否达到 pixel-perfect。不要拿出尺子，也不要 count pixels 来 find 各个 sections 之间的 exact margins。这个 assignment 的目的是 create 一些东西 from scratch，并让各个 elements 大致处于 right position relative to 其余部分。即使 design 实际上是 `margin: 48px`，你却 use `margin: 24px`，也没有关系。

_最后_，你可以随意在这个 design 中 substitute 你自己的 content。这张 image 中有一些无意义的 dummy content，但如果你想虚构一家企业并 personalize 这个 page，请随意！在 placeholders 中 Insert 实际的 images，也可以随意摆弄一下 colors 和 fonts。

#### [关于 web 上 images 的一则 note](https://www.theodinproject.com/lessons/foundations-landing-page#a-note-about-images-on-the-web)

你并没有 legal right 去 use 你在 web 上 find 的任意 image。有许多 free 的 images 可以被 found，但要确保你 use 的 image 确实可以供你 free 地 use，也要确保在你的 project 中 credit 这张 image 的 creator。一种简单的 give credit 方式，是在你的 repository 中的 README file 里 put 这位 creator 的 name 和 contact info。

一些适合在 web 上 find free-to-use images 的地方包括 [Pexels](https://www.pexels.com/)、[Pixabay](https://pixabay.com/) 和 [Unsplash](https://unsplash.com/)。

### [Setting up 你的 project 的 GitHub repository](https://www.theodinproject.com/lessons/foundations-landing-page#setting-up-your-projects-github-repository)

就像我们在 Recipes project 中做过的那样，在开始这个 project 之前，先 set up 一个 git repository。今后，Git 和 GitHub 将充当你的 portfolio，所以你需要在里面 keep 所有内容！如果你需要回顾如何 set 它 up，可以回头看看 [Recipes project](https://www.theodinproject.com/lessons/foundations-recipes)。

### [Assignment](https://www.theodinproject.com/lessons/foundations-landing-page#assignment)

别忘了尽早 & 经常 commit！你可以 [reference 这个 Commit Message lesson](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/commit-messages)！

1.  [Download 完整的 design image](https://cdn.statically.io/gh/TheOdinProject/curriculum/81a5d553f4073e593d23a6ab00d50eef8620796d/foundations/html_css/project/imgs/01.png) 并看看你将 creating 的内容。以下是一些 fonts、colors 和 sizes（你也可以随意 use 你自己的）：
    *   Font: `Roboto` (如果你还没有它，就需要 download 和 install 这个 font)
    *   Dark background color (header, hero section 和 footer): `#1F2937`
    *   Logo text:
        *   Font size: `24px`
        *   Color: `#F9FAF8`
    *   Hero section main text（“这个 website 很棒”）：
        *   Font size: `48px`
        *   Color: `#F9FAF8`
        *   Weight: `900`
    *   Hero secondary text（“这个 website 有一些 subtext…”）和 header links：
        *   Font size: `18px`
        *   Color: `#E5E7EB`
    *   Button 和“Call to action”的 background color: `#3882F6`
    *   Information heading:
        *   Font size: `36px`
        *   Color: `#1F2937`
        *   Weight: `900`
    *   Quote:
        *   Background color: `#E5E7EB`
        *   Font size: `36px`
        *   Color: `#1F2937`
        *   Weight: `300`
        *   Font style: `italic`
2.  处理这样的 project 有很多方法，面对一个 blank HTML document 却不知道从哪里开始，可能会让人不知所措。我们的建议是：一次处理一个 section。你正在 creating 的 website 有 4 个 main sections (还有一个 footer)，所以先选一个，把它做好，再继续下一个。从顶部开始始终是个稳妥的计划。
3.  对于你正在处理的 section，先 getting 所有 content onto 这个 page，再开始 style 它。换句话说，先 do HTML，_然后_ do CSS。开始 styling 后，你可能得回到 HTML，但从一开始就来回切换会花更多时间，也可能让你更加沮丧。(Note：你不需要 use more than 一个 stylesheet。只 Using 一个 CSS file 对这个 project 就足够了)。
4.  这个 page 上的许多 elements 都非常 similar to 你在我们的 flexbox exercises 中见过的东西……如果需要温习，随时可以回去看看。
5.  你**不**需要 make 这个 project responsive。这意味着你不必 adjust 你的 design 来适应不同的 screen sizes、zoom levels 或 mobile devices。目前，只需专注于让它在普通的 computer screen 上看起来好看。之后你会学习如何 handle 不同的 screen sizes。
6.  完成后，别忘了 push 它到 GitHub！

#### [在 web 上 Viewing 你的 project](https://www.theodinproject.com/lessons/foundations-landing-page#viewing-your-project-on-the-web)

为了与他人 share 你的 website，你需要**使用 GitHub Pages 来 deploy 它**。这个 process 的完整 instructions 可以在 [Recipes project](https://www.theodinproject.com/lessons/foundations-recipes#viewing-your-project-on-the-web) lesson 中找到。
