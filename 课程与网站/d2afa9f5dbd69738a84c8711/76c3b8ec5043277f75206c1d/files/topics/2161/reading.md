# HashSet internals

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### HashSet internals

            - `HashSet`class 是一个 mathematical set 的 implementation，用于 store unique elements。我们将告诉你它的 effectiveness，向你介绍 frequently used methods，并解释它的 internal structure。

            - Internal structure

              - 基于 `HashMap`，class `HashSet` 是我们现在将详细 cover 的 topic。在 `HashSet` class 内部是一个 `private HashMap<E, Object> map` field，在调用 `HashSet` constructor 时 instantiated —— 所有 elements 都 stored as keys。当你向一个 `HashSet` add 一个 element 时，你把它 add 到一个 internal `HashMap`。此外，当你 iterate over `HashSet` elements 时，你是在 iterate over `HashMap's` `keySet()`。让我们分析下面看到的 add() method source code：

              - 
                ~~~
                public boolean add(E e) {
                    return map.put(e, PRESENT) == null;
                }
                ~~~
                

              - `add()` method 接受一个 object，把一个 key-value pair put 到 `HashMap`，并检查该 operation 的 return value。如果为 null，则 `HashMap` 中没有具有这样 key 的 pair，`add()` method 返回 true。如果 key 存在，`add()` method 返回 false，意味着该 element 不会被 add 到 set。

              - 研究上面的 code，你可能已经问过自己一个问题。我们只向 `add()` method 传入一个 object，它作为 key 被 passed 给 `HashMap`，但 `PRESENT` variable 是从哪里来的？答案是还有另一个 `HashSet` field：`private static final Object PRESENT = new Object()`。它在 internal HashMap 中被用作 dummy object，作为 entry 的 value。这种 relationship 如下所示。

              - ![](../../media/3925581cf70654505c48b05da9ffcca53930de3f175fb8c8e61ae9fa3bd99e66.png)

            - HashSet 与 user-defined classes

              - 我们将考察 user-defined data types 如何在 HashSet 中使用，以保证 accurate、dependable 和 efficient 的结果。这些 [data types](https://hyperskill.org/learn/step/19918) 在创建时声明其 behavior 并表现出 unique characteristics。与 wrapper data types 不同，user-defined types 通常有多个 fields，使新创建的对象根据其 constructor initialization 拥有可区分的自身 attributes。因此，在处理 user-defined types 和 `HashSet` 时，我们必须格外小心，因为我们不再只是处理 wrapper type 中的一个 field。

              - 正如我们所知，`Object` class 是 [class hierarchy](https://hyperskill.org/learn/step/19918) 的根；因此，`Object` 是所有 derived classes 的 superclass（parent）。Class Object 有两个对 HashSet 在处理 user-defined types 时如何工作至关重要的 methods。它们是 `equals()` 和 `hashcode()`，二者结合使 object comparisons 协调一致。正如在 class Object（parent）中所定义的，这两个 methods 并不总能满足检查两个或更多 objects（child）是否具有相同 values 的要求。原因是当你 invoke `Object` default methods 时 methods implementation 不充分。解决方案是 [override](https://hyperskill.org/learn/step/19918) `equals` 和 `hashCode` methods。如果你不 override 这两个 methods，你就是在 invoke Object（parent）class 的 default methods，这会给你 inefficient 的结果，或者更糟，可能 corrupt `HashSet` operations。

              - 让我们看看使用 `HashSet` 时可能出现的一些 potential issues。下面提供的 user-defined class `Person` 在这里用于说明 `HashSet` 如何依赖于 methods `equals()` 和 `hashCode()` 的正确 overriding。我们可以把 class `Person` 的 **content** 视为它的两个 fields：`String name` 和 `Integer id`。正如我们稍后将看到的，`HashSet` 应当依赖 elements 的 content —— `Person` 中的 `name,` 和 `age` —— 来 check equality。然而，default `equals()` method 并不这样做，因为它只检查两个 objects 的 **references** 来 verify 它们的 equality。这意味着两个 objects 只有在它们 refer 到同一 memory location 时才 equal。我们希望通过比较每个 element 的 **logical** content 来 check equality：`name` 和 `age`。hashCode method 需要被 overridden 以满足 contract —— 如果两个 objects 根据 `equals()` method 是 equal 的，那么 `hashCode` 应当生成相同的 [**hash code**](https://hyperskill.org/learn/step/19918)。下面列出的 `Person` class —— 没有 overridden methods —— 用于 code examples 中。

              - 
                ~~~
                class Person {
                    private String name;
                    private Integer age;
                    
                    public Person(String name, Integer age) {
                        this.name = name;
                        this.age = age;
                    }
                
                    // Getter and Setter    
                
                    @Override
                    public String toString() {
                        return "Person{" +
                                "Name= '" + name + "' " +
                                "Age= '" + age + "'}";
                    }
                }
                ~~~
                

              - 让我们使用下面的 program 向一个 `HashSet` add 两个 elements —— `persons`。这里我们想说明在使用 `HashSet` 时正确实现的 `equals()` 和 `hashCode()` methods 的重要性。由于 unique elements 被 inserted 到 `HashSet` 中，我们必须确保我们的 equality checks 是 accurate 的。我们不想 add duplicate elements。`Person` references `p1` 和 `p2`，创建两个具有相同 logical information 的 objects。当 check equality 时，我们期望它们 equal，因为它们具有相同的 `name` 和 `age`。记住 `Person` 目前使用 default `equals()` 和 `hashCode()` methods。注意 `p1` 和 `p2` 在逻辑上 equal。

              - 
                ~~~
                import java.util.*;
                
                public class HashSetDemo {
                    public static void main(String[] args) {
                
                        Person p1 = new Person("Gosling", 68);
                        Person p2 = new Person("Gosling", 68);
                
                        Set<Person> persons = new HashSet<>();
                        persons.add(p1);
                        persons.add(p2);
                
                        System.out.println("hashCode: " + p1.hashCode() +
                                                    " " + p2.hashCode());
                        System.out.println("p1.equals(p2): " + p1.equals(p2));        
                        System.out.println(persons);  
                    }
                }
                ~~~
                

              - 因此，运行这个 program 会给我们以下 output —— 见下文。这是我们要的吗？答案是否定的。让我们分析当前 scenario 以理解发生了什么。output 显示 `p1` 和 `p2` 不 equal，它们的 hash codes 也不 equal。所以，用当前的 equality check，它们被错误地 added 到 `HashSet`。直观地比较 fields 的 `name` 和 `age`，我们看到 contents 是相同的；因此，只有一个 `person` 本应被 added 到 set。

              - 
                ~~~
                hashCode: 312116338 453211571
                p1.equals(p2): false
                [Person{Name= 'Gosling' Age= '68'}, Person{Name= 'Gosling' Age= '68'}]
                ~~~
                

              - 你的 hash codes 可能显示不同的 values。

              - default equals() method 如下所示。

              - 
                ~~~
                public boolean equals(Object obj) {
                        return (this == obj);
                }
                ~~~
                

              - 这里 default `equals()` method 本质上是在比较两个 memory addresses。没有对 objects 可能包含的任何 unique content 进行检查，例如 fields `name` 和 `age` 中的内容。我们需要 override equals() method 来补救这种 undesirable behavior。记住我们这里的目标是拥有一个 dependable `HashSet`。让我们看一个包含额外 code 以进行更全面 checks 的 `equals()` method。

              - 
                ~~~
                @Override
                public boolean equals(Object o) {
                    if (this == o) {
                        return true;
                    }
                    if (o == null || getClass() != o.getClass()) {
                        return false;
                    }
                    Person person = (Person) o;
                    return name.equals(person.name) && age.equals(person.age);
                }
                ~~~
                

              - 首先，如同在 default method 中那样，将当前 object instance 与 passed object 进行比较。接下来，我们检查 null value，以及两个 classes 是否不 equal。最后，我们将 passed object cast 为 `Person`，并返回比较结果，以基于 logical fields `name` 和 `age` 确定该 object 的 equality。

              - 让我们用 class `Person` 中 overridden 的 `equals()` method 运行 `HashSetDemo` program，看看它如何影响 `HashSet` result。我们新的 `equals()` method 现在正确地将 `p1` 和 `p2` 比较为 `true`。然而，hash codes 未受影响，因为它们仍被检查为不 equal。此外，我们仍然向 HashSet adding 两个逻辑上相同的 entries —— 这不是我们想要的。

              - 
                ~~~
                hashCode: 312116338 453211571
                p1.equals(p2): true
                [Person{Name= 'Gosling' Age= '68'}, Person{Name= 'Gosling' Age= '68'}]
                ~~~
                

              - 你的 hash codes 可能显示不同的 values。

              - 为了可靠地将 class `Person` 与一个 `HashSet` —— 并间接与 `HashMap` —— 一起使用，我们剩下要做的是 override 它的 `hashCode` method。记住，如果两个 objects 在使用 `equals()` method 时 equal，那么它们的 hash codes —— 使用 `hashCode` method —— 必须生成相同的 integer value。每当你 override `equals()` 时，始终 override `hashCode()`。在编写一个好的 `hashCode` method 时，我们应当努力为不 equal 的 instances 生成不同的 hash codes。这将改善 `HashSet's` performance。

              - 让我们使用下面 Person 类中的 `hashCode()` method 来看看它对 `HashSetDemo` 的影响。这里我们使用 `Objects.hash(name, age)` 来 return 一个 hash code。这种方法的 advantage 在于，我们可以使用任意数量的 fields 来为一个 object calculate 一个 hash code。在我们的例子中，我们使用类 `Person` 中的 `name` 和 `age`。这种方法具有 average performance，可用于常规应用，但你可以编写自己的，或使用你的 IDE 生成一个 performance 更好的。

              - 
                ~~~
                @Override
                public int hashCode() {
                return Objects.hash(name, age);
                }
                ~~~
                

              - 在将 overridden 的 `hashCode` method 添加到类 `Person` 并运行 `HashSetDemo` 之后，我们得到下面的结果。注意，这一次 hash codes 是相同的，并且 `p1` 和 `p2` 是 equal 的，最后，这个 set 只有一个 entry——正如预期。我们现在可以看到，要使用 `HashSet` 获得可靠的结果，override 我们提供给 `HashSet` 的用户定义类的 `equals()` 和 `hashCode()` methods 是至关重要的。

              - 
                ~~~
                hashCode: -1985493692 -1985493692
                p1.equals(p2): true
                [Person{Name= 'Gosling' Age= '68'}]
                ~~~
                

              - 你的 hash codes 可能显示不同的值。

              - 在前面的例子中，我们见证了在一个类中正确 implement `equals()` 和 `hashCode` methods 以便与 `HashSet` 一起使用的必要性。这些 methods 被设计为可 overridden 的；它们有一个 general contract，必须由进行 overriding 的类遵守。类 `HashSet` 依赖于准确的 equality checks，其效率取决于在 `hashCode` 中实现的良好的 hash functions。

            - HashSet time complexity

              - 请记住，`HashSet` 基于一个由 hash table 支持的 `HashMap`。

              - 下面的图示展示了一个 hash function 在与 `hashSet` 交互时的结果——这被认为是一个好结果。让我们将 `Person` objects 添加到一个 `hashSet` 中，每个都有其唯一的 hash code。在这里，由于其在 table indexes 上的 uniform distribution，我们可以预期 O(1) 的 time complexity。这种 **constant-time** performance 对于基本的 `HashSet` operations——`add`、`remove`、`contains` 和 `size`——是成立的。如果我们没有 collisions，那么 element insertion 和 retrieval 保持 constant。随着我们填充 table，collisions 与 load 成比例增加——即元素数量除以 bucket 数量。随着 collisions 增加，我们有更多的 table look-ups，这会将 performance 降低到接近 O(n)——**linear-time**。为了防止 `HashSet` performance 下降，rehashing 会增加 table size，然后将所有 elements 复制到这个更大的 table 中。这发生在 load 达到指定阈值时——即它的 load factor。自 Java 8 起，collision resolution mechanism 将结构改为 balanced tree，提供 O(log(n)) 的 **logarithmic-time** complexity。下面的 table 显示每个 object 都有唯一的 index（bucket）和 hash code。

              - ![](../../media/0daf055a57668e71442ea47c3f32858a22a799b62f3c7c3acd0489d782959a58.png)

              - 下面的示例展示了一个实现糟糕的 `hashCode` method 的结果，它总是 return `int` 24。正如我们所见，所有 `Person` objects 最终都作为 linked list 落在同一个 index（bucket 8）中。在这里我们看到 O(n) 的最坏情况 time complexity 行为。我们必须 implement 一个好的 hashing function，以实现 O(1) 的最佳情况 complexity。

              - ![](../../media/55aac05199e06e85ea1ea4500e9b4cbdeb399727e28dd489c43f6ac08055d61c.png)

            - Constructor tuning

              - `HashSet` 有两个高级 constructors，如下所示。基本的 constructors 可在 Introduction to HashSet 主题中找到。

                - HashSet(int initialCapacity)

                - HashSet(int initialCapacity, float loadFactor)

              - 这里的两个 constructors 都创建一个空 set，并带有一个作为 backing 的 `HashMap` instance。使用第一个时，你指定 `initialCapacity`；默认的 load factor 是（0.75）。第二个版本允许你设置 `loadFactor` 和 `initialCapacity`。通常没有必要设置这些 configuration parameters，因为基本的 constructors 能满足你可能拥有的大多数 requirements。找到正确的 balance 可能很棘手，应仔细 implement。试验这些 parameters 可以是一个有用的学习工具。

            - Conclusion

              - 要理解类 `HashSet` 在内部如何工作，我们必须始终记住它依赖于类 `HashMap`，而后者由一个 `hash table` 支持。当你向一个 `HashSet` 添加一个 element 时，你将其添加到一个内部 `HashMap`。理解 `HashSet` internals 的关键在于你对类 `HashMap` 的掌握。

              - 当 `HashSet` 必须将用户定义类作为类 `Object` 的 extensions 处理时，你必须确保这些 Objects（用户定义的）遵守某些 methods contract，即 `equals()` 和 `hashCode()`。`HashSet` 依赖于这两个 methods 的正确 overriding 才能正常运作。作为规则，当你 override `equals()` 时，你必须 override `hashCode()`。应尽可能为不相等的用户定义 objects 分配不相等的 hash codes。

              - `HashSet` 基本 operations——`add`、`remove`、`contains` 和 `size`——的 time complexity 是 O(1)，前提是与用户定义 objects 一起使用时有一个好的 hashing function。随着 collisions 增加，time complexity 会向 O(n) 范围退化。Java 8 引入了 balanced tree 以更好地解决 collisions。这种算法提供了 O(log(n)) 的快得多的 time complexity。
