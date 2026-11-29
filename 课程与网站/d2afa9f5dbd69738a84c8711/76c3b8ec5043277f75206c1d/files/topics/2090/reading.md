# Semantic versioning

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software distribution

###### Semantic versioning

        - 在 software development 的世界里，我们经常依赖其他称为 packages 的 program files 集合。Packages 通过 code reusability 促进 development time。另一个重要特性是它们可以作为 external libraries 被全局共享给其他 developers，这样他们就不必从零开始编写所有内容。随着 complexity 增长，我们必须集成的 packages 数量也在增长。Packages 会因各种原因被更新；更新它们可能会破坏我们现有的 codebase。但如果我们不更新它们，我们可能会错过重要的 features 或 patches。

        - 幸运的是，我们不必猜测一次 update 是否会破坏我们的 code，因为 **semantic versioning** 正是来解决这个问题的。它是一种对 software releases 进行 versioning 的方式，让我们确切知道它是哪种 update。

        - Semantic versioning 结构

          - semantic versioning 的基本结构，也称为 [semver](https://semver.org/)，是这样的：Major.Minor.Patch。

          - 例如，让我们看一个名为 pie 的 package。

          - ![](../../media/2bd74a02a7a9d00cb99ac90c2496a41c5ae5c64e357514aefd43974979e866d8.png)

          - 仅从 version number 本身，我们就可以得到以下信息。

            - major version release 是 3。这表明 major version 被发布了 3 次。并且每个 major version 至少有 1 个 incompatible change。

            - minor version release 是 1。它表明针对当前 **major version** 有一次 backward-compatible feature update。

            - Patch version 是 4，这意味着它经历了四次与当前 **minor version** backward-compatible 的 bug fixes。

          -  在 semantic version 前加上 "v" 是表明它是 version number 的常见方式。然而，"v1.2.3" 不是 semantic version；字母 "v" 是 prefix，而 semantic version 是 "1.2.3"。

        - Major version

          - version number 的第一位数字必须是 positive integer number，除非它是 pre-release 或 unstable version。在这种情况下，它从 0 开始。

          - 
            ~~~
            1.0.0       // a new release
            0.1.0-alpha // pre release
            
            ~~~
            

          - 当一次 update 引入 backward-incompatible changes 从而破坏 code 的 compatibility 时，major version 被 incremented，而 minor 和 patch versions 被 reset 为 0。

          - 如果我们的 pie package 经历一次 major update，它的 version 将是：

          - 
            ~~~
            3.1.4 // before
            4.0.0 // after the major update
            
            ~~~
            

        - Minor version

          - 如果 major version 大于零，version number 的第二位数字从零开始。如果 major version 是零，那么 minor version 从一开始。

          - 
            ~~~
            1.0.0
            0.1.0
            
            ~~~
            

          - 当引入 backward-compatible feature updates 时，minor version 被 incremented。在这种情况下，package 的功能与之前相同，但带有 additional features。Incrementing minor version 会将 patch version reset 为 0。

          - 如果我们的 pie package 获得一次 feature update。

          - 
            ~~~
            3.1.4 // before
            3.2.0 // after the feature update
            
            ~~~
            

        - Patch version

          - version number 的第三位数字从零开始。对于引入到 package 的每个 patch，它都会被 incremented。Patches 是解决 security vulnerabilities 和 bug fixes 的一种方式。

          - 任何 breaks compatibility 的 change 都会 increment 这个 major version，即使它只是一个 patch。

          - 一个用于我们的 pie package 的 patch。

          - 
            ~~~
            3.1.4 // before
            3.1.5 // after the patch
            
            ~~~
            

        - 结论

          - 总结一下，在这个 topic 中，我们已经学习了如何按照 semantic versioning specifications 来 version packages：

            - Major version：当 backward-incompatible changes 被 introduced 到这个 package 时 incremented。

            - Minor version：当 backward-compatible feature updates 被 made 时 incremented。

            - Patch versions：当 backward-compatible bug fixes 出现时 incremented。

          - 借助 semantic versioning，我们可以 update 而不会 breaking compatibility。

          - 现在，让我们来练习 semantic versioning！
