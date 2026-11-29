# Integer types and operations

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Integer types and operations

        - Java 提供了几个 types，它们 represent integer numbers，包括 positive、negative 和 zero。在实践中，最常用的 types 是 `int` 和 `long`。第一个 type 能存储的 numbers 范围比第二个小，但它通常就足够了（尤其是在本主题中）。你可以对 integer types 的 variables 执行所有 [arithmetic operations](https://hyperskill.org/learn/step/3565)（`+`、`-`、`*`、`/`、`%`）。

        - Integer types：基础

          - 让我们看下面的一些 examples。

          - 
            ~~~
            int two = 2;
            int ten = 10;
            
            int twelve = two + ten; // 12
            int eight = ten - two;  // 8
            int twenty = two * ten; // 20
            int five = ten / two;   // 5
            int zero = ten % two;   // 0, no remainder
            
            int minusTwo = -two; // -2
            
            ~~~
            

          - 这段代码演示了如何将 values assign 给 int variables，以及如何对它们 perform arithmetic operations。

          - 为了提高代码的可读性，可以使用特殊的 underscore character `_` 来分隔一个 number 中的各组 digits。

          - 
            ~~~
            int million = 1_000_000;
            ~~~
            

          - 你也可以 print 一个 `int` [variable](https://hyperskill.org/learn/step/3565) 的 value：

          - 
            ~~~
            int number = 100;
            System.out.println(number); // 100
            ~~~
            

          - 所有 arithmetic operations 也适用于 `long` type。

          - 
            ~~~
            long one = 1L;
            long twentyTwo = 22L; // L or l is a literal for longs
            long bigNumber = 100_000_000_000L;
            
            long result = bigNumber + twentyTwo - one; 
            System.out.println(result); // 100000000021
            ~~~
            

          - 如果一个 number 以字母 `L` 或 `l` 结尾，它就被视为 `long`，否则它就是 `int`。

          - 看下面的 examples：

          - 
            ~~~
            int bigNumber = 5_000_000_000; //won't compile due to the value exceeding the maximum capacity of an int
            ~~~
            

          - 
            ~~~
            long bigNumber = 5_000_000_000L; //compiles successfully
            ~~~
            

          - 我们建议你使用大写字母 `L`，因为小写字母 `l` 与 digit `1` 非常相似。

          - 只有在确实必要时（当你处理大于二十亿的 numbers 时）才使用 `long` numbers。在其他情况下，优先使用 `int` numbers。

        - assignment operator 的形式

          - 假设你想给一个 variable 加上某个 value。你可以这样写：

          - 
            ~~~
            int n = 10;
            n = n + 4; // 14
            ~~~
            

          - [assignment operator](https://hyperskill.org/learn/step/3565) `=` 有几种形式，它们将它和一个 operation 结合起来，以避免重复这个 variable：

          - 
            ~~~
            int n = 10;
            n += 4; // 14
            ~~~
            

          - 如你所见，这种形式看起来更简洁。还有其他几种可能的形式，例如 `*=`、`/=`、`%=`。

        - 从 standard input 读取 numbers

          - 通常，要解决一个问题，你需要从外部世界读取一些 data，处理它，然后输出结果。下面的程序从 standard input 读取两个 numbers，将它们相加，并打印 sum。

          - 
            ~~~
            import java.util.Scanner;
            
            public class Main {
                public static void main(String[] args) {
                    Scanner scanner = new Scanner(System.in);
                    
                    int a = scanner.nextInt();
                    int b = scanner.nextInt();
            
                    int sum = a + b;
            
                    System.out.println(sum);
                }
            }
            
            ~~~
            

          - 这段简单的代码使用 `Scanner` 来读取 data。

          - 如果我们知道输入的 numbers 可能相当大，我们可以读取 `long`s 而不是 `int`s：

          - 
            ~~~
            long a = scanner.nextLong();
            long b = scanner.nextLong();
            
            long sum = a + b;
            ~~~
            

          - 看到了吗？这段代码中不需要再改动任何行。

        - Conclusion

          - 在这个 topic 中，你学习了关于使用 integer types `int` 和 `long` 来 perform 各种 arithmetic operations。现在你已经有足够的知识来编写处理数据的有用程序。你可以使用上面的 template 来解决这个 topic 的 code challenges。在解决问题时，尽量给 variables 起有意义的名字。
