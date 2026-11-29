# Wrapping classes. Boxing

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Objects

###### Wrapping classes. Boxing

            - Wrapper classes

              - 每个 [primitive type](https://hyperskill.org/learn/step/3595) 都有一个专属于它的 class。这些 classes 被称为 **wrappers**，并且它们是 **immutable** 的（就像 strings 一样）。[Wrapper classes](https://hyperskill.org/learn/step/3595) 可以用于不同的情况：

                - 当一个 variable 可以是 `null`（absence of a value）时；

                - 当你需要将 values 存储在 generic collections 中时（将在接下来的 topics 中考虑）；

                - 当你想使用这些 classes 的特殊 methods 时。

              - 下表列出了所有 primitive types 以及对应的 wrapper classes。

              - ![](../../media/0d9f0934433bcfc7115cead9c4b63c2d53c2c34db3737f703b20fb0448132ae5.png)

              - **包含 primitive types 及对应 wrappers 的表格**

              - 如你所见，Java 提供了八个 wrapper classes：每个 primitive type 对应一个。第三列显示了创建对应 wrapper class 的 object 所需的 argument 类型。

            - Boxing 和 unboxing

              - **Boxing** 是将 primitive types 转换为对应 wrapper classes 的 objects 的 conversion。**[Unboxing](https://hyperskill.org/learn/step/3595)** 是相反的过程。以下代码说明了这两个过程：

              - 
                ~~~
                int primitive = 100;
                Integer reference = Integer.valueOf(primitive); // boxing
                int anotherPrimitive = reference.intValue();    // unboxing
                ~~~
                

              - **Autoboxing** 和 **auto-unboxing** 是由 Java compiler 执行的自动 conversions。

              - 
                ~~~
                double primitiveDouble = 10.8;
                Double wrapperDouble = primitiveDouble; // autoboxing
                double anotherPrimitiveDouble = wrapperDouble; // auto-unboxing
                ~~~
                

              - 你可以在程序中混合使用自动和手动的 boxing/unboxing 过程。

              - Autoboxing 仅在 assignment 的左侧和右侧具有相同 type 时才有效。在其他情况下，你会得到一个 compilation error。

              - 
                ~~~
                Long n1 = 10L; // OK, assigning long to Long
                Integer n2 = 10; // OK, assigning int to Integer 
                
                Long n3 = 10; // WRONG, assigning int to Long
                Integer n4 = 10L; // WRONG, assigning long to Integer
                ~~~
                

            - 基于其他 types 构造 wrappers

              - Wrapper classes 具有用于从其他 types 创建 objects 的 constructors。例如，可以从一个 string 创建 wrapper class 的 object（`Character` class 除外）。

              - 
                ~~~
                Integer number = new Integer("10012"); // an Integer from "10012"
                Float f = new Float("0.01");           // a Float from "0.01"
                Long longNumber = new Long("100000000"); // a Long from "100000000"
                Boolean boolVal = new Boolean("true");   // a Boolean from "true"
                ~~~
                

              - 你也可以使用特殊 methods 创建 wrapper objects：

              - 
                ~~~
                Long longVal = Long.parseLong("1000");      // a Long from "1000"
                Long anotherLongVal = Long.valueOf("2000"); // a Long from "2000"
                ~~~
                

              - 如果输入 string 具有无效的 argument（例如 `"1d0o3"`），这两个 methods 都会抛出 `NumberFormatException`。

              - 注意，自 Java 9 起，这些 constructors 已被 deprecated。你应该使用可用的特殊 methods 来创建 wrapper classes 的 objects。

            - 比较 wrappers

              - 就像对任何 reference type 一样，operator `==` 检查两个 wrapper objects 是否实际上相等，即它们是否引用内存中的同一个 object。另一方面，method `equals` 检查两个 wrapper objects 是否在意义上相等，例如，它检查两个 wrappers 或 strings 是否具有相同的 value。

              - 
                ~~~
                Long i1 = Long.valueOf("2000");
                Long i2 = Long.valueOf("2000");
                System.out.println(i1 == i2);      // false
                System.out.println(i1.equals(i2)); // true
                ~~~
                

              - 在 working with wrappers 时，不要忘记这个 feature。即使它们 correspond to primitive types，wrapper objects 也是 reference types！

            - unboxing 时的 NPE

              - unboxing 时有一个可能的问题。如果这个 wrapper object 是 `null`，那么 unboxing 会 throws 一个 `NullPointerException`**。**

              - 
                ~~~
                Long longVal = null;
                long primitiveLong = longVal; // It throws an NPE
                ~~~
                

              - 要 fix 它，我们可以添加一个 conditional statement，它 produces 一个[default value](https://hyperskill.org/learn/step/3595)：

              - 
                ~~~
                long unboxed = val != null ? val : 0; // No NPE here
                ~~~
                

              - 这段代码不会 throws 一个 exception。

              - 另一个例子是对 `Integer`、`Long`、`Double` 以及其他 numeric wrapper types 进行 [arithmetic operations](https://hyperskill.org/learn/step/3595)。它们可能 cause 一个 **NPE**，因为涉及 auto-unboxing。

              - 
                ~~~
                Integer n1 = 50;
                Integer n2 = null;
                Integer result = n1 / n2; // It throws an NPE
                ~~~
                

            - Primitive types 与 wrapper classes 对比

              - 在这个 topic 中，我们看了一下 primitive [data types](https://hyperskill.org/learn/step/3595) 的 wrapper classes。Wrapper classes 允许我们把 primitive types 表示为 objects，而它们是 reference data types。

              - 以下是一些需要记住的 important points：

                - processing values of primitive types 比 processing wrapper objects 更快；

                - 当你需要把 `null` 作为 no-value indicator 时，可以使用 wrappers；

                - primitive types 不能用于 standard collections（如 lists、sets 或其他），但 wrappers 可以。
