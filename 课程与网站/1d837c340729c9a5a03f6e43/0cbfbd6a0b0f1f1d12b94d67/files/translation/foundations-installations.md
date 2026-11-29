# Installations

[原课页](https://www.theodinproject.com/lessons/foundations-installations)

### [Introduction](https://www.theodinproject.com/lessons/foundations-installations#introduction)

building 任意 website 的第一步是拥有合适的 tools。对我们来说，这意味着 setting up 一个 development environment，以便 writing good code。

许多 online development courses use in-browser code editors 或 “sandboxes”，它们会为你提供完成手头任务所需的 tools 和 programs，仅此而已。在 The Odin Project 的早期阶段，你会一直 use 其中一些 sandboxes，因为它们很适合帮助你快速入门。不过，为长期取得成功做好准备的最佳方式，是在真正的 development environment 中 operate。

我们不瞒你：installing packages、editors，甚至整个 operating systems (OS)，可能会让人非常沮丧。不过，拥有 setting up 一个 development environment 以 run 你将 write 的 code 的经验，是一项宝贵的实际技能，会在你的整个职业生涯中伴随你。

**如果你已经在 using macOS、Ubuntu 或 [一个 official flavor of Ubuntu](https://ubuntu.com/desktop/flavours) 作为你的 operating system，并且拥有作为 installed browser 的 Google Chrome，就可以跳过本课。否则，请按照下面的 installation instructions 来 set up 你的 development environment。**

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-installations#lesson-overview)

本节包含对你将在本课学习的主题的总体 overview。

*   如何 set up 一个合适的 environment，以便跟随 The Odin Project curriculum 学习。
*   在你的 environment 中 Installing Google Chrome。

### [Supported operating systems](https://www.theodinproject.com/lessons/foundations-installations#supported-operating-systems)

#### [macOS](https://www.theodinproject.com/lessons/foundations-installations#macos)

如果你在 using 一台 Mac，那你的条件就很理想。The Odin Project 的说明以 Unix-based system 为前提。只需 installing 几个 programs，你很快就能开始学习了！

#### [Linux (Ubuntu 和 official flavors)](https://www.theodinproject.com/lessons/foundations-installations#linux-ubuntu-and-official-flavors)

[Linux](https://en.wikipedia.org/wiki/Linux) 是一个 free 且 open-source 的 operating system，它 works well with 所有 programming languages。大多数 development tools 都是为 work natively with Linux 而 written 的。你的 tools 可能会更频繁地被 updated，有更多可用于 troubleshooting 的信息，而且在 Linux 上就是能 run better。

为便于在我们的社区获得帮助，我们 limit 所 supported 的 Linux distros，只包括 Ubuntu 和 official flavours of Ubuntu。这意味着我们不会为任何其他 distros 提供 support，包括那些“based on Ubuntu 或 Debian”的 distros (例如 Mint、Pop!\_OS 等)。

我们 support 以下 running Linux 的方法 (相关说明见下面的 assignment 部分)：

*   一个 VirtualBox virtual machine
*   Dual-booting
*   Windows Subsystem for Linux version 2 (WSL2)

#### [Chromebook](https://www.theodinproject.com/lessons/foundations-installations#chromebook)

对于 Chromebook users，你或许可以在自己的 device 上 run 一个 Linux terminal。更多细节将在下方 assignment section 的 ChromeOS Linux guide 中提供。

### [担心 installing 新的 OS？](https://www.theodinproject.com/lessons/foundations-installations#concerned-about-installing-a-new-os)

“等等，等等，等等！你们不 support Windows？但我就喜欢自己的 OS 现在的样子！”

如果你没有 Apple computer，那你很可能正在 using Windows。**Windows 本身不被 The Odin Project natively supported，在我们的 Discord server 中也一样。**因为你将 using 的许多 tools 都是考虑到 Unix-based environment 而 written 的，所以即使你打算以后 use Windows 作为自己的 development OS，也需要有一个这样的环境。

别担心！上述选项并不意味着你需要 get rid of Windows，我们也没有要求你在 The Odin Project 以外的事情上停止 using Windows。Linux 会很乐意与 Windows share 这个 hard drive。我们知道，你可能已经学会了许多关于自己最喜欢的 OS 的技巧和窍门，也不想失去自己 computer 上的所有东西。然而，大多数 OSes 都是考虑到 non-technical 人士而 developed 的，因此它们会 hide 许多我们需要 install 的 languages 和 frameworks，或让它们难以 use。不得不绕过这些困难，让许多新手 developers 甚至还没开始通往 full-stack 极乐境界的旅程就放弃了。

Modifying 或 dual-booting 一台 computer，让它能 work with 你需要的 tools，会让开始 programming 容易得多，并有助于 create 一个不受干扰的 environment。Windows users 可以 use 我们为 The Odin Project supported 的任何 Linux 选项。

还是没有被说服？以下是几个值得 install Linux 的好理由：

*   **Tested** - 我们已经用 macOS、Ubuntu (以及 official Ubuntu flavors) 和 WSL2 tested 我们的操作说明。我们做了研究，让你的 tools 能在尽可能少出问题的情况下 installed，使你更早开始 coding。花在与 operating system 较劲上的时间，会挤占学习如何 code 的时间。
*   **Community Support** - Using 我们推荐的 tools，能让我们在你遇到困难时更容易提供帮助。
*   **Development Tools 是 Built for Linux 的** - Ruby (on Rails) 和 Node.js 是 The Odin Project 涵盖、且在更广泛的 web development community 中 widely used 的流行 backend technologies，它们是 open source projects，会 explicitly _expect_ 在 Linux 这样的 open-source (UNIX-based) platform 上 run。
*   **像 Pros 一样 Work** - 许多 developers use 一个 Unix-based operating system。
*   **Performance** - 你担心 installing Linux，是因为自己的 machine 很 slow 或年代较久，而且只有 limited space 吗？当 performance 是优先考虑的事情时，Linux 是个很好的选择。它 uses fewer system resources than Windows，而且 occupies less hard drive space。

#### [Community support](https://www.theodinproject.com/lessons/foundations-installations#community-support)

**我们只能 support 我们的 curriculum 范围内提供的内容。我们不 support 以 native Windows 作为 development environment。**Using Windows 的事情已经讨论过很多次，目前这样做并不可行。请不要要求我们 support Windows，并且 **不要在 Discord 中提起这件事**。我们一直在评估自己的 curriculum，让内容尽可能保持新颖和易于理解，而 Windows 并未证明是一条阻力较小的途径。关于 The Odin Project 和 Windows 的更多信息，我们有一份[原因列表，说明 Windows 为何不是 The Odin Project 中的 supported OS](https://github.com/TheOdinProject/blog/wiki/Why-We-Do-Not-Support-Windows)。

许多学习者来到我们的 Discord channel，询问是否需要遵循本页的操作说明。这个同时也 runs 我们的 Discord server 的团队，写下了你刚才读到的所有关于 installation plan 的内容。那些在我们的 Discord server 上帮助学习者的人都赞同本页的指导，也会给出与你在这里读到的相同建议。

说完这些，我们需要 set up 一个合适的 development environment！

### [Choosing 你的 setup](https://www.theodinproject.com/lessons/foundations-installations#choosing-your-setup)

如果你还没有在 using macOS、Ubuntu 或某个 official Ubuntu flavor，就需要 set up 一个 development environment。以下是每个选项提供的内容：

#### [VirtualBox virtual machine (推荐)](https://www.theodinproject.com/lessons/foundations-installations#virtualbox-virtual-machine-recommended)

一个 [virtual machine](https://youtu.be/yIVXjl4SwVo) (VM) 是对一台 computer 的 emulation，它 runs 在你现有的 OS 内。它让你能够在当前 operating system 上的一个 program 内 use 另一个 operating system (例如，在 Windows 内 running Linux)。Virtual machines 和其他任何 program 一样容易 install，而且是 risk free 的。如果你不喜欢 Linux，可以轻松地 remove 这个 virtual machine。对于新手 developers 来说，Virtual machines 是快速起步的好方法。

因此，我们向初学者推荐这个选项，尤其是当你读完这些内容后仍不确定该选哪个时。我们有非常清晰的 step-by-step instructions，帮助你完成这项 set up。

#### [Dual-boot](https://www.theodinproject.com/lessons/foundations-installations#dual-boot)

Dual-booting 的意思是在你的 computer 上 installing 两个 operating systems，让你可以在 computer starts up 时选择 boot Linux 或 Windows。dual-booting 相比 VM 的优势在于，OS 可以 use 你的 computer 的全部 resources，从而带来 much faster operation。installing 一个 dual-boot system 可能存在一些风险，因为你在 changing 你的 hard drive partitions（除非你有一个专供 Linux 使用的 separate hard drive），不过，只要你慢慢来并仔细遵循 instructions，就完全没问题。不要尝试混用其他来源的 instructions。

#### [ChromeOS/ChromeOS Flex](https://www.theodinproject.com/lessons/foundations-installations#chromeoschromeos-flex)

这适用于拥有 Chromebook 或想在较旧的 hardware 上 install ChromeOS Flex 的 users。许多 Chromebooks 都有 built-in Linux support，在 development 方面 works well。

#### [WSL2 (advanced)](https://www.theodinproject.com/lessons/foundations-installations#wsl2-advanced)

WSL2 是一种特殊的 VM，让你可以在 Windows 内 run Linux directly。虽然它很 powerful，但它可能让初学者感到困惑，因为你在两个 operating systems 之间 working simultaneously，而且没有太多 visual separation。这意味着，相比某种 more clearly separated 的方式，例如使用 VirtualBox 的 VM 或 dual-booting，你更容易 interact with 错误的 OS。这就是为什么我们将它标为 advanced，并且不向不太了解 OSes 的初学者推荐它。一种 more clearly separated 的 Linux experience（例如 VirtualBox VM 或 dual-booting）会是 much more intuitive 的，也更不容易让你在没有意识到的情况下 interacting with 错误的东西。

请注意，WSL2 并不是 WSL1。对于 The Odin Project，我们仅 support WSL2。

### [Browser support](https://www.theodinproject.com/lessons/foundations-installations#browser-support)

对于 The Odin Project，我们仅 support Google Chrome 的 use。我们的 lessons use Google Chrome，而且它在 developers 和 consumers 中被广泛 used；我们给出的建议都是经过深思熟虑的。看看这个 [usage share of web browsers](https://en.wikipedia.org/wiki/Usage_share_of_web_browsers#Summary_tables)，了解其他人最常 using 的是什么。

Google Chrome includes powerful developer tools，你会在整个 curriculum 中 use 它们来 inspect、debug 和 test 你的 web applications。虽然其他 browsers 也有 similar tools，但我们的 instructions 和 screenshots 都会假定你正在 using Chrome。就像我们对 OS 的 support 一样，我们无法针对 using 其他 browsers 时出现的问题或差异 provide support。

### [Assignment](https://www.theodinproject.com/lessons/foundations-installations#assignment)

1.  如果你尚未 running 一个 supported environment，请遵循其中一份 installation guides 如下：
    
    *   [Virtual machine (推荐)](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/linux/virtual_machine.md "Linux virtual machine installation instructions (recommended option)") - 最容易且 most reliable 的入门方式。VM 在你当前的 OS 内 runs，例如 Windows。
    *   [Ubuntu/Windows dual-boot](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/linux/dual_boot.md "Ubuntu dual-boot instructions") - 在你的 computer 上 Install Ubuntu，作为与 Windows 并存的一个 separate OS。由于不需要 virtualization，很适合 lower-end systems。
    *   [ChromeOS/ChromeOS Flex](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/linux/chromeos.md "Linux installation instructions for ChromeOS") - 面向 Chromebook users 的 Instructions。
    *   [WSL2 (advanced)](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/linux/wsl2.md "WSL2 installation instructions (advanced option)") - 从 Windows 内部 Run Linux。由于 operating systems 之间存在 less clear separation，可能让初学者感到困惑。
    
    #### [Unsupported hardware and software](https://www.theodinproject.com/lessons/foundations-installations#unsupported-hardware-and-software)
    
    这个 curriculum 仅 supports using 一台 laptop、desktop 或 supported Chromebook。我们无法帮助你在 RaspberryPi 或任何其他 device 上 set up 一个 developer environment。只有当你尚**未** using **macOS**、**Ubuntu** 或 [Ubuntu 的一个 official flavor](https://ubuntu.com/desktop/flavours) 作为你的 operating system 时，你才需要 follow 其中一组 instructions。
    
    如果你已经在 using supported hardware 和 software，你可以直接 skip 到下面的 step 2。
    
2.  由于我们的 lessons use Google Chrome，而且 Chrome/Chromium 被 developers 和 consumers overwhelmingly used，我们提出的 recommendations 都是经过深思熟虑的。看看这份 [usage share of web browsers](https://en.wikipedia.org/wiki/Usage_share_of_web_browsers#Summary_tables)，了解其他人最常 using 什么。
    
    针对你的 operating system，Install Google Chrome：
    
    *   [Linux](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/chrome/linux.md "Google Chrome installation for Linux") - 适用于 VM 或 dual-booting users，**不**适用于 WSL2 users。
    *   [macOS](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/chrome/macos.md "Google Chrome installation for macOS")
    *   [WSL2](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/chrome/wsl2.md "Google Chrome installation for WSL2")
    
    #### [Chrome shortcuts](https://www.theodinproject.com/lessons/foundations-installations#chrome-shortcuts)
    
    Google Chrome 是你在整个 curriculum 中会一直 using 的最重要的 tools 之一。这个 reference 有许多 [你在 using Chrome 时可能会觉得有用的 common shortcuts](https://support.google.com/chrome/answer/157179?hl=en&co=GENIE.Platform%3DDesktop#zippy=%2Ctab-window-shortcuts)。
