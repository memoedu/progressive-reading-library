# Input streams

## Computer science

### Programming languages

#### Java

##### Working with data

###### IO streams

###### Input streams

        - 通常，每个 program 都会消耗一些 data，作为与外部世界通信的一种方式。它可以是来自 console 的 user input、一个 configuration file，或者别的什么。Java 有一种用于消耗 data 的通用机制，称为 **[input streams](https://hyperskill.org/learn/step/9723)**。我们已经为我们的 programs 提供了一些 text 作为 data，现在是时候更深入地探索整个机制了。

        - Sources

          - Data 可以从许多被视为 providers 的点获得。除了 standard input 或 files，这些点还可以是 network connections、in-memory [buffers](https://hyperskill.org/learn/step/9723)，甚至 objects。它们全都称为 input streams 的 **sources**。事实上，一个 source 就是任何可以被 program 消耗并处理的 data。处理 data 是一件相当具体的事情，每个 source 都需要一个专门的 class。

        - Character streams

          - 有几个用于读取 text 的 classes。 它们称为 character input streams，允许读取 text data：`char` 或 `String`。例如，有 `FileReader`、`CharArrayReader`、`StringReader` 等。

          - class 名称表明它使用什么类型的 source 作为 input，并且通常以 *Reader 结尾，*因为*所有*这样的 classes 都 extend `java.io.Reader` class。

          - 每个 class 都提供一组有用的 methods，同时它们也有用于读取 data 的 common methods：

            - `int read()` reads 单个 character。如果到达 stream 的末尾，该 method returns 值 `-1`。否则，它 returns 该 character 根据当前 encoding 的数值表示；

            - `int read(char[] cbuf)` reads 一串 characters 到传入的 array 中，最多到其容量，并 returns 实际读取的 characters 数量。如果没有读取到任何 data，它也可以 return `-1`；

            - `int read(char[] cbuf, int off, int len)` reads characters 到 array 的一部分中。

          - 这些 methods 还会 block 程序运行，直到有一些 input 可用或到达 stream 的末尾。

          - 另一个重要的 method 是 `void close()`，它应该在 stream 使用后被 invoke。

          - 如果你熟悉 try-with-resources 构造，你就知道它是防止 resource leaks 的更好方式。目前，为了学习目的，我们先跳过它。

        - 一个 character stream 的示例

          - 让我们以 `FileReader` 作为 `Reader` classes 的一个示例。`FileReader` 有一组 constructors。以下是其中一些：

            - `new FileReader(String fileName)`

            - `new FileReader(String fileName, Charset charset)`

            - `new FileReader(File file)`

            - `new FileReader(File file, Charset charset)`

          - 如你所见，它可以从由路径 `String` 或作为 `File` object 指示的 file 中读取 text data。

          - `Charset` 是一个 class，它声明从 byte 序列到 characters 的 encoding。默认情况下，java 使用 UTF-16 encoding，适合大多数任务。然而，有时 file 可能具有另一种 encoding，你将不得不使用不同的 charset 来正确读取 file 的内容。

          - 现在让我们尝试读取一个 file。假设我们有一个 file `file.txt`，其内容如下：`input stream`。

          - 
            ~~~
            Reader reader = new FileReader("file.txt");
            
            char first = (char) reader.read(); // i
            char second = (char) reader.read(); // n
            
            // These two lines are an example of the mentioned "int read(char[] cbuf)" method 
            char[] others = new char[12];
            int number = reader.read(others); // 10
            ~~~
            

          - 运行代码后，`others` 将包含 `['p', 'u', 't', ' ', 's', 't', 'r', 'e', 'a', 'm', '\u0000', '\u0000']`。

          - 让我们解释这个结果。由于我们已经将前两个 letters 读取到其他 variables 中，`others` 的前 10 个 characters 从第三个 letter 开始填充。当 stream 到达 file 的末尾时它停止读取，因此最后两个 characters 没有被更新。

          - 当你创建一个 empty array 时，它实际上被填充了 [default values](https://hyperskill.org/learn/step/9723)，对于 char array 来说它们是 `'\u0000'`。这就是为什么 `others` 的最后 2 个 elements 是 `'\u0000'`。

          - 这里 tricky 的地方在于，`'\u0000'` 被解释为一个 empty symbol 并且完全不显示，尽管从技术上来说它是存在的。当你把 data 读入一个 array 时要记住这一点。

          - 读取 text data stream 的另一种常见方式是逐 char 读取它，直到这个 stream 被 closed：

          - 
            ~~~
            FileReader reader = new FileReader("file.txt");
            
            int charAsNumber = reader.read();
            while(charAsNumber != -1) {
                char character = (char) charAsNumber;
                System.out.print(character);
                charAsNumber = reader.read();
            }
            reader.close();
            ~~~
            

          - 当返回 `-1` 时，意味着到达了 end of stream，也就是说没有剩下任何可读的内容。

        - Byte streams

          - [Byte streams](https://hyperskill.org/learn/step/9723) 可能看起来更复杂，所以让我们从你已经知道的内容开始。要从 standard input 读取一些 text data，我们可以创建一个 `Scanner` instance。你对这个过程很熟悉：

          - 
            ~~~
            Scanner scanner = new Scanner(System.in);
            ~~~
            

          - 这里的 `System.in` 实际上是一个 byte input stream 的例子。还有其他专门的 byte stream classes：`ByteArrayInputStream` 用于从 `byte[]` 读取，`FileInputStream` 专用于 files，`AudioInputStream` 是一种消费 audio input 的方式，还有更多。

          - 一个 byte stream 的 class name 表明它使用什么类型的 source 作为 input，并且通常以 *InputStream,*  结尾，因为所有这样的 classes 都 extend `java.io.InputStream`class。

          - 所有 byte stream classes 都有用于读取的 methods，类似于 character input streams：

            - `abstract int read()` 读取单个 byte；

            - `int read(byte[] b)` 读取若干 bytes 并把它们存储在一个 byte array 中；

            - `byte[] readAllBytes()` 读取所有 bytes。

          - 把 bytes 读入一个 array 的那个 method 返回一个 `int` value。它是实际从 source 读取的 bytes 数量。如果返回 `-1` value，则表明没有读取任何 bytes。

          - 每个 input stream class 还有一个 `void close()` method 用来释放 system resources。

        - 一个 byte stream 的例子

          - 假设我们有一个文件 `file.txt`，它包含以下文本：`input stream`。让我们使用 `FileInputStream` class 来读取它。它可以通过使用若干 constructors 来创建，例如：

            - `new FileInputStream(String pathToFile)`

            - `new FileInputStream(File file)`

          - 这里我们通过指定文件的名称来创建一个 file input stream：

          - 
            ~~~
            FileInputStream inputStream = new FileInputStream("file.txt");
            ~~~
            

          - 我们将读取前五个 bytes：

          - 
            ~~~
            byte[] bytes = new byte[5];
            int numberOfBytes = inputStream.read(bytes);
            System.out.println(numberOfBytes); // 5
            inputStream.close();
            ~~~
            

          - 现在 `bytes` 包含 `['i', 'n', 'p', 'u', 't']`。

          - 逐 byte 的方法在这里也适用，类似于 [character streams](https://hyperskill.org/learn/step/9723) 的例子。

        - Testing input streams

          - 在之前的例子中，我们考虑的是从 files 中读取 data，以向你展示它是如何完成的。你可以随时自己尝试。然而，在接下来的 coding problems 中，我们会要求你通过其他 input streams classes 从 standard input 读取 data。

          - 并且有一些事情需要记住。

          - 在 IDE 中 testing 你的 programs 时，你输入文本，然后按 **Enter** 将输入的文本 push 到 input stream 中，就像你对 `Scanner` 所做的那样。在这种情况下，*end-of-line* 符号也会作为所输入字符序列的最后一个符号被追加，并且如果你读取到 array 中，它也会被 read 进去。 

          - 按 Enter 并不会 close 这个 input stream*。*它仍然处于 opened 状态并等待 input。要真正 close 这个 input stream，你需要产生一个 *end-of-file* 事件。在 IDEA 中，你应该按 **Ctrl+D**（Windows 和 Linux）或 **\<command\>+D**（MacOS）。

        - 我应该使用哪种类型的 stream？

          - byte 和 character streams 之间的主要区别在于，byte ones 以 bytes 的形式 read input data *as bytes*，而 character ones 则处理 characters。

          - 计算机只理解 bytes 的序列。从这个角度来看，任何 data 都是一个 bytes 的集合，而 byte input streams 是读取任何类型 data 的一种常见方式。对计算机而言，characters 仍然是由 charset specification 定义的 bytes 的组合。

          - 相反，作为人类，我们习惯于处理 characters 的序列。Character input streams 旨在 read 由 characters 组成的 data。在底层，它们仍然 read bytes，但它们会立即将 bytes encode 为 characters。

          - 如果你需要 read 一段文本，就使用 character input streams。否则，例如在读取 audio、video、zip 等时，就使用 byte input streams。

        - 结论

          - Input streams 提供了一种从 source 读取 data 的方式。这个 source 是一个 data provider，比如 console、standard input、file、string，甚至 network connection。source 有两种类型：byte 和 character。Character input streams 仅用于 read 文本。Byte input streams 允许 read raw bytes 的序列。Character input stream classes 通常以 *Reader* 结尾。同样，byte input streams 以 *InputStream* 结尾。
