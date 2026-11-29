# Writing files

## Computer science

### Programming languages

#### Java

##### Working with data

###### File processing

###### Writing files

        - 既然我们已经学习了如何 create 和 manage files，接下来我们讨论如何 write text 到一个 file。Java 提供了不同的方式来实现，在本课中，我们将考虑两种最简单的方式：使用 `java.io.FileWriter` 和 `java.io.PrintWriter` 类。

        - FileWriter 类

          - 类 `FileWriter` 有一组 constructors，用于将 characters 和 strings write 到指定的 file：

            - `FileWriter(String fileName)`;

            - `FileWriter(String fileName, boolean append)`;

            - `FileWriter(File file)`;

            - `FileWriter(File file, boolean append)`;

          - 两个 constructors 接受一个额外的参数 `append`，它指示是 append（`true`）还是 overwrite（`false`）一个已存在的 file。

          - 所有这些 constructors 都可能因若干原因 throw 一个 `IOException`：

            - 如果指定的 file 存在但它是一个 directory；

            - 如果一个 file 不存在且无法被 created；

            - 如果一个 file 存在但无法被 opened。

          - 在本课中，有时我们会跳过 [exception handling](https://hyperskill.org/learn/step/3652) 机制来简化我们的示例。

          - 让我们考虑以下代码：

          - 
            ~~~
            File file = new File("/home/username/path/to/your/file.txt");
            FileWriter writer = new FileWriter(file); // overwrites the file
            
            writer.write("Hello");
            writer.write("Java");
            
            writer.close();
            ~~~
            

          - 如果指定的 file 不存在，它将在执行这段代码后被 created。如果该 file 已经存在，这段代码会 overwrites 其中的数据。

          - 该 file 将包含文本 **HelloJava**。

          - 如果你想 append 一些新数据，你应该将第二个参数指定为 true。

          - 
            ~~~
            File file = new File("/home/username/path/to/your/file.txt");
            FileWriter writer = new FileWriter(file, true); // appends text to the file
            
            writer.write("Hello, World\n");
            writer.close();
            ~~~
            

          - 这段代码向该 file append 一个新行。多次运行它看看会发生什么。注意，这里我们使用的是 Unix-like OS 的 line breaks。不同平台上的 line break characters 之间存在差异：

            - `\n` Unix-like OS

            - `\r\n` Windows OS

        - Closing 一个 FileWriter

          - 在使用完一个 `FileWriter` 之后 close 它是很重要的，以避免 resource leak。这是通过调用 close 方法完成的：

          - 
            ~~~
            writer.close();
            ~~~
            

          - 自 Java 7 起，close 一个 `FileWriter` 对象的便捷方式是使用 **try-with-resources** 语句。

          - 
            ~~~
            File file = new File("/home/username/path/to/your/file.txt");
            
            try (FileWriter writer = new FileWriter(file)) {
                writer.write("Hello, World");
            } catch (IOException e) {
                System.out.printf("An exception occurred %s", e.getMessage());
            }
            ~~~
            

          - 它会自动 close 这个 writer。

        - 这个 PrintWriter class

          - 这个 `PrintWriter` class 允许你将 formatted data 写入一个文件。它可以输出 strings、primitive types，甚至一个 array of characters。这个 class 提供了几个 overloaded methods：`print`、`println` 和 `printf`。

          - 
            ~~~
            File file = new File("/home/art/Documents/file.txt");
            try (PrintWriter printWriter = new PrintWriter(file)) {
                printWriter.print("Hello"); // prints a string
                printWriter.println("Java"); // prints a string and then terminates the line
                printWriter.println(123); // prints a number
                printWriter.printf("You have %d %s", 400, "gold coins"); // prints a formatted string
            } catch (IOException e) {
                System.out.printf("An exception occurred %s", e.getMessage());
            }
            ~~~
            

          - 这个例子首先创建一个 `File` 的 instance，其次在 **try-with-resources** statement 中创建一个 `PrintWriter` 以便正确地 close 它。它在同一行上 writes `"Hello"`和 `"Java"`，然后在新的一行上 writes `123`。这个例子还调用了高级的 `printf` method，它可以 format 一个 text 使用 `%d`、`%s` 等等。最后，`PrintWriter` 被 closed。

          - 这个 result 包含：

          - 
            ~~~
            HelloJava
            123
            You have 400 gold coins
            ~~~
            

          - 这个 class 有几个 constructors。其中一些类似于 FileWriter 的 constructors：

            - `PrintWriter(String fileName)`;

            - `PrintWriter(File file)`.

          - 其他的允许传入 `FileWriter` 作为一个 class，它 extends 这个 `Writer` [abstract class](https://hyperskill.org/learn/step/3652)：

            - `PrintWriter(Writer writer)`.

        - Conclusion

          - `FileWriter` 和 `PrintWriter` 都 extends 这个 `Writer` abstract class，并且有许多相似之处。然而，`PrintWriter` 更是一个 high-level 的，并提供了几个有用的 methods。其中有 formatting methods 和 overloaded print methods，用于写入 [primitive types](https://hyperskill.org/learn/step/3652)。
