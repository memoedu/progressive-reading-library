# Multidimensional array

## Computer science

### Programming languages

#### Java

##### Working with data

###### Arrays

###### Multidimensional array

        - 你已经熟悉 arrays：这个 structure 让你可以 store 相同 type 的 elements。但为什么要限制自己只用 one dimension？把 matrices、3D objects，甚至 4D objects store 在一个 array 里会非常方便！现在正是时候：进入 multidimensional arrays 的冒险在 three...two...one 开始！

        - array of arrays

          - 首先，让我们弄清楚 **multidimensional array** 指的是什么。

          - 我们可以说 multidimensional array 是一个 array of arrays。也就是说，要 create 一个 multidimensional array，我们需要把一个 array 看作另一个 array 的 element。最终，我们得到一个 multidimensional array。

          - multidimensional array 让表示具有不止一个 dimension 的事物变得非常容易：例如，具有 length、height 和 width 的 3D objects。我们生活的 universe 可以用 four dimensions 来描述，time 是第四个 dimension，所以它是 4D。像 5D 等更高的 levels 一开始很难想象，但当你把它付诸实践时，它们会变得 handy 而且不太难！

          - 让我们看一些更 down-to-earth 的 examples。theater 中的一个 seat 可以用一个 2D-array 来表示：一个 index 表示 row，另一个表示该 row 中 seat 的 number。如果你想写一个使用像 Sea Battle 这样的 maps 的 game，two-dimensional arrays 在设置 map 上的 coordinates 时会非常有用。此外，一些 mathematical structures 可以方便地表示为 multidimensional arrays。

          - 让我们看一个在实践中经常使用的 multidimensional array 的案例：一个 **two-dimensional array**。

        - 2-dimensional arrays

          - 如果一个 one-dimensional array 可以表示为一个单一的 elements sequence，那么表示 two-dimensional array 的一种直观方式是 **matrix** 或 **table**。如果你在程序中处理 matrices 或 tables，以 two-dimensional arrays 的形式呈现它们是合理的。

          - 让我们创建一个由 `int`s 组成的 two-dimensional array，它有 3 rows 和 3 columns。它看起来是这样的：

          - 
            ~~~
            int[][] twoDimArray = {
                    {0, 0, 0}, // first array of ints
                    {0, 0, 0}, // second array of ints
                    {0, 0, 0}  // third array of ints
            };
            ~~~
            

          - 你可以把它想象成一张 table：

          - ![](../../media/7cb0cd84e05c2cd19222699127a028e17cc4ccb6aba4ef7f53b142e7903308c8.png)

          - 我们可以说，带有三个 zero elements 的 arrays 被 **nested** 在 `twoDimArray` 中。包含其他 arrays 的 main array 被称为 **main** array。

          - 这里有一个有趣的 feature：nested arrays 不一定必须是相同 size。在下面的 example 中，每个新的 embedded array 都有不同的 lengths：

          - 
            ~~~
            int[][] twoDimArray = {
                    {0, 0},       // the length is 2
                    {1, 2, 3, 4}, // the length is 4
                    {3, 3, 3}     // the length is 3
            };
            ~~~
            

          - 你可以在同一个 2D array 中创建具有不同 elements 数量的 nested arrays。

        - 访问 elements

          - 让我们看看如何访问一个 array 的 [element](https://hyperskill.org/learn/step/1933)。思路与 one-dimensional arrays 相同，但现在我们必须写 *two* indices：首先是 main array 中 element 的 index，然后是 nested array 的 index。

          - 假设我们需要访问位于 first row 和 first column 中的一个 element。我们如何找到这个特定的 element？如你所记得的，一个 2D array 是一个 array of arrays。所以，首先通过它在 main array 中的 index 选择一个 nested array。这个原理类似于 1D array。

          - 
            ~~~
            int[][] twoDimArray = {
                    {3, 4, 5},  // [0]
                    {6, 7, 8},  // [1]
            };
            ~~~
            

          - 首先，进入 main array，并通过它的 index 选择 nested array：

          - ![](../../media/49651f100144d23392dc4981d38549fedd617f6932b2ab141415afc5884a8ae2.png)

          - 其次，在这个 nested array 中，通过它的 index 选择所需的 element。这也像在 simple arrays 中一样：

          - ![](../../media/d9fbfeff7952acf7479ed302a984644c47df60a9501342bbde62aebf6395e24b.png)

          - 让我们创建一个新的 variable `int number `，并把我们 array 的 first row 和 first column 的 element 放入其中：

          - 
            ~~~
            int number = twoDimArray[0][0]; // it is 3
            ~~~
            

          - 记住，在所有 arrays 中，indexing 从 0 开始！

          - 下面的 code 将展示这个 two-dimensional array `twoDimArray` 的所有 elements：

          - 
            ~~~
            System.out.println(twoDimArray[0][0]); // 3
            System.out.println(twoDimArray[0][1]); // 4
            System.out.println(twoDimArray[0][2]); // 5
            System.out.println(twoDimArray[1][0]); // 6
            System.out.println(twoDimArray[1][1]); // 7
            System.out.println(twoDimArray[1][2]); // 8
            ~~~
            

        - 使用 2D arrays

          - 在前面的 examples 中，我们通过枚举所有 elements 来创建 2D arrays。但创建 multidimensional array 最常用的方式之一是使用一个 `for` loop。

          - 让我们创建 `twoDimArray`，它有 2 rows 和 10 columns，并用 ones 填充它。要访问每个 element，我们需要遍历两个 `for` loops。第一个 `for` loop 选择 nested array，第二个 `for` loop 遍历 nested array 的所有 elements。

          - 
            ~~~
            int[][] twoDimArray = new int[2][10];
            
            for (int i = 0; i < twoDimArray.length; i++) {
                for (int j = 0; j < twoDimArray[i].length; j++) {
                    twoDimArray[i][j] = 1;
                }
            }
            ~~~
            

          - 你可以打印所有 nested arrays：

          - 
            ~~~
            for (int i = 0; i < twoDimArray.length; i++) {
                 System.out.println(Arrays.toString(twoDimArray[i]));
            }
            ~~~
            

          - output 将是：

          - 
            ~~~
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ~~~
            

          - 而要打印每个 element，我们同样需要两个 `for` loops。在下面的 example 中，我们将所有 elements 增加一，并把它们打印到 standard output：

          - 
            ~~~
            for (int i = 0; i < twoDimArray.length; i++) {
                for (int j = 0; j < twoDimArray[i].length; j++) {
                    twoDimArray[i][j]++;
                    System.out.print(twoDimArray[i][j] + " ");
                }
                System.out.println();
            }
            ~~~
            

          - 因此，output 将是：

          - 
            ~~~
            2 2 2 2 2 2 2 2 2 2 
            2 2 2 2 2 2 2 2 2 2
            ~~~
            

        - Multidimensional arrays (>2)

          - 我们终于准备好处理更复杂的 concepts 了。存在超过两个 dimensions 的 arrays。尽管更难理解它们的样子，但别担心：你会习惯使用它们的。

          - 首先，一个 **three-dimensional** array 可以表示为一个 cube 或一个 box：它恰好有三个 dimensions —— length、width 和 height。看看一个含有 24 elements 的 three-dimensional array：

          - ![](../../media/bfdb46e1a85a42e2a415af85006f99d6ccab06527a38757ad2d53eacaf19915e.png)

          - 下面的实际情境也能帮助你理解 three-dimensional arrays：想象你需要弄清楚车在一个 multi-story parking lot 中的位置。那么你必须设定三个 numbers，或三个 coordinates：floor、row 和 place in a row。

          - 最后但同样重要的是：你可以这样想象一个 three-dimensional array：

          - ![](../../media/94bdacb5e4e628d2144dbd3d426d2768dfd22f3d72cb55fa9375461a98751fc9.png)

          - 在一个 two-dimensional array 的每个 element 中，你还有另一个 nested array。

          - 下面的 code 创建你刚才在上面看到的那个 three-dimensional array：

          - 
            ~~~
            int[][][] threeDimArray = new int[2][3][4];
            
            int element = 0;
            
            for (int i = 0; i < threeDimArray.length; i++) {
                for (int j = 0; j < threeDimArray[i].length; j++) {
                    for (int k = 0; k < threeDimArray[i][j].length; k++) {
                        threeDimArray[i][j][k] = element;
                    }
                    element++;
                }
            }
            ~~~
            

          - 这里 `2` 是 rows 的数量，`3` 是 columns 的数量，`4` 是 nested array 中 elements 的数量。

          - 让我们打印这些 nested arrays：

          - 
            ~~~
            for (int i = 0; i < threeDimArray.length; i++) {
                for (int j = 0; j < threeDimArray[i].length; j++) {
                    System.out.print(Arrays.toString(threeDimArray[i][j]) + " ");
                }
                System.out.println();
            }
            ~~~
            

          - output 将是：

          - 
            ~~~
            [0, 0, 0, 0] [1, 1, 1, 1] [2, 2, 2, 2] 
            [3, 3, 3, 3] [4, 4, 4, 4] [5, 5, 5, 5]
            ~~~
            

          - 相应地，为了引用 three-dimensional array 的一个 element，我们需要 *three* indices：

          - 
            ~~~
            System.out.println(threeDimArray[0][0][0]); // 0
            System.out.println(threeDimArray[0][1][0]); // 1
            System.out.println(threeDimArray[1][0][1]); // 3
            System.out.println(threeDimArray[1][2][3]); // 5 – the last element of the last array
            ~~~
            

          - 注意，你可以通过使用 *for-each* loops 和类 `Arrays` 的 methods 来 simplify 你的 code，以 fill 和 print multidimensional arrays。

          - 当然，你可以 by analogy 创建其他维度的 arrays — 4、5、6，等等。只需记住，一个 multidimensional array 的 element 拥有的 indices 数量与该 array 的 dimensions 一样多。

        - Conclusion

          - 让我们 recap 一下。你已经弄清楚了 multidimensional arrays 是什么，以及如何在 Java 中创建它们。以下是需要掌握的主要要点：

            - 一个 multidimensional array 本质上是一个 array of arrays；

            - indexing 从 0 开始；

            - 要找到一个 multidimensional array 的 element，你需要与 array dimension 相等的 indices 数量；

            - 你可以在一个 multidimensional array 中组合不同大小的 arrays。
