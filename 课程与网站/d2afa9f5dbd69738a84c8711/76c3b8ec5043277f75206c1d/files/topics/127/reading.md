# Keyword "super"

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Building class hierarchies

###### Keyword "super"

            - 有时当我们定义一个新的 subclass 时，我们需要访问它的 superclass 的 members 或 constructors。Java 提供了一个特殊 keyword `super` 来做这件事。这个 keyword 可以用于几种情况：

              - 访问 parent class 的 [instance fields](https://hyperskill.org/learn/step/3588)；

              - 调用 parent class 的 methods；

              - 调用 parent class 的 constructors（no-arg 或 parameterized）。

            - 让我们用例子来考虑所有这些情况。

            - 访问 superclass fields 和 methods

              - keyword `super` 可以用来访问 superclass 的 [instance methods](https://hyperskill.org/learn/step/3588) 或 fields。在某种意义上，它类似于 keyword `this`，但它指的是 immediate parent class object。

              - 如果 subclass 的 members 与 superclass 的 members 名称不同，那么 keyword `super` 是可选的。否则，使用 `super` 是访问 base class 中 hidden（同名）members 的正确方式。

              - **Example.** 有两个 classes：`SuperClass` 和 `SubClass`。每个 class 都有一个 field 和一个 method。

              - 
                ~~~
                class SuperClass {
                    
                    protected int field;
                
                    protected int getField() {
                        return field;
                    }
                    
                    protected void printBaseValue() {
                        System.out.println(field);
                    }
                }
                
                class SubClass extends SuperClass {
                    
                    protected int field;
                
                    public SubClass() {
                        this.field = 30;  // It initializes the field of SubClass
                        field = 30;       // It also initializes the field of SubClass
                        super.field = 20; // It initializes the field of SuperClass
                    }
                
                    /**     
                     * It prints the value of SuperClass and then the value of SubClass
                     */
                    public void printSubValue() {
                        super.printBaseValue(); // It invokes the method of SuperClass, super is optional here
                        System.out.println(field);
                    }
                }
                ~~~
                

              - 在 `SubClass` 的 constructor 中，superclass field 使用 keyword `super` 进行初始化。我们在这里需要使用这个 keyword，因为 subclass field 隐藏了同名的 base class field。

              - 在 method `printSubValue` 的 body 中，调用了 superclass method `printBaseValue`。这里，keyword `super` 是可选的。当 subclass method 与 base class 中的 method 同名时，它是必需的。这种情况将在关于 [overriding](https://hyperskill.org/learn/step/3588) 的主题中考虑。

            - 调用 superclass constructor

              - Constructors 不会被 subclasses 继承，但可以使用 keyword `super` **with parentheses** 从 subclass 调用 superclass constructor。我们也可以向 superclass constructor 传递一些 arguments。

              - 两个要点：

                - 调用 `super(...)` 必须是 subclass constructor 中的第一条 statement，否则代码无法被 compiled；

                - subclass 的 default constructor 会自动调用 superclass 的 no-argument constructor。

              - **Example.** 这里有两个 classes `Person` 和 `Employee`。第二个 class extends 第一个。每个 class 都有一个 constructor 来初始化 fields。

              - 
                ~~~
                class Person {
                
                    protected String name;
                    protected int yearOfBirth;
                    protected String address;
                
                    public Person(String name, int yearOfBirth, String address) {
                        this.name = name;
                        this.yearOfBirth = yearOfBirth;
                        this.address = address;
                    }
                
                    // getters and setters
                }
                
                class Employee extends Person {
                
                    protected Date startDate;
                    protected Long salary;
                
                    public Employee(String name, int yearOfBirth, String address, Date startDate, Long salary) {
                        super(name, yearOfBirth, address); // invoking a constructor of the superclass
                        
                        this.startDate = startDate;
                        this.salary = salary;
                    }
                
                    // getters and setters
                }
                ~~~
                

              - 在所提供的例子中，class `Employee` 的 constructor 调用 parent class constructor 来为传入的 fields 赋值。在某种程度上，它类似于使用 `this()` 处理多个 constructors。
