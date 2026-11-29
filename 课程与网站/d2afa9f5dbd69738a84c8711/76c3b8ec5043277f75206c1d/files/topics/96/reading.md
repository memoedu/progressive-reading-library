# Objects and their properties

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Objects and their properties

            - 一个典型的 [object-oriented](https://hyperskill.org/learn/step/4727) program 由一组相互交互的 **objects** 组成。每个 object 都有自己与其他 object 分离的 state。每个 object 都是某个特定 class (type) 的 instance，这个 class 为其 objects 定义了 common properties 和 possible behavior。

            - 来自标准库的所有 classes（**`String`**、**`Date`**）以及由程序员定义的 classes 都是 **reference** **types**，这意味着这些类型的 [variables](https://hyperskill.org/learn/step/4727) 存储的是实际 objects 所在位置的 addresses。在这方面，comparison 和 assignment operations 对 objects 的工作方式与对 primitive types 不同。

            - 创建 objects

              - 关键字 **new** 创建一个特定 class 的 object。这里我们创建一个标准 string 并将其赋值给 variable **`str`**：

              - 
                ~~~
                String str = new String("hello");
                ~~~
                

              - variable **`str`** 存储一个指向 object **"hello"** 的 reference，该 object 位于 heap memory 中的某个位置。

              - 以同样的方式，我们可以创建我们所知道的任何 class 的 object。

              - 这里是一个描述医院信息系统中 patient 的 class：

              - 
                ~~~
                class Patient {
                    String name;
                    int age;
                }
                ~~~
                

              - 这里是这个 class 的一个 instance：

              - 
                ~~~
                Patient patient = new Patient();
                ~~~
                

              - 尽管 **`String`** 是一个标准 class 而 **`Patient`** 是我们自己的 class，这两个 classes 都是常规的 [reference types](https://hyperskill.org/learn/step/4727)。然而，这些 classes 之间存在很大的差异，我们将在下面讨论它。

            - objects 的 Immutability

              - 编程中有一个重要的概念叫做 **[immutability](https://hyperskill.org/learn/step/4727)**。Immutability 意味着一个 object 总是存储相同的 values。如果我们需要修改这些 values，我们应该创建一个新的 object。一个常见的例子是标准 **`String`** class。Strings 是 [immutable objects](https://hyperskill.org/learn/step/4727)，因此所有 string operations 都会产生一个新的 string。[Immutable types](https://hyperskill.org/learn/step/4727) 让你能够编写错误更少的程序。

              - class **`Patient`** 不是 immutable 的，因为可以更改 object 的任何 field。

              - 
                ~~~
                Patient patient = new Patient();
                
                patient.name = "Mary";
                patient.name = "Alice";
                ~~~
                

              - 在接下来的主题中，我们将了解现有的 immutable classes，并学习如何创建新的 immutable classes 以及何时使用它们。

            - 共享 references

              - 多个 variables 可以 refer 到同一个 object。

              - 
                ~~~
                Patient patient = new Patient();
                
                patient.name = "Mary";
                patient.age = 24;
                
                System.out.println(patient.name + " " + patient.age); // Mary 24
                
                Patient p = patient;
                
                System.out.println(p.name + " " + p.age); // Mary 24
                
                ~~~
                

              - 重要的是要理解，两个 variables refer 到内存中的同一份 data，而不是两个独立的 copies。由于我们的 class 是 mutable 的，我们可以使用这两个 references 来修改这个 object。

              - 
                ~~~
                patient.age = 25;
                System.out.println(p.age); // 25
                ~~~
                

            - Nullability

              - 与任何 reference type 一样，class type 的 variable 可以是 **null**，这意味着它尚未被 initialized。

              - 
                ~~~
                Patient patient = null;
                ~~~
                

              - 这是 Java 中 classes 可用的一项常见特性，因为它们是 reference types。

              - Attempting to access a reference that points to **null** will result in an **exception**. It indicates that you're trying to perform an operation on a non-existent object. We'll deal with this topic in the following topics.

            - 结论

              - 到目前为止，我们不仅已经使用过 standard library 中的一些 classes，还学习了 Java 如何允许我们创建自己的 classes。在本主题中，我们讨论了 custom classes 的 objects 与 standard library 的 objects 在本质上基于相同的 principles。

              - 请记住，由程序员定义的 classes 是 **reference types**。当 objects 由 **new** operator 创建时，它返回一个指向内存中已创建 objects 所在位置的 reference。借助这个 reference，我们可以访问 fields 并修改它们。多个 variables 可以通过一个 reference 指向同一个 object。也可以创建两个具有相同 field 内容的独立 objects。重要的是要理解，指向这类 objects 的 references 是不同的。然而，并非所有 objects 都允许在创建后改变其 state。这样的特性称为 **immutability**。
