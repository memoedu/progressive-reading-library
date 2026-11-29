# hashCode() and equals()

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### The base class

###### hashCode() and equals()

            - hashCode() 和 equals() 方法的 behavior

              - 有时，你需要将自定义类的 objects 相互 compare。`java.lang.Object` 类，它是任何类的 superclass，为此提供了两个 methods：`equals(Object obj)` 和 `hashCode()`。它们的 default behavior 如下：

                - `boolean equals(Object obj)` checks 这个 object 和另一个是否 stored 在同一个 memory address 中；

                - `int hashCode()` returns 一个整数 [hash code](https://hyperskill.org/learn/step/3586)，它对每个 object 是 unique 的（object's identity）。

              - 让我们看看它们如何 behave。这里有一个简单的 `Person` 类，带有三个 fields：

              - 
                ~~~
                class Person {
                
                    private String firstName;
                    private String lastName;
                    private int age;
                
                    // constructor, getters and setters
                }
                ~~~
                

              - 有两个 objects 基本上代表同一个人（即这些 objects 是 logically equivalent 的）：

              - 
                ~~~
                Person p1 = new Person("John", "Smith", 31);
                Person p2 = new Person("John", "Smith", 31);
                ~~~
                

              - 然而，`equals` 方法认为它们是不同的，因为它 compares references 而不是它们的 fields 的 values：

              - 
                ~~~
                System.out.println(p1.equals(p2)); // false
                ~~~
                

              - `hashCode` 方法也没有说明它们的 equality：

              - 
                ~~~
                System.out.println(p1.hashCode()); // 242131142
                System.out.println(p2.hashCode()); // 1782113663
                ~~~
                

              - 注意，你可能会看到不同于 242131142 和 1782113663 的 values！

              - 所以，methods `equals(Object obj)` 和 `hashCode()` 的 default behavior 不足以按自定义类的 fields 的 values 来 compare objects。

              - 有趣的是这些 methods 与标准类一起时的 behave，例如 `String`：

              - 
                ~~~
                String person1 = new String("John Smith");
                String person2 = new String("John Smith");
                
                System.out.println(person1.equals(person2)); // true
                
                System.out.println(person1.hashCode()); // 2314539
                System.out.println(person2.hashCode()); // 2314539
                ~~~
                

              - 如果我们想在 `Person` 类中为 equality testing 定义类似的 logic，我们应该 override **both** 所描述的方法。只 override 其中一个是不够的。

            - Overriding equals()

              - 为了 test objects 的 **logical equality**，我们应该 override 我们类的 `equals` 方法。它并不像听起来那么 trivial。

              - 有一些 math restrictions 施加在 `equals` 的 behavior 上，它们列在 `Object` 的 documentation 中。

                - **Reflexivity\:** 对于任何 non-null reference value `x`，`x.equals(x)` 应该 return `true`。

                - **Symmetry\:** 对于任何 non-null reference values `x` 和 `y`，`x.equals(y)` 应该 return `true` 当且仅当 `y.equals(x)` returns `true`。

                - **Transitivity\:** 对于任何 non-null reference values `x`、`y` 和 `z`，如果 `x.equals(y)` returns `true` 且 `y.equals(z)` returns `true`，那么 `x.equals(z)` 应该 return `true`。

                - **Consistency\:** 对于任何 non-null reference values `x` 和 `y`，`x.equals(y)` 的多次 invocations 一致地 return `true` 或一致地 return `false`，前提是 objects 上 `equals` comparisons 中使用的任何 information 未被 modified。

                - **Non-nullity\:** 对于任何 non-null reference value `x`，`x.equals(null)` 应该 return `false`。

              - 为了创建一个满足所列 restrictions 的 method，首先，你需要选择你想要 compare 的 field。然后你应该在 `equals` method 内执行三个 tests：

                - 如果 this 和 other object 具有相同的 reference，**the objects are equal**，否则——转到 step 2；

                - 如果 other object 是 `null` 或具有不合适的 type，**the objects are not equal**，否则——转到 step 3；

                - 如果所有选定的 fields 都 equal，**the objects are equal**，否则，它们是 **not equal**。

              - 如果你不执行所有这些 tests，在某些情况下，`equals` method 将无法正常工作。

              - 这里是一个修改过的 class `Person`，它 overrides 了 `equals` method。它在 comparison 中使用了所有三个 fields。

              - 
                ~~~
                class Person {
                
                    private String firstName;
                    private String lastName;
                    private int age;
                
                    // constructor, getters and setters
                
                    @Override
                    public boolean equals(Object other) {
                        /* Check this and other refer to the same object */
                        if (this == other) {
                            return true;
                        }
                
                        /* Check other is Person and not null */
                        if (!(other instanceof Person)) {
                            return false;
                        }
                
                        Person person = (Person) other;
                
                        /* Compare all required fields */
                        return age == person.age && 
                                Objects.equals(firstName, person.firstName) &&
                                Objects.equals(lastName, person.lastName);
                    }
                }
                ~~~
                

              - 在上面的例子中，我们使用 `java.util.Objects.equals(obj1, obj2)` 来检查 string fields 是否 equal。这种方法使我们能够避免 `NullPointerException`。

              - 下面是一个例子，我们测试三个 objects 的 equality。其中两个 objects 代表同一个人。

              - 
                ~~~
                Person p1 = new Person("John", "Smith", 31); // a person
                Person p2 = new Person("John", "Smith", 31); // the same person
                Person p3 = new Person("Marry", "Smith", 30); // another person
                
                System.out.println(p1.equals(p2)); // true
                System.out.println(p2.equals(p3)); // false
                System.out.println(p3.equals(p3)); // true (reflexivity)
                ~~~
                

              - 如你所见，现在 `equals` method 比较两个 objects，如果它们的 fields 都 equal，则返回 `true`，否则——`false`。

            - Overriding hashCode()

              - 如果你 override `equals`，一个好的做法是也 override `hashCode()`。否则，你的 class 无法在任何应用 hashing mechanism 的 collection 中正确使用（例如 `HashMap`、`HashSet` 或 `HashTable`）。

              - 以下是 `hashCode()` method 的三个 requirements（取自 [documentation](https://docs.oracle.com/javase/8/docs/api/java/lang/Object.html)）。

              - 1) 每当在 Java application 的一次 execution 期间对同一个 object 多次 invoked 时，`hashCode` method 必须一致地返回相同的 integer，前提是 object 上用于 `equals` comparisons 的任何信息未被 modified。这个 integer 不必在 application 的一次 execution 到另一次之间保持不变。

              - 
                ~~~
                person1.hashCode(); // 400000 - ok
                person1.hashCode(); // 400000 - ok
                person1.hashCode(); // 500000 - not ok
                
                ~~~
                

              - 2) 如果两个 objects 根据 `equals(Object)` method 是 equal，那么对这两个 objects 中的每一个调用 `hashCode` method 必须产生相同的 integer result。

              - 
                ~~~
                person1.equals(person2); // true
                person1.hashCode() == person2.hashCode(); // false - not ok, it must be true
                
                ~~~
                

              - 3) 不要求 unequal objects 产生 distinct hash codes。然而，程序员应该意识到，为 unequal objects 产生 distinct integer results 可能会提高 hash tables 的 performance。

              - 
                ~~~
                person1.equals(person3); // false
                person1.hashCode() == person3.hashCode(); // true - will work
                ~~~
                

              - `hashCode()` method 的最简单 implementation 可能如下所示：

              - 
                ~~~
                @Override
                public int hashCode() {
                    return 42;
                }
                ~~~
                

              - 它总是返回相同的 value，并满足两个 required conditions 1 和 2，但不满足 optional condition 3。不幸的是，这个 method 对于 industrial programming 来说非常 inefficient，因为它完全 degrades 了 hash-based collections 的 power。一个好的 hash function 倾向于为 unequal objects 生成不同的 hash codes。

              - 为了开发一个 valid 且 effective 的 `hashCode` method，我们推荐 Joshua Bloch 在他的书 "**Effective Java"** 中提出的 algorithm。

                - 创建一个 `int result` 并赋一个 **non-zero** value（即 `17`）。

                - 对于在 `equals()` method 中 tested 的*每个 field* `f`，计算一个 hash code `code`：

                  - 计算 `f` 的 integer hash code：

                    - 如果 field `f` 是 `boolean`：calculate `(f ? 0 : 1)`；

                    - 如果 field `f` 是 `byte`、`char`、`short` 或 `int`：calculate `(int) f`；

                    - 如果 field `f` 是 `long`：calculate `(int)(f ^ (f >>> 32))`；

                    - 如果 field `f` 是 `float`：calculate `Float.floatToIntBits(f)`；

                    - 如果 field `f` 是 `double`：calculate `Double.doubleToLongBits(f)`，并像处理每个 long value 那样处理 return value；

                    - 如果 field `f` 是 *object*：使用 `hashCode()` method 的结果，或者如果 `f == null` 则使用 0；

                    - 如果 field `f` 是 *array*：将每个 field 视为一个单独 element，并以 *recursive fashion* 计算 [hash value](https://hyperskill.org/learn/step/3586)。然后，按所述方式 combine 这些 values。

                  - 按如下方式将 hash value `code` 与 `result` combine：`result = 31 * result + code;`。

                - 返回 `result` 作为该 object 的 hash code。

              - 重要的是，**NOT include** 未在 `equals` 中使用的 fields 到 **this algorithm**。

              - 这里我们将所述 algorithm 应用于 `Person` class。

              - 
                ~~~
                class Person {
                
                    private String firstName;
                    private String lastName;
                    private int age;
                
                    // constructor, getters and setters
                
                    // overridden equals method
                
                    @Override
                    public int hashCode() {
                        int result = 17;
                        result = 31 * result + (firstName == null ? 0 : firstName.hashCode());
                        result = 31 * result + (lastName == null ? 0 : lastName.hashCode());
                        result = 31 * result + age;
                        return result;
                    }
                }
                ~~~
                

              - 下面你可以看到为三个 objects 调用 `hashCode()` 的示例。其中两个 objects 表示同一个人。

              - 
                ~~~
                Person p1 = new Person("John", "Smith", 31);  // a person
                Person p2 = new Person("John", "Smith", 31);  // the same person
                Person p3 = new Person("Marry", "Smith", 30); // another person
                
                System.out.println(p1.hashCode()); // 409937238
                System.out.println(p2.hashCode()); // 409937238
                System.out.println(p3.hashCode()); // 689793455
                ~~~
                

              - 如你所见，对于 equal objects，我们得到相同的 hash code。

              - 注意，自 Java 7 起，我们有一个用于 hashing `Objects.hash(firstName, secondName, age)` 的 `java.util.Objects.hash(Object... values)` utility method。它隐藏了所有 magic constants 和 null-checks。

            - Summary

              - 由 `java.lang.Object` class 提供的 `equals` method 的默认行为检查 objects references 是否相等。如果你想按 objects 的 fields 值来比较 objects，这还不够。在这种情况下，你应该在你的 class 中 override `equals` method。

              - 正确的 implementation 应满足以下条件：**reflexivity**、**symmetry, transitivity, consistency,** 和 **non-nullity**。你还应 override `hashCode` method，同时考虑到：

                - 如果两个 objects 是 equal，它们 MUST 也具有相同的 hash code；

                - 如果两个 objects 具有相同的 hash code，它们不必也 equal。

              - 虽然理解 `hashCode()` 和 `equals()` methods 是好的，但我们不推荐在 industrial programming 中手动 implement 它们。现代 IDEs 如 IntelliJ IDEA 或 Eclipse 可以自动为这两个 methods 生成正确的 implementations。这种方法将帮助你避免 bugs，因为 overriding 这些 methods 相当 error-prone。

              - 如果你想了解更多，请阅读 Joshua Bloch 的《Effective Java》一书。
