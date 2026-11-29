# Project: Recipes

[原课页](https://www.theodinproject.com/lessons/foundations-recipes)

### [Introduction](https://www.theodinproject.com/lessons/foundations-recipes#introduction)

是时候练习你已掌握的所有 HTML knowledge 了。在这个 project 中，你将 build 一个 basic recipe website。

这个 website 将 consist of 一个 main index page，其中会有 links to 几个 recipes。完成时，这个 website 看起来不会很漂亮，但要记住，这个 project 的目的是提升你的 HTML chops；我们以后会重新回顾这个 project，用 CSS 来 style 它 up。

### [Setting up 你的 project 的 GitHub repository](https://www.theodinproject.com/lessons/foundations-recipes#setting-up-your-projects-github-repository)

正如 [Introduction to Git lesson](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/introduction-to-git) 中提到的，你应当像对待一个 portfolio 一样 organize 你的所有 projects，并 link 它们到 GitHub，让其他人能看到它。

#### [在 GitHub 上 creating files 时要小心](https://www.theodinproject.com/lessons/foundations-recipes#be-careful-about-creating-files-on-github)

GitHub 允许我们在它的 site 上 make changes directly。如果你在已经 cloned 这个 repository 到你的 machine 之后这样做，就会导致你的 local code 处于一个 version behind 这个 remote 的状态，在你 push 你的成果时带来额外的困难。大多数时候，你都应当 creating files locally。

随着你在这个 course 中不断学习，你会学到如何处理这些情况，但目前，重要的是仔细遵循说明，让过程保持简单。

如果你不知道如何 set up 一个 repository，请先按照 [Git Basics](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/git-basics) 中的说明步骤 1 和 2 学习，再继续以下步骤：

1.  在 GitHub.com 上为这个 project Create 一个新的 repo，并 call 它 `odin-recipes`。
    
2.  Clone 那个 repository 到你的 local machine，放在你之前在 Git Basics lesson 中 created 的 `repos` folder 内。这个 command 应当像 `git clone git@github.com:username/odin-recipes.git` 这样 (use SSH)。
    
3.  现在，`cd` 到此时位于你的 local machine 上的 `odin-recipes` project directory。
    
4.  Set up 你的 `README.md` file，并写一段简短的 introduction，说明当前 project 是什么，以及完成它后你将展示哪些 skills。(你也可以在 project 结束时把这作为一次 self-reflection，这是回顾所学内容的好方法。)
    

如果你遇到困难：

*   所有 Git commands 都需要在你的 project 的 folder 内 run (你是不是忘了 `cd` 到 `odin-recipes` folder 里？)。
    
*   确保你遵循了如何 [create 一个 SSH key](https://www.theodinproject.com/lessons/foundations-setting-up-git#step-2-configure-git-and-github:~:text=Step%202.3%3A%20Create%20an%20SSH%20key) 的步骤，以便用 SSH 从 GitHub clone。
    
*   请参阅 [Git Basics lesson](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/git-basics) 中的 workflow。
    

#### [关于何时 commit 的提示](https://www.theodinproject.com/lessons/foundations-recipes#tips-on-when-to-commit)

别忘了我们在 [Commit Messages lesson](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/commit-messages) 中讲过的所有内容！

当你在 building 你的 project 时，你可能最终会先进行几个 `git add` + `git commit` cycles，然后才准备好用 `git push origin main` 来 push 它 up 到 GitHub。

在 writing code 时，尽早且经常 commit 被认为是 best practice。每当 code 中有了有意义的 change，就进行 Commit。这会 create 一条记录你进展的 timeline，并表明你完成的 code 并不是凭空出现的。

在你 entered `git push origin main` 之后，switch over 到你的 browser，并 open 你在 GitHub 上的 repository。你现在应该能看到你刚刚 pushed 的所有 files。

好了，Git 暂时就讲到这里 – 该真正开始 build 东西了！

### [关于在完成自己的 project code 之前查看他人已完成的 project code 的警告](https://www.theodinproject.com/lessons/foundations-recipes#warning-about-looking-at-other-peoples-finished-project-code-before-you-have-completed-your-own)

不过，在继续之前：我们所有的 projects 底部都有一个“Student Solutions” section，供大家 post 自己完成的 code 和这些 projects 的 live websites。这里的内容既供你与你完成的 code 进行 compare，也让你看看其他人为自己的 project code 和 designs 选择了哪些做法。

我们知道，当你遇到困难或不知道从哪里开始时，可能会很想查看 solutions，但**不要**这样做！原因如下：

*   所有已 submitted 的 projects 都是_其他学习者的_ solutions。这意味着它们是由其他同样还在学习的人 written 的，不一定能代表“best practice”或 high quality code。
*   查看 solutions 会剥夺你 develop 自己的 problem solving 和 researching skills 的机会。在现实世界中，并不总有“solutions”可供你查看，你必须自己想出来。
*   实现相同最终结果的方法有很多种 - 并不存在“一种方法适用于所有情况”的说法。
*   一个 analogy：“通过查看已完成的 code 来学习如何 code，就像通过查看烤好的披萨来学习如何制作披萨面团。” 其中涉及的内容，比你只看到最终成品、却没看到产生它的过程时所想的要多得多。

完成自己的 project 之后，你可以随意查看其他 solutions，了解完成这个 project 的其他方法。

**不要偷看。来我们的 [Discord server 寻求帮助吧！](https://discord.com/channels/505093832157691914/516751477306294273) _（你需要先[join 这个 Discord server](https://discord.gg/fbFCkYabZB)，才能看到这个 channel）。_**

### [Assignment](https://www.theodinproject.com/lessons/foundations-recipes#assignment)

#### [Iteration 1: initial structure](https://www.theodinproject.com/lessons/foundations-recipes#iteration-1-initial-structure)

1.  在 `odin-recipes` directory 内，create 一个 `index.html` file。
2.  用通常的 boilerplate HTML 来 Fill 它 out，并在 body 中 add 一个 `h1` heading “Odin Recipes”。

#### [Iteration 2: recipe page](https://www.theodinproject.com/lessons/foundations-recipes#iteration-2-recipe-page)

1.  在 `odin-recipes` directory 内 Create 一个新的 directory，并 name 它为 `recipes`。
2.  在 `recipes` directory 内 Create 一个新的 HTML file，并根据它将 contain 的 recipe 为它 name。例如 `lasagna.html`。你可以使用你最喜欢的菜的名字，或者，如果需要一些灵感，你可以在 [Allrecipes](https://www.allrecipes.com/) 找到一个可用的 recipe。务必 include 通常的 boilerplate HTML。这个 boilerplate code 应该存在于你 create 的每个 `.html` file 中。
3.  目前，只需 include 一个 `h1` heading，以 recipe 的 name 作为它的 content。
4.  回到 `index.html` file，add 一个到你刚 created 的 recipe page 的 link。Example：在 `<h1>Odin Recipes</h1>` heading 下方，像这样 write out 这个 link：`<a href="recipes/recipename.html">Recipe Title</a>`。这个 link 的 text 应该仍然是 recipe name。
5.  在你的 recipe page 上**Add 一个 link back to index page**，以便更容易地进行 navigation。你可以在你的 recipe page 的 top 或 bottom place 这个 link（例如，`lasagna.html`）。这里有一个 example：
    
    ```html
    <a href="../index.html">Home</a>
    ```
    
    这让 users 可以在 viewing 这个 recipe 后 quickly return to home page。
    

#### [Iteration 3: recipe page content](https://www.theodinproject.com/lessons/foundations-recipes#iteration-3-recipe-page-content)

你的新 recipe page 应该有以下 content：

1.  你之前 added 的 `h1` heading 下方的一张 finished dish 的 free image。
    
2.  在 image 下方，它应该有一个 appropriately sized 的 “Description” heading，followed by 一两个 describing 这个 recipe 的 paragraph。
    
3.  在 description 下方，add 一个 “Ingredients” heading，followed by 一个包含这个 recipe 所需 ingredients 的 **unordered list**。
    
4.  最后，在 ingredients list 下方，add 一个 “Steps” heading，followed by 一个包含 making 这道 dish 所需 steps 的 **ordered list**。
    

#### [Iteration 4: add 更多 recipes](https://www.theodinproject.com/lessons/foundations-recipes#iteration-4-add-more-recipes)

1.  再 Create 两个 recipe pages。确保它们与你的第一个 recipe page 有 exact same layout。
2.  别忘了在 index page 上 link to 这些新 recipes。另外，考虑把所有 links 放在一个 unordered list 中，这样它们就不会全都在同一个 line 上。

Example：

```html
 <ul>
    <li><a href="recipes/yourrecipe.html">Recipe Title 1</a></li>
    <li><a href="recipes/yourrecipe.html">Recipe Title 2</a></li>
    <li><a href="recipes/yourrecipe.html">Recipe Title 3</a></li>
  </ul>
```

你的 links 不会很 flashy，但现在，只需专注于 building 它们 out。

### [在 web 上 Viewing 你的 project](https://www.theodinproject.com/lessons/foundations-recipes#viewing-your-project-on-the-web)

如果你想向别人展示你的成果（这个 project），或者在下方 submit 一个 solution，你就需要 publish 你的 site，让别人可以从 web access 它，而不只是在你的 local machine 上。好消息是，如果你的 project 已经在 GitHub 上（如上所述），那么这样做很简单。

GitHub 允许你从一个 GitHub repository publish web projects directly。这样做之后，你就可以从 `your-github-username.github.io/your-github-repo-name` access 你的 project。

#### [从 public 和 private repositories 进行 Publishing](https://www.theodinproject.com/lessons/foundations-recipes#publishing-from-public-and-private-repositories)

你可以使用一个 free GitHub account，从 public repositories publish web projects。要从一个 private repository publish，你需要一个 paid GitHub account。

有几种方法可以做到这一点，但最简单的是这样：

1.  确保你的主要 HTML file 是 named `index.html` 的，**并且**位于你的 repository 的 root (top-level) directory 中。
2.  前往 web 上你的 GitHub repo，并 click 下方 screenshot 中所示的 **Settings** button。 [![Screenshot pointing to the Settings located in an example repository](../raw/media/1c6929707030528759ee48483388179e6b8309ec9731f34eaa057d53aafd81f7.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/90b1a362af0bb8635af9593cd8911c9aefb68569/foundations/html_css/html-foundations/imgs/01.png)
3.  请在左侧的 side bar 上 Click on **Pages**。
4.  请 Change 这个 **Branch**，从 _none_ 到 _main branch_，并 click **Save**。
5.  这可能需要几分钟（GitHub website 说最多需要 10，但我们见过耗时长达一小时的情况。不要向你的 project add “theme”，否则你可能会遇到 git conflicts，请耐心等待。）不过，你的 project 应该能通过 web 从 `your-github-username.github.io/your-github-repo-name` accessible（当然，需要在 link 中 substituting 你自己的具体信息）。
6.  如果你的 project 在 1 小时后仍未 publish，请确保你的 repository 的 root 中有一个叫作 `index.html` 的 file，并且所有 settings 都已经正确地 set。 前往 GitHub 上你的 repo 并 click on Actions，如果没有 entries，就返回 settings，change 这个 **Branch**，从 _main branch_ 到 _none_，并 click **Save**，然后再 change 这个 **Branch**，从 _none_ 到 _main branch_，并 click **Save**。

### [Community submissions](https://www.theodinproject.com/lessons/foundations-recipes#community-submissions)

#### [许多 community submissions 会有 styling](https://www.theodinproject.com/lessons/foundations-recipes#many-community-submissions-will-have-styling)

在以后的 lessons 中，你将 learn CSS，并向这个 project add styling。在 viewing community submissions 时，你会注意到其中许多已经 added 这种 styling。

在 viewing community solutions 时（在你 completed 你的 project 之后），请记住以下几点：

*   Learners 经常 revisit 以前的 projects，以便为他们的 portfolios improve 它们
*   有些人在 start 这个 curriculum 时，就已经有 programming experience
*   Project requirements 有时会随着时间 change

**请专注于 meeting 这些 project requirements，而不是拿自己和他人比较。** Community submissions 有助于了解不同的 approaches，但它们并不代表你的 project 在这个阶段“应该”是什么样子。

这也适用于以后的 projects。想了解更多信息，请阅读[“Learning Code”，出自“成为 TOP 成功故事”](https://dev.to/theodinproject/learning-code-f56)。
