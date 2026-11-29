# Comparing values. Relational operators

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Comparing values. Relational operators

        - [Relational operators](https://hyperskill.org/learn/step/3512) 在 Java 中用于 comparing values。它们有助于 determining relationships between variables，例如 checking if one value is greater than another 或 if two values are equal。这些 operators 对于 making decisions 和 controlling program flow based on specific conditions 是必不可少的。

        - relational operators 的列表

          - Java 提供六个 relational operators 来 compare numbers：

            - `==`（equal to）

            - `!=`（not equal to）

            - `>`（greater than）

            - `>=`（greater than or equal to）

            - `<`（less than）

            - `<=`（less than or equal to）

          - 将 relational operator 应用于其 operands 的结果将是 boolean（`true` 或 `false`），无论 operands 的类型如何。

        - Comparing integer numbers

          - Relational operators 允许你轻松地 compare，除其他事项外，两个 integer numbers。以下是一些示例：

          - 
            ~~~
            int one = 1;
            int two = 2;
            int three = 3;
            int four = 4;
            
            boolean oneIsOne = one == one; // true
            
            boolean res1 = two <= three; // true
            boolean res2 = two != four;  // true
            boolean res3 = two > four;   // false
            boolean res4 = one == three; // false
            ~~~
            

          - Relational operators 可用于混合的 [expressions](https://hyperskill.org/learn/step/3512) 与 [arithmetic operators](https://hyperskill.org/learn/step/3512) 一起使用。在此类 expressions 中，relational operators 的优先级低于 arithmetic operators。

          - 在以下示例中，首先计算两个 sums，然后使用 operator `>` 对它们进行 compared。

          - 
            ~~~
            int number = 1000;
            boolean result = number + 10 > number + 9; // 1010 > 1009 is true
            ~~~
            

          - `result` 是 `true`。

        - 使用 logical operators 连接 relational operations

          - 在 Java 中，你不能编写像 **a \<= b \<= c** 这样的 expression。相反，你应该使用 [logical operators](https://hyperskill.org/learn/step/3512) 如 `||` 和 `&&` 来连接两个 boolean expressions。

          - 以下是一个示例：

          - 
            ~~~
            number > 100 && number < 200; // it means 100 < number < 200 
            ~~~
            

          - 此外，我们可以将 expression 的部分内容写在 parentheses 中以提高可读性：

          - 
            ~~~
            (number > 100) && (number < 200);
            ~~~
            

          - 但此处 parentheses 并非必需，因为 relational operators 的优先级高于 logical operators。

          - 这里有一个更一般的 [variables](https://hyperskill.org/learn/step/3512) 的例子。

          - 
            ~~~
            int number = ...             // it has a value
            int low = 100, high = 200;   // borders
            
            boolean inRange = number > low && number < high;  // joining two expressions using AND.
            ~~~
            

          - 这段代码检查 `number` 的 value 是否属于一个 range。

          - 所以，logical operators 允许你将一串 relational operations 连接成一个 expression。

        - 一个 program 的例子

          - 假设 sports class 里有三个孩子。你想检查他们的 heights 是否按 descending order 排列。下面的 program 读取三个 integer numbers `h1`、`h2` 和 `h3`，然后检查是否 `h1 >= h2` 和 `h2 >= h3`。注意，**h** 表示 **the height of a child**。

          - 
            ~~~
            import java.util.Scanner;
            
            public class CheckDescOrder {
                public static void main(String[] args) {
                    Scanner scanner = new Scanner(System.in);
            
                    int h1 = scanner.nextInt();
                    int h2 = scanner.nextInt();
                    int h3 = scanner.nextInt();
            
                    boolean descOrdered = (h1 >= h2) && (h2 >= h3);
            
                    System.out.println(descOrdered);
                }
            }
            ~~~
            

          - 这里有若干 input-output pairs：

          - **Input 1**

          - 
            ~~~
            185 178 172
            ~~~
            

          - **Output 1**

          - 
            ~~~
            true
            ~~~
            

          - **Input 2**

          - 
            ~~~
            181 184 177
            ~~~
            

          - **Output 2**

          - 
            ~~~
            false
            ~~~
            

          - 可以不使用额外的 variable 来在输出前存储 boolean result：

          - 
            ~~~
            System.out.println((h1 >= h2) && (h2 >= h3));
            ~~~
            

          - 但当你的 condition 相当长时，没有一些解释就很难理解这段代码在做什么。一个名字起得好的 variable 就提供了这样的解释。

        - Conclusion

          - Java 的六个 relational operators `==`、`!=`、`>`、`>=`、`<`、`<=` 是用于 comparing numeric values 的强大工具，结果总是 boolean（`true ` 或 `false`）。它们允许对 integer numbers 进行直接比较，并且可以无缝地集成到与 arithmetic operators 混合的 expressions 中。Java 中的 relational operators 是用于在 Java programs 中创建 conditional logic 和 decision-making processes 的基本工具。
