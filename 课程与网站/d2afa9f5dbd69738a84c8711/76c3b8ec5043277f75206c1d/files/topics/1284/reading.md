# Working with remote repository

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### Git

###### Git commands

###### Working with remote repository

          - 想象你和你的 dream team 正在开发一个 large and complex project。你决定把它 divide 成 parts，以便每个人都能 concentrate 于做其中一个。最终，你计划 join forces。做这件事最好的方式是什么？最简单的 approach 是 set up 一个 remote repository，每个人都会向它 upload 自己的 versions。这样，你就不会被新的 code versions 弄糊涂，也不会 lose 重要的 features。

          - 换句话说，当某人完成 project 的一个 part 时，新的 data 会被 upload 到 remote repository。在你 update 了 data 之后，其他 team member 可以 download 它并继续 working on 它。

          - 有一些有用的 commands：**git clone**、**git push** 和 **git pull**， 用来从那里 upload 和 download data。让我们看看它们都是如何工作的。

          - Git clone

            - 在你创建了 remote repository 之后就可以开始 working，例如在 GitHub 上。为此，你应该把 repository clone 到你的 computer。你可以用 `git clone` command 来做这件事。syntax 真的很简单：

            - 
              ~~~
              $ git clone <remote url>
              ~~~
              

            - 例如，想象有一个虚构的 GitHub account，属于一个叫 `dream_team` 的 team，他们在那里 collaborate 于他们所有的 projects。它包含一个新的 repository：`project`。以下是你如何 clone 这个 repository：

            - 
              ~~~
              $ git clone https://github.com/dream_team/project.git
              ~~~
              

            - syntax 如下：首先，我们输入 command `git clone`，然后添加 remote GitHub-hosted Git repository 的 address。一旦你 clone 它，你就会得到整个 repository 及其所有 content。上面的例子使用了 HTTPS。你也可以使用 SSH 或 GitHub CLI 来 clone 这个 repo。此外，你可以把 source code 作为 `.zip` file download 并在本地 extract 它。以下是每种情况下 URLs/command 的样子：

            - 
              ~~~
              # SSH
              $ git@github.com:dream_team/project.git
              
              # HTTPS
              $ https://github.com/dream_team/project.git
              
              # GitHub CLI command
              $ gh repo clone dream_team/project
              ~~~
              

            - 对于 SSH，你需要先[create](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent) SSH keys 并把[add the public key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)到你的 GitHub account，然后才能使用它。以下是你如何 generate SSH keys：

            - 
              ~~~
              $ ssh-keygen -t ed25519 -C "youremail@example.com"
              ~~~
              

            - 系统会提示你输入一个用于 store keys 的 location 以及一个可选的 secure passphrase。一旦你 generate 了 keys，就从你 store keys 的 folder 中 retrieve public key。在 Linux 上，你可以使用 `cat` command：

            - 
              ~~~
              $ cat /home/username/.ssh/id_ed25519.pub
              ssh-ed25519 JJJKC3NzaC1lBDI1NTE5LKMJIHGbatN+FN3zbbpFOyNFKnSxW1ezasNSFKPLCDAS1b6 youremail@example.com
              ~~~
              

            - Copy 这个 key 并把它 add 到你的 GitHub [account settings](https://github.com/settings/keys)。对于 GitHub CLI，你需要先用你的 GitHub account 对它进行[install and authenticate](https://github.com/cli/cli?tab=readme-ov-file#github-cli)，然后才能使用这个 command。HTTPS 最容易使用，因为它不需要额外的 setup。然而，在某些情况下，其他 options 更合适。

            - 在 cloning 时，你不必 clone 整个 repository。例如，使用 `--depth` option，你可以指定你只需要一定数量的 commits。使用 `--branch` option，你可以指定你想 clone 一个特定的 branch。查看[official documentation](https://git-scm.com/docs/git-clone#_options)以了解你可以使用的所有 options。

            - 很好，现在你有了一个 working area。你现在可以开始或继续 coding 了！

          - Git push

            - 当你使用 Git push 时，你把 commits 和 branches send 到 server 上的 remote repository。也就是说，每次你对 code 做一些 changes 并 commit 它们时，你随后就把 updated data upload 到 server。这样，你的 colleagues 将始终看到 code 的当前 version。此外，在 computer 上发生 data loss 的情况下，拥有这样的 backup 是必不可少的。

            - 当 pushing 到 remote repository（在我们的例子中是 GitHub）时，需要 authentication 和 authorization。authentication method 取决于你使用的是 HTTPS 还是 SSH。对于 HTTPS，Git 会要求 username 和 password。你需要输入一个 **personal access token** 来代替你的 password。

            - 查看关于 [Personal Access Tokens](https://hyperskill.org/learn/step/40645) 的 topic，以获取有关设置它们的更多信息。

            - 如果你使用了 SSH，好消息，不需要额外的 configuration。你的 SSH key pairs（public 和 private keys）将用于 authentication。

            - command syntax 如下：`git push origin <branch_name>`。这意味着你把 data push 到 remote server（origin）并把它 push 到一个具体的 branch。在下面的例子中，这是 `main` branch：

            - 
              ~~~
              $ git push origin main
              ~~~
              

            - 如果你愿意，你可以 push 到另一个 branch。如果 server 上没有这样的 branch，那么它将被创建。如果你之前已经 push 到它，那么新的 commits 将只是被 send 到那里，在这种情况下，你可以使用 command 的简短版本：只需 `git push`。

            - 如果你之前没有 set 一个 upstream branch，Git 会提示你这样做。要显式地 set 一个 upstream branch，请使用：

            - 
              ~~~
              $ git push --set-upstream origin <branch_name>
              ~~~
              

            - 记住，在 pushing changes 之前，你必须先 commit 它们。

            - 好，现在你已经把 changes push 到 server 了。但相反的情况呢，当你需要从 server download 它们时？你可能已经猜到了：你可以通过 `git clone` 再 clone 一次 repository，但它会 copy 所有曾经 committed 的 changes。如果你只对更当前的 latest changes 感兴趣呢？那么你应该使用 `git pull` command。

          - Git pull

            - Git pull 是从 server downloading data，而且只 download 最新的那些。这样，你就不会对 commits 感到困惑，并且能确定你只 copied 了最新鲜、最当前的那些。所以，你只需执行：`git pull origin <branch_name>`，也就是说，你从 server 上的 remote repository branch download 最新的 changes。在这个例子中，我们从 `main` branch download data。

            - 
              ~~~
              $ git pull origin main
              ~~~
              

            - 你可以选择所有你需要的 branches，并使用 command 的简短版本。如果 local branch 已经属于某个你正在从中 downloading changes 的 remote branch，只需写一个 `git pull`。

            - 太棒了，现在有了所有 latest changes，你可以开始做你自己的 changes 并再次 push 它们。如此循环往复，直到项目完成。在一个有大量持续 changes 的大型项目中，可能会出现一些问题。让我们在下面讨论最常见的问题之一，以理解它为什么会发生以及如何解决。

            - 有时，你会做一个新的 commit，尝试 push 它，而 git 会返回给你一个 `git push rejected error` 作为响应。如果某人做了你尚未 pull 的 changes，这就会发生在你身上。在你把 commits 发送到 server 之前，你需要从它那里 pull 新的 commits。也就是你同事们做的那些。也就是说，执行一个 `git pull`，问题就解决了！

          - 结论

            - 现在你知道了如何使用 `git clone` command 从 server clone 一个 remote repository，如何使用 `git push` command 把 changes upload 到 server，以及如何使用 `git pull` command download 最新的 updates。
