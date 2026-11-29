# Introduction to Git

[原课页](https://www.theodinproject.com/lessons/foundations-introduction-to-git)

### [Introduction](https://www.theodinproject.com/lessons/foundations-introduction-to-git#introduction)

Git 就像你的 files 和 directories 的一个非常**强大的 save button** (正式来说，它是一个“version control system”)。在这节 lesson 中，我们将简要探讨 Git 的历史、它是什么以及它有什么用，然后在下一节 lesson 中介绍 using Git 的基本 workflow (在整个 curriculum 期间以及之后，你都会逐渐与它成为好朋友)。

接下来，我们假定你已经按照我们的 [Setting Up Git](https://www.theodinproject.com/lessons/foundations-setting-up-git) lesson 来 install Git 并 set up SSH。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-introduction-to-git#lesson-overview)

这个 section 包含你将在这节 lesson 中学习的 topics 的总体 overview。

*   Git 和 GitHub 是什么，以及它们彼此如何 differ。
*   Git 和一个 text editor 在它们“save”的内容方面的 differences。
*   为什么 Git 对 individual developers 和 teams 都有用。

### [Version control](https://www.theodinproject.com/lessons/foundations-introduction-to-git#version-control)

text editor 中的一次 _save_ records 一个 document 中的所有 words，形式是一个 single file。你始终只能得到这个 file 的一份 record，例如 `essay.doc`，除非你 make duplicate copies，例如 `essay-draft1.doc`、`essay-draft2.doc` 和 `essay-final.doc` (这既难以记得去做，也难以 keep track of)。

不过，Git 中的一次“save”(称为一次“commit”) records 那一时刻的 files 和 folders 的一个 snapshot。同时，Git keeps 每个 snapshot 的一份 historical record。这个 feature 带来了巨大的改变。作为一名 individual developer，Git 让你能够 review 你的 project 如何 grows，并轻松 look at 或 restore 过去的 file states。一旦 connected to 一个 network，Git 就允许你 push 你的 project 到一个 remote storage facility，例如 GitHub (或其他替代选择，例如 Bitbucket、Beanstalk 或 GitLab)，就像“saving to the cloud”一样。这当然有助于 sharing，以及 collaborating with 其他 developers。

#### [Git remote platform support](https://www.theodinproject.com/lessons/foundations-introduction-to-git#git-remote-platform-support)

The Odin Project uses GitHub 来进行 remote storage。我们将无法 support GitLab 或 Bitbucket 这类替代方案的 use，无论是提供替代 instructions，还是 troubleshooting problems。

### [Git vs GitHub](https://www.theodinproject.com/lessons/foundations-introduction-to-git#git-vs-github)

Git works 在你的 _local_ machine 上，而 GitHub 是 web 上的一个 _remote_ storage facility，供你的所有 coding projects 使用。这意味着，通过学习 Git，你将能在 GitHub 上展示你的 portfolio！这非常重要，因为几乎所有 software development companies 都认为，using Git 这样的 version control system 是现代 web developers 的一项**必备 skill**。拥有一个 GitHub portfolio，将能向未来潜在的 employers 证明你的能力。

Git 和 GitHub work together。总体思路是，你在自己的 local machine 上工作，using Git 来 manage 你的“saves”，然后通过“pushing”到 GitHub 来 store 内容 remotely。如果有需要，你可以从 GitHub“pull”，以 download 并 sync 你的 local machine 与那个 remote。这对 collaborative work 尤其有价值，能让每个人都与来自各处的 changes stay in sync。大家还可以在 GitHub 上 review work，并 manage 来自不同地方的 changes 如何 come together。

现在，让我们进一步了解 Git 是什么，以及它为什么如此强大！

### [Assignment](https://www.theodinproject.com/lessons/foundations-introduction-to-git#assignment)

1.  阅读 [Pro Git 的 Getting Started section](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control) 中从 1.1 到 1.3 的 chapters，了解 local、centralized 和 distributed version control systems 之间的 differences。
2.  观看 [用 2 minutes 讲解“Git 是什么？”](https://www.youtube.com/watch?v=2ReR1YJrNOM) - 一个介绍 Git 是什么，以及它如何 improve 一个 individual 和一个 team of developers 的 workflow 的 video。
3.  看看 [The Odin Project’s `curriculum` repository on GitHub](https://github.com/TheOdinProject/curriculum)。所有 lessons 都 stored 在这里，proposals 也在这里被 discussed，updates 在这里被 reviewed 和 merged！浏览时，看看[我们所有的 curriculum contributors](https://github.com/TheOdinProject/curriculum/graphs/contributors?all=1)，以体会 Git 如何 records 所有 collaborative efforts，以及 GitHub 如何 visually represents 这些。
