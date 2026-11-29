# Project: Etch-a-Sketch

[原课页](https://www.theodinproject.com/lessons/foundations-etch-a-sketch)

### [Introduction](https://www.theodinproject.com/lessons/foundations-etch-a-sketch#introduction)

在这个 project 中，你将 creating 一个相当有趣的玩具，来锻炼你的 DOM manipulation skills。你将 build 一个介于 sketchpad 和 Etch-A-Sketch 之间的 browser version。

这个 project 应该_不_容易。你可能得经常 Google，才能找到合适的 JavaScript methods 和 CSS 来 use——事实上，这正是目的所在！你_可以_用已经学过的 tools 来 build 这个东西。如果你觉得有需要，net 上有大量 resources，可以帮助你学习我们尚未讲过的内容。我们会带你了解基本的 steps，但实际 implement 它们就要靠你自己了。

如果你彻底卡住了，就来[我们的 Discord server](https://discord.gg/fbFCkYabZB)寻求帮助。会有人为你指明方向。

### [Assignment](https://www.theodinproject.com/lessons/foundations-etch-a-sketch#assignment)

别忘了尽早并经常 commit！你可以参考 [Commit Messages lesson](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/commit-messages)！

1.  按照我们关于[setting up 你的 project 的 GitHub repository](https://www.theodinproject.com/paths/foundations/courses/foundations/lessons/recipes#setting-up-your-projects-github-repository)的说明操作。
2.  Create 一个包含由 square divs 组成的 16x16 grid 的 webpage。
    *   通过 using JavaScript 来 Create 这些 divs。不要尝试在你的 HTML file 中手动 copying 和 pasting 它们来 create 它们！
    *   最好在一个“container” div 里面 put 你的 grid squares。这个 div 可以在你的 HTML file 中 written。
    *   Use Flexbox，让这些 divs 以 grid 的形式 appear（而不是每个 line 只有一个）。虽然名字如此，但不要忍不住去 research 或 use CSS Grid，因为它会在 foundations path 之后的一节课中讲授。这个 project 正是一个专门用来 practice Flexbox 的机会！
    *   要小心 borders 和 margins，因为它们可能 adjust 这些 squares 的 size！
    *   “天啊，为什么我的 grid 没有被 created???”
        *   你 link 你的 CSS stylesheet 了吗？
        *   Open 你的 browser 的 developer tools。
        *   Check 一下 JavaScript console 中是否有 errors。
        *   Check 你的“elements” panel，看看这些 elements 是否其实已经 shown up，只是不知为何处于 hidden 状态。
        *   放开手脚，在你的 JavaScript 中 add `console.log` statements，看看它是否确实在被 loaded。
3.  Set up 一个“hover” effect，使 grid divs 在你的 mouse passes over 它们时 change color，并像笔一样在你的 grid 中 leaving 一条 (pixelated) trail。
    *   **Hint**: “Hovering” 会在你的 mouse enters 一个 div 时发生，并在你的 mouse leaves 它时 ends。你可以为这两个 events 中的任意一个 set up event listeners，作为起点。
    *   有多种方法可以 change 这些 divs 的 color，包括：
        *   为这个 div Adding 一个新的 class。
        *   using JavaScript 来 Changing 这个 div 的 background color。
4.  在 screen 的顶部 Add 一个 button，它会向 user send 一个 popup，询问新 grid 每个 side 的 squares 的 number。一旦 entered，现有的 grid 就应该被 _removed_，并且一个新的 grid 应该被 generated _在与之前相同的 total space 中_ (例如，960px wide)，这样你就有了一个新的 sketch pad。
    *   **Tip**：为 user input Set 一个 maximum 为 100 的 limit。squares 的 larger number 会 results in 更多 computer resources 被 used，可能 causing 我们想要避免的 delays、freezing 或 crashing。
    *   看看 `prompt`s。
    *   你应该能够 enter `64`，并让一个全新的 64x64 grid pop up，而不 changing 所 used 的 pixels 的 total amount。
5.  Push 你的 project 到 GitHub！

#### [Extra credit](https://www.theodinproject.com/lessons/foundations-etch-a-sketch#extra-credit)

通过 introducing 一系列 modifications，来 Transform 一个 square 与 mouse interacting 时的 behavior。

1.  与其让整个 grid 中的 squares 都是 same color，不如在每次 interaction 时 randomize 这些 squares 的 RGB values。
2.  此外，implement 一个 progressive darkening effect，其中每次 interaction 都会 darkens 这个 square，幅度为 10%。目标是在仅 ten 次 interactions 内 achieve 一个 fully black（或 completely colored）的 square。
    *   **Hint**：这个 opacity CSS property 在这里很有用。要了解如何 use 它，请查看这篇[关于 opacity CSS property 的 MDN docs article](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)。

你可以选择完成这些 challenges 中的一个或两个，由你决定。
