# HTML Boilerplate

[原课页](https://www.theodinproject.com/lessons/foundations-html-boilerplate)

### [Introduction](https://www.theodinproject.com/lessons/foundations-html-boilerplate#introduction)

所有 HTML documents 都有相同的 basic structure 或 boilerplate，必须先具备它，才能做任何有用的事。在这节课中，我们将探索这个 boilerplate 的不同部分，看看它整体如何 fits together。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-html-boilerplate#lesson-overview)

本节概述了你将在这节课中学习的主题。

*   如何为一个 HTML document write 基本的 boilerplate。
*   如何在你的 browser 中 open HTML documents。

### [Creating 一个 HTML file](https://www.theodinproject.com/lessons/foundations-html-boilerplate#creating-an-html-file)

为了演示一个 HTML boilerplate，我们首先需要一个 HTML file 来操作。

在你的 computer 上 Create 一个新 folder，并 name 它为 `html-boilerplate`。在那个 folder 内 create 一个新 file，并 name 它为 `index.html`。

你可能已经熟悉许多不同 types 的 files，例如 doc、pdf 和 image files。

为了让 computer 知道我们想 create 一个 HTML file，我们需要用 `.html` extension 来 append 这个 filename，就像我们在 creating 这个 `index.html` file 时所做的那样。

值得一提的是，我们 named 我们的 HTML file 为 `index`。我们应始终 name 那个将 contain 我们 website 的 homepage 的 HTML file 为 `index.html`。这是因为，当 users land on 我们的 websites 时，web servers 会 by default look for 一个 `index.html` page——如果没有，就会造成大问题。

### [这个 DOCTYPE](https://www.theodinproject.com/lessons/foundations-html-boilerplate#the-doctype)

每个 HTML page 都 starts with 一个 doctype declaration。doctype 的作用是告诉 browser，它应该 use HTML 的哪个 version 来 render 这个 document。HTML 最新的 version 是 HTML5，而那个 version 的 doctype 是 `<!DOCTYPE html>`。

HTML 较旧 versions 的 doctypes 稍微更 complicated。例如，这是 HTML4 的 doctype declaration：

```html
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
```

不过，我们可能永远都不会想 using HTML 的较旧 version，所以我们会始终 use `<!DOCTYPE html>`。

在你的 text editor 中 Open 之前 created 的 `index.html` file，并在最前面的第一条 line 上 add `<!DOCTYPE html>`。

### [HTML element](https://www.theodinproject.com/lessons/foundations-html-boilerplate#html-element)

在我们 declare 这个 doctype 之后，我们需要 provide 一个 `<html>` element。这就是所谓的 document 的 root element，意思是 document 中的每个其他 element 都会是它的 descendant。

当我们之后学习用 JavaScript 来 manipulating HTML 时，这一点会变得更加重要。目前，只需知道每个 HTML document 都应该 included 这个 `<html>` element。

回到 `index.html` file 中，我们来通过 typing out 它的 opening and closing tags 来 add 这个 `<html>` element，如下所示：

```html
<!DOCTYPE html>
<html lang="en">
</html>
```

注意到这里的 `lang` 这个词了吗？它 represents 一个 HTML attribute，这个 attribute 是 associated with 给定的 HTML tag 的，也就是这里的 `<html>`。这些 attributes provide 关于 HTML elements 的额外 information。（下一课会介绍更多关于 `HTML attributes` 的内容。）

#### [lang attribute 是什么？](https://www.theodinproject.com/lessons/foundations-html-boilerplate#what-is-the-lang-attribute)

`lang` specifies 那个 element 中 text content 的 language。这个 attribute 主要用于 improving 这个 webpage 的 accessibility。它 allows assistive technologies，例如 screen readers，根据 language 来 adapt 并 invoke correct pronunciation。

### [Head element](https://www.theodinproject.com/lessons/foundations-html-boilerplate#head-element)

这个 `<head>` element 是我们 put **关于**我们的 webpages 的重要 meta-information 的地方，也用于放置我们的 webpages 在 browser 中 render correctly 所需的内容。 在 `<head>` 内，我们**不应该** use 任何在 webpage 上 displays content 的 element。

回到我们的 `index.html` file 中，我们来 add 一个 `<head>` element，其中包含一个 `<meta>` element 和一个 title。这个 `<head>` element goes within 这个 `<html>` element，并且应该始终是 opening `<html>` tag 下的 first element，如下所示：

```html
<!DOCTYPE html>

<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>My First Webpage</title>
  </head>
</html>
```

#### [Meta element](https://www.theodinproject.com/lessons/foundations-html-boilerplate#meta-element)

我们应该始终在 `<head>` element 中有一个带有 webpage 的 charset encoding 的 `<meta>` tag：`<meta charset="UTF-8">`。

Setting 这个 encoding 非常重要，因为它确保 webpage 会在 browser 中 display 来自不同 languages 的 special symbols 和 characters correctly。

#### [Title element](https://www.theodinproject.com/lessons/foundations-html-boilerplate#title-element)

我们应该始终在一个 HTML document 的 head 中 include 的另一个 element 是 `<title>` element：

`<title>My First Webpage</title>`

这个 `<title>` element 用于 give webpages 一个 human-readable title，这个 title 会 displayed 在我们 webpage 的 browser tab 中。例如，如果你查看你的 browser 当前 tab 的 name，它会显示“HTML Boilerplate | The Odin Project”；这就是当前 `.html` file 的 `<title>`。

如果我们没有 include 一个 `<title>` element，webpage 的 title 就会 default to 它的 file name。在我们的例子中，它会是 `index.html`，这对 users 来说并没有太大意义；如果 user 有许多处于 open 状态的 browser tabs，这会让他们很难 find 我们的 webpage。

还有许多其他 elements 可以 go within 一个 HTML document 的 head。不过，目前只需要了解我们在这里介绍过的这两个 elements。我们将在后续 curriculum 中介绍更多 go into 这个 head 的 elements。

### [Body element](https://www.theodinproject.com/lessons/foundations-html-boilerplate#body-element)

要 complete 这个 HTML boilerplate，最后需要的 element 是 `<body>` element。这里是所有将向 users displayed 的 content 会 go 的地方 - text, images, lists, links 等。

要 complete 这个 boilerplate，在 `index.html` file 中 add 一个 `<body>` element。这个 `<body>` element 也 goes within 这个 `<html>` element，并且始终 below 这个 `<head>` element，如下所示：

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>My First Webpage</title>
  </head>

  <body>
  </body>
</html>
```

### [在 browser 中 Viewing HTML files](https://www.theodinproject.com/lessons/foundations-html-boilerplate#viewing-html-files-in-the-browser)

此时，`index.html` file 中的 HTML boilerplate 已经 complete，但你该如何在 browser 中 view 它呢？有两种不同的方式：

*   你可以从你的 text editor 向你的 browser 的 address bar drag and drop 一个 HTML file。
*   你可以通过 browser 直接 open 这个 file，方法是先 pressing `Ctrl + O`（macOS 上是 `Cmd + O`），然后 navigating 到你的 HTML file。
*   你可以在你的 file system 中 find 这个 HTML file，然后 double click 它。这会在你的 system 所 uses 的 default browser 中 open up 这个 file。
*   你可以 use 这个 terminal 来在你的 browser 中 open 这个 file：
    *   Ubuntu：Navigate 到 containing 这个 file 的 directory，然后 type `google-chrome index.html`
    *   macOS：Navigate 到 containing 这个 file 的 directory，然后 type `open ./index.html`
    *   WSL：Navigate 到 containing 这个 file 的 directory，然后 type `explorer.exe index.html`。这会在你的 system 的 default browser 中 open 这个 file。注意，你必须只 use 这个 filename。如果 Using 一个 path（例如 `./index.html` 或一个 absolute path），则会转而 open 这个 Windows File Explorer。

#### [Use Google Chrome](https://www.theodinproject.com/lessons/foundations-html-boilerplate#use-google-chrome)

为了避免因 browsers 之间的各种差异而为课程说明编写不同版本，我们将在本课程剩余部分 using Google Chrome 作为我们的主要 browser。所有提到 browser 的地方都将特指 Google Chrome。我们**强烈**建议你今后为所有 testing use Google Chrome。

Using 上述方法中的一种，open up 我们一直在处理的 `index.html` file。你会注意到 screen 是 blank。这是因为我们的 body 中没有任何可以 display 的内容。

回到这个 `index.html` file，让我们向 body add 一个 heading（稍后会详细介绍），然后 save 这个 file：

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>My First Webpage</title>
  </head>

  <body>
    <h1>Hello World!</h1>
  </body>
</html>
```

现在，如果你在 browser 中 refresh 这个 page，你应该会看到更改生效，而且 heading “Hello World!” 会被 displayed。

### [VSCode shortcut](https://www.theodinproject.com/lessons/foundations-html-boilerplate#vscode-shortcut)

VSCode 有一个 built-in shortcut，你可以 use 它来一次 generating 所有 boilerplate。请注意，这个 shortcut 只有在 editing 一个 extension 为 `.html` 的 file 或一个已 selected HTML language 的 text file 时才 works。要 trigger 这个 shortcut，请 delete 这个 `index.html` file 中的所有内容，然后只需在第一个 line 上 enter `!`。这会 bring up 几个 options。Press 这个 `Enter` key 来 choose 第一个，然后就大功告成了，所有 boilerplate 应该都已为你 populated。

你可能会注意到，这个 shortcut produced 的 boilerplate includes 一个我们尚未提到的 line：

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

在我们讨论 responsive design 之前，你还不需要了解这个。responsive design 是一个涉及不同 screen sizes 的 advanced topic，我们将在课程很后面的部分介绍。目前，你可以让那个 line 保持原样。

### [Assignment](https://www.theodinproject.com/lessons/foundations-html-boilerplate#assignment)

1.  观看 Kevin Powell 精彩的 [Building 你的第一个 Web Page 视频](https://www.youtube.com/watch?v=V8UAEoOvqFg&t=93s)，并跟着一起操作。
    
2.  Run 你的 boilerplate through 这个 W3 [HTML validator](https://validator.w3.org/#validate_by_input)。Validators 会 ensure 你的 markup 是 correct，也是很棒的学习工具，因为它们会针对你可能经常犯却没有察觉的 syntax errors provide feedback，例如你的 HTML 中 missing closing tags 和 extra spaces。
