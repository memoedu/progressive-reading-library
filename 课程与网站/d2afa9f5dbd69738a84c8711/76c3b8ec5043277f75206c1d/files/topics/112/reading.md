# Naming variables

## Computer science

### Programming languages

#### Java

##### Code organization

###### Code style

###### Naming variables

        - 在 Java programming 的世界里，[variables](https://hyperskill.org/learn/step/3513) 就像存储信息的容器。现在，想象一下如果所有这些容器都只被标记为 "box1"、"box2" 等等。那会很令人困惑，对吧？嗯，在 Java 中命名 **variables** 也是如此。这不仅仅是给它们随便起个名字；而是给它们起正确的名字。本主题讲的就是在 Java 中命名 variables 的艺术，让你的代码更易理解，让你的编程生活轻松一点。本主题将教你如何在 Java 中正确地命名 variables。

        - 为什么 naming 很重要？

          - 有经验的程序员在 naming 上投入很多心思，以使他们的程序易于理解。这很重要，因为程序员花大量时间阅读其他程序员写的代码。如果 variables 有糟糕的名字，甚至你自己的代码在几个月后对你来说也会显得不清楚。

          - 始终尝试给所有 variables 起 descriptive 且 concise 的名字。这样一来，任何程序员都会长久地喜欢你的代码。

          - 此外，有两套 rules 限制 variables 可能的 names。

        - 命名 variables 的 Rules

          - Java 有一些命名 variables 的 rules：

            - names 是 case-sensitive；

            - 一个 name 可以包含 [Unicode](https://en.wikipedia.org/wiki/Unicode) letters、digits 和两个 special characters（`$`、`_`）；

            - 一个 name 不能以 digit 开头；

            - 一个 name 不能是 keyword（`class`、`static`、`int` 等是 illegal names）。

          - 基于这些 rules，你可以得出结论：variables 的 name 中不允许 whitespaces。

          - **重要的是**不要违反这些 rules；否则，程序将无法运行。

          - 以下是一些 valid names of variables：

          - 
            ~~~
            number, $ident, bigValue, _val, abc, k, var
            ~~~
            

          - **关于 backward compatibility 的说明：**

            - 为了保持 backward compatibility，即使在 Java 10 发布之后，单词 `var` 仍然可以用作 variable name，尽管不推荐这样做。

            - 然而，自 Java 9 起，单个字符 `_` **不再有效**作为 variable name。与 `var` 不同，`_` **没有 backward compatibility**。如果你在较早的 Java 版本中使用 `_` 作为 variable name，你的代码从 Java 9 起将无法编译。话虽如此，像 `_a` 和 `__`（双下划线）这样的 names 仍然合法。

          - 以下是一些 invalid 的：

          - 
            ~~~
            @ab, 1c, !ab, class
            ~~~
            

        - variables 的 Naming conventions

          - 此外，还有以下命名 variables 的 conventions：

            - 如果 variable name 是单个 word，它应该是 lowercase（例如：`number`、`price`）；

            - 如果 variable name 包含多个 words，它应该是 `lowerCamelCase`，即第一个 word 应该是 lowercase，而第一个之后的每个 word 的首字母应该写成 uppercase（例如：`numberOfCoins`）；

            - variable names 不应该以 `_` 和 `$` 字符开头，尽管它们是允许的；

            - 选择一个有意义的 name，例如 `score` 比 `s` 更有意义，尽管它们都是有效的。

          - 这些 conventions 是可选的，但强烈建议遵循它们。正如我们在本课开头提到的，它们使你的 code 对你和其他 Java programmers 来说更具可读性。

        - 结论

          - 遵循 naming rules 和 conventions 不仅仅是合规的问题，也是一种能显著提升 code readability 和 maintainability 的实践，无论是对你自己还是对你的 fellow programmers 而言。通过在选择清晰且具有描述性的 variable names 上多付出一点努力，你可以使你的 code 更易于访问且对用户更友好。
