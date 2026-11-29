# Fields and methods in enum

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Enumerations

###### Fields and methods in enum

            - 我们用 enums 来定义 sets of unchangeable variables。在我们定义了它们之后，我们可能需要扩展这个 enum 的 functionality，并向 constants 添加 values。就像一个 class 一样，一个 enum 可以有 fields、constructors 和 methods。这就是为什么在处理你不会改变的 values 时，一个 enum 会派上用场。

            - 为了证明这一点，让我们考虑下面的 example。

            - Sample enum

              - 假设我们必须编写一个程序，用来显示 smartphone、power bank 或任何具有 discrete scale 的设备的 battery level。

              - 首先，让我们创建一个 enum，其中包含几个代表 battery's level of charge 的 threshold levels：

              - 
                ~~~
                public enum ChargeLevel {
                    FULL, HIGH, MEDIUM, LOW
                }
                ~~~
                

              - 假设我们需要以视觉方式显示 level of battery charge。我们希望它被分成几个 segments，并且也有 color indication，就像这样：

              - ![](../../media/b54a85b0eb3d5d14050b4f9cf73ac028a5b3b05d539714c02320006f251ae6eb.png)

              - 为此，我们将向我们的 enum 添加相应的 fields 和 values。当我们定义它们时，我们必须向这个 enum 的 constructor 提供 values。这里，我们在 `ChargeLevel` enum 中创建了一个 constructor，并添加了两个 fields `sections` 和 `color`。此外，还有两个 methods `getSections()` 和 `getColor()`，它们分别返回这些 fields 的 values。

              - 
                ~~~
                public enum ChargeLevel {
                
                    FULL(4, "green"),
                    HIGH(3, "green"),
                    MEDIUM(2, "yellow"),
                    LOW(1, "red");
                
                    private final int sections;
                    private final String color;
                
                    ChargeLevel(int sections, String color) {
                        this.sections = sections;
                        this.color = color;
                    }
                
                    public int getSections() {
                        return sections;
                    }
                
                    public String getColor() {
                        return color;
                    }
                }
                ~~~
                

              - 注意，所有 enum instances 都由 JVM 以与一个 class 的 [static field](https://hyperskill.org/learn/step/11523) 相同的方式创建。这就是为什么一个 enum *cannot* 包含一个 public constructor 的原因。这意味着我们 *cannot* 通过用 `new` keyword 调用一个 enum constructor 来创建 enum objects，而是必须选择其中一个 predefined instances。向 constructor 添加 `private` access modifier 不会产生效果。
                请记住，如果你的 enum 包含 fields 和 methods，你应该始终在 enum 中的 constants 列表*之后*定义它们。

              - 现在我们有了一个 class，其中 additional info 集中在一个地方：要突出显示的 sections 数量以及 color。

              - 
                ~~~
                System.out.println(ChargeLevel.LOW.getSections()); // 1
                System.out.println(ChargeLevel.LOW.getColor()); // red
                ~~~
                

              - 可以通过添加 custom static methods 来扩展一个 enum。例如，让我们添加一个 method，它根据给定的 sections 数量找到一个 `ChargeLevel` instance：

              - 
                ~~~
                public enum ChargeLevel {
                
                    FULL(4, "green"),
                    HIGH(3, "green"),
                    MEDIUM(2, "yellow"),
                    LOW(1, "red");
                
                    private final int sections;
                    private final String color;
                
                    ChargeLevel(int sections, String color) {
                        this.sections = sections;
                        this.color = color;
                    }
                
                    public int getSections() {
                        return sections;
                    }
                
                    public String getColor() {
                        return color;
                    }
                
                    public static ChargeLevel findByNumberOfSections(int sections) {
                        for (ChargeLevel value: values()) {
                            if (value.sections == sections) {
                                return value;
                            }
                        }
                        return null;
                    }
                }
                ~~~
                

              - 在 `findByNumberOfSections()` method 内部，我们使用一个 `for-each` loop 遍历了可能的 values。下面是我们这个 method 的 output 的一个示例：

              - 
                ~~~
                System.out.println(ChargeLevel.findByNumberOfSections(2)); // MEDIUM
                ~~~
                

            - Conclusion

              - 由于一个 enum 是 Java 中一种特殊的 class type，我们可以向它添加 constructors、fields 和 methods。因此，可以增强我们的 enum 以包含我们需要的 values。这些 constants 的 values 在我们声明这个 enum 时被定义。如果你想添加 enum fields、methods 和 constructors，你应该在 enum constants 的 declaration 之后进行。
