# Object class

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### The base class

###### Object class

            - Java Standard Library 有一个名为 `Object` 的 class，它是所有 standard classes 和你的 custom classes 的默认 parent。每个 class 都隐式地 extends 这一个，因此它是 Java programs 中 inheritance 的 root。这个 class 属于默认导入的 `java.lang` package。

            - Instantiating Object class

              - 让我们创建一个 `Object` class 的 instance。

              - 
                ~~~
                Object anObject = new Object();
                ~~~
                

              - `Object` class 可以 refer to 任何 class 的 instance，因为任何 instance 都是一种 `Object`（*upcasting*）。

              - 
                ~~~
                Long number = 1_000_000L;
                Object obj1 = number; // an instance of Long can be cast to Object
                
                String str = "str";
                Object obj2 = str; // the same with an instance of String
                ~~~
                

              - 当我们 [declare](https://hyperskill.org/learn/step/3596) 一个 class 时，我们可以显式地 extend `Object` class。然而，这没有意义，因为 extension 已经隐式地完成了。我们建议你在代码中避免 redundancy，但这里有一个例子，以防万一：

              - 
                ~~~
                class A extends Object { }
                ~~~
                

              - 在你自己的 solutions 中，写 `class A { }` 就足够了。

            - Object class 提供的 methods

              - `Object` class 向所有 subclasses 提供一些 common methods。它有九个 [instance methods](https://hyperskill.org/learn/step/3596)（不包括 overloaded methods），它们可以分为四组：

                - **thread synchronization\:** `wait`, `notify`, `notifyAll`;

                - **object identity**: `hashCode`, `equals`;

                - **object management**: `finalize`*,* `clone`*,* `getClass`*;*

                - **human-readable representation**: `toString`;

              - 这种对 methods 分组的方式并不完美，但它可以帮助你记住它们。以下是这些 methods 的更详细说明：

                - 第一组 methods（`wait`, `notify`, `notifyAll`*）*用于在 multithreaded applications 中工作。

                - `hashCode` 返回该 object 的一个 hash code value。

                - `equals` 指示某个其他 object 是否 **"equal to"** 这一个。

                - 当 GC 想要清理某个 object 时，`finalize` 会被 garbage collector（GC）在该 object 上调用。（**Note\:** 从 JDK 9 起，这个 method 已被 deprecated）。

                - `clone` 创建并返回该 object 的一个 copy。

                - `getClass` 返回 `Class` 的一个 instance，它带有关于 runtime class 的信息。

                - `toString` 返回该 object 的一个 string representation。

              - 上面列出的有些 methods 是 native，这意味着它们是用 **native** code 实现的。它通常用 C 或 C++ 编写。Native methods 通常用于与 system calls 或用其他 programming languages 编写的 libraries 进行 interface。

              - 在接下来的 topics 中，我们将更详细地考虑这些 [class methods](https://hyperskill.org/learn/step/3596)。

            - Conclusion

              - `Object` class 是 `java.lang` package 中的一个 default class，并且是 Java programs 中 inheritance 的 root。任何 class 的每个 instance 都是一种 `Object`，因此在声明一个 class 时无需显式地 extend 它。它向所有 subclasses 提供了一些 common methods，包括九个 instance methods，为方便起见，本 topic 将它们分为四组。其中一些 methods 是 native，因此你可以用它们与 system calls 或其他 programming language libraries 进行 interface。你将在接下来的 topics 中学习这些 methods。
