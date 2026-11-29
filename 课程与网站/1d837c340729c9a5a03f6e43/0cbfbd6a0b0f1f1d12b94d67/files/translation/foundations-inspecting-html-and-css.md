# Inspecting HTML and CSS

[原课页](https://www.theodinproject.com/lessons/foundations-inspecting-html-and-css)

### [Introduction](https://www.theodinproject.com/lessons/foundations-inspecting-html-and-css#introduction)

能够 inspect 和 debug 你的 HTML 和 CSS 对 frontend development 至关重要。这节课将带我们了解 Chrome Dev Tools，它们让你能够查看有关你的 elements 和 CSS rules 的详细信息，并帮助你 finding 和 fixing 你的 code 中的 problems。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-inspecting-html-and-css#lesson-overview)

本节概述了你将在这节课中学习的主题。

*   你将知道如何 access 这个 element inspector。
*   你将知道如何 select 和 inspect 特定的 elements。
*   你将知道如何在 inspector 中 test out HTML 和 CSS。

### [这个 inspector](https://www.theodinproject.com/lessons/foundations-inspecting-html-and-css#the-inspector)

要 open up 这个 inspector，你可以 right-click on 某个 webpage 的任意 element，然后 click “Inspect”，或 press F12。现在就试一下，看看这个 page 上 used 的 HTML 和 CSS。

不要被你现在看到的所有 tools 吓到！在这节课中，我们想重点关注 Elements 和 Styles panels。

### [Inspecting elements](https://www.theodinproject.com/lessons/foundations-inspecting-html-and-css#inspecting-elements)

在 Elements panel 中，你可以看到你的 page 的完整 HTML structure。你可以 click on 这个 panel 中的任意一个 elements，来 select 那个特定的 element。你也可以 click on upper-left 的“element select” icon（如下图所示），然后 hover over 这个 page 上的任意 element。

[![Inspector Icon](../raw/media/d21ac7739130c47ed5952e3061cf0a0400a2549dbdd606f879274122d156fe25.jpg)](https://cdn.statically.io/gh/TheOdinProject/curriculum/e7ab90e044fba9f8ef9b5915c62221e2822b102b/foundations/html_css/css-foundations/inspecting-html-and-css/imgs/00.jpg)

当某个 element 被 selected 时，Styles tab 会 show 当前所有 applied 的 styles，以及任何正在被 overwritten 的 styles（由 text 上的 strikethrough indicated）。例如，如果你使用 inspector 来 click on [TOP homepage](https://www.theodinproject.com/home) 上“Your Career in Web Development Starts Here”这个 header 中的“Your”，你会在右侧看到当前正在 affecting 这个 element 的所有 styles，如下所示（不用担心 `var()` syntax，因为它与这里的内容无关）：

[![Overwritten style](../raw/media/543ba1611b224cabbd830e597619a719f2627227aaab14a7f3fe79667edd6e33.jpg)](https://cdn.statically.io/gh/TheOdinProject/curriculum/e7ab90e044fba9f8ef9b5915c62221e2822b102b/foundations/html_css/css-foundations/inspecting-html-and-css/imgs/01.jpg)

### [在 inspector 中 Testing styles](https://www.theodinproject.com/lessons/foundations-inspecting-html-and-css#testing-styles-in-the-inspector)

Styles panel 也允许你在 browser 中 edit styles directly。你可以在任何一个 selector 内 click，以 add 一条新的 rule，或 click on 已有的 attribute 或 value 来 alter 它。这样做时，webpage 会随着这些 changes 以 real-time 方式 responds。这不会 affect 你的 text editor 中的 source code，但对于 quickly testing out 各种 attributes 和 values 非常有用，而且无需反复 reload 这个 page。

### [Assignment](https://www.theodinproject.com/lessons/foundations-inspecting-html-and-css#assignment)

1.  阅读[官方 Chrome DevTools docs](https://developers.google.com/web/tools/chrome-devtools) 中的以下章节：
    
    *   [Devtools overview](https://developer.chrome.com/docs/devtools/overview/)：不要 navigate 到这里 linked 的任何其他 pages；只需熟悉 DevTools 中_哪些_ tools 是 available 的，而不必现在就学习如何 use 它们中的每一个。
    *   [Open Chrome DevTools](https://developer.chrome.com/docs/devtools/open/)：与我们上面介绍的内容类似，但还有一些不错的补充内容。
    *   [开始 Viewing 和 Changing 这个 DOM](https://developer.chrome.com/docs/devtools/dom/)：跳过任何 uses 这个 JavaScript console 的部分。
    *   [View 并 change CSS](https://developer.chrome.com/docs/devtools/css): 务必跟着所有 interactive instructions 一起操作！
