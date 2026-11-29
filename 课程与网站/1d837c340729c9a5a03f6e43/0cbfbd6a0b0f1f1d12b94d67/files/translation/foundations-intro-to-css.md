# Intro to CSS

[原课页](https://www.theodinproject.com/lessons/foundations-intro-to-css)

### [Introduction](https://www.theodinproject.com/lessons/foundations-intro-to-css#introduction)

在上一课中，你学习了如何 write HTML，而这些 HTML determines 一个 web page 如何被 structured。下一步是用一些 _style_ 让那个 structure 看起来美观，而这正是 CSS 的用途。在接下来的几节课中，我们将重点介绍一些我们认为属于基础的 CSS concepts 的内容，这些是每个人从一开始就应该了解的东西——无论他们是刚刚入门，还是需要复习。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-intro-to-css#lesson-overview)

这一节概述了你将在本课中学习的主题。

*   借助 CSS 来 Adding styles to HTML。
*   如何 use `class` 和 `id` attributes。
*   不同的 CSS selectors 如何 work。

### [Adding CSS to HTML](https://www.theodinproject.com/lessons/foundations-intro-to-css#adding-css-to-html)

在学习如何 write CSS rules 之前，我们先来 link 一个 CSS file 到我们的 `index.html`，这样你就能对本课中的每一个 example 进行 experiment。

有三种方式可以 add CSS to HTML：

*   External CSS
*   Internal CSS
*   Inline CSS

我们暂时重点介绍 external CSS，因为这是你最常使用的方式。其余两种方式将在本课稍后介绍。

#### [External CSS](https://www.theodinproject.com/lessons/foundations-intro-to-css#external-css)

External CSS 是你最常遇到的方式，它涉及为 CSS creating 一个 separate file，并在 HTML 内部 linking 它。

```html
<!-- index.html -->

<head>
  <link rel="stylesheet" href="styles.css">
</head>
```

首先，我们在 HTML file 的 opening 和 closing `<head>` tags 内部 add 一个 void `<link>` element。`href` attribute 是 CSS file 的 location；在我们的情况中，这是一个通向它、relative to HTML file 的 location 的 path（但也可能是类似于一个指向在其他地方 hosted 的 stylesheet 的 URL）。在上面的 example 中，我们假定两个 files 都 located 在 same directory 中。`rel` attribute 是 required，而且它 specifies HTML file 与 linked file 之间的 relationship。

然后，我们在你的 `index.html` file 所在的 same directory 中 create 一个 empty `styles.css` file。我们会在下一节开始 adding CSS rules 到这个 file。

#### [CSS file names](https://www.theodinproject.com/lessons/foundations-intro-to-css#css-file-names)

`styles.css` 只是我们在这里选用的 file name。只要 file type 是 `.css`，你就可以随意 name 这个 file；“style” 或 “styles” 只是最常用的名称。

这种方法有以下几个优点：

1.  它 keeps 我们的 HTML 和 CSS separated，因此 HTML file 会 smaller，整体看起来也 cleaner。
2.  我们只需要在_一个_地方 edit CSS，这对于拥有许多 pages、且这些 pages 都 share 相似 styles 的 websites 来说尤其方便。

为了帮助我们学习如何 write CSS rules，我们先在同一个 directory 中 create 一个 `index.html` file（包含通常的 boilerplate）以及一个 `styles.css` file，然后按照上面的说明 link 这两个 files。

### [Basic syntax](https://www.theodinproject.com/lessons/foundations-intro-to-css#basic-syntax)

在最 basic 的层面，CSS 由各种 rules 组成。每个 rule 由一个 selector（稍后会进一步介绍）和一个 declarations 的 semicolon-separated list 组成，而其中每个 declarations 又由一个 property–value pair 组成。

[![Basic CSS syntax](../raw/media/e06f0f3b99b1f00a8c836a92e83cdc5999302972b834a1cfd8b747882870eb76.jpg)](https://cdn.statically.io/gh/TheOdinProject/curriculum/05ce472eabf8e04eeb2cc9139e66db884074fd7d/foundations/html_css/css-foundations/imgs/00.jpg)

#### [Semantic HTML](https://www.theodinproject.com/lessons/foundations-intro-to-css#semantic-html)

一个 `<div>` 是 basic HTML elements 之一。它是一个 empty container。通常，对于你的 projects 中的 content，最好 use 其他 tags，例如 `<h1>` 或 `<p>`，但随着我们进一步学习 CSS，你会发现，很多时候你需要的只是一个供其他 elements 使用的 container。为了简便，我们的许多 exercises use plain`<div>`s。后续课程会更深入地讲解何时适合 use 各种 HTML elements。

### [Selectors](https://www.theodinproject.com/lessons/foundations-intro-to-css#selectors)

Selectors refer to 那些 CSS rules apply 的 HTML elements；它们就是每个 rule 实际“selected”的对象。下面的 subsections 并未涵盖所有可用的 selector，但其中介绍的是最常见的，也是你应该先熟悉如何使用的。

在逐一学习每个 example 时，可以通过在各自的 files 中 adding HTML 和 CSS 来动手尝试，看看 results。

#### [Universal selector](https://www.theodinproject.com/lessons/foundations-intro-to-css#universal-selector)

这个 universal selector 会 select 每种 type 的 elements（也就是整个 document），因此得名“universal”，它的 syntax 就是一个简单的 asterisk。在下面的 example 中，每个 element 都会有 `color: purple;` style applied。

```css
* {
  color: purple;
}
```

#### [Type selectors](https://www.theodinproject.com/lessons/foundations-intro-to-css#type-selectors)

一个 type selector（或 element selector）会 select 给定 element type 的所有 elements，而 syntax 就是 element 的 name：

```html
<!-- index.html -->

<div>Hello, World!</div>
<div>Hello again!</div>
<p>Hi...</p>
<div>Okay, bye.</div>
```

```css
/* styles.css */

div {
  color: white;
}
```

这里，全部三个 `<div>` elements 都会被 selected，而那个 `<p>` element 则不会。

#### [Class selectors](https://www.theodinproject.com/lessons/foundations-intro-to-css#class-selectors)

Class selectors 会 select 具有给定 class 的所有 elements，而 class 只是你在一个 HTML element 上 place 的一个 attribute。下面介绍如何在一个 HTML tag 上 add 一个 class，并在 CSS 中 select 它：

```html
<!-- index.html -->

<div class="alert-text">Please agree to our terms of service.</div>
```

```css
/* styles.css */

.alert-text {
  color: red;
}
```

请留意 class selectors 的 syntax：一个 period，immediately followed by class attribute 的 case-sensitive value。Classes 不必 specific to 某个特定的 element，因此你可以在任意多个 elements 上 use 同一个 class。

#### [Leading digits 和 classes](https://www.theodinproject.com/lessons/foundations-intro-to-css#leading-digits-and-classes)

如果 class name begins with 一个 number，Class selectors 就不会 work。例如，如果你 give 一个 element class name `4lert-text`，以 `.4lert-text` 作为 selector 就不会 match 它。

你还可以通过 class attribute，以 space-separated list 的形式向一个 single element 执行 add multiple classes，例如 `class="alert-text severe-alert"`。由于 whitespace 被 used 来这样 separate class names，你绝不应该为 multi-worded names use spaces，而应该改用 hyphen。

#### [ID selectors](https://www.theodinproject.com/lessons/foundations-intro-to-css#id-selectors)

ID selectors 与 class selectors 相似。它们 select 一个具有给定 ID 的 element，这个 ID 是你放在 HTML element 上的另一个 attribute。classes 与 IDs 的主要区别在于，一个 element 只能有 **一个** ID。它不能在 single page 上被 repeated，也不应该 contain 任何 whitespace：

```html
<!-- index.html -->

<div id="title">My Awesome 90's Page</div>
```

```css
/* styles.css */

#title {
  background-color: red;
}
```

对于 IDs，我们 use 一个 hashtag，而不是 period，其后 immediately followed by ID attribute 的 case-sensitive value。一个常见的陷阱是，人们在未必需要、而且 classes 已经足够的情况下 overusing ID attribute。虽然有些情况下 use 一个 ID 是合理或必要的，例如 taking advantage of specificity，或让 links redirect to 当前 page 上的一个 section，但你应该 **sparingly** use IDs（如果确实要用的话）。

#### [Leading digits 和 IDs](https://www.theodinproject.com/lessons/foundations-intro-to-css#leading-digits-and-ids)

与 class selectors 一样，ID selectors 不能 start with 一个 number。例如，如果你 give 一个 element ID `7itle`，selector `#7itle` 就不会 work - 它不是一个 valid CSS selector。

#### [这个 grouping selector](https://www.theodinproject.com/lessons/foundations-intro-to-css#the-grouping-selector)

如果我们有两组 elements，它们 share 一些 style declarations，那该怎么办？

```css
.read {
  color: white;
  background-color: black;
  /* several unique declarations */
}

.unread {
  color: white;
  background-color: black;
  /* several unique declarations */
}
```

我们的 `.read` 和 `.unread` selectors 都 share `color: white;` 和 `background-color: black;` declarations，但除此之外，它们各自还有若干 unique declarations。为了 cut down on repetition，我们可以让这两个 selectors 以 comma-separated list 的形式 group 在一起：

```css
.read,
.unread {
  color: white;
  background-color: black;
}

.read {
  /* several unique declarations */
}

.unread {
  /* several unique declarations */
}
```

上面的两个示例（有 grouping 和没有 grouping）都会得到相同的 result，但第二个示例 reduces declarations 的 repetition，也让同时为两个 classes edit `color` 或 `background-color` 变得更容易。

#### [Chaining selectors](https://www.theodinproject.com/lessons/foundations-intro-to-css#chaining-selectors)

use selectors 的另一种方式，是以 list 的形式 chain 它们，中间没有任何 separation。假设我们有以下 HTML：

```html
<div>
  <div class="subsection header">Latest Posts</div>
  <p class="subsection preview">This is where a preview for a post might go.</p>
</div>
```

我们有两个带有 `subsection` class 的 elements，它们各有一些 unique styles，但如果我们只想对还以 `header` 作为第二个 class 的那个 element apply 一个 separate rule 呢？那么，我们可以在 CSS 中这样 chain 这两个 class selectors：

```css
.subsection.header {
  color: red;
}
```

`.subsection.header` 的作用是 selects 任何同时具有 `subsection` _和_ `header` classes 的 element。请注意，`.subsection` 和 `.header` class selectors 之间没有任何 space。这个 syntax 基本上可以用于 chaining selectors 的任何 combination，但 chaining 超过一个 [type selector](https://www.theodinproject.com/lessons/foundations-intro-to-css#type-selectors) 除外。

这也可以被 used 来 chain 一个 class 和一个 ID，如下所示：

```html
<div>
  <div class="subsection header">Latest Posts</div>
  <p class="subsection" id="preview">
    This is where a preview for a post might go.
  </p>
</div>
```

你可以取上面的两个 elements，并用下面的内容 combine 它们：

```css
.subsection.header {
  color: red;
}

.subsection#preview {
  color: blue;
}
```

一般来说，你不能 chain 超过一个 type selector，因为一个 element 不能同时是两个不同的 types。例如，chaining 两个像 `div` 和 `p` 这样的 type selectors 会得到 selector `divp`，它不会 work，因为这个 selector 会尝试 find 一个 literal `<divp>` element，而这样的 element 并不存在。

#### [Descendant combinator](https://www.theodinproject.com/lessons/foundations-intro-to-css#descendant-combinator)

Combinators 让我们以不同于 grouping 或 chaining 的方式 combine multiple selectors，因为它们 show 了 selectors 之间的 relationship。combinators 总共有四个 types，但现在我们只会向你介绍 **descendant combinator**，它在 CSS 中以 selectors 之间的 single space 被 represented。只有当 match 最后一个 selector 的 elements 还具有一个 matches 前一个 selector 的 ancestor (parent, grandparent, 等) 时，一个 descendant combinator 才会使这些 elements 被 selected。

所以，像 `.ancestor .child` 这样的写法会 select 一个 class 为 `child` 的 element，前提是它有一个 class 为 `ancestor` 的 ancestor。另一种理解方式是，只有当 `child` nested inside `ancestor` 时，它才会被 selected，无论这种 nesting 有多 deep。快速看一下下面的例子，看看你能否根据给出的 CSS rule 判断哪些 elements 会被 selected：

```html
<!-- index.html -->

<div class="ancestor">
  <div class="contents">
    <div class="contents"></div>
  </div>
</div>

<div class="contents"></div>
```

```css
/* styles.css */

.ancestor .contents {
  /* some declarations */
}
```

在上面的例子中，具有 `contents` class 的前两个 elements（在第 4 和第 5 行）会被 selected，但最后一个 element（在第 9 行）不会。你猜对了吗？

你可以向一个 rule 中 add 多少 combinators，其实没有 limit，所以 `.one .two .three .four` 会是完全 valid 的。这只会 select 一个 class 为 `four` 的 element，前提是它有一个 class 为 `three` 的 ancestor，而且那个 ancestor 又有一个 class 为 `two` 的 ancestor，以此类推。不过，你通常应该避免尝试 select 需要这种 nesting 程度的 elements，因为这种写法可能变得相当难懂、冗长，而且可能在 specificity 方面引发问题。

### [入门所需的 Properties](https://www.theodinproject.com/lessons/foundations-intro-to-css#properties-to-get-started-with)

有些 CSS properties 你会一直 using，或者至少大多数时候都会用到。我们将向你介绍其中几个 properties，不过这绝不是一份完整清单。学习下面的 properties 就足以帮助你入门。请注意，所有 properties 都会有一个 default initial value，如果你和 browser 都没有 set 其他 value，就会 used 这个 value（每个 CSS property 的 MDN docs 都会详细说明这些内容）。

#### [Color 和 background-color](https://www.theodinproject.com/lessons/foundations-intro-to-css#color-and-background-color)

这个 `color` property sets 一个 element 的 text color，而 `background-color` sets 的，嗯，就是一个 element 的 background color。我想这部分就讲完了吧？

差不多了。这两个 properties 都可以 accept 几种 values 中的一种。常见的一种是 keyword，比如 `red` 这样的实际 color name，或者 `transparent` keyword。它们也 accept HEX、RGB 和 HSL values；如果你曾经用过 photoshop program，或者在某个 site 上自定义过自己的 profile colors，你可能对这些已经很熟悉了。

```css
p {
  /* hex example: */
  color: #1100ff;
}

p {
  /* rgb example: */
  color: rgb(100, 0, 127);
}

p {
  /* hsl example: */
  color: hsl(15, 82%, 56%);
}
```

快速看一下 [CSS Legal Color Values](https://www.w3schools.com/cssref/css_colors_legal.asp)，了解如何通过 adding 一个 alpha value 来 adjust 这些 colors 的 opacity。

#### [Typography 基础和 text-align](https://www.theodinproject.com/lessons/foundations-intro-to-css#typography-basics-and-text-align)

`font-family` 可以是一个 single value，也可以是一个 comma-separated list，其中的 values determine 一个 element uses 什么 font。每个 font 都会 fall into 两个 categories 之一：要么是像 `"Times New Roman"` 这样的“font family name”（我们使用 quotes，是因为单词之间有 whitespace），要么是像 `serif` 这样的“generic family name”（generic family names 从不使用 quotes）。

如果一个 browser 无法 find 或不 support 一个 list 中的第一个 font，它就会 use 下一个，再下一个，以此类推，直到它 finds 一个 supported 且 valid 的 font。这就是为什么为这个 property include 一个 values 的 list 是 best practice：这个 list starting with 你最希望被 used 的 font，并 ending with 一个作为 fallback 的 generic font family，例如 `font-family: "Times New Roman", serif;`

正如这个 property 的名称所示，`font-size` 会 set 这个 font 的 size。给这个 property 提供 value 时，这个 value 不应该 contain 任何 whitespace，例如 `font-size: 22px` 在“22”和“px”之间没有 space。

`font-weight` affects text 的 boldness，前提是这个 font supports 指定的 weight。这个 value 可以是一个 keyword，例如 `font-weight: bold`，也可以是一个 number，其范围是 between 1 and 1000，例如 `font-weight: 700`（它是 `bold` 的 equivalent）。通常，这些 numeric values 会 in increments of 100 up to 900，不过这取决于 font。

`text-align` 会在一个 element 内 align text horizontally，而你可以 use 你可能在 word processors 中见过的常见 keywords，作为这个 property 的 value，例如 `text-align: center`。

#### [Image height 和 width](https://www.theodinproject.com/lessons/foundations-intro-to-css#image-height-and-width)

Images 并不是我们可以 adjust height 和 width 的唯一 elements，不过这里我们想专门关注它们。

By default，一个 `<img>` element 的 `height` 和 `width` values 会分别与实际 image file 的 height 和 width 相同。如果你想 adjust 这个 image 的 size，同时不让它 lose 自身的 proportions，你会 set `height` 或 `width` property 为一个 specific value，并 set 另一个 property 为 `auto`。例如：

```css
img {
  height: auto;
  width: 500px;
}
```

例如，如果一个 image 的 original size 是 500px height 和 1000px width，那么 using 上面的 CSS 就会 result in 250px 的 height。

不过，你并不会总是为每个 image writing separate CSS rules。你经常会 writing 更 generic 的 rules，它们可以 apply to multiple `<img>` elements。因此，这些 properties 经常会 work in conjunction with HTML 中 `<img>` element(s) 的 `height` 和 `width` attributes。那些 attributes 会提前给 browser 提供 image 的详细信息，使它能够 calculate 这个 aspect ratio，并 use 它，结合任何已 applied 的 CSS（例如上面的 CSS），在 image 已经 fully loaded 之前 reserve correct amount of space。否则，如果 space 只有在 image 已经 fully loaded 之后才为它 created，就可能 lead to “layout shift”。

### [用于 adding CSS to HTML 的其他 methods](https://www.theodinproject.com/lessons/foundations-intro-to-css#additional-methods-for-adding-css-to-html)

现在我们已经学过一些 basic syntax，除了本课前面学过的 external method 之外，还有另外两种 methods 可以 add CSS to HTML。

#### [Internal CSS](https://www.theodinproject.com/lessons/foundations-intro-to-css#internal-css)

Internal CSS (或 embedded CSS) 涉及在 HTML file 本身内 adding CSS，而不是 creating 一个 completely separate file。使用 internal method 时，你会在一对 opening and closing `<style>` tags 内 place 所有 rules，它们随后会被 placed 在你的 HTML file 的 opening and closing `<head>` tags 内。由于 styles 正被 placed directly 在 `<head>` tags 内，我们不再需要 external method 所 requires 的 `<link>` element。

除了这些差异，syntax 与 external method 的完全相同 (selector, curly braces, declarations)：

```html
<head>
  <style>
    div {
      color: white;
      background-color: black;
    }

    p {
      color: red;
    }
  </style>
</head>
<body>
  ...
</body>
```

这种 method 可以用于 adding unique styles 到 website 的一个 _single page_，但它不会像 external method 那样 keep 各部分 separate，而且依据 rules 和 declarations 的数量，它可能使 HTML file 变得相当 big。

#### [Inline CSS](https://www.theodinproject.com/lessons/foundations-intro-to-css#inline-css)

Inline CSS 使得 add styles directly 到 HTML elements 成为可能，不过这种 method 并不那么受推荐：

```html
<body>
  <div style="color: white; background-color: black;">...</div>
</body>
```

首先要注意的是，我们在这里其实不 use 任何 selectors，因为 styles 正被 added directly 到 opening `<div>` tag 本身。接下来，我们有 `style` attribute，它在一对 quotation marks 内的 value 就是 declarations。

如果你需要 add 一个 _unique_ style 给一个 _single_ element，这种 method 完全可行。不过，一般来说，这并不是一种很受推荐的 adding CSS to HTML 的方式，原因有以下几点：

*   一旦你开始 adding _大量_ declarations 到一个 single element，它就可能很快变得相当 messy，导致你的 HTML file 变得不必要地 bloated。
*   如果你希望许多 elements 具有相同的 style，你就必须 copy and paste 相同的 style 到每个 individual element，造成大量不必要的 repetition 和更多 bloat。
*   任何 inline CSS 都会 override 另外两种 methods，这可能导致 unexpected results。(虽然我们不会在这里深入讨论，但这一点其实可以加以利用。)

### [Assignment](https://www.theodinproject.com/lessons/foundations-intro-to-css#assignment)

1.  Go to 我们的 [CSS exercises repository](https://github.com/TheOdinProject/css-exercises)，并 read 这个 README file。
2.  然后，当你知道如何 use 这些 exercises 后，navigate to [CSS exercises repository’s `foundations/intro-to-css` directory](https://github.com/TheOdinProject/css-exercises/tree/main/foundations/intro-to-css)。在按顺序 completing 以下 exercises 之前，Review 每个 README file：
    
    *   `01-css-methods`
    *   `02-class-id-selectors`
    *   `03-grouping-selectors`
    *   `04-chaining-selectors`
    *   `05-descendant-combinator`
    
    Note: 这些 exercises 的 Solutions 可以在每个 exercise 的 `solution` folder 中找到。
