# Commit Messages

[原课页](https://www.theodinproject.com/lessons/foundations-commit-messages)

### [Introduction](https://www.theodinproject.com/lessons/foundations-commit-messages#introduction)

本课将解释 good commit messages 的重要性、如何 write 它们、何时 commit，以及为什么拥有 good commits 的 history 如此重要！我们现在学习这些，是因为你即将开始你的第一个 project，你将有机会在其中 use Git，作为你的 workflow 的一部分。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-commit-messages#lesson-overview)

本节包含你将在本课学习的主题的总体 overview。

*   如何 write 一条 meaningful commit message。
*   为什么 meaningful commit messages 很重要。
*   何时 commit。

### [commit messages 真的如此重要，值得专门用一课来讲吗？](https://www.theodinproject.com/lessons/foundations-commit-messages#are-commit-messages-so-important-they-deserve-their-own-lesson)

是的！让我们简要列出几个原因：

*   当你求职时，雇主会浏览你在 GitHub 上的 projects，也会浏览你的 commit history。作为一名 novice developer，拥有 good commits 会帮助你脱颖而出。
    
*   拥有 good commit message history，能让你（或其他正在你的 code 上工作的 developers）迅速看出 made 了哪些 changes，以及为什么。这在 code 中发现需要被 fixed 的 bug 时很有用！
    
*   如果你暂时离开某个正在做的 project，过了一段时间又回来，拥有 good commit message history 也会很有帮助。你很可能记不起最初 writing out 这些 code 时的思路和 made 的 changes。
    

### [Bad vs. good commits](https://www.theodinproject.com/lessons/foundations-commit-messages#bad-vs-good-commits)

说到 writing commits，知道如何 effectively write 它们至关重要。下面是一条 bad commit message 的示例：

```text
fix a bug
```

尽管它 describes 了你做过什么，这条 message 还是太 vague，令你团队中的其他 developers 感到困惑。一条 good commit message 会 explain 你的 changes 背后的**为什么**。换句话说，一条 commit message describes 你的 changes solve 什么 problem，以及它如何 solves 它们。

Effective commits consist of 两个 separate parts：一个 subject，以及一个 body：

#### [Subject](https://www.theodinproject.com/lessons/foundations-commit-messages#subject)

对你在这个 project 中 made 的 change 的 brief summary。

```text
This is the change I made to the codebase
```

#### [Commit subject character limit](https://www.theodinproject.com/lessons/foundations-commit-messages#commit-subject-character-limit)

GitHub 有一个 72-character limit，因此我们建议 keeping 你的 commits 的 subjects within 这个数量。

#### [Body](https://www.theodinproject.com/lessons/foundations-commit-messages#body)

对你所做内容的 concise 但 clear 的 description。

```text
Describe the problem your commit solves and how.
```

既然我们已经学到了 creating 一个好的 commit message 的秘诀，就来试着 fix 之前的那个 commit message：

```git
Add missing link and alt text to the company's logo

Screen readers won't read the images to users with disabilities without this information.
```

啊，这样好多了！:) 现在，developers 可以更好地理解这个 commit message，因为它做到了以下几点：

*   Provides 一个 subject，它 specifies 你的 code 的 action（例如，“为公司的 logo Add missing link 和 alt text”）。
*   Contains 一个 body，它 provides 一个 concise 但 clear 的 description，说明这个 commit 为什么需要被 made（例如，“没有这些 information，Screen readers 就不会向 users with disabilities read 这些 images。”）。
*   用一个 new/blank line 来 Separates 这个 subject 与这个 body。这是我们强烈建议遵循的一项 best practice。它让其他 developers 更容易 read commit messages。

一些 developers 团队可能对采用特定 formats 的 commit messages 有自己的 convention。不过，他们仍然 follow 本课 outlined 的相同 principles。

### [如何在 message 中带有 subject 和 body 来 commit](https://www.theodinproject.com/lessons/foundations-commit-messages#how-to-commit-with-a-subject-and-body-in-the-message)

到目前为止，你一直被告知使用 `git commit -m <message>` 来 commit。要在 message 中带有 subject 和 body 来 make 一个 commit，最简单的方法是 type `git commit`，不带 `-m` flag 和 message argument。

如果你之前已[set Visual Studio Code 为 Git editor](https://www.theodinproject.com/lessons/foundations-git-basics#changing-the-git-commit-message-editor)，这样做会 open 一个新的 Visual Studio Code tab。你可以 remove 任何 comments，并 enter 你的 multi-line messages。当你 save 并 close 这个 tab 时，你的 commit 就会被 created。

### [何时 commit](https://www.theodinproject.com/lessons/foundations-commit-messages#when-to-commit)

理解一个 commit 的好方法，是将它看作你的 code 在这个 commit 被 made 时的一个“snapshot”。你的 code 截至那个时刻的那个 version 会被 saved，供你 revert back to 或 look back at。

在 writing code 时，每当 code 中有一个 meaningful change 就 commit，被认为是 best practice。这会 create 一条记录你进展的 timeline，并表明你的 finished code 并非凭空出现。

换句话说，如果你正在处理的一段 code 能够如你所愿地 function，或你 fix 一个 typo，或 fix 一个 bug，就 make 一个 commit。随着经验积累，你会更清楚哪些内容应该被 committed！

总会有这样的时候：你正在做一个 project，终于让某个东西恰到好处地运作了（这会是一个适合 commit 的时机），然后也许在 30 seconds 到几 days 后，它就 breaks 了。你完全不知道自己 changed 了什么，一切_看起来_都一样，你也不记得 editing 过那一 line，但无奈，它不再如你所愿地 working 了。你可以 go back through 你的 commit history，或者 revert 你的 code 回到你最初让那部分 working 时 made 的上一个 commit，或者 go back 看看你的 code 在那个时刻是什么样子。

### [提示和要记住的事项](https://www.theodinproject.com/lessons/foundations-commit-messages#tips-and-things-to-remember)

*   Using VSCode 作为你的 text editor（你应该已经在 Git Basics 部分 set 它 up）会让你轻松 make multi-line commit messages，轻松 see 每一 line 的 character length，并让你能够 use [VSCode spell check extensions](https://marketplace.visualstudio.com/items?itemName=streetsidesoftware.code-spell-checker)，以确保你的 spelling 是 correct。
*   Use 一种 active voice：“Fix card generator”。
*   Avoid using vague commit messages，例如“saved”或“updated”。
*   尽早并经常 Commit!

### [Assignment](https://www.theodinproject.com/lessons/foundations-commit-messages#assignment)

1.  这篇文章，[如何 Write 一条 Git Commit Message](https://cbea.ms/git-commit)，涵盖了如何 write 好的 commit messages 的所有主要方面。整篇文章都很棒，内容丰富，但文章的核心是“一条出色的 commit message 的七条 rules。”
