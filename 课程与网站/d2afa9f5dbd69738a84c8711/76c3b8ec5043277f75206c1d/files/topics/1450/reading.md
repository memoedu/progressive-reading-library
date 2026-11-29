# File modes and permissions

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Operating systems

###### Unix

###### File modes and permissions

        - 你已经知道 files 是什么、如何创建它们，以及 Unix 有哪些 files。现在让我们弄清楚如何访问它们。下面我们将讨论 Unix 中有哪些 authorization levels、谁可以访问这些 files，以及什么限制了用户针对这些 files 的操作。

        - Authorization levels

          - 像 Linux 这样的 Unix systems 可以被许多用户同时访问。它们也可以在任何修改的情况下用于 mainframes 和 servers。但这引发了 security concerns，因为任意甚至恶意的用户可能 corrupt、change 或 remove 关键数据。为了实现有效的 security，Unix 将 authorization 划分为 2 levels：

            - Ownership

            - Permission

          - 让我们从 Ownership 开始研究这两个 levels 中的每一个。

        - File ownership

          - **File ownership**，换句话说，表示可以操作某个 file 的用户。Unix 中的每个 file 和 directory 都被分配了下面描述的 3 types of ownership：

            - 一个 **user** 是该 file 的 owner。默认情况下，创建 file 的人成为它的 owner。因此，这个 user 有时可以被称为 owner。

            - 一个 **group** 包含若干 users。他们所有人都对该 file 拥有相同的 access permissions。当你有一个项目、其中若干人需要访问某个 file 时，group 很有用。与其手动为每个 user 分配 permissions，你可以将所有 users 添加到一个 group，并为某个 file 分配 group permission，使得只有这个 group 的成员、而非其他任何人可以 read 或 modify 该 file。

            - 任何可以访问某个 file 的 **other** user 是指没有创建这个 file、也不属于某个 group 的人。实际上，它意味着其他所有人。因此，当你为 others 设置 permissions 时，这也被称为为 world 设置 permissions。

          - 现在，the big question 是 Unix 如何区分 这三种 user types，使得 user *A* 无法 affect 一个包含 user *B's* vital data 的 file。这就是 permissions 发挥作用的地方，defining user behavior。

        - File permissions

          - **File permissions**reflect 用户能对一个 file 做什么。Unix 中的每个 file 和 directory 都有以下3permissions，它们是为所有上述3types of users 定义的：

            - **Read** **permission** 赋予 users 打开并 read 某个 file 的权限。对 directory 的 Read permission 为 users 提供其内容列表。

            - **Write permission** 赋予 users modify 某个 file 内容的权限。对 directory 的 write permission 赋予 users 添加、删除和重命名存储在该 directory 中的 files 的权限。设想你对某个 file 拥有 write permission，但对存储该 file 的 directory 没有 write permission。你将只能 modify 上述 file 的内容。然而，你将无法重命名、移动或从该 directory 中删除该 file。

            - **Execute permission** 让 users 运行程序。如果没有设置 execute permission，他们可能仍然能够查看/修改程序代码（前提是设置了 read 和 write permissions），但无法运行它。

            - **No permission** 意味着 users 无法对某个 file 做任何事情。

          - 可以组合所有这些 permission types，并且这样的组合有八种可能的变体。它们如下表所示：

          - Number	Permission Type	Symbol
            0	No Permission	---
            1	Execute	--x
            2	Write	-w-
            3	Execute + Write	-wx
            4	Read	r--
            5	Read + Execute	r-x
            6	Read + Write	rw-
            7	Read + Write + Execute	rwx

          - 在 *Symbol* 列中，permission combinations 是 abbreviated 的。所以，`-` 表示 *no permission*，`w` 表示 *write*，`r` 表示 *read*，而 `x` 代表 *execute*。你也可以用对应的 three-digit octal number 来定义一个 permission set。因此，7 与 `rwx` 相同，2 与 `-w-` 相同，依此类推。下面我们来看一些 examples 和 common cases。

        - Common cases

          - 以 symbols 表示的整个 permission set 可能看起来像这样：`-rwxrw-r--`，其中第一个 `-` 意味着我们选择了一个特定的 file。如果它是 directory，则会用 `d` 代替第一个 `-`。在它之后，有 3 组 triplets of symbols。它们中的每一个分别定义 owner、group 和 other users 的 permissions。所以，在这个 example 中，owner 可以 read、write 和 execute 这个 file。group 可以 read 和 write，而 other 只能 read 这个 file。

          - 最常见的以 octal numbers 表示 sets 如下：

            - **755** 通常被 web servers 使用。owner 拥有 read、write 和 execute 它的所有 permissions。其他所有人可以 read 和 execute，但不能 make changes 到这个 file。

            - **644** 意味着只有 owner 可以 read 和 write。其他所有人只能 read。没有人可以 execute 这个 file。

            - **655** 意味着只有 owner 可以 read 和 write，且不能 execute 这个 file。其他所有人可以 read 和 execute，且不能 modify 这个 file。

            - **777** 意味着每个 user 都可以 read、write 和 execute。因为它 grants full permission，所以应谨慎使用。然而，在某些情况下，你需要 set 777 permissions 才能 upload 任何 file 到 server。

          - directory permissions 类似，但在某些方面与 file 的 permissions 不同。让我们弄清楚这个 difference。

        - File permissions vs directory permissions

          - 重要的是要记住，在 directory 中 read、write 和 execute 的权利并不 imply 对来自该 directory 的所有 files 拥有相同的 rights：

          - 	**File**	**Directory**
            **Read**	可以 open 一个 file 并查看它的 content	如果 execute permission 也被 set，可以用 `ls -l` command 查看关于 files 的 information；如果 execute permission 未被 set，则只能查看 files 的 name
            **Write**	可以 change 这个 file 的 contents	如果 execute permission 也被 set，可以 rename、delete 和 create files
            **Execute**	可以 run 一个 file	可以用 `cd` command enter directory 并 access files

        - Conclusion

          - 总结一下，

            - Unix 中有两个 authorization levels：ownership 和 permission；

            - Unix 中有三种 ownership types：user、group 和 other；

            - permission set 可能包含 read、write 和 execute 等 actions；

            - 有两种方式表示 permission set：用 symbols 或用 octal numbers。
