# java.util.Arrays

## Computer science

### Programming languages

#### Java

##### Working with data

###### Arrays

###### java.util.Arrays

        - 这个 topic 将涵盖一个可用于 array operations 的 useful utility class。这个 class 叫做 `Arrays`。它属于 `java.util` package，并为我们提供了一组 [static methods](https://hyperskill.org/learn/step/19365)，它们具有各种 overloads 以接受不同的 types。我们将查看它的大多数 methods，并通过 practical examples 了解它们如何工作。

        - 你可能还没有学习这里提到的一些 topics。别担心，这个 topic 完全是可选的。此外，各 paragraphs 彼此独立。如果你觉得某些 paragraphs 有难度，跳过它们，或者过一段时间再回来。

        - 简单的 array operations

          - 让我们从最基础的 methods 开始我们的旅程。它们是：

            - `Arrays.toString()`

            - `Arrays.equals()`

            - `Arrays.compare()`

          - 第一个 method 相当不言自明。它用于将一个 array 转换为一个 String 并打印结果。

          - 
            ~~~
                byte[] arr = { 0, 1, 2, 4, 8, 16, 32, 64 };
                String arrayAsString = Arrays.toString(arr); // [0, 1, 2, 4, 8, 16, 32, 64]
            
                System.out.println(arrayAsString);
            ~~~
            

          - 接下来的两个具有相似的作用，但它们之间有一些显著的差异。第一个检查 arrays 是否相等：

          - 
            ~~~
                byte[] arr1 = {1, 2, 3};
                byte[] arr2 = {1, 2, 3};
                byte[] arr3 = {2, 1, 3};
            
                System.out.println(Arrays.equals(arr1, arr2)); // true
                System.out.println(Arrays.equals(arr2, arr3)); // false
            ~~~
            

          - 注意，它们的 elements 必须处于相同的顺序。如果你的 arrays 具有相同的 exact elements 但顺序不同，这些 arrays 就不相等。
            第三个 method 也执行相等性检查。区别在于它按 **lexicographically** 比较 arrays。

          - Lexicographic order 与 items 的字典顺序相同。

          - 
            ~~~
                byte[] arr1 = {0, 1, 2};
                byte[] arr2 = {1, 2, 3};
                byte[] arr3 = {1, 2, 3};
                byte[] arr4 = {0, 1, 2};
            
                System.out.println(Arrays.compare(arr1, arr2)); // -1
                System.out.println(Arrays.compare(arr2, arr3)); // 0
                System.out.println(Arrays.compare(arr3, arr4)); // 1
            ~~~
            

          - 它显示作为 argument 传入的第一个 array 是小于、等于还是大于第二个。如果它更小或更大，输出相应地是 `-1` 或 `1`。当这些 arrays 相等时，输出是 `0`。

        - Copying arrays

          - 这个 class 表示两种用于将 [copying array](https://hyperskill.org/learn/step/19365) elements 到一个新 array 的 methods：

            - `Arrays.copyOf()`

            - `Arrays.copyOfRange()`

          - `Arrays.copyOf()` 接受两个 arguments：从第一个 element 开始的 copied array，以及新 array 的 length。如果第二个 argument 的值大于原 array，缺失的 elements 将被填充为 zeros。

          - 
            ~~~
                byte[] arr1 = {1, 2, 3};
                byte[] arr2 = Arrays.copyOf(arr1, 3);
                byte[] arr3 = Arrays.copyOf(arr1, 4);
            
                System.out.println(Arrays.toString(arr2)); // [1, 2, 3]
                System.out.println(Arrays.toString(arr3)); // [1, 2, 3, 0]
            ~~~
            

          - `Arrays.copyOfRange()` 以相同的方式工作，但在这里你可以指定用于复制 array 的 element index。如果新 array 的 length 被指定为大于被复制的那个，这个 method 也会用 zeros 填充 array：

          - 
            ~~~
                byte[] arr1 = {1, 2, 3};
                byte[] arr2 = Arrays.copyOfRange(arr1, 1, 3);
                byte[] arr3 = Arrays.copyOfRange(arr1, 1, 4);
            
                System.out.println(Arrays.toString(arr2)); // [2, 3]
                System.out.println(Arrays.toString(arr3)); // [2, 3, 0]
            ~~~
            

          - 在这个 method 中，你指定第一个 element index（包含）和最后一个 element index（不包含）。

        - Sorting arrays 与 searching

          - 接下来的一对重要 methods 用于 sorting 一个 array 和 searching 一个 element。这些 methods 是：

            - `Arrays.sort()` 

            - `Arrays.binarySearch()`

          - 我们在本节中一起介绍它们，因为 `binarySearch()` 要求 array 是 sorted 的，否则结果未定义。所以让我们从 sorting method 本身开始。

          - 
            ~~~
                byte[] arr = {3, 1, 2};
                Arrays.sort(arr);
            
                System.out.println(Arrays.toString(arr)); // [1, 2, 3]
            ~~~
            

          - 对于常规的 base types，一切都很简单，正如你在上面的 example 中看到的那样。

          - 使用 `sort()` method 时，你可以指定要 sorted 的 elements 范围。如果你好奇它如何工作，欢迎你自己探索这个 feature，并在 comment 中分享代码！

          - 
            现在，问自己一个问题：如果我们传入的不是 base types，而是我们 user-defined classes 呢？默认情况下，这个 method 不知道如何 sort custom types。在这种情况下，我们必须使用 `Comparator` interface。

          - 
            ~~~
            public class ComparatorDemo {
                public static void main(String[] args) {
                    Person[] persons = {new Person(40), new Person(30), new Person(20)};
                    Arrays.sort(persons, new PersonComparator());
            
                    System.out.println(Arrays.toString(persons));
                }
            }
            
            class Person {
                private int age;
            
                public Person(int age) {
                    this.age = age;
                }
            
                public int getAge() {
                    return age;
                }
            
                public void setAge(int age) {
                    this.age = age;
                }
            
                @Override
                public String toString() {
                    return "Person{" +
                            "age=" + age +
                            '}';
                }
            }
            
            class PersonComparator implements Comparator<Person> {
                @Override
                public int compare(Person p1, Person p2) {
                    return Integer.compare(p1.getAge(), p2.getAge());
                }
            }
            ~~~
            

          - 你需要做的只是实现来自 `Comparator` interface 的 `compare()` method，并将所需 class 的一个 instance 作为第二个 argument 传给 `Arrays.sort()`，如上面的 code sample 所示。
            既然你已经知道如何 sort 一个 array，我们将用 `binarySearch()` method 来练习。

          - binary search 是一个具有 **O(log n)** complexity 的 algorithm，它运行得相当高效，因为每进行一步，search interval 中的 elements 数量就减少一半。

          - 
            ~~~
                byte[] arr = {3, 1, 2};
                byte key = 3;
                Arrays.sort(arr);
            
                System.out.println("The index is: " + Arrays.binarySearch(arr, key)); // 2
            ~~~
            

          - 你需要两个 arguments：第一个是 array 本身，第二个是要 search 的 value。作为返回，你将得到指定 element 的 index。请记住，这个 algorithm 对 duplicate elements 不能正确工作。在这种情况下，无法保证会找到哪个 element。

        - Converting arrays

          - `Arrays` class 还为我们提供了两个用于 [converting arrays](https://hyperskill.org/learn/step/19365) 的 methods。它们是：

            - `Arrays.asList()`

            - `Arrays.stream()` 

          - 第一个 method，`Arrays.asList()`，将一个 array 转换为一个 List：

          - 
            ~~~
                Byte[] arr = {2, 3, 4};
                List<Byte> list = Arrays.asList(arr);
            ~~~
            

          - 你可能已经注意到，我们使用 `Byte` class 声明了这个 array。原因是这个 method 不接受 [primitive type](https://hyperskill.org/learn/step/19365) arrays。你应该改用它们的 wrapper classes。
            `Arrays.stream()`，这个 class 给我们提供的最后一个、可能也是最有用的 methods 之一，将一个 array 转换为一个 stream。

          - 
            ~~~
                int[] arr = {2, 3, 4};
                int max = Arrays.stream(arr).max().getAsInt();
            ~~~
            

          - 这个 method 开启了利用 streams 的能力来执行 operations 的机会，例如查找 **minimum** 和 **maximum** **values**、所有 elements 的 **sum**、执行 **filtering** operations 等等。

          - 在 Hyperskill Blog 上的 [Multidimensional arrays in Java](https://hyperskill.org/blog/post/multidimensional-arrays-in-java) 中阅读更多关于这个主题的内容。

        - Conclusion

          - 这个主题是对 `java.util.Arrays` 的概述，它是一个重要的 utility class，为我们提供了用于操作 arrays 的有用 methods。了解其功能的范围将帮助我们不在冗余 methods 的 implementation 上浪费时间。把它们全部学习一遍，并且不要忘记充分利用它们！
