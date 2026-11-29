# Clean Code

[原课页](https://www.theodinproject.com/lessons/foundations-clean-code)

### [Introduction](https://www.theodinproject.com/lessons/foundations-clean-code#introduction)

你可能觉得，developer’s work 大多涉及 writing code。然而，实际上，大量时间都花在 _reading_ code 上。这包括由其他团队成员 written 的 code、由已经不在你团队中的人 written 的 code，甚至还有你两周前 wrote、但现在可能已经记不太清的 code。

不要觉得这些 principles 是你需要立即掌握的东西。每个人有时都会 writes messy code，即使是 professionals 也一样。我们在这里想做的是给你一些 guidelines，帮助你在不断实践的过程中 improve 你的 code 的 readability。你 write code 越多，它在 readability 和其他方面就会变得越 better。

试试这些想法，并尝试在 writing code 时将它们融入你的思考过程，但不要因为自己没有 writing elegant, crystal-clear code 而苛责自己。着眼于逐步进步，而不是追求完美。

说完这些，我们开始吧！

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-clean-code#lesson-overview)

本节包含你将在本课中学习的主题的总体概述。

*   了解如何 distinguish hard to read code from easy to read code。
*   Use programming principles 来 make 你的 code cleaner。
*   Write good comments。

### [什么是 clean code？](https://www.theodinproject.com/lessons/foundations-clean-code#what-is-clean-code)

看看以下 examples：

Example A:

```javascript
const x= function (z){
   const w = "Hello ";
return w +  z

 }

x("John");
```

Example B:

```javascript
const generateUserGreeting = function (name) {
  const greeting = "Hello ";
  return greeting + name;
};

generateUserGreeting("John");
```

这些 examples 中，你觉得哪个 easier to read？后一个是 more meaningful 的，这一点一眼就很清楚。令人意外的是，这两个 functions 都 perform 完全相同的 task（而且方式也完全相同！），并且都是 valid code。但第二个是 much more readable 的。为什么？

在第一个 example 中，single-letter variables 被 used，而且 indentation 和 spacing 是 inconsistent 的。结果就是一段 confusing 且 messy 的 code。

假设你正在某个 project 中，与 written 第一个 function 的人 collaborating。你要花多长时间才能 decipher 其中发生了什么，从而继续自己的工作？又或者，这是你自己之前 written 的，而你已经完全忘记它的存在了。在这两种情况下，你最终都会明白发生了什么，但这个过程不会令人愉快。

Example B represents cleaner code。虽然你可能不知道每个部分的作用，但猜出发生了什么会容易得多，因为这些 functions 和 variables 都被 named clearly。indentation 和 spacing follow 一个 consistent 且 logical 的 pattern。

在 loop 或 callback function 中，Single characters 可以被 used as variable names，但在其他地方应 avoid 它们。

#### [关于 camelCase](https://www.theodinproject.com/lessons/foundations-clean-code#about-camelcase)

camelCase 是一种 naming convention，它 allows writing multiple words together，而不带 spaces 或 punctuation。在 camelCase 中，当一个 variable name 像我们的 `setTimeout` example 一样 consists of multiple words 时，first word 会被 written completely in lowercase，而 second word (以及任何 subsequent words) 的 first letter 会被 capitalized。

在本课中，我们的大多数 variables 和 functions 都会被 named using camelCase。虽然并非每种 language 都 uses 这种 convention，但它在 JavaScript 中很常见，所以它会是一个值得 follow 的好 example。

#### [Conventions 只是 conventions](https://www.theodinproject.com/lessons/foundations-clean-code#conventions-are-only-conventions)

虽然本课分享了一些关于如何 clean up code 的 examples，但实际上，每个组织都会有不同的具体 approaches，其中一些可能与我们在本课中的 examples 略有不同。没有什么是绝对的。

最重要的是，这些 approaches 都服务于同一个总体目的 - improve code readability 和 maintainability。在你需要 follow 一套特定的 conventions 之前，follow 某种 convention 并与其保持 consistent 是明智的。

### [Naming functions 和 variables](https://www.theodinproject.com/lessons/foundations-clean-code#naming-functions-and-variables)

在我们的第一个 example 中，我们已经谈到了 naming things _meaningfully_ 的重要性。让我们进一步分析，什么样的 variable 或 function name 才是好的。

#### [一个好的 name 是 descriptive](https://www.theodinproject.com/lessons/foundations-clean-code#a-good-name-is-descriptive)

在我们的好 example 中，我们有一个 variable `greeting`，parameter `name` 会被 concatenated 到它。这个 function 被 named `generateUserGreeting`，而这个 function does 的事情正如这个 name 所暗示的那样。不错、clean，而且 understandable。

现在，试着想象一下与别人谈论那个糟糕的 example 的情景。这个 function 被 named `x`，其中有 `z` 和 `w` 这样的 variables。唉，真不怎么样。

#### [Use consistent vocabulary](https://www.theodinproject.com/lessons/foundations-clean-code#use-consistent-vocabulary)

同一 type 的 Variables 最好 follow 一个 consistent naming system。请看下面这些来自一个 game 的 examples：

```javascript
// Consistent naming
function getPlayerScore();
function getPlayerName();
function getPlayerTag();
```

它们都 follow 同一种 naming system：“get 一个 thing”。现在请看下面的内容：

```javascript
// Inconsistent naming
function getUserScore();
function fetchPlayerName();
function retrievePlayer1Tag();
```

在这个 inconsistent example 中，有三个不同的 verbs 被 used 于这些 functions。虽然它们的含义都相近，但乍看之下，你可能会以为不同的 verbs 被 used 是出于某个特定原因 (例如，在某些 contexts 中，“getting” 可能并不与 “fetching” _完全_ 相同)。此外，`User`、`Player` 和 `Player1` 之间有什么区别？如果没有区别，那么最好 use 同一个 name，例如 `Player`。Consistency allows for predictability。

Variables 最好 begin with 一个 noun 或一个 adjective (也就是一个 noun phrase)，因为它们通常 represent “things”，不论这个 thing 是一个 string、一个 number 等等。Functions represent actions，所以最好 begin with 一个 verb。

```javascript
// Preferable
const numberOfThings = 10;
const myName = "Thor";
const selected = true;

// Not preferable (these start with verbs, could be confused for functions)
const getCount = 10;
const showNorseGods = ["Odin", "Thor", "Loki"];

// Preferable
function getCount() {
  return numberOfThings;
}

// Not preferable (myName doesn't represent some kind of action)
function myName() {
  return "Thor";
}
```

### [Use searchable 和 immediately understandable names](https://www.theodinproject.com/lessons/foundations-clean-code#use-searchable-and-immediately-understandable-names)

有时，你可能会忍不住 use “magic values”，也就是 explicit values，例如 bare numbers 或 strings。让我们再看一个 example：

```javascript
setTimeout(stopTimer, 3600000);
```

问题很明显。magic number `3600000` 意味着什么，这个 timeout 会 count down 多久才 executing `stopTimer`？即使你知道 JavaScript understands time in milliseconds，你也可能需要一个 calculator 或 Google，来 figure out 它 represents 多少 seconds 或 minutes。

现在，让我们通过 introducing 一个 descriptive variable，让这段 code 更 meaningful：

```javascript
const ONE_HOUR = 3600000; // Can even write as 60 * 60 * 1000;

setTimeout(stopTimer, ONE_HOUR);
```

好多了，是不是？这个 variable 以一个 descriptive name 被 declared，而且在 reading 这段 code 时，你不需要 perform 任何 calculations。

你可能会好奇，为什么这个 variable 是 declared with all caps 的，而我们之前推荐的是 camelCase。这是一种 convention，只有当 programmer 完全确定这个 variable _truly_ 是一个 constant 时才应使用，尤其是当它 represents 某种 concept，例如某个 duration of time 时。我们知道，一个 hour 中的 milliseconds 永远不会 change，因此在这里这样做是合适的。记住，这只是一种 convention。并非所有人都一定会采用相同的做法。

### [Indentation 和 line length](https://www.theodinproject.com/lessons/foundations-clean-code#indentation-and-line-length)

现在该来看看更有“争议”的话题了（有个笑话讲的是 [coders 因 indent 时使用 spaces 还是 tabs 而起的战争](https://www.reddit.com/r/programming/comments/p1j1c/tabs_vs_spaces_vs_both/)）。

真正重要的是 _consistency_。选择一种 indent 的方式并坚持使用。不同的 JavaScript style guides 会推荐不同的 options，没有哪一种确实优于另一种。我们会在之后的 curriculum 中更详细地介绍 style guides 和相关 tools。

#### [Line length](https://www.theodinproject.com/lessons/foundations-clean-code#line-length)

同样，不同的 style guides 会为此推荐不同的 options，但它们几乎_全都_建议 limiting 每个 line of code 的 length。

一般来说，如果你 manually break 那些 longer than 大约 80 characters 的 lines，你的 code 会更容易 read。许多 code editors 的 display 中都有一条 line，用来 show 你何时 crossed 这个 threshold。在 manually breaking lines 时，你应该尽量 break immediately _after_ 一个 operator 或 comma。

接下来，format continuation lines 有几种方式。例如，你可以：

```javascript
// This line is a bit too long
let reallyReallyLongLine = something + somethingElse + anotherThing + howManyTacos + oneMoreReallyLongThing;

// You could format it like this
let reallyReallyLongLine =
  something +
  somethingElse +
  anotherThing +
  howManyTacos +
  oneMoreReallyLongThing;

// Or maybe like this
let anotherReallyReallyLongLine = something + somethingElse + anotherThing +
                                  howManyTacos + oneMoreReallyLongThing;
```

不同的 formats 不一定有对错之分，不同的人也可能有不同的偏好。采用你觉得合理的方式，并保持 consistent。

### [Semicolons](https://www.theodinproject.com/lessons/foundations-clean-code#semicolons)

Semicolons 在 JavaScript 中_mostly_是 optional 的，因为如果它们被 omitted，JavaScript interpreter 就会 automatically insert 它们。这项 functionality 在某些情况下_可能_ break，leading to 你的 code 中的 bugs，因此我们建议你习惯 adding semicolons。

无论你是否这样做，consistency 仍然是最主要的。

### [关于 comments](https://www.theodinproject.com/lessons/foundations-clean-code#about-comments)

Comments 是一种很好的 tool，但和任何好 tool 一样，它们也可能被 misused。尤其是对于刚开始 coding 之旅的人来说，或许会很想让 comments explain code 正在做的_一切_。这通常不是一种好的 practice。让我们看看 commenting 时的一些常见 pitfalls，以及它们_为什么_是 pitfalls。

#### [当你应该 using git 时，不要 comment](https://www.theodinproject.com/lessons/foundations-clean-code#dont-comment-when-you-should-be-using-git)

你可能会很想让你的 code 中有 comments，来 explain 你所做的 changes 或 additions。例如：

```javascript
/**
 * 2023-01-10: Removed unnecessary code that was causing confusion (RM)
 * 2023-03-05: Simplified the code (JP)
 * 2023-05-15: Removed functions that were causing bugs in production (LI)
 * 2023-06-22: Added a new function to combine values (JR)
 */
```

问题在于，你已经有了一个用于 track changes 的 tool - git！Keeping track of 这些 comments 会变成一件苦差事，而且你对发生过什么的了解也会不完整。你的 files 还会 contain 不该出现在其中的 bloat。

通过 using git，所有这些 information 都会在 repository 中整齐地 organized，并且通过 `git log` 就能 readily accessible。

同样的道理也适用于不再被 used 的 code。如果你将来又需要它，只要查阅你的 git commits 即可。在 testing 其他内容时，对某些内容进行 Commenting out 当然没问题，但一旦一段 code 不再需要，就直接 delete 它。不要让你的 files 中还留着像这样的东西：

```javascript
theFunctionInUse();
// oldFunction();
// evenOlderUselessFunction();
// whyAmIEvenHereImAncient();
```

#### [说明为什么，而不是怎么做](https://www.theodinproject.com/lessons/foundations-clean-code#tell-why-not-how)

理想情况下，comments 不会 provide duplicates 你的 code 的 pseudocode。好的 comments 会 explain 一段 code 背后的 _reasons_。有时你甚至完全不需要 comment！

假设我们有一个 string，其中一部分 text 位于 square brackets 内，而我们想 extract 这些 brackets 内的 text。

```javascript
// Function to extract text
function extractText(s) {
  // Return the string starting after the "[" and ending at "]"
  return s.substring(s.indexOf("[") + 1, s.indexOf("]"));
}
```

这些 comments 只是 describe 我们从 code 本身就能看出的内容。稍微更有用的 comments 可以 explain 这些 code 背后的 reasons。

```javascript
// Extracts text inside square brackets (excluding the brackets)
function extractText(s) {
  return s.substring(s.indexOf("[") + 1, s.indexOf("]"));
}
```

但我们往往可以让 code 自己说明一切，而不需要 comments。

```javascript
function extractTextWithinBrackets(text) {
  const bracketTextStart = text.indexOf("[") + 1;
  const bracketTextEnd = text.indexOf("]");
  return text.substring(bracketTextStart, bracketTextEnd);
}
```

在第一个 example 中，这些 comments repeat 了两次 code 所做的事。但要了解这些，你本来只需 read 这些 code，所以这些 comments 是 redundant 的。

在第二个 example 中，这条 comment clarifies 了这个 function 的 purpose：从一个 string 中 extracting square brackets 之间的 text，而不只是“extracting text”。这很有帮助，但我们可以做得_更_好。

在最后一个 example 中，完全不需要 comments。descriptive functions 和 variable names 的使用 eliminates 了额外解释的需要。挺不错吧？

**这并不意味着好的 code 应该 lack comments。**我们来看一个 comment 能发挥有益作用的 example：

```javascript
function calculateBMI(height, weight) {
  // The formula for BMI is weight in kilograms divided by height in meters squared
  const heightInMeters = height / 100;
  const bmi = weight / (heightInMeters * heightInMeters);
  return bmi;
}
```

这条 comment 用 plain English 帮读者回顾 BMI 是如何 calculated 的，让读者看出 height 为什么需要 converted，以及接下来的 calculation 在做什么。我们的 naming 已经差不多了，但这条 comment 仍然增添了 clarity。

在许多情况下，well-placed comments 是无价的。它们可能会 explain 为什么某段 unintuitive 的 code 是必要的，或者从更大的角度 explain 为什么某个 function 在这里而非那里被 called _尤其_重要。assignment section 中 linked 的那篇文章对此有更深入的探讨。

### [总结](https://www.theodinproject.com/lessons/foundations-clean-code#in-conclusion)

既然我们已经讨论了这些想法，不妨回顾一下开头分享的提醒。不要试图 write perfectly clean code，这只会让你感到沮丧。Writing “spaghetti” 是不可避免的；每个人偶尔都会这样。只要记住这些想法，随着时间推移并保持耐心，你的 code 就会开始变得 cleaner。

学习 write clean code 是一个不断改进的过程。即使你_完成_ The Odin Project，这个过程仍会继续。这节 lesson 旨在成为这段旅程的 primer 和起点。

> 出色的 code 来自经验。经验来自不那么出色的 code。

### [Assignment](https://www.theodinproject.com/lessons/foundations-clean-code#assignment)

1.  阅读 [10 条关于 Keeping 你的 Programming Code Clean 的 Principles](https://onextrapixel.com/10-principles-for-keeping-your-programming-code-clean/)，获取一些关于 clean code 的实用建议。
2.  为了更好地理解良好的 comment practices，请阅读关于 [comments telling 我们 code 为什么 works](https://blog.codinghorror.com/code-tells-you-how-comments-tell-you-why/) 的文章，以及如何 [在没有 comments 的情况下 code](https://blog.codinghorror.com/coding-without-comments/) 的文章。
