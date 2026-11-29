# Output streams

## Computer science

### Programming languages

#### Java

##### Working with data

###### IO streams

###### Output streams

        - 尽管你可能觉得自己还没用过 streams，但你肯定已经用过类似的 constructions 来把数据 printing 到 console：

        - 
          ~~~
          System.out.println("Text to display");
          ~~~
          

        - 在 Java 术语中，**System.out** 是一个 **[output stream](https://hyperskill.org/learn/step/5533)**，它允许程序员把数据 print 到 console。这样，你就熟悉 output streams 了。现在是时候更详细地学习 streams 如何工作，并考虑其他例子了。

        - Destination

          - 正如我们从上一个主题中学到的， output stream 允许你把数据 write 到一个 **destination**。你可能已经用过的一些明显的 destinations 是 console 和 file。Disks、memory buffer、web sockets 或其他 network locations 也可以是 destination。一般来说，destination 是发送到 output stream 的数据所到达的 target endpoint。

          - Java standard library 提供了各种各样的 classes 来表示 output stream。相当多的这些 classes 是几个因素的结果。其中之一是每个 destination 都需要一种特定的方式来 write 到它。确实，writing 到 file 与 writing 到 web socket 不同！

        - Character streams

          - Character output streams 允许 writing text data：`char` 或 `String`。你可能之前已经用过像 `FileWriter` 和 `PrintWriter` 这样的 streams 来把 text data writing 到 files。它们两者，以及其他 character output streams，都有一个共同的 abstract ancestor `java.io.Writer`。让我们仔细看看它。

          - 这个 class 包含一组用于 writing 的 methods。这里列出了其中一些：

            - `void write(char[] cbuf)` writes 一个 char array

            - `void write(char[] cbuf, int off, int len)` writes 一个 char array 的一部分

            - `void write(int c)` writes 单个 character

            - `void write(String str)` writes 一个 string

            - `void write(String str, int off, int len)` writes 一个 string 的一部分

          - 另一个重要的 method 是 `close()`。应该调用它来防止 resource leaks。

          - 如果你熟悉 **try-with-resources** construction，你就知道它是防止 resource leaks 的更好方式。目前，出于学习目的，我们跳过它。

          - `Writer` 在 standard library 中有几个用于不同目的的直接 subclasses。例如，`FileWriter` 用于 writing 到 files。`StringWriter` 被设计用来 construct 一个 string。`CharArrayWriter` 使用 `char[]` 作为 destination。

          - 让我们考虑 `CharArrayWriter` class。除了从 `Writer` 继承的 methods 之外，这个 class 还有自己的 `toCharArray()` 和 `writeTo` methods。前者为 `char[]` 提供 content。后者把 content write 到另一个 writer。

          - 想象这样一种情况：你需要创建两种类型的 business cards。每种类型的 card 都有自己的 content，但 contact sections 是相同的。在这里，实现 `CharArrayWriter` 的 `writeTo` method 来为两张 cards 提供 contact sections content 会很方便。

          - 
            ~~~
            CharArrayWriter contactWriter = new CharArrayWriter();
            FileWriter bc1 = new FileWriter("business_card_1.txt", true);
            FileWriter bc2 = new FileWriter("business_card_2.txt", true);
            
            contactWriter.write("Phone: 111-222-333; Address: Java Avenue, 7");
            contactWriter.writeTo(bc1);
            contactWriter.writeTo(bc2);
            
            char[] array = contactWriter.toCharArray(); // writer content as char[]
            
            bc1.close();
            bc2.close();
            contactWriter.close();
            ~~~
            

          - 这里我们通过把 `true` 传给一个 `append` parameter，以 append mode 创建了 `FileWriter` objects。

        - Byte streams

          - 从 computer 的角度来看，任何 data 都只是一个 sequence of bits：0 或 1，它们通常被组装成 8 位的 bytes。换句话说，任何 data 都被表示为 serial set of bytes。这意味着 images、audio、videos 等等都有 binary format，即被表示为 sequence of bytes。实际上，text files 也有 byte representation：如果你还记得，characters 是 combinations of bytes。

          - Java 有一组称为 **byte output streams** 的 classes 用来 write bytes。

          - 标准库中的 byte output stream classes 继承 `java.io.OutputStream` abstract class。这个 class 包含三个用于 writing 的 methods：

            - `void write(byte[] b)` writes 一个 byte array

            - `void write(byte[] b, int off, int len)` writes 一个 byte array 的一部分

            - `abstract void write(int b)` writes 一个 single byte

          - 就像 [character streams](https://hyperskill.org/learn/step/8837) 一样，[byte streams](https://hyperskill.org/learn/step/8837) 也有 `void close()`，它们应当以类似的方式被 invoked。

          - 让我们看看标准库中 `OutputStream` 的一些 direct subclasses。 `FileOutputStream` 用于将 data 写入 file 作为 destination。`ByteArrayOutputStream` 如你可能猜到的那样允许写入 `byte[]` destination。像 `FilterOutputStream` 或 `PipedOutputStream` 这样的 classes 没有 endpoint destination，而是将 data 写入其他 output streams。这些 classes 应当是用于 data transformation 或可能提供 additional functionality 的 intermediate streams。

          - 让我们看一个使用 `FileOutputStream` 将某些内容写入 file 的 example。这个 class 有一组 constructors。其中一些是：

            - `FileOutputStream(String fileName)`

            - `FileOutputStream(String fileName, boolean append)`

            - `FileOutputStream(File file)`

            - `FileOutputStream(File file, boolean append)`

          - 参数 `append` 指示是 append（*true*）还是 overwrite（*false*）一个已存在的 file。

          - 了解这一点很有用：如果 file 尚不存在，`FileOutputStream` 会创建具有所提供名称的 file。它在 `FileOutputStream` 被 initialized 之后立即创建 file，即使你还没有尝试 write 到其中。

          - 现在让我们看看这段 snippet。

          - 
            ~~~
            byte[] data = new byte[] {'s', 't', 'r', 'e', 'a', 'm'};
            OutputStream outputStream = new FileOutputStream("sample.txt", false);
            outputStream.write(data);
            outputStream.close();
            ~~~
            

          - 运行这段 code 之后，你会看到一个内容为 `stream` 的 **sample.txt** file。

        - Character vs byte streams

          - 注意，上面考虑的所有 byte streams 的 methods 都只允许你 write bytes。这意味着你不能直接 write strings，必须先将其转换为 `byte[]`。所以如果你想将 string write 到 file，必须先将其转换为 bytes。例如，你可以为此使用 `getBytes()` method。

          - 
            ~~~
            String str = "stream"; 
            byte[] strAsBytes = str.getBytes(); // convert String to byte[]
            
            ~~~
            

          - 每次需要 write 某些内容时都将 `String` 转换为 `byte[]` 是低效且不便的。此外，许多 character streams 基于 **byte streams** 并且经过良好优化。所以如果你想 write 文本，不要重新发明轮子：使用 character output streams。

          - 另一方面，当你处理 binary files 时，例如 .jpg image 或 .pdf file，你将需要使用 byte streams。

        - Buffered streams

          - Output streams 在标准库中有 2 个执行 buffering 的 classes。

          - `BufferedOutputStream` 基于 buffering principle。它只有两个 constructors：

            - `BufferedOutputStream(OutputStream out)`

            - `BufferedOutputStream(OutputStream out, int size)`

          - 对 `BufferedWriter` 同样适用：

            - `BufferedWriter(Writer out)`

            - `BufferedWriter(Writer out, int size)`

          - 这些 classes 是 intermediate output streams。 它们将一个 output stream 作为 input，并在 delegating 到另一个 stream 之前进行 buffering。一个额外的 parameter `size` 是 [buffer](https://hyperskill.org/learn/step/8837) 的 size。如果你想通过将 buffer 中的所有 data 写入 destination 来 release 它们，可以使用 `flush()` method。它通常在你的 buffer 已满时或关闭 stream 之前被自动调用。

        - 结论

          - output stream 是一种将 data 写入 destination 的方式。destination 是 data 的目标端点，它可以是 file、console，甚至是一个 web socket。Streams 分为 byte 和 character 两类。Byte output streams 允许写入 byte 序列。这对于处理 binary files 是必要的。Character output streams 用于 text writing。Character output stream classes 通常以 *Writer* 结尾，因为它们通常 extend 一个抽象的 `java.io.Writer` class。类似地，byte output streams 以 *OutputStream* 结尾。有些 streams 在底层使用 buffering。这是一种广泛使用的 optimization，它试图最小化与 destination 之间代价高昂的 interaction。
