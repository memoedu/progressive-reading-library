# toString()

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### The base class

###### toString()

            - 使用默认的 toString

              - 根 Java 类 `Object` 有 `toString()` method 来获取一个对象的 string representation。如果你希望有一个 string representation，就在你的类中 override 这个 method。

              - 首先，让我们考虑一个基于 `Object` class 提供的默认 `toString()` implementation 的示例。

              - 这是 `Account` class。它有三个 fields 和一个 constructor。

              - 
                ~~~
                class Account {
                
                    private long id;
                    private String code;
                    private Long balance;
                
                    public Account(long id, String code, Long balance) {
                        this.id = id;
                        this.code = code;
                        this.balance = balance;
                    }
                    
                    // getters and setters
                }
                ~~~
                

              - 让我们创建这个 class 的一个 instance，并获取那个 instance 的 string representation：

              - 
                ~~~
                Account account = new Account(1121, "111-123", 400_000L);
                
                String accString = account.toString(); // org.demo.example.Account@27082746
                ~~~
                

              - 像 `org.demo.example.Account@27082746` 这样的 string 并不完全是我们想看到的。我们这里得到的是完整的 class name 和这个对象的 hashcode。这是 method `toString()` 的默认 behavior。

            - 在声明一个 class 时 Overriding toString

              - 如果我们想在对象的 string representation 中包含 fields，就应该 override `toString()` method 的标准 behavior。

              - 这里是 `Account` class 的另一个版本，其中我们 override 了 `toString()` method：

              - 
                ~~~
                class Account {
                
                    private long id;
                    private String code;
                    private Long balance;
                
                    public Account(long id, String code, Long balance) {
                        this.id = id;
                        this.code = code;
                        this.balance = balance;
                    }
                    
                    // getters and setters
                
                    @Override
                    public String toString() {
                        return "Account{id=" + id + ",code=" + code + ",balance=" + balance + "}";
                    }
                }
                ~~~
                

              - 让我们创建这个 class 的一个 instance，并获取那个 instance 的 string representation： 

              - 
                ~~~
                Account account = new Account(1121, "111-123", 400_000L);
                
                String accString = account.toString(); // Account{id=1121,code=111-123,balance=400000}
                ~~~
                

              - 与默认的 string representation 相比，这个给了我们更多关于这个对象及其 attributes 的信息。

              - String representations 对于 debugging 和 logging 非常有用。你可以使用 `toString()` method 在标准输出中显示一个对象的 string representation：

              - 
                ~~~
                // option 1
                System.out.println(account.toString());
                
                // option 2
                System.out.println(account);
                ~~~
                

              - 一些现代的 IDEs，例如 *IntelliJ IDEA*，允许自动生成被 override 的 `toString()` method。如果你的 class 有很多 fields，这非常方便。

            - 在 subclassing 时 Overriding toString

              - 如果你有一个 class hierarchy，你也可以 override `toString()`。

              - 这里是一个包含两个 classes 的 hierarchy：

                - `Person`，带有一个 string field `name`；

                - `Employee`，它 extends `Person` 并添加了 field `salary`。

              - 
                ~~~
                class Person {
                
                    protected String name;
                
                    public Person(String name) {
                        this.name = name;
                    }
                
                    @Override
                    public String toString() {
                        return "Person{name=" + name + "}";
                    }
                }
                
                class Employee extends Person {
                
                    protected long salary;
                
                    public Employee(String name, long salary) {
                        super(name);
                        this.salary = salary;
                    }
                
                    @Override
                    public String toString() {
                        return "Employee{name=" + name + ",salary=" + salary + "}";
                    }
                }
                ~~~
                

              - 在处理 hierarchies 时，将 class name 包含在 string representation 中被认为是一种 good practice。

              - 让我们创建这两个 classes 的对象，并将它们作为 strings 打印出来：

              - 
                ~~~
                Person person = new Person("Helena");
                Employee employee = new Employee("Michael", 10_000);
                
                System.out.println(person);   // Person{name=Helena}
                System.out.println(employee); // Employee{name=Michael,salary=10000}
                ~~~
                

            - override toString 时可能的问题

              - override `toString()` method 到目前为止看起来非常简单，但如果你的 class 有一个另一个 class 作为 field 的 type 呢？有时它可能引起 error。

              - 看下面这个带有 `Person` 和 `Passport` classes 的 example。为了让代码更紧凑，我们不在代码中包含 getters 和 setters。

              - 
                ~~~
                class Person {
                
                    private String name;
                    private Passport passport;
                    
                    // getters and setters
                    
                    @Override
                    public String toString() {
                        return "Person{name='" + name + ",passport=" + passport + "}";
                    }
                }
                
                class Passport {
                    
                    private String country;
                    private String number;
                    
                    // getters and setters
                
                    @Override
                    public String toString() {
                        return "Passport{country=" + country + ",number=" + number + "}";
                    }
                }
                ~~~
                

              - 
                 如果一个人没有 passport（`null`），string representation 将包含 `null`。

              - 这里是一个两个 objects 的 example。

              - 
                ~~~
                Passport passport = new Passport();
                passport.setNumber("4343999");
                passport.setCountry("Austria");
                
                Person person = new Person();
                person.setName("Michael");
                System.out.println(person);  // first print
                
                person.setPassport(passport);
                System.out.println(person);  // second print
                ~~~
                

              - 这段代码打印：

              - 
                ~~~
                Person{name=Michael,passport=null} // first print
                Person{name=Michael, passport=Passport{country=Austria, number=4343999}} // second print
                ~~~
                

              - 它运行得非常好，这里没有问题！但如果 passport 有指向 person 的 backward reference，并试图获取 person 的 string representation 呢？

              - 让我们向 class `Passport` 添加以下 field 和相应的 setter：

              - 
                ~~~
                private Person owner;
                ~~~
                

              - 让我们也按如下方式修改 `toString()` method：

              - 
                ~~~
                @Override
                public String toString() {
                    return "Passport{country=" + country + ",number=" + number + ",owner=" + owner + "}";
                }
                ~~~
                

              - 当我们创建两个 objects 时，让我们把 owner 设置为 passport：

              - 
                ~~~
                passport.setOwner(person);
                
                ~~~
                

              - 现在我们遇到了大问题——程序试图获取 person 的 string representation，而它包含 passport 的 string representation，后者又包含 person 的 string representation。它导致 `java.lang.StackOverflowError`。

              - 有几种方法可以修复这种情况：

                - 不要在 `toString()` method 中包含由你的 classes 表示的 fields；

                - 从其中一个 class 中排除 `toString()` method 中的 field。

              - 所以，在 `toString` method 中包含 fields 时要小心。考虑 classes 之间的 references。如果你不需要任何信息，最好排除它。从长远来看，这会让你免于 fatal mistakes。
