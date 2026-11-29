# Introduction to Flexbox

[原课页](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox)

### [Introduction](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#introduction)

你将会了解到，在 web page 上四处 move elements 有_许多_种方法。多年来，新的 methods 陆续得到 developed，而较早的一些做法已经不再流行。Flexbox 并非一直在 CSS 中 available - 它的首次亮相是_革命性的_。

许多 resources 因为它作为一种 technology 还比较新，而将它放在 curriculum 接近末尾的位置。但到了现在，它已成为许多 developers 用于 positioning elements 的 default 方式。Flexbox 将成为你的工具箱中最常用的 tools 之一，所以为什么不先学习它呢？

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#lesson-overview)

本 section 包含你将在本 lesson 中学习的 topics 的总体 overview。

*   你将学习如何使用 flexbox 来 position elements。
*   你将了解 flex containers 和 flex items。
*   你将学习如何 create 实用的 components 和 layouts，而不只是 stacking 和 centering items。

### [开始之前](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#before-we-get-started)

Flexbox layouts 可能会有点复杂。在之前的一节 lesson 中，你学习了如何使用你的 browser 的 developer tools 来 inspect 和 debug 相关内容。那些 tools 在接下来的 lessons 中对你会_至关重要_。如果某个东西没有按你预期的方式 behaving，那么在 developer tools 中 inspecting 它应该_每次_都是你的第一步。

Flexbox 不一定比我们目前讲过的其他 concepts 更难，但它_确实_有更多需要同时考虑的部分。在你学到最后、能够把所有内容串联起来之前，要运用你在最初这些 lessons 中学到的东西，会有些困难。随着学习的推进，请帮自己一个忙，**play with 所有的 code examples。**

当你学到本 section 末尾的 assignments 时，你几乎肯定需要回来 reference 这些 lessons (或我们与你分享的几个 resources)，但如果你慢慢来，并 experiment with 我们提供的所有 code examples，到那时你就会更清楚该去哪里查找。

### [让我们 flex!](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#lets-flex)

Flexbox 是一种用于 arrange items 为 rows 或 columns 的方式。这些 items 会根据你可以 define 的一些 rules 来 flex (即 grow 或 shrink)。首先，让我们看一个 demonstration。

#### [Interactive CodePens](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#interactive-codepens)

我们已在这些 lessons 中 embedded 了许多 interactive examples。学习过程中，花些时间 experiment with 它们，来巩固你对这些 concepts 的理解！

查看 Pen [第一个 flex example](https://codepen.io/TheOdinProjectExamples/pen/QWgNxrp)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，位于 [CodePen](https://codepen.io)。

我们很快就会详细了解这里发生了什么。不过现在，让我们通过 removing 包围它们的 `/*` 和 `*/` tags 来 uncomment 上方 Codepen 中的两条 flex related CSS declarations，然后查看 result。

#### [Comments](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#comments)

Comments 会 prevent 这个 browser 的 interpreting lines as code 行为，并被 wrapped 在特定的 tags 之间。CSS uses `/*` 作为 opening comment tag，以及 `*/` 作为 closing comment tag，而 HTML 和 JavaScript 有各自的 syntax。Commented out lines of code 可以通过 removing 包围 code 的 comment tags 来被 ‘re-enabled’。

所有 3 个 divs 现在都应该 arranged horizontally。如果你使用“1x”、“.5x”和“.25x” buttons 来 resize 这个 results frame，你还会看到这些 divs 会‘flex’。它们会 fill 这个 available area，并且各自 have equal width。

如果你在 HTML 的 `.flex-container` 内部 add 另一个 div，它就会在其他元素旁边 show up，而所有内容都会 flex，以 fit within 这个 available area。

#### [Opening CodePens externally](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#opening-codepens-externally)

如果你很难看清这个小型 embedded CodePen 中发生了什么，可以随时 click “Edit on CodePen”或“Fork on CodePen” button。这会让这个 example 进入一个 full-sized environment。后面的一些 examples 尤其适合这样做。

#### [Flex containers 和 flex items](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#flex-containers-and-flex-items)

正如你所见，flexbox 不只是单个 CSS property，而是一整套 properties 工具箱，你可以用这些 properties 来 put 东西到你需要它们的地方。其中一些 properties belong 在 _flex container_ 上，另一些则 go 在 _flex items_ 上。这是一个重要的 concept。

flex container 是任何在自身上 has `display: flex` 的 element。flex item 是任何 lives directly 在一个 flex container 内部的 element。

[![Element with 'display: flex' applied being a flex container and its children elements being its flex items](../raw/media/fbefd445296e6d12f7537eef34076e5c8b9ce2a92ee44b85b0aed6289ba3bbe9.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/b2a53579fcbec1cfde47646cc5a2b109cd7772cc/foundations/html_css/flexbox/imgs/03.png)

有点令人困惑的是，任何 element 都可以既是 flex container，_又_是 flex item。换句话说，你也可以在一个 flex item 上 put `display: flex`，然后使用 flexbox 来 arrange _它的_ children。

[![Flex container element with three flex item children inside, where one of them is also a flex container with its own flex item children](../raw/media/686cde3a283ca61ab2574306998f2e6126345b97f2ac409d6a17309ffe748387.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/495704c6eb6bf33bc927534f231533a82b27b2ac/html_css/v2/foundations/flexbox/imgs/04.png)

Creating 和 nesting 多个 flex containers 和 items，是我们 building up complex layouts 的主要方式。下面的 image 是_仅_使用 flexbox 来 arrange、size 和 place 各种 elements 而实现的。Flexbox 是一个_非常_强大的 tool。

[![Many separate and nested flex containers, with varying sizing and spacing of flex items, and varying flex directions](../raw/media/7f54e6e6a8b923f2ebdbb6d491fd76521004a1e65f3f90ef72d95cde62361318.png)](https://cdn.statically.io/gh/TheOdinProject/curriculum/1c08f76bfc94871a3e01bcc2488c82519335b5cd/foundations/html_css/flexbox/imgs/05.png)

### [Assignment](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox#assignment)

1.  惊喜！没有 assignment！你会在接下来的 lessons 中学到更多内容，所以继续加油。
