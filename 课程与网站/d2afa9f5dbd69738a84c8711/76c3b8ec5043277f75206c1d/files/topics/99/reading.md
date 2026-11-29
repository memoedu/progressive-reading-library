# Arrays as parameters

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Arrays as parameters

        - 将 arrays 传递给 methods

          - 一个 method 可以拥有任何类型的 parameters，包括 arrays、strings、[primitive types](https://hyperskill.org/learn/step/3594) 等等。

          - 在下面的例子中，这个 method `processArray` 有一个类型为 `int[]` 的单个 parameter：

          - 
            ~~~
            public static void processArray(int[] array) { /* do something */ }
            
            ~~~
            

          - 在这个 method 的 body 中**，**我们可以以任何方式处理这个 input array。

          - 一个 array type 的 parameter 看起来像一个 primitive [type parameter](https://hyperskill.org/learn/step/3594)。但有一个重要的区别，这与一个 array 是 [reference type](https://hyperskill.org/learn/step/3594) 这一事实有关。

          - 当你将一个 primitive type 的 value 传递给一个 method 时，会创建这个 value 的一个 copy。当你将一个 array 传递给一个 method 时，会创建这个 reference 的一个 copy，但 value 是相同的。这意味着，如果你在一个 method 的 body 中改变实际的 value（一个 array 的 elements），你将在该 method 之外看到这些 changes。

          - 下面的 method swaps 它的 parameter（array）的第一个和最后一个 elements。

          - 
            ~~~
            public static void swapFirstAndLastElements(int[] nums) { // nums is an array
                if (nums.length < 1) {
                    return; // it returns nothing, i.e. just exits the method
                }
            
                int temp = nums[nums.length - 1]; // save the last element in a temporary local variable
                nums[nums.length - 1] = nums[0];  // now, the last element becomes the first
                nums[0] = temp;                   // now, the first element becomes the former last
            }
            ~~~
            

          - 从 main method 中调用这个 method：

          - 
            ~~~
            public static void main(String[] args) {
            
                int[] numbers = { 1, 2, 3, 4, 5 }; // numbers
            
                System.out.println(Arrays.toString(numbers)); // before swapping
            
                swapFirstAndLastElements(numbers); // swapping
            
                System.out.println(Arrays.toString(numbers)); // after swapping
            }
            ~~~
            

          - 输出是：

          - 
            ~~~
            [1, 2, 3, 4, 5]
            [5, 2, 3, 4, 1] 
            ~~~
            

          - 因此，在 main method 的 body 中，一个 array 显示为 modified。

        - Varargs

          - 可以使用一种名为 **[varargs](https://hyperskill.org/learn/step/3594)****（variable-length arguments）**的特殊 syntax 向一个 method 传递任意数量的相同类型的 arguments。这些 arguments 由 type 后面的三个点指定。在这个 method 的 body 中，你可以将这个 parameter 作为指定 type 的一个 regular array 来处理。

          - 下面的 method 接受一个 integer **vararg** parameter，并使用 arrays 的 **length** property 在标准输出中输出 arguments 的数量。

          - 
            ~~~
            public static void printNumberOfArguments(int... numbers) {
                System.out.println(numbers.length);
            }
            ~~~
            

          - 如你所见，这里使用了一个特殊的 syntax `...` 来指定一个 **vararg** parameter。

          - 现在，你可以通过传递几个 integer numbers 或一个 ints 的 array 来 invoke 这个 method。

          - 
            ~~~
            printNumberOfArguments(1);
            printNumberOfArguments(1, 2);
            printNumberOfArguments(1, 2, 3);
            printNumberOfArguments(new int[] { }); // no arguments here
            printNumberOfArguments(new int[] { 1, 2 });
            ~~~
            

          - 这段代码输出：

          - 
            ~~~
            1
            2
            3
            0
            2
            ~~~
            

          - 这个例子还演示了一个 method 的 arguments 和 parameters 之间的区别。这个 method 只有一个 parameter，但可以用几个 arguments 来调用它。

        - Varargs 和其他 parameters

          - 如果一个 method 有不止一个 parameter，那么 `vararg` parameter 必须是这个 method 的 declaration 中的最后一个。

          - 这里有一个不正确的例子：

          - 
            ~~~
            public static void method(double... varargs, int a) { /* do something */ }
            
            ~~~
            

          - 这个 method 的 correct version 是：

          - 
            ~~~
            public static void method(int a, double... varargs) { /* do something */ }
            ~~~
            
