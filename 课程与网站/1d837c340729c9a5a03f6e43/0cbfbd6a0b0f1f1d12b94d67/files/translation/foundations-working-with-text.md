# Working with Text

[原课页](https://www.theodinproject.com/lessons/foundations-working-with-text)

### [Introduction](https://www.theodinproject.com/lessons/foundations-working-with-text#introduction)

web 上的大多数 content 都是 text-based，因此你会发现自己经常需要 work with HTML text elements。

在本课中，我们将学习你最可能 use 的 text-based elements。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-working-with-text#lesson-overview)

本节包含本课将学习的 topics 的总体 overview。

*   如何 create paragraphs。
*   如何 create headings。
*   如何 create bold text。
*   如何 create italicized text。
*   nested elements 之间的 relationships。
*   如何 create HTML comments。

### [Paragraphs](https://www.theodinproject.com/lessons/foundations-working-with-text#paragraphs)

你认为下面的 text 会在一个 HTML page 上 output 什么？

```html
<body>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor
  incididunt ut labore et dolore magna aliqua.

  Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris
  nisi ut aliquip ex ea commodo consequat.
</body>
```

它看起来像两个 paragraphs 的 text，因此你可能会期待它以那种方式 display。然而，情况并非如此，正如下方的 output 所示：

看看这个 Pen [no-paragraphs-example](https://codepen.io/TheOdinProjectExamples/pen/xxrKqeV)，作者是 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，发布于 [CodePen](https://codepen.io)。

当 browser 在你的 HTML 中 encounters 像这样的 new lines 时，它会 compress 它们，使它们变成一个 single space。这种 compression 的结果是，所有 text 都会被 clumped together，成为一个 long line。

如果我们想在 HTML 中 create paragraphs，就需要 use 这个 paragraph element，它会在我们的每个 paragraphs 之后 add 一个 new line。一个 paragraph element 是通过用一个 `<p>` tag 来 wrapping text content 而 defined 的。

对我们之前的 example 进行 Changing，使其 use paragraph elements，就能 fixes 这个问题：

看看这个 Pen [pargraph-example](https://codepen.io/TheOdinProjectExamples/pen/mdwbmdp)，作者是 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，发布于 [CodePen](https://codepen.io)。

### [Headings](https://www.theodinproject.com/lessons/foundations-working-with-text#headings)

Headings 与其他 HTML text elements 不同：它们会以比其他 text larger 且 bolder 的样式 displayed，以 signify 它们是 headings。

有 6 个不同的 headings 的 levels，从 `<h1>` 开始到 `<h6>`。heading tag 内的 number represents 那个 heading 的 level。largest 且 most important 的 heading 是 h1，而 h6 是处于 lowest level 的 tiniest heading。

Headings 被 defined 的方式与 paragraphs 非常相似。例如，要 create 一个 h1 heading，我们会在一个 `<h1>` tag 中 wrap 我们的 heading text。

查看 Pen [HTML-headings-example](https://codepen.io/TheOdinProjectExamples/pen/LYLPLbg)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，位于 [CodePen](https://codepen.io)。

Using heading 的 correct level 很重要，因为 levels 会为 content provide 一个 hierarchy。一个 h1 heading 应始终被 used 作为整个 page 的 heading，而 lower level headings 应被 used 作为 page 中 smaller sections 的 content 的 headings。

### [Strong element](https://www.theodinproject.com/lessons/foundations-working-with-text#strong-element)

这个 `<strong>` element makes text bold。它也会 semantically marks text as important；这会 affects tools，例如 screen readers，有 visual impairments 的 users 会依赖这些 tools 来 use 你的 website。某些 screen readers 的 tone of voice 会 change，以 communicate 一个 strong element 内 text 的 importance。要 define 一个 strong element，我们会在一个 `<strong>` tag 中 wrap text content。

你可以单独 use strong：

查看 Pen [HTML-single-strong-example](https://codepen.io/TheOdinProjectExamples/pen/qBjWXrB)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，位于 [CodePen](https://codepen.io)。

但你可能会发现自己更常 using strong element in combination with 其他 text elements，就像这样：

查看 Pen [HTML-strong-with-paragraph-exmample](https://codepen.io/TheOdinProjectExamples/pen/wvewqJr)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，位于 [CodePen](https://codepen.io)。

有时你会想 make text bold，却不 giving 它一个 important meaning。你会在 curriculum 后面的 CSS lessons 中学会如何这样做。

### [Em element](https://www.theodinproject.com/lessons/foundations-working-with-text#em-element)

这个 `<em>` element makes text italic。它也会 semantically places emphasis on 这个 text，这也可能 affect 诸如 screen readers 之类的事物。要 define 一个 emphasized element，请在一个 `<em>` tag 中 wrap 这个 text content。

要单独 use `<em>`：

查看 Pen [HTML-single-em-example](https://codepen.io/TheOdinProjectExamples/pen/wvewqpp)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，位于 [CodePen](https://codepen.io)。

同样，就像 strong element 一样，你会发现自己主要是与其他 text elements 一起 using 这个 `<em>` element：

查看 Pen [HTML-em-with-paragraph-example](https://codepen.io/TheOdinProjectExamples/pen/VwWZzyj)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，位于 [CodePen](https://codepen.io)。

### [Nesting 和 indentation](https://www.theodinproject.com/lessons/foundations-working-with-text#nesting-and-indentation)

你可能已经注意到，在本 lesson 的所有 examples 中，我们都会 indent 那些位于其他 elements 内的 elements。这称为 nesting elements。

当我们 nest elements within 其他 elements 时，我们会在它们之间 create 一个 parent 和 child relationship。这些 nested elements 是 children，而它们 nested within 的那个 element 是 parent。

在下面的 example 中，body element 是 parent，而 paragraph 是 child:

查看这个 Pen [HTML-nesting-parent-child](https://codepen.io/TheOdinProjectExamples/pen/oNwjEvO)，由 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) 发布于 [CodePen](https://codepen.io)。

就像人与人之间的关系一样，HTML parent elements 可以 have 许多 children。 处于 same level of nesting 的 Elements 被视为 siblings。

例如，下面 code 中的两个 paragraphs 是 siblings，因为它们都是 body element 的 children，而且彼此处于 same level of nesting:

查看这个 Pen [HTML-nesting-siblings](https://codepen.io/TheOdinProjectExamples/pen/ZEybrYx)，由 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) 发布于 [CodePen](https://codepen.io)。

我们使用 indentation，让 level of nesting 对我们自己以及将来会使用我们 HTML 的其他 developers 来说是 clear 且 readable 的。在我们的 examples 中，我们已按每个 nesting level two spaces 的方式 indented 所有 child elements。

当我们以后开始用 CSS styling 我们的 HTML，并用 JavaScript adding behavior 时，elements 之间的 parent、child 和 sibling relationships 会变得重要得多。不过，目前重要的只是了解 elements 之间如何 related 的 distinction，以及用于 describe 它们的 relationships 的 terminology。

### [HTML comments](https://www.theodinproject.com/lessons/foundations-working-with-text#html-comments)

HTML comments 对 browser 并不 visible；它们让我们能够在自己的 code 上 _comment_，这样其他 developers 或未来的我们就能阅读它们，并了解 code 中可能不够清楚的内容的一些 context。

为了 write 一个 HTML comment，我们只需用 `<!--` 和 `-->` tags enclose 这个 comment。例如:

查看这个 Pen [HTML-comments-example](https://codepen.io/TheOdinProjectExamples/pen/abwoyBg)，由 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) 发布于 [CodePen](https://codepen.io)。

#### [VSCode keyboard shortcut](https://www.theodinproject.com/lessons/foundations-working-with-text#vscode-keyboard-shortcut)

如果你觉得 typing out comments syntax 很累，下面的 shortcut 会帮助你快速 create 一个新的 comment、convert 任意 line to 一个 comment，或 uncomment 任意 line:

*   Mac Users: `Cmd` + `/`
*   Windows 和 Linux Users: `Ctrl` + `/`

重要的是要知道，这些 shortcuts 适用于 English keyboard layout，并不一定能在其他 non-English layouts 下 work。我们相信你能找到适合自己 keyboard layout 的这些 shortcuts 的 equivalents。

### [Assignment](https://www.theodinproject.com/lessons/foundations-working-with-text#assignment)

1.  观看 Kevin Powell 的 [HTML Paragraph 和 Headings Video](https://www.youtube.com/watch?v=yqcd-XkxZNM&t=35s)。
2.  观看 Kevin Powell 的 [HTML Bold 和 Italic Text Video](https://www.youtube.com/watch?v=gW6cBZLUk6M&t=5s)。
3.  为了练习在 HTML 中 working with text，请 create 一个简单的 blog article page，它 uses 不同的 headings，uses paragraphs，并且 paragraphs 中有一些 text 是 bolded 和 italicized。你可以 use [Lorem Ipsum](https://en.wikipedia.org/wiki/Lorem_ipsum) 来 generate dummy text，在你 build 自己的 sites 时用它代替 real text。VS Code includes 一个为你 generate lorem ipsum 的 shortcut。要 trigger 这个 shortcut，请在你想要 dummy text 的 line 上 type `lorem`，然后 press `Enter` key，瞧，你已经顺利 generated dummy text 了。
