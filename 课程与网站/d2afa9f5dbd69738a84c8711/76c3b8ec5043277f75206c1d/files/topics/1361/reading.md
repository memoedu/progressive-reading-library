# File types

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Operating systems

###### Files and file systems

###### File types

        - 正如你可能已经知道的，把 data 存储在 files 中是很方便的。在本主题中，我们将弄清楚还能对 files 做些什么、如何区分它们，以及它们的主要 types 是什么。

        - 下面我们提供 Unix 系统中 file types 的列表。在其他 operating systems 中，types 可能略有不同，但基本的那些——我们将在后面更详细地讨论——几乎随处可见。

        - Unix file types

          - 一般来说，file 是某种 information 的 container。我们可以把几乎任何东西放进这个 container：一张 photo、一段 text、指向另一个 file 的 link，或者只是另一个包含其他 nested files 的 container，等等。所有这些 data 都不同，因此存储它们的 files 属于各种 types。

          - Unix filesystem 的 components 是：

            - **Regular files**，你通常在其中保存个人 data，例如 texts、pictures 等。

            - **Directories***,* 或 folders，它们使组织系统中的其他 files 更容易。

            - **Named pipes***,* 它们把一个 process 的 output 作为 input 传递给另一个 process，并且有一个 name。

            - **Symbolic links***,* 它们包含指向其他 files 的 links。

            - **Device files***,* 它们包含 operating system 与 physical devices 交互所需的 data。

            - **Sockets***,* 它们允许在 processes 之间双向 exchange data。

          - 我们将更详细地研究最常用的 file types。这些是每个 operating system 中都能找到的：regular files、directories 和 symbolic links。

        - Regular Files

          - ![](../../media/f75c14d0534addb92cc3b85b9c3a92992e1a5dab2d2e074fa65cb966bde0a5d2.jpg)

          - Regular files 很常见，因为用户通常把他们的 data 存储在其中：documents、videos、photos、music 等。一般来说，这类 files 中的任何 data 都可以以两种形式呈现：

            - 带有某种 encoding 的 textual data，那么该 file 将被称为 **text file**

            - 任何其他不受 encoding 约束的 bytes sequences，那么这样的 file 被称为 **binary file**

          - 为了更容易弄清楚哪个 file 是 text、哪个是 binary，我们来研究几个 examples。Text files 通常包含 plain format 的 texts、tabular data、configuration files，以及像 CSV 或 JSON 这样的 data formats。Binary files 通常包含 video、audio、databases 和 archives 等 data。

          - Binary 和 text files 具有不同的 characteristics，因此需要不同的 tools 来处理它们。了解这些 differences 是值得的，因为当你把 data 读取或写入这些 files 时，它肯定会为你节省时间。

          - text 和 binary files 之间的主要 difference 是后者没有固有的 constraints。这意味着它们可以包含任何 bytes sequence，并且需要在了解特定 file format 的适当 program 中打开，例如 Media Player、Photoshop、Office 等。另一方面，text files 可以在任何 text editor program 中编辑。此外，它们必须符合若干 constraints，例如 human-readable content、line-oriented data format、newline sequences 的 universal reading 等等。

        - Directory

          - ![](../../media/879008c7e7b87c2cf5c36d816ccf9adf4ef7383df41c44997284e118833e62c2.webp)

          - Directories，有时也被称为 **folders**，是 files 的 containers。例如，你可以把你的 music files 放进一个名为“*Music*”的 directory 中。大多数 file systems 也允许一个 directory 包含其他 directories。这被称为一个 **parent** directory 包含 **child** directories 或 **subdirectories**。这样，organizing data 就以 tree-like hierarchical structures 的形式存储在 medium 上，其中没有 parents 的 directories 被称为 **root** directories，并作为这个 structure 的 base。这种 hierarchy 在 files 之间提供了清晰的 links，并使在 disk 上搜索 data 方便得多。我们只需要知道一个 file 的 full path，仅此而已。要得到这个 full path，我们需要一个 full filename，也就是说，我们把 parent folder 加到 file 上，而对于 parent folder，我们也加上它的 parent，依此类推，直到到达 root。

          - full filename 中的 directory names 通常用 slash `/` 或 backslash `\` 分隔。所以，如果有一个名为“*root\_directory*”的 root directory，它包含一个名为“*sub\_directory*”的 subdirectory，并且在这个 subdirectory 中有一个名为“*my\_file*”的 file，那么 file system 会为它分配一个像“*root\_directory/sub\_directory/my\_file*”这样的 full filename。

          - 此外，tree-like hierarchical structures 允许我们选择 file groups 并管理它们。而且，使用 hierarchically organized structure，我们可以把它转移到另一台 computer 上。

        - Symbolic links

          - 最后，还有一种值得考虑的 special sort of file。这些 files 在 Unix system 中被称为 **symbolic links** 。如果你使用 Windows，你可能把它们称为 *shortcuts*。一个 symbolic link 以 absolute 或 relative path 的形式包含对另一个 file 或 directory 的 reference。假设你希望某些 files 能从多个 directories 访问。如果你复制这个 file 并把它的 copies 放进每个 directory，那么每次你修改其中一个 copy 时，你都得去修改所有其他的，这感觉像是浪费时间。如果你把引用这个 file 的 symbolic links 放进每个 directory，它们实际上会打开它们所引用的 original file。

        - Conclusion

          - 总而言之，在这个 topic 中我们学到了：

            - personal data 存储在 regular files 中，

            - regular files 中的 data 可以是 binary 形式，也可以是 text 形式，

            - 除了 regular files，还有 directories、symbolic links、sockets、named pipes 和 device files，

            - directories 是其他 files 的 containers，

            - 你可以把指向 files 的 links 存储在称为 symbolic links 的 special files 中。

          - 现在，让我们转向 exercises，看看你对不同的 file types 理解得如何。
