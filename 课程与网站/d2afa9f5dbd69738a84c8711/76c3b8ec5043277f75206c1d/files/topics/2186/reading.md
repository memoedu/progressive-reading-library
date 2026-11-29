# PriorityQueue

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### PriorityQueue

            - 这个 `Queue` interface 有不同 characteristics 的不同 implementations。本主题将专注于其中之一：`PriorityQueue` class。你将探索它的 behavior，理解它如何 stores elements，并学习在使用 custom classes 时如何使用它。

            - 简要概述

              - 这个 class 不像普通 queue 那样基于 **FIFO** 运作。它基于 **[priority heap](https://hyperskill.org/learn/step/20178)**，当你需要按 elements 的 priority 来 store elements 时很有用。默认情况下，它对 comparable objects 应用 **[natural ordering](https://hyperskill.org/learn/step/20178)** ，或者使用 comparator 的 **[custom ordering](https://hyperskill.org/learn/step/20178)**，这个 comparator 可以在创建 `PriorityQueue` object 时通过向其 constructor 传递 comparator 来设置。
                `PriorityQueue` 是一个 unbounded queue。它的 initial capacity 为 **11** elements，但可以自动增长大小。此外，你可以使用适当的 constructor 手动设置 default capacity。

            - 带 basic types 的 PriorityQueue

              - 在本节中，我们将探索 `PriorityQueue` 如何与实现了 `Comparable` interface 的 `compareTo()` method 的 basic [data types](https://hyperskill.org/learn/step/20178) 一起运作。

              - 
                ~~~
                    Queue<Integer> queue = new PriorityQueue();
                    queue.add(5);
                    queue.add(15);
                    queue.add(20);
                    queue.add(10);
                
                    System.out.println(queue.poll()); // 5
                    System.out.println(queue.poll()); // 10
                ~~~
                

              - 如果我们使用普通 queue，第二个 element 会是 `15`，而 `10` 会被添加到 queue 的 tail。

              - ![](../../media/d22116ed43124fabca2ead1598231e74a36bf6bef17fcfcb1b32d7577973ea28.png)

              - 得益于 `PriorityQueue` 的 natural ordering behavior，这里 `10` 在 queue 中被 stored 在 `5` 之后。
                在上面的例子中，我们看到了 `PriorityQueue` 如何 orders 数值。现在让我们看看 `PriorityQueue` 如何 stores strings。这里的 head element 是 `A`：处理 strings 时，`PriorityQueue` 按字典序 compares elements，而 `A` 是最小的 element。

              - 
                ~~~
                    Queue<String> queue = new PriorityQueue();
                    queue.add("B");
                    queue.add("C");
                    queue.add("D");
                    queue.add("A");
                
                    System.out.println(queue.poll()); // A
                    System.out.println(queue.poll()); // B
                ~~~
                

              - `PriorityQueue` 不接受 `null` values。如果你添加一个 `null` value，应用将抛出 `NullPointerException`。

            - 带 custom classes 的 PriorityQueue

              - 既然我们已经看到了 `PriorityQueue` 如何与 basic types 一起工作，让我们研究一些 custom classes 的例子。首先，让我们创建一个带有一个 field 的 `Person` class，以及实现 `Comparator` interface 的 `PersonComparator` class，以便将其 object 传递给 `PriorityQueue` constructor。没有这个，应用将抛出 `ClassCastException`，因为你不能将 non-comparable objects 添加到 `PriorityQueue`。

              - 
                ~~~
                class Person {
                    private int mathScore;
                
                    public Person(int age) {
                        this.mathScore = age;
                    }
                
                    // getter
                
                    @Override
                    public String toString() {
                        return "Person{" +
                                "mathScore=" + mathScore +
                                '}';
                    }
                }
                
                class PersonComparator implements Comparator<Person> {
                    @Override
                    public int compare(Person p1, Person p2) {
                        return Integer.compare(p1.getMathScore(), p2.getMathScore());
                    }
                }
                ~~~
                

              - `compare()` implementation 会将最小的 value 存储在 head 中。现在让我们创建一个 queue，将 comparator 传递给其 constructor，并向其中添加一些 elements：

              - 
                ~~~
                    Queue<Person> queue = new PriorityQueue(new PersonComparator());
                    queue.add(new Person(90));
                    queue.add(new Person(80));
                    queue.add(new Person(85));
                
                    System.out.println(queue.poll()); // 80
                    System.out.println(queue.poll()); // 85
                ~~~
                

              - 在这个例子中，class 中只有一个 field。但如果我们有不止一个呢？更新代码后，我们将得到基于两个 field comparisons 的 `compare()` method，其中 head 将存储具有最大 value 的 element。

              - 
                ~~~
                class Person {
                    private int mathScore;
                    private int physicsScore;
                
                    public Person(int mathScore, int physicsScore) {
                        this.mathScore = mathScore;
                        this.physicsScore = physicsScore;
                    }
                 
                    // getters
                
                    @Override
                    public String toString() {
                        return "Person{" +
                                "mathScore=" + mathScore +
                                ", physicsScore=" + physicsScore +
                                '}';
                    }
                }
                
                class PersonComparator implements Comparator<Person> {
                    @Override
                    public int compare(Person p1, Person p2) {
                        // Part 1
                        int result = (p1.getMathScore() > p2.getMathScore()) ? -1 :
                                ((p1.getMathScore() == p2.getMathScore()) ? 0 : 1);
                        if (result != 0) return result;
                
                        // Part 2
                        return (p1.getPhysicsScore() > p2.getPhysicsScore()) ? -1 :
                                ((p1.getPhysicsScore() == p2.getPhysicsScore()) ? 0 : 1);
                    }
                }
                ~~~
                

              - 这里，我们首先 compare `mathScore`，如果它相等，我们再 compare `physicsScore`。让我们分析 `compare()` method 的代码，以便你更好地理解它如何工作。这是调用 `Integer.compare()` method 时执行的代码的略微修改版本。如果我们在 queue 中不加修改地使用它，最小的 element 会被存储在 head 中，所以我们必须修改其代码以将最大的 element 存储在 head 中。在第一部分，[ternary operator](https://hyperskill.org/learn/step/20178) 检查 `p1.getMathScore()` 是否大于 `p2.getMathScore()`。如果是，它返回 `-1`，如果不是，则检查它们是否相等。如果它们相等，ternary operator 返回 `0`，否则返回 `1`。之后，`if` block 检查 `result` variable 的值：如果它不是 `0`，则 values 不相等，method 返回 `result` variable 的值。如果值是 `0`，则 [variables](https://hyperskill.org/learn/step/20178) 相等，因此它需要对 `physicsScore` field 执行额外的 comparison。
                现在让我们向 queue 添加 elements，看看这段代码如何工作：

              - 
                ~~~
                    Queue<Person> queue = new PriorityQueue(new PersonComparator());
                    queue.add(new Person(90, 95));
                    queue.add(new Person(90, 100));
                    queue.add(new Person(80, 100));
                    queue.add(new Person(80, 95));
                    queue.add(new Person(85, 90));
                
                    System.out.println(queue.poll()); // Person{mathScore=90, physicsScore=100}
                    System.out.println(queue.poll()); // Person{mathScore=90, physicsScore=95}
                    System.out.println(queue.poll()); // Person{mathScore=85, physicsScore=90}
                    System.out.println(queue.poll()); // Person{mathScore=80, physicsScore=100}
                    System.out.println(queue.poll()); // Person{mathScore=80, physicsScore=95}
                ~~~
                

              - 这正是我们预期的 behavior。elements 按照我们实现的逻辑被 sorted。应用首先根据 `mathScore` value 对 elements 进行 sorts：如果这些 values 相等，它再 compares `physicsScore` values。

            - 结论

              - 在本主题中，我们讨论了 `PriorityQueue` class 并解释了如何在实践中使用它。你学习了 `PriorityQueue` 如何与 basic types 和 custom classes 一起运作。你可以编写任何逻辑来 compare 其 elements。为此，我们为你准备了一些实践任务。所以，仔细研究理论部分中的代码示例，然后进入练习！
