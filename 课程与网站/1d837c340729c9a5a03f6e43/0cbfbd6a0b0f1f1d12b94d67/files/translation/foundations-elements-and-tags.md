# Elements and Tags

[原课页](https://www.theodinproject.com/lessons/foundations-elements-and-tags)

### [Introduction](https://www.theodinproject.com/lessons/foundations-elements-and-tags#introduction)

HTML (HyperText Markup Language) defines webpages 的 structure 和 content。我们 use HTML elements 来 create 所有的 paragraphs、headings、lists、images 和 links，它们 make up 一个典型的 webpage。在这节课中，我们将探索 HTML elements 如何 work。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-elements-and-tags#lesson-overview)

这一节概述了你将在这节课中学习的主题。

*   解释 HTML tags 是什么。
*   解释 HTML elements 是什么。

### [Elements 和 tags](https://www.theodinproject.com/lessons/foundations-elements-and-tags#elements-and-tags)

一个 HTML page 上几乎所有的 elements 都只是 wrapped 在 opening 和 closing HTML tags 中的 content 片段。

HTML tags 是必不可少的 building blocks，它们 define 一个 webpage 的 structure 和 content。

Opening tags tell 这个 browser 这是一个 HTML element 的 start。它们由一个 keyword enclosed in angle brackets `<>` 构成。例如，一个 opening paragraph tag 看起来是这样的：`<p>`。

Closing tags tell 这个 browser 一个 element 在哪里 ends。它们与 opening tags 几乎相同；唯一的区别是，它们在 keyword 前有一个 forward slash。例如，一个 closing paragraph tag 看起来是这样的：`</p>`。

一个 full paragraph element 看起来是这样的：

```html
<p>some text content</p>
```

让我们逐一来看：

*   `<p>` 是这个 opening tag。
*   `some text content` represents 在 opening 和 closing tags 内 wrapped 的 content。
*   `</p>` 是这个 closing tag。

你可以将 elements 理解为容纳 content 的 containers。这些 opening 和 closing tags tell 这个 browser 这个 element contains 什么 content。这个 browser 随后可以 use 这些 information 来 determine 它应该如何 interpret 和 format 这些 content。

HTML 有一个 [庞大的 predefined tags 的 list](https://developer.mozilla.org/en-US/docs/Web/HTML/Element)，你可以 use 它们来 create 各种不同的 elements。为 content use correct tags 很重要。Using correct tags 可能对你的 sites 的两个方面产生很大影响：它们在 search engines 中如何 ranked；以及对于那些依赖 screen readers 等 assistive technologies 来 use internet 的 users 而言，它们有多 accessible。

为 content Using correct elements 的做法被称为 semantic HTML。我们将在后续课程中更深入地探索这一点。

### [Void Elements](https://www.theodinproject.com/lessons/foundations-elements-and-tags#void-elements)

有些 HTML elements 没有 closing tag。这些 elements 只有一个 single tag，例如：`<br>` 或 `<img>`。它们被称为 void elements，因为它们是 void 的，没有任何 content，里面什么也没有。没有 closing tag 就意味着它们不能像其他 tags 那样 wrap content。

你也可能看到它们被称为 self-closing tags。但那些只是末尾带有一个 forward slash(/) 的 void elements，例如：`<br />` 或 `<img />`。由于历史原因，你很可能会经常看到 self-closing tags 被 used。Browsers 能够正常 render 它们，但 HTML specification 的最新 version discourages 对它们的 use，并认为它们是 invalid 的。

### [Assignment](https://www.theodinproject.com/lessons/foundations-elements-and-tags#assignment)

1.  观看 Kevin Powell 的 [面向完全初学者的 HTML & CSS: HTML 是什么？](https://www.youtube.com/watch?v=X4sClFRMJ00)。
