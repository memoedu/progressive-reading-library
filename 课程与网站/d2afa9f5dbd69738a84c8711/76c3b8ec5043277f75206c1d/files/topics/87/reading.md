# Boolean type and operations. True and false

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Boolean type and operations. True and false

        - Java 中的 `boolean` [data type](https://hyperskill.org/learn/step/3516) 用于表示 logical values，它只能有两个可能的状态：`true` 和 `false`。它用于在程序中创建 conditions 和 logic，让程序员能够基于 Boolean conditions 做出 decisions。
          
           这个 data type 对于实现与 binary states 相关的 logic 特别有用，例如 on/off、yes/no 以及类似的情况。

        - Boolean type

          - `boolean` 是一种 data type，它只有两个可能的值：`false` 和 `true`。这也被称为 **logical type**。

          - 这种 type 是编程语言中表示只有两个相反状态的事物的常见方式，例如 *on* 或 *off*、*yes* 或 *no* 等。

          - ![](../../media/e245e416d93c193f3edc920ffa640a6c04235b578f8636a70449e3122e5e8e7a.png)

          - 如果你正在编写一个跟踪门的 opening 和 closing 的 application，你会发现使用 `boolean` 来存储当前的 door state 是很自然的。

          - 
            ~~~
            boolean open = true;
            boolean closed = false;
            
            System.out.println(open);   // true
            System.out.println(closed); // false
            ~~~
            

          - 重要的是，你不能将 integer value 赋给 `boolean` variable。在 Java 中，0 与 `false` 并不相同。

        - Logical operators

          - `boolean` type 的 [Variables](https://hyperskill.org/learn/step/3516) 经常用于使用 [logical operators](https://hyperskill.org/learn/step/3516) 构建 [logical expressions](https://hyperskill.org/learn/step/3516)。Java 有四个 logical operators：**NOT**、**AND**、**OR** 和 **[XOR](https://hyperskill.org/learn/step/3516)：**

            - **NOT** 是一个 [unary operator](https://hyperskill.org/learn/step/3516)，它 reverses 这个 boolean value。它表示为 `!`。

          - 
            ~~~
            boolean f = false; // f is false
            boolean t = !f;    // t is true
            ~~~
            

            - **AND** 是一个 [binary operator](https://hyperskill.org/learn/step/3516)，如果两个 operands 都是 `true`，它 returns `true`，否则它 returns `false`。它表示为 `&&`。

          - 
            ~~~
            boolean b1 = false && false; // false
            boolean b2 = false && true;  // false
            boolean b3 = true && false;  // false
            boolean b4 = true && true;   // true 
            ~~~
            

            - **OR** 是一个 binary operator，如果至少有一个 operand 是 `true`，它 returns `true`，否则它 returns `false`。它表示为 `||`。

          - 
            ~~~
            boolean b1 = false || false; // false
            boolean b2 = false || true;  // true
            boolean b3 = true || false;  // true
            boolean b4 = true || true;   // true
            ~~~
            

            - **XOR**（**exclusive OR**）是一个 binary operator，如果 boolean operands 具有不同的值，它 returns `true`，否则它 returns `false`。它表示为 `^`。

          - 
            ~~~
            boolean b1 = false ^ false; // false
            boolean b2 = false ^ true;  // true
            boolean b3 = true ^ false;  // true
            boolean b4 = true ^ true;   // false
            ~~~
            

          - **XOR** operator 比其他几个使用得更少。只需记住 Java 有它。如果你确实需要它，你可以使用它。

        - Logical operators 的 precedence

          - 以下是按表达式中优先级递减顺序排列的 logical operations：`!`（NOT）、`^`（XOR）、`&&`（AND）、`||`（OR）。

          - 以下 variable 是 `true`：

          - 
            ~~~
            boolean b = true && !false; // true, because !false is evaluated before &&
            
            ~~~
            

          - 要改变执行顺序，你可以使用 parentheses `(...)`。

        - 一个例子：trekking

          - 作为例子，让我们编写一个复杂的 [boolean expression](https://hyperskill.org/learn/step/3516)，它 determines 在夏季和其他季节 trekking 的可能性。让我们假设 trekking 的合适条件是任何季节的 dry warm weather，或者夏季的 dry weather。

          - 
            ~~~
            boolean cold = false;
            boolean dry = true;
            boolean summer = false; // suppose now is autumn
            
            boolean trekking = dry && (!cold || summer); // true, let's go trekking!
            ~~~
            

          - 不要在上面的 expression 中感到困惑，否则你会在恶劣天气中去 trek！一个 programmer 不仅应该理解 arithmetic，还应该理解 logical operations。

        - Short-circuiting evaluation

          - 一个有趣的事情是，`&&` 和 `||` operators 在不需要时不会 evaluate 第二个 argument。当 `&&` operator 的第一个 argument evaluates 为 `false` 时，overall value 必须是 `false`；而当 `||` operator 的第一个 argument evaluates 为 `true` 时，overall value 必须是 `true`。所以：

            - `false && ...` -> `false`，因为不需要知道 right-hand side 是什么；

            - `true || ...` -> `true`，因为不需要知道 right-hand side 是什么。

          - 这种行为被称为 **[short-circuit evaluation](https://hyperskill.org/learn/step/3516)**（不要把它与 [an electrical short circuit](https://en.wikipedia.org/wiki/Short_circuit) 混淆）。它减少了 computation time，但也可以用来避免程序中的一些 errors。我们将在接下来的 topics 中讨论这一点。

        - Conclusion

          - `boolean` data type 只有两个可能的值：`false` 和 `true`，并且用于表示 logical states。使用 logical operators `!` 、 `^` 、 `&&`、`||` 可以创建考虑多个因素的复杂 logical expressions。理解这些 operators 的 [precedence](https://hyperskill.org/learn/step/3516) 能够正确地组织 expressions，并有助于避免 errors。
