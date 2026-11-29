# The Cascade

[原课页](https://www.theodinproject.com/lessons/foundations-the-cascade)

### [Introduction](https://www.theodinproject.com/lessons/foundations-the-cascade#introduction)

在上一课中，我们介绍了基本的 CSS syntax 和 selectors。现在，是时候将我们对 selectors 的了解与 CSS 中的 _C_——cascade 结合起来了。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-the-cascade#lesson-overview)

本节包含你将在本课中学习的主题的总体 overview。

*   cascade 的作用。
*   Specificity 与 combining CSS selectors。
*   inheritance 如何 affects 某些 properties。

### [CSS 的 cascade](https://www.theodinproject.com/lessons/foundations-the-cascade#the-cascade-of-css)

有时，我们可能有彼此 conflict 的 rules，最终得到一些意料之外的 results。“但我希望_这些_ paragraphs 是 blue，为什么它们却和其他这些 paragraphs 一样是 red？！”尽管这可能令人沮丧，但理解这一点很重要：CSS 并不会故意违背我们的意愿_做_事。CSS 只会做我们让它做的事。一个例外是 browser 所 provided 的 default styles。这些 default styles 会因 browser 而异，这也解释了为什么某些 elements 会在自身与其他 elements 之间 create 一个 large “gap”，或者为什么 buttons 会呈现出那样的外观，尽管我们没有 writing 任何 CSS rules 来那样 style 它们。

因此，如果你遇到这样的意外 behavior，原因要么是这些 default styles，要么是不了解某个 property 如何 works，要么是不了解这个叫作 cascade 的小东西。

cascade determines 哪些 rules 实际会 applied 到我们的 HTML。cascade 会 uses 不同的 factors 来 determine 这一点。我们将考察其中三个 factors，希望这能帮助你避免那些令人沮丧的“我讨厌 CSS”的时刻。

#### [Origin](https://www.theodinproject.com/lessons/foundations-the-cascade#origin)

Browsers 经常为许多 elements implement 自己的 default styles，例如 emboldening headings 或 putting borders around buttons 等。我们将在后续课程中深入了解 browser default styles，以及如何 managing browsers 之间的 differences，但目前，最重要的是知道，_你的_ CSS takes priority over 任何 browser default CSS。如果一个 button 有来自 browser 和你的 custom CSS 的 multiple `border` values，你的 CSS 总会 override browser 所 set by default 的内容。

#### [Specificity](https://www.theodinproject.com/lessons/foundations-the-cascade#specificity)

即使已经 favoring 你的 CSS 而非任何 browser default styles，你的 CSS 中仍然可能有 multiple rules，它们 target 同一个 element。在这种情况下，more specific 的 CSS declarations 将 take precedence over 那些 less specific 的。我们在上一课中介绍过的 Inline styles，compared to selectors 时具有 highest specificity，而每种 selector 都有自己的 specificity level，这会 contributes to 一个 declaration 有多 specific。其他 selectors 也会 contribute to specificity，但我们这里只关注到目前为止介绍过的那些：

1.  ID selectors（most specific selector）
2.  Class selectors
3.  Type selectors

Specificity 只有在一个 element 有 multiple, conflicting declarations targeting 它时，才会被 taken into account，有点像 tie-breaker。一个 ID selector 总会 beat 任意数量的 class selectors，一个 class selector 总会 beat 任意数量的 type selectors，而一个 type selector 总会 beat 任意数量的 less specific selectors。如果 comparing specificity 不能 determine 胜出者，就 compare 同一 category（ID、class 或 type selectors）中的 selectors 的 number。具有 more selectors 的 rule takes precedence。

我们来看几个简短的 examples，以 visualize specificity 如何 works。 请 Consider 以下 HTML 和 CSS code：

```html
<!-- index.html -->

<div class="main">
  <div class="list subsection">Red text</div>
</div>
```

```css
/* rule 1 */
.subsection {
  color: blue;
}

/* rule 2 */
.main .list {
  color: red;
}
```

在上面的例子中，两条 rules 都只在 using class selectors，但 rule 2 是 more specific，因为它在 using 更多 class selectors，所以 `color: red` declaration 会 take precedence。

现在，我们稍微改动一下：

```html
<!-- index.html -->

<div class="main">
  <div class="list" id="subsection">Blue text</div>
</div>
```

```css
/* rule 1 */
#subsection {
  color: blue;
}

/* rule 2 */
.main .list {
  color: red;
}
```

在上面的例子中，尽管 rule 2 的 class selectors 比 ID selectors 多，rule 1 仍然是 more specific，因为 ID beats class。在这种情况下，`color: blue` declaration 会 take precedence。

再复杂一点：

```html
<!-- index.html -->

<div class="main">
  <div class="list" id="subsection">Red text on yellow background</div>
</div>
```

```css
/* rule 1 */
#subsection {
  background-color: yellow;
  color: blue;
}

/* rule 2 */
.main #subsection {
 color: red;
}
```

在这最后一个例子中，第一条 rule uses 一个 ID selector，而第二条 rule combines 一个 ID selector 与一个 class selector。因此，两条 rule 都没有在 using 比另一条 more specific 的 selector。cascade 随后 checks 每种 selector type 的 number。两条 rules 都只有一个 ID selector，但 rule 2 除了 ID selector 以外，还有一个 class selector，所以 rule 2 具有 higher specificity！

虽然 `color: red` declaration 会 take precedence，但 `background-color: yellow` declaration 仍然会被 applied，因为没有与它 conflicting 的 declaration。

#### [并非所有内容都会 adds to specificity](https://www.theodinproject.com/lessons/foundations-the-cascade#not-everything-adds-to-specificity)

在 comparing selectors 时，你可能会遇到 universal selector（`*`）以及 combinators（`+`、`~`、`>` 和一个 empty space）的 special symbols。对于其中你尚未见过的部分，我们会在后面的课程中讲解，所以现在不必深入研究。核心 concept 是：这些 symbols 并不会 inherently convey 任何 additional specificity。

```css
/* rule 1 */
.class.second-class {
  font-size: 12px;
}

/* rule 2 */
.class .second-class {
  font-size: 24px;
}
```

这里，rule 1 和 rule 2 具有 same specificity。Rule 1 uses 一个 chaining selector（没有 space），而 rule 2 uses 一个 descendant combinator（即 empty space）。但两条 rules 都有两个 classes，而且 combinator symbol 本身并不会 add to specificity。

```css
/* rule 1 */
.class.second-class {
  font-size: 12px;
}

/* rule 2 */
.class > .second-class {
  font-size: 24px;
}
```

这个例子说明的也是同一回事。即使 rule 2 在 using 一个 child combinator（`>`），这也不会 change specificity value。两条 rules 仍然都有两个 classes，所以它们具有 same specificity values。

```css
/* rule 1 */
* {
  color: black;
}

/* rule 2 */
h1 {
  color: orange;
}
```

在这个例子中，rule 2 会具有 higher specificity，而 `orange` value 会对这个 element take precedence。Rule 2 uses 一个 type selector，它具有 lowest specificity value。但 rule 1 uses universal selector（`*`），它没有 specificity value。

#### [Rule order](https://www.theodinproject.com/lessons/foundations-the-cascade#rule-order)

假设在考虑过所有其他因素之后，仍然有多条 conflicting rules targeting 某个 element。cascade 如何 determine 要 apply 哪条 rule 呢？

哪条 rule 是在 _last_ defined 的，哪条就胜出。

```css
/* styles.css */

.alert {
  color: red;
}

.warning {
  color: yellow;
}
```

对于同时具有 `alert` 和 `warning` classes 的 element，specificity 是相同的（两条 rule 都不比另一条 more specific）。由于 `.warning` rule 是最后 defined 的，而且没有其他因素能够 determine 要 apply 哪条 rule，因此它就是会被 applied to 这个 element 的那一条。

#### [Inheritance](https://www.theodinproject.com/lessons/foundations-the-cascade#inheritance)

Inheritance refers to 某些 CSS properties：如果它们没有 directly applied to 某个 element（无论来自我们自己的 custom CSS，还是 browser 的 default CSS），就会 inherited from 该 element 的 parent。Typography-based properties（`color`、`font-size`、`font-family` 等）通常会被 inherited，而大多数其他 properties 则不会。你可以查看某个 property 在 MDN 上的 docs，并前往 **Formal Definition** 部分，了解它是否会被 inherited。例如，[CSS `color` property formal definition](https://developer.mozilla.org/en-US/docs/Web/CSS/color#formal_definition) 表明 `color` 是一个 inherited property，而 [`display` property formal definition](https://developer.mozilla.org/en-US/docs/Web/CSS/display#formal_definition) 表明 `display` 不是。

只有当某个 element 尚未被 directly given 一个用于 inheritable style 的 value 时，这才会起作用。例如：

```html
<div id="parent">
  <div class="has-own-color"></div>
  <div class="no-own-color"></div>
</div>
```

```css
#parent {
  color: red;
}

.has-own-color {
  color: blue;
}
```

具有 `has-own-color` class 的 div 会有 `color: blue` 被 set，因为它被 `.has-own-color` rule directly targeted。无论 targeting ancestor elements（如 `#parent`）的任何 selectors 具有怎样的 specificity，Inheritance 在这里都完全不会起作用。

然而，具有 `no-own-color` class 的 div 并没有经由任何 rule 被 given directly 一个 `color` property。由于 `color` 是一个 inheritable property，它不会 using 该 property 的 initial value，而会 use 它的 parent 所 uses 的值。在这种情况下，那就是具有 `parent` ID 的 div，它有经由 `#parent` rule directly applied 的 `color: red`。因此，具有 `no-own-color` class 的 div 也会有 red text color，即使我们没有 directly give 它那个 color。

### [Assignment](https://www.theodinproject.com/lessons/foundations-the-cascade#assignment)

1.  [这个 CSS Cascade](https://2019.wattenberger.com/blog/css-cascade) 是一篇很棒的 interactive 阅读材料，更详细地介绍了其他会 affect 哪些 CSS rules 最终实际被 applied 的 factors。
2.  完成 exercise，它位于我们的 [CSS exercises repository’s `foundations/cascade` directory](https://github.com/TheOdinProject/css-exercises/tree/main/foundations/cascade) （记住，instructions 在 README 中）：
    
    *   `01-cascade-fix`
    
    Note：这些 exercises 的 Solutions 可以在每个 exercise 的 `solution` folder 中找到。
