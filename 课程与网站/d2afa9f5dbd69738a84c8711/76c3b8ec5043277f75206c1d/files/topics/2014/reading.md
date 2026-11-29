# WeakHashMap

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Map hierarchy implementations

###### WeakHashMap

            - Java Collection Framework 提供了 Map interface 的不同 implementations。它们每一个都有自己的 features，我们应该了解这些 features。本 topic 将帮助你探索 [WeakHashMap](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/WeakHashMap.html) 及其 behavior。你将了解它与常规 HashMap 有何不同，以及在哪些情况下使用它。

            - WeakHashMap：basics

              - 你已经知道存在不同类型的 references，并且 garbage collector 对每一种都有不同的 removal approach。WeakHashMap 是使用 weak references 实现的，这意味着如果一个 object 只有一个 weak reference 指向它，那么它可以在第一次 garbage collection 时被 recycled。在这种情况下，这个 object 就是 map key，它通过一个 reference object 间接连接到 map，而 key 本身是一个 referent。
                 现在，让我们创建一个 `Person` class，它将用作 WeakHashMap key：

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
                

              - 我们将只添加一个 key-value pair 来理解 WeakHashMap structure：

              - 
                ~~~
                public class WeakHashMapDemo {
                    public static void main(String[] args) {
                        Person joshua = new Person("Joshua Bloch", 1961);
                
                        Map<Person, String> map = new WeakHashMap();
                        map.put(joshua, "Effective Java"); 
                    }
                }
                ~~~
                

              - 下图展示了我们代码示例中一个 entry 与一个 key object 之间关系的示例。

              - In OpenJDK, a WeakHashMap entry is represented by the nested `Entry<K,V>` static class. It extends the `WeakReference<Object>` class and implements a `Map.Entry<K,V>` interface. All the further material in this topic is based on OpenJDK. 

              - ![](../../media/ef9de35f251173b364c614ba514baf049f7b54e38e1c865dfc21949fab594c52.png)

              - 在这里，只要 `joshua` [variable](https://hyperskill.org/learn/step/18471) references 这个 key object，这个 entry 就会存储在 map 中。一旦这个 strong reference 被移除，就只剩下一个指向该 object 的 weak reference，因此 GC 可以移除它。而当 key 被 recycled 时，这个 entry 也会被 recycled。这就是 WeakHashMap 与 HashMap 之间的主要区别。如果我们使用 HashMap，从该 object 移除 `joshua` variable 的 reference 并不会导致 key 被移除，因为 HashMap 也通过一个 strong reference 指向它。

            - WeakHashMap vs HashMap

              - 既然你已经了解了 WeakHashMap 的关键 feature，是时候看看它的实际应用了。我们将使用 WeakHashMap 和 HashMap 编写相同的代码，以比较它们的 behavior。为此，我们将修改上一节中的代码，得到一个小 application，在其中添加 key-value pairs，然后从一个 key 移除一个 strong reference。你可以复制代码并自行测试。

              - If you are not familiar with threads yet, look at line 12: there we suspend the thread in which the application is executed for 250 milliseconds. This is done in order to give the JVM time to do its job: remove the key and the whole entry.

              - 
                ~~~
                public class WeakHashMapDemo {
                    public static void main(String[] args) throws InterruptedException {
                        Person joshua = new Person("Joshua Bloch", 1961);
                        Person bruce = new Person("Bruce Eckel", 1957);
                
                        Map<Person, String> map = new WeakHashMap();
                        map.put(joshua, "Effective Java");
                        map.put(bruce, "Thinking in Java"); 
                        
                        joshua = null;
                        System.gc();
                        Thread.sleep(250);
                
                        System.out.println(map.size()); // 1
                    }
                }
                ~~~
                

              - 在第 10 行，我们移除了 `joshua` variable 用来引用该 object 的那个 strong reference，从而只留下来自 map 的一个 weak reference。在下一行，我们调用 GC 来执行 garbage collection。在这种情况下，该 object 将被 recycled，并因此导致该 entry 被移除。

              - Important note: calling the `System.gc()` doesn't guarantee that the GC will perform garbage collection. Don't be confused if the WeakHashMap size remains 2 on your machine. In this topic, we assume that calling this method led to garbage collection.

              -  
                 Now let's run the same code using a HashMap to see what result we will get: 

              - 
                ~~~
                public class WeakHashMapDemo {
                    public static void main(String[] args) throws InterruptedException {
                        Person joshua = new Person("Joshua Bloch", 1961);
                        Person bruce = new Person("Bruce Eckel", 1957);
                
                        Map<Person, String> map = new HashMap();
                        map.put(joshua, "Effective Java");
                        map.put(bruce, "Thinking in Java"); 
                        
                        joshua = null;
                        System.gc();
                        Thread.sleep(250);
                
                        System.out.println(map.size()); // 2
                    }
                }
                ~~~
                

              - 还记得我们在上一节中关于 HashMap 所说的内容吗？从 key object 移除 `joshua` variable reference 之后，仍然存在来自 HashMap 的一个 strong reference，因此该 object 不会被 recycled。

            - WeakHashMap 作为 cache

              - 在许多资源中，你可以找到关于 WeakHashMap 用于存储 cache data 的信息。重要的是要理解，这并不意味着我们所熟知的 cache。常规 cache 的目的是存储频繁使用的数据，并提供对它的快速访问。社交网络和即时通讯应用就是很好的例子。它们将数据（尤其是 profile photos）缓存在设备上，以免从互联网下载它们。多亏了这一点，我们节省了互联网流量，而且使用设备上的数据比从可能位于另一个国家的服务器下载要快得多。另一方面，基于 WeakHashMap 的 cache 有着不同的目的：只要它的 key 在使用中，它就存储一个 entry。换句话说，至少存在一个指向它的 strong reference。从 memory usage 的角度来看，这样的 cache 更有效，并且它对于存储大型 objects 特别有用。

            - Conclusion

              - 在本 topic 中，我们向你介绍了一种为其 keys 使用 weak references 的 Map implementation。总而言之，在使用 WeakHashMap 时，你应该记住 entries 可以被自动删除。即使你不执行任何 update operation，它的 state 也会改变，而这在使用常规 HashMap 时是不可能的。如果这正是你期望得到的 behavior，那么这个 map implementation 将是优化你的 application 的绝佳选择。
