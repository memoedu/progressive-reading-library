# Introduction to HashMap

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Map hierarchy implementations

###### Introduction to HashMap

            - Java 中的 `HashMap` class 是 Java Collections Framework 的一个 member，并且被实现为一个 [hash table](https://hyperskill.org/learn/step/25732)。这意味着它以 [key-value pairs](https://hyperskill.org/learn/step/25732) 的形式存储数据，其中每个 key 都是 unique，并且被用来 retrieve 对应的 value。insertion、retrieval 和 deletion 这些 basic operations 在平均 O(1) 的时间内被执行，这使得 `HashMap` 成为许多类型应用的一个非常高效的 [data structure](https://hyperskill.org/learn/step/25732)。

            - 这使得 `get()` 和 `put()` methods 的执行即使对于 large sets 也能保持 constant。你应该记住，`HashMap` 并不保证其 elements 的顺序——elements 被添加的顺序可能相同，也可能不同。

            - 如何创建一个 HashMap

              - 首先，你需要在你的 Java 程序中 import `HashMap` package：

              - 
                ~~~
                import java.util.HashMap;
                ~~~
                

              - 然后，在方法内部的 [declaration](https://hyperskill.org/learn/step/25732) 处，你需要按如下方式 declare 它：

              - 
                ~~~
                HashMap<K, V> map = new HashMap<>();
                ~~~
                

              - 这里，K 和 V 是 key 和 value 的类型。

              - [了解更多关于 generics 的内容](https://hyperskill.org/learn/step/3492)

            - HashMap methods

              - `get(K)`：返回与给定 key 关联的 value，如果该 key 不在 map 中则返回 null。例如：

              - 
                ~~~
                HashMap<String, Integer> myMap = new HashMap<>();
                myMap.put("apple", 5);
                myMap.put("banana", 3);
                int appleCount = myMap.get("apple"); // appleCount will be 5
                
                ~~~
                

                - `getOrDefault(K,V)`：返回与给定 key 关联的 value，如果该 key 不在 map 中则返回 [default value](https://hyperskill.org/learn/step/25732)。例如：

              - 
                ~~~
                HashMap<String, Integer> myMap = new HashMap<>();
                myMap.put("apple", 5);
                int bananaCount = myMap.getOrDefault("banana", 0); // bananaCount will be 0
                
                ~~~
                

                - `put(K,V)`：将指定的 key-value pair 插入到 map 中。如果该 key 已经存在，则 existing value 会被 new one 替换。例如：

              - 
                ~~~
                HashMap<String, Integer> myMap = new HashMap<>();
                myMap.put("apple", 5);
                myMap.put("apple", 7); // replaces the existing value of 5 with 7 for the key "apple"
                
                ~~~
                

                - `remove(K)`：从 map 中移除与给定 key 关联的 key-value pair。例如：

              - 
                ~~~
                HashMap<String, Integer> myMap = new HashMap<>();
                myMap.put("apple", 5);
                myMap.put("banana", 3);
                myMap.remove("apple"); // removes the key-value pair associated with the key "apple"
                
                ~~~
                

                - `size()`：返回 map 中 key-value pairs 的数量。例如：

              - 
                ~~~
                HashMap<String, Integer> myMap = new HashMap<>();
                myMap.put("apple", 5);
                myMap.put("banana", 3);
                int mapSize = myMap.size(); // mapSize will be 2
                
                ~~~
                

                - `containsKey(K)`：如果 map 包含指定的 key 则返回 `true`，否则返回 `false`。例如：

              - 
                ~~~
                HashMap<String, Integer> myMap = new HashMap<>();
                myMap.put("apple", 5);
                boolean hasApple = myMap.containsKey("apple"); // hasApple will be true
                
                ~~~
                

                - `containsValue(V)`：如果 map 包含指定的 value 则返回 `true`，否则返回 `false`。例如：

              - 
                ~~~
                HashMap<String, Integer> myMap = new HashMap<>();
                myMap.put("apple", 5);
                myMap.put("banana", 3);
                boolean hasValue3 = myMap.containsValue(3); // hasValue3 will be true
                
                ~~~
                

                - `keySet()`：返回 map 中包含的 keys 的 set view。例如：

              - 
                ~~~
                HashMap<String, Integer> map = new HashMap<>();
                map.put("apple", 1);
                map.put("banana", 2);
                map.put("orange", 3);
                
                // Print all keys
                System.out.println("Keys: " + map.keySet()); 
                // Output: Keys: [apple, banana, orange]
                ~~~
                

                - `values()`：返回 map 中包含的 values 的 collection view。例如：

              - 
                ~~~
                HashMap<String, Integer> map = new HashMap<>();
                map.put("apple", 1);
                map.put("banana", 2);
                map.put("orange", 3);
                
                // Print all values
                System.out.println("Values: " + map.values());
                // Output: Values: [1, 2, 3]
                ~~~
                

                - `entrySet()`：返回 map 中包含的 mappings 的 set view。例如：

              - 
                ~~~
                HashMap<String, Integer> map = new HashMap<>();
                map.put("apple", 1);
                map.put("banana", 2);
                map.put("orange", 3);
                
                // Print all key-value pairs
                System.out.println("Entries: " + map.entrySet());
                // Output: Entries: [apple=1, banana=2, orange=3]
                
                ~~~
                

            - Limitations

              - 尽管 `HashMap` 是处理 key-value storage 的一个有用的 data structure，它仍然有几个缺点：

                - `HashMap` keys 必须是 distinct；如果你尝试插入一个具有相同 value 的 key 超过一次，之前的 value 将被 replaced。`HashMap` 提供了许多 O(1) time complexity 的 methods，但 `containsValue(V)` 具有 O(n) time complexity。

                - items 的 item insertion 顺序不被 `HashMap` preserved。

                - 标准的 `HashMap` key classes 包括 String、Character、Integer、Long 和 Boolean。当使用 [custom classes](https://hyperskill.org/learn/step/25732) 作为 keys 时，正确地 override `equals()` 和 `hashCode()` methods 以确保 proper behavior 是很重要的。如果你不这样做，它可能导致从 map 中 losing elements，或者由于 hash table 中的 collisions 而导致 poor performance。

              - [你可以在这里了解更多关于 overloading hashCode() 和 equals() 的内容。](https://hyperskill.org/learn/step/19587)

            - Conclusion

              - Java 中的 `HashMap` class 是一个强大且高效的 data structure，用于实现 key-value storage。它提供了广泛的 methods 来处理 data，包括 insertion、retrieval、deletion 和 querying。基本 operations 的平均 time complexity 为 O(1)，使其适用于许多类型的 applications。然而，当使用 custom classes 作为 keys 时，正确地 override `equals()` 和 `hashCode()` methods 以确保 proper behavior 是很重要的。总体而言，`HashMap` 是许多需要快速 key-value storage 的 use cases 的绝佳选择。
