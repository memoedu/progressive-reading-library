# Referencing subclass objects

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Building class hierarchies

###### Referencing subclass objects

            - 如你所知，在 Java 中，classes 被组织成一个 hierarchy，这允许我们以不同方式 refer to objects。一个从另一个 class 派生出来的 class 称为 subclass。subclass 所派生自的那个 class 称为 superclass。在本主题中，你将学习 refer to 一个 subclass object 的两种方式。你将了解何时使用 superclass reference 是个好主意，以及你应该记住哪些 restrictions。

            - 如何 refer to 一个 subclass object

              - 有两种方式 refer to 一个 subclass object：

              - **1. 使用 subclass reference**：你可以使用 subclass reference 来 refer to 它的 object；

              - **2. 使用 superclass reference**：你可以使用 superclass 的一个 [reference variable](https://hyperskill.org/learn/step/3585) 来 refer to 任何派生自该 superclass 的 subclass object，因为一个 subclass 是 superclass 的一个特殊情况。

              - 让我们考虑一个 class hierarchy 的例子。

              - 
                ~~~
                class Person {
                
                    protected String name;
                    protected int yearOfBirth;
                    protected String address;
                
                    // public getters and setters for all fields
                }
                
                class Client extends Person {
                
                    protected String contractNumber;
                    protected boolean gold;
                
                    // public getters and setters for all fields
                }
                
                class Employee extends Person {
                
                    protected Date startDate;
                    protected Long salary;
                
                    // public getters and setters for all fields
                }
                
                ~~~
                

              - 如你所知，所展示的每个 class 都有一个 default no-args constructor。

              - 现在让我们看看 reference 的两种方法在实际中的表现。

              - 1. **Subclass reference**。我们可以使用 constructor 创建 subclasses 的 instances：

              - 
                ~~~
                Person person = new Person(); // the reference is Person, the object is Person
                Client client = new Client(); // the reference is Client, the object is Client
                Employee employee = new Employee(); // the reference is Employee, the object is Employee
                ~~~
                

              - 在这种情况下，我们使用了 **subclass references**，因为 references 的类型和所创建的 object 是相同的。

              - 2. **Superclass reference**。当使用 constructor 创建 objects 时，我们可以使用对 superclass 的 reference 来 refer to 一个 subclass object：

              - 
                ~~~
                Person client = new Client(); // the reference is Person, the object is Client
                Person employee = new Employee(); // the reference is Person, the object is Employee
                
                ~~~
                

              - 在这种情况下，我们使用了 **superclass reference**，因为 references 具有 superclass 的类型，而所创建 objects 的实际类型是 subclasses。

              - 记住：

                - 你不能将一个 subclass 的 object assign 给另一个 subclass 的 reference，因为它们不互相 inherit：

              - 
                ~~~
                Client whoIsIt = new Employee(); // it's impossible
                ~~~
                

                - 你不能将 parent class 的 object assign 给它的 subclass 的 reference：

              - 
                ~~~
                Client client = new Person(); // it's impossible too
                ~~~
                

              - 基本规则是这样的：
                如果 class A 是 class B 的 superclass，且 class B 是 class C 的 superclass，那么 class A 的一个 variable 可以 reference 任何派生自该 class 的 object（例如，class B 和 class C 的 objects）。这是可能的，因为每个 subclass object 都是其 superclass 的一个 object，但反之则不然。

            - 通过 superclass reference 访问 fields 和 methods

              - 我们可以对任何派生自它的 subclass object 使用 superclass reference。然而，我们无法通过 base class reference 访问 subclass 的特定 members。我们只能访问 object 中由 reference 的类型所定义的那些 members。

              - 这里有一个例子；在所考虑的 hierarchy 中，每个 class 都有 getters 和 setters，以便从外部访问 protected fields。

              - 
                ~~~
                Person employee = new Employee();
                
                employee.setName("Ginger R. Lee"); // Ok
                employee.setYearOfBirth(1980); // Ok
                employee.setSalary(30000); // Compile-time error, the base class "doesn't know" about the method
                
                ~~~
                

              - superclass `Person` 没有 class `Employee` 的 method `setSalary`。你不能通过 superclass reference invoke 该 method。同样的规则也适用于 fields。

            - 在 superclass 和 subclass 之间进行 Casting

              - 你总是可以把一个 subclass 的 object cast 到它的 superclass。也可能把一个 superclass 类型的 object cast 到一个 subclass，但仅当这个 object 是 this subclass 的一个 instance 时才可能，否则会抛出 `ClassCastException`。在把一个 class cast 到它的 subclass 时要小心。

              - 
                ~~~
                Person person = new Client();
                
                Client clientAgain = (Client) person; // it's ok
                Employee employee = (Employee) person; // the ClassCastException occurs here
                
                ~~~
                

              - 在成功地把一个 superclass cast 到一个 subclass 之后，我们可以访问 subclass-specific members。

            - 何时使用 superclass reference

              - 在实践中何时使用 superclass reference 可能并不那么明显。此外，使用 superclass reference 会对访问 class members 施加一些限制。有两种常见情况：

                - 处理一个由来自同一 hierarchy 但具有不同 types 的 objects 组成的 array（或另一个 collection）；

                - 一个 method，它接受 base class 的一个 object，但也能处理它的 subclasses 的 objects。

              - 我们所做的是把这两种情况合并成一个示例。我们名为 `printNames` 的 method 接受一个 `Person` 的 array 并显示 names。

              - 
                ~~~
                public static void printNames(Person[] persons) {
                    for (Person person : persons) {
                        System.out.println(person.getName());
                    }
                }
                ~~~
                

              - 这个 method 将适用于一个包含 `Person`、`Client` 和 `Employee` objects 的 array。

              - 
                ~~~
                Person person = new Employee();
                person.setName("Ginger R. Lee");
                
                Client client = new Client();
                client.setName("Pauline E. Morgan");
                
                Employee employee = new Employee();
                employee.setName("Lawrence V. Jones");
                
                Person[] persons = {person, client, employee};
                
                printNames(persons);
                ~~~
                

              - 输出与我们所期望的完全一致：

              - 
                ~~~
                Ginger R. Lee
                Pauline E. Morgan
                Lawrence V. Jones
                ~~~
                

              - 如你所见，base class references 在一些实际情况下有应用。使用 superclass references 的其他情况将在与 **polymorphism** 相关的 topics 中考虑。

            - 结论

              - 你可以用两种方式引用一个 subclass object，使用 subclass 或 superclass reference。一个 superclass reference 可用于它的任何 subclass objects，但你不能把一个 parent class 的 object 赋给它的 subclass 的 reference。记住，当用 superclass reference 引用 objects 时，你不能 invoke 一个 subclass 的 methods 和 fields。

              - 你总是可以把一个 subclass 的 object cast 到一个 superclass——反之亦然，但仅当这个 object 确实是这个 subclass 的一个 instance 时。

              - 在实践中，当处理一个由具有相同 parent class 的 objects 组成的 array 时，或者当存在一个接受 base class 的一个 object 的 method 时，一个 superclass reference 可以被成功应用。你将在与 polymorphism 相关的 topics 中了解 superclass references 的其他情况。
