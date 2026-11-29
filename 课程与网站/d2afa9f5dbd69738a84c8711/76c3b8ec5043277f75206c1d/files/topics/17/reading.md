# Initializing new instances. Constructor

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Initializing new instances. Constructor

            - **Constructors** 是特殊的 methods，它们 initialize 类的 **new object** 。当使用关键字 `new` 创建 instance 时，会调用类的 constructor。

            - constructor 与其他 methods 的不同之处在于：

              - 它与包含它的类具有相同的 name；

              - 它没有 return type（甚至没有 `void`）。

            - Constructors initialize 类的 **instances**（objects）。当 object 被创建时，它们为 fields 设置 values。此外，constructors 可以接受 parameters，以便用给定的 values 来 initializing fields。

            - 使用 constructors

              - 这里有一个名为 `Patient` 的类。该类的 object 具有 name、age 和 height。该类有一个带有 3 个 parameters 的 constructor，用于以特定的 values 来 initialize objects。

              - 
                ~~~
                class Patient {
                
                    String name;
                    int age;
                    float height;
                
                    public Patient(String name, int age, float height) {
                        this.name = name;
                        this.age = age;
                        this.height = height;
                    }
                }
                ~~~
                

              - 让我们进一步使用我们编写的 constructor 来创建该类的若干 instances：

              - 
                ~~~
                Patient patient1 = new Patient("Heinrich", 40, 182.0f);
                Patient patient2 = new Patient("Mary", 33, 171.5f);
                ~~~
                

              - 现在我们有两个 patients，Heinrich 和 Mary，它们具有相同的 fields，但这些 fields 的 values 不同。

            - 关键字 this

              - 在上面的示例中，`Patient` constructor 接受三个 parameters：

              - 
                ~~~
                this.name = name;
                this.age = age;
                this.height = height;
                ~~~
                

              - 为了 initialize 这些 fields，使用了关键字 `this`，它是对当前 object 的 reference。通常，当 instance [variable](https://hyperskill.org/learn/step/3535) 与 constructor 或 method 的 variable 共享相同的 name 时，会使用关键字 `this`。这个关键字有助于消除这些情况的歧义。

              - 如果你编写类似 `name = name` 的内容，这意味着你将 `name` variable 赋值给它自身，这当然没有任何意义。坦率地说，你可以通过给该 variable 赋予另一个 name 来简单地区分两个 objects，例如 `name = newName`。这并不被禁止，但被视为 bad practice，因为这些 variables 指向同一个东西。这些就是关键字 `this` 在 constructors、fields 和 methods 中极其有用的原因。没有额外的 variables 使代码看起来更清晰、更少过载。

            - Default 和 no-argument constructor

              - 编译器会自动为任何没有 constructors 的类提供 **a default no-argument constructor**。

              - 
                ~~~
                class Patient {
                
                    String name;
                    int age;
                    float height;
                }
                ~~~
                

              - 我们可以使用 no-argument default constructor 创建类 `Patient` 的 instance：

              - 
                ~~~
                Patient patient = new Patient();
                ~~~
                

              - 在这种情况下，所有 fields 都将被填充为其类型的 [default values](https://hyperskill.org/learn/step/3535)。

              - 如果你定义了一个特定的 constructor，则不会创建 default constructor。

              - 我们也可以定义一个不带任何 arguments 的 constructor，但用它来为类的 fields 设置 default values。例如，我们可以用 `"Unknown"` 来 initialize `name`：

              - 
                ~~~
                class Patient {
                
                    String name;
                    int age;
                    float height;
                
                    public Patient() {
                        this.name = "Unknown";
                    }
                }
                ~~~
                

              - 当任何 default value 都比 `null` 更好时，这样的 no-argument constructors 很有用。

            - 总结来说

              - 任何 Java class 都有一个 constructor 来 initialize objects；

              - 一个 constructor 与包含它的 class 具有相同的 name；

              - 一个 constructor 没有 return type，甚至没有 `void`；

              - 如果一个 class 没有 explicit constructors，Java compiler 会自动提供一个 default no-argument constructor；

              - 如果我们想引入新的 variables 来表示同一事物，使代码更清晰、更少被额外 variables 所累，就使用关键字 `this`。

            - 结论

              - **Constructors** 是特殊的方法，用于在使用 `new` 关键字创建 class objects 时 initialize 它们。它们与所属的 class 具有相同的 name，并且没有 return type（甚至没有 void）。Constructors 对于 initializing class objects 是必要的，并且可以接受 parameters 来用特定的值 initialize fields。在 constructor 中使用 `this` 关键字来引用当前对象。如果一个 class 没有 explicit constructors，Java compiler 会自动提供一个 default no-argument constructor。
                
                 
