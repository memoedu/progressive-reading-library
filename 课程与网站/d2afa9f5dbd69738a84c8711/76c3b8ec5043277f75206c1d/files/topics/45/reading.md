# Stack

## Computer science

### Programming languages

#### Java

##### Working with data

###### Collections

###### Collection implementations

###### The Collection hierarchy implementations

###### Stack

            - 正如你可能记得的，一个 **Stack** 是一种 abstract data type，其中 elements 按照 **last-in-first-out (LIFO)** 原则被 inserted 和 removed。最简单的现实例子是一摞书。一次只能 removed 放在顶部的一本书，但新书总是 added 到 stack 的顶部。

            - 在下面的例子中，我们通过将 `Deque` 用作 stack 来 illustrate 它的一些 operations。

            - 
              ~~~
              Deque<String> stack = new ArrayDeque<>();
              
              stack.offerLast("first");
              stack.offerLast("second");
              stack.offerLast("third");
              
              System.out.println(stack); // [first, second, third]
              
              System.out.println(stack.pollLast()); // third
              System.out.println(stack.pollLast()); // second
              System.out.println(stack.pollLast()); // first
              
              System.out.println(stack.pollLast()); // null
              ~~~
              

            - 如你所见，它确实 works。此外，`ArrayDeque` implementation 对于 representing 大型 stacks 相当 efficient。

            - 让我们看看在使用 deque 时有用的一些不同 methods。

            - Push、Peek 和 Pop methods

              - 在 `push(E e)` method 中，element 被 inserted 到 deque 的开头。它 corresponds 到 `addFirst()` method。

              - 
                ~~~
                Deque<Integer> deque = new ArrayDeque<>();
                deque.add(1);
                deque.add(2);
                deque.add(3);
                deque.add(4);
                System.out.println(deque);
                deque.push(5);
                System.out.println(deque);
                
                ~~~
                

              - 以下 code 的 output 将是：

              - 
                ~~~
                [1, 2, 3, 4]
                [5, 1, 2, 3, 4]
                ~~~
                

              - 在 `peek()` method 中，位于 deque 头部的 element 被 returned 但未从 deque 中 removed，或者如果 deque 为空则返回 **null** 。

              - 
                ~~~
                System.out.println(deque.peek());
                
                ~~~
                

              - 这段 code 的 result 如下：

              - 
                ~~~
                5
                ~~~
                

              - 在 `pop()` method 中，位于 deque 头部的 element 被 returned 并从 deque 中 removed。它 equivalent 于 `removeFirst()` method。

              - 
                ~~~
                System.out.println(deque.pop());
                System.out.println(deque);
                ~~~
                

              - 这段 code 将 output 的内容如下：

              - 
                ~~~
                5
                [1, 2, 3, 4]
                ~~~
                

            - 旧的 Stack class

              - 有时，在 legacy source code 中可以找到带有更精简 API 的旧 `Stack<E>` class。它不 implement `Deque` 或 `Queue` interfaces。这里有一个简单的例子。

              - 
                ~~~
                Stack<String> stack = new Stack<>();
                
                stack.push("first");
                stack.push("second");
                stack.push("third");
                
                System.out.println(stack); // [first, second, third]
                
                System.out.println(stack.pop()); // "third"
                System.out.println(stack.pop()); // "second"
                System.out.println(stack.pop()); // "first"
                
                System.out.println(stack.pop()); // throws EmptyStackException
                ~~~
                

              - 如果 stack 为空，method `pop()` 总是 throws 一个 exception。

              - 不要忘记，根据官方 Java documentation，最好使用 `Deque` interface 的 implementations 作为 stacks。

            - 使用 Deque 而不是 Stack

              - 在单线程环境中使用 Stack class 是 inefficient 的，因此最好将 Deque 用于 stack，这也正如官方 documentation 所 prescribed 的。此外，`Stack` 是一个 class，而 `Deque` 是一个 interface。我们只能 inherit 一个 class，但可以 implement 多个 interfaces。

              - 此外，stacks 和 deques 具有不同的 reverse iteration orders。deque 按正确顺序返回 elements 上的 iterator。elements 将按从 first（head）到 last（tail）的顺序被 returned。

              - ***The Standard Class Library*** 提供了一个 `Stack` class，但是，根据 Java Doc，更完整且一致的 **LIFO** stack operations 集合由 `Deque` interface 及其 implementations 提供，应优先于这个 class 使用。因此，建议将 `Deque` 用于 stacks。

            - Conclusion

              - 我们已经考虑过 Deque，它是 `Queue` interface 的一个 subtype。推荐对 stacks 使用 `Deque`，因为官方文档也这样规定。`ArrayDeque` implementation 在表示 large stacks 时相当高效。有三个方法对操作 deques 相当有用：`pop()`、`peek()` 和 `push()`。有时你会在 source code 中找到一个旧的 `Stack` class，但建议在新代码中避免使用它。
