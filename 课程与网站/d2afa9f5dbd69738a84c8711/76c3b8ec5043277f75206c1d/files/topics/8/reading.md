# Inheritance

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Building class hierarchies

###### Inheritance

            - **Inheritance** 是一种 mechanism，用于从另一个 class（base class）derive 出一个新的 class。这个新的 class acquires base class 的某些 fields 和 methods。Inheritance 是 [object-oriented](https://hyperskill.org/learn/step/3583) programming 的主要 principles 之一。它 allows developers 构建方便的 class hierarchies 并 reuse 已有的 code。

            - Extending classes

              - 说到 inheritance，有几个术语。从另一个 class **derived** 出来的 class 称为 **subclass**（它也被称为 **derived class**、**extended class** 或 **child class**）。subclass 由之 derive 出来的那个 class 称为 **superclass**（也是 **base class** 或 **parent class)**。

              - 要从另一个 class derive 出一个新的 class，使用关键字 `extends`。常见 syntax 如下所示。

              - 
                ~~~
                class SuperClass { }
                
                class SubClassA extends SuperClass { }
                
                class SubClassB extends SuperClass { }
                
                class SubClassC extends SubClassA { }
                ~~~
                

              - 关于 Java 中的 inheritance，有几个要点：

                - Java 不支持 multiple-class inheritance，也就是说一个 class 只能从单个 superclass inherit；

                - 一个 class hierarchy 可以有多个 levels（class `C` 可以 extend class `B`，而后者又 extend class `A`）；

                - 一个 superclass 可以有不止一个 subclass。

              - 一个 subclass inherits superclass 的所有 public 和 protected fields 和 methods。一个 subclass 也可以 add 新的 fields 和 methods。inherited 的和 added 的 members 将以相同的方式使用。

              - 一个 subclass 不会从 superclass inherit [private fields](https://hyperskill.org/learn/step/3583) 和 methods。不过，如果 superclass 有 public 或 protected methods 用于访问它的 private fields，那么这些 members 可以在 subclasses 内部使用。

              - Constructors 不会被 inherit，但 superclass 的 constructor 可以从 subclass 使用特殊关键字 `super` 来 invoke。这个关键字在另一个主题中有更详细的讨论。

              - 如果你希望 base class 的 members 可以从所有 subclasses 访问，但不能从外部 code 访问（同一 package 除外），请使用 access modifier `protected`。

              - **Inheritance** 表示 **IS-A** relationship。base class 表示一般的，而 subclass 表示特殊的或具体的。

            - 一个 class hierarchy 的示例

              - 让我们考虑一个更形象的示例。一家 telecommunication company 服务于 clients。它有一个小 staff，只由 managers 和 programmers 组成。让我们考虑一个 class hierarchy，用于与公司活动相关的人（包括 clients）。

              - 首先，我们把这个 hierarchy 呈现为一张图。一个 arrow 表示一个 class extends 另一个 class。

              - ![](../../media/747dde7c291954ff8234ce71efca6994e4f199bb80a67548f31312ededc7485e.png)

              - **这家 telecommunication company 的 class hierarchy**

                - base class `Person` 有用于存储 common data 的 fields：name、year of birth 和 address；

                - class `Client` 有额外的 fields 用于存储 contract number 和 status（gold 与否）；

                - class `Employee` 存储在该公司工作的 start date 和 salary；

                - 这个 class `Programmer` 有一个 array，包含一个 programmer 使用的 programming languages；

                - 这个 class `Manager` 可能有一个 dazzling smile。

              - 让我们看看这段 code：

              - 
                ~~~
                class Person {
                    protected String name;
                    protected int yearOfBirth;
                    protected String address;
                
                    // public getters and setters for all fields here
                }
                
                class Client extends Person {
                    protected String contractNumber;
                    protected boolean gold;
                
                    // public getters and setters for all fields here
                }
                
                class Employee extends Person {
                    protected Date startDate;
                    protected Long salary;
                
                    // public getters and setters for all fields here
                }
                
                class Programmer extends Employee {
                    protected String[] programmingLanguages;
                
                    public String[] getProgrammingLanguages() {
                        return programmingLanguages;
                    }
                
                    public void setProgrammingLanguages(String[] programmingLanguages) {
                        this.programmingLanguages = programmingLanguages;
                    }
                }
                
                class Manager extends Employee {
                    protected boolean smile;
                
                    public boolean isSmile() {
                        return smile;
                    }
                
                    public void setSmile(boolean smile) {
                        this.smile = smile;
                    }
                }
                ~~~
                

              - 这个 hierarchy 有两层 inheritance，总共五个 classes。所有 fields 都是 `protected`，这意味着它们对 subclasses 可见。每个 class 也有 public getters 和 setters，但其中一些在 code 中被跳过，因为这些 classes 使用默认的 no-argument constructor。

              - 让我们创建一个 `Programmer` class 的 object，并使用 inherited setters 填充 inherited fields。要读取 fields 的值，我们可以使用 inherited getters。

              - 
                ~~~
                Programmer p = new Programmer();
                
                p.setName("John Elephant");
                p.setYearOfBirth(1985);
                p.setAddress("Some street, 15");
                p.setStartDate(new Date());
                p.setSalary(500_000L);
                p.setProgrammingLanguages(new String[] { "Java", "Scala", "Kotlin" });
                
                System.out.println(p.getName()); // John Elephant
                System.out.println(p.getSalary()); // 500000
                System.out.println(Arrays.toString(p.getProgrammingLanguages())); // [Java, Scala, Kotlin]
                ~~~
                

              - 我们也可以创建所考虑的 hierarchy 中包含的任何 class 的 instance。

              - 所以， **inheritance** 为 code reuse 和编写方便的 hierarchies 提供了强大的 mechanism。现实世界中的许多事物都可以被模拟，比如从更 general 到更 particular 的 concept 的 hierarchies。

            - Final classes

              - 如果一个 class 用关键字 `final` 声明，它根本不能有 subclasses。

              - 
                ~~~
                final class SuperClass { }
                ~~~
                

              - 如果你尝试 extend 这个 class，就会出现 compile-time error。

              - 一些标准 classes 被声明为 final：`Integer`、`Long`、`String`、`Math`。它们不能被 extended。

            - Conclusion

              - **Inheritance** 允许你构建 class hierarchies，其中 subclasses（children）继承 superclass（parent）的一些 fields 和 methods。这样的 hierarchy 可以有多个 levels，但每个 class 只能 inherit 自一个 superclass。良好的 class hierarchy 有助于避免 code duplication，并使你的 program 更加 modular。如果一个 class 不应有 subclasses，它应被标记为 `final`。
