# Static members

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Static members

            - 一个 class 中的所有 objects 共享相同的 fields 和 methods，尽管 object fields 的值通常不同。一个 class 也可以拥有对所有 objects 都通用的 fields 和 methods。我们将这些称为 [**static members**](https://hyperskill.org/learn/step/3534)**,** 用 `static` keyword [declared](https://hyperskill.org/learn/step/3534)。

            - Class variables

              - 一个 [**class variable**](https://hyperskill.org/learn/step/3534) **(**[**static field**](https://hyperskill.org/learn/step/3534)**)** 是用 `static` keyword declared 的一个 field。它可以持有任何 primitive 或 [reference type](https://hyperskill.org/learn/step/3534)，就像一个普通的 [instance field](https://hyperskill.org/learn/step/3534)。一个 static field 对该 class 的所有 instances 具有相同的值。它属于这个 class，而不是属于该 class 的一个 instance。

              - 如果你希望一个 class 的所有 instances 共享一个共同的值，比如一个 [global variable](https://hyperskill.org/learn/step/3534)，那么最好将它 declare 为 static。这种方法有助于节省内存，因为所有创建出来的 objects 共享一个 static variable 的单一副本。

              - 你可以通过 class name 直接 access static variables。要 access 一个 static field，你应该写：

              - 
                ~~~
                ClassName.fieldName;
                ~~~
                

              - 现在让我们看一个例子。这里有一个带有两个 public static variables 的 class：

              - 
                ~~~
                class SomeClass {
                
                    public static String staticStringField;
                
                    public static int staticIntField;
                }
                ~~~
                

              - 我们可以设置它们的值并获取它们：

              - 
                ~~~
                SomeClass.staticIntField = 10;
                SomeClass.staticStringField = "it's a static member";
                
                System.out.println(SomeClass.staticIntField); // It prints "10"
                System.out.println(SomeClass.staticStringField); // It prints "it's a static member"
                ~~~
                

              - 通常，declare **non-final** **public static fields** 不是一种好做法。在这种情况下，我们只是将它们用作示例。

              - 你也可以通过该 class 的一个 instance 来 access 一个 static field 的值。

              - 
                ~~~
                SomeClass.staticIntField = 30;
                
                SomeClass instance = new SomeClass();
                
                System.out.println(instance.staticIntField); // It prints "30"
                ~~~
                

              - 现在让我们深入一个更复杂的例子。这个 class 有一个名为 `lastCreated` 的 static field。这个 field 记录最后创建的 instance 的日期。

              - 
                ~~~
                public class SomeClass {
                
                    public static Date lastCreated;
                
                    public SomeClass() {
                        lastCreated = new Date();
                    }
                }
                ~~~
                

              - 每次创建一个新的 object 时，这个 static field 的值都会在 class constructor 中改变。

              - 下面的代码创建两个 instances 并打印中间结果：

              - 
                ~~~
                System.out.println(SomeClass.lastCreated);
                
                SomeClass instance1 = new SomeClass();
                System.out.println(SomeClass.lastCreated);
                
                SomeClass instance2 = new SomeClass();
                System.out.println(SomeClass.lastCreated); 
                ~~~
                

              - 这是我得到的结果：

              - 
                ~~~
                null
                Sun Aug 20 17:49:24 YEKT 2017
                Sun Aug 20 17:49:25 YEKT 2017
                ~~~
                

            - Class constants

              - 带有 `final` keyword 的 static fields 是 [**class constants**](https://hyperskill.org/learn/step/3534)，这意味着它们不能被改变。根据命名约定，constant fields 应始终用大写书写，并用下划线（`_`）分隔名称的各个部分。

              - 例如，标准 class `Math` 包含两个 static constants：

              - 
                ~~~
                public static final double E = 2.7182818284590452354;
                
                public static final double PI = 3.14159265358979323846;
                ~~~
                

              - Constants 通常是 public 的，但这并不是一条规则。

              - 为了看看它们如何工作，让我们 declare 一个名为 `Physics` 的 class，其中带有两个 static constants：

              - 
                ~~~
                class Physics {
                
                    /**
                     * The speed of light in a vacuum (m/s)
                     */
                    public static final long SPEED_OF_LIGHT = 299_792_458;
                
                    /**
                     * Electron mass (kg)
                     */
                    public static final double ELECTRON_MASS = 9.1093837e-31;
                }
                ~~~
                

              - 为了使用这些 constants，让我们写下面的代码：

              - 
                ~~~
                System.out.println(Physics.ELECTRON_MASS); // 9.1093837E-31
                System.out.println(Physics.SPEED_OF_LIGHT); // 299792458
                ~~~
                

              - 由于这些 fields 是 constants，我们无法改变它们的值。如果我们尝试这样做，就会得到一个 error：

              - 
                ~~~
                Physics.ELECTRON_MASS = 10; // compile-time error
                ~~~
                

            - Class methods

              - 一个 class 可以有 [**static methods**](https://hyperskill.org/learn/step/3534) 以及 static fields。这样的 methods 也被称为 [**class methods**](https://hyperskill.org/learn/step/3534)。一个 static method 可以通过 class name 被访问，并且不需要该 class 的一个 object。

              - Static methods 可以直接用 class name 调用。要访问一个 method，你应该写

              - 
                ~~~
                ClassName.staticMethodName(args);
                ~~~
                

              - 一个 static method 可以像普通的 instance method 一样有 arguments，也完全可以没有 arguments。但是，与 instance methods 不同，static methods 有几个特殊特性：

                - 一个 static method 只能访问 static fields，不能访问 non-static fields；

                - 一个 static method 可以调用另一个 static method，但它不能调用一个 [instance method](https://hyperskill.org/learn/step/3534)；

                - 一个 static method 不能引用 `this` keyword，因为在 static context 中没有 instance。

              - 然而，instance methods 可以访问 static fields 和 methods。

              - Static methods 常被用作 [**utility methods**](https://hyperskill.org/learn/step/3534)，这些对整个 project 来说都是相同的。举个例子，你可以创建一个只包含 static methods 的 class，用于执行典型的 math operations。

              - Java class library 为不同的 classes 提供了大量 static methods。这里只是其中的几个：

                - `Math` class 有很多 static methods，例如 `Math.min(a, b)`、`Math.abs(val)`、`Math.pow(x, y)` 等等；

                - `Arrays` class 有很多用于处理 arrays 的 static methods，例如 `toString(...)`；

                - `Long.valueOf(...)`、`Integer.parseInt(...)`、`String.valueOf(...)` 也是 static methods。

              - 这里有一个 class，它有一个 constructor、一个 static method 和一个 instance method。

              - 
                ~~~
                public class SomeClass {
                    
                    public SomeClass() {
                        invokeAnInstanceMethod(); // this is possible here
                        invokeAStaticMethod();    // this is possible here too
                    }
                    
                    public static void invokeAStaticMethod() { 
                        // it's impossible to invoke invokeAnInstanceMethod() here
                    }
                    
                    public void invokeAnInstanceMethod() { 
                        invokeAStaticMethod();  // this is possible
                    }
                }
                ~~~
                

              - 这个例子表明，你可以从 instance context（constructors 和 instance methods）调用一个 static method，但你不能从 static context 调用一个 instance method。

              - 从 static 的 method 调用一个 instance method 的唯一方式是把对这个 instance 的 reference 作为 argument 提供。你也可以创建其他 classes 的 objects，并以类似的方式调用它们的 methods。这里有一个例子：

              - 
                ~~~
                public static void invokeAStaticMethod(SomeClass someClassInstance) {
                
                    // calling instance method from static context by passing instance as an argument
                    someClassInstance.invokeAnInstanceMethod(); 
                
                    // calling instance and static methods of AnotherClass instance
                    AnotherClass anotherClassInstance = new AnotherClass();
                    anotherClassInstance.invokeAnotherClassInstanceMethod();
                    anotherClassInstance.invokeAnotherClassStaticMethod();
                }
                ~~~
                

              - 一个 static method 的例子是 `main` method。它应该始终是 static。

            - Conclusion

              - 在本主题中，我们讨论了 static fields 和 methods，以及一些可以使用它们的情形。重要的是要记住，static members 不能访问 object fields 的值，因为没有 instance context（`this`）。尽管如此，对于为整个 project 提供一组 common constants（连同 `final`）和 utility methods 来说，它们是一个不错的选择。我们将在接下来的主题中考虑使用 static members 的其他有用方式。
