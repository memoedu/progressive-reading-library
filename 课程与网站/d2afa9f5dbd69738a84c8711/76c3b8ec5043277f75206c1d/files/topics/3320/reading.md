# Introduction to HashSet

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### Introduction to HashSet

            - 本主题介绍 `HashSet`，即 `Set` interface 最常用的 implementation。这个 class 体现了一个 mathematical set，并且被设计用于 storing unique elements。我们将涵盖它的 features、frequently used methods、constructors 以及 limitations。

            - HashSet behavior

              - `HashSet` 是一个 collection，被设计用于 storing unique objects，同时提供 high-performance access。它不适合 storing duplicate elements。下面的 example 说明了基本的 `HashSet` functionality。

              - 
                ~~~
                import java.util.HashSet;
                import java.util.Set;
                
                public class HashSetDemo {
                    public static void main(String[] args) {
                
                        Set<String> set = new HashSet<>();
                        set.add("J. Gosling");
                        set.add("J. Bloch");
                        set.add("J. Gosling");
                        set.add("B. Kernighan");
                        set.add("J. Bloch");
                        set.add("J. Gosling");
                
                        System.out.println(set); // output: [J. Gosling, B. Kernighan, J. Bloch]
                    }
                }
                ~~~
                

              - 让我们讨论 `HashSet` 的一些 practical 且 essential 的 characteristics。`HashSet` 中的 elements 是根据它们的 content hash code 被 inserted 的，这意味着 `HashSet` 不 maintain the insertion order。虽然 searching through the data 很快，但这个 class 不提供 sorting method。它为 add、remove、contains 和 size 等 basic operations 提供 constant-time performance。`HashSet` 包含 unique elements，其中可能包括一个单独的 null value。值得注意的是，`HashSet` 不是 synchronized，因此不是 [thread-safe](https://hyperskill.org/learn/step/34572)。虽然可以让 `HashSet` thread-safe，但那个 topic 超出了本讨论的范围。如需更多细节，强烈建议查阅官方 [documentation](https://docs.oracle.com/en/java/javase/17/docs/api//java.base/java/util/HashSet.html)。总结一下，以下是关于 `HashSet` 的 essential facts 列表：

                - `HashSet` 只包含 unique elements —— 不允许 duplicates。

                - 一个 set 可以包含一个单独的 null value。

                - Elements 是基于 hashing 被 stored 的。

                - insertion order 不被 maintained —— unordered。

                - 没有 sort method —— unsorted。

                - Search operations 很快。

                - 不是 synchronized —— 因此不是 thread-safe。

            - Constructors

              - `HashSet` 的两个 fundamental constructors 如下：

                - `public HashSet()`

                - `public HashSet(Collection<? extends E> c)`

              - 对于第一个 constructor，你可以创建一个 empty set。最初，由于还没有添加任何 elements，output 将显示一个 empty set，表示为 `[]`。要 populate 这个 set，你可以使用 `add` 或 `addAll` methods。

              - 
                ~~~
                Set<String> set = new HashSet<>();
                System.out.println(set); // output: []
                
                ~~~
                

              - 对于第二个 constructor，它可以被描述为 copy 或 conversion constructor，会创建一个新的 set，其中包含来自指定 collection 的 elements。在下面的 example 中，这个 collection 是一个 `list`。由于一个 set 不能包含 duplicate elements，添加已经存在的 items 将没有效果。

              - 
                ~~~
                List<String> list = List.of("Mars","Earth", "Jupiter", "Mars");
                Set<String> set = new HashSet<>(list);
                System.out.println(set); // output: [Earth, Mars, Jupiter]
                ~~~
                

              - 或者，你可以通过额外一步来达到与上面 example 相同的 outcome：首先创建一个 empty set，然后使用 `addAll` method。不过，通常更可取的是使用 parametrized constructor，如前所示。较长的版本如下所示，供你参考。

              - 
                ~~~
                List<String> list = List.of("Mars","Earth", "Jupiter", "Mars");
                Set<String> set = new HashSet<>();
                set.addAll(list);
                System.out.println(set); // output: [Earth, Mars, Jupiter]
                ~~~
                

            - Methods

              - 现在让我们深入探讨你可以在应用中使用的 primary `HashSet` methods。首先要讨论的是 `add()` method。通过 searching for elements 来运作的 methods，包括这一个，通常具有 O(1) time complexity。我们将回顾的 methods 如下：

                - `add(E e)` —— 如果该 element 尚未存在则 Adds 它，并返回 `true`。

                - `contains(Object o)` —— 如果这个 set contains 指定的 element，则返回 `true`。

                - `remove(Object o)` — 如果这个 element 存在，则 Removes the element from the set 并返回 `true`。

                - `isEmpty()` — 如果这个 set 没有 elements，则返回 `true`。

                - `size()` — 返回这个 set 中 elements 的 number。

                - `toArray()` — 将这个 set 中所有 elements 作为一个 array 返回。

                - `clear()` — 从这个 set 中 Removes all elements。

                - `iterator()` — 为这个 set 中的 elements 返回一个 iterator。

              - 要使用 `add()` method，先创建一个 set。然后你可以向这个新 set 添加 unique elements。尝试添加一个 duplicate element 会导致 `false` return value。

              - 
                ~~~
                Set<String> set = new HashSet<>();
                set.add("Mars"); // true
                set.add("Earth"); // true 
                set.add("Jupiter"); // true
                set.add("Mars"); // false
                
                // set contains [Mars, Earth, Jupiter]
                ~~~
                

              - 除了使用 `String`，你还可以将 `HashSet` 与各种 wrapper classes 一起使用：

              - 
                ~~~
                Set<String> set1 = new HashSet<>();
                set1.add("Venus");
                
                Set<Boolean> set2 = new HashSet<>();
                set2.add(true);
                
                Set<Character> set3 = new HashSet<>();
                set3.add('G');
                
                Set<Byte> set4 = new HashSet<>();
                set4.add((byte) 7);
                
                Set<Short> set5 = new HashSet<>();
                set5.add((short) 5);
                
                Set<Integer> set6 = new HashSet<>();
                set6.add(9123);
                
                Set<Long> set7 = new HashSet<>();
                set7.add(34000L);
                
                Set<Float> set8 = new HashSet<>();
                set8.add(4.5F);
                
                Set<Double> set9 = new HashSet<>();
                set9.add(345678923D);
                ~~~
                

              - `add()` method 并不是填充一个 `HashSet` 的唯一方式。从 Java 9 开始，你可以使用 `Set` interface 中的 static method `of()` 来创建一个 immutable set。向这样的 set 添加任何 elements 都会抛出一个 `UnsupportedOperationException`：

              - 
                ~~~
                Set<String> set = Set.of("Mars","Earth", "Jupiter");
                set.add("Venus"); // UnsupportedOperationException
                ~~~
                

              - 使用 `of()` 时的 duplicate elements 会导致一个 `IllegalArgumentException`。

              - 
                ~~~
                Set<String> set = Set.of("Mars","Earth", "Jupiter", "Mars"); // IllegalArgumentException
                ~~~
                

              - `HashSet` 不提供获取 element 的 method。相反，有一个检查 element 是否存在的 method。我们使用 `contains()` method，如下所示。这个示例使用 `Set.of()` 来构建 `HashSet`。

              - 
                ~~~
                Set<String> set = new HashSet<>(Set.of("J. Gosling"));
                set.contains("J. Gosling") // output: true
                ~~~
                

              - 由于其优化的 internal structure，`HashSet` 中的 `contains()` method 的运行速度可以显著快于 `List` interface 中的对应 method。例如，`ArrayList` 中的 `contains()` method 会扫描每个 element 以查找匹配项，导致 O(n) 的 time complexity。然而，`HashSet` 中的 `contains()` method 能够高效地定位正确的 element——通常是在 constant time，即 O(1)。同样的性能优势也延伸到 `HashSet` 中的 `remove()` method。

              - 接下来，让我们讨论 `HashSet` 如何管理 elements 的 removal。与实现 `List` interface 的 collections 不同，HashSet 不提供用于检索 elements 的 `get()` method。不过，它提供了两个方便的 element removal methods。第一个是 `remove()`，如果某个特定 element 存在于这个 set 中，则 removes 它。第二个 method `clear()` 用于从 set 中 purging all elements。说明这两个 methods 以及 `size()` 和 `isEmpty()` methods 用法的示例将在后续章节中提供。

              - 我们始终可以用 `size()` method 检查一个 set 的当前 size，它返回一个 integer value 作为 size。此外，用 `isEmpty()` method 检查 empty set 同样简单，当这个 set 为空时它返回 true。

              - 
                ~~~
                Set<String> set = new HashSet<>();
                set.add("J. Gosling");
                set.add("J. Bloch");
                set.add("B. Eckel");
                
                set.remove("J. Gosling"); // output: true
                
                set.size(); // output: 2
                
                set.clear(); // removes all elements
                
                set.isEmpty() // output: true
                ~~~
                

              - 我们接下来要检查的 method 是 `toArray()`，它用于将一个 set 转换为一个 array。这个 method 有两种形式：第一个版本不需要任何 arguments，并返回一个 `Object` types 的 array。另一方面，第二个版本接受一个 argument——指明你希望返回的 array 的 type——并提供一个该指定 type 的 array。下面的示例代码演示了这两种不同用法。第一个只返回 `Object` type。第二个返回所提供的 runtime type——`String[]`。根据应用的不同，你可以使用任何 wrapper type。

              - 
                ~~~
                import java.util.HashSet;
                import java.util.Set;
                
                class Set2Array {
                    public static void main(String[] args) {
                        Set<String> set = new HashSet<>();
                        set.add("J. Gosling");
                        set.add("J. Bloch");
                        set.add("B. Eckel");
                
                        Object[] object = set.toArray();
                        System.out.println("Array type: Object");
                        for (Object name : object) {
                            System.out.println(name);
                        }
                
                        String[] specified = set.toArray(new String[0]);
                        System.out.println("\nArray type <T> T[]: String ");
                        for (String name : specified) {
                            System.out.println(name);
                        }
                    }
                }
                ~~~
                

              - 这里我们展示这个程序的 output，说明 `toArray` method 的两种 types。

              - 
                ~~~
                Array type: Object
                J. Gosling
                B. Eckel
                J. Bloch
                
                Array type <T> T[]: String 
                J. Gosling
                B. Eckel
                J. Bloch
                
                ~~~
                

              - `iterator()` method 返回一个针对 set 中 elements 的 iterator。注意，这些 elements 以不特定的顺序返回。此外，这个 iterator 是 "fail-fast" 的，意味着如果 collection 在 iteration 期间被修改，它会抛出一个 `ConcurrentModificationException`。抛出这个 exception 是为了表明不应在 iterating 期间更改这个 collection，除非通过 iterator 自己的 `remove()` method。下面的示例程序演示了这一行为：在只是打印 output 时它按预期运行，但将 `HashSet` 的 `remove()` method 与其 `iterator()` method 结合使用会导致一个 `ConcurrentModificationException`。

              - 
                ~~~
                import java.util.HashSet;
                import java.util.Iterator;
                import java.util.Set;
                
                class hashSetIterator {
                    public static void main(String[] args) {
                        Set<Integer> integers = new HashSet<>();
                        integers.add(1);
                        integers.add(2);
                        integers.add(3);
                
                        Iterator<Integer> iterator = integers.iterator();
                        while (iterator.hasNext()) {
                            Integer number = iterator.next();
                            System.out.print(number + " "); // output: 1 2 3
                            //integers.remove(number); // ConcurrentModificationException
                        }
                    }
                }
                ~~~
                

              - 来自 JavaDoc：*这个类的* `iterator` method 返回的 iterators 是 fail-fast 的。具体来说，如果这个 set 在 iterator 创建之后的任何时刻被修改——除非通过 iterator 自己的 `remove` method——这个 Iterator 会抛出一个 `ConcurrentModificationException`。这确保在发生 concurrent modification 时，这个 iterator 既快速又干净地失败，而不是在未来某个未确定的时刻冒不可预测、非确定性行为之险。

            - Limitations

              - 到目前为止，我们一直将 `HashSet` 与预定义 classes（如 `String` 和 `Integer`）专门一起使用。然而，许多 use cases 需要基于 user-defined classes 存储 objects。我们尚未讨论这个话题，部分原因是它增加了复杂性。只有在妥善管理的情况下，存储这样的 objects 才是安全的。在使用 user-defined classes 时，需要精确的 checks 和 comparisons 来确定 object equality。Thread safety 是另一个问题；如果多个 threads 需要访问 `HashSet`，你必须实现 synchronization mechanisms。最后，`HashSet` 依赖内部 hash functions。如果这些设计得不好，可能会导致 performance problems。具体来说，elements 的 hash codes 分布不佳可能导致性能下降。

            - Conclusion

              - 我们已经探讨了 `HashSet` class 的 nature，并总结了有效利用这个 collection 所需的 essential information。我们既涵盖了它的 advantages，也涵盖了它的 disadvantages。`HashSet` 是 `Set` interface 最常用的 implementation，它的 primary benefit 是它 prevents 添加 duplicate values。虽然 `HashSet` 具有超出本讨论范围的 internal mechanisms，但你可以有效地使用它，而无需深入那些 complexities。本 topic 中描述的 constructors 和 methods 为你提供了将 `HashSet` 纳入你的工作所需的 tools。
