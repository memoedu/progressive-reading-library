# File class

## Computer science

### Programming languages

#### Java

##### Working with data

###### File processing

###### File class

        - 经常出现的情况是，一个 program 需要 process 和 store 位于 codebase 之外的数据：configuration settings、一些用于 processing 的 datasets、execution 的 logs 等等。store 数据最简单的方式是使用 files，所有现代 operating systems 都支持它们。你可以把一个 file 看作存储在 disk 或另一个 device 上的 data 的 collection，并且当通过它的 name 被 addressed 时，它可以作为一个 single unit 被 manipulated。Files 可以被 organized 到 directories 中，这些 directories 充当其他 files 和 directories 的 folders。

        - 在本主题中，我们将学习如何直接从 Java program 中 work with files。

        - File class

          - 在 `java.io` package 中有一个叫做 `File` 的 class。这个 class 的一个 object 表示一个 existing 或 non-existing 的 file 或一个 directory。这个 class 可以用来 manipulate files 和 directories：creating、removing、accessing properties 等等。

          - create 一个 file object 最简单的方式是向它的 constructor 传入一个 string path。这个 string 的 valid format 取决于 operating system：

            - Windows 对 paths 使用 backslashes（`'\'`），

            - Linux、OS X、Android 以及其他 UNIX-like systems 使用 forward slash（`'/'`）。

          - 在 work with files 时，你应该记住这个 difference。

          - 如果你的 operating system 是 Windows，不要忘记使用 escape character `'\'`。

          - 让我们为不同的 platforms create 两个 `File` class 的 objects。

          - 
            ~~~
            File fileOnUnix = new File("/home/username/Documents");    // a directory on a UNIX-like system
            File fileOnWin = new File("D:\\Materials\\java-materials.pdf"); // a file on Windows
            ~~~
            

          - 即使一个 file 或一个 directory 在你的 file system 中实际上并不 exist，这段 code 也会 work。它不会 create 一个新的 file 或 directory。它只是表示一个已经 exists 或将来可能被 created 的 "a virtual" file 或 directory。

          - 要 display 在你这里用于 separating 指向一个 file 的 path 的 character，你可以 print 以下内容：

          - 
            ~~~
            System.out.println(File.separator); // '/' - for Linux
            ~~~
            

          - `File` class 的 objects 是 immutable 的；也就是说，一旦被 created，一个 object 所表示的 abstract pathname 将永远不会 change。

        - Absolute 和 relative path

          - 你已经见过由 **[absolute path](https://hyperskill.org/learn/step/3635)** 描述的 files 的例子。简单地说，如果一个 path 以 file system 的 root element 开头，那么它就是 **absolute** 的。它拥有关于 file location 的完整信息，包括 operating system 的类型。

          - 在你的 programs 内部使用一个 file 的 absolute path 来 locate 它被认为是 bad practice，因为你会失去在不同 platforms 上 reuse 你的 program 的能力。另一个问题是，你无法将 file 连同指定的 directory 一起 transfer，你将不得不 change 访问它的 code。

          - 一个 **[relative path](https://hyperskill.org/learn/step/3635)** 是一个不包含 file system 的 root element 的 path。它总是从你的 **[working directory](https://hyperskill.org/learn/step/3635)** 开始。这个 directory 由一个 `.`（dot）表示。一个 relative path 不是完整的，需要与 current directory path 相结合才能 reach 所请求的 file。

          - 这里有一个例子，其中的 file 位于 images directory 内，而该 directory 在你的 working directory 中：

          - 
            ~~~
            File fileOnUnix = new File("./images/picture.jpg");
            File fileOnWin = new File(".\\images\\picture.jpg");
            ~~~
            

          - 如你所见，两个 paths 看起来完全相同，这提供了 platform independence。有趣的是，dot character 可以被 skipped，所以 path `images/picture.jpg` 也是正确的。

          - 为了 construct platform-independent programs，一个常见的 convention 是尽可能使用 relative paths。你也可以在没有任何 code modifications 的情况下 transfer 包含 `images/picture.jpg` 的 working directory。

          - 要访问 parent directory，只需写 `..`（double dot）。所以，`../picture.jpg` 是放在 working directory 的 parent directory 中的一个 file。relative path `images/../images/picture.jpg` 表示 `images` 的 parent directory，然后再是 `images` folder。而 `picture.jpg` 是 `images` folder 内的 file。一般来说 `images/../images/picture.jpg` 和 `images/picture.jpg` 是相同的 paths。 

        - Basic methods

          - 一个 `File` 的 instance 有一个 methods 列表。看看其中一些：

            - `String getPath()` 返回指向这个 file 或 directory 的 string path；

            - `String getName()` 返回这个 file 或 directory 的 name（只是 path 的 last name）

            - 如果它是 directory 且存在，`boolean isDirectory()` 返回 `true`，否则返回 `false`；

            - 如果它是存在的 file（不是 directory），`boolean isFile()` 返回 `true`，否则返回 `false`；

            - 如果这个 file 或 directory 确实存在于你的 file system 中，`boolean exists()` 返回 `true`，否则返回 `false`；

            - `String getParent()` 返回指向包含这个 file 或 directory 的 parent directory 的 string path。

          - 这个列表并不完整，但目前我们将专注于这些。对于其他 methods，[see here](https://docs.oracle.com/javase/7/docs/api/java/io/File.html)。

          - 让我们创建一个现有 file 的 instance，并打印出关于它的一些 info。

          - 
            ~~~
            File file = new File("/home/username/Documents/javamaterials.pdf");
            
            System.out.println("File name: " + file.getName());
            System.out.println("File path: " + file.getPath());
            System.out.println("Is file: " + file.isFile());
            System.out.println("Is directory: " + file.isDirectory());
            System.out.println("Exists: " + file.exists());
            System.out.println("Parent path: " + file.getParent());
            ~~~
            

          - 正如我们所料，code 打印出以下内容：

          - 
            ~~~
            File name: javamaterials.pdf
            File path: /home/username/Documents/javamaterials.pdf
            Is file: true
            Is directory: false
            Exists: true
            Parent path: /home/username/Documents
            ~~~
            

          - 现在假设我们有一个表示不存在的 file 的 instance，并打印关于它的 details：

          - 
            ~~~
            File name: javamaterials1.pdf
            File path: /home/art/Documents/javamaterials1.pdf
            Is file: false
            Is directory: false
            Exists: false
            Parent path: /home/art/Documents
            ~~~
            

          - 这个 file 不存在，所以 application 不知道它的 type。

          - 还有一组 methods `canRead()`、`canWrite()`、`canExecute()`，用于测试 application 能否 **read/modify/execute** 由 path 表示的 file。建议使用这些 methods，否则，当你的 user 没有足够的 permissions 对 file 执行 operation 时，你可能会遇到 file access errors。

          - 我们相信 `File` class 提供了一个非常清晰的 API 来处理不同平台上的 files 和 directories。
