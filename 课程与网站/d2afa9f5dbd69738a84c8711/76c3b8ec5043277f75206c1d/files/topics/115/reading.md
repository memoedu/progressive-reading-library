# Defining classes

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Defining classes

            - 当 programmers 在写一个 real program 时，他们使用 standard classes 作为 building blocks。然而，他们经常需要 declare 新的 program-specific classes，以更好地表示 domain area。在本主题中，我们将看到你如何在 Java 中创建一个 **custom class**。

            - Declaring 新的 classes

              - 一个新的 class 是用 `class` keyword 后跟 class 的 name 来 [declared](https://hyperskill.org/learn/step/3618) 的。例如，这就是你如何创建一个名为 `Nothing` 的 class：

              - 
                ~~~
                class Nothing {
                    // empty body
                }
                ~~~
                

              - 一个 class body 可以包含 fields、methods 和 constructors。**Fields** 存储 data，**methods** 定义 behavior，而 **constructors** 允许我们创建并初始化 class 的新 objects。并非所有 Java classes 都有 fields 和 methods，所以有时你会看到没有它们的 classes。

              - 一个 class 的 [source code](https://hyperskill.org/learn/step/3618) 被放在一个 `.java` file 中。通常，一个 source code file 只包含一个 class，并且与该 class 同名，但有时一个 file 可以包含更多 classes。

            - Writing fields

              - 一个 **field** 是一个存储 data 的 [variable](https://hyperskill.org/learn/step/3618)。它可以具有任何 type，包括 [primitive types](https://hyperskill.org/learn/step/3618)（int、float、boolean 等）和 classes（甚至同一个 class）。一个 class 可以拥有你需要的任意多个 fields。

              - 让我们 declare 一个 class `Patient`：

              - 
                ~~~
                /**
                 * The class is a "blueprint" for patients
                 */
                class Patient {
                
                    String name;
                    int age;
                    float height;
                }
                ~~~
                

              - 这个 class 表示 hospital information system 中的一个 patient。它有三个 fields，用于存储关于该 patient 的重要信息：`name`、`age` 和 `height`。class `Patient` 的所有 objects 都有相同的 fields，但它们的 values 对每个 object 可能不同。

            - Creating objects

              - 让我们使用 keyword **new** 创建 class `Patient` 的一个 **instance**：

              - 
                ~~~
                Patient patient = new Patient(); 
                ~~~
                

              - 当你创建一个新 object 时，每个 field 都用对应 type 的 [default value](https://hyperskill.org/learn/step/3618) 初始化。

              - 
                ~~~
                System.out.println(patient.name); // it prints null
                System.out.println(patient.age); // it prints 0
                ~~~
                

            - 创建同一个 class 的多个 objects

              - 下面的 program 创建 class `Patient` 的两个 objects，并打印关于它们的信息。

              - 
                ~~~
                public class PatientDemo {
                    
                    public static void main(String[] args) {
                        
                        Patient john = new Patient();
                        
                        john.name = "John";
                        john.age = 30;
                        john.height = 180;
                        
                        System.out.println(john.name + " " + john.age + " " + john.height);
                            
                        Patient alice = new Patient();
                
                        alice.name = "Alice";
                        alice.age = 22;
                        alice.height = 165;
                        
                        System.out.println(alice.name + " " + alice.age + " " + alice.height);
                    }
                }
                
                class Patient {
                
                    String name;
                    int age;
                    float height;
                }
                ~~~
                

              - 注意， 两个 classes 都被放在同一个名为 `PatientDemo.java` 的 file 中。如果我们把两个或更多 classes 放在同一个 `.java` file 中，其中只有一个可以被 declare 为 public，并且 `.java` file 的 name 必须与 `.java` file 中的 public class 匹配。

              - 在上面的 code 中，我们创建了两个 patients，John 和 Alice，定义了它们 fields 的 values，然后打印出关于它们的信息。因此，上面 code 的 output 是：

              - 
                ~~~
                John 30 180.0
                Alice 22 165.0
                ~~~
                

            - Summary

              - 在本主题中，我们学习了如何在 Java 中创建 classes。Custom classes 可能非常有用，因为它们允许你定义最适合你用途的 fields 和 methods。

              - Fields 保持 class 的 instances 的当前 state（data），并且它们的 values 对不同 instances 可以不同。你可以创建 class 的 objects，为它们的 fields 赋值，并在你的 programs 中使用这些 objects。总而言之，classes 是非常强大的工具，我们希望你能在你的 projects 中使用它们！
