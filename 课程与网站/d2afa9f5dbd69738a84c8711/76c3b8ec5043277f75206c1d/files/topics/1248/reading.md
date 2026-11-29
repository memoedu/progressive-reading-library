# Coding style conventions

## Computer science

### Programming languages

#### Java

##### Code organization

###### Code style

###### Coding style conventions

        - 当你从简单的 single-line programs 转向更复杂的程序时，会遇到一个问题：如何写出 clean 且 easy to read 的 code？这比一开始看起来要棘手，而且这相当重要：在现实生活中，programming 是一个涉及许多一起工作的人的过程。事实上，你花在 reading code 上的时间往往比 writing it 更多。即使你独自工作、写一个“for yourself”的 program，过一段时间后，如果它写得不好，你可能也会难以理解自己的 program。

        - 这就是为什么你需要遵循关于 programming style 的常见 best practices。这样，其他 programmers 和你自己都能轻松地 read 你的 code。Writing good code 可能帮助你获得第一份工作，并给同事留下好印象。

        - Good coding style 就像正确的标点：没有它你也能应付，但它确实让东西更容易读。– The Tidyverse Style Guide by Hadley Wickham

        - Java Conventions

          - 关于如何为某种特定 language 写 code 的建议列表通常被称为 **coding style guide** 或 **style conventions**。这些 conventions 帮助 developers standardize 并支持 well-readable code。它们更像是 recommendations 而非 strict rules，但通过遵循它们，programmer 能创建 clean 且 consistent 的 code，这样其他 developers 会乐意与之合作。

          - 在大多数情况下，公司和 individual developers 不会创建自己的 style conventions。有两套全世界通用的、被普遍接受的 Java conventions：

            - [Oracle Code Conventions](https://www.oracle.com/technetwork/java/codeconventions-150003.pdf)

            - [Google Style Guide](https://google.github.io/styleguide/javaguide.html)

          - 有时它们可能被某个特定公司修改或扩展以满足其需求。

          - 在我们所有的 code examples 和 exercises 中，我们将遵循 [Oracle Code Conventions](https://www.oracle.com/technetwork/java/codeconventions-150003.pdf)，并且我们敦促你在这里学习时也这样做。完成课程后，你可以遵循任何你想要的 conventions。实际上，遵循哪一套并不重要，重点是让你的 code 保持一致。

          - 没有必要一次性学会所有 conventions：只需记得在学习一些新的 syntactic concepts 后不时打开它们看看。我们会在课程中需要时提供相关信息。

          - 现在让我们看看根据 [Oracle Code Conventions](https://www.oracle.com/technetwork/java/codeconventions-150003.pdf) 的一些最基本的 Java conventions。

        - 空格的数量

          - 第一条 convention 是在整个 program code 中使用 4 spaces 作为 indentation 的单位。你之前已经见过我们的 code examples，你可能注意到我们在那里使用了这个值。

          - Good:

          - 
            ~~~
            public class NumberOfSpacesExample {
            
                public static void main(String[] args) {
                    System.out.println("Hi!");
                    System.out.println("I'm a Java program.");
                }
            }
            ~~~
            

          - Very bad:

          - 
            ~~~
            public class NumberOfSpacesExample {
            
               public static void main(String[] args) {
                     System.out.println("Hi!");
            System.out.println("I'm a Java program.");
             }
              }
            ~~~
            

          - 如你所见，第二个 code example——其 indentation 不规则——看起来很难看，阅读起来需要费些力气。

          - 有时会用 tabulation 来创建 indentation。然而，在某些 IDEs 中，`tab` 可能对应 8 spaces 而不是 4，这就是为什么我们建议你在本课程中坚持使用 spaces。

        - curly braces 的位置

          - 不久前，developers 曾就 C-like programming languages 中 opening 和 closing [curly braces](https://hyperskill.org/learn/step/12411) 放在哪里争论不休。下一条 convention 描述了在 Java 中该怎么做：

            - 把 **opening curly brace** 放在 block 开始处的 **end of the line**。

            - 把 **closing curly brace** 放在 **beginning of the next line**。

          - 下面有两个 examples 说明了这些 rules。

          - Good：

          - 
            ~~~
            public class NumberOfSpacesExample {
            
                public static void main(String[] args) {
                    System.out.println("Hi!");
                    System.out.println("I'm a Java program.");
                }
            }
            ~~~
            

          - 不算太糟，但不是 Java-way：

          - 
            ~~~
            public class NumberOfSpacesExample 
            {
                public static void main(String[] args) 
                {
                    System.out.println("Hi!");
                    System.out.println("I'm a Java program.");
                }
            }
            ~~~
            

          - 这里，第二个 code example 看起来并不丑，但它只是不是 Java 中通常的做法。大多数 common conventions 都遵循第一个 example。

        - 避免 extra spaces

          - 有时你可能会添加一些 spaces，即使你并不真正需要它们。这会降低你 code 的 readability。

            - **在 parentheses 内避免 extra spaces。**

          - Good：

          - 
            ~~~
            System.out.println("Hello!");
            
            ~~~
            

          - Bad：

          - 
            ~~~
            System.out.println( "Hello!" );
            
            ~~~
            

            - **在 open parenthesis 前避免一个 extra space。**

          - Good：

          - 
            ~~~
            System.out.println("OK");
            
            ~~~
            

          - Bad：

          - 
            ~~~
            System.out.println ("Shifted braces");
            
            ~~~
            

            - **在 semicolon 前避免 extra spaces：**

          - Good：

          - 
            ~~~
            System.out.println("No extra spaces");
            ~~~
            

          - Bad：

          - 
            ~~~
            System.out.println("It has an extra space") ;
            ~~~
            

        - 一行的 length

          - 最后一条 recommendation 涉及一行的 maximum length。[Oracle Code Conventions](https://www.oracle.com/technetwork/java/codeconventions-150003.pdf) 建议避免超过 80 characters 的行。许多 developers 认为这一 restriction 已经过时，因为现代 monitors 可以轻松显示更长的行，而另一些人则会继续遵循这条 rule，例如在使用 laptops 时它很方便。

          - 我们置身于这场 dispute 之外，在课程中将使用 80 characters，以避免我们的 examples 和 web code editor 中出现 scrollbars。我们建议你在这里学习时也这样做，但请记住，在你开始从事真实项目或在别处学习之后，你可以违反这一 limitation。

          - 其他常见的 limit values 是 100、120，有时甚至是 140 个 characters。

          - 当你开始编写更复杂的 code 时，你将有机会使用真实的 JetBrains tools，就像专业 developers 一样。这些 tools 提供许多智能功能，包括 [code review](https://hyperskill.org/learn/step/12411) 和 AI-powered assistance。我们已经集成了这些 tools，以确保流畅的体验，帮助你遵循最佳 coding practices 和 style conventions。

        - Conclusion

          - Style guides 提供 conventions，帮助创建 well-readable 且 consistent 的 code。对于 Java，两个最流行的是 Oracle Code Conventions 和 Google style guide。它们的主要目标之一是为 developers 提供一种有效的方式，以便在 code 上协同工作。因此，严格遵循某个现有 style guide 并不如在整个 project 内保持 consistent 那么重要。之后，你将学到许多关于 Java 的知识，并成为一名熟练的 programmer，但维护 code style 将始终很重要。不过别担心：你不需要一次性学会所有 conventions。在接下来的所有主题中，我们将遵循 Oracle Code Conventions，并鼓励你与我们一起这样做！
