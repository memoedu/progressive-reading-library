# Encapsulating object creation

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Creational patterns

###### Encapsulating object creation

          - 在 factories 中创建 objects

            - 有时我们有一个 classes 的 hierarchy，其中有一个 base class（或 interface）和几个 subclasses，而我们需要根据它的 type 创建一个新的 subclass object。与其在我们将使用这些 objects 的 client code 中写一个 `new` operator，不如把创建 objects 的代码封装在一个单独的地方，并从 client code 中调用它。这些地方被称为 **factories**，它们产生与同一 hierarchy 相关的 classes 的 instances。它们让我们能够简化 client code，并在新的 classes 被添加到 hierarchy 时保护它免受 changes。

            - 所以，一个 **factory** 是一种创建 objects 的方式，此时程序的一部分（一个 class 或一个 method）创建 objects，而另一部分处理它们。

            - 有几种 factories：**[static factory](https://hyperskill.org/learn/step/3577)**、**[simple factory](https://hyperskill.org/learn/step/3577)**、**[factory method](https://hyperskill.org/learn/step/3577)** 和 **[abstract factory](https://hyperskill.org/learn/step/3577)**。在本主题中，我们只研究前两个；它们通常被称为 *idioms* 而不是 [design patterns](https://hyperskill.org/learn/step/3577)。但后两个是真正的 design patterns，它们依赖与那些 idioms 相似的原则。

          - Static factory idiom

            - 作为一个例子，我们将考虑以下 computers 的 hierarchy：

            - 
              ~~~
              class Computer {
                  
                  private long ram;
                  private long cpu;
                  
                  // getters and setters
              }
              
              class PC extends Computer { 
                  
                  // additional members
              }
              
              class Laptop extends Computer { 
                  
                  // additional members
              }
              ~~~
              

            - **The static factory** 是我们可以写的最简单的 factory。它有一个 static method，用于创建 hierarchy 的 objects。这个 method 接受一个 required type 作为 string 或 enum argument，并通过 base class 返回一个对应的 subclass instance。

            - 为了创建新的 computers，我们调用 static factory 并传入一个 required type：

            - 
              ~~~
              class ComputerStaticFactory {
                  
                  public static Computer newInstance(String type) {
                      if (type.equals("Computer")) {
                          return new Computer();
                      } else if (type.equals("PC")) {
                          return new PC();
                      } else if (type.equals("Laptop")) {
                          return new Laptop();
                      }
                      return null; // if not a suitable type
                  }
              }
              ~~~
              

            - 根据传入的 type，一个合适的 [branch](https://hyperskill.org/learn/step/3577) 将会生效。我们也可以用 `switch` 写同样的内容。

            - 以下 client code 创建两个 computers：一个 laptop 和一个 PC：

            - 
              ~~~
              public class FactoryClient {
                  
                  public static void main(String args[]) {
                      
                      Computer pc = ComputerStaticFactory.newInstance("PC");
                      System.out.println(pc instanceof PC); // prints "true"
                     
                      Computer laptop = ComputerStaticFactory.newInstance("Laptop");
                      System.out.println(laptop instanceof Laptop); // prints "true"
                  }
              } 
              ~~~
              

            - 声明一个 extends `Computer` 的新 class，并修改 factory 以创建新 class 的 instances，这并不困难。

            - 有几种可能的 implementation features：

              - `ComputerStaticFactory` 的 method `newInstance` 接受一个 enum type 来限制可能的值；

              - 如果传入一个不合适的 type，method `newInstance` 会抛出一个 exception，而不是返回 `null`；

              - 将 method `newInstance` 直接移到 hierarchy 的 base：`Computer` class；

              - 一个 factory 可以有多个 methods，它们产生不同 classes 的 instances 或一个 default class 的 instance。

          - Simple factory idiom

            - simple factory idioms 与 static factory 不同，因为用于创建 objects 的 method 是 non-static。

            - 
              ~~~
              class ComputerFactory {
                  
                  // it may contain some fields
                  
                  public Computer newInstance(String type) {
                      if (type.equals("Computer")) {
                          return new Computer();
                      } else if (type.equals("PC")) {
                          return new PC();
                      } else if (type.equals("Laptop")) {
                          return new Laptop();
                      }
                      return null;
                  }
              }
              ~~~
              

            - 在 client code 中，我们应该创建一个 factory 的 instance，然后调用 *newInstance*，如下所示：

            - 
              ~~~
              ComputerFactory factory = new ComputerFactory();
              Computer pc = factory.newInstance("PC");
              ~~~
              

            - simple factory idiom 具有与 static factory 相同的 features。但是，与 static factory 不同，可以创建多个以不同方式 parameterized 的 factories 来控制 instantiating。你还可以 subclass 这个 factory 并 override 它用于创建其他 factories 的 non-static method。

          - Conclusion

            - 我们已经考察了两种 factory idioms 的实际应用：**static factory** 和 **simple factory**。它们并不是真正的 design patterns，但两者在实践中都很有用；其他 factories 基本上依赖相同的 principles。

            - 根据这些 principles，我们将用于创建 hierarchy 中 objects 的代码封装在一个特殊位置（factory）。一个 factory 有一个 method，它接收所需 object 的 type 作为其 parameter，并向 client code 返回一个合适的 instance。它保护 client code 免受 class hierarchy 变化的影响，并使其更易于理解和维护。

            - 另一件需要记住的事情是，一个 factory 可能有多个需要创建 objects 的 clients。它们不需要重复调用 `new` operator 来创建 instance 的相同代码。
