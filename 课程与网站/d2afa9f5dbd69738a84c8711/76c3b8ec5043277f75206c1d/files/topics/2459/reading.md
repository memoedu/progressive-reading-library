# Introduction to NIO

## Computer science

### Programming languages

#### Java

##### Working with data

###### Introduction to NIO

      - 这个 topic 是你进入 **NIO (New I/O)** 之旅的开端，它是一个在 Java 4 version 中引入的 API，位于 `java.nio` package 中。你将了解这里 data writing 和 reading 是如何组织的，其中涉及哪些 classes，以及它们之间如何相互关联。最后，你将看到一个使用这些 classes 处理 file 的示例。

      - 基本概念

        - 在标准 I/O 中你处理的是 **byte** 和 **char** streams，而这个 API 则操作 channels 和一个 [buffer](https://hyperskill.org/learn/step/23429)。它提供的功能不仅能操作 files，还能操作 network sockets。在本 topic 中，你将了解 NIO 的三个基本组件。它们是：

          - **Buffer**

          - **Channel**

          - **Selector**

        - 这个新 API 的核心思想是 non-blocking operations 的可能性，以及为处理多个 data sources 而 reuse threads。让我们逐一探索它的组件，以理解它们各自的作用。

      - Buffer

        - 在这个 API 中，程序并不直接与 data source 接触。它通过 buffers 来读取和写入 data，而 buffers 则与 data source 通信。它们是程序与 data source 之间的中间容器，充当 data holder。
           一个 buffer 本身是一块存储在特定 primitive type 的 buffer object 中的 memory。在 Java 19 中表示 buffer types 的 classes 有：

          - `ByteBuffer`/`MappedByteBuffer`

          - `CharBuffer`

          - `DoubleBuffer`

          - `FloatBuffer`

          - `IntBuffer`

          - `LongBuffer`

          - `ShortBuffer`

        - 所有这些 classes 都位于 `java.nio` package 中，并 extend `Buffer` class，除了 `MappedByteBuffer`，它 extend `ByteBuffer` class。

        - ![](../../media/09d4517fb164fe273309db22a94a5cb5eddbac7ee65aa4229fa6533a8e84e178.png)

        - Note that, besides extending the `Buffer` class, these classes also implement several interfaces.

      - Channel

        - Channels 负责为 buffers 提供与 data source 的连接。常规 API 有单独的 `InputStream` 和 `OutputStream` 来从 data source 读取或写入 data，而 channels 可以双向操作。

        - ![](../../media/29cb956db07db8795b97a79ac08a44da6ab8d28f609c0904f4ff571b717b952b.png)

        - 上图展示了 channel 在与 data source 通信时所扮演的角色。如果程序想要将 data 写入 data source，它先将 data 写入 buffer，然后 channel 从 buffer 中读取 data，再将其写入 source。当你需要从 data source 读取时，channel 连接到它，读取所需信息，将其写入 buffer，然后程序读取该 data。
           Channel 的实现有：

          - `FileChannel` 用于连接 files。

          - `DatagramChannel` 用于使用 **UDP** protocol 通过网络操作 data。

          - `SocketChannel` 提供使用 **TCP** protocol 通过网络操作 data 的功能。它实现一个 client socket。

          - `ServerSocketChannel `提供使用 **TCP** protocol 通过网络操作 data 的功能。它实现一个 server socket。

        - 所有参与 channel 操作的 classes 和 interfaces 都位于 `java.nio.channels` package 中。

        - ![](../../media/cf1751fe3d7f12d40d3c1aa3ee7a3fc2be5fbca31aa168635aa4a555421ad4cc.png)

        - 它们的 hierarchy 比 buffers 的更复杂：核心 hierarchy 如上图所示。当然，这些 classes 也实现 interfaces。

      - Selector

        - 在主题的开头，我们提到这个 API 可以执行 non-blocking I/O operations。这个 feature 是使用 selectors 和 selection keys 实现的。它们让你使用单个 thread 通过多个 channels 执行 input 和 output operations。它是通过 monitoring channel states 并通知 thread 任何 changes 来实现的。

        - ![](../../media/57ab5f8705bb9536e35fcb6cc64d4af9132794aa04fe41bf40d41aadb6ba74a0.png)

        - 实现 selector behavior 的 classes 位于同一个 `java.nio.channels` package 中，就像 channels 一样。

        - 在 traditional I/O 中，我们需要为每个 data source 分配一个 thread。考虑到大多数时候这些 threads 都在等待 input，如果有许多 data sources，reusing 单个 thread 的想法是合理的。

      - NIO usage example

        - 现在我们来看一个关于 files 的小型基础示例。我们不会深入细节，目标只是向你展示在连接 file 时 regular I/O 和 NIO 之间的区别。

        - 
          ~~~
          public static void main(String[] args) throws IOException {
              try (RandomAccessFile file = new RandomAccessFile("file.txt", "r")) {
                  FileChannel channel = file.getChannel();
          
                  ByteBuffer buffer = ByteBuffer.allocate(20);
                  int bytes;
                  while ((bytes = channel.read(buffer)) > 0) {
                      System.out.printf("%2d bytes read: ", bytes);
                      buffer.flip();
          
                      while (buffer.hasRemaining()) {
                          System.out.print((char) buffer.get());
                      }
                      System.out.println();
          
                      buffer.clear();
                  }
              }
          }
          ~~~
          

        - 如你所见，这里的代码比使用旧 I/O API 时可能的情况更复杂。将来，你会更好地理解这段代码是如何工作的。

      - Conclusion

        - 在本主题中，你了解了 NIO API 的基本 operation structure。你对其关键 components 以及每个 component 所扮演的角色有了概念。这只是掌握 I/O approach 的第一步。要完全理解这个主题还有很多内容——敬请期待！
