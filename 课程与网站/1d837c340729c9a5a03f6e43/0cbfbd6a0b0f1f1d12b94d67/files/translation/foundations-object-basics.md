# Object Basics

[原课页](https://www.theodinproject.com/lessons/foundations-object-basics)

### [Introduction](https://www.theodinproject.com/lessons/foundations-object-basics#introduction)

恭喜你学到了 Foundations 最后几课中的一课！到这里，你已经学习了 JavaScript 的许多 fundamentals。在本课中，你将学习 Objects - 一个 key-value pairs 的 collection - 以及一些更 powerful 且 commonly used 的 array methods。

不知不觉间，你就会更好地理解 objects 和 arrays 有多 powerful，以及它们如何都能成为你的 JavaScript tool kit 中不可或缺的一部分！

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-object-basics#lesson-overview)

本节包含你将在本课中学习的主题的总体 overview。

*   Creating objects.
*   Accessing object properties.
*   Using multiple object operators.
*   理解 object 和 primitive data types 之间的 differences。

### [Objects](https://www.theodinproject.com/lessons/foundations-object-basics#objects)

Objects 是 JavaScript language 中_非常_重要的一部分，虽然大多数情况下，你可以不必操心它们就 accomplish simple 甚至 intermediate tasks，但你将尝试的任何实际 project 都会 feature Objects。Objects 在 JavaScript 中的 uses 可以很快变得深入，所以目前我们只会介绍 basics。之后还会深入学习。

1.  这篇 JavaScript.info [关于 objects 的 article](https://javascript.info/object) 是最适合入门的地方。你不需要做 page 末尾的 exercises。
2.  跟着 [MDN 的“JavaScript object basics”](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects/Basics) 学习。跳过“Introducing constructors”这一节，因为这是一个更 advanced 的主题，我们会在课程后面再讲到。

### [objects 和 primitives 之间的 Differences](https://www.theodinproject.com/lessons/foundations-object-basics#differences-between-objects-and-primitives)

之前在课程中，你已经学习了 [primitive data types](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals)。现在，你也见过 object data type，它 includes 但不 limited to objects ({key: value}), arrays 和 functions。二者的主要 difference 是 primitives 只能 contain 一个 single thing (string, number 等)。Objects data types 被 used to store 一个 data 的 collection 和更 complex 的 entities。

除了 formal differences，还有一些 technical differences，会 affect 我们如何 use 每种 data type。当你 define 一个 primitive variable 时，它会 contain 一份 provided 给它的 information 的 copy：

```javascript
let data = 42;
// dataCopy will store a copy of what data contains, so a copy of 42
let dataCopy = data;

// which means that making changes to dataCopy won't affect data
dataCopy = 43;

console.log(data); // 42
console.log(dataCopy); // 43
```

另一方面，当你 define 一个 object variable 时，它会 contain 一个 provided 给它的 object 的 _reference_：

```javascript
// obj contains a reference to the object we defined on the right side
const obj = { data: 42 };
// objCopy will contain a reference to the object referenced by obj
const objCopy = obj;

// making changes to objCopy will make changes to the object that it refers to
objCopy.data = 43;

console.log(obj); // { data: 43 }
console.log(objCopy); // { data: 43 }
```

这个 behavior 对你来说并不陌生。在上一个 project 中，你通过 using references，made changes to 那个 Etch-A-Sketch grid 中的 cells。我们以这个 code snippet 为例：

```javascript
const element = document.querySelector("#container");
element.style.backgroundColor = "red";
```

我们正在 mutating 我们 declared 的那个 variable (`element`)，但这些 changes 会 affect DOM 中的 corresponding node。为什么会这样？我们 code 中的那个 node 是我们的 DOM uses 的 same node 的一个 **reference**。如果 `element` 不是一个 reference，而是那个 node 自身的一个 copy (就像 primitive data types behave 的方式)，那么 mutating 它就会**没有** effect，因为 changes 只会 affect 那个 copy，而不是 original。

当我们 pass arguments to 一个 function 时，也需要考虑这个 behavior。我们以下面的 functions 为例：

```javascript
function increaseCounterObject(objectCounter) {
  objectCounter.counter += 1;
}

function increaseCounterPrimitive(primitiveCounter) {
  primitiveCounter += 1;
}

const object = { counter: 0 };
let primitive = 0;

increaseCounterObject(object);
increaseCounterPrimitive(primitive);
```

花点时间猜一猜，在我们 make 这些 function calls 之后，`object` 会发生什么，`primitive` 又会发生什么。

如果你的回答是这个 object counter 会 increase by 1，而这个 primitive counter 不会 change，那么你答对了。请记住，这个 parameter `objectCounter` contains 一个 _reference_，它与我们给它的那个 `object` variable 对应的是 same object，而 `primitiveCounter` 只 contains 这个 primitive value 的一个 copy。

#### [Reassigning object data type variables](https://www.theodinproject.com/lessons/foundations-object-basics#reassigning-object-data-type-variables)

当我们 mutate 一个 referenced by multiple variables 的 object 时，这个 change 对所有那些 variables 都会是 visible，因为它们都 reference 这个 same object。不过，reassigning 其中一个 variables 到一个新的 object，并不会也 reassign 其他 variables。例如：

```javascript
let animal = { species: "dog" };
let dog = animal;

// reassigning animal variable with a completely new object
animal = { species: "cat" };

console.log(animal); // { species: "cat" }
console.log(dog); // { species: "dog" }
```

### [Assignment](https://www.theodinproject.com/lessons/foundations-object-basics#assignment)

1.  既然你已经接触过 objects，就回到那些 [array methods exercises](https://javascript.info/array-methods#tasks)，它们位于几节课前那篇 JavaScript.info 的 array methods 文章末尾。只做以下 exercises：
    *   `Map to names`
    *   `Map to objects`
    *   `Sort users by age`
    *   `Get average age`
    *   `Create keyed object from array`
2.  更多关于 objects 的练习（在 arrays 里面！）。Fork 并 clone Wes Bos 的 [JavaScript30 repository](https://github.com/wesbos/JavaScript30)。要跟着这两个视频 exercises 一起做，你需要 open 这个 `index-START.html` file。
    *   [04 - Array Cardio Day 1](https://www.youtube.com/watch?v=HB1ZC7czKRs)
    *   [07 - Array Cardio Day 2](https://www.youtube.com/watch?v=QNmRfyNg1lw)
3.  前往这个 [JavaScript exercises repository’s `foundations/object_basics` directory](https://github.com/TheOdinProject/javascript-exercises/tree/main/foundations/object_basics)。按顺序完成以下 exercises 之前，请先阅读各自的 README file（提醒一下，你随时都可以查看这个 [repo 自己的 README](https://github.com/TheOdinProject/javascript-exercises#how-to-use-these-exercises "JavaScript exercises repo README") 来了解一般说明）：
    
    *   `01_calculator`
    *   `02_palindromes`
    *   `03_fibonacci`
    *   `04_getTheTitles`
    *   `05_findTheOldest`
    
    Note：这些 exercises 的 Solutions 可以在每个 exercise 的 `solution` folder 中找到。
    

如果你感到不知所措或卡住了，别怕回头复习，也可以在 [TOP Discord server](https://discord.gg/fbFCkYabZB) 中寻求帮助！
