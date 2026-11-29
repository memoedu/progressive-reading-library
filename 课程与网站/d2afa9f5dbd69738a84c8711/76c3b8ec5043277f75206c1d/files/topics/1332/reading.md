# Custom annotations and types of annotations

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Annotations

###### Custom annotations and types of annotations

            - Java annotations 向 [source code](https://hyperskill.org/learn/step/12806) 提供 meta information。你很可能已经见过并使用过其中一些——比如 `@Override` 就是一个。
              还有许多其他 predefined annotations，但有时它们并不够用。这里我们将看看如何创建你自己的 annotation 以及如何处理它。

            - 定义一个 new annotation

              - Custom annotations 必须在 `@interface` files 中定义。让我们创建一个特殊的 annotation，它表示 class 或 method description 及其 author 和 version number。首先，我们定义 `@interface`：

              - 
                ~~~
                public @interface Description {}
                ~~~
                

              - 然后在这个 class 中有几样东西可以被指定。

            - Retention policies

              - 第一个是 annotation **Retention**。它指定你的 annotation 将在哪个 level 被应用。它通过在你的 custom annotation class 上的 `@Retention` annotation 来指定，如下面的 snippet 所示：

              - 
                ~~~
                @Retention(RetentionPolicy.RUNTIME)
                public @interface Description {}
                ~~~
                

              - Java 中有 3 个可用的 retention types：

              - **SOURCE**
                这些 annotations 在 compilation process 期间被 compiler 使用。例如，`@Override` annotation 具有这种类型的 retention：

              - 
                ~~~
                @Retention(RetentionPolicy.SOURCE)
                public @interface Override { }
                ~~~
                

              - **CLASS**
                它是 default retention。这些 annotations 在 compilation 时被记录在 class file 中，但随后在 run time 期间不可用。它基本上用于执行 byte code modifications。它可用于 code obfuscation 或 code generation libraries（例如 Lombok）。例如，`@NotNull` annotation 具有这种类型的 retention：

              - 
                ~~~
                @Retention(RetentionPolicy.CLASS)
                public @interface NotNull { }
                ~~~
                

              - **RUNTIME**
                Runtime annotations 也被记录在 class file 中，然后它们可以在 run time 被读取。`@Deprecated` annotation 和 `@Retention` 本身具有 runtime [retention policy](https://hyperskill.org/learn/step/12806)。这一个通常用于 custom annotations，因为它是唯一可以在 program execution 期间被手动处理的 policy。

              - 我们的 custom `@Description` annotation 也将具有它（检查 construction）：

              - 
                ~~~
                @Retention(RetentionPolicy.RUNTIME)
                public @interface Description {}
                ~~~
                

            - Target types

              - `@Target` 告诉 annotation 可以放在哪里：methods、packages、annotations 本身等。你可以查看表格来找出所有可用的 values。如果你不设置它的 value，该 annotation 将适用于所有 elements。

              - 对于我们的 annotation，我们将使用 **METHOD** value：

              - 
                ~~~
                @Retention(RetentionPolicy.RUNTIME)
                @Target(ElementType.METHOD)
                public @interface Description {}
                ~~~
                

              - 下表显示了所有可用的 target types。

              - $$\begin{array}{|l|l|}\hline
                \text{} & \text{ } \\ \hline
                \text{\texttt{ElementType.ANNOTATION\_TYPE}} & \text{Annotations} \\ \hline
                \text{\texttt{ElementType.CONSTRUCTOR}} & \text{Constructors} \\ \hline
                \text{\texttt{ElementType.FIELD}} & \text{Fields} \\ \hline
                \text{\texttt{ElementType.LOCAL\_VARIABLE}} & \text{Local variables} \\ \hline
                \text{\texttt{ElementType.METHOD}} & \text{Methods} \\ \hline
                \text{\texttt{ElementType.MODULE}} & \text{Modules} \\ \hline
                \text{\texttt{ElementType.PACKAGE}} & \text{Packages} \\ \hline
                \text{\texttt{ElementType.PARAMETER}} & \text{Parameters} \\ \hline
                \text{\texttt{ElementType.RECORD\_COMPONENT}} & \text{Record components} \\ \hline
                \text{\texttt{ElementType.TYPE}} & \text{Class、interface、enum、record 或 annotation} \\ \hline
                \text{\texttt{ElementType.TYPE\_PARAMETER}} & \text{Type parameter}\text{ }\text{declaration} \\ \hline
                \text{\texttt{ElementType.TYPE\_USE}} & \text{Use of a type} \\ \hline
                \end{array}$$
                表格链接 1：[Type parameter](https://hyperskill.org/learn/step/12806)
                表格链接 2：[declaration](https://hyperskill.org/learn/step/12806)

            - Annotations parameters

              - 让我们给我们的 annotation 添加一些 parameters，这些 parameters 应当指定我们 description 的不同部分。这些 parameters 对 type 有限制：

                - primitives；

                - `String`;

                - `Class`;

                - `Enum`;

                - annotation；

                - 这些 types 的 array。

              - 注意，[default value](https://hyperskill.org/learn/step/12806) 不能为 null。现在我们可以定义我们的 `@Description` annotation parameters：

                - method 本身的 description；

                - author name；

                - version number。

              - 
                ~~~
                @Retention(RetentionPolicy.RUNTIME)
                @Target(ElementType.METHOD)
                public @interface Description {
                    String author();
                    String description();
                    int version() default 0;
                }
                ~~~
                

            - Additional meta-annotations

              - 这个 annotation 可以被标记为 `@Repeatable`，然后它就可以在同一个地方被多次使用。你应当提供一个 container class name：这个 class 带有一个收集 repeatable annotations 的 array：

              - 
                ~~~
                @Retention(RetentionPolicy.RUNTIME)
                @Target(ElementType.METHOD)
                public @interface Descriptions {
                    Description[] value();
                }
                
                @Retention(RetentionPolicy.RUNTIME)
                @Target(ElementType.METHOD)
                @Repeatable(Descriptions.class)
                public @interface Description {...}
                ~~~
                

              - 现在这个 annotation 可以被应用不止一次：

              - 
                ~~~
                @Description(author = "John Doe", description = "first description")
                @Description(author = "Richard Roe", description = "second description")
                public void testMethod() {
                ~~~
                

              - `@Documented` 不接受 parameters，并在 Javadoc documentation 中包含一个 annotation。

              - 如果这个 annotation 被标记为 `@Inherited`，那么它将被应用到被标注类的所有 subclasses。

            - Processing annotations

              - 现在当我们已经定义了自定义的 `@Description` annotation，我们还应该描述它的 processing。我们希望它把 method description、author name 和 version number 写到 console。

              - 我们将编写一个特殊的类来处理这个 annotation，并构造要打印 method 的 message。由于我们把它做成了 `@Repeatable`，我们需要先 retrieve container annotation `@Descriptions`，然后 iterate 它的 `@Description` annotations：

              - 
                ~~~
                public class DescriptionProcessor {
                
                    public void printDescription(Object o) {
                        // Get processing object class
                        Class<?> processingClass = o.getClass();
                        for (Method m : processingClass.getDeclaredMethods()) {
                            // Check if method has container @Descriptions annotation
                            if (m.isAnnotationPresent(Descriptions.class)) {
                                // Get container annotation
                                Descriptions descriptions = m.getAnnotation(Descriptions.class);
                                StringBuilder sb = new StringBuilder();
                                // Iterate over exact @Description annotations
                                for (Description d : descriptions.value()) {
                                    sb.append("Description: ")
                                            .append(d.description())
                                            .append(" Author : " )
                                            .append(d.author())
                                            .append(" Version : ")
                                            .append(d.version())
                                            .append("\n");
                                }
                                // Print result
                                System.out.println(m.getName() + " Descriptions: ");
                                System.out.println(sb.toString());
                            }
                        }
                    }
                }
                ~~~
                

              - 这里我们使用了 **[java reflection](https://hyperskill.org/learn/step/12806)** 来获取 object class 的 methods。然后我们 iterate 它们以找到 `@Description` annotated methods，并创建要显示的 message。

              - 现在是 testing time。让我们创建一个 test method，并在那里添加一个 annotated method：

              - 
                ~~~
                public class TestClass {
                    @Description(
                            author = "John Doe", 
                            description = "Testing method"
                    )
                    @Description(
                            author = "Richard Roe", 
                            description = "Repeatable description", 
                            version = 1
                    )
                    public void testMethod() {
                        System.out.println("The method to test the @Description annotation");
                    }
                }
                ~~~
                

              - 现在我们可以在这个 `Main` method 中测试它：

              - 
                ~~~
                public class Main {
                    public static void main(String[] args) {
                        // Creating processor object
                        DescriptionProcessor processor = new DescriptionProcessor();
                        // Creating test object with annotated method
                        TestClass test = new TestClass();
                        // Call processing method
                        processor.printDescription(test);
                    }
                }
                ~~~
                

              - 然后看看 console output：

              - 
                ~~~
                testMethod Descriptions: 
                Description: Testing method Author : John Doe Version : 0
                Description: Repeatable description Author : Richard Roe Version : 1
                ~~~
                

            - Conclusion

              - 这里你学习了如何在 Java 中 define custom annotation：

                - define annotation retention（`SOURCE`、`CLASS` 或 `RUNTIME`），或者使用默认的，

                - specify annotation target type，或者使用默认的，

                - 如果你想让它成为 `@Repeatable`，就创建一个 container class，

                - 决定这个 annotation 是 `@Documented` 还是 `@Inherited`，

                - 使用 java reflection 编写 processing class。
