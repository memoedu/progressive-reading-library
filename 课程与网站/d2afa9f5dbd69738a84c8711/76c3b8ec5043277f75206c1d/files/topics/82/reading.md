# Reification

## Computer science

### Programming languages

#### Java

##### Code organization

###### Generic programming

###### Generics internals

###### Reification

          - Generics 以其 type safety 著称，这显然是件好事。然而，它也有另一面。正如我们已经讨论过的，[type erasure](https://hyperskill.org/learn/step/10087) —— 那个 preserves type safety 的 compiler process —— 会使 program logic 复杂化。现在是时候讨论另一个与 generics 相关的概念了：reification。

          - 什么是 reification

            - Type erasure 只影响某些 data types —— 其他 types 不受影响，并在 byte code 中保留它们的 type data。在 type erasure 期间保存自身信息的 types 被称为 *reifiable*，而信息被擦除的 types 被称为 *non-reifiable*。术语 reification 指的是使某些 type parameters 在 runtime 以及 compile-time 都可用的过程。

          - 这两组

            - 让我们回顾一下哪些 types 在 type erasure 期间被替换、可以被称为 non-reifiable。Non-reifiable types 包括：

              - 像 `<T>` 这样的 [parameterized types](https://hyperskill.org/learn/step/10087)，它们被替换为 `Object`。

              - bounded generics 或 wildcards。例如，`<T extends Number>` 和 `<? extends Number>` 被替换为 `Number`。

            - Reifiable types 范围更广。它们包括：

              - 像 `int` 和 `double` 这样的 [primitive types](https://hyperskill.org/learn/step/10087)。

              - 像 `String`、`Number` 以及其他非 [generic classes](https://hyperskill.org/learn/step/10087) 这样的 non-parameterized types。

              - 更复杂的 reifiable types，它们在技术上等价于 `Object`。第一种是 *raw* type。它是那种可以被 parameterized 但并未如此的 type。例如，如果 class `Box<T>` 被声明为 `Box box = new Box()`，那么它就是 raw type。第二种是 unbounded [wildcard type](https://hyperskill.org/learn/step/10087)，例如 `Box<?>`。它也包括其 component type 为 reifiable 的 arrays。

          - Non-reifiable 的限制

            - Non-reifiable types 在 runtime 不存在这一事实导致了一些限制：

            - 1）禁止创建 non-reifiable type 的 instance。

            - 假设你需要在 parameterized class 内部创建 `T` type 的 class 的 instance。调用 generic constructor 看起来没问题，然而，它会导致 compilation error

            - 
              ~~~
              class Box<T> {
                  private T instance;
              
                  public void init() {
                      instance = new T(); // compile-time error: Type parameter T cannot be instantiated directly
                  }
              }
              ~~~
              

            - 这个限制是合理的，因为我们无法保证 `T` 会实现任何特定的 constructor。

            - 2）non-reifiable type 的另一个限制包括使用 `instanceof` operator。

            - 
              ~~~
              class Box<T> {
                  ...
                  public boolean isIntegerSuperType() {
                      return Integer.valueOf(0) instanceof T; // compile-time error: Illegal generic type for instanceof
                  }
              }
              ~~~
              

            - 这个操作被禁止，因为 run-time bytecode 不包含关于 non-reifiable types 的信息，使得无法验证某个 object 是否是这种 type 的 instance。

            - 3）只有 reifiable types 才能 extend `java.lang.Throwable`。

            - 假设有一个 generic class extend `Throwable`。

            - 
              ~~~
              class MyException<T> extends Exception {}
              ~~~
              

            - 给定这段 code，这个 compiler 会抛出消息 `Generic class may not extend java.lang.Throwable`。为了说明这个问题，假设这个 compiler 忽略了 this error 并运行了以下 code：

            - 
              ~~~
              try {
                  ...
              } catch (MyException<String> e) {
                  System.out.println("String");
              } catch (MyException<Long> e) {
                  System.out.println("Long");
              }
              ~~~
              

            - 在 type erasure 之后，两个 caught types 都会被转换为单个无参数的 `MyException` type。结果，我们在如何处理 `MyException` 上陷入两难——程序将不知道要打印哪条 exception message。因此，`Throwable` 的任何 generic extensions 都是被禁止的。

            - 4）创建一个 array 的 instance 需要一个 reifiable type。这个限制也与 `Varargs` 有关，它把 parameters 转换为一个 array。

            - 让我们看看 `Collection` class 中 `<T> T[] toArray(T[] a)` method 的 [signature](https://hyperskill.org/learn/step/10087)。作为 argument 传入的 array 的主要任务是在 runtime 提供 type information。

            - 记住，由于 type erasure，这段 code

            - 
              ~~~
              Collection<Integer> col = new ArrayList<Integer>();
              Integer[] array = col.toArray(new Integer[0]);
              ~~~
              

            - 等价于：

            - 
              ~~~
              Collection col = new ArrayList();
              
              // col has no type parameter information at runtime. 
              // Which array type should we create inside toArray() method without a parameter?
              Integer[] array = (Integer[]) col.toArray();
              ~~~
              

            - 由于 type erasure 处理了 [type casting](https://hyperskill.org/learn/step/10087)，以下面这种方式调用这个 method 是完全可以的：

            - 
              ~~~
              Collection<Integer> col = ... initializing of this Collection
              
              // toArray will create array of appropriate size 
              Integer[] array = col.toArray(new Integer[0]);
              
              ~~~
              

            - 以这种方式，使用像 Integer 这样的 reifiable type 会在 runtime 保留 type information。

            - 5）Casting 到 non-reifiable types 通常会产生一个 warning，通知程序员这种做法可能导致 exceptions。

          - 结论

            - 认识到 non-reifiable 与 reifiable types 之间的区别，可以帮助你在实现 generics 和 wildcards 时避免 errors。Non-reifiable types 有限制，禁止某些涉及创建 instances 和 arrays、使用 `instanceof` operator 以及创建 parameterized successors 的 operations。此外，casting 到 non-reifiable types 可能导致 type safety 的损失。
