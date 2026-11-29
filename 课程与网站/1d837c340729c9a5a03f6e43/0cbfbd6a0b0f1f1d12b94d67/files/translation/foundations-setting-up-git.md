# Setting up Git

[原课页](https://www.theodinproject.com/lessons/foundations-setting-up-git)

### [Introduction](https://www.theodinproject.com/lessons/foundations-setting-up-git#introduction)

[Git](https://git-scm.com/) 是一个非常流行的 version control system。在学习 TOP 的过程中，你会逐渐熟悉这个 software，所以现在不必太担心自己是否理解它。课程后面还有很多专门讲解 Git 的课。

[GitHub](https://github.com/) 是一种 service，让你能够通过 Git，借助一个美观的 web interface 来 upload、host 和 manage 你的 code。

虽然 GitHub 和 Git 听起来相似，但它们并不相同，甚至也不是由同一家公司创建的。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-setting-up-git#lesson-overview)

这一节包含你将在本课学习的各个主题的总体 overview。

*   Git 是什么。
*   GitHub 是什么。
*   Installing 和 configuring Git。
*   Creating 一个 GitHub account。
*   Connecting Git 到你的 GitHub account。

### [Assignment](https://www.theodinproject.com/lessons/foundations-setting-up-git#assignment)

#### [Install Git](https://www.theodinproject.com/lessons/foundations-setting-up-git#install-git)

1.  根据你正在 running 的 OS，参照下方相应的 Git installation guide:
    *   [Linux](https://github.com/TheOdinProject/curriculum/tree/main/foundations/installations/installation_guides/git/linux.md "Linux Git installation")
    *   [macOS](https://github.com/TheOdinProject/curriculum/tree/main/foundations/installations/installation_guides/git/macos.md "macOS Git installation")
    *   [ChromeOS](https://github.com/TheOdinProject/curriculum/tree/main/foundations/installations/installation_guides/git/chromeos.md "ChromeOS Git installation")

#### [Configure Git 和 GitHub](https://www.theodinproject.com/lessons/foundations-setting-up-git#configure-git-and-github)

1.  前往 [GitHub.com](https://github.com/) 并 create 一个 account！在 account setup 过程中，它会向你询问 email address。这个 email 必须是真实的，并会 by default 用于 identify 你的 contributions。如果你注重 privacy，或者只是不想让你的 email address 处于 publicly available 状态，请在 signed in 后，务必 tick [Email Settings](https://github.com/settings/emails) 页面上的以下两个 boxes:
    
    [![GitHub private email settings](../raw/media/b0fa0f37c4798bead7a671eb92347a8237ba80f266657876ed60537b59b66756.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/725b80d126105d2f717697f97e7eaefb5f886c7b/foundations/installations/setting_up_git/imgs/01.png)
    
    这两个 options 处于 enabled 状态，可以防止在使用 Git 和 GitHub 时意外 exposing 你的个人 email address。
    
    你可能还会注意到 **Keep my email addresses private** option 下方有一个 email address。这是你的 private GitHub email address。**如果你打算使用它，现在就记下来，因为你在下一步 setting up Git 时会需要它。**
    
    1.  (可选) Enable GitHub two-factor authentication (2FA)，这是在 logging into websites 或 apps 时使用的一个额外 layer of security。使用 2FA 时，你必须用你的 username 和 password 来 log in，并 provide 另一种只有你知道或有 access 的 authentication。
        
        Go to [GitHub 2FA Docs](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication#configuring-two-factor-authentication-using-a-totp-app)，然后 follow 这些 configuration instructions。对于 step 1，我们推荐 Google Authenticator，它是一个 time-based one-time password (TOTP) app。Go to [Google Account Help](https://support.google.com/accounts/answer/1066447)，click `Android` 或 `iPhone & iPad`，然后 follow 这些 download 和 set up instructions。
        
        #### [Losing 2FA credentials 或 access to account recovery codes](https://www.theodinproject.com/lessons/foundations-setting-up-git#losing-2fa-credentials-or-access-to-account-recovery-codes)
        
        出于 security 原因，如果你 lose 你的 two-factor authentication credentials 或 lose access to 你的 account recovery methods，GitHub Support 将无法 restore access to 那些 two-factor authentication 已 enabled 的 accounts。
        
    2.  **(可选) 对你的 GitHub account 和你的 Discord profile 进行 Link：** 在 Discord 中，click 你的 username 右侧的 gear icon 来 open `User Settings`。在左侧的 sidebar 中，go to `Connected Apps` > `Connections`，然后 click 这个 GitHub icon。在 opens 的新 tab 中，click “Allow Access”，然后回到 Discord，确保 “Display on profile” 已 toggled on。这会让别人看到你正在做什么，你也能看到别人在做什么！
        
2.  为了让 Git 能 work properly，我们需要让它知道我们是谁，以便它能 link 一个 local Git user (你) 与 GitHub。在团队中工作时，这能让大家看到你 committed 了什么，以及每个 line of code 是谁 committed 的。
    
    下面这些 commands 会 configure Git。务必在 quotes 内 enter 你自己的 information (但要 include quotation marks!) - 如果你选择在 GitHub 上让你的 email 保持 private，请使用 step 1 中你专用的 private GitHub email。为了方便在整个课程中使用，所有 Git configuration commands 都会使用 `--global` flag 来 run globally。这意味着这些 settings 会 automatically apply to 这台 computer 上你的所有 Git repositories。
    
    ```bash
    git config --global user.name "Your Name"
    git config --global user.email yourname@example.com
    ```
    
    例如，如果你在 GitHub 上 set 你的 email 为 private，第二个 command 会像这样：
    
    ```bash
    git config --global user.email 123456789+odin@users.noreply.github.com # Remember to use your own private GitHub email here.
    ```
    
    GitHub 最近 changed 新 repositories 上的 default branch，从 `master` 到 `main`。使用这个 command 来 Change Git 的 default branch：
    
    ```bash
    git config --global init.defaultBranch main
    ```
    
    为了 verify 一切是否 working properly，请 enter 这些 commands，并 verify output 是否 matches 你的 name 和 email address。
    
    ```bash
    git config --get user.name
    git config --get user.email
    ```
    
    #### [面向 macOS Users](https://www.theodinproject.com/lessons/foundations-setting-up-git#for-macos-users)
    
    Run 这两个 commands，让 Git ignore .DS\_Store files，它们会在你使用 Finder 来 look into 一个 folder 时被 automatically created。对于 user 来说，.DS\_Store files 是 invisible 的，并且 hold 这个 folder 的 custom attributes 或 metadata (例如 thumbnails)，如果你不 configure Git 来 ignore 它们，烦人的 .DS\_Store files 就会 show up 在你的 commits 中。记得在你的 terminal 中 copy and paste 这些 commands 中的每一个。
    
    ```bash
    echo .DS_Store >> ~/.gitignore_global
    git config --global core.excludesfile ~/.gitignore_global
    ```
    
3.  Create 一个 SSH key，它是一个 cryptographically secure identifier。它像一个很长的 password，用于 identify 你的 machine。GitHub uses SSH keys 来让你 upload 到你的 repository，而无需每次都 type in 你的 username 和 password。
    
    #### [Multiple SSH keys](https://www.theodinproject.com/lessons/foundations-setting-up-git#multiple-ssh-keys)
    
    如果你在开始 The Odin Project 之前，已经在另一台 machine 上通过 GitHub setup 了一个 SSH key pair，GitHub 允许你拥有 multiple key pairs，它们 associated with 你的 account。你只需再次 follow 这些 instructions，来 set up 另一个 key pair，并向 GitHub register 它。
    
    首先，我们需要看看你是否已经 installed 了一个 Ed25519 algorithm SSH key。在 terminal 中 Type 这个内容，并用下面的 information 来 check output：
    
    ```bash
    ls ~/.ssh/id_ed25519.pub
    ```
    
    如果 console 中 appears 一条 containing 这段 text “No such file or directory” 的 message，那么你还没有 Ed25519 SSH key，需要 create 一个。如果 console output 中没有 appeared 这样的 message，你可以直接进入下一步。
    
    要 create 一个新的 SSH key，请在你的 terminal 中 run 以下 command。
    
    ```bash
    ssh-keygen -t ed25519
    ```
    
    当它 prompts 你提供一个用于 save 这个 generated key 的 location 时，只需 push `Enter`。
    
    接下来，它会要求你提供一个 passphrase。这个 passphrase 被 used 来 encrypt stored 在你 computer 上的 private SSH key，而且每次你用这些 keys 来 use SSH 时，都需要 enter 这个 passphrase。如果你不 use 一个 passphrase，任何对你的 computer 有 access 的人都能看到 readable 的 private key，并且能够 modify 你所有的 GitHub repositories。如果愿意，可以 Enter 一个，但这不是必需的。如果你选择不 use 一个 passphrase，只需 hit `Enter`，无需 typing 任何内容。
    
4.  现在，你需要告诉 GitHub 你的 SSH key 是什么，这样你就可以 push 你的 code，而不必每次都 typing in 一个 password。
    
    首先，你要 navigate 到 GitHub receives 我们的 SSH key 的地方。Log into GitHub，然后 click on 右上角你的 profile picture。接着，click on drop-down menu 中的 `Settings`。
    
    接下来，在左侧 click `SSH and GPG keys`。然后，click 右上角标有 `New SSH Key` 的绿色 button。Name 你的 key，名字要足够清楚，让你能记住这个 SSH key 来自哪个 device，例如 `linux-ubuntu`。进行接下来的步骤时，Leave 这个 window open。
    
    现在，你需要 copy 你的 public SSH key。为此，我们要 use 一个名为 [`cat`](http://www.linfo.org/cat.html) 的 command，来 read 这个 file 到 console。（请注意，这里的 `.pub` file extension 很重要。）
    
    ```bash
    cat ~/.ssh/id_ed25519.pub
    ```
    
    Highlight 并 copy 这个 command 的全部 output。如果你遵循了上面的说明，output 很可能会 begin with `ssh-ed25519`，并 end with 你的 `username@hostname`。
    
    现在，回到你 browser window 中的 GitHub，在 key field 中 paste 你 copied 的 key。Keep 这个 key type 为 `Authentication Key`，然后 click `Add SSH key`。完成了！你已经 successfully added 你的 SSH key！
    
5.  按照 [GitHub 关于 testing 你的 SSH connection 的说明](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection?platform=linux)，来 Test 你的 key。确保 terminal 中的 fingerprint output matches [GitHub 的四个 public fingerprints 之一](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints)。
    
    你应该会在 terminal 中看到这个 response：`Hi username! You've successfully authenticated, but GitHub does not provide shell access.` 不用因为 GitHub 没有 providing shell access 而困扰。如果你看到了这个 message，就说明你已经 successfully added 你的 SSH key，可以继续了。如果 output 没有 correctly match up，就再尝试一遍这些步骤，或者来[我们的 Discord server](https://discord.gg/fbFCkYabZB)寻求帮助。
    

#### [全部完成！](https://www.theodinproject.com/lessons/foundations-setting-up-git#all-done)

告诉我们进展如何！你已经完成了 basic installations 部分，干得好！随着课程的推进，还会有其他 tools 需要 install，所以请留意！

你可能觉得完全应付不来，也可能不太明白自己在做什么。这是 100% 正常的。坚持下去。你能做到！我们会支持你的。
