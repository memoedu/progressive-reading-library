# Introduction to generic programming

## Computer science

### Programming languages

#### Java

##### Code organization

###### Generic programming

###### Generics essentials

###### Introduction to generic programming

          - Generic programming

            - 有些情况下，methods 和 classes 并不依赖于它们所操作的 [data types](https://hyperskill.org/learn/step/3492)。例如，用于在 array 中查找一个 element 的 algorithm 可以处理 strings、integers 或 custom classes 的 arrays。这个 array 存储什么并不重要：这个 algorithm 始终是相同的。然而我们无法把这个 algorithm 写成一个单独的 method，因为它需要不同的 arguments（`int[]`、`String[]` 等）。

            - 自版本 5 起，Java 就支持 [generic programming](https://hyperskill.org/learn/step/3492)，它引入了对 types 的 abstraction。[Generic methods](https://hyperskill.org/learn/step/3492) 和 classes 能以相同的通用方式处理不同的 types。 只有当开发者创建该 class 的一个 object 或调用该 method 时，才会确定一个 concrete type。这种方法使我们能够编写更抽象的代码并开发可复用的 software libraries。让我们用 Java 编写的示例逐步来考虑它。

          - Type parameters

            - 一个 generic type 是一个 [generic class](https://hyperskill.org/learn/step/3492)（或 interface），它被 parameterized over types。要声明一个 generic class，我们需要声明一个带有由尖括号 `<` `>` 分隔的 [type parameter](https://hyperskill.org/learn/step/3492) 部分的 class，该部分位于 class name 之后。

            - 在下面的示例中，class `GenericType` 有一个名为 `T` 的单个 type parameter。我们假设 type `T` 是 "some type"，并且无论 concrete type 是什么都编写 class body。

            - 
              ~~~
              class GenericType<T> { 
              
                  /**
                   * A field of "some type"
                   */
                  private T t;
              
                  /**
                   * Takes a value of "some type" and assigns it to the field
                   */
                  public GenericType(T t) {
                      this.t = t;
                  }
              
                  /**
                   * Returns a value of "some type"
                   */
                  public T get() {
                      return t;
                  }
              
                  /**
                   * Takes a value of "some type", assigns it to a field and then returns it
                   */
                  public T set(T t) {
                      this.t = t;
                      return this.t;   
                  }
              }
              ~~~
              

            - 在声明之后，一个 type parameter 可以在 class body 内作为普通 type 使用。例如，上面的示例以如下方式使用 type parameter `T`：

              - 一个 *field* 的 type

              - 一个 *constructor* argument type

              - 一个*[instance method](https://hyperskill.org/learn/step/3492)* 的 argument 和 return type

            - 两个 instance methods 的行为都不依赖于 `T` 的 concrete type；它可以以相同的方式接收/返回一个 string 或一个 number。

            - 一个 class 可以有任意数量的 type parameters。例如，下面的 class 有三个。

            - 
              ~~~
              class Three<T, U, V> {
                  T t;
                  U u;
                  V v;
              }
              
              ~~~
              

            - 但大多数 generic classes 只有一两个 type parameters。

          - Type parameters 的命名约定

            - 有一种命名约定，它将 type parameter 的名称选择限制为单个大写字母。没有这种约定，就很难区分一个 [type variable](https://hyperskill.org/learn/step/3492) 和一个普通的 class name。

            - 最常用的 type parameter 名称是：

              - `T` – Type

              - `S`、`U`、`V` 等 – 第 2 个、第 3 个、第 4 个 types

              - `E` – Element（被不同的 collections 广泛使用）

              - `K` – Key

              - `V` – Value

              - `N` – Number

          - 创建 generic classes 的 objects

            - 要创建 generic class（standard 或 custom）的 object，我们需要在 type name 之后指定 type argument。

            - 
              ~~~
              GenericType<Integer> obj1 = new GenericType<Integer>(10);
              
              GenericType<String> obj2 = new GenericType<String>("abc");
              ~~~
              

            - It is important to note that a type argument must be a [reference type](https://hyperskill.org/learn/step/3492). [Primitive types](https://hyperskill.org/learn/step/3492) like int or double are invalid type arguments. 

            - Java 7 使得可以用一个空的 type arguments 集合来替换调用 generic class 的 constructor 所需的 type arguments，只要 compiler 能从上下文中 *infer* 这些 type arguments。

            - 
              ~~~
              GenericType<Integer> obj1 = new GenericType<>(10);
              
              GenericType<String> obj2 = new GenericType<>("abc");
              ~~~
              

            - 在之后的所有示例中，我们将使用这种格式。

            - The pair of angle brackets `<>` is informally called the *diamond operator.*

            - 有时，[declaring](https://hyperskill.org/learn/step/3492) 一个 generic type 的 variable 可能很冗长且难以阅读。从 Java 10 开始，我们可以写 `var` 而不是具体类型，以强制基于所赋值类型的自动 [type inference](https://hyperskill.org/learn/step/3492)。

            - 
              ~~~
              var obj3 = new GenericType<>("abc");
              ~~~
              

            - 在我们创建了具有指定 type argument 的 object 之后，我们可以调用该 class 中接受或返回 type parameter 的 methods：

            - 
              ~~~
              Integer number = obj1.get(); // 10
              String string = obj2.get();  // "abc"
              
              System.out.println(obj1.set(20));    // prints the number 20
              System.out.println(obj2.set("def")); // prints the string "def"
              ~~~
              

            - 如果一个 class 有多个 type parameters，我们在创建 instances 时需要指定所有这些 type parameters：

            - 
              ~~~
              GenericType<Type1, Type2, ..., TypeN> obj = new GenericType<>(...);
              ~~~
              

          - Custom generic array

            - 作为一个更复杂的示例，让我们考虑下面这个 class，它表示一个 generic immutable array。它有一个 field 用于存储 `T` 类型的 items，一个 constructor 用于设置 items，一个 method 用于通过 index 获取 item，以及另一个 method 用于获取 internal array 的 length。这个 class 是 immutable 的，因为它没有提供修改 items array 的 methods。

            - 
              ~~~
              public class ImmutableArray<T> {
              
                  private final T[] items;
              
                  public ImmutableArray(T[] items) {
                      this.items = items.clone();
                  }
              
                  public T get(int index) {
                      return items[index];
                  }
              
                  public int length() {
                      return items.length;
                  }
              }
              ~~~
              

            - 这个 class 表明，一个 generic class 可以拥有完全不使用 parameter type 的 methods（如 length）。

            - 下面的代码创建 `ImmutableArray` 的一个 instance 来存储三个 strings，然后将这些 items 输出到 standard output。

            - 
              ~~~
              var stringArray = new ImmutableArray<>(new String[] {"item1", "item2", "item3"});
              
              for (int i = 0; i < stringArray.length(); i++) {
                  System.out.print(stringArray.get(i) + " ");
              }
              ~~~
              

            - 可以用任何 reference type 来 parameterize `ImmutableArray`，包括 arrays、standard classes 或你自己的 classes。

            - 
              ~~~
              var doubleArray = new ImmutableArray<>(new Double[] {1.03, 2.04});
              
              MyClass obj1 = ..., obj2 = ...; // suppose, you have two objects of your custom class
              
              var array = new ImmutableArray<>(new MyClass[] {obj1, obj2});
              ~~~
              

            - 在上面的示例中，我们使用了 `var` 以节省空间。我们本可以显式指定类型，而不是使用 var，例如 `ImmutableArray<String> stringArray = ...;` 等等。

          - Conclusion

            - 一个 class 可以声明一个或多个 type parameters，并在 class body 内部将它们用作 fields、method arguments、[return values](https://hyperskill.org/learn/step/3492) 和 [local variables](https://hyperskill.org/learn/step/3492) 的类型。在这种情况下，这个 class 并不知道它所操作的 concrete type。在创建这个 class 的 instances 时必须指定 concrete type。这种方法允许你编写能够以相同方式处理许多不同 types 的 classes 和 methods。

            - 请记住，只有 reference type（array、standard class、custom class）才能用作 generics 的 concrete type。这意味着在创建 generic class 的 object 时，我们使用 [wrapper classes](https://hyperskill.org/learn/step/3492)（如 `Integer`、`Double`、`Boolean` 等等）而不是 primitive types。
