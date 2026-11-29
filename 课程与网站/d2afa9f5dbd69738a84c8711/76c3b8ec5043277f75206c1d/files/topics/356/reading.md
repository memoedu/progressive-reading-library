# What are streams

## Computer science

### Programming languages

#### Java

##### Working with data

###### IO streams

###### What are streams

        - 有时你的 program 应该处理位于它外部的 data，或者把 results 保存到一个 external destination。Java 提供了一个称为 **stream** 的 abstraction，它统一了对 disks、files、network locations 和其他 resources 的操作。

        - Input 和 output streams

          - 在某种意义上，一个 Java stream 类似于现实世界中的 water stream，它有 beginning（source）和 end（destination）。基于同样的 principles，IO streams 可以分为两组：

            - **[input streams](https://hyperskill.org/learn/step/9723)****，**它们从 source 读取 data；

            - **output** **streams**，它们把 data 写入一个指定的 destination。

          - 下图展示了这一点。

          - ![](../../media/905f216147914e5e05b80ea73092fd4058d38fc4924b1fa8ee99e773ec568109.png)

          - 事实上，你已经知道 IO streams 的两个具体例子：**System.in** 和 **System.out**。之前我们用它们从 console 读取 data、向 console 写入 data。

        - Byte 和 char streams

          - 根据 streams 如何表示 sequences of data，它们可以进一步分为两类：

            - **[byte streams](https://hyperskill.org/learn/step/5533)**，它们用于以 bytes 读取和写入 data；

            - **[char streams](https://hyperskill.org/learn/step/5533)**，它们用于按照 16-bit Unicode format 以 characters 读取和写入 data。

          - Char streams 让处理 text data 对 programmers 来说容易得多。与它们相比，byte streams 相当 low-level，但可以处理任何类型的 data，包括 multimedia。

        - Buffered streams

          - 有些 streams 使用一个 temporary memory location。首先，这样的 streams 把 data 读取或写入一个 temporary location，然后 data 从那里被移动到 source 或 destination。这个 temporary location 通常是一个 byte 或 character array，称为 **一个** **[buffer](https://hyperskill.org/learn/step/5533)**，整个过程称为 **buffering**。引入一个 intermediate memory location 的原因是，访问某些 sources 或 destinations 需要相当长的时间间隔。所以 buffering 是一种 optimization，它最小化与它们的交互次数。

          - 让我们看看 buffering 在 [output streams](https://hyperskill.org/learn/step/5533) 中如何工作。当你把 data 写入 stream 时，它首先被累积在一个 buffer 中。一旦 buffer 满了，整个存储的 data 就被写入 destination。

          - 有些 input streams 也有 buffering 特性。当一个 stream 第一次读取 data 时，它读取一个 buffer 能容纳的尽可能多的 data。即使只请求了少数几个 bytes 或 characters，buffered input stream 也会读取 bytes，直到 buffer 满了。下一次读取首先检查 buffer 中是否有任何未读取的 data。如果 buffer 包含一些未读取的 data，stream 就从 buffer 中取它，而不必与 source 交互。否则，它像第一次那样从 source 请求 data。

          - 现在让我们做几个练习，并详细看看 streams。
