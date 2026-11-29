# Optional

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functions

###### Optional

          - 一个 billion-dollar mistake

            - 像许多 programming languages 一样，Java 使用 `null` 来表示一个 value 的缺失。有时这种做法会导致像 **NPEs** 这样的 exceptions，因为 non-null checks 会让 code 的可读性降低。英国计算机科学家 Tony Hoare——`null` 概念的发明者——甚至将引入 `null` 描述为 **"billion-dollar mistake"**，因为它导致了无数的 errors、vulnerabilities 和 system crashes。为了避免与 `null` 相关的问题，Java 提供了 `Optional` class，它是标准 `null` references 的更安全替代方案。

          - Optional values

            - `Optional<T>` class 表示指定 type `T` 的一个 value 的存在或缺失。这个 class 的一个 object 可以是 **empty** 或 **non-empty**。

            - 让我们看一个例子。在下面的 code 中，我们创建了两个名为 `absent` 和 `present` 的 Optional objects。第一个 object 表示一个 empty value（例如 `null`），第二个则保存一个真实的 string value。

            - 
              ~~~
              Optional<String> absent = Optional.empty();
              Optional<String> present = Optional.of("Hello");
              ~~~
              

            - `isPresent` method 检查一个 object 是否为空：

            - 
              ~~~
              System.out.println(absent.isPresent()); // false
              System.out.println(present.isPresent()); // true
              ~~~
              

            - 从 Java 11 开始，我们也可以调用相反的 `isEmpty` method。

            - 如果你将 `null` object 传给 `of` method，它会导致 **NPE**。

          - Optionals 与 nullable objects

            - 在你不知道一个 variable 是否为 `null` 的情况下，你应该将它传给 `ofNullable` method 而不是 `of` method。如果传入的 value 是 `null`，它会创建一个 empty Optional。

            - `nullable` 这个词意味着一个 [variable](https://hyperskill.org/learn/step/9699) 是潜在的 `null`。

            - 在下面的例子中，`getRandomMessage` method 可能返回 `null` 或某个 string message。取决于返回的内容，结果会有所不同。

            - 
              ~~~
              String message = getRandomMessage(); // it may be null
              
              Optional<String> optMessage = Optional.ofNullable(message);
              
              System.out.println(optMessage.isPresent()); // true or false
              ~~~
              

            - 如果 `message` 不是 `null`（例如 `"Hello"`），code 将打印 `true`。否则，它将打印 `false`，因为 Optional object 是 empty 的。

            - 在某种意义上，`Optional` 就像一个盒子，里面要么包含某个 value，要么什么都没有。它包装一个 value 或 `null`，保留了通过特殊 methods 检查它的可能性。

            - ![](../../media/31eed89c8c5edfaddaa895cac3f2ed330abb15c0d32cc05415094f1b8b0e5009.png)

            - 如你所见，这个想法相当简单。让我们考虑一下我们可以对 Optionals 做什么。

            - 重要的是，将 `null` value 赋值给 `Optional` type 的 variable 是可能的，但这被视为一种糟糕的 programming practice。

          - 从 Optional 获取 value

            - 对 Optional 来说最明显的事情就是获取它的 value。目前，我们将讨论三个用于此目的的 methods：

              - `get` 不接受任何 parameters。然而，如果 instance 的 value 存在，它返回该 value，否则抛出一个 exception。

              - `orElse` 接受任何 parameter。如果 instance 的 value 存在，它返回该 value，否则它返回提供给该 method 的 parameter。

              - `orElseGet` 接受一个返回对象的 [functional interface](https://hyperskill.org/learn/step/9699)。如果这个 instance 是 present，它就返回这个 instance 的 value，否则就 invokes 这个 functional interface 并返回 result。

            - 让我们看看它们如何工作。首先，我们使用 `get` method 来 obtain 这个 present value：

            - 
              ~~~
              Optional<String> optName = Optional.of("John");
              String name = optName.get(); // "John"
              ~~~
              

            - 这段代码运行良好，并从 Optional 中返回 name `"John"`。但如果一个 Optional object 是 empty，程序就会 throws `NoSuchElementException` exception。

            - 
              ~~~
              Optional<String> optName = Optional.ofNullable(null);
              String name = optName.get(); // throws NoSuchElementException
              ~~~
              

            - 这并不完全是我们对一个旨在减少 exception 数量的 class 所期望的。

            - 自 Java 10 起，`get` method 的首选替代是 `orElseThrow` method，它的 behavior 相同，但 name 更好地描述了它。

            - 其他 methods 允许我们处理 empty Optional 的情况。让我们考虑它们。

            - `orElse` method 用于 extract 一个 Optional object 内部 wrapped 的 value，或者在 Optional 是 empty 时返回某个 [default value](https://hyperskill.org/learn/step/9699)。这个 default value 作为它的 argument 被 passed 给这个 method：

            - 
              ~~~
              String nullableName = null;
              String name = Optional.ofNullable(nullableName).orElse("unknown");
                      
              System.out.println(name); // unknown
              ~~~
              

            - 与上一个例子不同，这个例子不会 throws 一个 exception，而是返回一个 default value。

            - `orElseGet` method 相当相似，但它接受一个 **supplier function** 来 produce 一个 result，而不是接受某个 value 来返回：

            - 
              ~~~
              String name = Optional
                      .ofNullable(nullableName)
                      .orElseGet(SomeClass::getDefaultResult);
              ~~~
              

            - 在这个例子中，我们使用 `getDefaultResult` method 来 produce 一个 default result。

          - Conditional actions

            - 还有一些方便的 methods，它们接受 functions 作为 arguments，并对 Optional 内部 wrapped 的 values 执行某些 actions：

              - `ifPresent` 用这个 value 执行给定的 action，否则什么也不做；

              - `ifPresentOrElse` 用这个 value 执行给定的 action，否则执行给定的 empty-based action。

            - `ifPresent` method 允许我们在 Optional 不是 empty 时对这个 value 运行一些 code。这个 method 接受一个可以处理这个 value 的 **consumer function**。

            - 下面的例子通过使用 `ifPresent` 来 prints 一个 company 的 name 的 length。

            - 
              ~~~
              Optional<String> companyName = Optional.of("Google");
              companyName.ifPresent((name) -> System.out.println(name.length())); // 6
              ~~~
              

            - 然而，下面的代码不会 prints 任何东西，因为这个 Optional object 是 empty。

            - 
              ~~~
              Optional<String> noName = Optional.empty();
              noName.ifPresent((name) -> System.out.println(name.length()));
              ~~~
              

            - 它不会 throws 一个 exception，因为执行了内部的 `null` check。

            - 这两个 code snippets 的“classic”等价形式如下所示：

            - 
              ~~~
              String companyName = ...;
              if (companyName != null) {
                  System.out.println(companyName.length());
              }
              ~~~
              

            - 这段代码更容易出错，因为有可能忘记显式地 perform `null` check，然后得到 **NPE**。

            - 这个 method `ifPresentOrElse` 是比整个 `if-else` statement 更安全的 alternative。它执行两个 functions 中的一个，取决于这个 value 是否存在于 `Optional` 中。

            - 
              ~~~
              Optional<String> optName = Optional.ofNullable(/* some value goes here */);
              
              optName.ifPresentOrElse(
                      (name) -> System.out.println(name.length()), 
                      () -> System.out.println(0)
              );
              ~~~
              

            - 如果 `optName` 包含某个 value（比如 `"Google"`），那么 [lambda expression](https://hyperskill.org/learn/step/9699) 会被 called，并且它 prints 这个 name 的 length。如果 `optName` 是 empty，第二个 function 会 prints `0` 作为 default value。有时，developers 把第二个 lambda expression 称为 **fallback,**，它是当某处出错（no value）时的 alternative plan。

          - Conclusion

            - `Optional` class 的 objects 以比 `null` 更安全的方式 represent 一个 value 的 presence 或 absence。

            - 这个 class：

              - 让 programmers 能够避免可能导致 **NPE** 的 `null` references；

              - 减少用于 checking `null` 的 boilerplate code（比如 `if (something == null)`）；

              - 提供一组丰富的 functional methods。

            - 现在，除了使用 `null` 之外，你可以选择最合适的方式来 represent 一个可能缺失的 value。在本 topic 中，我们还没有考虑一些 advanced functional methods，比如 `map`、`filter` 和 `flatMap`，但它们会在后面被考虑。
