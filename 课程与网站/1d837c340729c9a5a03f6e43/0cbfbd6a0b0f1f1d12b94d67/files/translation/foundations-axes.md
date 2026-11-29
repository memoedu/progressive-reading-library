# Axes

[原课页](https://www.theodinproject.com/lessons/foundations-axes)

### [Introduction](https://www.theodinproject.com/lessons/foundations-axes#introduction)

我们来看看，flex container 内的 items 的 orientation 如何能被 controlled using `flex-direction` property。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-axes#lesson-overview)

本节包含对你将在本课学习的主题的总体 overview。

*   你将了解 flex container 的 2 个“axes”。
*   你将学习如何 change 这些 axes，以便 arrange 你的 content，使其呈 columns 而不是 rows。

### [Axes](https://www.theodinproject.com/lessons/foundations-axes#axes)

flexbox 最令人困惑的地方在于，它既可以 work horizontally，也可以 vertically，而且有些 rules 会根据你正在 working 的 direction 而略有 change。 flex container 的 default direction 是 horizontal，也就是 `row`，但你可以 change 这个 direction 为 vertical，也就是 `column`。这个 direction 可以在 CSS 中像这样被 specified：

```css
.flex-container {
  flex-direction: column;
}
```

无论你正在 using 哪个 direction，你都需要把你的 flex-containers 想成具有 2 个 axes：main axis 和 cross axis。当 `flex-direction` 被 changed 时，正是这些 axes 的 direction 会 changes。在_大多数_情况下，`flex-direction: row` 会 puts main axis horizontal（left-to-right），而 `column` 会 puts main axis vertical（top-to-bottom）。

换句话说，在我们最早的 example 中，我们 put `display: flex` 在一个 div 上，它就 arranged 它的 children horizontally。这是对 `flex-direction: row` 的 demonstration，也就是 default setting。下面的 example 非常相似。如果你 uncomment 写着 `flex-direction: column` 的那一 line，那些 divs 就会 stack vertically。

查看 Pen \[flex-direction example\](https://codepen.io/TheOdinProjectExamples/pen/BaZKPdw)，作者为 TheOdinProject (\[@TheOdinProjectExamples\](https://codepen.io/TheOdinProjectExamples)) 位于 \[CodePen\](https://codepen.io)。

需要注意的是，在这个 example 中，如果我们 used shorthand `flex: 1`，`flex-direction: column` 就不会按预期 work。现在试一试（也就是去 change `flex: 1 1 auto;` 那一 line 上的 flex value）。你能想出为什么在 `flex: 1` 被 used 时它不会 work 吗？这些 divs 会 collapse，尽管它们在那里_显然_有一个被 defined 的 `height`。

原因在于，这个 flex shorthand expands `flex-basis` 为 `0`，这意味着所有 `flex-grow`ing 和 `flex-shrink`ing 都会从 `0` begin 它们的 calculations。Empty divs by default 有 0 height，因此，为了让我们的 flex items fill up 它们 container 的 height，它们实际上完全不需要有任何 height。

上面的 example 通过 specifying `flex: 1 1 auto` fixed 了这个问题，也就是 telling 这些 flex items 要 default 到它们的 given `height`。我们也可以通过 putting 一个 height 在 parent `.flex-container` 上，或者通过 using `flex-grow: 1` 而不是这个 shorthand 来 fixed 它。

另一个需要注意的细节：当我们 changed flex-direction 为 `column` 时，`flex-basis` refers to `height`，而不是 `width`。结合上下文，这可能很明显，但仍然需要留意。

我们稍微跑题了……我们刚才在谈 flex-direction 和 axes。回到正题，default behavior 是 `flex-direction: row`，它会 arranges things horizontally。之所以这通常能很好地 works，而无需 changing CSS 中的其他细节，是因为 block-level elements default to 它们 parent 的 full width。通过 using `flex-direction: column` 来 Changing things 为 vertical 会 adds complexity，因为 block-level elements default to 它们 content 的 height，而在这种情况下，_确实_没有 content。

在某些情况下，如果你正在 using 一种 written right-to-left 或甚至 vertically 的 language，`flex-direction` 的 behavior 可能会 change，不过在你准备好开始 making 一个使用 Arabic 或 Manchu 的 website 之前，不必担心这个问题。

### [Assignment](https://www.theodinproject.com/lessons/foundations-axes#assignment)

1.  像往常一样，MDN docs 会是你的首选，所以去看看 [MDN docs for `flex-direction`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-direction) 以及它们的 examples。
