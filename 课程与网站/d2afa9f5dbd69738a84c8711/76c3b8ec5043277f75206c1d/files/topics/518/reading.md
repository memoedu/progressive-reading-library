# Formatted output

## Computer science

### Programming languages

#### Java

##### Basics

###### Simple programs

###### Formatted output

        - 你已经熟悉用 `System.out.print()` 和 `System.out.println()` 方法向 console 打印 output。但当你需要对 output 进行复杂的 **formatting** 时，这两个方法并不真正有用。在这种情况下，你可以使用两个方法，即 `System.out.printf()` 和 `String.format()`。让我们详细讨论它们，并聚焦于 string 和 number formatting。

        - 介绍 printf() 方法

          - `printf()` 方法通常有两部分。首先，你把想要 format 的 string 作为第一个 attribute 给出。这个 string 本身包含通过 [**format specifiers**](https://hyperskill.org/learn/step/7046) 来 format 它的规则。format specifiers 的一些例子是 `%d`、`%s` 等。在第二部分，你给出 argument list，Java 可以用它按照 format specifiers 来 format 这个 string。

          - 看下面的例子来理解 `printf()` 函数的不同部分。

          - 
            ~~~
            System.out.printf("My Name is %s. I was born in %d", "Mike", 1998);
            ~~~
            

            - 第一部分是 `"My Name is %s. I was born in %d"`，其中 `%s` 和 `%d` 是 format specifiers。

            - 第二部分是 argument list：`"Mike", 1998` 。

        - printf() 的不同 use cases

          - 是时候了解 format-specifiers 的不同 use cases 了。用 code samples 来理解它相当容易。现在让我们试试。

          - 你可以用 `%d` format specifier 显示一个 integer。

          - 
            ~~~
            public static void main(String[] args){
                System.out.printf("Display a Number %d", 15000);
            }
            ~~~
            

          - Java 会用 15000 替换 `%d`。上面代码的 output 是 `Display a Number 15000`。

          - 如果你想要在 output 中显示多个 integers，就使用多个 `%d` specifiers。

          - 
            ~~~
            public static void main(String[] args){
                System.out.printf("The sum of %d and %d is %d", 15, 40, 55);
            }
            ~~~
            

          - Java 会把每个 argument 放到 `%d` 的位置，从左边开始。上面代码的 output 是 `The sum of 15 and 40 is 55`。

          - 如果你想要显示一个 floating-point value，就使用 `%f` specifier。

          - 
            ~~~
            public static void main(String[] args){
                System.out.printf("Display a Number %f", 15.23);
            }
            ~~~
            

          - 与上面的情况类似，Java 会把 15.23 放到 `%f` 的位置。上面的代码将产生以下 output：`Display a Number 15.230000`。虽然它在技术上是正确的，但看起来很难看。你不想要这么多 trailing zeros。你可以用 `printf()` 方法设置这个 number 的 **precision** 。

          - 
            ~~~
            public static void main(String[] args){
                System.out.printf("Display a Number %.2f", 15.23);
            }
            ~~~
            

          - `.2f` 决定在 **decimal** place 之后应出现的 digits 数量是二。上面给出的代码将输出 `Display a Number 15.23`。

          - 类似地，你可以用 `printf()` 方法显示 Characters 和 Strings。看看下面的代码。如果你想要打印一个 character，就使用 `%c`；如果你想要打印一个 String，就使用 `%s`。

          - 
            ~~~
            public static void main(String[] args){
                char abbr = 'H';
                String element = "Hydrogen";
                System.out.printf("%c stands for %s", abbr, element);
            }
            ~~~
            

          - 当这段代码运行时，`abbr` 变量的 value 将替换 `%c`，`element` 变量的 value 将替换 `%s`。上面代码的 output 是 `H stands for Hydrogen`。关于 `printf()` 方法就是这些。让我们继续学习 `String.format()` 方法。

        - String.format() 方法

          - `String` 类中的 `format()` 方法的工作方式非常像 `printf()` 方法。这里的主要区别是它返回一个 string，而不是打印它。让我们看几个例子。

          - 下面的代码用它 format 一个 integer。

          - 
            ~~~
            public static void main(String[] args){
                int age = 22;
                String str = String.format("My age is %d", age);
                System.out.println(str);
            }
            ~~~
            

          - 当你 execute 这段 code 时，Java 会通过将 `My age is` 与 `age` [variable](https://hyperskill.org/learn/step/7046) 的值 concatenating 来创建一个名为 `str` 的 String。然后它会 print `str` 的值。output 是：

          - 
            ~~~
            My age is 22
            ~~~
            

          - 同样地，你也可以 format 其他 data types。请看下面的 code。

          - 
            ~~~
            public static void main(String[] args){
                int age = 22;
                char initial = 'M';
                String surname = "Anderson";
                double height = 1.72;
            
                String details = String.format(
                        "My name is %c. %s.%nMy age is %d.%nMy height is %.2f.",
                        initial, surname, age, height);
                System.out.println(details);
            }
            ~~~
            

          - 你可以看到，在这个 example 中我们使用了四个 data types。Java 会分别将 `%c, %s, %d, %f` 替换为 `initial`、`surname`、`age` 和 `height`。`%n` 是 **newline** character，每次使用时都会 breaks 这一行。我们 code 的 output 是：

          - 
            ~~~
            My name is M. Anderson.
            My age is 22.
            My height is 1.72.
            ~~~
            

          - `String` class 还有一个更新且稍简单的 method `formatted(Object... args)`，你可以用它来代替 static 的 `String.format` method。两者的 method body 相同，因此它们完全可以 interchangeable。下面是它在 program 中的样子：

          - 
            ~~~
            public static void main(String[] args) {
                int age = 22;
                char initial = 'M';
                String surname = "Anderson";
                double height = 1.72;
            
                String details = "My name is %c. %s.%nMy age is %d.%nMy height is %.2f."
                        .formatted(initial, surname, age, height);
            
                System.out.println(details);
            }
            ~~~
            

          - 结果与使用 `String.format` method 时完全相同：

          - 
            ~~~
            My name is M. Anderson.
            My age is 22.
            My height is 1.72.
            ~~~
            

          - 请记住，`formatted` 是一个 [instance method](https://hyperskill.org/learn/step/7046)，而 `String.format` method 是 static 的。你现在不需要关注这个区别；将来你会学习 instance 和 [static methods](https://hyperskill.org/learn/step/7046)。

        - Summary

          - 让我们总结一下在这个 topic 上学到的内容。

          - **Format-Specifier**	**datatype**	**Format printing**	**Formatting a string**
            %d	int, short, byte, long	System.out.printf("Display an Integer %d",15000);	String.format("Display an Integer %d",15000)
            %c	char	System.out.printf("Display a Character %c",'c');	String.format("Display a Character %c",'c')
            %f	double, float	System.out.printf("Display a Floating-point Number %f",123.45);	String.format("Display a Floating-point Number %f",123.45)
            %s	String	System.out.printf("Display a String %s","String");	String.format("Display a String %s","String")

        - Conclusion

          - 当你编写 complex applications 时，用 `+` 符号来 combining strings 和 variables 并不推荐。`printf()` 和 `format()` methods 正是为此而专门创建的。这两个 methods 的工作方式完全相同，除了 `printf() ` method prints 输出，而 `format()` method returns 一个 `String`。在本文中，你已经了解了这两个 functions 的大部分用法。Enjoy it。
