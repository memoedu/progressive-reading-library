# Git undo/reset

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Version control

###### Git

###### Git commands

###### Git undo/reset

          - 每个人都会犯错。你在自己的 project 上工作时也可能犯错，比如删错 file 或做出一个 breaks the code 的 change。与其他 developers 一起工作时，有人可能不小心 push 一个 breaks the code 的 change。你有时可以针对一个问题尝试不同的 approaches 或 solutions。在所有这些情况下，你都应该能够将你的 project revert 到一个之前的 working state。让我们看看如何做到这一点。

          - Reset

            - 你需要知道的用于 undoing changes 的主要 command 是 **git reset**。我们将向你展示这个 command 最常用的 options。

            - 第一个是 `--soft`。使用 `@~1` 时，它只 undoes 最后一个 commit，但保持 staging area 和 working tree 的状态不变。

            - 
              ~~~
              $ git reset --soft @~1
              ~~~
              

            - `@` 是 `HEAD` 的 alias，并且不用 `@~1`，你可以输入任意 commit 的 hash 来 reset changes 到该 commit，或者相对于当前 commit 在 history 中移动得更远，比如 `@~2` —— 移动到最后一个 commit 之前的那个 commit。

            - 第二个是 `--mixed`（或者不带任何 option，它是 `git reset` 的默认版本），它会 reset 到指定的 commit 并匹配 staging area，但保持 working tree 的状态。

            - 
              ~~~
              $ git reset --mixed @~1
              ~~~
              

            - 最后一个是 `--hard`，也许你已经能猜到，它会 reset 到指定的 commit，并让 staging area 以及 working tree 的状态都与 repository 中的那个 commit 匹配。

            - 
              ~~~
              $ git reset --hard @~1
              ~~~
              

            - 由于这个 command 会移除 working tree 中 files 里的 changes，你应该小心使用它。如果 working tree 中做出的 changes 从未被 committed，我们之后就无法恢复它们。然而，如果 local files 中的 changes 曾经被 committed 过一次，就有办法 "reset changes of `git reset --hard`"。我们稍后会展示。

            - ![](../../media/bbab812f9d3b51fa81cc0051eeb855558bda9bba615ae94dbd0d58e9ebefcf31.png)

          - 在 staging area 和 working tree 中

            - 现在，如果你想从 staging area 中 unstage 一些 files 呢？或者移除 working tree 中 modified files 里的 changes 呢？让我们看看如何做到这一点。

            - 比如说，你为 commit staged 了 files *file-1* 和 *file-2* ，但你改变了主意，不再想要 *file-2* 在这个 commit 中。有两种方法可以把它从 staging area 中移除。一种是用我们已经知道的 command —— `git reset`。我们将它与 `@`（或 `HEAD`）以及 filename 一起使用，像这样：

            - 
              ~~~
              $ git reset @ file-2
              ~~~
              

            - 另一种是用新的 command **git restore** 和 option `--staged`：

            - 
              ~~~
              $ git restore --staged file-2
              ~~~
              

            - 如果你出于任何原因想要移除 working tree 中 local files 里做出的 changes，你可以通过将 files 恢复到它们在最后一个 commit 中的状态来实现。这里你也有两种方法可以做到：

              - 你可以使用 `git restore` command

            - 
              ~~~
              $ git restore file-1
              ~~~
              

              - 或者你可以使用 `git checkout` 加上 option `--`

            - 
              ~~~
              $ git checkout -- file-1
              ~~~
              

            - 使用这些 commands 时要小心，因为它们会重写你的 files。再次强调 —— 所有你没有 commit 的 changes 都无法恢复。

          - Revert

            - 我们知道 command `git reset` 可以帮助 undo local repo 中的 changes。现在，如果你把错误的东西 committed 到了 remote repo 并想要 undo 它呢？在这种情况下，你不应该使用 `git reset`，因为有人可能已经 pull 了那个 repository 中的 changes，你的 history 会变得不一致。在这种情况下 undo changes 的正确方法是做一个新的 commit，它会将所有 changes revert 到之前的状态。

            - **git revert** command 可以帮助做到这一点。它对最后一个 commit 做出 "mirrored" changes 并 undoes 所有这些 changes，所以你的新 commit 将与最后一个 commit 之前的那个 commit 相同。以下是这些 commands：

            - 
              ~~~
              git revert @   # make new revert commit from the current commit
              git push origin main # Push the new revert commit to your remote repository
              ~~~
              

            -  As with `git reset` you can use the hash of any commit you want to revert changes of that commit.

            - `git revert` command 允许你 undo 之前某个 commit 中做出的 changes，而不删除那个 commit。

          - 如何 undo git reset --hard？

            - 还记得我们告诉过你的关于 `git reset --hard` 的内容吗？你应该小心使用它，因为你可能 lose 所有你的 changes。实际上，changes 并没有 lost，只要你 commit 它们一次，它们仍然在 Git 里面。要找到它们，你只需要使用 `git reflog` command。

            - `git reflog` command 会显示 repository 中所有 commits 及其 hashes 的列表，即使它们已经被 deleted 或 lost。你可以使用这些信息来 recover lost commits 或 branches。

            - 
              ~~~
              $ git reflog
              ~~~
              

          - 结论

            - 现在你明白了如何在 git 中 undo changes，希望你对所有这些 commands 更有信心了。让我们总结一下最 essential 的几个。

              - 要 reset 这个 commit，使用 `git reset --soft` 并保留 staging area 和 working tree 的状态，使用 `git reset --mixed` 只保留 working tree 的状态，使用 `git reset --hard` 则同时 undo working tree 中的 changes。

              - 要创建新的 commit 来 revert 所指向的那个 commit 中的所有 changes，使用 `git revert.`

              - 要找到之前被 resetting 的 commits，使用 `git reflog` command。
