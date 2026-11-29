# Files

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Operating systems

###### Files and file systems

###### Files

        - Data 存储在 disks 上，位于某些 addresses 之下。对于 computer 来说，这样的 addresses 是 numbers。它用它们来找到对应的 information。然而，humans 并不那么擅长 memorizing 数字的集合。对我们来说，给 data 命名要容易得多，例如，*family photo*、*November report* 等等。因此，file 的概念被发明了出来：在一个 file 中，人们可以在一个 user-friendly name 下存储一些 information。让我们更仔细地看看 files 是什么。

        - 什么是 file

          - ![](../../media/0661ce7a693ad2d472fbf7f59093eb2c847c6f1c3f4546e84a456d8e9c089707.jpg)

          - 一个 file 与一份 data 相关联。然而，对 file 的命名有一些 restrictions。例如，filenames 必须只包含某个特定 file system 所支持的那些 characters。files 的 contents 有不同类型：text、photo、music、video 等。存储在 file 中的 information 的 type 定义了 **file format**。为了让 computer 能够区分某个 file 具有什么 format，**file extensions** 被发明了出来。

        - File extensions

          - ![](../../media/a0e013cb6fcd6f90072974ac0f350717a82101c48e5e9962d2fd94153a5cb071.webp)

          - 立刻找出一个 file 的 format 相当有用。一种做法涉及 **filename extensions**。filename 的末尾告知 users 或 programs 该 file format。file format 的 designation 通常位于一个 period 之后，所以你得到一个以 "*.\<extension\>*" 结尾的 name。至于更具体的例子，以下是一些最常见的 extensions：text files 会有 *.txt* extension，例如 `november_report.txt`；带有 photos 的 files 可能有 *.jpg* extension，比如 `my_photo.jpg`；对于 videos，最常见的是 *.mp4* extension，而对于 music files，则是 *.mp3*。Operating systems 使用 filename extensions 来记住用哪个 program 来打开具有某个 extension 的 files。不过，filename extensions 并非严格必需：它们只是消除了猜测一个 file 的 format 的需要。

          - 现在你知道 file extension 是 computer 所使用的 service information。让我们找出一个 file 还有哪些其他 information 能帮助 computers 理解它具有什么 properties。这种 information 被称为 **file metadata**。

        - File metadata

          - ![](../../media/52e7f38952e2d6e3ba64372e12e3c7ab23e8029d4ce4c036667138cc47740abd.png)

          - Metadata 代表 "*data about data*"*。*这类 data 中最常见的一项就是我们上面讨论过的 filename*。*其他例子有 file size、creation time、last access time 等。

          - 此外，metadata 由 **file attributes** 组成。每个 attribute 有两种可能的状态：**set**（toggled on）或 **cleared**（toggled off）。File attributes 告知 file system 或 operating system 一个 file 是否应得到某种特殊处理。例如，如果一个 file 有一个 read-only attribute set，它的 contents 可以被 read，但所有修改它们的 attempts 都会被 file system 阻止，直到这个 attribute gets cleared。如果一个 file 有一个 **hidden** attribute set，它不会出现在 graphical user interface 中，除非 user 明确告诉 operating system 显示所有 hidden files。Attributes 也可以用来把 file access 限制到特定的 user groups。

        - Absolute 和 relative paths

          - 为了找到一个 file，我们需要知道指向它的 **path**。path 是一个 character set，指示一个 file 在系统中的 location。file path 可以在 file manager（Windows 中的 Explorer）中看到。paths 有两种类型：**absolute** 或 **relative** path。

          - 一个以 root directory 开头的、指向 file 的 path 被称为 **absolute path**，并充当该 file 的 unique identifier。如果你尝试在同一个 subdirectory 中创建另一个名为 "*my\_file*" 的 file，file system 不会允许你这样做。如果两个 files 具有相同的 identifier，系统将如何区分它们？然而，在 root directory 中创建一个名为 "*my\_file"* 的 file 是可以的：*"root\_directory/sub\_directory/my\_file*" 和 *"root\_directory/my\_file"* 是不同的 identifiers。

          - 不过，absolute paths 有一个 catch。当你编写一个将安装在不同 computers 上的 program 时，你知道你自己 program 的 directory，但你不知道这个 program 的其他 users 会把它安装在哪里。你 program 的 directory 可能最终位于 user 的 computer 上的任何 parent directory 中，所以你不能在 program 中使用 absolute path 来指向它的 directory。

          - 这正是 **relative paths** 发挥作用的地方。在 computer 上运行的每个 process 都与该 computer 上的一个 **working directory** 相关联；它由 operating system 跟踪和管理。这基本上意味着，其他 users 的 operating systems 在运行你的 program 时会聚焦于你 program 的 directory。你 program 可以通过使用一个特殊字符 `.` 而不是 directory 的实际 name 来 address working directory，所以你可以使用像 "*./my\_file*" 这样的 path，而无需指定从 root 开始的完整 path。你只需让 user 的 operating system 自己弄明白！你也可以使用 `..` 来 address working directory 的 parent directory。

        - Summary

          - 总而言之，在本主题中你学到了

            - computers 上的 information 存储在 files 中

            - files 按照 system 的 instructions 来命名

            - 取决于 file 中 data 的 type，file 会有一个特定的 extension，以便 computer 能区分一种 format 与另一种

            - 关于一个 file 的 detailed information 被称为 file metadata

            - 要找到这个 file，你需要查看它在 file explorer 中的 path

            - 一个 path 可以是 absolute 或 relative
