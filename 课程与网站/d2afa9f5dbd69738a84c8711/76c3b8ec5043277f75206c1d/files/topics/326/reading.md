# Template method

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Behavioral patterns

###### Template method

          - **Template Method** 是一种 [behavioral pattern](https://hyperskill.org/learn/step/5155)，它 describes 这个 common algorithm，而 subclasses implement 这个 algorithm 的 steps。这个 pattern 让 subclasses implement 这个 algorithm 的 steps，而不 changing 那个 algorithm 的 skeleton。

          - 作为 **Template Method** 的一个例子，我们将考虑 working process。这个 algorithm 包含三个 steps：go to work、work、go home。这确实是一个非常真实的例子。

          - 假设所有 workers 都以完全相同的 manner go to work 和 go home。然而，working routine 是不同的，并且 depends on 这个 worker 的 qualification。我们可以选择任何 profession，但这个 algorithm 保持不变。

          - Template method pattern

            - 一个 abstract base class implements 标准的 algorithm steps，并且可以为 custom steps 提供 default implementation。具体的 subclasses 为这些 steps 中的每一个提供 concrete implementation。

            - Template Method 有以下 components：

              - **Abstract Class** describes primitive operations 以及 [template method](https://hyperskill.org/learn/step/5155) 本身，它 calls primitive operations；

              - **Concrete Class** implements 这些 primitive operations。

            - ![](../../media/a1b2d81097df56f8ae8a672a6d6a3b0d4f5c0d10d7b06a1847010c80bf22fac9.png)

            - Template Method 在 Java frameworks 中相当流行。以下是它在核心 Java libraries 中被使用的一些例子：

              - `java.io.InputStream`、`java.io.OutputStream`、`java.io.Reader` 和 `java.io.Writer` 的所有非 [abstract methods](https://hyperskill.org/learn/step/5155)

              - `java.util.AbstractList`、`java.util.AbstractSet` 和 `java.util.AbstractMap` 的所有 non-abstract methods

          - Practice example

            - 为了演示 Template Method 如何工作，让我们创建一个 abstract class `Worker`，它 describes 这个 working routine。然后，让我们添加这个 template method：

            - 
              ~~~
              public abstract class Worker {
              
                  public void work() {
                      goToWork();
              
                      workingProcess();
              
                      goHome();
                  }
              
                  public void goToWork() {
                      System.out.println("= I'm going to work sadly =");
                  }
              
                  public void goHome() {
                      System.out.println("= I'm going home happy =");
                  }
              
                  public abstract void workingProcess();
              }
              ~~~
              

            - actions 的 common algorithm 已经确定。现在，我们将创建两个 [concrete classes](https://hyperskill.org/learn/step/5155)：`Programmer` 和 `Actor`**：**

            - 
              ~~~
              
              public class Programmer extends Worker {
              
                  @Override
                  public void workingProcess() {
                      System.out.println(" > I'm a programmer");
                      System.out.println(" > I drink coffee");
                      System.out.println(" > I write code");
                      System.out.println(" > I drink coffee again");
                      System.out.println(" > I write code again");
                  }
              }
              
              public class Actor extends Worker {
              
                  @Override
                  public void workingProcess() {
                      System.out.println(" > I'm an actor");
                      System.out.println(" > I read a scenario");
                      System.out.println(" > I get used to role ");
                      System.out.println(" > I play a role");
                 }
              }
              
              ~~~
              

            - 在 `TemplateMethodDemo` class 中，我们创建 programmer 和 actor instances，并 call 这个 template method：

            - 
              ~~~
              public class TemplateMethodDemo {
                  public static void main(String[] args) {
                      Worker programmer = new Programmer();
                      Worker actor = new Actor();
                      programmer.work();
                      actor.work();
                  }
              }
              ~~~
              

          - Conclusion

            - **Template Method** 适用于以下情况：

              - 当 algorithm 的 behavior 可以变化时，你让 subclasses 通过 [overriding](https://hyperskill.org/learn/step/5155) implement 这个 behavior；

              - 当你想避免 code duplication，在 subclasses 中 implementing 这个 algorithm 的 variations 时；

              - 当你想允许 easy subclassing，以便用户可以在不 changing 原始 code 的情况下 extend 你的 code 的 functionalities 时。
