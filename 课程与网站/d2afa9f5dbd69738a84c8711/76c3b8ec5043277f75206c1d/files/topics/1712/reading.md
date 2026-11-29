# Switch expression

## Computer science

### Programming languages

#### Java

##### Basics

###### Control flow statements

###### Switch expression

        - Java 12 将一项特性引入 Java 语言，称为 [switch expressions](https://hyperskill.org/learn/step/16036)，它可以用来简化许多 [switch statements](https://hyperskill.org/learn/step/16036)。switch statements 常被用来避免冗长的 `if` 和 `else if` statements 链，通常让你的代码更可读。话虽如此，switch statements 本身也可能很冗长，而且对放置 `break` statements 的严格要求常常使它们容易出错。switch expressions 的设计目的就是为 switch statements 提供一种更简洁、更不易出错的替代方案。

        - Switch statements vs switch expressions

          - switch expression 与 switch statement 之间的主要区别在于：switch statement 可以用来更新一个预定义的 [variable](https://hyperskill.org/learn/step/16036) 的值，而 switch expression 则是被赋值给一个 variable。这是可行的，因为 switch expression 会求值为一个特定的值。此外，switch expressions 引入了一种新的 **arrow syntax**，它压缩了代码、使其更可读，并消除了对 `break` statements 的需求。让我们看一个演示这些差异的例子。

          - 我们从一个枚举开始，其中包含各种将要进行 taste-tested 的东西。我们的 switch statement 和 switch expressions 将把一个 taste rating 赋值为从 1 到 10 的 integer，其中 1 表示 utterly disgusting，10 表示 absolutely delicious。首先，我们来看看这通常如何写成一个 switch statement：

          - 
            ~~~
            private enum ThingsToTaste {PIZZA, BROCCOLI, STEAK, SUGAR, DIRT, MEATBALLS, CHOCOLATE}
            
            int tasteValue = 0;
            ThingsToTaste taste = ThingsToTaste.DIRT;
            
            switch (taste) {
                case SUGAR:
                case PIZZA:
                case CHOCOLATE:
                    tasteValue = 10;
                    break;
                case MEATBALLS:
                case STEAK:
                    tasteValue = 7;
                    break;
                case BROCCOLI:
                    tasteValue = 4;
                    break;
                case DIRT:
                    tasteValue = 1;
                    break;
                default:
                    throw new IllegalStateException("Invalid tastable object: " + taste);
            }
            System.out.println(taste + ": " + tasteValue);
            ~~~
            

          - 现在让我们把它与一个 switch expression 进行对比。

          - 
            ~~~
            int tasteValue = switch (taste) {
                case SUGAR, PIZZA, CHOCOLATE -> 10;
                case MEATBALLS, STEAK -> 7;
                case BROCCOLI -> 4;
                case DIRT -> 1;
                default -> throw new IllegalStateException("Invalid tastable object: " + taste);
            };
            ~~~
            

          - 如你所见，这要短得多。让我们逐一看看发生了什么变化！首先，`tasteValue` variable 不必在 switch 之前被初始化。相反，整个 switch expression 被赋值给 `tasteValue` 的值。这之所以可行，是因为 switch expression 最终会 yield 一个 integer 值。下一个主要区别是，当多个 `case` statements yield 相同的值时，它们可以全部合并到一行中。SUGAR、PIZZA 和 CHOCOLATE 都 yield 10，所以我们可以简单地写成 `case SUGAR, PIZZA, CHOCOLATE -> 10;`。

          - 接下来，注意 `break` statements 不见了！新的 arrow syntax 取代了对 `case` 之后的 `:` 以及 [case statement](https://hyperskill.org/learn/step/16036) 末尾的 `break` 的需求。arrow 表示一旦到达该值，它就会被赋值给 `tasteValue` variable，然后停止。我们不再需要显式地写出完整的 assignment expression；只写出值就足够了。JVM 知道要把这个 integer 值设为 `tasteValue`。

          - 我们仍然可以在末尾保留一个 `default` case 作为 fallback option。还要注意，在这个例子中，`default` case 并不 return 一个 integer，而是 throw 一个 exception。事实上，arrow 之后可以出现三种可能：

            - 一个类型为 switch expression 声明时所使用的类型的值

            - throw 一个新的 exception

            - 一个求值为正确类型的值的 code block

          - 你必须牢记的一件非常重要的事情是：由于 switch expressions 会求值为一个特定类型的特定值，你需要考虑到所有可能的情况。

          - 如果数据类型是 primitive 或 object，那么你必须提供一个 `default` case。唯一的例外是使用一个 `enum`，因为这样更容易考虑到每一种可能性。

        - Switch expressions 的变体

          - 你也可以在 switch expression 中使用冒号形式的 `case` statements。代码中唯一真正的区别是，一个普通的旧式 `switch` statement 被赋值给一个 variable，而且没有 breaks。虽然这是一个有效的选项，但它并不理想，因为它没有利用更新、更紧凑的 arrow syntax。它还让人更容易搞不清自己看的是一个 `switch` statement 还是一个 `switch` expression，因为除了顶部的 variable assignment 和没有 breaks 之外，代码中没有任何视觉上的指示。

          - Java 13 引入了 `yield` keyword，它可以在冒号形式的 `case` statements 内部使用，以标识 `case` statement yield 的值。它还取代了 `break` statement，并消除了显式提及该值被赋值给哪个 variable 的需要。如果你打算在 `case` statements 中使用冒号，那么使用新的 `yield` keyword 是最佳选择。

          - 
            ~~~
            int tasteValue = switch (taste) {                                               
                case SUGAR:                                                                 
                case PIZZA:                                                                 
                case CHOCOLATE:                                                             
                    yield 10;                                                               
                case MEATBALLS:                                                             
                case STEAK:                                                                 
                    yield 7;                                                                
                case BROCCOLI:                                                              
                    yield 4;                                                                                                                                    
                case DIRT:                                                                  
                    yield 1;                                                                
                default:                                                                    
                    throw new IllegalStateException("Invalid tastable object: " + taste);   
            };
            ~~~
            

          - `yield` keyword 不能在 `switch` statement 内部使用。同样，`break` 也不能用在 `switch` expression 中。因此，使用 `yield` 有助于确保你代码的读者不会忘记他们正在读的是哪种 `switch`。

          - 还有一种折中的选项，它使用新的 arrow syntax，但在 arrow 右侧放置一个包含 `yield` 的 code block。与上面展示的 arrow case syntax 的第一个例子相比，这似乎显得不必要地冗长，但在某些情况下，这种长写法有一些优势。`yield` statement 必须是 [code block](https://hyperskill.org/learn/step/16036) 中的最后一行，但你可以在它之前的行中调用其他函数。一个简单的例子是，在 yield 某个值之前，先把即将 yield 的值打印到 console，如下面的例子所示。

          - 
            ~~~
            tasteValue = switch (taste) {
                case SUGAR, PIZZA, CHOCOLATE -> {
                    System.out.println(10);
                    yield 10;
                }
                case MEATBALLS, STEAK -> {
                    System.out.println(7);
                    yield 7;
                }
                case BROCCOLI -> {
                    System.out.println(4);
                    yield 4;
                }
                case DIRT -> {
                    System.out.println(1);
                    yield 1;
                }
                default -> {
                    throw new IllegalStateException("Invalid tastable object: " + taste);
                }
            };
            ~~~
            

        - 结论

          - 可以用 switch expression 代替 switch statement，使代码更简洁、更不易出错。整个 switch expression 被赋值给一个 variable，因为它 yield 一个值。除非你在 switch expression 中使用一个 `enum`，否则你必须包含一个 `default` case。你可以 yield 单个值、throw 一个 exception，或者使用一个最终 [evaluates](https://hyperskill.org/learn/step/16036) 为单个值的 code block。

          - 在这个 topic 中，我们学习了 switch expression syntax 的几种 variations。新的 arrow syntax 允许我们把所有 yield 相同 result 的 cases 放在一行；arrow 取代了 colon 和 `break`。Java 13 引入了 `yield` keyword，它可以用在 switch expressions 中，但不能用在 switch statements 中。它既可以与 colon 一起使用，也可以与 arrow syntax 一起使用，但它通常用在 code block 的末尾来 return 一个 value，往往是在该 block 中较早调用其他 functions 之后。如果 `yield` 与 colon syntax 一起使用，它会取代 `break`，就像 arrow 在 arrow syntax 中所做的那样。区分 switch expressions 和 switch statements 的一个简单方法是，switch expressions 中不能有 `break`，而 switch statements 中不能有 `yield`。
