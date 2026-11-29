# Block and Inline

[原课页](https://www.theodinproject.com/lessons/foundations-block-and-inline)

### [Introduction](https://www.theodinproject.com/lessons/foundations-block-and-inline#introduction)

在上一课中，我们发现，不同的 display types 有 unique box models，而且我们可以通过 changing 这个 `box-sizing` property 来 modify 这个 box calculation。CSS 有两种 box types：`block` 和 `inline` boxes，它们 determine element behavior 和 interaction。这个 `display` property controls HTML elements 在 webpage 上如何 appear。我们将在本课中进一步探索它的各种 options。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-block-and-inline#lesson-overview)

本节概括介绍了你将在本课中学习的主题。

*   你将学习“Normal flow”。
*   你将学习 `block` 和 `inline` elements 之间的 difference。
*   你将学习哪些 elements default to `block`，哪些 elements default to `inline`。
*   你将学习什么是 divs 和 spans。

### [Block vs inline](https://www.theodinproject.com/lessons/foundations-block-and-inline#block-vs-inline)

到目前为止，你学过的大多数 elements 都是 block elements。 换句话说，它们的 default style 是 `display: block`。By default，block elements 会在 page 上 appear，stacked atop each other，每个新的 element 都 starting on 一个 new line。

然而，Inline elements 不会 start on 一个 new line。它们会 appear in line with 它们旁边所 placed 的任何 elements。inline element 的一个清楚的例子是 link，或 `<a>` tag。如果你在一个 text 的 paragraph 中间 stick 其中一个，[这个 link 就会 behave like 这个 paragraph 的一部分](https://www.youtube.com/watch?v=dQw4w9WgXcQ)。此外，padding 和 margin 在 inline elements 上 behave differently。一般来说，你不会想要尝试在 inline elements 上 put 额外的 padding 或 margin。

#### [中间地带 inline-block](https://www.theodinproject.com/lessons/foundations-block-and-inline#the-middle-ground-inline-block)

Inline-block elements behave like inline elements，但具有 block-style 的 padding 和 margin。`display: inline-block` 是一个值得了解的有用工具，但在实际使用中，如果你想 line up 一批 boxes，你很可能最终会更常选用 flexbox。下一课将深入介绍 Flexbox。

### [Divs 和 spans](https://www.theodinproject.com/lessons/foundations-block-and-inline#divs-and-spans)

在 building 一个 web page 时，并非每一块 content 都有特定的 semantic tag。有时，你只是需要一个可以让你 style 或 position 的 container！这就是 `div` 和 `span` 派上用场的地方。

一个 `div` 是一个 generic block-level container。它 behaves like 一个 rectangular section，by default，它 stretches across 它的 parent 的 full width，并且 starts on 一个 new line。通常，你会使用一个 `div`，在 page components 内 group related elements，例如 grouping cards、sections、sidebars 或 navigation bars。

在这种情况下，当你在一个 `div` 中 wrap content，并 give 它一个 `class` 或 `id` 时，你就 create 了一个便于 CSS layout 和 styling 的 hook！

查看 Pen [block-inline-lesson-div-example](https://codepen.io/TheOdinProjectExamples/pen/KKXXbwR)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) 发表于 [CodePen](https://codepen.io)。

一个 `span` 是一个 generic inline container。它在一行 text 内 sits，而且只 takes up as much space as 它的 content。与 `div` 不同，它不会 start on 一个 new line。当你只想 style 或 target 一个 sentence 的一部分时，就会使用 `span`。例如，当你想 highlight 单个 word，或为一个 phrase attach 一个 tooltip 时，你可以在一个 `span` 中 wrap 它，然后 add 一个 `class` 或 `id`，以便 CSS 能够 find 和 manipulate 它。

查看 Pen [block-inline-lesson-span-example](https://codepen.io/TheOdinProjectExamples/pen/abLLPor)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) 发表于 [CodePen](https://codepen.io)。

`div` 和 `span` 都不会像 semantic tags 那样为 content adds meaning，因为它们的存在是为了给你灵活的“building blocks”。关键 difference 在于它们在 layout 中如何 behave：`div` 作为一个 block-level element participates in 这个 flow，而 `span` 则 behaves as 一个 inline element。一旦理解了这一点，在它们之间做选择就很简单了！你可以在 grouping 和 positioning 较大的 blocks of content 时 use `div`，在对一个 line 内的小片段进行 styling 或 scripting 时 use `span`。

### [Assignment](https://www.theodinproject.com/lessons/foundations-block-and-inline#assignment)

1.  “Normal flow” 这个概念在 box-model 资料中有所暗示，但没有得到非常具体的说明。阅读 [MDN 的“Normal Flow”](https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Normal_Flow)，确保你理解 elements 如何 lay themselves out by default。
2.  W3 schools 的 [“HTML Block and Inline Elements”](https://www.w3schools.com/html/html_blocks.asp) 包含说明，以及所有 default block 和 inline elements 的列表。
3.  Digital Ocean 的 tutorial [“Inline vs Inline-block Display in CSS”](https://www.digitalocean.com/community/tutorials/css-display-inline-vs-inline-block) 中有几个很棒的 examples，阐明了 `inline` 和 `inline-block` 之间的 difference。
4.  完成 exercises，它们在我们的 [CSS exercises repository’s `foundations/block-and-inline` directory](https://github.com/TheOdinProject/css-exercises/tree/main/foundations/block-and-inline) (记住，instructions 在 README 中) 按以下顺序：
    
    *   `01-margin-and-padding-1`
    *   `02-margin-and-padding-2`
    
    Note：这些 exercises 的 Solutions 可以在每个 exercise 的 `solution` folder 中找到。
    
5.  还记得你在 HTML Foundations 部分为练习而 created 的那个 Recipe page 吗？嗯，它颇有些 _朴素_ 的样子，不是吗？让我们通过为它 adding 一些 CSS 来改善一下吧！
    *   具体如何 style 它完全由你决定，但你应该 use external CSS method（这次练习以及今后都应该如此）。你也应该尝试 use 上一课提到的几个 properties (color, background color, typography properties, 等)。花些时间尝试各种 properties，感受一下它们的作用。目前，完全不用担心能否让它看起来_好看_。这只是为了练习并习惯 writing CSS，而不是为了做出可以放在简历上展示的东西。
    *   我们还没有讲过如何为 `font-family` property use 一个 custom font，所以现在先看看 [CSS Fonts](https://www.w3schools.com/Css/css_font.asp)，其中列出了可供 use 的 generic font families；再看看 [CSS Web Safe Fonts](https://www.w3schools.com/cssref/css_websafe_fonts.asp)，其中列出了属于 web safe 的 fonts。Web safe 意味着这些 fonts 在几乎每台 computer 或每个 device 上都已 installed (但仍然务必 include 一个 generic font family 作为 fallback)。
