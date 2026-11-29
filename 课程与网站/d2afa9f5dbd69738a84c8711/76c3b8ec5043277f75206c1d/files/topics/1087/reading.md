# Combining constants with enum

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Enumerations

###### Combining constants with enum

            - 当一个 variable 只能取一小 set 的 possible values 中的一个时，在 program 中使用 **enums** 是个好主意。Enum 是一个 special keyword，是 *enumeration* 的缩写，它允许我们创建一个按内容分组的 constants 列表：seasons、colors、states 等。当我们将一堆 constants 存储在一个地方并一起处理它们时**，**这有助于我们避免 errors，并使 code 看起来更 readable 和 clear。

            - 现在，让我们更仔细地看看 enums 是如何工作的。

            - 定义一个 enum

              - 我们可以用类似于声明 classes 的方式创建自己的 enumeration。根据 Java Code Convention，enum 中的 constants 用大写字母书写。所有 constants 应该用逗号分隔。看看这个 example enum `Season`：

              - 
                ~~~
                public enum Season {
                    SPRING, SUMMER, AUTUMN, WINTER // four instances
                }
                
                ~~~
                

              - It is possible to declare an enum inside a class. In this case, we don't need to use `public` modifier in the enum declaration.

              - 一般来说，一个 enum 可以被视为一个带有 predefined instances 的 class。这里，我们在 storage `Season` 内有四个 seasons 的 instances `SPRING`、`SUMMER`、`AUTUMN` 和 `WINTER`。如果我们想扩展 constants 列表，我们可以简单地在我们的 enum 中添加另一个 instance：mid-winter、Australian winter 等。别忘了在现实生活中它们必须有意义。

              - 现在我们已经了解了如何定义 basic enums，让我们学习如何在 program 中使用它们。

            - 用于处理 enums 的 methods

              - 假设我们必须编写一个带有 enum 的 program，该 enum 显示三个可能的 user statuses。让我们创建一个带有这些 statuses 的 enum `UserStatus`：

              - 
                ~~~
                public enum UserStatus {
                    PENDING, ACTIVE, BLOCKED
                }
                
                ~~~
                

              - 现在我们从上一个示例中初始化一个类型为 `UserStatus` 的 variable：

              - 
                ~~~
                UserStatus active = UserStatus.ACTIVE;
                
                ~~~
                

              - 每个 enum value 都有一个 name，可以通过使用 method `name()` 来访问：

              - 
                ~~~
                System.out.println(active.name()); // ACTIVE
                
                ~~~
                

              - 有时，我们可能需要通过 name 访问一个 enumeration instance。这可以通过 `valueOf()` method 完成，它为我们提供了另一种初始化 [variable](https://hyperskill.org/learn/step/11514) 的方式：

              - 
                ~~~
                UserStatus blocked = UserStatus.valueOf("BLOCKED"); // BLOCKED
                
                ~~~
                

              - 关于这个 method 需要记住的一件重要事情是它是 case-sensitive**。**这意味着如果给定的 string 不完全匹配任何 constant，我们将得到一个 **IllegalArgumentException**。

              - 
                ~~~
                UserStatus blocked = UserStatus.valueOf("blocked"); // IllegalArgumentException, valueOf is case-sensitive
                
                ~~~
                

              - 如果我们想查看一个 enumeration 的所有 constants，我们可以通过使用 method `values()` 将它们获取到一个 array 中：

              - 
                ~~~
                UserStatus[] statuses = UserStatus.values(); // [PENDING, ACTIVE, BLOCKED]
                
                ~~~
                

              - 另一个名为 `ordinal()` 的 method 返回一个 enum 的 instance 的 ordinal position：

              - 
                ~~~
                System.out.println(active.ordinal()); // 1 (starting with 0)
                System.out.println(UserStatus.BLOCKED.ordinal()); // 2
                
                ~~~
                

              - 尽管一个 enum 是 reference type，但两个 variables 可以通过同时使用 method `equals` 和 operator `==` 来正确比较。

              - 
                ~~~
                System.out.println(active.equals(UserStatus.ACTIVE)); // true
                System.out.println(active == UserStatus.ACTIVE); // true
                ~~~
                

            - switch statement 中的 Enumerations

              - 一个 **enum** 可以在 `switch` [statement](https://hyperskill.org/learn/step/11514) 中成功使用。根据 status，我们的 program 可以执行由 `switch` statement 指示的不同 actions。在这种情况下，它打印出不同的 responses：

              - 
                ~~~
                UserStatus status = ... // some status
                 
                switch (status) {
                    case PENDING:
                        System.out.println("You need to wait a little.");
                        break;
                    case ACTIVE:
                        System.out.println("No problems, you may pass here.");
                        break;
                    case BLOCKED:
                        System.out.println("Stop! You can't pass here.");
                        break;
                    default:
                        System.out.println("Unsupported enum constant.");
                }
                
                ~~~
                

              - 我们的 program 输出的 message 取决于 variable `status` 的 value。

            - 遍历一个 enum

              - 遍历一个 enum 的最佳方式之一是使用 `for` 或 `for-each` loop。让我们将其应用到我们的 sample enum：

              - 
                ~~~
                    for (UserStatus status : UserStatus.values()) {
                        System.out.println(status);
                    }
                /* the output is
                PENDING 
                ACTIVE
                BLOCKED
                */
                        
                ~~~
                

              - 这里，我们使用了 `values()` method 来返回一个 enum values 的 array。当 iterating over 带有大量 constants 的 enums 时，这个 loop 会派上用场。

            - Conclusion

              - 一个 enum 是一种特殊的 object，它帮助我们定义按内容分组在一起的 named constants。通过定义 enums，你可以让 code 更具可读性，并避免传入 invalid values。
                 一个 enum 中 constants 的数量可以随时扩展。此外，你可以使用 `name()`、`valueOf()`、`ordinal()` 和 `equals()` methods 来处理这个 enum。在简单程序中处理 enums 时，`switch` statements 和 `for-each` loops 被广泛使用。

              - 现在你知道如何使用它了，所以准备好进行一些练习吧！
