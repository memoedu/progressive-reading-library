# Text Editors

[原课页](https://www.theodinproject.com/lessons/foundations-text-editors)

### [Introduction](https://www.theodinproject.com/lessons/foundations-text-editors#introduction)

无论你是哪种 developer，text editor 无疑都是最常被 used 的 developer tool。一个好的 text editor 可以通过 real-time code checking、syntax highlighting 和 automatic formatting，帮助你 write 更好的 code。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-text-editors#lesson-overview)

这个 section 包含你将在本 lesson 中学习的 topics 的 general overview。

*   code editors 是什么。
*   为什么 code editors 对 development 如此有用。
*   Installing Visual Studio Code (VSCode)。

### [我为什么不能 use Microsoft Word？](https://www.theodinproject.com/lessons/foundations-text-editors#why-cant-i-use-microsoft-word)

Rich text editors，例如 Microsoft Word 和 LibreOffice Writer，非常适合写论文，但那些使它们擅长 creating 美观的 formatted documents 的 features，也使它们不适合 writing code。用这些 rich text editors created 的一个 document 中，除了 embedded 在 file 中的 text，还有其他内容。这些 files 还 contain 关于如何在 screen 上 display 这些 text 的 information，以及关于如何 display 那些 embedded 到 document 中的 graphics 的 data。相比之下，plain text editors，例如 VSCode 和 Sublime，不会 save 任何额外的 information。仅 Saving 这些 text，就能让其他 programs，例如 Ruby 的 interpreter，以 code 的形式 read 并 execute 这个 file。

### [Code editors](https://www.theodinproject.com/lessons/foundations-text-editors#code-editors)

你可以将 code editors 视为 specialized web development tools。它们是 highly customizable 的，并提供许多能让你更轻松的 features。最糟糕的事莫过于花了两个小时试图弄清楚你的 program 为什么没有 working，结果才意识到自己漏掉了一个 closing bracket。Plugins、syntax highlighting、auto-closing of brackets and braces，以及 linting，只是 using 一个 code editor 的部分好处。有许多 text editors 可供选择，但我们建议从 Visual Studio Code 开始。

**Visual Studio Code**，通常简称 VSCode，是一个出色的 free code editor。它拥有出色的 add-on support 和很棒的 Git integration。VSCode 是 Odin 的 students 和 moderators 中最受欢迎的 code editor，因此在社区中很容易找到 support。

你 use 哪个 editor 通常取决于个人偏好，但在本 course 中，我们会假定你正在 using VSCode，因为它是 free 的、容易 use，而且在每个 operating system 上 works 的方式都基本相同。请记住，这意味着如果你在 curriculum 中 using VSCode 之外的其他 text editor，你将无法获得帮助。

提醒一下，如果你正在 using 一个 **virtual machine**，你应该 install VSCode **在你的 VM 上**。你也可以在你的 host（即你的 Windows main OS）上 install 它，但要确保你的 VM 内有这个关键的 tool。

### [Assignment](https://www.theodinproject.com/lessons/foundations-text-editors#assignment)

1.  根据你正在 running 的 OS，遵循下面相应的 VSCode installation guide：
    
    *   [Linux](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/text_editors/linux.md "VSCode installation for Linux")
    *   [macOS](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/text_editors/macos.md "VSCode installation for macOS")
    *   [WSL2](https://github.com/TheOdinProject/curriculum/blob/main/foundations/installations/installation_guides/text_editors/wsl2.md "VSCode installation for WSL2")
    
    今后，如果你遇到任何有关 VSCode 的问题，或想进一步了解某些 features，请查阅 [VSCode docs](https://code.visualstudio.com/docs)。你还可以在 VSCode 中 use 许多 keyboard shortcuts，其中一些可能 specific to 你的 OS，你可以在需要时查找。
    
2.  熟悉 VSCode 能让你节省时间并提高效率。观看这个[面向初学者的 VSCode Tutorial 视频](https://youtu.be/ORrELERGIHs?t=103)，你就会了解 VSCode 提供的所有 features。不必担心是否要实际 coding along，只需留意整个视频中 VSCode 是如何被 used 的。
3.  Disable 这个 Copilot AI code completion feature，它在 Visual Studio Code 中是 enabled by default 的。在 VSCode 中，open 这些 settings (`File > Preferences > Settings`)，search for “Disable AI Features”，然后 check 相同标题下的那个 box。要了解 The Odin Project 为什么认为你应该 disable 这个 feature，请重新阅读 Motivation and Mindset lesson 中的 section [关于 AI code generation 的一则 note](https://www.theodinproject.com/lessons/foundations-motivation-and-mindset#a-note-on-ai-code-generation)。
