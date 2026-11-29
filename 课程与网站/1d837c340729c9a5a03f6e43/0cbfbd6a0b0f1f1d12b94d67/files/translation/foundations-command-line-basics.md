# Command Line Basics

[原课页](https://www.theodinproject.com/lessons/foundations-command-line-basics)

### [Introduction](https://www.theodinproject.com/lessons/foundations-command-line-basics#introduction)

一想到 command line 就害怕吗？你并不孤单。我们脑海中总有这样一幅画面：developers 紧盯着一个 black screen，white 或 green text 在上面 flashing across，他们疯狂地 enter 令人费解的 commands，想要 hack into corporate mainframe (毫无疑问，他们同时还在大口喝汽水，擦掉 keyboard 上霓虹橙色的 Cheetos 碎屑)。

那个带有 prompt 和 blinking cursor 的 blank screen 或 window 就是 command line interface (CLI)，你可以在这里 enter commands，你的 computer 会为你 run 它们。虽然你不必重演上面的场景，但作为 developer，working with command line 是你需要学习的一项关键技能。command line 就像我们的行动基地，我们可以从这里 launch 其他 programs 并 interact with 它们。它有自己的 syntax 需要学习，不过，由于你会 entering 同样的 commands 几十次，你很快就会掌握自己最需要的 commands。

在这节介绍 command line 的入门课中，你会学到如何舒舒服服地在 command line 中 directly navigate 你的 computer，并 manipulate files 和 directories (也称为 folders)。你很快就会发现，这并没有你想象的那么难。你将在本课学习的 commands 都非常简单明了，所以不要因为即将第一次 using command line 而感到害怕。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-command-line-basics#lesson-overview)

本节包含你将在本课学习的主题的总体 overview。

*   Describe command line 是什么。
*   在你的 computer 上 Open command line。
*   Use command line 来 navigate directories 并 display directory contents。
*   Use command line 来 create 一个新的 directory 和一个新的 file。
*   Use command line 来 rename 或 destroy 一个 directory 和一个 file。
*   Use command line 来在一个 program 中 open 一个 file 或 folder。

### [试用你的 terminal](https://www.theodinproject.com/lessons/foundations-command-line-basics#test-drive-your-terminal)

在你的 computer 上 Open 一个 terminal。

*   **Linux**: Open programs menu 并 search for “Terminal”。你也可以通过在 keyboard 上 pressing `Ctrl` + `Alt` + `T` 来 open terminal。
    
*   **macOS**: Open 你的 Applications > Utilities folder 并 find “Terminal”。你也可以 use Spotlight search 来 open Terminal。Press `Cmd` + `Space` 来 open Spotlight，然后 search for “Terminal”。Press `Enter` 来 open 它。
    

这个 opens 的 window 大部分会是 blank，只有一些会随你的 operating system 而 vary 的 text。 在 Linux 和较旧的 Macs 上，这条 line 会 end with `$`，而在较新的 Macs 上，这条 line 会 end with `%`。 这个 symbol - 称为 prompt - indicates terminal 正在 waiting for 你 enter 一个 command。我们现在来试试。Type `whoami` 并 press `Enter`。

它 returns 你的 username。真酷！

通常，关于 using terminal 的指南和说明会通过 putting 这个 symbol first 来 indicate commands，例如 `$ whoami`。 这是在告诉你，要在你的 terminal 中 type 这个 command，但不要 enter 这个 `$`。请记住，如果你正在 using 一个较新的 Mac，`%` 就是 same as `$`。

#### [为什么现在学这个？](https://www.theodinproject.com/lessons/foundations-command-line-basics#why-learn-this-now)

你将在整个 curriculum 中大量 making use of command line，而即将进行的 installations project 会需要你 using command line 来 install 许多不同的 software programs。此外，你主要会在 command line 中 using Git（稍后会详细介绍）。从长远来看，在你作为 software developer 的职业生涯中，你很可能每天都会 using command line，使其成为你 toolset 中不可或缺的一项技能。

#### [在 terminal 中 Typing passwords](https://www.theodinproject.com/lessons/foundations-command-line-basics#typing-passwords-in-the-terminal)

当你在 terminal 中 using 某个 command，而它 requires 你 enter 自己的 password 来进行 authentication（例如 sudo）时，你会注意到，在你 type 这些 characters 时，它们并不 visible。虽然看起来 terminal 没有 responding，但别担心！

这是一项用来 protect confidential information 的 security feature，就像 websites 上的 password fields 会 use asterisks 或 dots 一样。通过不 displaying 你 type 的 characters，terminal keeps 你的 password secure。

你仍然可以像平常一样 enter 自己的 password，并 press Enter 来 submit 它。

### [像高手一样 Use command line](https://www.theodinproject.com/lessons/foundations-command-line-basics#use-the-command-line-like-a-pro)

关于 programmers，有一件重要的事你需要知道。Programmers 都很懒。真的，非常懒。当被迫一遍又一遍地做某件事时，他们很可能会想办法 automate 它。好消息是，你可以利用他们在此过程中 created 的许多 shortcuts。现在该学会如何像高手一样 use command line 了（也就是说，以一种非常懒的方式）。

首先，你可能已经注意到，在 command line 中 copying 和 pasting 并不会按你预期的方式 work。当你处于 command line 中时，use `Ctrl` + `Shift` + `C`（Mac：`Cmd` + `C`）来 copy，并 use `Ctrl` + `Shift` + `V`（Mac：`Cmd` + `V`）来 paste。例如，要从你的 browser 向 command line 中 copy 和 paste commands，先 highlight command text，并像平常一样 use `Ctrl` + `C`，然后在你的 terminal 中 using `Ctrl` + `Shift` + `V` 来 paste 它。亲自 Test 一下！

其次，你需要了解 [tab completion](https://en.wikipedia.org/wiki/Command-line_completion)。说真的，这个窍门能为你节省大量时间，减少许多烦恼。假设你正处于 command line 中，需要 move into 一个较远的 folder，比如 `~/Documents/Odin-Project/foundations/javascript/calculator/`。这是一个很长的 command，需要 type out，而且所有内容都必须完全正确，它才能 work。不行，我们_实在_太懒了，可不想这么做！基本上，通过 hitting `Tab`，只要只剩一个 option，command line 就会 automatically complete 你已经开始 typing 的 commands。例如，home directory 中有一个 `Documents` folder 和一个 `Downloads` folder 是很常见的。如果你已经 typed `cd D`，然后 press `Tab`，command line 就会通过 showing 与你目前 typed 的内容 match 的不同 options，告诉你它不确定你想要哪一个：

```bash
$ cd D
Documents/ Downloads/
$ cd D
```

不过，一旦你 typed in 更多一点内容，它就会为你 complete 这个 name，让你只需 typing 短至 `cd Doc[tab]O[tab]f[tab]j[tab]cal[tab]` 的内容，就能 write out 上面的 full file path（具体取决于你的 computer 上还 exist 哪些其他 folders）。亲自 Test 一下，并熟悉它的运作方式。你会喜欢它的。

第三，有一个非常方便的 shortcut，可用于 opening 某个 project directory 中的所有内容：`.` 一旦你 installed 一个 text editor，就可以 use 这个 shortcut，一次 open up 整个 project 及其所有 files。这个 shortcut 也经常与 Git 一起 used（稍后会详细介绍），通过 `git add .` 这样的 commands 来 add 某个 directory 中的所有 files to Git 的 staging area。例如，如果你已经 installed VS Code，就可以 `cd` 到 project directory，然后 type `code .`（带上 period）。它会 launch VS Code，并在 sidebar 中 open up project folder。更详细的 example 请看这个 lesson 的下一个 section。

### [通过 command line 在 VSCode 中 Opening files](https://www.theodinproject.com/lessons/foundations-command-line-basics#opening-files-in-vscode-from-the-command-line)

*   **Linux**：你可以通过 typing `code`，从 command line open VSCode；还可以在它后面 adding location 的 name 来 open folders 或 files：`code my_awesome_project/`。
    
*   **macOS**：需要进行一些 setup。在 installing VSCode 后，以你觉得顺手的任何方式 launch 它。等它 running 后，用 `Cmd` + `Shift` + `P` 来 open Command Palette。在 appears 的小 dialog 中，type `shell command`。其中一个 appears 的 choices 会是 `Shell Command: Install 'code' command in PATH`。Select 那个 option；如果 terminal 处于 open 状态，就 restart 它。
    
*   **WSL2**：在 WSL2 中从 command line Opening up VSCode，与在 Linux 中一样简单。只需 enter `code`，它就会在 WSL2 中 open VSCode。
    

### [Assignment](https://www.theodinproject.com/lessons/foundations-command-line-basics#assignment)

#### [Creating 一个 Desktop folder](https://www.theodinproject.com/lessons/foundations-command-line-basics#creating-a-desktop-folder)

以下部分 resources 假定你有一个 Desktop folder，且它 located 在你的 system 中。不过，如果你没有这样的 folder located 在 system 中的任何地方，那么请执行 以下操作：Open 你的 terminal，并通过在 command line 中 typing `cd ~`，确认你 located 在 home directory 中。然后，type `mkdir Desktop` 并 press `enter`。为确保 你的 command worked，type `ls`，并 check 你的 Desktop folder 是否 shown 在其他 directories 之中。

#### [Using correct OS](https://www.theodinproject.com/lessons/foundations-command-line-basics#using-the-correct-os)

这些 resources 中有很多都假定你在 using Mac 或 Linux environment。如果你完成了我们之前的 installation lesson，你应该已经在 dual-boot 或 virtual machine 中 installed Linux。或者，你可能正在 using macOS。如果你没有 macOS，也没有 installed 任何 official Ubuntu flavor，请返回 [Installations lesson](https://www.theodinproject.com/lessons/foundations-installations)。

1.  访问由 Software Carpentry Foundation 设计的 [The Unix Shell](https://swcarpentry.github.io/shell-novice/) 课程。在那里，你会找到一整套关于 using CLI 的课程，但目前只需专注于完成以下课程：
    
    #### [在 WSL2 上学习 SWCarpentry 课程](https://www.theodinproject.com/lessons/foundations-command-line-basics#doing-the-swcarpentry-course-on-wsl2)
    
    请 Use 这个 `wget` command，并配合 `Download files` 部分中提供的 link，来在你的 WSL2 installation 中 get 那个 zip file (`wget https://swcarpentry.github.io/shell-novice/data/shell-lesson-data.zip`)。你还需要通过 using 这个 command `sudo apt install unzip` 来 install unzip，然后通过 `unzip shell-lesson-data.zip` 来 unzip 这个 file。请记住，在整个课程中，你的 terminal output 可能看起来与课程中展示的略有不同。每当课程要求你 go 到那个 Desktop 时，你都将改为 going 到 home directory，这可以通过 using 这个 cd command (`cd ~`) 来完成。
    
    *   [Download files](https://swcarpentry.github.io/shell-novice/#download-files) - 只需按照这一部分的说明操作。你不需要 install 任何 software，可以继续阅读这个列表中的下一个条目。
    *   [Introducing 这个 Shell](https://swcarpentry.github.io/shell-novice/01-intro.html)
    *   [Navigating Files 和 Directories](https://swcarpentry.github.io/shell-novice/02-filedir.html)
    *   [Working With Files 和 Directories](https://swcarpentry.github.io/shell-novice/03-create.html)
2.  凭借你刚发现的 CLI 超能力，通过 using 上一步介绍的 `mkdir`、`touch` 和 `cd` commands，练习 creating 一个 folder 和几个 files。例如，一个基本的 website 可能有一个 main `index.html` file、一个 CSS stylesheet file called `style.css`，以及一个用于 `images` 的 folder。想一想你可以如何通过这些 commands 来 create 这些 files，然后付诸实践！
    
3.  一起来练习 creating files 和 directories，并 deleting 它们吧！你需要在自己的 terminal 中 enter 以下步骤所需的 commands。如果你记不起如何 open 一个 terminal，就 scroll up 看看之前的提示。
    
    1.  在你的 home directory 中 Create 一个 name 为 `test` 的新 directory。
    2.  Navigate 到这个 `test` directory。
    3.  Create 一个新的 file called `test.txt`。_Hint: use 这个 `touch` command。_
    4.  在 VSCode 中 Open 你刚 created 的 file，make 一些 changes，save 这个 file，然后 close 它。
    5.  从这个 `test` directory 中 Navigate back out。
    6.  Delete 这个 `test` directory。
    
    就是这样——你已经完成练习了！如果你从现在起坚持通过这个 command line 来 doing 大多数 tasks，这些 commands 就会成为你的本能。Moving 和 copying files 通过这个 command line 会 much more efficiently done，即使目前感觉这样更麻烦。
