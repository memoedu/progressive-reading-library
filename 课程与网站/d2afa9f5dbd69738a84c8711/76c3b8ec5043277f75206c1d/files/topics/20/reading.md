# Bitwise and bit-shift operations

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Bitwise and bit-shift operations

        - 正如你可能知道的，在大多数情况下，computer numbers 以 binary format 表示。在这种 format 中，一个 number 的每一位都可以表示为 `0` 或 `1`。例如，decimal value `15` 在 binary format 中是 `1111`。我们已经学习了如何将 integer numbers 转换为 binary，并对 binary numbers 执行一些 [arithmetic operations](https://hyperskill.org/learn/step/3515)。现在让我们学习还可以怎样处理 binary numbers！

        - Java 提供了几个 operators 用于操纵 integer numbers 的各个 bits。它们执行快速而简单的 operations，并且直接由 processor 支持。它们在底层编程中尤为重要，例如 device drivers、low-level graphics、network communication、encryption 和 compression。在本主题中，我们将重点关注 **bitwise** 和 **bitshift** operators，它们与 zero-testing 一起使用时，可以高效地执行各种 arithmetic and logical operations。

        - Bitwise operators

          - 有四个 [bitwise operators](https://hyperskill.org/learn/step/3515)，其中每一个都会逐个（bitwise）遍历一个 operand（即执行该 operation 所针对的 number）的所有 bits，并产生一个新的 number 作为结果。

            - `~` **(bitwise NOT, inversion, complement)** 是一个 [unary operator](https://hyperskill.org/learn/step/3515)，它 **inverses** 该 number 在 binary format 中的 bits，将每一个 `0` 变为 `1`，将每一个 `1` 变为 `0`。它还会改变该 value 的 sign bit。

            - `|` **([bitwise OR](https://hyperskill.org/learn/step/3515))** 是一个 [binary operator](https://hyperskill.org/learn/step/3515)，如果至少有一个 operand digit 是 `1`，它返回 `1`，否则返回 `0`。

            - `&` **([bitwise AND](https://hyperskill.org/learn/step/3515))** 是一个 binary operator，如果两个 operand digits 都是 `1`，它返回 `1`，否则结果为 `0`。

            - `^` **([bitwise XOR](https://hyperskill.org/learn/step/3515))** 是一个 binary operator，如果恰好有一个 operand 是 `1`，它返回 `1`，否则返回 `0`。

          - 所列出的 operators 可以应用于 integer 和 boolean operands。如果两个 operands 都是 integer，将执行 bitwise operations。如果两个 operands 都是 booleans，它们将进行相应的 logical operations（`~` 除外）。

          - 为了看看这些 operators 如何工作，让我们假设有两个 integer numbers：`15` 和 `10`。第一个 number 的 binary representation 是 `1111`，第二个是 `1010`。

          - 
            ~~~
            int first = 15;  // binary format 1111
            int second = 10; // binary format 1010
            
            int bitwiseAnd = first & second; // 1111 & 1010 = 1010, the result is 10
            int bitwiseOr = first | second;  // 1111 | 1010 = 1111, the result is 15
            int bitwiseXor = first ^ second; // 1111 ^ 1010 = 0101, the result is 5
            int bitwiseNot = ~first; // ~ 00000000000000000000000000001111 = 11111111111111111111111111110000, the result is -16
            ~~~
            

          - 既然你已经掌握了原理，我们将在接下来的主题中以及我们的项目中演示如何在实际中应用它们。

        - Bit-shift operators

          - 除了 bitwise operators，Java 还提供了 **bit-shift** operators，可用于将一个 integer number 的 bits 从一个位置移动到另一个位置。

          - 有三个 [bit-shift operators](https://hyperskill.org/learn/step/3515)：

            - `<<` 是一个 signed bit-shift operator，它将 bit pattern 向左 shifts 由 right operand 指定的 distance。它用 zeros 填充空出的位置。

            - `>>` 是一个 signed bit-shift operator，它将 bit pattern 向右 shifts 由 right operand 指定的 distance。它用 sign bit 的 values 填充空出的位置。

            - `>>>` 是一个 unsigned bit-shift operator，它将 bit pattern 向右 shifts 由 right operand 指定的 distance。它与 `>>` 几乎相同，但被 shift 的 values 用 zeros 填充。`>>>` operator 的结果始终为正。

          - 下面的示例说明了如何使用 bit-shift operators 执行**快速的乘法和除法**（乘以二）。

          - 
            ~~~
            int val = 25;   // binary: 0001 1001, decimal: 25
            
            val = val << 1; // binary: 0011 0010, decimal: 50
            val = val << 2; // binary: 1100 1000, decimal: 200
            
            int anotherVal = 14;   // binary: 1110, decimal: 14
            anotherVal = anotherVal >> 1; // binary: 0111, decimal: 7
            
            ~~~
            

          - 如你所见，left-shift operator 的结果等价于乘以二的乘积，而 right-shift operator 的结果等价于除以二的商。总而言之，当我们使用 signed bit-shift operators 时，我们根据 right operand 对 left operand 执行乘以或除以二。

          - 
            ~~~
            int newVal = 25;
            
            newVal = newVal << 1; // 25 * 2^1 = 50
            newVal = newVal << 3; // 50 * 2^3 = 400
            newVal = newVal >> 2; // 400 / 2^2 = 100
            ~~~
            

          - 另一个例子是整数正区间的**中点计算**。

          - 
            ~~~
            int left = 10;
            int right = 20;
            
            int mid = left + right >> 1; // this is 15!
            ~~~
            

          - 当然，这个 magic 产生与 `(left + right) / 2` 相同的结果，但 bit-shift version 通常被认为是一种更快的获得它的方式。Java standard library 中的一些 algorithms 使用这种方法。

          - 与 signed right shift（`>>`）不同，unsigned `>>>` 不考虑 sign bits：相反，它只是将所有 bits 向右 shift，并从左侧用 zeros 填充结果。这意味着对于 negative numbers，结果总是 positive。对于 positive numbers，signed 和 unsigned right shifts 具有相同的结果。

          - 
            ~~~
            int value = -200; // binary: 11111111111111111111111100111000
            int signedShift = value >> 2; // binary: 11111111111111111111111111001110, decimal: -50
            int unsignedShift = value >>> 2; // binary: 00111111111111111111111111001110, decimal: 1073741774
            ~~~
            

        - bitwise 和 bit-shift operations 的 Precedence

          - 与 arithmetic operators 类似，bitwise 和 bit-shift operators 具有所谓的 **[precedence](https://hyperskill.org/learn/step/3515)** ，它决定表达式中执行和分组 operations 的顺序。具有较高 precedence 的 operations 在具有较低 precedence 的 operations 之前执行。在下表中，你将找到我们到目前为止讨论过的所有 operators，按它们的 precedence 降序排列。

          - **Operators**	**Precedence**
            unary	+expr -expr ~ 
            multiplicative	* / %
            additive	+ -
            shift	<< >> >>>
            bitwise AND	&
            bitwise [exclusive OR](https://hyperskill.org/learn/step/3515)	^
            bitwise inclusive OR	|

          - 当 operators 具有相等的 precedence 时，会应用另一条规则。它被称为 associativity，它决定求值应该从左到右执行还是反之。

          -  我们考虑过的所有 operators 都从左到右求值，就像你习惯的那样。

          - 这意味着对于两个表达式 `first | second & third` 和`(first | second) & third`，operations 将以不同的顺序执行，因此结果可能不同。如果你回到上一节中的 `left + right >> 1` 示例，你可以看到在那里我们不必像在 `(left + right) / 2` 表达式中那样使用 brackets，因为 addition 的 precedence 高于所有 bit-shift operations。当你将 [arithmetic operators](https://hyperskill.org/learn/step/3515) 与 bit operations 结合时，请记住这些 priorities。

        - Conclusion

          - 在本主题中，我们学习了如何对 integer numbers 的 bits 执行一些 operations，以及它们如何对应于一些 arithmetic operations。Bitwise operators 根据 logical operations 逐个处理 bits，而 bit-shift ones 允许我们将整个 bit pattern 向左或向右移动。这个理论可能看起来有点复杂，然而，理解基础知识对于在实践中应用它们是必不可少的，正如我们将在后面进一步学习的那样。现在，一些练习肯定会帮助你更熟悉这些新信息！
