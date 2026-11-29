# Convert text input

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Objects

###### Convert text input

            - 当处理 numerical input values 时，有时 plain text 是所提供的 representation。这些 text values 属于 `String` type，而不是 `Integer`、`float` 或 `boolean`，并且需要 conversion 为 Java 可以处理的 appropriate value。Java 的 built-in arithmetic 和 higher-level math operations 需要 values 作为 primitives 或它们对应的 wrapper types 才能 perform mathematical functions。否则，我们会因为 wrong operand types 而遇到 errors。因此，我们需要将我们的 text representations **convert** 为最合适的 primitive 或 reference type。本主题向你展示如何将 text representation 转换为可在各种 operations 中使用的 usable Java types。

            - Converting text representations

              - 来自 command-line arguments 的 text input 是 text conversion requirements 的一个好例子。让我们看一个名为 `ConvertText` 的 code snippet。需要两个 parameters 作为 input 以避免 exception `(ArrayIndexOutOfBoundsException)`。Arguments `20` 和 `5.5` 在启动 application 时于 runtime 传入；这些就是我们要 convert 的 values。我们引入两个没有 type designation 的 values，将它们 parse 为所需的 types，然后 perform 一个 numerical calculation。运行时，程序会将 values `20` 和 `5.5` 赋给 `String` reference values `a` 和 `b`。`Integer.parseInt(a)` 将 `String` `20` convert 为 `int` `20`。`String` `5.5` 也是如此，它由 `Float.parseFloat(b)` convert 为 type `float`。最终的 calculation 使用 integer 和 floating-point arithmetic，给出 `float` total value。这个程序展示了使用 wrapper classes 的 text conversion：`Integer` 和 `Float`。最终的 calculation 使用两个 strings，将它们 parse 为 `int` 和 `float`，然后返回 `float`。

              - 
                ~~~
                // ConvertText 20 5.5
                public class ConvertText {
                    public static void main(String[] args) {
                        //args values: 20 5.5
                        String a = args[0]; // 20
                        String b = args[1]; // 5.5
                
                        int aInt = Integer.parseInt(a);     // 20 converted to int
                        float bFloat = Float.parseFloat(b); // 5.5 converted to float
                
                        float total = aInt * bFloat; //
                        System.out.println("total " + total);
                    }
                }
                ~~~
                

              - `float` value `total` 是使用两个 converted arguments 计算出来的：

              - 
                ~~~
                float total = aInt * bFloat; // float total = 110.0
                ~~~
                

              - 注意：如果你直接将 `args[0]` 和 `args[1]` substitute 到 parse methods 中，就可以消除 reference values `a` 和 `b`。`String[] args` 无论如何都会先将 input arguments convert 为 `String` type，从而不再需要 reference values `a` 和 `b`。如下所示：

              - 
                ~~~
                int aInt = Integer.parseInt(args[0]);     // 20 converted to int
                float bFloat = Float.parseFloat(args[1]); // 5.5 converted to float
                ~~~
                

              - `boolean` [primitive type](https://hyperskill.org/learn/step/32343) 也有一个对应的 [wrapper class](https://hyperskill.org/learn/step/32343)，名为 `Boolean`。这个 type 只有两个 values：`true` 和 `false`。这个 special method `Boolean.parseBoolean` 可以将 text input——作为 string argument——convert 为 boolean。`String` 必须在忽略大小写（case-insensitive）的情况下等于 `true`。任何其他 value——包括 `null`——都会被 evaluate 为 boolean value `false`。现在让我们看一个使用 `boolean` data type 的例子。

              - 这个例子将四个 values 放入 `booleanArray`。第一个 array entry 在使用 `parseBoolean` 后 evaluate 为 true；其余三个 entries 都 [evaluate](https://hyperskill.org/learn/step/32343) 为 `false`。

              - 
                ~~~
                public class ConvertBoolean {
                    public static void main(String[] args) {
                        boolean[] booleanArray = {
                            Boolean.parseBoolean("true"),       // true
                            Boolean.parseBoolean("false"),      // false
                            Boolean.parseBoolean("anything"),   // false
                            Boolean.parseBoolean(null)          // false
                        };
                
                        for (boolean ba : booleanArray) {
                            System.out.println(ba);
                        }
                    }
                }
                ~~~
                

            - Parse any type

              - 在上一节中，我们看到了如何使用 wrapper parse methods 从 strings 获取 values 到 `float`、`int` 和 `boolean`。值得了解的是，string argument 会 parse 为 signed integer；string 可以包含加号 "+" 或减号 "-" 来表示 positive 或 negative value。显式的 positive sign，或完全没有 sign，都被视为 positive values。你可以在下面找到 parsing signed values 的例子：

              - 
                ~~~
                double d = Double.parseDouble("-1.5"); // returns: -1.5
                double d = Double.parseDouble("+1.5"); // returns: 1.5
                double d = Double.parseDouble("1.5"); // returns: 1.5
                2 * Double.parseDouble("-1.5"); // returns: -3.0
                
                byte b = Byte.parseByte("-7"); // returns: -7
                byte b = Byte.parseByte("+7"); // returns: 7
                byte b = Byte.parseByte("7"); // returns: 7
                3 * Byte.parseByte("-7"); // returns: -21
                ~~~
                

              - 下表展示了所有其余可按需应用的 parse methods。

              - $$\begin{array}{|l|}\hline
                \text{\textbf{Table 1. Parse methods for primitive wrapper classes}} \\ \hline
                \text{\texttt{boolean bl = Boolean.parseBoolean("true");}}\text{\texttt{byte b = Byte.parseByte("7");}}\text{\texttt{short s = Short.parseShort("101");}}\text{\texttt{int i = Integer.parseInt("25");}}\text{\texttt{long l = Long.parseLong("5012345678");}}\text{\texttt{float f = Float.parseFloat("9.205");}}\text{\texttt{double d = Double.parseDouble("77.8989898989");}} \\ \hline
                \end{array}$$

              - Assignment 可以应用于 object 或 primitive type（`Integer`、`int`），如下所示：

              - 
                ~~~
                int imPrimitive = Integer.parseInt("25");
                Integer imObject = Integer.parseInt("25");
                ~~~
                

              - 在 converting text 时，我们可以按需选择正确的 type value。在需要时你会传入 object value，例如使用 Collections API 或 generic classes。另一方面，convert 为 primitive 可以避免与 autoboxing 相关的所有 overhead。在 computation-intensive tasks 中始终推荐使用 primitives。

            - Radix argument

              - **Radix** 表示使用哪个 number system。到目前为止，我们只看了使用 default radix——decimal（base 10）——的 parse method。下面是一些最常用的 number systems：

                - binary — base 2（0、1）；

                - octal — base 8（0、1、2、3、4、5、6、7）；

                - decimal — base 10（0、1、2、3、4、5、6、7、8、9）；

                - [hexadecimal](https://hyperskill.org/learn/step/32343) — base 16（0、1、2、3、4、5、6、7、8、9、A、B、C、D、E、F）。

              - 现在让我们看 parse method 的另一种形式，它需要 radix（base）作为第二个 argument。在下面的例子中，number system 是 base 10。双参数 method 有一个显式的 radix 10，可以按需改为任何 base。单参数 method 默认使用 radix 10。两种情况下 return value 都是 25 decimal（base 10）。

              - 
                ~~~
                int i = Integer.parseInt("25", 10); // return: 25 decimal
                int i = Integer.parseInt("25"); // return: 25 decimal
                ~~~
                

              - 将 radix 改为 octal（base 8），如下所示，这个 [return value](https://hyperskill.org/learn/step/32343) 现在是 21 decimal（base 10）。

              - 
                ~~~
                int i = Integer.parseInt("25", 8); // return: decimal 21
                ~~~
                

              - 再次，将 radix 改为 hexadecimal（base 16），这个 return value 是 37 decimal。

              - 
                ~~~
                int i = Integer.parseInt("25", 16); // return: decimal 37
                ~~~
                

              - 以下 numerical wrapper classes（`Byte`、`Short`、`Integer`、`Long`）有一个带 radix 的 parse method。第一个 string argument 按第二个 argument 指定的 radix 进行 parsed。在前面的例子中，16 是必须应用于 `"25"` 的 number system，以便正确 interpret 我们想要 convert 为 decimal 37 的 value。

            - NumberFormatException

              - 使用 parsing methods 时，我们必须小心不要 throw 一个 `NumberFormatException`。当我们尝试 convert 一个 improperly formatted 或 illegal 的 string value 时，这个 exception 就会发生。以下列表提供了会 throw 一个 `NumberFormatException` 的条件：

                - 一个 null 的 first argument；

                - zero-length string；

                - radix 小于或大于 permitted；

                - string argument 中的 characters 不是 radix 中存在的 digits —— 例外："+"、"-"；

                - 这个 string argument 不是 `int` 类型。

              - 让我们应用这些条件看看会发生什么。下面是一个使用 `null` 的例子：

              - 
                ~~~
                Long.parseLong(null, 10) // NumberFormatException: null
                ~~~
                

              - 接下来，我们由于 empty string 而 throw：

              - 
                ~~~
                Long.parseLong("", 10) // NumberFormatException: For input string: ""
                ~~~
                

              - 这里不允许 1 的 Radix，因为它小于 `Character.MIN_RADIX`。

              - 
                ~~~
                Integer.parseInt("21", 1) // NumberFormatException: radix 1 less than Character.MIN_RADIX
                ~~~
                

              - 现在 radix 太大了 —— 大于 `Character.MAX_RADIX`。

              - 
                ~~~
                Integer.parseInt("21", 37) // NumberFormatException: radix 37 greater than Character.MAX_RADIX
                ~~~
                

              - String "82" 有一个在 base 8 中不存在的 character。base 8 中仅有的 characters 是 0、1、2、3、4、5、6 和 7。

              - 
                ~~~
                 Integer.parseInt("82", 8) // NumberFormatException: For input string: "82"
                ~~~
                

              - 在这种情况下，`"two"` 不会 convert 为 `int` 类型。

              - 
                ~~~
                Integer.parseInt("two", 10) // NumberFormatException: For input string: "two"
                ~~~
                

              - 现在应该清楚了：每当你尝试 convert 一个 improper format 的 string 时，你的 application 都会 throw 一个 `NumberFormatException`。现在，让我们看一个 code example，说明这里涵盖的 parse methods 的用法。由于 throw 一个 exception 是可能的，对包含 parse methods 的 code 使用 try-catch block 是 good practice。

              - 
                ~~~
                public class RadixArgument {
                    public static void main(String[] args) {
                
                        try {
                            int[] parsedArray = {
                                    Integer.parseInt("11", 2),    // decimal 3
                                    Integer.parseInt("13", 4),    // decimal 7
                                    Integer.parseInt("11", 8),    // decimal 9
                                    Integer.parseInt("-201", 10), // decimal -201
                                    Integer.parseInt("1F", 16),   // decimal 31
                                    Integer.parseInt("1N", 24)    // decimal 47
                            };
                
                            for (int i : parsedArray) {
                                System.out.println(i);
                            }
                
                        } catch (NumberFormatException e) {
                            System.err.println(e);
                        }
                    }
                }
                ~~~
                

            - Conclusion

              - 当将 text input（string）convert 为 primitive value 或其 respective object type 时，我们可以使用 wrapper classes 提供的 special methods；我们使用 parse methods 从 strings 获取各个 respective type。所有 numerical types 和 boolean 都有单独的 parse methods。此外，我们查看了每种 primitive type 的 overloaded parse method；单 argument（"string"）和双 arguments（"string", radix）。Radix 是 number system 的关键；它对 correct outcome 至关重要。最后，我们看到，尝试 convert improperly formatted 的 string values 会导致一个 `NumberFormatException`。
