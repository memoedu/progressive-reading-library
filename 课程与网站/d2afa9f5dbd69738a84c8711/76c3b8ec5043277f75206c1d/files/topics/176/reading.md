# Managing files

## Computer science

### Programming languages

#### Java

##### Working with data

###### File processing

###### Managing files

        - 正如你已经知道的，`java.io.File` 表示一个指向文件或目录的 abstract path，该文件或目录甚至可能并不存在。除了仅仅 traversing 这个 [file hierarchy](https://hyperskill.org/learn/step/3648) 之外，我们还能够通过 creating、deleting 和 renaming 来 manage files and directories。让我们考虑几种实现它的方法。你能够在不同的 operating systems 中使用所考虑的方法，但在下面的例子中，我们使用的是 UNIX-like OS。

        - Creating files

          - 要在 file system 中 create 一个 file，我们必须做以下事情：

            - 用指定的 abstract path 创建一个 `java.io.File` 的 instance。

            - Invoke 这个 instance 的 `createNewFile` method。

          - 在创建一个 [instance of](https://hyperskill.org/learn/step/3648) `File` 之后，我们应该 invoke method `createNewFile`。如果 file 被成功 created，该 method 返回 `true`；如果它已经存在，则返回 `false`。它不会 erase 现有 file 的 content。

          - 
            ~~~
            File file = new File("/home/username/Documents/file.txt");
            try {
                boolean createdNew = file.createNewFile();
                if (createdNew) {
                    System.out.println("The file was successfully created.");
                } else {
                    System.out.println("The file already exists.");
                }
            } catch (IOException e) {
                System.out.println("Cannot create the file: " + file.getPath());
            } 
            ~~~
            

          - 为了更好地理解，试着自己 play 一下这段 code。

          - 你可能会问：“为什么当 file 已经存在时，该 method 返回 false 而不是 throwing 一个 exception”？答案是，有时对于 program 来说，file 是刚刚被 created 还是已经存在并不重要。

        - Creating directories

          - 要 create 一个 directory，我们同样需要先创建一个 `java.io.File` 的 instance。之后，我们应该 call 这个 instance 的两个 methods 之一：

            - `boolean mkdir` creates 这个 directory；只有当 directory 被 created 时它才返回 `true`，否则它返回 `false`。

            - `boolean mkdirs` creates 这个 directory，包括所有必要的 non-existing parent directories；只有当 directory 连同所有指定的 parent directories 一起被 created 时它才返回 `true`。

          - 这两个 methods 都不会 throw `IOException`，与 `createNewFile` method 不同。

          - 下面的例子演示了 `mkdir` method。

          - 
            ~~~
            File file = new File("/home/art/Documents/dir");
            
            boolean createdNewDirectory = file.mkdir();
            if (createdNewDirectory) {
                System.out.println("It was successfully created.");
            } else {
                System.out.println("It was not created.");
            }
            ~~~
            

          - 我们建议你在自己的 computer 上指定不同的 paths to the file 来 try 这段 code。

          - 一般来说，这段 code 的工作方式如下：如果 directory 不存在，这段 code 会 create 它。如果 directory 存在，这段 code 不会 create 它。如果 path 中存在一个 non-existing parent directory，这个 directory 也不会被 created。任何情况下都不会发生 exceptions。

          - 这里是另一个例子，演示了 `mkdirs` method。它会 create 目标 directory 以及所有 parent directories（如果它们不存在的话）。

          - 
            ~~~
            File file = new File("/home/art/Documents/dir/dir/dir");
            
            boolean createdNewDirectory = file.mkdirs();
            if (createdNewDirectory) {
                System.out.println("It was successfully created.");
            } else {
                System.out.println("It was not created.");
            }
            ~~~
            

          - 如果目标 directory 被 created，则这个 boolean variable 为 `true`，无论 parent directories 是否存在。

        - Removing files and directories

          - 既然我们知道了如何 create 一个 directory，让我们弄清楚如何 remove 一个。有一个名为 `delete` 的 method 用于 remove 一个 file 或 directory。当且仅当 file 或 directory 被成功 deleted 时它返回 `true`，否则它返回 `false`。如果 file 或 directory 不存在，该 method 返回 `false`。重要的是要记住，如果 directory 包含 subdirectories 或 files，它也会返回 `false`。这意味着该 method 不会 remove 一个 hierarchy，只会 remove 一个特定的 file 或一个 empty directory。

          - 
            ~~~
            File file = new File("/home/art/Documents/dir/dir/dir");
                    
            if (file.delete()) {
                System.out.println("It was successfully removed.");
            } else {
                System.out.println("It was not removed.");
            }
            ~~~
            

          - 要 delete 一个不是空的 directory，首先你必须 delete 所有 nested files 和 directories。看一下下面的 code。它递归地 deletes directories 及其 content。注意，这个方法假设传入的 directory `dir` 确实存在。否则，会抛出 `children == null` 和 `NullPointerException`。

          - 
            ~~~
            public void deleteDirRecursively(File dir) {
                File[] children = dir.listFiles();
                for (File child : children) {
                    if (child.isDirectory()) {
                        deleteDirRecursively(child);
                    } else {
                        child.delete();
                    }
                }
            
                dir.delete();
            }
            ~~~
            

          - 方法 `delete` 从不抛出 `IOException`。

          - 还有另一个用于 removing files 的方法。它叫做 `deleteOnExit`，当你的程序停止时它会 removes 一个 file 或一个 directory。注意，一旦请求了 deletion，就无法取消它。

        - Renaming 和 moving files 和 directories

          - 现在，让我们看一下 renaming files 和 directories。

          - 方法 `renameTo` 通过在 abstract path 中编辑 file 来 changes 它的 name。当且仅当 renaming 成功时它返回 `true`，否则返回 `false`。

          - 
            ~~~
            File file = new File("/home/art/Documents/dir/filename.txt");
            
            boolean renamed = file.renameTo(new File("/home/art/Documents/dir/newname.txt"));
            ~~~
            

          - 同一个方法可以用来将 file 或 directory 从当前位置 move 到另一个位置：

          - 
            ~~~
            File file = new File("/home/art/Documents/dir/file.txt");
            
            boolean renamed = file.renameTo(new File("/home/art/Documents/another/file.txt"));
            ~~~
            

          - 这个方法行为的许多方面仍然 platform-dependent。它可能无法将 file 从一个 filesystem move 到另一个，并且如果具有相同 destination 的 file 已经存在，它可能不会成功。应始终检查 return value 以确保 operation 成功。

          - 
            ~~~
            File file = new File("/home/art/Documents/dir/filename.txt");
            File renamedFile = new File("/home/art/Documents/dir/newname.txt");
            
            boolean renamed = file.renameTo(renamedFile);
            if (renamed) {
                System.out.println("It was successfully renamed.");
            } else {
                System.out.println("It was not renamed.");
            }
            ~~~
            

          - 当 destination file 为 null 时，方法 `renameTo` 抛出 `NullPointerException`。

          - 大多数所考虑的方法在你没有权限执行相应 operation 的情况下返回 false：rename、move 或 remove files 和 directories。然而，create 方法在类似情况下抛出 java.io.IOException。

        - Conclusion

          - 我们已经考虑了一组用于管理 files 和 directories 的方法：creating、deleting 和 renaming。这些方法返回一个 boolean value，它取决于 operation 的成功与否。现在你可以使用 Java programs 管理 file system 中的 files！
