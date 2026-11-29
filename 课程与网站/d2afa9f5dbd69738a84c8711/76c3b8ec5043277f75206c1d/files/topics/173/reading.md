# Reading files

## Computer science

### Programming languages

#### Java

##### Working with data

###### File processing

###### Reading files

        - 标准的 Java class library 提供了几种从 files 中 read data 的方式。其中一些相当旧，另一些是最近才出现的。在本主题中，我们只考虑两种基本方法，目前这已经足够了。你可以选择最适合你的那一种。

        - 使用 Scanner 读取数据

          - 可以使用 `java.util.Scanner` 从 files 中 read data。这个 class 是一种读取 input data 的 high-level approach。它允许通过使用 [regular expressions](https://hyperskill.org/learn/step/3636) 来 read primitive types 或 strings。

          - 首先，我们需要创建一个 `java.io.File` 的 instance，然后创建一个 `Scanner` 的 instance 并传入 file object。之后，我们可以通过以与从 standard input 读取相同的方式使用 scanner 来从 file 中 get data。

          - 假设你有一个名为 `pathToFile` 的 string。它保存着指向一个 file 的 path，该 file 包含由 spaces 分隔的 numbers 序列。

          - 让我们创建一个 file object，然后创建一个 scanner 来从 file 中 read data。

          - 
            ~~~
            File file = new File(pathToFile);
            Scanner scanner = new Scanner(file); // it throws FileNotFoundException (checked)
            ~~~
            

          - 当你创建一个 `Scanner` 的 instance 并传入一个 file 时，你必须处理 [checked exception](https://hyperskill.org/learn/step/3636) `FileNotFoundException`。你也可以将该 method 声明为抛出这个 exception。

          - 现在，我们可以使用 `Scanner` 的 methods 来将 data 读取为 strings、integers 等。

          - 让我们从 file 中读取一行

          - 
            ~~~
            while (scanner.hasNext()) {
                System.out.print(scanner.nextLine());
            }
            ~~~
            

          - 这段代码从 file 中读取每一行，并将其输出到 standard output。

          - 使用 scanner 之后，我们应该 close 这个 object 以避免 [leaks](https://en.wikipedia.org/wiki/Resource_leak)。close scanners 并 handle exceptions 的一种便捷方式是使用如下的 **try-with-resources** statement。

          - `Scanner` 用法的完整示例展示如下：

          - 
            ~~~
            File file = new File(pathToFile);
             
            try (Scanner scanner = new Scanner(file)) {
                while (scanner.hasNext()) {
                    System.out.print(scanner.nextLine() + " ");
                }
            } catch (FileNotFoundException e) {
                System.out.println("No file found: " + pathToFile);
            }
            ~~~
            

          - 然后，对于一个包含以下内容的 file：

          - 
            ~~~
            first line
            second line
            third line
            ~~~
            

          - 该 program 向 console 输出以下结果：

          - 
            ~~~
            first line second line third line
            ~~~
            

          - scanner 还允许你 read integers、boolean、doubles 以及其他 types。相应的方法具有类似 `nextInt`、`nextBoolean` 等名称。如果没有新的 data 可用，`next` methods 会 throw `java.util.NoSuchElementException`。

          - 与其将读取的 data 显示在 standard output 中，你可以将其存储在一个 array 或一个 string 中。

        - 将 file 中的所有 text 作为单个 string 读取

          - 在本主题中，我们将仅限于学习如何读取整个 text file。注意，这个方法只应用于*小的 text files*。所谓小，我们是指它们的大小小于 JVM 可用的 RAM。这对于学习和执行小任务来说已经绰绰有余。

          - 首先，进行以下 imports：

          - 
            ~~~
            import java.nio.file.Files;
            import java.nio.file.Paths;
            ~~~
            

          - `Files` class 由对 files 进行操作的 methods 组成，`Paths` class 包含一组 methods，这些 methods 返回一个特殊 object 来表示指向 file 的 path。

          - 以下 method 返回来自指定 file 的所有 text：

          - 
            ~~~
            public static String readFileAsString(String fileName) throws IOException {
                return new String(Files.readAllBytes(Paths.get(fileName)));
            }
            ~~~
            

          - 让我们尝试使用 method `readFileAsString` 从 file `HelloWorld.java` 中 read [source code](https://hyperskill.org/learn/step/3636)，并将其 print 到 [standard output](https://hyperskill.org/learn/step/3636)。`HelloWorld.java` 包含一个在最早的主题之一“The first program”中提到的 traditional basic program。

          - 
            ~~~
            import java.io.IOException;
            import java.nio.file.Files;
            import java.nio.file.Paths;
            
            public class ReadingFileDemo {
                public static String readFileAsString(String fileName) throws IOException {
                    return new String(Files.readAllBytes(Paths.get(fileName)));
                }
            
                public static void main(String[] args) {
                    String pathToHelloWorldJava = "/home/username/Projects/hello-world/HelloWorld.java";
                    try {
                        System.out.println(readFileAsString(pathToHelloWorldJava));
                    } catch (IOException e) {
                        System.out.println("Cannot read file: " + e.getMessage());
                    }
                }
            }
            ~~~
            

          - 它 print 这个 source code：

          - 
            ~~~
            package org.hyperskill;
            
            public class HelloWorld {
                public static void main(String[] args) {
                    System.out.println("Hello, world!");
                }
            }
            ~~~
            

          - **Note** ，修改上面的 code 使其从 standard input 而不是 hardcoding 来 read 目标 file 的 path 并不困难。

        - Conclusion

          - 使用 `java.util.Scanner` 的 method 便于从 file 中 read 各种 data types。当使用 `Scanner` 进行 read 时，你需要处理 `FileNotFoundException` exception 或声明它。建议在使用后通过 **try-with-resources** 关闭 Scanner。使用 `Files ` 和 `Paths ` classes 的 method 提供了将整个 text 从 file 中作为单个 string read 的能力。将整个 text 从 file 中作为单个 string read 适用于 small files。这些 methods 为在 Java 中处理 files 提供了便捷的工具。
