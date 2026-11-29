# Arithmetic operations

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Arithmetic operations

        - 在现实生活中，我们经常执行 [arithmetic operations](https://hyperskill.org/learn/step/3519)。它们帮助我们确定一次购买后的找零、计算一个房间的面积、数出队列中的人数，等等。同样的 operations 也被用在程序中。

        - Binary arithmetic operators

          - Java 编程语言提供了用于执行 arithmetic operations 的 operators：

            - addition `+`

            - [subtraction](https://hyperskill.org/learn/step/3519) `-`

            - multiplication `*`

            - division `/`

            - remainder `%`

          - 这些 operators 被称为 binary，是因为它们把两个值作为 operands。

          - 下面的示例打印 **addition**、**subtraction** 和 **multiplication** 的结果。

          - 
            ~~~
            System.out.println(13 + 25); // prints 38
            System.out.println(20 + 70); // prints 90
            
            System.out.println(70 - 30); // prints 40
            System.out.println(30 - 70); // prints -40
            
            System.out.println(21 * 3);  // prints 63
            System.out.println(20 * 10); // prints 200
            ~~~
            

          - `/` operator 返回两个 integer numbers 的 division 的整数部分，任何小数部分都会被丢弃。

          - 
            ~~~
            System.out.println(8 / 3); // prints 2
            System.out.println(41 / 5); // prints 8
            ~~~
            

          - Java 中的 `%` 是 modulus 或 remainder operator。它返回两个 numbers 的 division 的 remainder。注意，当 dividend 小于 divisor 时，quotient 为零，而 remainder 等于 dividend。如果你对 modulo operation 仍然感到不放心，请查看[这个主题](https://hyperskill.org/learn/step/10586)。

          - 
            ~~~
            System.out.println(10 % 3); // prints 1, because 10 divided by 3 leaves a remainder of 1
            System.out.println(12 % 4); // prints 0, because 12 divided by 4 leaves no remainder
            System.out.println(5 % 9); // prints 5, because 5 divided by 9 leaves a remainder of 5
            ~~~
            

        - 编写 complex expressions

          - 这些 operations 可以组合起来，以编写更复杂的 [expressions](https://hyperskill.org/learn/step/3519)：

          - 
            ~~~
            System.out.println(1 + 3 * 4 - 2); // prints 11
            ~~~
            

          - operations 的顺序遵循标准 arithmetic rules。Multiplication 的优先级高于 addition 和 subtraction，因此先计算 `3 * 4` 这个 operation。

          - 为了指定执行顺序，我们可以使用 **parentheses**：

          - 
            ~~~
            System.out.println((1 + 3) * (4 - 2)); // prints 8
            
            ~~~
            

          - 与算术中一样，**parentheses** 可以嵌套。你也可以为了清晰而使用它们。

        - Unary operators

          - 一个 [unary operator](https://hyperskill.org/learn/step/3519) 把单个值作为 operand。

            - **unary plus** operator 表示一个正值。它是一个可选的 operator。

          - 
            ~~~
            System.out.println(+5); // prints 5
            
            ~~~
            

            - **unary minus** operator 对一个 value 或一个 expression 进行 negates。

          - 
            ~~~
            System.out.println(-8);  // prints -8
            System.out.println(-(100 + 4)); // prints -104
            ~~~
            

          - 它们都有比 **multiplication** 和 **division** operators 更高的 [precedence](https://hyperskill.org/learn/step/3519)。

        - 这个 precedence order

          - 所有 [arithmetic operators](https://hyperskill.org/learn/step/3519)（包括 parentheses）存在一个 [](https://introcs.cs.princeton.edu/java/11precedence/)precedence order。下面的列表从最高到最低的 precedence level 排序。

            - parentheses；

            - unary plus/minus；

            - multiplication、division、the remainder；

            - addition、subtraction。
