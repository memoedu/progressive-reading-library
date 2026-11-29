# Command

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Behavioral patterns

###### Command

          - 你到现在可能已经听说过 **[behavioral patterns](https://hyperskill.org/learn/step/7762)** 了。这些是关注 objects 的 interaction 的那类 patterns。虽然有大约 12 个属于 behavioral patterns 的 [design patterns](https://hyperskill.org/learn/step/7762)，但 **[command pattern](https://hyperskill.org/learn/step/7762)** 在它们之中有特殊的位置，因为它是最常用的。command pattern 的目的是 **decouple** 一个 command 与其 consumers 之间的 logic。

          - 简而言之，一个 command pattern 将关于一个 command 的所有 data 封装 在一个 object 中。通常，这些 data 由一组 methods、它们的 parameters，以及这些 methods 所属的一个或多个 objects 组成。我们称这个 object 为 `Receiver`。所以，decoupling 的一个重要优势是，如果你必须更改这些值中的任何一个，你只需要更改一个 class。

          - 在其 classic version 中，implementing 这个 command pattern 涉及五个步骤。让我们看看它们是什么。

          - classic version

            - command pattern 的 classic version 有以下 elements：

              - `Command` interface 通常只声明一个用于 executing 这个 command 的 method。

              - `ConcreteCommand` 是一个带有 parameters 的 operation，它把 call 传递给 receiver；在 classic approach 中，一个 command 只 invokes 一个 `Receiver` 的一个或多个 methods，而不是执行 business logic。

              - `Receiver` 执行这个 action。

              - `Invoker` 要求这个 command 执行这个 request。

              - `Client` 创建 `ConcreteCommand` object 并设置 `Receiver`。

            -  Note that the `Command` interface is not necessarily an interface in terms of language. It can be a simple or an abstract class. The main point is that it represents an abstract command that is inherited by concrete commands. 

            - 下图说明了这个 pattern 的所有 elements 以及它们之间的关系。

            - ![](../../media/6d8ae7a0bad5904855cf92dd371d177b13adf2e33e644c295b3c207bf735210e.png)

            - `Client` 创建一个 `Receiver` 和 `ConcreteCommand` 的 object，然后设置 `Invoker` 来 execute 这个 command。每种 `ConcreteCommand`（`CreateFileCommand`、`RemoveFileCommand`）都有一组 fields，它们代表 parameters。一个 command invokes `Receiver` 的一个或多个 methods 来 execute 具体 actions 并改变这个 application 的 state。

            - 现在让我们看一个 real-world example，以便更好地理解这些 concepts。

          - command pattern 的 example

            - 假设你要构建一个 home automation system，在其中你需要 turn 这个 light on 和 off。这里我们有两个相当相似的 commands。所以首先，我们将创建 `Command` interface。它将只有一个 method——`execute()`。

            - 
              ~~~
              public interface Command {
                  void execute();
              }
              
              ~~~
              

            - 然后我们将创建两个将 implement `Command` interface 的 classes。这些 concrete classes 封装这个 command 所需的 data。所以你必须为每个 command 创建 concrete classes。我们将创建两个 concrete classes，因为我们的 application 有两个 commands，`LightOn` 和 `LightOff`。

            - 首先。`LightOnCommand` 将 implement `Command` interface。

            - 
              ~~~
              public class LightOnCommand implements Command {
              
                  private Light light;
              
                  public LightOnCommand(Light light) {
                      this.light = light;
                  }
              
                  @Override
                  public void execute() {
                      light.lightOn();
                  }
              }
              ~~~
              

            - 接下来，`LightOffCommand` 将 implement `Command` interface。`LightOffCommand` 基本上有与 `LightOnCommand` 相同的 code。

            - 
              ~~~
              public class LightOffCommand implements Command {
              
                  private Light light;
              
                  public LightOffCommand(Light light) {
                      this.light = light;
                  }
              
                  @Override
                  public void execute() {
                      light.lightOff();
                  }
              }
              ~~~
              

            - 我们还没有创建 `Light` class，它是我们的 `Receiver`。我们接下来会做：

            - 
              ~~~
              public class Light {
              
                  public void lightOn() {
                      System.out.println("Turn on Light");
                  }
              
                  public void lightOff() {
                      System.out.println("Turn off Light");
                  }
              }
              
              ~~~
              

            - 有时用简单的 examples 学习 design patterns 很困难，因为这些 examples 并不代表 real-world applications 的 complexity。例如，有人可能会问，当我们只需要两个 methods 并且它们都可以在 command classes 本身上 implemented 时，为什么要创建一个单独的 `Light` class？嗯，在 real-world application 中，`Light` class 可能更复杂，有更多的 fields 和 methods，而 command classes 与它们无关。

            - 接下来，我们需要创建 `Invoker` class。invoker class 决定 commands 如何被执行。例如，`Invoker` 可以保存一个需要按特定顺序执行的 commands 列表。请注意，`Invoker` 只是我们用来称呼那个决定 commands 如何被执行的 class 的默认术语。你可以随意命名它，取决于你正在开发的 application。

            - 我们在这里将 invoker class 命名为 `Controller`。

            - 
              ~~~
              public class Controller {
              
                  private Command command;
              
                  public void setCommand(Command command) {
                      this.command = command;
                  }
              
                  public void executeCommand() {
                      command.execute();
                  }
              }
              ~~~
              

            - 最后，我们的 client 或 `main` method 将使用 invoker 来 execute command。

            - 
              ~~~
              public class HomeAutomationDemo {
              
                  public static void main(String[] args) {
              
                      Controller controller = new Controller();
                      Light light = new Light();
              
                      Command lightsOn = new LightOnCommand(light);
                      Command lightsOff = new LightOffCommand(light);
              
                      controller.setCommand(lightsOn);
                      controller.executeCommand();
              
                      controller.setCommand(lightsOff);
                      controller.executeCommand();
                  }
              }
              
              ~~~
              

            - 这里发生的事情相当直接。main method 中有三个重要步骤：

              - 从 invoker class 创建一个 object，在我们的 application 中它被称为 `Controller`。

              - 从我们将要执行的 commands 创建 objects。

              - 使用 invokers 执行 commands。

            - 可能还有其他步骤是完成这三个主要步骤所必需的。例如，`main()` method 创建了一个 `Light` object，因为必须传入一个 `Light` object 才能创建 `Command` objects。当你执行这段代码时，将产生以下输出：

            - 
              ~~~
              Turn on Light
              Turn off Light
              ~~~
              

          - Additional options

            - command pattern 还可以用于以下目的：

              - 将 commands 添加到 queue 以便稍后执行它们；

              - 支持 `undo`/`redo` operations；

              - 存储 commands 的 history；

              - serializing commands 以将它们存储到 disk 上；

              - 将一组 commands 组装成一个单一的 composite command，称为 **macros。**

            - 这些选项对 pattern 并非必需，但在实践中经常使用。

            - 有时，一个 command 自己完成所有工作，而不是调用 `Receiver` object 来执行 action。这个选项稍微简单一些，在实践中也被使用。

          - Applicability

            - 这个 pattern 的可能应用包括：

              - **GUI buttons and menu items。** 在 Swing programming 中，一个 `Action` 是一个 command object。除了能够执行所需的 command 之外，一个 Action 还可以有一个关联的 icon、一个 keyboard shortcut、tooltip text 等等。

              - **Networking。** 可以跨 network 发送完整的 command objects，以便在其他机器上执行：例如 computer games 中的 player actions。

              - **Transactional behavior。** 与 `undo` 类似，database engine 或 software installer 可能维护一个 operations 列表，这些 operations 已经或将要被执行。如果其中一个 fail，所有其他 operations 都可以被 reversed 或 discarded（这通常称为 **rollback**）。

              - **Asynchronous method invocation。** 在 multithreading programming 中，这个 pattern 使得可以在 application 的后台 asynchronously 运行 commands。在这种情况下，`Invoker` 运行在 main thread 中，并将 requests 发送给运行在 separate thread 中的 `Receiver`。invoker 会维护一个 commands 的 queue，并在其完成运行它们时将它们发送给 receiver。

          - Conclusion

            - command pattern 的主要优势在于，它将 invokes 该 operation 的 object 与知道如何 perform 它的 object 解耦。这个 pattern 的各种修改可用于保留 requests 的历史、实现 undo 功能以及创建 macro commands。然而，请记住，你的 application 可能变得更复杂，因为这个 pattern 增加了一层 abstraction，而不是简单地 [invoking methods](https://hyperskill.org/learn/step/7762)。
