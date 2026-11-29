# Declaring methods

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Declaring methods

        - [Built-in methods](https://hyperskill.org/learn/step/10982) 在你管理 routine tasks 时是 a real deal。不过，它们不是 a cure-all solution，因为不可能为每个 specific task 都提供一个 standard method。例如，你可能需要将 dollars 转换为 euros、统计你的 monthly spending，甚至多次计算你鹦鹉的 daily portion of seeds。这时你就创建自己的 method，以避免重复大量代码！

        - 与 built-in methods 相对，**user-defined** methods 由 programmer 创建。为 specific purpose 创建一个 customized subprogram 是常见做法。

        - 但如何创建它呢？让我们弄明白。

        - The syntax of a method

          - 从技术上说，a method 只是 code 中带有几个 components 的 structured part。让我们仔细看看一个计算鹦鹉 daily portion of seeds 的 method：

          - ![](../../media/b916e5da5e91bfe9f735567ef4c68450e6ebfd817258ba883a00a984d071cff9.png)

          - A method 包含 a **set of modifiers**、a **type of the return value**、a **name**、 a list of **parameters**，位于 [parentheses](https://hyperskill.org/learn/step/10982) `()` 中，以及 curly brackets `{}` 中的 a **body**。The combination of the name of the method and the list of its parameters 被称为 method **signature**。在我们的例子中，signature 是 `countSeeds(int, int)`。

          - 有些 methods 还有 a list of exceptions —— 它们定义 method 在程序出错时的 behavior。如果在 method 的 execution 期间抛出了它的某个 exception，该 exception 会在 method 之外被处理。目前，我们只考虑没有 exceptions 的 simple methods。

          - 让我们专注于从零编写 simple methods 所需的主要 components。

        - Name of the method

          - 每个 method 都有一个 name，用于调用它。通常，它反映 method 做什么——prints、finds、calculates，并为你提供一些 information。

          - The Java compiler 要求 method name 是 [**legal identifier**](https://hyperskill.org/learn/step/10982)。legal identifiers 的规则如下：

            - identifiers are case-sensitive；

            - an identifier 可以包含 Unicode letters、digits、underscore `_` 或 currency characters，例如 `$`；

            - an identifier 不能以 digit 开头；

            - identifiers 不能是 keyword。

          - 此外，还有一条 naming convention 限制可能的 method names。它是可选的，但为 developers 所期望。按照 convention，a one-word name 应为小写的 verb：`sum`、`multiply` 或 `round`。相反，诸如 `recorded`、`students` 或 `highest` 这样的 names 不符合该 convention。

          - 如果 a method 有 multi-word name，第二个及后续 words 的首字母应大写：`getValue`、`calculateNumberOfOranges` 或 `findLetter`。

        - Modifiers

          - The first words 是所谓的 modifiers。Java 中有两类 modifiers：[**access modifiers**](https://hyperskill.org/learn/step/10982) 和 **non-access modifiers**。

          - Access modifiers 定义 method 的 visibility。目前，我们使用 `public` access modifier，这意味着从任何地方 invoking 该 method 都没有限制。

          - Non-access modifiers 向 JVM 提供关于 methods 的 behavior 的信息。modifier `static` 意味着这个 method 属于这个 class，并且无需创建任何 object 就可以访问它。这种 method 被称为 [**static method**](https://hyperskill.org/learn/step/10982)。

          - 如果这个 method 在没有 `static` modifier 的情况下被声明，就意味着这个 method 只能通过这个 class 的 object 或 instance 来 invoked。这样的 methods 被称为 [**instance methods**](https://hyperskill.org/learn/step/10982)。

          - 请记住，对于 modifiers 有一个推荐的顺序，你可以在 [Java Language Specification](https://docs.oracle.com/en/java/javase/20/docs/api/java.compiler/javax/lang/model/element/Modifier.html) 的 **Enum Constant Details** 部分找到它。在我们的情况下，它是 `public static`。

        - Method parameters

          - 在 method name 之后的括号中，我们定义 parameters 的 type、number 和 order。这反映了当这个 method 被 invoked 时，它们将如何被 passed 给它。看看这些 signatures：

          - 
            ~~~
            convertEurosToDollars(double dlrRate, long eur);
            
            countMonthlySpendings(long food, long rent, long fun); 
            
            replace(char a, char b);
            
            ~~~
            

          - 如你所知，也有一些 methods 没有 values 被 passed 给它们。这些 methods 被称为 *non-parameterized*。

        - Body and return statement

          - 在一个 method 完成它的 execution 并退出之前，它 returns 一个被称为 [**return value**](https://hyperskill.org/learn/step/10982)。你的 method execution 的结果可以是 primitive types 的 value，如 `int`、`float`、`double`、`boolean`，也可以是 reference types 的 value，如 `String`。看看我们的 `countSeeds` method，它的 return type 是 `int`：

          - 
            ~~~
            public static int countSeeds(int parrotWeight, int parrotAge) {
                return parrotWeight / 5 + parrotAge; // it returns an int
            }
            ~~~
            

          - 你在 curly brackets 内看到的内容被称为这个 method 的 **body**。body 保存着我们想通过我们的 method 实现的 logic：一组 statements，用来对 passed values 执行以得到 result。我们的 method `countSeeds` 接收两个提供的 values，执行某些 calculations，并在一个 [**return statement**](https://hyperskill.org/learn/step/10982) 内 returns 这个 result。

          - Methods 不一定必须 return 一个 value。如果我们希望一个 method 不 return 一个 value，而只执行 operations，那么 keyword `void` 被用作 return type。看看 `printSeedsCount` method：

          - 
            ~~~
            // the following method just prints the line, so it returns no value
            public static void printSeedsCount(int seeds) {
                System.out.println("Give your parrot " + seeds + "g of seeds per day");
            }
            ~~~
            

          - 当这个 method 被 called 时，它打印出带有关于喂养 parrot 的建议的那一行，并且不允许我们保留一个 value。注意，这里没有 return statement。

          - 尽管 return type 为 `void` 的 methods return 不了任何东西，你仍然可以使用 `return` 这个词来 exit 这个 method。通常，这适用于带有 conditions 的 methods。看看：

          - 
            ~~~
            public static void isPositive(int num) {
            	if (num > 0) {
            		System.out.println("the number is positive");
            	} else {
            		return;
            	}
            }
            
            ~~~
            

          - 请记住，如果你试图从一个 return type 为 **void** 的 method 中 return 一个 value，将会抛出一个 compile error。

        - 当我们 invoke 一个 method 时会发生什么

          - 当 invoke 一个 method 时，我们可以把 returned value 写入某个 variable、打印出来，或者把它 pass 给另一个 method。这就是它在一个 program 中的样子：

          - 
            ~~~
            public class Main {
                public static int countSeeds(int parrotWeight, int parrotAge) {
                    return parrotWeight / 5 + parrotAge; // it returns an int
                }
            
                public static void printSeedsCount(int seeds) {
                    System.out.println("Give your parrot " + seeds + "g of seeds per day");
                }
            
                public static void main(String[] args) {
                    int myParrotWeight = 100;
                    int myParrotAge = 3;
            
                    /**
                     * Now myParrotPortion equals 23
                     * because our method countSeeds, as described above, 
                     * calculates parrotWeight / 5 + parrotAge
                     */ 
                    int myParrotPortion = countSeeds(myParrotWeight, myParrotAge);
                    printSeedsCount(myParrotPortion);
                }
            }
            ~~~
            

          - 如果我们执行上面的 program，output 将如下所示：

          - 
            ~~~
            Give your parrot 23g of seeds per day
            ~~~
            

          - 还有另一件重要的事情要记住。当你把一个 [variable](https://hyperskill.org/learn/step/10982) 的 [primitive type](https://hyperskill.org/learn/step/10982) pass 给一个 method 时，会创建这个 variable 的一个具有相同 value 的 copy。在一个 method 内部，只有这个 copy 被处理。对这个 copy 的任何 changes 都不会影响被 passed 的那个 variable。

          - 看看：

          - 
            ~~~
            public class Main {
                public static int countSeeds(int parrotWeight, int parrotAge) {
                    return parrotWeight / 5 + parrotAge; // it returns an int
                }
            
                public static void printSeedsCount(int seeds) {
                    System.out.println("Give your parrot " + seeds + "g of seeds per day");
                }
            
                /**
                 * The method increases the portion of seeds by 50 
                 * and prints the resulting value
                 */ 
                public static void addSeeds(int portion) {
                    portion += 50;
                    System.out.println("The increased portion is " + portion); 
                }
            
                public static void main(String[] args) {
                    int myParrotWeight = 100;
                    int myParrotAge = 3;
            
                    int myParrotPortion = countSeeds(myParrotWeight, myParrotAge);
                    addSeeds(myParrotPortion); // try to change portion 
                    // now let's print a portion
                    printSeedsCount(myParrotPortion);
                    // 100, because the method didn't change portion, only its copy
                }
            }
            ~~~
            

          - output 将看起来像：

          - 
            ~~~
            The increased portion is 73
            Give your parrot 23g of seeds per day
            ~~~
            

          - 尽管 `addSeeds` method 改变了 passed argument，但它发生在另一个具有自己 value 的 variable 上，使原来的 `portion` variable 的 value 保持不变。

          - Impressive！你已经学到了很多关于 declaring methods 的内容，并且正在朝着你的目标取得很大进步。继续你的学习，建立一个 projects 的 portfolio，并离一张反映你的 dedication 和 achievements 的 certificate 更近一步。

        - Conclusion

          - 如你所见，一个 method 是一个 code 块，它包含一组 modifiers、一个 return type、一个 name、一个它的 parameters 的 list，以及一个 body。一个 method 可以 return 一个 value，也可以 return nothing，这由 `void` keyword 表示。

          - 如果你了解 methods 的 syntax，你就可以创建自己的 methods 并根据你的 needs 调整它们。这种 practice 会让你的 code 更加 structured 和 reusable。
