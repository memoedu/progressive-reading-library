# Adding annotations

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Overriding methods

###### Adding annotations

            - 一个 **annotation** 是一种特殊的 Java instrument，它提供关于程序的信息。它的主要目标是让程序员的生活更轻松。更正式地定义，annotations 是一种 metadata，这意味着它们不是程序本身的一部分。

            - 你可以用 annotations 标记 classes、methods、fields、variables 以及程序的其他部分。当你这样做时，annotations 为 compiler、某些 development tools，或运行时的 frameworks 和 libraries 提供信息。

            - 既然你知道它们多么有用，你别无选择，只能与 annotations 交朋友！

            - Annotation，你在哪里？

              - 但你是否明白，这一天已经到来，你面前的就是你的第一个 annotation？所有 annotations 都以 `@` 符号开头，后跟 annotation 名称，并且它们通常用与代码不同的颜色标记。

              - 这里有一个例子：

              - 
                ~~~
                @Override
                public void printName() {
                    System.out.println(this.name);
                }
                ~~~
                

              - 这里的 `@Override` 是一个 annotation。

              - 你也可以用两个或更多 annotations 标记一个 class/method/field/etc.！

            - Built-in annotations

              - Java 有几个 [built-in annotations](https://hyperskill.org/learn/step/3622)。如果你想使用其他 annotations，你需要包含 libraries 或 frameworks，甚至创建你自己的 annotations。

              - 但首先，让我们讨论在 Java 5 中向世界展示的三个主要 built-in annotations：

                - `@Deprecated` 是一个简单的 annotation，它意味着被标记的 method（或 class、field 等）是 [deprecated](https://hyperskill.org/learn/step/3622)，即已过时，不应再使用。如果使用了该代码，这个 annotation 会导致 compiler warning。

                - 
                  ~~~
                  @Deprecated
                  public void oldMethod() {
                      System.out.println("Hello!");
                  }
                  ~~~
                  

                - `@SuppressWarnings` 命令 compiler 禁用某些 compile-time warnings。你在参数中指定你不想看到哪些 warnings，例如：

                - 
                  ~~~
                  @SuppressWarnings("unused")
                  public void printHello() {
                      System.out.println("Hello!");
                  }
                  ~~~
                  

              - 想象你创建了一个 method `printHello` 但没有使用它。compiler 不喜欢未使用的 methods，但使用 `@SuppressWarnings("unused")` annotation，其中 "unused" 是一个参数，你可以禁用那个 compile warning。这个 annotation 可以应用于 classes、methods、fields、[local variables](https://hyperskill.org/learn/step/3622) 以及程序的其他部分。

                - `@Override` 标记一个 overrides 一个 superclass method 的 method。这个 annotation 只能应用于 methods。我们将在关于 overriding methods 的单独主题中详细讨论它。

            - Annotation elements

              - 有些 annotations 有 **elements**，其中 element 类似于 attribute 或 parameter。你在前面的章节中已经看到了一个 element 的例子。让我们更仔细地看看它。

              - 还记得那个叫做 `@SuppressWarnings` 的 annotation 吗？它把你想要禁用的 warning 类型作为 parameter。

              - 
                ~~~
                @SuppressWarnings("unused") 
                public void printHello() {
                    System.out.println("Hello!");
                }
                ~~~
                

              - 如果你表现出一些好奇心，看看 `@SuppressWarnings` annotation 内部，你会发现它只有一个名为 `value` 的 element。因为这个 element 只有一个*并且*叫做 `value`，它可以被省略，但完整定义会像这样：

              - 
                ~~~
                @SuppressWarnings(value = "unused")
                public void printHello() {
                    System.out.println("Hello!");
                }
                ~~~
                

              - 注意，完整定义只能对名为 **"value"** 的 field 省略。对于其他 field 名称，完整定义是必需的。

              - 一个 annotation element 也可以是 array。事实上，`value` 在`@SuppressWarnings` annotation 中的实际 type 是 `String[]`：

              - 
                ~~~
                @SuppressWarnings({"unused", "deprecation"})
                public void printHello() { ... }
                
                ~~~
                

              - `"deprecation"`，正如你可能从名字中猜到的那样，instructs the compiler to suppress warnings about the use of deprecated code。

              - 最后，你需要知道的最后一件事是，有些 annotations 对某个 element 有 [default value](https://hyperskill.org/learn/step/3622)，而有些没有。

              - 
                ~~~
                @SuppressWarnings // wrong syntax, there is no default value!
                public void printHello() {
                    System.out.println("Hello!");
                }
                ~~~
                

              - 例如，`@SuppressWarnings` 没有 default value，所以你不能跳过它。

            - `@Deprecated` annotation

              - 多年来，`@Deprecated` annotation 没有任何 elements，但从 Java 9 开始它有两个：`since` 和 `forRemoval`。我们会快速分解它们，因为你很有可能在实践中遇到它们。

                - `since` requires the version (String) in which the annotated element has become deprecated。default value 是一个 empty string。

                - `forRemoval` indicates whether the annotated element is to be removed in a future version。default value 是 `false`。

              - 
                ~~~
                @Deprecated(since = "5.3", forRemoval = true)
                public void printHello() {
                    System.out.println("Hello!");
                }
                ~~~
                

              - 上面的例子意味着 `printHello` method 自我们 library 的 version 5.3 起已被 deprecated，并且它将在下一个 release 中被 removed。

            - 哇，一个 custom annotation 

              - 别担心：我们不会在本主题中创建任何新的 annotations。但我们会研究来自外部来源的两个 annotations。
                `@NotNull` 和 `@Range` annotations 都标记 classes、fields、methods 和 parameters。

              - `@NotNull` annotation 表示以下两个选项之一：

                - 一个 variable 不能是 `null`；

                - 一个 method 不应 return `null`。

              - 而 `@Range` annotation 表示以下选项之一：

                - 一个 variable 始终属于指定的 range；

                - 一个 method returns 一个属于指定 range 的 integer number。

              - 现在让我们看看我们名为 `GameCharacter` 的 class：

              - 
                ~~~
                class GameCharacter {
                
                    @NotNull
                    private String login;
                
                    @Range(min = 1, max = 100)
                    private int level = 1;
                
                    public GameCharacter(
                            @NotNull String login,
                            @Range(min = 1, max = 100) int level) {
                
                        this.login = login;
                        this.level = level;
                    }
                
                    @NotNull
                    public String getLogin() {
                        return login;
                    }
                
                    @Range(min = 1, max = 100)
                    public int getLevel() {
                        return level;
                    }
                }
                
                ~~~
                

              - 在这里，这些 annotations 将通过以下方式帮助你：如果 `login` contains `null`，或者你的 character 的 `level` 小于 1 或大于 100，则显示 warnings。

              - `@NotNull` 取自 [JetBrains](https://www.jetbrains.com/help/idea/nullable-and-notnull-annotations.html)，而 `@Range` 取自流行的 framework Hibernate。

            - Conclusion

              - 在这个 topic 中，你终于学习了 annotations，现在你知道它们的主要目标是向 compiler、development tools、frameworks 和 libraries 在 runtime 提供一些重要信息。一些 annotations 包含 elements，你可以为它们提供 values。你还学习了三个 built-in annotations，并看了几个 custom annotations 的例子。在下一个 topic 中，你将学习如何自己创建它们。

              - 在 real-life programming 中，你会遇到许多不同的 annotations，但没有理由害怕：它们是为了让你的生活更轻松，而且你总是可以在 documentation 中找到所需的 explanations。
