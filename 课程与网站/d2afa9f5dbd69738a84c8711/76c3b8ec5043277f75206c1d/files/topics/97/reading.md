# Iterating over arrays

## Computer science

### Programming languages

#### Java

##### Working with data

###### Arrays

###### Iterating over arrays

        - 当我们处理 array 的 elements 时，我们经常需要执行某种 algorithm。例如，我们可能需要 sort 它们、find 最大 element、只 print 正数、reverse 顺序、计算一系列数字的 arithmetic average，等等。

        - 使用 loops 处理 arrays

          - 通过用 loop 遍历 array 来处理它相当有用。array 的 `length` property 可以帮助你避免 `ArrayIndexOutOfBoundsException`。

          - 你可以用其 element 的 index 的 square 来 fill 一个 array。下面的示例展示了如何做：

          - 
            ~~~
            int n = 10; // the size of an array
            int[] squares = new int[n]; // creating an array with the specified size
            
            System.out.println(Arrays.toString(squares)); // [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            
            /* iterating over the array */
            for (int i = 0; i < squares.length; i++) {
                squares[i] = i * i; // set the value by the element index 
            }
            
            System.out.println(Arrays.toString(squares)); // [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
            ~~~
            

          - 上面的代码创建了一个十元素的 array，初始时全为零。然后它将每个 element 的 value 设置为其 index 的 square。它将 array 转换为 string，在方括号内显示所有 elements，并在屏幕上 print 这个 string。

          - 接下来，让我们看看如何使用 loop 来 check array 的 elements order。

          - 下面的程序 verifies 所提供的 array 是否 sorted in ascending order。如果是，它 prints "OK"，如果不是，则 prints "BROKEN"。

          - 
            ~~~
            int[] numbers = { 1, 2, 3, 4, 5, 10, 6 }; // the order is broken
            
            boolean broken = false; // suppose the array is well-ordered
            
            /* iterating over the array */
            for (int i = 1; i < numbers.length; i++) {
                
                if (numbers[i] < numbers[i - 1]) { // if the order is broken
                    broken = true; // write a result
                    break;         // terminate the loop
                }
            }
            
            if (broken) {
                System.out.println("BROKEN");
            } else {
                System.out.println("OK");
            }
            ~~~
            

          - 在这个程序中，对于所提供的 array，output 是 `"BROKEN"`。

          - 你也可以使用 while 和 [do-while loops](https://hyperskill.org/learn/step/3602) 来进行 array iterations，但这些通常不那么常用。

        - 从 standard input 读取 array

          - 你也可以使用 loop 从 standard input 读取 array 的所有 elements。

          - 例如，以下 input 由两行组成。第一行是 array 的 length，第二行是它的所有 elements。

          - 
            ~~~
            5
            101 102 504 302 881
            ~~~
            

          - 我们将使用 `Scanner` 读取这些数字（也可以使用其他读取工具），然后 output 我们读取的所有数字。

          - 
            ~~~
            Scanner scanner = new Scanner(System.in);
                    
            int len = scanner.nextInt(); // reading a length
            int[] array = new int[len];  // creating an array with the specified length
                    
            for (int i = 0; i < len; i++) {
                array[i] = scanner.nextInt(); // read the next number of the array
            }
            
            System.out.println(Arrays.toString(array)); // output the array
            
            
            ~~~
            

          - 程序 outputs：

          - 
            ~~~
            [101, 102, 504, 302, 881]
            ~~~
            

        - 使用 for-each loop

          - 自从 Java 5 以来，就有一种特殊形式的 for-loop，称为 **for-each**。它用于 iterate 遍历 array、string 或 collection 的每个 element。有了它，你就不必处理 indices。

          - 它看起来是这样的：

          - 
            ~~~
            for (type var : array) { 
                //statements using var
            }
            ~~~
            

          - 而读取方式是这样的：对于 array `array` 中类型为 `type` 的每个 element `var`，执行 body 中的 [statements](https://hyperskill.org/learn/step/3602)。

          - 让我们更仔细地看看这些 components。`type` 指定了在每次 iteration 期间将存储一个 array element 的 variable type。通常，这个 type 与 array element 的 type 相匹配。`var` [variable](https://hyperskill.org/learn/step/3602) 在每次 iteration 中持有一个 array element。它的 value 随每次 iteration 变化，以存储下一个 element。

          - 现在让我们使用 [**for-each loop**](https://hyperskill.org/learn/step/3602) 来计算给定 character array 中 `'a'` letters 的数量：

          - 
            ~~~
            char[] characters = { 'a', 'b', 'c', 'a', 'b', 'c', 'a' };
            
            int counter = 0;
            for (char ch : characters) {
                if (ch == 'a') {
                    counter++;
                }
            }
            
            System.out.println(counter); // it outputs "3"
            
            ~~~
            

          - 我们可以用标准的 for-loop 达到同样的 result：

          - 
            ~~~
            char[] characters = {'a', 'b', 'c', 'a', 'b', 'c', 'a'};
            
            int counter = 0;
            for (int i = 0; i < characters.length; i++) {
                if (characters[i] == 'a') {
                    counter++;
                }
            }
            
            System.out.println(counter); // it outputs "3"
            ~~~
            

          - for-each loop 确实有一些 limitations。你不能用它来 modify 一个 array，因为我们用于 iterations 的 variable 并不持有实际的 array element，只是一个 copy。你也不能通过 index 来 retrieve 一个 element，因为 index 没有被使用。最后，我们不能以每次 iteration 超过一步的方式 move through 一个 array：我们逐个 iterate through 每个 element。

          - 缺少 indices 让代码更 readable。for-each loop 也帮助我们避免一个 `ArrayIndexOutOfBoundsException`。这些 benefits 使它成为 array iteration 的 popular choice。

        - Conclusion

          - 使用 loops 是处理一个 array of elements 的 convenient way。Loops 让你 perform 各种 algorithms、go through 一个 array，并从 standard input 读取 inputs。for-each loop 是一种特定的 for-loop kind，经常被用来 go through 一个 array、string 或 collection 的每个 element，而不使用它们的 indices。尽管它有一些 limitations，它有助于 code readability 并防止 `ArrayIndexOutOfBoundsException`。
