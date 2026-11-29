# Polymorphism

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Overriding methods

###### Polymorphism

            - 一般来说，**polymorphism** 意味着某个东西（一个 object 或另一个 entity）具有许多 forms。

            - Java 提供两种类型的 polymorphism：**static (**[**compile**](https://hyperskill.org/learn/step/3587)**-time)** 和 **dynamic** **(run-time)** polymorphism。第一种通过 [**method overloading**](https://hyperskill.org/learn/step/3587) 实现，第二种基于 inheritance 和 [**method overriding**](https://hyperskill.org/learn/step/3587)。

            - 更理论化的 approach 将 polymorphism 细分为几种根本不同的 types：

              - **Ad-hoc polymorphism** 指的是可以应用于不同 types 的 arguments、但根据所应用到的 argument 的 type 而表现不同的 polymorphic functions。Java 以 **method overloading** 的形式支持它。

              - [**Subtype polymorphism**](https://hyperskill.org/learn/step/3587)（也称为 subtyping）是在允许使用 base class 的 instance 时使用 subclass 的 instance 的一种可能性。

              - **Parametric polymorphism** 是指代码编写时不提及任何 specific type，因而可以透明地与任意数量的 new types 一起使用。Java 以 **generics** 或 **generic programming** 的形式支持它。

            - 在本主题中，我们只考虑 **subtype (**[**runtime**](https://hyperskill.org/learn/step/3587)**) polymorphism**，它广泛用于 [object-oriented](https://hyperskill.org/learn/step/3587) programming。

            - Runtime polymorphic behavior

              - 提醒一下：*method overriding* 是指 subclass 用相同的 signature 重新定义 superclass 的 method。

              - Run-time polymorphism 依赖两条原则：

                - superclass 的 reference variable 可以引用任何 subtype object；

                - superclass 的 method 可以在 subclass 中被 overridden。

              - 当通过 superclass 的 reference variable 调用一个 overridden method 时，run-time polymorphism 就会起作用。 Java 在 runtime 根据被引用的 object 的 type（而不是 reference 的 type）决定执行哪个版本的 method（superclass/subclasses）。它使用一种称为 [**dynamic method dispatching**](https://hyperskill.org/learn/step/3587) 的机制。

              - **Example.** 这里，你可以看到一个 class hierarchy。superclass `MythicalAnimal` 有两个 subclasses：`Chimera` 和 `Dragon`。base class 有一个 method `hello`。两个 subclasses 都 override 这个 method。

              - 
                ~~~
                class MythicalAnimal {    
                
                    public void hello() {
                        System.out.println("Hello, I'm an unknown animal");
                    }
                }
                
                class Chimera extends MythicalAnimal {
                    @Override
                    public void hello() {
                        System.out.println("Hello! Hello!");
                    }
                }
                
                class Dragon extends MythicalAnimal {
                    @Override
                    public void hello() {
                        System.out.println("Rrrr...");
                    }
                }
                ~~~
                

              - 我们可以创建一个指向 class `MythicalAnimal` 的 reference，并把 subclass object 赋给它：

              - 
                ~~~
                MythicalAnimal chimera = new Chimera();
                MythicalAnimal dragon = new Dragon();
                MythicalAnimal animal = new MythicalAnimal();
                ~~~
                

              - 我们也可以通过 base class references 调用 overridden methods：

              - 
                ~~~
                chimera.hello(); // Hello! Hello!
                dragon.hello(); // Rrrr...
                animal.hello(); // Hello, I'm an unknown animal
                ~~~
                

              - 因此，method call 的结果取决于 instance 的实际 type，而不是 [reference type](https://hyperskill.org/learn/step/3587)。这是 Java 中的一种 polymorphic feature。JVM 为每个 variable 中所引用的 object 调用适当的 method。

              - Subtype polymorphism 允许一个 class 指定 methods，这些 methods 将对其所有 subclasses 都是 common 的。Subtype polymorphism 还使 subclasses 能够 override 那些 methods 的 implementations。与 [abstract methods](https://hyperskill.org/learn/step/3587) 和 interfaces（你稍后会学到）一起，subtype polymorphism 是一个 fundamental object-oriented design concept。

            - 一个 class hierarchy 内的 Polymorphism

              - 同样的事情也适用于那些仅在一个 hierarchy 内使用、无法从外部访问的 methods。

              - 在下面的例子中，我们有一个 files 的 hierarchy 。parent class `File` 表示 file system 中单个 file 的 description。它有一个名为 `ImageFile` 的 subclass。它 override 了 parent class 的 method `getFileInfo`。

              - 
                ~~~
                class File {
                
                    protected String fullName;
                
                    // constructor with a single parameter
                
                    // getters and setters
                
                    public void printFileInfo() {
                        String info = this.getFileInfo(); // here is polymorphic behavior!!!
                        System.out.println(info);
                    }
                
                    protected String getFileInfo() {
                        return "File: " + fullName;
                    }
                }
                
                class ImageFile extends File {
                
                    protected int width;
                    protected int height;
                    protected byte[] content;
                
                    // constructor
                
                    // getters and setters
                
                    @Override
                    protected String getFileInfo() {
                        return String.format("Image: %s, width: %d, height: %d", fullName, width, height); 
                    }
                }
                ~~~
                

              - parent class 有一个 public method `printFileInfo` 和一个 protected method `getFileInfo`。第二个 method 在 subclass 中被 overridden，但 subclass 没有 override 第一个 method。

              - 让我们创建一个 `ImageFile` 的 instance 并将其赋给一个 `File` 的 variable。

              - 
                ~~~
                File img = new ImageFile("/path/to/file/img.png", 480, 640, someBytes); // assigning an object
                ~~~
                

              - 现在，当我们 call method `printFileInfo` 时，它 invokes method `getFileInfo` 的 overridden version。

              - 
                ~~~
                img.printFileInfo(); // It prints "Image: /path/to/file/img.png, width: 480, height: 640"
                ~~~
                

              - 因此，**run-time polymorphism** 允许你 invoke 一个 subclass 的 overridden method，而持有对 base class 的 reference。
