# The Box Model

[原课页](https://www.theodinproject.com/lessons/foundations-the-box-model)

### [Introduction](https://www.theodinproject.com/lessons/foundations-the-box-model#introduction)

既然你已经理解了 HTML 和 CSS 的 basic syntax，我们就要认真起来了。你需要掌握的最重要的 CSS 技能是 _positioning_ 和 _layout_。Changing fonts 和 colors 是一项关键技能，但能够在 webpage 上 put 东西 exactly 在你想要的位置则更为关键。毕竟，你能找到多少个 webpages，其中每一个 element 都只是 stacked one on top of another 呢？

一旦你理解了几个关键 concepts，学习在 webpage 上 position elements 就没那么难了。遗憾的是，许多学习者为了尽快学到 JavaScript，匆匆学过 HTML 和 CSS，结果错过了这些 fundamental concepts。这会让人沮丧和痛苦（[也会带来有趣的 gifs](https://giphy.com/gifs/css-13FrpeVH09Zrb2)），因为如果你无法让自己的 elements stick 在 page 上所需的位置，再多的 JavaScript 技能也毫无意义。记住这一点，我们开始吧。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-the-box-model#lesson-overview)

本节提供你将在本课中学习的主题的总体 overview。

*   你将全面了解 _这个 box model_。
*   你将学习如何用 `margin`、`padding` 和 `borders` 确保 elements 具有恰当的 size。

### [这个 box model](https://www.theodinproject.com/lessons/foundations-the-box-model#the-box-model)

要熟练使用 CSS，你需要理解的第一个重要 concept 是 box model。它并不复杂，但现在跳过它会让你日后非常沮丧。

webpage 上的每一样东西都是一个 rectangular box。这些 boxes 里可以 have 其他 boxes，也可以 sit alongside one another。你可以像这样对 page 上的每个 element applying 一个 outline，大致了解这是如何运作的：

```css
* {
  outline: 2px solid red;
}
```

[![boxes](../raw/media/7e859685db515a03667c46a1ad6fc275effbb0c14240ea144f3a919d526b7247.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/c547923a86efaccb0fc71adf70fda2ea340b4cb1/foundations/html_css/css_foundations/the_box_model/imgs/boxes.png)

如果愿意，你可以使用 browser 的 inspector，通过 clicking “Elements” tab 内的 “Styles” panel 右上角的 `+` button，向这个 web page add 上面的 CSS。Boxes 里面还有 boxes！

[![lines](../raw/media/01eaec4f4f1fe1a1ef5ea325a63fd5524ef2ee76777a02a2cd8a6b3a38f699c6.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/c547923a86efaccb0fc71adf70fda2ea340b4cb1/foundations/html_css/css_foundations/the_box_model/imgs/odin-lined.png)

好吧，上面的 image 中或许有一些 circles…但在 layout 方面，它们像 rectangular boxes 一样 fit together，而不是像 circles。归根结底，laying out 一个 webpage 和 positioning 它所有的 elements，就是决定你将如何 nest 和 stack 这些 boxes。

这里唯一真正复杂的地方在于，你可以用 `padding`、`border` 和 `margin`，通过多种方式 manipulate 这些 boxes 的 size 以及它们之间的 space。指定阅读的文章会更深入地介绍这个 concept，但简单概括来说：

*   `padding` increases 一个 box 的 border 和这个 box 的 content 之间的 space。
*   `border` 在 margin 和 padding 之间 adds space (即使只有一两个 pixel)。
*   `margin` increases 一个 box 的 borders 与 adjacent boxes 的 borders 之间的 space。

务必仔细研读这些 diagrams。

[![the box model](../raw/media/863dcc1c9d5f11f71549818b03cdcdb39bcc14dfe41f727ec9b9521c2dc24eb6.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/c547923a86efaccb0fc71adf70fda2ea340b4cb1/foundations/html_css/css_foundations/the_box_model/imgs/box-model.png)

### [Assignment](https://www.theodinproject.com/lessons/foundations-the-box-model#assignment)

1.  [用 8 Minutes 学习 CSS Box Model](https://www.youtube.com/watch?v=rIO5326FgPE) 是对 box model、padding 和 margin 的简明 overview。现在就观看这个视频；其他所有内容都以它为基础。
2.  [box-sizing: border-box (简单!)](https://www.youtube.com/watch?v=HdZHcFWcAd8) 是对上面资源的补充，对 ‘box-sizing’ 有更清楚的解释。
3.  由于 box model concept 是极其基础的，让我们通过 [MDN 关于 box model 的课程](https://developer.mozilla.org/en-US/docs/Learn/CSS/Building_blocks/The_box_model)再深入了解一下。它涵盖的内容与上面的 video(s) 相同，还会向你介绍我们将在下一节课中进一步了解的 inline boxes。这篇文章在解释 elements 是如何 rendered 的时候，还提到了 inner 和 outer display types。
    
    你暂时不需要完全理解或记住那些细节。请仔细关注这些 examples，并花些时间使用它们的 in-browser editor 进行 experiment！
    
4.  这个 [CSS Tricks 关于 margins 的页面](https://css-tricks.com/almanac/properties/m/margin/)提供了更多关于 `margin` property 的信息，你会觉得这些信息很有用。具体来说，关于 `auto` 和 margin collapsing 的章节包含了你会想了解的内容。
