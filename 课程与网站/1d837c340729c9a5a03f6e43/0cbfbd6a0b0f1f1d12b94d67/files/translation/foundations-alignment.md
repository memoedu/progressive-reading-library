# Alignment

[原课页](https://www.theodinproject.com/lessons/foundations-alignment)

### [Introduction](https://www.theodinproject.com/lessons/foundations-alignment#introduction)

到目前为止，我们用 flexbox 接触过的所有内容，都在所有 flex items 上 used 了 rule `flex: 1`，这让这些 items grow 或 shrink equally，以 fill 所有 available space。不过，很多时候这并不是想要的效果。Flex 对于 arranging 那些具有一个 specific size 的 items 也非常有用。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-alignment#lesson-overview)

这个 section 包含了你将在本 lesson 中学习的 topics 的总体 overview。

*   你将学习如何在一个 flex container 内 align items，既 vertically 也 horizontally。

### [Alignment](https://www.theodinproject.com/lessons/foundations-alignment#alignment)

我们来看一个 example。

查看这个 Pen [flex-alignment example](https://codepen.io/TheOdinProjectExamples/pen/MWoyBzR)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，发布于 [CodePen](https://codepen.io)。

到现在，你应该已经能够预测：如果你在这个 `.item` 上 put `flex: 1`，会发生什么。继续之前先试试看！

在 `.item` 上 Adding `flex: 1` 会让每个 items grow，以 fill 这个 available space；但如果我们希望它们 stay 在 same width，同时在 container 内 distribute 得 differently 呢？我们能做到！

从 `.item` 中 Remove `flex: 1`，并在 `.container` 上 add `justify-content: space-between`。这样做应该会得到类似下面的结果：

[![space between](../raw/media/13d42fec30361c18898268402f893e4ecced4fc3df7b01c68a3d920e4ffd2f7b.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/495704c6eb6bf33bc927534f231533a82b27b2ac/html_css/v2/foundations/flexbox/imgs/07.png)

`justify-content` 会沿着 **main axis** aligns items。这里有几个你可以 use 的 values。你将在 reading assignments 中学习其余的 values，不过现在先试着 changing 它为 `center`，这应该会沿着 main axis center 这些 boxes。

要 change 这些 items 沿 **cross axis** 的 placement，请 use `align-items`。试着通过在 `.container` 上 adding `align-items: center` 来 getting 这些 boxes 到这个 container 的 center。期望的结果如下：

[![centered](../raw/media/c7f72bb752b5c584e94f3b285290840764da7b36e0a2c8af3b6d17354ebfdf5b.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/495704c6eb6bf33bc927534f231533a82b27b2ac/html_css/v2/foundations/flexbox/imgs/08.png)

因为 `justify-content` 和 `align-items` 都是 based on 你的 container 的 main 和 cross axis，当你 change 一个 flex-container 的 flex-direction 时，它们的 behavior changes。例如，当你 change `flex-direction` 为 `column` 时，`justify-content` aligns vertically，而 `align-items` aligns horizontally。不过，最常见的 behavior 是 default，即 `justify-content` aligns items horizontally（因为这个 main axis defaults to horizontal），而 `align-items` aligns 它们 vertically。初学者学习 flexbox 时遇到的最大难点之一，就是当这种 behavior changes 时会感到困惑。

#### [Gap](https://www.theodinproject.com/lessons/foundations-alignment#gap)

flex 有一个非常有用的 feature，就是这个 `gap` property。在一个 flex container 上 Setting `gap`，会在 flex items 之间 adds 一个 specified space，类似于给这些 items 自身 adding 一个 margin。在上面的 centered example 中 Adding `gap: 8px`，会 produces 下面的结果。

查看这个 Pen [flex-alignment example](https://codepen.io/TheOdinProjectExamples/pen/qBjZyea)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，发布于 [CodePen](https://codepen.io)。

下面的阅读材料中还有更多内容需要学习，不过到这里，你肯定已经能看出 flexbox 有多么有用了。仅凭我们已经讲过的这些 properties，你就已经能够 put together 一些令人印象深刻的 layouts！

慢慢阅读这些材料。其中会复习一些我们已经讲过的内容，但也会讲得更深入，并涉及一些尚未提到的内容。现在不用因为想记住每一个小细节而感到太大压力；只要跟着这些 examples code along，并尽力理解使用 flexbox _可能_做到的一切。等你开始做 practice exercises 时，还得再次查阅这些资源，不过这完全没问题。这些东西用得越多，记得就越牢……而你会_不断地_使用它们。玩得开心！

### [Assignment](https://www.theodinproject.com/lessons/foundations-alignment#assignment)

1.  这份精美的 [Interactive Guide to Flexbox](https://www.joshwcomeau.com/css/interactive-guide-to-flexbox/) 介绍了你需要了解的所有内容。它会通过一些非常有趣且富有创意的 examples，帮助你巩固我们已经提到过的 concepts。花些时间看看这里的内容，其中有些到现在应该算是 review，但这里的 foundations 很重要！
2.  这份 [CSS Tricks “Guide to Flexbox”](https://css-tricks.com/snippets/css/a-guide-to-flexbox/) 是经典之作。其中的 images 和 examples 非常有帮助。建议你 review 1-3 这几部分以及 5 这一部分 (不用担心 media query 部分，我们会在后面的课程中介绍)，然后 bookmark 它，作为一份很棒的 cheat sheet，供日后查阅 (做 practice exercises 时记得放在手边)。
3.  完成 [Flexbox Froggy](https://flexboxfroggy.com/)，这是一个有趣的小游戏，可以用来练习通过 flexbox 来 moving things around。
4.  完成这些 exercises，它们位于我们的 [CSS exercises repository’s `foundations/flex` directory](https://github.com/TheOdinProject/css-exercises/tree/main/foundations/flex) (记住，instructions 在 README 中)，按以下顺序进行:
    
    *   `01-flex-center`
    *   `02-flex-header`
    *   `03-flex-header-2`
    *   `04-flex-information`
    *   `05-flex-modal`
    *   `06-flex-layout`
    *   `07-flex-layout-2`
    
    Note: 这些 exercises 的 Solutions 可以在每个 exercise 的 `solution` folder 中找到。
