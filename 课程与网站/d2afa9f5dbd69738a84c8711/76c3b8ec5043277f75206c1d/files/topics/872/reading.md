# Operating systems

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Operating systems

###### Operating systems

      - 怎么会有成千上万台彼此不同的计算机，却能够运行相同的 programs？你有没有想过 programs 是如何与 hardware 交互的？答案是：我们有 **operating systems**。

      - Operating system

        - 一个 operating system（OS） 是一组 software，它 manages 所有其他 applications 与 hardware 之间的 communication。 它把一台计算机变成不只是几个金属部件的东西，也就是一个能够有效执行不同任务的复杂系统。

        - 有许多 operating systems。对于 personal computers，最流行的是 Microsoft Windows、macOS 和 Linux distributions。两大 mobile operating systems 是 Android 和 iOS。就连智能水壶和冰箱也有自己的 OS！

        - 当然，面向如此多种设备的 operating systems 极其多样。它们的共同点是它们向 programs 以及使用它们的人所提供的 means。

        - 一方面，你最喜欢的 browser 在 Windows 上与在 macOS 上相同，这只是一个 illusion。另一方面，你可以在具有相同 OS 的不同计算机上运行相同的 application。

      - OS functions

        - 一个 operating system controls 计算机 software 与 hardware 之间的 communication。一个 OS 可以给 programs 对 processor units、memory、hard drives、network、peripherals 和其他 resources 的 restricted access。

        - 你可以运行一个 browser、一个 media player 和另外十个 applications，而你的 OS 就是那个 allocates 这些 applications 正常运行所需的所有 resources 的东西。同时，一个 OS 充当公正的裁判，不允许任何 application 使用超过它实际需要的 resources。

        - 作为 applications 与 hardware 之间的 mediator，一个 OS 让我们能够与设备通信，而无需深入了解其 specifics 或 mechanics。

        - ![](../../media/fc48f13fb1a3b31f1c7fdd95b0edcb42d39f0bdd7f53861809eef4bcf48dccae.png)

        - 任何 operating system 都有若干 essential functions。以下是其中一些的列表：

          - Data protection 和 secure access；

          - Resource management；

          - Hardware 与 peripherals 之间的 interaction；

          - File management；

          - 运行其他 programs。

        - 还可以区分出现代 operating systems 的更多 functions，但上面列出的这些对初学者来说已经足够了。

      - OS components

        - **kernel** 是所有 operating systems 中必需的核心部分。通常，它是你打开计算机时最先加载的 programs 之一。它提供运行你想要的 programs 所需的一切必要 means。

        - 当你启动一个 OS 时，你经常会看到 Graphical User Interface （GUI）**。**它是允许用户使用 graphical icons 和 audio indicators 与设备交互的 interface。与 OS 交互的另一种方式是在称为 Command-Line Interface （CLI）的基于文本的 terminal 中使用 commands。

        - ![](../../media/a7e92693a8a2e51d871001d8c96d343d9c4b0679e3f80786f719f47133a23c88.png)

        - 有 two types 的 kernels：**monolithic** 和 **microkernels**。一个 monolithic kernel 是一个 large program，它 performs 大多数 OS functions。同时，一个 microkernel 只 performs 一小部分 operating system functions，但我们可以用 additional modules 来 extend 它，这些 modules 称为 **drivers**。

        - 除了 kernel 和 graphical user interface 之外，operating system 还有其他重要部分。现在，用下面的图片来复习我们到目前为止讲过的所有内容：

        - ![](../../media/dd00281551397c7c35df5a0d29b502779a4f25f29be233e014afd0701f0d9aac.png)

      - Conclusion

        - 一个 operating system 会以我们上面描述的方式高效地 distributes 计算机的 resources。关键是要理解，没有 operating system，就不可能使用计算机。

        - 现在你了解了 operating systems 的主要 functions 及其 essential elements。让我们来测试一下你到目前为止学到的内容！
