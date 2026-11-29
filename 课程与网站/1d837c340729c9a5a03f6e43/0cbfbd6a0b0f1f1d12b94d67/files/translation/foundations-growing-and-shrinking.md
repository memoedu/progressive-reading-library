# Growing and Shrinking

[原课页](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking)

### [Introduction](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#introduction)

让我们更仔细地看看，在上一课中你在那些 flex items 上 put `flex: 1` 时，究竟发生了什么。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#lesson-overview)

本节包含你将在本课中学习的主题的总体 overview。

*   你将学习由 `flex` shorthand defined 的 3 properties，以及如何 use 它们 individually。

### [这个 flex shorthand](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#the-flex-shorthand)

这个 `flex` declaration 实际上是你可以在一个 flex item 上 set 的 3 properties 的 shorthand。这些 properties affect flex items 在其 container 内如何 size 自身。你之前已经见过一些 shorthand properties，但我们还没有正式 defined 它们。

> Shorthand properties 是让你可以 set 其他多个 CSS properties 的 values simultaneously 的 CSS properties。通过 Using 一个 shorthand property，你可以 write 更 concise（而且通常更 readable）的 stylesheets，节省时间和精力。
> 
> Source：[MDN 上的 Shorthand properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Shorthand_properties)

在这里，`flex` 实际上是 `flex-grow`、`flex-shrink` 和 `flex-basis` 的 shorthand。

[![flex shorthand](../raw/media/f260b0d46816c94fb4ca828ce7b832e161542df7dba5b78823cc04e5173ff443.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/0cc6b26bb0c4b94524369d327c97a8fb11e83b6b/foundations/html_css/flexbox/imgs/10.png)

在上面的 screenshot 中，`flex: 1` equates to：`flex-grow: 1`、`flex-shrink: 1`、`flex-basis: 0`。

#### [Flex-grow](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#flex-grow)

`flex-grow` expects 一个 single number 作为它的 value，而那个 number 被用作这个 flex-item 的“growth factor”。当我们在 container 内的每个 div 上 applied `flex: 1` 时，我们是在告诉每个 div 都要 grow same amount。结果就是每个 div 最终都有 exact same size。如果我们改为只在其中一个 divs 上 add `flex: 2`，那么那个 div 就会 grow to 其余那些的 size 的 2x。

在下面这个 example 中，这个 `flex` shorthand 中用于 `flex-shrink` 和 `flex-basis` 的 values 是按它们的 default values specified 的。

查看这个 Pen [flex-grow example](https://codepen.io/TheOdinProjectExamples/pen/YzQqvgK)，作者为 TheOdinProject（[@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)） 发布于 [CodePen](https://codepen.io)。

#### [Flex-shrink](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#flex-shrink)

`flex-shrink` 是 similar to `flex-grow` 的，但它 sets 一个 flex item 的“shrink factor”。只有当所有 flex items 的 size 是 larger than 它们的 parent container 时，`flex-shrink` 才会最终被 applied。例如，如果上面的 3 个 divs 有一个这样的 width declaration：`width: 100px`，而且 `.flex-container` 是 smaller than `300px` 的，那么我们的 divs 就必须 shrink to fit。

这个 default shrink factor 是 `flex-shrink: 1`，这意味着所有 items 都会 shrink evenly。如果你_不_想让一个 item shrink，那么你可以 specify `flex-shrink: 0;`。你也可以 specify higher numbers，让某些 items 以 higher rate than normal 的方式 shrink。

这里有一个 example。注意，我们还 changed 了 `flex-basis`，原因稍后会解释。如果你 shrink 你的 browser window，你会发现 `.two` 绝不会 gets smaller than 给定的 250px 的 width，尽管这个 `flex-grow` rule 本来会 specify 每个 element 都应当是 equally sized 的。

查看这个 Pen [flex-shrink example](https://codepen.io/TheOdinProjectExamples/pen/JjJXZVz)，作者为 TheOdinProject（[@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)） 发布于 [CodePen](https://codepen.io)。

这里需要注意的一个重要 implication 是，当你 specify `flex-grow` 或 `flex-shrink` 时，flex items 不一定会 respect 你给定的 `width` 的 values。在上面的 example 中，所有 3 divs 都被 given 一个 250px 的 width，但当它们的 parent 足够 big 时，它们就会 grow 来 fill 它。同样，当 parent 太 small 时，default behavior 是让它们 shrink to fit。这不是 bug，但如果你没有预料到，可能会对这种 behavior 感到困惑。

#### [Flex-basis](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#flex-basis)

`flex-basis` sets 一个 flex item 的 initial size，因此任何形式的 `flex-grow`ing 或 `flex-shrink`ing 都 starts from 那个 baseline size。这个 shorthand value defaults to `flex-basis: 0%`。我们在 `flex-shrink` example 中必须 change 它为 `auto`，是因为当 basis 被 set to `0` 时，那些 items 会 ignore 这个 item 的 width，而所有内容都会 shrink evenly。Using `auto` 作为 flex-basis 会让这个 item check for 一个 width declaration (`width: 250px`)。

#### [关于 flex-basis 的重要 note](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#important-note-about-flex-basis)

`flex-basis` 的 default value 与没有 given `flex-basis` 时 `flex` shorthand defines 它的方式有所不同。`flex-basis` 的实际 default value 是 `auto`，但当你在一个 element 上 specify `flex: 1` 时，它会 interprets 其为 `flex: 1 1 0`。如果你想_仅_ adjust 一个 item 的 `flex-grow`，可以 directly 这样做，无需使用 shorthand。或者，你可以写得更详细，使用完整的 3 value shorthand `flex: 1 1 auto`，这也 equivalent to using `flex: auto`。

#### [什么是 flex auto？](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#what-is-flex-auto)

你可能注意到了，我们在前面的 note 中提到了一个新的 flex shorthand `flex: auto`。不过，我们还没有全面介绍它。`flex: auto` 是 flex 的 shorthands 之一。当 `auto` 被 defined 为一个 flex keyword 时，它 equivalent to `flex-grow: 1`、`flex-shrink: 1` 和 `flex-basis: auto` 的 values，或 using 这个 flex shorthand 时的 `flex: 1 1 auto`。请注意，尽管名称是“auto”，`flex: auto` 并不是 using 这个 flex shorthand 时的 default value，这一开始可能会让人有点困惑。在阅读 assignment section 时，你会接触并进一步了解 `flex: auto` 及其潜在的 use-cases。

#### [在实践中](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#in-practice)

在实践中，你很可能不会为 `flex-grow`、`flex-shrink` 或 `flex-basis` 使用 complex values。通常，你最可能使用像 `flex: 1;` 这样的 declarations 来让 divs grow evenly，以及 `flex-shrink: 0` 来防止某些 divs shrinking。

你_确实_可以玩些花样，并 set up layouts，让其中一些 columns 按特定的 ratio relate to 彼此，因此知道你可以使用其他 values 是有用的，不过这些情况相对少见。

### [Assignment](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking#assignment)

1.  阅读 [W3C 的“7.1.1 ‘flex’ 的 Basic Values”](https://www.w3.org/TR/css-flexbox-1/#flex-common)，以了解常见 flex shorthand values 的 basic values。
2.  [MDN 关于 flex 的 documentation](https://developer.mozilla.org/en-US/docs/Web/CSS/flex) 概述了全部 flex shorthand values，也介绍了一些前一篇 article 尚未涉及的新 syntax。
