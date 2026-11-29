# IdentityHashMap

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Map hierarchy implementations

###### IdentityHashMap

            - 
               In this topic, you will get acquainted with the [IdentityHashMap](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/IdentityHashMap.html) . It is a Map implementation similar to HashMap, but it has some internal differences when performing CRUD operations. We will discuss those differences, analyze some code samples and learn when you can use IdentityHashMap so that you will have a general idea of it. 

            - Key comparison

              - 首先要了解的第一个也是主要 feature 是 IdentityHashMap 检查 keys 的 equality 的方式。它使用 identity comparison，这意味着通过 `==` operator 进行 reference equality，而不是像 HashMap 那样通过 `equals()` method 进行比较。
                 一个展示 reference comparison feature 的好例子是 key 为某个 class 的 instance 的 map。假设我们有一个 class `Person`，它有两个 fields 及其 getters/setters、接受两个 fields 的 parameterized constructor，以及一个 overridden `toString()` method。

              - 
                ~~~
                class Person {
                    private String name;
                    private int birthYear;
                
                    public Person(String name, int birthYear) {
                        this.name = name;
                        this.birthYear = birthYear;
                    }
                
                    // getters and setters
                
                    @Override
                    public boolean equals(Object o) {
                        if (this == o) return true;
                        if (o == null || getClass() != o.getClass()) return false;
                        Person person = (Person) o;
                        return birthYear == person.birthYear && Objects.equals(name, person.name);
                    }
                
                    @Override
                    public int hashCode() {
                        return Objects.hash(name, birthYear);
                    }
                
                    @Override
                    public String toString() {
                        return "Person{" +
                                "name='" + name + '\'' +
                                ", birthYear=" + birthYear +
                                '}';
                    }
                }
                ~~~
                

              - We do not need to override `hashcode()` or `equals()` for IdentityHashMap. It uses `System.identityHashCode(Object x)` instead of a `hashcode()` and the `==` operator instead of `equals()`. We have overridden them because, in our example, the `Person` class is also used as a HashMap key.

              -  
                 Now let's declare an IdentityHashMap, add elements to it, and get one of them: 

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Map<Person, String> map = new IdentityHashMap<>();
                        map.put(new Person("James Gosling", 1955), "Java");
                        map.put(new Person("Guido van Rossum", 1956), "Python");
                
                        System.out.println(map.get(new Person("James Gosling", 1955))); // null
                    }
                }
                
                
                ~~~
                

              - 这个 application 将打印 `null`。有可能我们使用 `Person` class 的一个 instance 进行了搜索，其 fields 与现有 element 的 fields 的值相等，但它们在 memory 中 refer to 不同的 objects。在 `Person` class 内部配合 overridden `hashcode()` 和 `equals()` methods 对 HashMap 执行同样的 operation，这个 application 将打印 `Java`。在这种情况下，如果你想从 map 中获取 element，你应该先创建一个 `Person` class variable 并将其用作 key。

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Person james = new Person("James Gosling", 1955);
                        Person guido = new Person("Guido van Rossum", 1956);
                
                        Map<Person, String> map = new IdentityHashMap<>();
                        map.put(james, "Java");
                        map.put(guido, "Python");
                
                        System.out.println(map.get(james)); // Java
                    }
                }
                ~~~
                

              - 让我们看另一个由于通过 reference 比较 keys 而使 IdentityHashMap 的行为与 HashMap 不同的情况。它发生在当我们添加一个 key 已存在于 map 中的新 element 时。

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Map<Person, String> map = new IdentityHashMap<>();
                        map.put(new Person("James Gosling", 1955), "Java");
                        map.put(new Person("James Gosling", 1955), "Sun Microsystems");
                        map.put(new Person("Guido van Rossum", 1956), "Python");
                    }
                }
                ~~~
                

              - 如果我们使用 `size()` method 打印这个 map 的 size，它的值将是 3。在相同情况下，HashMap 的 size 将是 2。当你向 HashMap 添加一个新 element 且其 key 通过 `hashcode()` 和 `equals()` methods 与已存在的 element key 相等时，HashMap 不会添加它，而是用新 element 的值替换现有 element 的值。
                 现在，让我们修改我们的代码：

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Person james = new Person("James Gosling", 1955);
                        Person guido = new Person("Guido van Rossum", 1956);
                
                        Map<Person, String> map = new IdentityHashMap<>();
                        map.put(james, "Java");
                        map.put(james, "Sun Microsystems");
                        map.put(guido, "Python");
                
                        System.out.println(map.get(james)); // Sun Microsystems
                    }
                }
                ~~~
                

              - 到现在，你已经可以猜到会发生什么。我们的 map size 将是 2。IdentityHashMap 会注意到 duplicate key 的添加，并像 HashMap 一样行为。key 为 `james` 的第二个 element 的值将替换第一个。最终，这个 application 将打印 `Sun Microsystems`。

            - Mutable keys

              - IdentityHashMap 的另一个重要 advantage 是它的 operation 不受 keys 的 mutations 影响。key 的 state 并不重要。重要的是它所 refer to 的 object。假设我们有与上一节相同的 `Person` class 以及以下代码：

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Person james = new Person("James Gosling", 1955);
                        Person guido = new Person("Guido van Rossum", 1956);
                
                        Map<Person, String> map = new IdentityHashMap<>();
                        map.put(james, "Java");
                        map.put(guido, "Python");
                
                        james.setName("J. Gosling");
                
                        System.out.println(map.get(james)); // Java
                    }
                }
                ~~~
                

              - 在相同情况下使用 HashMap，我们会面临 data loss 问题：

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Person james = new Person("James Gosling", 1955);
                        Person guido = new Person("Guido van Rossum", 1956);
                
                        Map<Person, String> map = new HashMap<>();
                        map.put(james, "Java");
                        map.put(guido, "Python");
                
                        james.setName("J. Gosling");
                
                        System.out.println(map.get(james)); // null
                        System.out.println(map.get(new Person("James Gosling", 1955))); // null
                        System.out.println(map.get(new Person("J. Gosling", 1955))); // null
                
                        System.out.println(map.size()); // 2
                    }
                }
                ~~~
                

              - 我们有一个 key 为 `new Person("J. Gosling", 1955)` 的 element，但我们无法获取它。
                 如果你理解为什么在给定示例中无法获取 element 的值，欢迎在评论中解释！

            - String as a key

              - 在处理 String keys 时，你应该记住 Strings 的一个重要 feature。如果你 [declare](https://hyperskill.org/learn/step/17881) 两个具有相同值的 String literals，它们 refer to String pool 中的同一个 object，而 String pool 是 Heap 中的一个 section。当你通过 `new` operator declare 一个 String 时，你在 Heap 中创建一个新 object，而不是在 String pool 中。让我们分析以下 snippet：

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Map<String, Integer> map = new IdentityHashMap<>();
                        map.put("Java", 1);
                
                        System.out.println(map.get("Java")); // 1
                        System.out.println(map.get(new String("Java"))); // null
                    }
                }
                ~~~
                

              - 在这个示例中，第 4 行和第 6 行上具有 `Java` 值的两个 Strings refer to 同一个 String pool object，因此你在获取值时不会有任何问题。在第七行，情况不同。map 中的 key 与第 7 行上 declare 的 String refer to 不同的 objects，因此结果将是 `null`。然而，通过 `new` operator declare 的 String 有可能使用 `intern()` method refer to String pool 中的一个 object。

              - 
                ~~~
                public class IdentityHashMapDemo {
                    public static void main(String[] args) {
                        Map<String, Integer> map = new IdentityHashMap<>();
                        map.put("Java", 1);
                
                        System.out.println(map.get("Java")); // 1
                        System.out.println(map.get(new String("Java").intern())); // 1
                    }
                }
                ~~~
                

              - 现在，map 中的 String key 与第 7 行上 declare 的 String refer to 同一个 object，我们可以轻松获取 element 的值。
                 

              - The pooling approach is not implemented for Strings only. Other wrapper classes such as Integer or Long have similar behavior.

            - Collision resolution

              - 你已经熟悉基于 hash tables 的 Java collections 部分、其工作期间可能出现的 collisions，以及解决此类问题的一些方法。为了处理 collisions，IdentityHashMap 使用基于 **[open addressing](https://hyperskill.org/learn/step/17881)** approach 的 **[linear probing](https://hyperskill.org/learn/step/17881)** algorithm，而常规 HashMap 使用 **separate chaining** approach。Open addressing 将 elements 直接存储在 hash table 中，而 separate chaining 需要以 array 形式的外部 data structure，其中 elements 是存储数据的 linked lists。

            - Use cases

              - IdentityHashMap 很少使用，仅在特定情况下使用。Java Documentation 将 **serialization** 或 **deep-copying** 以及 **maintaining proxy objects** 列为这个 map 的典型 use cases。这些是更高级的主题，新手专家不太可能遇到。你更可能处理的情况是以 key 的形式使用 class object。想象你有一个具有五个 fields 的 class。用 `equals()` method 比较这样的 objects 意味着将比较所有 fields 的值。Identity comparison 将比比较所有五个 variables 更快。我们之前在本主题中提到过一个 use case：当你知道 keys 的 state 在程序执行期间可能改变时，它将帮助你避免访问 elements 时的问题。

            - Conclusion

              - 在本主题中，你了解了 IdentityHashMap 的 implementation，它在某些情况下很有用。它的主要 features 是：在检查 keys 的 equality 时使用 identity comparison、不受 key mutations 影响，以及使用 open addressing approach 解决 collisions。它是一个稀有的物种，你可能不会经常遇到它，但如果你确实遇到了，本主题中获得的基础知识将会派上用场！
