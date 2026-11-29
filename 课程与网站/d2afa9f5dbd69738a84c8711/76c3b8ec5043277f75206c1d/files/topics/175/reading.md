# File hierarchies

## Computer science

### Programming languages

#### Java

##### Working with data

###### File processing

###### File hierarchies

        - 如你所知，一个 application 可以将数据存储在磁盘上的 files 中。为了组织这些数据，files 可以被组织到 [directories](https://hyperskill.org/learn/step/3638) 中。一个 directory，即 *a parent*，可以包含其他 directories，即 *subdirectories*。这就是一个 files 的 hierarchy 被创建的方式。例如，考虑 Linux 中的 filesystem hierarchy：它有一个 root directory `/`，其中包含所有其他 files 和 directories，即使它们存储在不同的物理设备上。

        - 用于遍历 file hierarchies 的 methods

          - 在 Java 程序中，通过使用 `java.io.File` class，可以 iterate through 一个 [file hierarchy](https://hyperskill.org/learn/step/3638)。让我们考虑用于实现它的四个 methods：

            - `File getParentFile()` 返回一个 `java.io.File` 的 instance，它表示这个 file 的 parent directory，或者如果这个 file 没有 parent（这意味着它是 root），则返回 `null`；

            - `String getParent()` 返回这个 file 的 parent directory 的 string representation，或者如果这个 file 没有 parent，则返回 `null`；

            - `File[] listFiles()` 返回一个 files 的 array，这些 files 位于这个 directory 中，或者如果这个 instance 不是 directory，则返回 `null`；

            - `String[] list()` 返回一个 strings 的 array，其中命名了由这个 abstract pathname 表示的 directory 中的 files 和 directories。

          - `java.io.File` 的任何 instance 都具有所有这些 methods。

          - 在下一节中，我们将了解在处理一个简单的 hierarchy 时如何应用这些 methods。

        - 一个 hierarchy 示例

          - 让我们考虑一个 file hierarchy，其 root directory 名为 `Files`。它包含两个 subdirectories：`CompletedProjects` 和 `Music`。它们也有 subdirectories。`HelloWorld` directory 包含两个与项目相关的 files，`JCalculator` directory 只包含一个 file，而`Soundtracks` directory 是空的。

          - 看看下面这个 hierarchy 的图示。

          - ![](../../media/a786a51d7847f7cb71c322c72f3026389667a22f0b03187a7782281ff15105ba.png)

          - **一个 file hierarchy 的示例**

          - 你可以在你的 file system 中重现这个 hierarchy，以尝试并执行以下示例。

          - 让我们假设我们有一个名为 `completedProjsDirectory` 的 `java.io.File` 的 instance。它对应于 `CompletedProjects` directory。现在让我们获取它的两个 subdirectories，其中包含关于项目的数据。

          - 
            ~~~
            File[] projects = completedProjsDirectory.listFiles(); // HelloWorld and JCalculator
            ~~~
            

          - array 中 files 的特定顺序是不保证的。为了找到 `HelloWorld` project，我们将使用一个名为 `findFileByName` 的特殊 custom method，它返回找到的 file 或 `null`。

          - 
            ~~~
            File helloWorldProject = findFileByName(projects, "HelloWorld"); // just find a file
            ~~~
            

          - 我们假设它不是 `null`，只是为了教学目的简化代码。不过，最好还是检查一下，因为实际的 hierarchy 可能会被更改。
            现在让我们使用相同的方法获取 `Reviews.txt` file。

          - 
            ~~~
            File reviews = findFileByName(helloWorldProject.listFiles(), "Reviews.txt");
            
            ~~~
            

          - 我们在这里假设它被找到了（但在你未来的工作中要记住 NPE）。现在让我们尝试从我们当前的 File instance 获取一个 files 的 list。

          - 
            ~~~
            File[] files = reviews.listFiles(); // null
            ~~~
            

          - 这个 array list 是 `null`，因为 `reviews` 根本不是 directory，不能包含其他 files 或 subdirectories。

          - 现在让我们回到 `CompletedProjects` directory，尝试获取其名为 `Files` 的 parent。

          - 
            ~~~
            File filesDirectory = completedProjsDirectory.getParentFile();
            
            ~~~
            

          - 在下面的 code 中，我们 get 这个 directory `Soundtracks`（再次 skipping 所有 null checking）。

          - 
            ~~~
            File music = findFileByName(filesDirectory.listFiles(), "Music");
            File soundtracks = findFileByName(music.listFiles(), "Soundtracks");
            ~~~
            

          - 这个 directory 不 include 其他 files，所以 method `listFiles()` returns 这个 empty array。

          - 
            ~~~
            int length = soundtracks.listFiles().length; // 0, but not null
            
            ~~~
            

          - 如你所见，它 returns 0 而不是 `null`，就像 instance 不是 directory 时的情况那样。

        - Conclusion

          - 我们已经了解 directories 如何能 included 在彼此之中，forming 一个 files 的 hierarchy。我们考虑了几种 file hierarchies traversal 的 methods，它们在一个 example hierarchy 上工作。然而，这些 methods 允许开发 general algorithms 来 traverse 任何 file hierarchy。为了简化这个 example，我们 skipped 了 `null` checking，但不要忘记它，以避免你的 programs 中出现 **NPE**。
