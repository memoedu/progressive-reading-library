# Array

## Computer science

### Programming languages

#### Java

##### Working with data

###### Arrays

###### Array

        - 当你需要处理多个相同类型的 objects 时，可以将它们保存在一个 **array** 中，然后将它们作为一个单一单元一起处理。如果你知道程序在 runtime 期间将处理多少个 objects，这是一种非常方便的方法。

        - 你可以将 array 视为相同类型 elements 的 collection。所有 elements 都按顺序存储在 memory 中。

        - collection 中的所有 elements 都存储在同一个 name 下。可存储的 elements 数量在 array 被创建时确定，且不能更改。但已存储的 element 可以随时被修改。

        - Java 中的 Arrays

          - 下图展示了一个包含五个 floating-point numbers 的 array。每个 element 都有一个 integer index（0-4）用于访问。

          - ![](../../media/d398500163b8d3cde7a6187b3be05728540b6dfec8072474312d4acf222226e8.png)

          - 第一个 element 的 index 为 0，最后一个 element 的 index 等于 **array size 减去 1**。

          - 在 Java 中，array 具有以下重要特性：

            - array 是一种 [reference type](https://hyperskill.org/learn/step/3511)；

            - 所有 array elements 都按顺序存储在 memory 中；

            - array 的每个 element 都通过其 numerical index 访问，第一个 element 的 **index 为 0**；

            - 最后一个 element 通过等于 **array size – 1** 的 index 访问；

            - 可以创建 array 来存储任何类型的 elements。

        - Declaration、instantiation、initialization

          - 要创建一个填充了 elements 的 array，我们应该：

            - 声明一个 array type 的 variable **(****[declaration](https://hyperskill.org/learn/step/3511)****)**；

            - 创建 array object 的一个 instance **(****[instantiation](https://hyperskill.org/learn/step/3511)****)**；

            - 用一些 values 初始化 array **(****[initialization](https://hyperskill.org/learn/step/3511)****)**。

          - 当我们 [declare](https://hyperskill.org/learn/step/3511) 一个 [variable](https://hyperskill.org/learn/step/3511) 时，我们定义它的 type 和 name。Instantiation 发生在为该 object 分配 memory 时。Initializing 这个 array object 意味着我们将该 array object 的某些 values 放入程序的 memory 中。

          - 要声明一个 array，我们必须在 array 中 elements 的 type 之后使用两个特殊字符 **\[ \]**：

          - 
            ~~~
            int[] array; // declaration form 1
            ~~~
            

          - 它也可以用在 array variable 的 name 之后：

          - 
            ~~~
            int array[]; // declaration form 2: less used in practice
            ~~~
            

          - 我们将使用第一种 declaration 形式，因为它在编写 Java 时最常被使用。

        - 用 specified elements 创建一个 array

          - Java 提供了几种方式来创建一个带有 specified elements 的 array。

          - 对一个 array 进行 [instantiate](https://hyperskill.org/learn/step/3511) 并 initialize 的最简单方式是枚举它的所有 elements：

          - 
            ~~~
            int[] numbers = { 1, 2, 3, 4 }; // instantiating and initializing an array of 1, 2, 3, 4
            ~~~
            

          - 另一种方式是使用 variables 来 initialize 一个 array：

          - 
            ~~~
            int a = 1, b = 2, c = 3, d = 4;
            int[] numbers = { a, b, c, d }; // instantiating and initializing an array of 1, 2, 3, 4
            ~~~
            

          - 在这种情况下，我们在 array creation 的时刻就应该拥有所有 elements。

        - 使用 "new" keyword 创建一个 array

          - 创建一个 array 最通用的方式是使用特殊 keyword `new` 并指定所需的 elements 数量：

          - 
            ~~~
            int n = ...; // n is a length of an array
            int[] numbers = new int[n];
            ~~~
            

          - 当 elements 的数量在程序启动之前就已知时，这种形式很有用。当我们用指定的 length 如 `[n]` 或 `[5]` 创建一个 array object 的 instance 并且不显式枚举它的 elements 时，这个 array 会用其类型的 [default values](https://hyperskill.org/learn/step/3511) 来 initialized。

          - 现在，这个 array 有 `n` 个 elements。每个 element 都等于 zero（类型 `int` 的 default value）。接下来，我们应该对 elements 进行显式的 initialization。

          - 一个 array 的 size 不能大于 `Integer.MAX_VALUE`。实际上，它甚至比这个值还要略小一些。

          - 可以把 declaration 和 instantiation 分成两行：

          - 
            ~~~
            int[] numbers; // declaration
            numbers = new int[n]; // instantiation and initialization with default values
            ~~~
            

          - 此外，我们可以写出 keyword `new` 并枚举一个 array 的所有 elements：

          - 
            ~~~
            float[] floatNumbers; // declaration 
            floatNumbers = new float[] { 1.02f, 0.03f, 4f }; // instantiation and initialization
            ~~~
            

          - 默认情况下，一个 [primitive type](https://hyperskill.org/learn/step/3511) 的 array 会用 default values 来 initialized。对于其他 values，你需要显式地填充 values，或者使用 utility class Arrays。它提供了一种便捷的方式，用一些 values 填充整个 array 或它的一部分：

          - 
            ~~~
            int size = 10;
            char[] characters = new char[size];
            
            // It takes an array, start index, end index (exclusive) and the value for filling the array
            Arrays.fill(characters, 0, size / 2, 'A'); 
            Arrays.fill(characters, size / 2, size, 'B');
            
            System.out.println(Arrays.toString(characters)); // it prints [A, A, A, A, A, B, B, B, B, B]
            ~~~
            

        - 一个 array 的 length

          - 要获取一个现有 array 的 length，访问特殊 property `arrayName.length`。这里有一个例子：

          - 
            ~~~
            int[] array = { 1, 2, 3, 4 }; // an array of numbers
                    
            int length = array.length; // number of elements of the array
                    
            System.out.println(length); // 4
            ~~~
            

        - 访问 elements

          - 一个 array 的 elements 的 values 可以被改变。你可以使用 index 来设置这个 array 的一个 value，或者从中获取一个 value。

          - 通过 index 设置 value：

          - 
            ~~~
            array[index] = val;
            ~~~
            

          - 通过 index 获取 value：

          - 
            ~~~
            val = array[index];
            ~~~
            

          - 一个 array 的 indexes 拥有从 **0** 到 **length – 1** inclusive 的 numbers。

          - 让我们看一个例子。

          - 
            ~~~
            int[] numbers = new int[3]; // numbers: [0, 0, 0]
            numbers[0] = 1; // numbers: [1, 0, 0]
            numbers[1] = 2; // numbers: [1, 2, 0]
            numbers[2] = numbers[0] + numbers[1]; // numbers: [1, 2, 3]
            ~~~
            

          - 这段代码的工作方式如下：

            - 在第一行中，名为 `numbers` 的 integers 的 array 被创建，其中包含三个 elements。它被初始化为 default values，对于 `int` type 来说就是 0。

            - 在第二行中，值 "1" 通过其 index 被 assigned 到这个 array 的第一个 element（不要忘记，第一个 element 的 index 是 0）。

            - 在第三行中，值 "2" 通过其 index 被 assigned 到这个 array 的第二个 element（numbers[1] 是第二个 element）。

            - 在最后一行中，前两个 elements 的 sum 通过其 index 被 assigned 到第三个 element。

          - 如果我们尝试通过一个 index 访问一个不存在的 element，那么一个 [runtime exception](https://hyperskill.org/learn/step/3511) 就会 occurs。

          - 例如，让我们尝试获取所考虑的 array `numbers` 的第四个 element（其 index 为 3）。

          - 
            ~~~
            int elem = numbers[3];
            ~~~
            

          - 这个程序 throws 一个 `ArrayIndexOutOfBoundsException.`

          - 在对一个 array 的 elements 进行 indexing 时要小心。在 Hyperskill Blog 上的 Multidimensional arrays in Java 中阅读更多关于这个主题的内容！

        - 结论

          - 一个 array 是相同 type 的 elements 的 collection。它允许将 elements 按顺序存储在 memory 中，并将它们作为一个 unit 一起处理。在这个主题中，你学习了如何 declare、instantiate 和 initialize 一个 array，以及创建一个带有指定 elements 的 array。我们还向你展示了如何使用 `new` keyword 创建一个 array、获取一个 array 的 length，以及访问它的 elements 来改变它们的 values。

          - Arrays 一开始可能难以理解，但不要担心！我们准备了各种 tasks 来帮助你掌握这个概念。记住，犯错误是学习的一部分，你有 **seven** 条 lives 来保护你，每 24 hours 补充一次。如果你想要无限的练习和更广阔的学习体验，考虑我们的 premium subscription，获得 [unlimited](https://hyperskill.org/pricing) lives。
