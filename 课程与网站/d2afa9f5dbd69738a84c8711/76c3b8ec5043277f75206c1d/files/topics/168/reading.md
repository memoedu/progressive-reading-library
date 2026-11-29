# Generics and Object

## Computer science

### Programming languages

#### Java

##### Code organization

###### Generic programming

###### Generics essentials

###### Generics and Object

          - 如你所知，**generics** 使我们能够在定义 classes（或 interfaces）和 methods 时 parameterize types。 [Parameterized types](https://hyperskill.org/learn/step/3493) 使得在处理不同的 concrete types 时可以 reuse 相同的 code。

          - 用 generics 进行 Reusing code

            - 让我们考虑一个名为 `GenericType` 的 [generic class](https://hyperskill.org/learn/step/3493)，它存储一个 "some type" 的 value。

            - 
              ~~~
              class GenericType<T> { 
              
                  private T t;
              
                  public GenericType(T t) {
                      this.t = t;
                  }
              
                  public T get() {
                      return t;
                  }
              }
              ~~~
              

            - 可以创建一个具有 concrete type 的 object（例如 `String`）：

            - 
              ~~~
              GenericType<String> instance1 = new GenericType<>("abc");
              String str = instance1.get();
              ~~~
              

            - 我们也可以创建具有其他 types（`Integer`、`Character`）的 instances，然后 invoke `get` method 来 access 内部 field。以这种方式，generics 允许我们使用相同的 class 和 methods 来处理不同的 types。

          - 用 Object 进行 Reusing code

            - 但还有另一种复用代码的方式。如果我们声明一个类型为 `Object` 的 field，就可以把任何 [reference type](https://hyperskill.org/learn/step/3493) 赋给它。这种方法在 Java 5 引入 generics 之前被广泛使用。

            - 下面的 class 演示了这个 concept：

            - 
              ~~~
              class NonGenericClass {
              
                  private Object val;
              
                  public NonGenericClass(Object val) {
                      this.val = val;
                  }
              
                  public Object get() {
                      return val;
                  }
              }
              ~~~
              

            - 现在我们可以用与前一个示例中相同的 string 创建这个 class 的 instance（见 `GenericType`）。

            - 
              ~~~
              NonGenericClass instance2 = new NonGenericClass("abc");
              ~~~
              

            - 也可以通过传入 `Integer`、`Character` 类型的 value 或任何其他 reference type 来创建 instance。

            - 以这种方式使用 `Object` class 允许我们 reuse 相同的 class 来存储不同的 [data types](https://hyperskill.org/learn/step/3493)。

          - generics 的优势：从 run-time 到 compile-time

            - 在 invoke `get()` method 之后，我们得到一个 `Object`，而不是一个 `String` 或一个 `Integer`。我们无法直接从该 method 得到一个 string。

            - 
              ~~~
              NonGenericClass instance2 = new NonGenericClass("abc");
              String str = instance2.get(); // Compile-time error: Incompatible types
              ~~~
              

            - 要取回 string，我们必须对 `String` class 执行显式的 typecast。

            - 
              ~~~
              String str = (String) instance2.get(); // "abc"
              ~~~
              

            - 这之所以有效，是因为传入了一个 string 到 `instance2`。但如果该 instance 不存储 string 呢？如果是这种情况，code 会 throw 一个 exception。这里有一个示例：

            - 
              ~~~
              NonGenericClass instance3 = new NonGenericClass(123);
              String str = (String) instance3.get(); // throws java.lang.ClassCastException
              ~~~
              

            - 现在我们可以看到 generics 相对于 `Object` class 的主要优势。因为不需要执行显式的 typecast，我们永远不会得到一个 [runtime exception](https://hyperskill.org/learn/step/3493)。如果我们做错了什么，我们可以在 compile time 看到它。

            - 
              ~~~
              GenericType<String> instance4 = new GenericType<>("abc");
                      
              String str = instance4.get(); // There is no typecasting here
              Integer num = instance4.get(); // It does not compile
              ~~~
              

            - 一个 [compile-time error](https://hyperskill.org/learn/step/3493) 会被程序员检测到，而不是程序的用户。因为 generics 让 compiler 负责 typecasting，所以与 `Object` class 相比，generics 既更安全也更灵活。 

          - 不指定 argument 类型的 Generics

            - 当你创建一个 generic class 的 instance 时，你可以选择完全不指定 argument type。

            - 
              ~~~
              GenericType instance5 = new GenericType("my-string");
              
              ~~~
              

            - 在这种情况下，该 class 的 field 是 `Object`，而 `get` method 也返回一个 `Object`。

            - 上面的 code 等价于下面这一行：

            - 
              ~~~
              GenericType<Object> instance5 = new GenericType<>("abc"); // it is parameterized with Object
              
              ~~~
              

            - 通常，由于与上面所呈现的相同问题，你不会使用由 `Object` parameterized 的 generics。只需记住这种可能性存在。

          - Conclusion

            - generics 和 Objects 都允许你编写 generalized code。然而，使用 `Object` 可能需要 explicit typecasting，这可能导致 error-prone code。generics 通过将 type-checking 职责转移给 Java [compiler](https://hyperskill.org/learn/step/3493) 来提供 type safety。
