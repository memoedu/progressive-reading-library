# Floating-point types and operations

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Floating-point types and operations

        - 一个 floating point numeral 一般指一种数的 notation，它包含一个 integer part、一个 fractional part 以及它们之间的 separator（例如 0.01 或 3.1415）。这样的数表示 fractions，它们常用于 science、statistics、engineering 以及许多其他领域。

        - Java 有两种 basic types 来表示这样的数：`float` 和 `double`。它们被称为 [**floating-point types**](https://hyperskill.org/learn/step/3517)。事实上，这些 types 无法表示任意的 decimal number，因为它们只支持有限数量的 significant decimal digits（`float` 为 6-7 位，`double` 为 14-16 位）。此外，`double` 能表示的数的范围比 `float` 更广。

        - 在实践中，programmers 大多使用 `double` type，我们建议你在我们的 code challenges 中使用它。但下面所有信息对 `float` type 同样 valid。

        - 声明 variables 并赋值

          - 在程序中，`double` literal 看起来像 `5.2`，其中 dot character 分隔一个数的 integer 和 fractional parts。

          - 下面有几个已初始化的 `double` variables：

          - 
            ~~~
            double zero = 0.0;
            double one = 1.0;
            double negNumber = -1.75;
            double pi = 3.1415;
            
            System.out.println(pi); // 3.1415
            ~~~
            

          - 也可以将一个 integer value 赋给一个 `double` [variable](https://hyperskill.org/learn/step/3517)：

          - 
            ~~~
            double one = 1;
            System.out.println(one); // 1.0
            ~~~
            

          - 如果你想声明并初始化一个 `float` variable，你必须用特殊字母 `f` 标记所赋的值（float literal）：

          - 
            ~~~
            float pi = 3.1415f;
            float negValue = -0.15f;
            System.out.println(pi); // 3.1415 without f
            ~~~
            

          - 这两种 types 都只能存储有限数量的 significant decimal digits：

          - 
            ~~~
            float f = 0.888888888888888888f; // a value with a lot of decimal digits
            System.out.println(f);           // it only prints 0.8888889
            ~~~
            

          - Floating-point types 有一种特定的方式来标记带 mantissa 的值：

          - 
            ~~~
            double eps = 5e-3; // means 5 * 10^(-3) = 0.005
            double n = 0.01e2; // means 0.01 * 10^2 = 1.0
            ~~~
            

        - 算术运算

          - 你可以对 floating-point types 执行所有类型的 [arithmetic operations](https://hyperskill.org/learn/step/3517)。

          - 
            ~~~
            double one = 1.0;
            double number = one + 1.5; // 2.5
            
            double a = 1.75;
            double b = 5.0;
            double c = b - a; // 3.25
            
            double pi = 3.1415;
            double squaredPi = pi * pi; // 9.86902225
            ~~~
            

          - 对于 `double` 和 `float` operands，operator `/` 执行的是 division，而不是 integer division。

          - 
            ~~~
            System.out.println(squaredPi / 2); // 4.934511125
            ~~~
            

          - **Pay attention** 一件初学者常忽略的重要事情：

          - 
            ~~~
            double d1 = 5 / 4; // 1.0
            double d2 = 5.0 / 4; // 1.25
            ~~~
            

          - 在第一种情况下，我们执行 integer division，它产生一个 integer result，然后将该结果赋给 `d1`。在第二种情况下，我们执行 real division，它产生一个 double value，然后将该值赋给 `d2`。

        - 计算过程中的 errors

          - 小心！对 floating-point numbers 的 operations 可能产生不准确的结果：

          - 
            ~~~
            System.out.println(3.3 / 3); // prints 1.0999999999999999
            ~~~
            

          - Errors 可能在 computation 过程中累积。在下面的例子中，我们计算十个 decimals **0.1** 的 sum：

          - 
            ~~~
            double d = 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1;
            System.out.println(d); // it prints 0.9999999999999999
            ~~~
            

          - 这类 errors 之所以发生，是因为 floating point numbers 实际上以 binary form 存储和运算，而且并非所有 real numbers 都能被精确表示（类似地，我们无法用 decimal form 表示 1/3 fraction 的精确值）。在接下来的主题中，我们将了解如何处理这个问题。目前，只需把它考虑在内。

          - 如果你想进一步了解 floating-point numbers，可以阅读[这篇文章](https://introcs.cs.princeton.edu/java/91float/)作为补充。

        - 读取 floating-point numbers

          - 你可以使用一个 `Scanner` 从 standard input 读取两种 floating-point types 的 values。

          - 
            ~~~
            Scanner scanner = new Scanner(System.in);
            
            float f = scanner.nextFloat();
            double d = scanner.nextDouble();
            ~~~
            

          - 如上所述，我们建议你使用 `double` 来解决我们的 programming problems。

          - 作为一个例子，考虑一个计算三角形的 `area` 的 program。为了找到它，这个 program 从 standard input 读取 `base` 和 `height`，然后将它们相乘，并除以 2。注意 base 和 height 是相互 perpendicular 的。

          - 
            ~~~
            import java.util.Scanner;
            
            public class AreaOfTriangle {
                public static void main(String[] args) {
                    Scanner scanner = new Scanner(System.in);
            
                    double base = scanner.nextDouble();
                    double height = scanner.nextDouble();
            
                    double area = (base * height) / 2;
            
                    System.out.println(area);
                }
            }
            ~~~
            

          - 让我们计算一个 base 为 3.3 meters、height 为 4.5 meters 的三角形的 area。

          - **Input 1:**

          - 
            ~~~
            3.3 4.5
            ~~~
            

          - **Output 1:**

          - 
            ~~~
            7.425
            ~~~
            

          - 如你所见，它的 area 是 7.425 square meters！

          - **Keep in mind**，这个 program 的 output 可能有很多 zeros，就像下面的 output 一样，因为一个对 floating-point numbers 的 operation 可能产生 inaccurate results。

          - **Input 2:**

          - 
            ~~~
            2.2 4.01
            ~~~
            

          - **Output 2:**

          - 
            ~~~
            4.4110000000000005
            ~~~
            

          - 对一个 double result 进行 round 或 format 是可能的，但我们不会在本课中这样做。在 coding problems 中，按原样 output 一个 result。

        - decimal separator

          - 如果你在本地解决我们的 coding problems 或尝试重复我们的 examples，你可能会遇到你的计算机具有不同 locale settings 的问题。在这种情况下，**Scanner** 无法读取带有 dot character（**3.1415**）的 floating-point numbers。尝试 input 用 comma separator（**3,1415**）写成的 numbers。

          - 如果你想在不修改本地 settings 的情况下使用 dot character，尝试使用以下 code 来创建一个 scanner：

          - 
            ~~~
            Scanner scanner = new Scanner(System.in).useLocale(Locale.US);
            ~~~
            

          - 在我们的 forms 中提交你的 solutions 时，你不需要更改任何东西。
