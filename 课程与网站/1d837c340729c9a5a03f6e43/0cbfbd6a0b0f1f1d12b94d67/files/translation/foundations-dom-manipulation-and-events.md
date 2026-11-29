# DOM Manipulation and Events

[原课页](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events)

### [Introduction](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#introduction)

JavaScript 最独特、最有用的能力之一，就是它能 manipulate 这个 DOM。但 DOM _是_什么，我们又该如何着手 changing 它呢？让我们直接开始…

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#lesson-overview)

本节包含你将在本课学习的主题的总体 overview。

*   解释相对于一个 webpage 而言，DOM 是什么。
*   解释一个 “node” 和一个 “element” 之间的区别。
*   解释如何用 “selectors” 来 target nodes。
*   解释用于 finding、adding、removing 和 altering DOM nodes 的 basic methods。
*   解释一个 “NodeList” 和一个 “array of nodes” 之间的区别。
*   解释什么是 “bubbling”，以及它如何 works。

### [Document Object Model](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#document-object-model)

DOM (或 Document Object Model) 是一个 webpage 的 contents 的 tree-like representation - 一棵由 “nodes” 组成的 tree，它们之间有不同的 relationships，取决于它们在 HTML document 中如何 arranged。nodes 有许多 types，其中大多数并不常被 used。在本课中，我们将重点关注 “element” nodes，它们主要被 used 来 manipulating 这个 DOM。

```html
<div id="container">
  <div class="display"></div>
  <div class="controls"></div>
</div>
```

在上面的例子中，`<div class="display"></div>` 是 `<div id="container"></div>` 的一个 “child”，也是 `<div class="controls"></div>` 的一个 “sibling”。把它想象成家谱。`<div id="container"></div>` 是一个 **parent**，它的 **children** 位于下一个 level，各自在自己的 “branch” 上。

### [用 selectors 来 Targeting nodes](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#targeting-nodes-with-selectors)

当你 working with 这个 DOM 时，你会 use “selectors” 来 target 你想 work with 的 nodes。你可以 use CSS-style selectors 和 relationship properties 的组合来 target 你想要的 nodes。让我们从 CSS-style selectors 开始。在上面的例子中，你可以 use 以下 selectors 来 refer to `<div class="display"></div>`:

*   `div.display`
*   `.display`
*   `#container > .display`
*   `div#container > div.display`

你还可以 use relational selectors (即 `firstElementChild` 或 `lastElementChild` 等)，配合由这些 nodes owned 的特殊 properties。

```javascript
// selects the #container div (don't worry about the syntax, we'll get there)
const container = document.querySelector("#container");

// selects the first child of #container => .display
const display = container.firstElementChild;
console.log(display);  // <div class="display"></div>
```

```javascript
// selects the .controls div
const controls = document.querySelector(".controls");

// selects the prior sibling => .display
const display = controls.previousElementSibling;
console.log(display); // <div class="display"></div>
```

所以，你是在根据它与周围 nodes 的 relationships 来 identifying 某个 node。

#### [JavaScript objects](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#javascript-objects)

你可能在想，为什么我们的 variables 后面有 dot (`.`) notation。例如，`container.firstElementChild`。

这就是我们在 JavaScript 中 access objects 的方式。JavaScript 中的一个 object 是一种 holds properties 的 data type。一个 property 是一个 “key: value” pair。例如，我们的 `container` contains 许多 properties，而我们可以通过 accessing 这个 `firstElementChild` key 来 access 它的 first element child，以 retrieve 它的 value。在这种情况下，它的 value 是一个 class 为 `display` 的 `<div>` element。

目前，关于 JavaScript objects，你只需要知道这些。期待在 Objects Basics lesson 中学到更多内容吧！

### [DOM methods](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#dom-methods)

如上所述，当你的 HTML code 被 web browser parsed 时，它会被 converted 为 DOM。主要区别之一是，这些 nodes 是 JavaScript objects，它们具有许多 attached 在自身上的 properties 和 methods。这些 properties 和 methods 是我们接下来要 use 来通过 JavaScript manipulate 我们的 webpage 的主要工具。

#### [Query selectors](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#query-selectors)

*   `element.querySelector(selector)` - returns 一个指向 _selector_ 的 first match 的 reference。
*   `element.querySelectorAll(selectors)` - returns 一个“NodeList”，其中 containing 指向这些 _selectors_ 的所有 matches 的 references。

#### [Performance consideration](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#performance-consideration)

还有另外几种 more specific 的 queries，可能带来 (marginal) performance benefits，但我们现在不会介绍它们。

务必要记住，当你 using querySelectorAll 时，return value **不是**一个 array。它看起来像一个 array，也在某种程度上 acts like 一个 array，但它实际上是一个“NodeList”。主要区别是，NodeLists 中 missing 好几种 array methods。如果遇到问题，一种解决方法是 convert 这个 NodeList 为一个 array。你可以通过 `Array.from()` 或 [spread operator.](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_operator) 来做到这一点。

#### [Element creation](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#element-creation)

*   `document.createElement(tagName, [options])` - creates 一个 tag type 为 tagName 的 new element。这里的 `[options]` 表示你可以向这个 function add 一些 optional parameters。现阶段不用担心这些。

```javascript
const div = document.createElement("div");
```

这个 function 并不会 put 你的 new element 进入 DOM - 它会在 memory 中 creates 它。这样，你就可以在 placing 它于 page 上之前，先 manipulate 这个 element (通过 adding styles、classes、ids、text 等)。你可以通过以下 methods 之一 place 这个 element 进入 DOM。

#### [Append elements](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#append-elements)

*   `parentNode.appendChild(childNode)` - appends _childNode_ 作为 _parentNode_ 的 last child。
*   `parentNode.insertBefore(newNode, referenceNode)` - 在 _parentNode_ 中、before _referenceNode_ 的位置 inserts _newNode_。

#### [Remove elements](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#remove-elements)

*   `parentNode.removeChild(child)` - 在 DOM 上，从 _parentNode_ 中 removes _child_，并 returns 一个指向 _child_ 的 reference。

#### [Altering elements](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#altering-elements)

当你有一个指向某个 element 的 reference 时，你可以 use 那个 reference 来 alter 该 element 自身的 properties。这让你可以进行许多有用的 alterations，例如 adding、removing 或 altering attributes、changing classes、adding inline style information，等等。

```javascript
// creates a new div referenced in the variable 'div'
const div = document.createElement("div");
```

#### [Adding inline style](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#adding-inline-style)

```javascript
// sets the indicated style rule to the element in the div variable
div.style.color = "blue";

// set the entire inline style
div.setAttribute("style", "color: blue; background: white;");
```

通过 JS accessing 像 `background-color` 这样的 kebab-cased CSS property 时，你需要 use camelCase 配合 dot notation，或 bracket notation。在 using bracket notation 时，你可以 use camelCase 或 kebab-case，但 property name 必须是一个 string。

```javascript
// dot notation with kebab case: doesn't work as it attempts to subtract color from div.style.background
// equivalent to: div.style.background - color
div.style.background-color;

// dot notation with camelCase: works, accesses the div's background-color style
div.style.backgroundColor;

// bracket notation with kebab-case: also works
div.style["background-color"];

// bracket notation with camelCase: also works
div.style["backgroundColor"];
```

#### [Editing attributes](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#editing-attributes)

```javascript
// if id exists, update it to 'theDiv', else create an id with value "theDiv"
div.setAttribute("id", "theDiv");

// returns value of specified attribute, in this case "theDiv"
div.getAttribute("id");

// removes specified attribute
div.removeAttribute("id");
```

请参阅 MDN 关于 [HTML Attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes) 的 section，以了解 available attributes 的更多信息。

#### [Working with classes](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#working-with-classes)

```javascript
// adds class "new" to your new div
div.classList.add("new");

// removes "new" class from div
div.classList.remove("new");

// if div doesn't have class "active" then add it, or if it does, then remove it
div.classList.toggle("active");
```

toggle 一个 CSS style 通常是 standard 的做法（而且 cleaner），而不是 adding 和 removing inline CSS。

#### [Adding text content](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#adding-text-content)

```javascript
// creates a text node containing "Hello World!" and inserts it in div
div.textContent = "Hello World!";
```

#### [Adding HTML content](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#adding-html-content)

```javascript
// renders the HTML inside div
div.innerHTML = "<span>Hello World!</span>";
```

#### [innerHTML 的 Security risks](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#security-risks-of-innerhtml)

在 adding text 时，相比 innerHTML，Using textContent 更 preferred，因为 innerHTML 应当 used sparingly，以 avoid potential security risks。 要了解 using innerHTML 的 dangers，请观看这个[关于 preventing 这种 most common cross-site scripting attack 的视频](https://youtube.com/watch?v=ns1LX6mEvyM)。

继续之前，我们先花一点时间回顾已经讲过的内容，让你有机会练习一下。看看这个关于 creating 和 appending 一个 DOM element 到一个 webpage 的示例。

```html
<!-- your HTML file: -->
<body>
  <h1>THE TITLE OF YOUR WEBPAGE</h1>
  <div id="container"></div>
</body>
```

```javascript
// your JavaScript file
const container = document.querySelector("#container");

const content = document.createElement("div");
content.classList.add("content");
content.textContent = "This is the glorious text-content!";

container.appendChild(content);
```

在这个 JavaScript file 中，首先我们 get 我们的 HTML 中已经 exists 的 `container` div 的一个 reference。然后，我们 create 一个新的 div，并在 variable `content` 中 store 它。我们 add 一个 class 和一些 text 到 `content` div，最后 append 那个 div 到 `container`。在 JavaScript code 被 run 后，我们的 DOM tree 会是这样：

```html
<!-- The DOM -->
<body>
  <h1>THE TITLE OF YOUR WEBPAGE</h1>
  <div id="container">
    <div class="content">This is the glorious text-content!</div>
  </div>
</body>
```

请记住，JavaScript _并不_ alter 你的 HTML，而是 DOM - 你的 HTML file 看起来会和原来一样，但 JavaScript 会 changes 这个 browser 所 renders 的内容。

#### [JavaScript 的 Timing](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#timing-of-javascript)

你的 JavaScript 在大多数情况下，会在 JS file 被 run 或 HTML 中的 script tag 被 encountered 时 run。如果你在 file 的顶部 including 你的 JavaScript，其中许多 DOM manipulation methods 将无法 work，因为 JS code 正在 DOM 中的 nodes 被 created _之前_被 run。要 fix 这个问题，最简单的方法是在你的 HTML file 的底部 include 你的 JavaScript，这样它会在 DOM nodes 被 parsed 和 created 之后 run。

或者，你可以在你的 HTML document 的 `<head>` 中 link 这个 JavaScript file。Use 这个 `<script>` tag，其 `src` attribute containing 这个 JS file 的 path，并 include 这个 `defer` keyword，以便在 HTML 被 parsed _之后_ load 这个 file，如下所示：

```html
<head>
  <script src="js-file.js" defer></script>
</head>
```

进一步了解 [`defer` attribute for script tags](https://javascript.info/script-async-defer#defer)。

### [Exercise](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#exercise)

Copy 上面的示例到你自己的 computer 上的 files 中。要让它 work，你需要 supply 其余的 HTML skeleton，并 link 你的 JavaScript file，或者在 page 上的一个 script tag 中 put 这个 JavaScript。继续之前，请确保一切都在 working！

仅 using JavaScript 和上面展示的 DOM methods，Add 以下 elements 到这个 container：

1.  一个带有 red text 的 `<p>`，写着“嘿，我是 red！”
2.  一个带有 blue text、写着“我是一个 blue h3！”的 `<h3>`
3.  一个 `<div>`，带有 black border 和 pink background color，内部包含以下 elements：
    *   另一个写着“我在一个 div 里”的 `<h1>`
    *   一个写着“我也是！”的 `<p>`
    *   这一个的 Hint：在用 createElement creating 这个 `<div>` 后，先向它 append `<h1>` 和 `<p>`，然后再向这个 container adding 它。

### [Events](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#events)

既然我们已经掌握了用 JavaScript manipulating 这个 DOM，下一步就是学习如何让这一过程 dynamically 或 on demand 发生！Events 能让你的 pages 上出现这种奇妙效果。Events 是会在你的 webpage 上 occur 的 actions，例如 mouse-clicks 或 key-presses。用 JavaScript，我们可以让我们的 webpage listen to 并 react to 这些 events。

主要有三种方式可以做到这一点：

*   你可以在你的 HTML elements 上 specify function attributes directly。
*   你可以在你的 JavaScript 中的 DOM nodes 上 set properties，形式为 `on<eventType>`，例如 `onclick` 或 `onmousedown`。
*   你可以在你的 JavaScript 中向这些 DOM nodes attach event listeners。

Event listeners 肯定是首选的 method，但你也会经常看到其他方式被使用，所以我们会介绍全部三种方式。

我们要 create 三个 buttons，它们都会在 clicked 时 alert “Hello World”。请用你自己的 HTML file，或用 [CodePen](https://codepen.io/) 之类的工具，把它们都试一试。

#### [Method 1](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#method-1)

```html
<button onclick="alert('Hello World')">Click Me</button>
```

这个 solution 不太理想，因为我们正在用 JavaScript cluttering 我们的 HTML。此外，每个 DOM element 只能 set 一个“onclick” property，因此使用这种 method，我们无法因一个 click event 而 run multiple separate functions。

#### [Method 2](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#method-2)

```html
<!-- the HTML file -->
<button id="btn">Click Me</button>
```

```javascript
// the JavaScript file
const btn = document.querySelector("#btn");
btn.onclick = () => alert("Hello World");
```

#### [Reviewing arrow function syntax](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#reviewing-arrow-function-syntax)

如果你需要 review 这个 arrow syntax `() =>`，请查看这篇[关于 arrow functions 的 article](http://javascript.info/arrow-functions-basics)。

这样稍微好一些。我们已经从 HTML 中 moved JS 到一个 JS file 中，但仍然存在一个 DOM element 只能有一个“onclick” property 的问题。

#### [Method 3](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#method-3)

```html
<!-- the HTML file -->
<button id="btn">Click Me Too</button>
```

```javascript
// the JavaScript file
const btn = document.querySelector("#btn");
btn.addEventListener("click", () => {
  alert("Hello World");
});
```

现在，我们 maintain separation of concerns，而且如果有需要，我们也 allow 多个 event listeners。Method 3 要 flexible 和 powerful 得多，不过 set up 起来也稍微更 complex。

请注意，这三种 methods 都可以与 named functions 一起 used，如下所示：

```html
<!-- the HTML file -->
<!-- METHOD 1 -->
<button onclick="alertFunction()">CLICK ME BABY</button>
```

```javascript
// the JavaScript file
// METHOD 1
function alertFunction() {
  alert("YAY! YOU DID IT!");
}
```

```html
<!-- the HTML file -->
<!-- METHODS 2 & 3 -->
<button id="btn">CLICK ME BABY</button>
```

```javascript
// the JavaScript file
// METHODS 2 & 3
function alertFunction() {
  alert("YAY! YOU DID IT!");
}
const btn = document.querySelector("#btn");

// METHOD 2
btn.onclick = alertFunction;

// METHOD 3
btn.addEventListener("click", alertFunction);
```

Using named functions 可以大幅 clean up 你的 code，而且如果这个 function 是你会想在多个地方 do 的事，那么这就是一个_非常_好的主意。

用这三种 methods，我们都可以通过 passing 一个 parameter 给我们正在 calling 的 function，来 access 更多关于 event 的 information。请在你自己的 machine 上试试：

```javascript
btn.addEventListener("click", function (e) {
  console.log(e);
});
```

#### [理解 callbacks](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#understanding-callbacks)

当我们 pass in `alertFunction` 或 `function (e) {...}` 作为 `addEventListener` 的一个 argument 时，我们称其为一个 `callback`。一个 callback 就是一个被作为 argument passed into 另一个 function 的 function。

那个 callback function 中的 `e` parameter contains 一个 references **event** 本身的 object。在那个 object 中，你可以 access 许多有用的 properties 和 methods（即 live inside 一个 object 的 functions），例如哪个 mouse button 或 key 被 pressed，或关于这个 event 的 **target** 的 information - 即被 clicked 的那个 DOM node。`e` 这个 name 及其来历并没有什么神奇之处。JavaScript knows 这个 parameter 是一个 event，因为 by definition，一个 event listener callback takes 一个 `Event` object。当这个 callback 被 run 时，这个 event handler passes in 它自己对这个 event 的 reference。你可以在 [MDN 的 events 入门介绍](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events#event_objects)中阅读关于 event objects 的更多内容。

试试这个：

```javascript
btn.addEventListener("click", function (e) {
  console.log(e.target);
});
```

现在再试试这个：

```javascript
btn.addEventListener("click", function (e) {
  e.target.style.background = "blue";
});
```

挺酷的，对吧？

#### [Attaching listeners to groups of nodes](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#attaching-listeners-to-groups-of-nodes)

如果你正在 attaching 大量 similar event listeners 到许多 elements，这看起来可能是很多 code。有几种方法可以让这件事做得 more efficiently。我们在上面学过，可以用 `querySelectorAll('selector')` get 一个包含所有 matching 某个特定 selector 的 items 的 NodeList。为了给其中每一个 add 一个 listener，我们需要 iterate through 整个 list，如下所示：

```html
<div id="container">
  <button id="one">Click Me</button>
  <button id="two">Click Me</button>
  <button id="three">Click Me</button>
</div>
```

```javascript
// buttons is a node list. It looks and acts much like an array.
const buttons = document.querySelectorAll("button");

// we use the .forEach method to iterate through each button
buttons.forEach((button) => {
  // and for each one we add a 'click' listener
  button.addEventListener("click", () => {
    alert(button.id);
  });
});
```

说到 DOM manipulation 和 event handling，这只是冰山一角，不过已经足够让你开始做一些 exercises。在目前的 examples 中，我们一直在 using 这个 ‘click’ event exclusively，不过还有_很多_其他的可供你使用。

一些有用的 events 包括：

*   click
*   dblclick
*   keydown
*   keyup

你可以在 [W3Schools JavaScript Event Reference page](https://www.w3schools.com/jsref/dom_obj_event.asp) 上找到更完整的列表，以及每个 event 的说明。

### [Assignment](https://www.theodinproject.com/lessons/foundations-dom-manipulation-and-events#assignment)

Manipulating web pages 是 JavaScript language 的主要好处！作为 front-end developer，你很可能_每天_都会和这些 techniques 打交道，所以让我们练习一下吧！

1.  阅读 JavaScript Tutorial 的 DOM 系列中的以下小节，以更全面地了解 events 可以如何在你的 pages 中被 used。
    
    阅读时，请记住，这些一般思路可以 applied to 任何 event，而不只是 examples 中 used 的那些 - 但 specific to 某个 event type 的信息总可以通过 checking documentation 找到。请记住，这里的目标并不是深入理解这些 concepts，并能够立即 apply 它们。相反，你应该逐步认识你手头与 events 相关的各种 tools。
    
    *   [JavaScript events](https://www.javascripttutorial.net/javascript-dom/javascript-events/)
    *   [Mouse events](https://www.javascripttutorial.net/javascript-dom/javascript-mouse-events/)
    *   [Keyboard events](https://www.javascripttutorial.net/javascript-dom/javascript-keyboard-events/)
    *   [Event delegation](https://www.javascripttutorial.net/javascript-dom/javascript-event-delegation/)
    *   [这个 dispatchEvent method](https://www.javascripttutorial.net/javascript-dom/javascript-dispatchevent/)
    *   [Custom events](https://www.javascripttutorial.net/javascript-dom/javascript-custom-events/)
2.  通读 [理解 JavaScript 中的 Callbacks](https://dev.to/i3uckwheat/understanding-callbacks-2o9e)，以更深入地理解 callbacks。
    
3.  完成 MDN 的以下小节，检验你的技能：
    
    *   [Doing 一些 basic DOM manipulation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting#doing_some_basic_dom_manipulation)
    *   [Creating 一个 dynamic shopping list](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting#creating_a_dynamic_shopping_list)
