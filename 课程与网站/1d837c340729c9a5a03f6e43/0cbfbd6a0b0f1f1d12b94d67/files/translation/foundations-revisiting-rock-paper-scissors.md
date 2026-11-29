# Revisiting Rock Paper Scissors

[原课页](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors)

### [Introduction](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors#introduction)

既然我们已经可以 manipulate 这个 DOM，就该重新回顾 [Rock Paper Scissors](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/rock-paper-scissors)，并为它 add 一个 UI 了。

在你开始对你的 Rock Paper Scissors project 进行 making changes 之前，你需要了解 Git 中一个叫作 **branching** 的概念，这样你就可以 make 你的 changes，而不必担心 breaking 你目前已有的成果。

Git 中的 Branches 允许你的 repository 同时 hold 你的 files 的多个 _alternate reality_ versions。其实（算是吧），自从你 made 你的第一个 commit，你就一直在 using branches，只是你可能还不知道！之前在 [setting up Git 那一课](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/setting-up-git)中，当你 ran `git config --global init.defaultBranch main` 时，你就在 setting 你的 repos 中所谓的 _default_ branch 的 name。default branch 就是我们对这样一个 branch 的称呼：当你在一个 project 上 make 你的第一个 commit 时，它就会被 created；在那个 command 中，我们按照目前的标准，将它的 name set 为 `main`。

就像树上的树枝一样（名称也由此而来），一个 project 的所有 branches 都 stem off of 一条“trunk”（即 `main` branch），或者 off of _其他_ branches。

当你在某个特定的 branch 上 make commits 时，那些 changes 只会 exist 于**那个** branch 上，你的所有其他 branches 都保持着你 branched off of 它们时的原样。

这意味着，你可以 keep 你的 `main` branch，让它只容纳你确定 working properly 的 finished features，并通过 using 我们称为 _feature branches_ 的 dedicated branches，来为你的 project add 每个 feature。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors#lesson-overview)

本节包含你将在本课学习的主题的总体 overview。

*   如何 create 一个新的 branch。
*   如何 merge branches。
*   branches 的 Best practices 和 use cases。

### [Using branches](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors#using-branches)

你可以通过 using command `git branch <branch_name>` 来 make 新的 branches。然后，你可以通过 using `git checkout <branch_name>` 来 change to 你的新 branch。你也可以通过在 `checkout` 中 using `-b` flag，以 `git checkout -b <branch_name>` 的形式，在单个 command 中 create 一个新 branch 并 change to 它。

通过 using `git branch` 且不带其他 arguments，你可以看到你当前的所有 branches。你当前所在的 branch 会被一个 asterisk 所 indicated。如果你想从其他任何 branch change back 到 `main`，可以通过 using `git checkout main` 来操作，就像 changing to 其他任何 branch 一样。

当你完成了 feature branch 上的工作，并准备好 bring 你在其上 made 的 commits to 你的 main branch 时，你就需要 perform 一个被称为 `merge` 的操作。

Merges 是通过 using command `git merge <branch_name>` 完成的，它会 take 你在 `branch_name` 中 committed 的 changes，并 add 它们 to 你当前所在的 branch。在下方的 diagram 中，你可以看到一个 `develop` branch 被 created、committed to，然后 merged to `main` 的例子。

---
title: Example of Git Branching
---
gitGraph
   commit id: "commit1"
   commit id: "commit2"
   branch develop
   checkout develop
   commit id: "commit1a"
   commit id: "commit2a"
   checkout main
   merge develop id: "merge to main"

有时，一个 file 中相同的 lines 已经被两个不同的 branches changed。当这种情况发生时，你尝试一起 merge 那些 branches，就会遇到 merge conflict。为了 finish merging 这些 branches，你必须先 resolve 这个 conflict，这将在以后的课程中讲解。

当你不再需要某个 branch 时，它可以被 deleted：如果这个 branch 已经 merged into `main`，就 using `git branch -d <branch_name>`；如果还没有，则用 `git branch -D <branch_name>`。用完 branches 后，你通常会想 delete 它们，否则它们会越积越多，让你在需要时更难 find 你要找的那个 branch。

### [Sharing code](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors#sharing-code)

branches 的另一个很好的 use case 是与他人 share 那些你可能根本不想 commit 到你的 main branch（或 feature branch）的 code。

例如：如果你正在开发的一个新 feature 中有一个你无法弄清楚的 bug，而且它导致你的 code break，你肯定不想 commit 那些 broken code，让它们留在你的 project 的“永久记录”中。你可以改为 create 一个新的 temporary branch，switch 到它，然后 commit 你的 code 到这个新的 branch。如果你接着 push 这个新的 temporary branch 到 GitHub，就可以与其他人分享它，他们或许能够帮助 solve 你的问题。在下面的 assignment 中，你会通过实际练习来学习 making 新的 branches。

### [Assignment](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors#assignment)

#### [热身](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors#warm-up)

1.  我们先来稍微练习一下 branching。Peter Cottle 制作的这个 [interactive Git branching visualizer](https://learngitbranching.js.org/) 非常棒。只需 Complete “Introduction Sequence” 中的 levels 1-3。

#### [为 Rock Paper Scissors Adding 一个 UI](https://www.theodinproject.com/lessons/foundations-revisiting-rock-paper-scissors#adding-a-ui-to-rock-paper-scissors)

1.  在你之前的 Rock Paper Scissors repo 中 Set up 一个新的 branch
    1.  由于我们要为自己的 Rock Paper Scissors game 进行 UI 的 making，请 make 一个新的 branch，并使用 command `git checkout -b rps-ui` 来 change 到它。
    2.  现在你正在 `rps-ui` branch 中 working，位置是 locally。不过，这个 branch 尚未在你的 remote repo 中 exist。如果你前往自己的 github repo 页面，就会看到你只有 1 个 branch，也就是 `main`。我们来使用 command `git push origin rps-ui`，push 这个新的 branch 到你的 remote repo。现在，你会在自己的 GitHub repository 中看到两个 branches！你可以使用下面 screenshot 中展示的 dropdown branch selector，在 GitHub 上 select 这个新的 branch。
        
        [![Dropdown menu of branches on GitHub](../raw/media/b80d78c1b14d4b0d5caf3ae9a48b5efb818aaacb2e5e25cf1c58c9ddf0600029.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/46c18d8445051e016b1e415fe0227a0fa33cc825/foundations/javascript_basics/revisiting_rock_paper_scissors/imgs/00.png)
        
    3.  确保你在 `rps-ui` branch 上。你可以使用 `git branch` command 来 check 这一点。你当前所在的 branch 旁边会有一个 (\*)asterisk。如果你因为某种原因处于另一个 branch，请使用 command `git checkout rps-ui` 来 change 到 `rps-ui`。现在，你已经准备好开发你的新 feature 了！Note：你可以 add files、commit 到这个 branch，以及 push changes 到你的 repo，就像在 main branch 上那样。一切都一样，唯一的区别是，当你 push 这些 changes 时，要使用 `git push origin rps-ui` 而不是 `git push origin main`，因为我们正在 pushing 到我们的新 branch。
2.  在我们的 UI 中，player 应该能够通过 clicking buttons 来 play 这个 game，而不是在 prompt 中 typing 自己的 answer。
    1.  目前，先 remove 那段 plays exactly five rounds 的 logic。
    2.  Create 三个 buttons，每种 selection 对应一个。为这些 buttons Add 一个 event listener，每当一个 button 被 clicked 时，它都会用正确的 `playerSelection` 来 call 你的 `playRound` function。（这一步你可以保留这些 `console.log`s）
    3.  Add 一个用于 displaying results 的 `div`，并 change 你所有的 `console.log`s 为 DOM methods。
    4.  Display 当前的 running score，并在一个 player reaches 5 points 时 announce 这个 game 的 winner。
    5.  你很可能需要 refactor（rework/rewrite）你原来的 code，才能让它为此 work。这没关系！Reworking 旧 code 是 programmer 生活中的一个重要部分。
3.  当你完成 UI 并确认一切都令人满意之后，在继续之前，确保你的所有 changes 都已通过 `git status` committed 到 `rps-ui` branch。
4.  现在我们来看看如何 merge 来自我们的 `rps-ui` branch 的 changes 回我们的 `main` branch。
    1.  通过这个 command `git checkout main`，Checkout 我们想要 merge INTO 的那个 branch，也就是 `main`。
    2.  现在，让我们用 `git merge rps-ui` 来 merge 我们的 `rps-ui` branch 到 `main`，也就是我们的 current branch。
    3.  如果一切顺利，我们的 `rps-ui` branch 现在就已经成功 merged with main 了！Use `git log`，你就会看到，你在自己的 feature branch 上 made 的所有 commits 都 on top of 你在 main branch 上 made 的那些 commits。现在进入我们的最后一步！
    4.  让我们通过 running `git push origin main` 来 push 我们的 `main` branch 到我们的 remote repo 。Go 到你的 GitHub repo，你就会看到，我们的 `main` branch 将包含你在 `rps-ui` branch 上 made 的所有 changes 和 commits。恭喜！你已经成功 pushed 你的第一个 feature 到你的 production branch 了！
    5.  既然我们所有的 code 都在 main branch 中，我们就确实不再需要我们的 `rps-ui` branch 了。让我们进行一些 cleanup，既 locally 进行，也在 remote repo 中进行。通过 `git branch -d rps-ui`，从我们的 local repo 中 Delete 这个 branch，并通过 `git push origin --delete rps-ui`，从 GitHub 上的 remote repo 中也 delete 它。恭喜，我们的 cleanup 全部完成了！
5.  务必在 GitHub Pages 上 publish 这个 project，并在 [project lesson](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/rock-paper-scissors) 中 add 一个 live preview link。
