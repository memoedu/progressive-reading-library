# Reading user input with Scanner

## Computer science

### Programming languages

#### Java

##### Basics

###### Simple programs

###### Reading user input with Scanner

        - 这个 **standard input** 是一个进入 program 的 data stream，并由 operating system 支持。默认情况下，standard input 从 keyboard input 获取 data，但它可以从一个 file 被 redirected。

        - 并非每个 program 都需要使用 standard input，但你在这里会频繁使用它，以帮助掌握你的 programming skills！解决 programming problems 的典型方法是：

          - 从 standard input（System.in）Read data；

          - Process data 以获得一个 result；

          - 将 result Output 到 [standard output](https://hyperskill.org/learn/step/9055)（System.out）。

        - 这种 code challenge 可以很容易地用不同的 input data formats 来测试，所以我们会经常使用它们。

        - 用 scanner Reading data

          - 从 standard input 获取 data 的最简单方法是使用 standard class `Scanner`。它允许一个 program 从 standard input 读取各种类型的 values，比如 strings 或 numbers。在本主题中，我们考虑从 input 读取 data。

          - 要使用这个 class，你应该在文件的顶部添加以下 import statement，连同 [source code](https://hyperskill.org/learn/step/9055)。

          - 
            ~~~
            import java.util.Scanner;
            ~~~
            

          - 在 Java 中，`import` [statement](https://hyperskill.org/learn/step/9055) 用于将 external classes 和 packages 引入你的 program，简化这些 classes 的使用，并避免每次都需要使用它们的 fully qualified names。通过 import 一个 class 或 package，你使它可在你的 code 中使用，这增强了 readability 和 maintainability。

          - 在 import 之后，添加一个具有此 construction 的 class：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    Scanner sc = new Scanner(System.in);
            
                    sc.close();
                }
            }
            ~~~
            

          - 在 `main` method 中，我们设置 `Scanner` class，并告诉它从 keyboard 监听 answers（keyboard 由 `System.in` 表示）。所以，每当你想获取 input 时，你都在用它来读取某人输入的内容。目前你需要这一行完全保持原样。

          - 注意，你应该在使用后 close 它。当你在 Java 中使用一个 `Scanner` 时，就像打开一个 notebook 来记笔记或从中读取。当你用完这个 notebook 后，你 close 它以保持整洁，并确保它被妥善收好。用 `scanner.close()` 来 Closing 这个 `Scanner` 就像合上那个 notebook。它告诉你的 program 你已经用完这个 `Scanner`，因此它可以清理并释放它正在使用的任何 resources。这有助于保持井然有序，并避免以后出现问题。

        - Reading string values

          - `Scanner` class 提供了各种读取 inputs 的方式。如果你的 input 是一个 integer number 或一个 single word，你可以使用 `next()` method。例如，以下 code snippet 读取用户的 name 并打印一条 *hello* message：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    Scanner sc = new Scanner(System.in);
                    String name = sc.next();
            
                    System.out.println("Hello, " + name + "!");
            
                    sc.close();
                }
            }
            ~~~
            

          - 例如，如果用户输入他们的 name 为 James，program 的 output 将是：

          - 
            ~~~
            Hello, James!
            ~~~
            

          - 如果你输入一个像 123 这样的 integer number 作为用户的 input，program 将 output 这个 number。记住，`next()` method 会将 123 或某个其他 integer number 存储为一个 string，即使我们知道这个 string 表示一个 number。

          - 
            ~~~
            Hello, 123!
            ~~~
            

          - 现在，如果用户输入一个像 Erich Maria 这样的 compound name 呢？program 将只 output 第一个 word：

          - 
            ~~~
            Hello, Erich!
            ~~~
            

          - 在这种情况下，你需要再次 invoke `next()` method：

          - 
            ~~~
            public class Main {
                public static void main(String[] args) {
                    Scanner sc = new Scanner(System.in);
                    String firstName = sc.next(); // "Erich"
                    String lastName = sc.next(); // "Maria"
            
                    System.out.println("Hello, " + firstName + " " + lastName  + "!");
            
                    sc.close();
                }
            }
            ~~~
            

          - 然而，使用另一个 method，即 `nextLine()` method，会更高效，它读取并 output 整行：

          - 
            ~~~
            Hello, Erich Maria!
            ~~~
            

          - 你可能会注意到，`next()` method 只读取单个 word，并排除任何 whitespace。另一方面，`nextLine()` method 包含它遇到的所有 space characters。

          - 注意，在 Java 中，**whitespace** 不仅包含 space character，还包含打印时显示为空的一切内容：tab、newline character 以及其他 non-printing characters。

          - 在本文中，我们将讨论 space 和 newline characters：本质上，当我们按 Enter 并开始新的一行时，就会创建一个相应的 character。术语 "whitespace" 指的是这两者中的任意一个。对于我们一直称为 "word" 的东西，更准确的术语是 [**token**](https://hyperskill.org/learn/step/9055)，它可以被描述为被 whitespace 包围的一段文本。因此我们可以说，`next()` method 定位并返回下一个 token，而 `nextLine()` 读取所有数据直到当前行的末尾。

        - 读取其他 data types

          - 在上一段中，你学习了如何读取 string values。即使你输入一个数字，`next()` 和 `nextLine()` 都会把它作为 string 读取。但如果你需要输入其他 types 呢？为此，Java 为我们提供了 `next()` 的替代方法：

          - 
            ~~~
            class Main {
                public static void main(String[] args) {
                    Scanner sc = new Scanner(System.in);
                    int a = sc.nextInt();
                    double b = sc.nextDouble();
                    boolean c = sc.nextBoolean();
            
                    sc.close();
                }
            }
            ~~~
            

          - 这些方法中的每一个都类似于 `next()`，但它们不是把输入作为 string 读取，而是把输入作为其对应的 [data types](https://hyperskill.org/learn/step/9055) 来 scan。因此，虽然 `next()` 总是返回一个 string，但这些 methods 直接给你所需的具体 type of value，使得处理 numerical 和 boolean data 更加容易。

        - 读取 multiline input

          - 读取 multiline input 可能有点复杂；你需要考虑 cursor's position 以及 reading methods 的行为。

          - 让我们用一个例子来探究这一点：

          - 
            ~~~
            |This is a simple
            
            multiline input,
            
            that is being read
            
            ~~~
            

          - **|** 表示读取输入之前 cursor's position。

          - 如果我们调用 `next()` method，程序将读取输入直到 whitespace：

          - 
            ~~~
            This| is a simple
            
            multiline input,
            
            that is being read
            
            ~~~
            

          - 调用 `nextLine()` method 之后，程序从 whitespace 开始读取剩余的行。如果你的输入中存在这样的一行，`nextLine()` 会把 cursor 放在新行的开头：

          - 
            ~~~
            This is a simple
            
            |multiline input,
            
            that is being read
            
            ~~~
            

          - 接下来，让我们调用 `next()` method 两次。第一个输入由 cursor 的位置表示，它正好在 word 之后、whitespace 之前：

          - 
            ~~~
            This is a simple
            
            multiline| input,
            
            that is being read
            
            ~~~
            

          - 我们现在再次调用 `next()` method。程序输出该行中的第二个 word，*without* 任何 whitespace。space characters 的数量无关紧要，因为 `next()` method 会跳过 whitespace，直到找到下一个 token。

          - 如你将看到的，cursor's position 保持在当前行，正好在 new line 之前、comma 之后：

          - 
            ~~~
            This is a simple
            
            multiline input,|
            
            that is being read
            
            ~~~
            

          - 关于 `nextLine()` method 有一个棘手之处，它也展示了 `next()` 和 `nextLine()` methods 之间的一个主要区别。如你已经知道的，程序将从 cursor's position 读取输入直到 new line（同样，如果你的输入中存在这样的一行）。在这个例子中，cursor 被放在 new line 之前。这意味着 `nextLine()` method 将返回一个空行（""），并把 cursor 放在新行的开头。

          - 
            ~~~
            This is a simple
            
            multiline input,
            
            |that is being read
            ~~~
            

          - 总结一下，让我们看看整个 code，并考虑我们刚刚读取了哪些 variables：

          - 
            ~~~
            import java.util.Scanner; 
            
            public class Main {
                public static void main(String[] args) {
                    Scanner sc = new Scanner(System.in);  
            
                    String word1 = sc.next(); // "This"
                    String line1 = sc.nextLine(); // " is a simple" 
                    String word2 = sc.next(); // "multiline"
                    String word3 = sc.next(); // "input,"
                    String line2 = sc.nextLine(); // "" 
            
                    sc.close();
                }
            }
            ~~~
            

          - 这个例子可能看起来有点人为，但它应该能帮助你理解这两个 methods 之间的区别——记住，通常 variables 有更具表达力的名称。

        - Scanner 中的 Character Encoding

          - 从 Java 18 开始，`Scanner` 和其他 Java APIs 使用的 default character encoding 是 `UTF-8`。

          - Previously，Java relied on 平台的 default charset，它 varied 取决于 system locale 和 operating system（例如，Windows 可能 use `Cp1252`，Linux 可能 use `UTF-8`，等等）。

          - 这种 inconsistency 经常 led to subtle bugs，尤其是在 handling special characters、accented letters 或 non-Latin alphabets 时。

          - 从 Java 18 起，你可以 safely assume，依赖 default charset 的 input/output operations 会 use `UTF-8` —— 它是 consistent、predictable 的，并且 supports Unicode standard 中的所有 characters。

          - 如果你通过 Scanner reading input，尤其是从 redirected files 或处理 multilingual input 时，`UTF-8` ensures，像 `é`、`ö` 或 `你好` 这样的 characters 在所有平台上都能被 correctly read and interpreted。

          - 请记住，运行在较旧 Java 版本（18 之前）上的 programs 可能根据 environment 而 behave differently。

        - Conclusion

          - 你可以用专门的 `Scanner` class 从 standard input read data。`next()` 和 `nextLine()` methods 帮助你 read strings。两者都用于 gathering input，但它们的 act 不同。`next()` method reads input 直到下一个 whitespace，而 `nextLine()` method reads input 到行尾。

          - 我们建议在解决 programming challenges 时使用 `Scanner` class——它是从 standard input 获取 values 的最简单方式之一。
