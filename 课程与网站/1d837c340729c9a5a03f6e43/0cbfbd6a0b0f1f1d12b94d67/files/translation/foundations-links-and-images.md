# Links and Images

[原课页](https://www.theodinproject.com/lessons/foundations-links-and-images)

### [Introduction](https://www.theodinproject.com/lessons/foundations-links-and-images#introduction)

Links 是 HTML 的关键 features 之一。它们让我们能够 link 到 web 上的其他 HTML pages。事实上，这就是它被称为 web 的原因。

在本课中，我们将学习如何 create links，并通过 embedding images 为我们的 websites 增添一些视觉效果。

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-links-and-images#lesson-overview)

本节包含你将在本课中学习的主题的总体 overview。

*   如何 create links 到 internet 上其他 websites 的 pages。
*   如何 create links 到你自己的 websites 上的其他 pages。
*   absolute 和 relative links 之间的 difference。
*   如何通过 using HTML 在 webpage 上 display 一个 image。

### [Preparation](https://www.theodinproject.com/lessons/foundations-links-and-images#preparation)

为了在本课中练习 using links 和 images，我们需要一个 HTML project 来进行练习。

1.  Create 一个新的 directory named `odin-links-and-images`。
2.  在那个 directory 中，create 一个新的 file named `index.html`。
3.  在 VS Code 中 Open 这个 file，并 fill in 通常的 HTML boilerplate。
4.  最后，add 以下 h1 到 body：

```html
<h1>Homepage</h1>
```

### [Anchor elements](https://www.theodinproject.com/lessons/foundations-links-and-images#anchor-elements)

要在 HTML 中 create 一个 link，我们 use 这个 anchor element。一个 anchor element 是通过以一个 `<a>` tag wrapping 我们希望成为 link 的 text 或另一个 HTML element 来 defined 的。

在我们 created 的 `index.html` page 的 body 中 Add 以下内容，并在 browser 中 open 它：

```html
<a>About The Odin Project</a>
```

你可能已经注意到，clicking 这个 link 不会有任何反应。这是因为单独一个 anchor tag 不会知道我们想 link 到哪里。我们必须告诉它一个要 go to 的 destination。我们通过 using 一个 HTML attribute 来做到这一点。

一个 HTML attribute gives 额外的 information 给一个 HTML element，并且总是 goes 在这个 element 的 opening tag 中。一个 attribute 通常是 made up of 两个部分：一个 name 和一个 value；不过，并非所有 attributes 都 require 一个 value。在我们的情况下，我们需要 add 一个 `href` (hypertext reference) attribute 到 opening anchor tag。这个 href attribute 的 value 就是我们希望我们的 link go to 的 destination。

Add 以下 `href` attribute 到我们之前 created 的 anchor element，并试着再次 clicking 它，别忘了 refresh 这个 browser，以便新的 changes 能够被 applied。

```html
<a href="https://www.theodinproject.com/about">About The Odin Project</a>
```

By default，任何用不带 `href` attribute 的 anchor tag wrapped 的 text 都会 look like plain text。如果 `href` attribute 是 present，browser 就会 give 这个 text 一个 blue color，并 underline 它，以 signify 它是一个 link。

值得一提的是，你可以 use anchor tags 来 link 到 internet 上任何类型的 resource，而不只是其他 HTML documents。你可以 link 到 videos、pdf files、images 等等，但大多数情况下，你会 linking 到其他 HTML documents。

### [在新的 tab 中 Opening links](https://www.theodinproject.com/lessons/foundations-links-and-images#opening-links-in-a-new-tab)

上面展示的 method 会在 containing 这些 links 的 webpage 所在的同一个 tab 中 opens links。这是大多数 browsers 的 default behavior，而且可以比较容易地被 changed。我们只需要另一个 attribute：`target` attribute。

`href` specifies destination link，而 `target` specifies linked resource 将在哪里被 opened。如果它不是 present，那么 by default，它会 take on 这个 `_self` value，而这个 value 会在 current tab 中 opens 这个 link。要在新的 tab 或 window 中 open 这个 link (depends on browser settings)，你可以 set 它为 `_blank`，如下所示：

```html
<a href="https://www.theodinproject.com/about" target="_blank" rel="noreferrer">About The Odin Project</a>
```

你可能已经注意到，我们在上面悄悄加入了 `rel` attribute。这个 attribute 用于 describe current page 与 linked document 之间的 relation，并且可以 take multiple values。目前最值得讨论的是：

*   `noopener`：Prevents 新的 tab from accessing 原来的 page，否则就可能发生诸如 [tabnabbing](https://owasp.org/www-community/attacks/Reverse_Tabnabbing) 这样的 phishing attacks。现代 browsers 都会为任何带有 `target="_blank"` 的 links set 这一项 automatically，但为了 historic browser compatibility，你仍然经常会看到这一项被 manually set。
*   `noreferrer`：与 `noopener` 相同，但也会 prevents 有关原来的 page 的某些 details 被 passed 到新的 page；[referrer information 并不总是适合 share](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Referer_header:_privacy_and_security_concerns#the_referrer_problem)。

### [Absolute 和 relative links](https://www.theodinproject.com/lessons/foundations-links-and-images#absolute-and-relative-links)

一般来说，我们会 create 两种 links：

*   到 internet 上其他 websites 的 pages 的 Links。
*   到 located 于我们自己 websites 上的 pages 的 Links。

#### [Absolute links](https://www.theodinproject.com/lessons/foundations-links-and-images#absolute-links)

到 internet 上其他 websites 的 pages 的 Links 被 called absolute links。一个典型的 absolute link 将是 made up of 以下 parts：`scheme://domain/path`。一个 absolute link 总是会 contain destination 的 [scheme 和 domain](https://developer.mozilla.org/en-US/docs/Learn/Common_questions/Web_mechanics/What_is_a_URL#basics_anatomy_of_a_url)。

我们已经见过一个 absolute link 的实际使用。我们之前 created 的那个通往 The Odin Project 的 About page 的 link 是一个 absolute link，因为它 contains scheme 和 domain。

`https://www.theodinproject.com/about`

#### [Relative links](https://www.theodinproject.com/lessons/foundations-links-and-images#relative-links)

到我们自己 website 内其他 pages 的 Links 被 called relative links。Relative links 不 include domain name，因为它是同一个 site 上的另一个 page，所以它 assumes domain name 将是 same as 我们在其上 created 这个 link 的 page。

Relative links 只 include 到另一个 page 的 file path，它是 _relative_ 于你正在 creating 这个 link 的 page。这很抽象，让我们通过一个例子看看它的实际效果。

在 `odin-links-and-images` directory 中，create 另一个名为 `about.html` 的 HTML file，并 paste 以下 code 到其中：

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>Odin Links and Images</title>
  </head>

  <body>
    <h1>About Page</h1>
  </body>
</html>
```

回到 index page，add 以下 anchor element，以 create 一个到 about page 的 link：

```html
<body>
  <h1>Homepage</h1>
  <a href="https://www.theodinproject.com/about">About The Odin Project</a>

  <a href="./about.html">About</a>
</body>
```

在 browser 中 Open 这个 index file，并 click on 这个 about link，以确保它们都已 wired together correctly。Clicking 这个 link 应该会 go to 我们刚刚 created 的 about page。

这之所以 works，是因为 index 和 about page 在同一个 directory 中。开头的 `./` 表示“current directory”，所以这个 path 基本上 translates to“在 current directory 中，go to `about.html`”。

不过，我们通常会希望 organize 我们的 website directories，让它们更有条理一些。通常，我们只会在 root directory 中有 `index.html`，而所有其他 HTML files 都在各自的 directory 中。

在 `odin-links-and-images` directory 中 Create 一个名为 `pages` 的 directory，并 move 这个 `about.html` file 到这个新 directory 中。

在 browser 中 Refresh 这个 index page，然后 click on 这个 about link。它现在会是 broken。这是因为 about page file 的 location 已经 changed；现在，当这个 link looks“current directory 中的 `about.html`”时，它什么也 finds 不到。

要 fix 这个问题，我们只需 update 这个 about link 的 `href` value，使其 include 这个 `pages` directory，因为那里现在是 `about.html` file _relative_ to `index.html` file 的新 location。

```html
<body>
  <h1>Homepage</h1>
  <a href="./pages/about.html">About</a>
</body>
```

在 browser 中 Refresh 这个 index page，并尝试再次 clicking 这个 about link，它现在应该已恢复到 working order。

#### [包含和不包含 ./ 的 Relative links](https://www.theodinproject.com/lessons/foundations-links-and-images#relative-links-with-and-without)

对于从 current directory starting 的 relative paths，在某些情况下，你其实不需要在开头 include `./`。HTML links 就是这样的一个例子。以下两个 links 都会以相同的方式 work，因为第二个中 missing 的 `./` 会被 implicitly added：

```html
<a href="./pages/about.html">About</a>
<a href="pages/about.html">About</a>
```

还有其他东西也允许你在 using 一个从 current directory starting 的 relative path 时 omit `./`。不过，并非所有东西都这样 works。对于某些东西，例如 JavaScript modules（你将在后续课程中遇到），如果你想 use 一个从 current directory starting 的 relative path，你就_必须_ include 这个 leading `./`（所以，像 `a/b` 和 `./a/b` 这样的内容就_不会_被以相同的方式 treated）。

所以，虽然在 HTML 中你 technically 可以毫无问题地 omit 这个 starting `./`，而且你有时肯定会在实际应用中看到这种做法，但如果从 current directory starting，你个人可能会希望始终 lead with `./`。这样，在应对某些确实 requires 它们的东西时，你就不会措手不及。

#### [一个 metaphor](https://www.theodinproject.com/lessons/foundations-links-and-images#a-metaphor)

Absolute 和 relative links 是一种很难建立清晰 mental model 的 concept，一个 metaphor 或许能有所帮助：

把你的 domain name (`town.com`) 想成一座城镇，把你的 website located 于其中的 directory (`/museum`) 想成一座博物馆，并把你的 website 上的每个 page 想成博物馆里的一个房间 (`/museum/movie_room.html` 和 `/museum/shops/coffee_shop.html`)。像 `./shops/coffee_shop.html` 这样的 Relative links 就是从当前房间（博物馆放映室 `/museum/movie_room.html`）到另一个房间（博物馆商店）的路线。而 Absolute links 则是完整的路线，包括 protocol (`https`)、domain name (`town.com`) 和从那个 domain name 出发的 path (`/museum/shops/coffee_shop.html`)：`https://town.com/museum/shops/coffee_shop.html`。

### [Images](https://www.theodinproject.com/lessons/foundations-links-and-images#images)

如果 Websites 只能 display text，它们就会相当乏味。幸运的是，HTML provides 各种各样的 elements，用于 displaying 各种不同的 media。其中使用最广泛的是 image element。

要在 HTML 中 display 一个 image，我们会 use 这个 `<img>` element。与我们遇到的其他 elements 不同，`<img>` element 是一个 void element。正如我们之前在课程中看到的，void elements 不需要 closing tag，因为它们是 naturally empty 的，而且不 contain 任何 content。

它不用 opening 和 closing tag 来 wrapping content，而是 embeds 一个 image 到 page 中，方式是 using 一个 `src` attribute，这个 attribute 会 tells browser 这个 image file located 在哪里。`src` attribute works 的方式与 anchor tags 的 `href` attribute 很相似。它可以 embed 一个 image，using absolute 和 relative paths 均可。

例如，using 一个 absolute path，我们就可以 display 一个 located 于 The Odin Project site 的 image：

查看这个 Pen [absolute-path-image](https://codepen.io/TheOdinProjectExamples/pen/gORbExZ)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，发布于 [CodePen](https://codepen.io)。

要在你的 website 上 display images，而这些 images 是 hosted on 你自己的 web server 的，你可以使用一个 relative path。

#### [Linux, macOS, ChromeOS](https://www.theodinproject.com/lessons/foundations-links-and-images#linux-macos-chromeos)

1.  在 `odin-links-and-images` project 内 Create 一个 named `images` 的新 directory。
2.  接下来，[download 我们练习用的 image](https://unsplash.com/photos/Mv9hjnEUHR4/download?force=true&w=640)，并 move 它到我们刚 created 的 images directory 中。
3.  Rename 这个 image 为 `dog.jpg`。

#### [WSL2](https://www.theodinproject.com/lessons/foundations-links-and-images#wsl2)

当你从 internet download 一个 file 时，Windows 有一个 security feature，它会 creates 一个 hidden `Zone.Identifier` file，与您 downloaded 的 file 具有 same name，看起来像 `mypicture.jpg:Zone.Identifier` 这个 file 是 harmless，但我们希望避免 copying 它过来，弄乱我们的 directories。

1.  在 `odin-links-and-images` project 内 Create 一个 named `images` 的新 directory。
    
2.  接下来，[download 这张 stock dog image](https://unsplash.com/photos/Mv9hjnEUHR4/download?force=true&w=640)。
    
3.  在 chrome window 底部的新 download 上 Right click，然后 select “Show in folder”。
    
    1.  或者，如果你在 chrome window 底部什么也没看到，请 open “Customize and control Google Chrome” kebab menu，然后 select “Downloads” item。这会 show 你的所有 downloads，每项都有自己的 “Show in folder” button。
4.  Rename 这个 image 为 `dog.jpg`。
    
5.  从你的 downloads folder Drag 这个 file 到 VSCode 的 file browser 中的新 `images` directory。
    
    1.  或者，使用你的 Ubuntu terminal，navigate 到你想 copy 这个 image 的目标 folder (例如 `cd ~/odin-links-and-images`)
        
    2.  Type `cp <space>`
        
    3.  从一个 Windows Explorer window 中 Drag 这个 `dog.jpg` image，并 drop 它到 terminal window 上，它应该 appear as `"/mnt/c/users/username/Downloads/dog.jpg"`
        
    4.  Type `<space> .`，以告知 cp 你想 copy 这个 file 到你的 current working directory。完整的 command 看起来会类似于：
        
    
    ```bash
    cp "/mnt/c/users/username/Downloads/dog.jpg" .
    ```
    
    1.  Hit `Enter` 以 complete 这个 command，并使用 `ls` 来 confirm 这个 file 现在 exists。

从 Windows 向 VSCode file browser 中 Dragging files，会 prevents 这些 `Zone.Identifier` files 被 copied over。从现在起，每当你需要像这样 copy pictures 或其他 downloaded files 到 WSL2 中时，都可以用这种方式进行。如果你不小心 copy 这些 `Zone.Identifier` files 到 WSL2 中，可以 safely delete 它们，而不会有任何问题。

#### [Adding 一个 image 到一个 HTML file](https://www.theodinproject.com/lessons/foundations-links-and-images#adding-an-image-to-an-html-file)

最后 add 这个 image 到 `index.html` file：

```html
<body>
  <h1>Homepage</h1>
  <a href="https://www.theodinproject.com/about">About The Odin Project</a>

  <a href="./pages/about.html">About</a>

  <img src="./images/dog.jpg">
</body>
```

Save 这个 `index.html` file，并在一个 browser 中 open 它，欣赏 Charles 的全部风采。

#### [你 use 的 Images 对你的 intended purpose 应当是 free](https://www.theodinproject.com/lessons/foundations-links-and-images#images-you-use-should-be-free-for-your-intended-purpose)

许多 online 的 free images 都受某种 license 约束。根据这个 license，你可能需要以某种方式 credit 这个 image 的 creator 或 provider。

通常，在 image sites 上，你可以查看它们的 support/FAQs（或类似的地方），找到有关你是否需要为自己 use 的 images give attribution 的详细信息。如果需要，你也随时可以 search online，了解针对某个特定 license give attribution 的方法。

如果你不确定找到的某个 free image 是否可以被 used，那么再找一个你可以 use 的也无妨。

### [Parent directories](https://www.theodinproject.com/lessons/foundations-links-and-images#parent-directories)

如果我们想在 about page 中 use 这个 dog image 呢？我们首先得从 pages directory go up one level 到它的 parent directory，这样我们随后就能 access 这个 images directory。

要 go 到 parent directory，我们需要在 relative filepath 中 use two dots，像这样：`../`。我们来看看它的实际效果，在 `about.html` file 的 body 内，在我们先前 added 的 heading 下方 add 以下 image：

```html
<img src="../images/dog.jpg">
```

逐项来看：

1.  首先，我们会 going 到 `pages` directory 的 parent directory，也就是 `odin-links-and-images`。
2.  接着，从这个 parent directory，我们可以 go into 这个 `images` directory。
3.  最后，我们可以 access 这个 `dog.jpg` file。

沿用我们之前的比喻，在 filepath 中 using `../`，有点像从你当前所在的房间走到主走廊，以便去另一个房间。

### [Alt attribute](https://www.theodinproject.com/lessons/foundations-links-and-images#alt-attribute)

除了 `src` attribute，每个 image element 还应该 have 一个 `alt` (alternative text) attribute。

这个 `alt` attribute 被 used 来 describe 一个 image。如果这个 image 无法被 loaded，它就会被 used 来代替这个 image。它也会与 screen readers 一起被 used，向 visually impaired users describe 这个 image 是什么。

下面是我们先前 used 的 The Odin Project logo example 在一个 `alt` attribute 被 included 后的样子：

查看这个 Pen [image-alt-attribute](https://codepen.io/TheOdinProjectExamples/pen/ExXjoEp)，作者为 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) ，位于 [CodePen](https://codepen.io)。

作为一个小练习，为我们 added 到 `odin-links-and-images` project 的 dog image add 一个 `alt` attribute。

### [Image size attributes](https://www.theodinproject.com/lessons/foundations-links-and-images#image-size-attributes)

虽然并非严格必需，但在 image tags 中 specifying height 和 width attributes 有助于 browser layout 这个 page，而不会导致 page jump 和 flash。

始终在每个 image 上 specify 这些 attributes 是个好习惯，即使这个 image 已经是 correct size，或者你正在 using CSS 来 modify 它。这是为了 在 images load 时 prevent content jumping。在 specifying size 时，Use 这个 image 的 actual dimensions。

这是我们包含 height 和 width attributes 的 Odin Project logo example：

查看 Pen [Image Height 和 Width Attributes](https://codepen.io/TheOdinProjectExamples/pen/PogmYGp)，由 TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples)) 在 [CodePen](https://codepen.io) 上制作。

现在就用 dog image 上的 width 和 height attributes 来 update 这个 `odin-links-and-images` project。

### [Assignment](https://www.theodinproject.com/lessons/foundations-links-and-images#assignment)

1.  观看 Kevin Powell 的视频：
    *   [HTML Links](https://www.youtube.com/watch?v=tsEQgGjSmkM)。
    *   [HTML Images](https://www.youtube.com/watch?v=0xoztJCHpbQ)。
    *   [File Structure](https://www.youtube.com/watch?v=ta3Oxx7Yqbo)。
2.  阅读 Interneting is Hard 关于 [Links 和 Images](https://internetingishard.netlify.app/html-and-css/links-and-images) 的文章并跟着 code along，直至读完“Text Alternatives” section。这篇文章建议，最好用 CSS 来 set image dimensions。我们仍然建议在所有 images 上 setting width 和 height attributes，正如本课前面提到的那样。
