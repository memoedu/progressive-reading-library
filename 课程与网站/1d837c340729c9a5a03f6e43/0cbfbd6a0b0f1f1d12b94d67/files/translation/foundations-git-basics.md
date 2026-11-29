# Git Basics

[原课页](https://www.theodinproject.com/lessons/foundations-git-basics)

### [Introduction](https://www.theodinproject.com/lessons/foundations-git-basics#introduction)

在这节课中，我们会介绍用于 manage 你的 projects 和 upload 你的成果到 GitHub 的常用 Git commands。我们把这些 commands 称为 **basic Git workflow**。当你 using Git 时，这些就是你在 70-80% 的时间里会 use 的 commands。如果你能学会这些，就已经在掌握 Git 的路上走过一半以上了！

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-git-basics#lesson-overview)

这一节包含你将在这节课中学习的主题的总体概述。

*   如何在 GitHub 上 create 一个 repository。
*   如何 get files 往返 GitHub。
*   如何为你的 code take “snapshots”。

### [Assignment](https://www.theodinproject.com/lessons/foundations-git-basics#assignment)

#### [开始之前！](https://www.theodinproject.com/lessons/foundations-git-basics#before-you-start)

*   GitHub 最近 updated 了它 names 这个 default branch 的方式。这意味着你需要确保自己正在 using git 的较新 version (2.28 或更新)。你可以通过 running 来 check 你的 version： `git --version`
*   如果你还没有这样做，请 set 你的 local default Git branch 为 `main`。你可以通过 running 来完成： `git config --global init.defaultBranch main`
*   有关从 `master` 到 `main` 的 change 的更多信息，请参阅 [GitHub’s Renaming Repository](https://github.com/github/renaming)。

#### [Create 这个 repository](https://www.theodinproject.com/lessons/foundations-git-basics#create-the-repository)

1.  你应该已经在 [Setting Up Git](https://www.theodinproject.com/lessons/foundations-setting-up-git) 这节课中 created 了一个 GitHub account。
    
2.  从 GitHub homepage 开始，通过 clicking 位于 top-right corner 的“+” button 并 selecting “New repository”，来 create 一个新的 repository。_如果你正在 using 一个 smaller viewport，那个 button 可能是 hidden。在这种情况下，click on 你在 top-right corner 的 profile picture，那个 button 就会 appear 在你的 profile name 旁边。_
    
3.  在 repository name input field 中，Give 你的 repository 这个 name：“git\_test”。Switch on “Add README” option（这会在你的新 repository 中 automatically creates 一个 `README.md` file）。然后通过 clicking 页面底部的“Create repository” button 来 create 这个 repository。
    
4.  这会 redirect 你到 GitHub 上的新 repository。为了准备 copy (clone) 这个 repository 到你的 local machine，请 click 那个 green “Code” button，它应该在 displaying 这个 current branch 的 button 的右边（通常它会 display _main_ branch）。然后 select “Clone” section 中的 SSH option，并 copy 它下方的 line。**NOTE: 你必须 click SSH option 才能 get correct URL。**
    
5.  让我们 use 你的 local machine 上的 command line，来为你所有的 Odin projects create 一个新的 directory。用 `mkdir` command 在你的 home folder 中 Create 一个 called `repos` 的 directory。你的 home folder 由 `~` represented。请注意，根据你的 OS，可能会有一些 [home directory variation](https://swcarpentry.github.io/shell-novice/02-filedir.html#home-directory-variation) - 有时 `~` stands for `/Users/your_username`，有时它 stands for `/home/your_username`。如果你不确定自己是否在 home folder 中，只需 type `cd ~`。它 made 后，用 `cd` command move into 它。
    
    ```bash
    mkdir repos
    cd repos/
    ```
    
6.  现在该用 `git clone` followed by 你在上一步 copied 的 URL，来从 GitHub clone 你的 repository 到你刚 created 的 `repos` directory 了。完整的 command 应该类似于 `git clone git@github.com:USER-NAME/REPOSITORY-NAME.git`。如果你的 URL 看起来像 `https://github.com/USER-NAME/REPOSITORY-NAME.git`，那么你 selected 的就是 HTTPS option，而不是所需的 SSH option。
    
    ```bash
    git clone git@github.com:USER-NAME/REPOSITORY-NAME.git
    ```
    
7.  就是这样！你已经 successfully connected 你在 GitHub 上 created 的 repository 到你的 local machine。为了 test 这一点，请 run `cd git_test` 来 move into 那个刚 downloaded 的新 **git\_test** folder，然后在你的 command line 中 enter `git remote -v`。你应该会看到类似下面这样的 output，其中 `USER-NAME` 是你的 GitHub username：
    
    ```bash
    origin  git@github.com:USER-NAME/git_test.git (fetch)
    origin  git@github.com:USER-NAME/git_test.git (push)
    ```
    
    这会 displays 你在 GitHub 上 created 的 repository 的 URL，它是你的 local copy 的 remote。你可能还注意到了 `git remote -v` output 开头的 _origin_ 一词，它是你的 remote connection 的 name。“origin” 这个 name 既是 remote repository 的 default，也是 convention，但它也完全可以被 named 为“party-parrot”或“dancing-banana”（暂时不用担心“origin”的细节；在这个教程快结束时还会再次提到它）。
    

#### [Use 这个 Git workflow](https://www.theodinproject.com/lessons/foundations-git-basics#use-the-git-workflow)

1.  通过 command `touch hello_world.txt`，在 `git_test` folder 中 Create 一个 called “hello\_world.txt”的新 file。
    
2.  在你的 terminal 中 Type `git status`。在 output 中，你的 `hello_world.txt` file 应以 red text color shown，并在一个 titled “Untracked files”的 section 中 listed。这意味着这个 file 尚未 staged。
    
3.  Type `git add hello_world.txt`。这条 command adds 你的 hello\_world.txt file to Git 中的 staging area。staging area 是在 Git 中 making 一个 commit 的 two-step process 的一部分。可以把 staging area 想象成你的 changes 的“候诊室”，直到你 commit 它们。现在，再次 type `git status`。在 output 中，注意你的 file 现在以 green shown，并位于一个 titled “待 committed 的 Changes”的 section 中，这意味着这个 file 现在位于 staging area 中。
    
4.  Type `git commit -m "Add hello_world.txt"`，然后再 type `git status` 一次。output 现在应该显示：“_没有可 commit 的内容，working tree 是 clean_”，表明你的 changes 已被 committed。如果你收到一条写着“_upstream 已 gone_”的 message，不用担心。这很正常，只有在你的 cloned repository 当前没有 branches 时才会 shows。当你按照这个项目中剩余的步骤操作后，它就会被 resolved。
    
    这条 message：“_你的 branch 是 ahead of ‘origin/main’ by 1 commit_”只是意味着你现在拥有比 remote repository 上更新的 snapshots。在本课后面的部分，你将 uploading 你的 snapshots。
    
5.  Type `git log` 并查看 output。你应该会看到你的“_Add hello\_world.txt_” commit 对应的一条 entry。你还会看到其他细节，包括 made 这个 commit 的 author，以及这个 commit 被 made 时的 date 和 time。如果你的 terminal 在底部带有 (END) 的 screen 中 stuck，只需 press “q”来 escape。你以后可以 configure 这方面的 settings，但现在不必太担心。
    

#### [Modify 一两个 file](https://www.theodinproject.com/lessons/foundations-git-basics#modify-a-file-or-two)

1.  在你选择的 text editor 中 Open README.md。在这个例子中，我们会通过在你的 repository 内 using command `code .`，在 Visual Studio Code 中 open 这个 directory。
    
    macOS 用户：如果你的 terminal reads _“command not found: code”_，你必须返回 [Command Line Basics](https://www.theodinproject.com/lessons/foundations-command-line-basics#opening-files-in-vscode-from-the-command-line)，按照其中提供的说明操作，使这条 command 能够 work。
    
2.  在 `README.md` 的一个 new line 中 Add “Hello Odin!”，如果你的 VS Code 没有在 auto saving changes，就通过 `Ctrl` + `S`（Mac: `Cmd` + `S`）来 save 这个 file。
    
3.  回到你的 terminal，或者，如果你在 using Visual Studio Code，就通过 pressing `Ctrl` + `` ` ``（backtick）来 open 这个 built-in terminal。然后 type `git status`。注意，这次的 output 与我们之前 created 我们的 `hello_world.txt` file、但尚未 adding 它到 staging area 时是 similar 的，只不过 `README.md` file 被 listed 在一个 titled “尚未为 commit 而 staged 的 Changes”的 section 中。它的意思与“Untracked files” section 是 similar 的，即这个 file 尚未被 added to 这个 staging area。
    
4.  通过 `git add README.md`，Add README.md to 这个 staging area。
    
5.  你能猜到 `git status` 现在会 output 什么吗？`README.md` 将以 green text displayed 在 titled “待 committed 的 Changes”的 section 中。这意味着 `README.md` 已被 added to 这个 staging area。file `hello_world.txt` 不会 show up，因为它自从被 committed 之后就没有被 modified。
    
6.  Open hello\_world.txt，add 一些 text 到其中，save 它并 stage 它。你可以 use `git add .` 来 add 当前 directory 以及所有 subsequent directories 中的所有 files to 这个 staging area。然后，再次 type `git status`，现在所有内容都应该在 staging area 中了。
    
7.  最后，让我们 commit staging area 中的所有 files，并 add 一条 descriptive commit message。`git commit -m "Edit README.md and hello_world.txt"`。然后，再次 type `git status`，它将 output 与我们之前 made 一个 commit 时相同的“_没有可 commit 的内容_” message。
    
8.  通过 typing `git log`，最后再看一眼你的 commit history。你现在应该会看到三条 entries。
    

#### [Push 你的工作成果 to GitHub](https://www.theodinproject.com/lessons/foundations-git-basics#push-your-work-to-github)

最后，让我们 upload 你的工作成果到你在本教程开始时 created 的 GitHub repository。

1.  Type `git push`。更具体地说，type `git push origin main`。由于你没有在处理另一个 branch（_main_ 除外）或不同的 remote（如上所述），你可以只写 `git push`，以节省几次 keystrokes。**注意：如果此时你收到一条 message，上面写着“对 password authentication 的 Support 已于 August 13, 2021 被 removed。请改为 use 一个 personal access token。”，那么你 followed 这些 steps incorrectly，而且是通过 HTTPS 进行 cloned，而不是 SSH。请按照[从 HTTPS 到 SSH 进行 switching remote URLs](https://docs.github.com/en/get-started/getting-started-with-git/managing-remote-repositories?platform=linux#switching-remote-urls-from-https-to-ssh) 的 steps，来 change 你的 remote 为 SSH，然后尝试 push 到 Github。**
    
2.  最后再 Type 一次 `git status`。它应该 output “_你的 branch 与 ‘origin/main’ 是 up to date。没有任何内容需要 commit，working tree 是 clean_”。
    
3.  当你在 GitHub 上 refresh 你的 repository page 时，应该能看到你刚从 local machine pushed 到那里的 README.md 和 hello\_world.txt files。
    

#### [避免在 GitHub 上 editing directly](https://www.theodinproject.com/lessons/foundations-git-basics#avoid-editing-directly-on-github)

当你尝试对 repo 中的 files 进行 quick changes，例如尝试 fix 你的 README.md 中的一个 typo 时，你可能会想 directly 通过 GitHub 进行这个 change。不过，最好避免这样做，因为这会造成一些 issues，需要用到比我们现阶段打算介绍的更多 advanced Git knowledge（这些内容会在后面的课程中讲解）。目前，建议通过你的 local files 进行任何 changes，准备好后，再使用 terminal 中的 Git commands 来 commit 和 push 它们。

#### [Cheatsheet](https://www.theodinproject.com/lessons/foundations-git-basics#cheatsheet)

这是最常用的 Git commands 的 reference list。（你可以考虑为这个实用的页面添加书签。）试着熟悉这些 commands，以便最终能记住它们全部：

*   与 remote repository 相关的 Commands：
    *   `git clone git@github.com:USER-NAME/REPOSITORY-NAME.git`
    *   `git push` 或 `git push origin main`（在这里，两者都能达到相同的目的）
*   与 workflow 相关的 Commands：
    *   `git add .`
    *   `git commit -m "A message describing what you have done to make this snapshot different"`
*   与 checking status 或 log history 相关的 Commands
    *   `git status`
    *   `git log`

basic Git syntax 是 `program | action | destination`。

例如，

*   `git add .` 应 read as `git | add | .`，其中 period represents 当前 directory 中的所有内容；
*   `git commit -m "message"` 应 read as `git | commit -m | "message"`；并且
*   `git status` 应 read as `git | status | (no destination)`。

#### [Git best practices](https://www.theodinproject.com/lessons/foundations-git-basics#git-best-practices)

关于 using Git，有很多内容需要学习。不过，值得花些时间重点介绍一些 best practices，让你成为更好的 collaborator。Git 不仅在与他人 collaborating 时有帮助，在 working independently 时也很有用。以后 revisiting 旧 code 时，你会越来越依赖自己的 commit history。

有两项值得考虑的实用 best practices：**atomic commits**，以及利用这些 atomic commits，让你的 commit messages 对未来的 collaborators 更有用。

一个 atomic commit 是一个 commit，它 includes 仅与 program 的一个 feature 或 task 相关的 changes。这样做主要有两个原因：第一，如果你 change 的某些内容最终造成了问题，就很容易 revert 那个 specific change，而不会 losing 其他 changes；第二，这能让你 write 更好的 commit messages。你将在后面的课程中进一步了解好的 commit message 是什么样的！

#### [Changing 这个 Git commit message editor](https://www.theodinproject.com/lessons/foundations-git-basics#changing-the-git-commit-message-editor)

如果你正在 using _Visual Studio Code_（如果你正在学习这套课程，就应该这样做），有一种方法可以确保：如果你 use `git commit` 时没有 message flag（`-m`），你就不会被困在 [Vim](https://en.wikipedia.org/wiki/Vim_\(text_editor\)) 中 writing 你的 commit message。

Changing 这个 default message editor 是个好主意，以防你不小心 omit 这个 flag，除非你更喜欢 using Vim。changing 它没有坏处，因为你可以选择在 terminal 中，或舒舒服服地在 VS Code 中 write 你的 commit messages。

下面的 command 会 set 这个 configuration。在你的 terminal 中 Type（或 copy & paste）这个 command，然后 hit `Enter`。

```bash
git config --global core.editor "code --wait"
```

entering 这个 command 后，terminal 上不会有 confirmation 或任何 output。

完成后，你现在可以选择 use `git commit -m "your message here"` 或 `git commit`，通过 Visual Studio Code 来 type 你的 message！

要以 Visual Studio Code 作为 text editor 来 make 一个 commit，只需 type `git commit`。在你 hit `Enter` 后，VS Code 中的一个新 tab 就会 open，让你 write 你的 commit message。你可以在 multiple lines 上补充更多细节，作为你的 commit message 的一部分。在 typing 你的 commit message 后，save 它 `Ctrl` + `S`（Mac: `Cmd` + `S`），然后 close 这个 tab。如果你 return 到 command line，你就会看到你的 commit message 和你的 changes 的 summary。
