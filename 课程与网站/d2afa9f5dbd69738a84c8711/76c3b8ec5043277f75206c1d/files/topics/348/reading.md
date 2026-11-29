# What are bugs

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software quality

###### What are bugs

        - 一个 **software bug** 是会导致 program crash 或产生 invalid output 的 problem。software bugs 有很多原因；其中最常见的是 software design、coding 或对 requirements 的理解中的人为错误。

        - 一个 program 通常被称为 **stable**，如果它没有很多明显的 bugs。如果这个 program 有大量影响 functionality 并导致 incorrect results 的 bugs，它就被认为是 **buggy** 或 **unstable**。用户无法成功地与这样的 software 交互。在用户开始与你的 program 交互**之前**找到 bugs 很重要。

        - Bug 词源

          - 你可能已经听过“bug”这个术语，也能想象它的含义。这里有一个关于它的小故事。

          - 第一个 computer bug 是 Grace Murray 于 1947 在哈佛大学发现的，当时她正在研究 Mark II computer。在调查一个问题时，在继电器的触点之间发现了一只真正的飞蛾。这只飞蛾被取出并记录到日志簿中，该日志簿现在位于华盛顿特区的史密森尼学会美国国家历史博物馆。

          - 所以，computer errors 常被称为 bugs。这个术语用于描述任何不正确的 program behavior，直到确定错误的具体性质为止。

          - ![](../../media/80b95c9e73c57b33137b808fbf4890bf660a1da50268f9573fff2472d321e9e7.jpg)

          - Some Internet sources give a different story of this term. You can google it if you are interested. Let us know if you find a story most credible to you.

        - 为什么 programs 会有 bugs？

          - 开发者常说，没有 bugs 的 program 是不存在的。software 中出现 bugs 有一些常见原因：

            - 团队中的 communication issues；

            - 对 requirements 的 misunderstanding；

            - software complexity；

            - programming errors（programmers 和其他人一样也会犯错）；

            - time pressure；

            - 使用不熟悉的 technologies；

            - third-party library 中的 error（是的，这也会发生）。

          - 在本课程中，你主要会遇到由对给定 requirements 的 misunderstanding 或 programming errors 引起的 bugs。

        - 避免 bugs

          - 在大型 program 中几乎不可能避免所有 bugs，但可以减少它们的数量。这里我们给你五个步骤，可以帮助你在教育课程和工业编程中做到这一点。

            - **确保你知道该做什么。**作为一名 programmer，你需要理解你将要处理的 program 的 requirements。如果你有疑问，你总能在互联网上或 fellow developers 中找到帮助。

            - **Decompose 一个 program** 为易于浏览和理解的小单元。良好的 architecture 会降低 software complexity，从而减少 errors 的数量。

            - **Write easy-to-read-code** 并遵循这门 language 的所有 standards。它也会让你 make fewer errors。

            - 用 boundary input values **Run the program**。不要忘记考虑不同的 cases：0 或一个巨大的 number 作为 input value，0 或 1 element 作为 input sequence。这样的 cases 常常 reveal bugs。

            - **Write automated tests**，它们会在 build time 检查这个 program。

          - 在本 topic 中我们不会讨论 automated tests，但之后我们会回到这一点。目前，你可以简单地创建一组 input values 并手动 run the program（正如 step 4 中所描述的那样）。

        - Debugging

          - 假设你知道你的 program 对某些 input values 不能正确工作。要 fix 这个 bug，你需要在 code 中找到它，然后做一些 changes。

          - 要定位一个 buggy place，你可以：

            - read the code，并试着理解它对 input values 做了什么；

            - start the debugger，查看 variables 的当前 values 以及这个 program 的 control flow；

            - 在 code 的关键部分 print 这个 program 的当前 state（logging），然后分析它。

          - 上述 approaches 的组合会让你找到你的 program 中的大多数 bugs。

        - Conclusion

          - 让我们总结一下这个 topic。一个 bug 是一个 program 的 incorrect behavior。不过，有一些方法可以减少 bugs 的数量。例如，理解这个 program 的 requirements、遵循这门 language 的 standards、构建这个 program 的清晰 architecture、用 boundary values 检查这个 program，以及使用 automated tests。

          - 如果你仍然碰巧有一个 bug，首先，你需要在 code 中定位它。为此，你可以使用一个 debugger 或 logging，或者通过阅读 code 来试着理解它对 input values 做了什么。使用这些 tips，你很可能就会避免编写 buggy programs 并花时间 debugging 它们。
