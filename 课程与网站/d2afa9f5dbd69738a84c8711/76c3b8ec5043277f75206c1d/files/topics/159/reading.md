# Strategy

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Behavioral patterns

###### Strategy

          - 想象以下情况：存在大量 monstrous conditionals 或 [switch statements](https://hyperskill.org/learn/step/3556) 用于 select 一个 algorithm 来 execution。有时你必须向这个已经复杂的 structure 添加新的 algorithms。还有一个问题是，code 开始在不同上下文中被 duplicated。怎样才能更容易地添加新的 algorithms 并写出更 concise 的 code？

          - 有一个特殊的 pattern 名为 **Strategy**。它是最常用的 patterns 之一，位于 [object-oriented design](https://hyperskill.org/learn/step/3556) 中。它 defines 一个 algorithms 的 family，将每个 encapsulates 在一个单独的 class 中，并使它们在该 family 内 interchangeable。

          - 介绍 strategy pattern

            - 在 **Strategy** pattern 中，在不同 [branches](https://hyperskill.org/learn/step/3556) 中执行的 algorithms 被 moved 到它们自己的 classes 中，称为 strategies，它们都 implement 一个 common interface。Strategies 代表 behavior，而不是 domain entities。

            - 这个 pattern 有几个 advantages：

              - 它允许你在 runtime 选择一个 algorithm（behavior）；

              - 它将 algorithms 的 code 与其他 classes 隔离开来，从而简化新 algorithms 的添加；

              - 它让 algorithm 独立于使用它的 clients 而变化。

            - 要使用这个 pattern，你应该采取以下步骤：

              - 确定一个 algorithms family 的 common `Strategy` interface。它应该包含一个或多个 [abstract methods](https://hyperskill.org/learn/step/3556)。

              - 将所有 algorithms 提取到它们自己的 classes 中（concrete strategies）。它们应该遵循 `Strategy` interface。

              - 声明一个特殊的 class，名为 `Context`，用于存储对 strategy 的 reference。context 通过其 interface 将 execution 委托给一个 concrete strategy 的 instance，而不是自己 implement 该 behavior。

            - **Note** 这里的 interface 不一定是 java 中的 interface。它可以是一个简单的或 [abstract class](https://hyperskill.org/learn/step/3556)。主要的一点是，它代表一个 abstract strategy，由 concrete strategies 继承。

            - 下图说明了这个 pattern 的所有 elements 及其 relations：

            - ![](../../media/5d23a0195219f63d844218453196ecd9ec3b412294cdc3b66ba43392d113a8e7.png)

            - **The Strategy pattern**

            - client code 应该创建一个 `Context` 的 instance，设置一个 strategy，并 invoke 一个特殊 method 来开始 execution。该 invocation 将被委托给由 `strategy` field 引用的一个 concrete strategy。

            - 在某些情况下，strategy 的 `execute` method implements 整个 algorithm。在其他情况下，它只 implements algorithm 的一部分，而其基本部分位于 `Context` 的 `invoke` method 中。当 `Strategy` interface 提供多个 methods 来实现 general algorithm 的独立部分时，这可能有用。

            - 也许现在这个 pattern 看起来有点复杂和抽象，所以让我们考虑一个具体的例子。

          - 一个例子：发送消息

            - 假设有一个 application 需要向 customers 发送消息。有不同的方式联系他们：通过 SMS 或 e-mail。此外，将来还会添加新的 sending methods（例如 push notifications）。在添加新 strategies 时，尽可能少地更改现有 code 会很好。

            - 根据 strategy pattern，我们需要 define 一个 algorithms（sending methods）的 family。每个 algorithm 必须 encapsulate 使用一个 concrete transport（SMS/email）来 send 一条 message 的 logic。

            - 这里是我们的 sending methods 的 hierarchy：

            - 
              ~~~
              interface SendingMethod {
              
                  void send(String from, String to, String msg);
              }
              
              class SmsSendingMethod implements SendingMethod {
              
                  @Override
                  public void send(String from, String to, String msg) {
                      System.out.println(String.format("send SMS from '%s' to '%s'", from, to));
                  }
              }
              
              class EmailSendingMethod implements SendingMethod {
              
                  @Override
                  public void send(String from, String to, String msg) {
                      System.out.println(String.format("Email from '%s' to '%s'", from, to));
                  }
              }
              
              ~~~
              

            - 我们的 `Context` 是 `MessageSender`，它 references 一个 sending method，并允许我们 change 当前使用的 method：

            - 
              ~~~
              class MessageSender {
              
                  private SendingMethod method;
                  
                  // it may contain additional fields as well
              
                  public void setMethod(SendingMethod method) {
                      this.method = method;
                  }
              
                  public void send(String from, String to, String msg) {
                      this.method.send(from, to, msg);
                  }
              }
              ~~~
              

            - 在 client code 中，我们应该 create 一个 `MessageSender` 的 instance，set 一个 sending method，并用三个 string arguments invoke *send* 这个 method。此外，我们可以把 sending method change 成另一个。

            - 
              ~~~
              MessageSender sender = new MessageSender(); // create a message sender
              
              sender.setMethod(new EmailSendingMethod()); // set a concrete sending method
              
              sender.send("alice@gmail.com", "bob@gmail.com", "Hello!");
              
              sender.setMethod(new SmsSendingMethod()); // set another sending method
              
              sender.send("1-541-444-3333", "1-541-555-2222", "Hello!");
              ~~~
              

            - 启动后，它 outputs：

            - 
              ~~~
              Email from 'alice@gmail.com' to 'bob@gmail.com'
              send SMS from '1-541-444-3333' to '1-541-555-2222'
              ~~~
              

            - 当然，这个 example 被大大简化了。在真实的 application 中，你需要使用更复杂的 logic 来 send messages。但它很好地演示了 strategy pattern 的主要 idea。

          - 让 strategy pattern 更复杂

            - 由于不同的原因，你可能会遇到 strategy pattern 更复杂的 implementations。

            - **1) Field 和 constructors。**一个 concrete strategy 可能需要它自己的 settings 存储在 fields 中。这里是一个 class `PushSendingMethod`，带有一个 setting field，我们在 constructor 中填充它：

            - 
              ~~~
              class PushSendingMethod implements SendingMethod {
                  
                  private final boolean magicFlag;
                  
                  public PushSendingMethod(boolean magicFlag) {
                      this.magicFlag = magicFlag;
                  }
              
                  @Override
                  public void send(String from, String to, String msg) {
                      System.out.println(String.format("Send push from '%s' to '%s'", from, to));
                  }
              }
              ~~~
              

            - 我们可以在 create 这个 method 的 instance 时 set 这个 value：

            - 
              ~~~
              sender.setMethod(new PushSendingMethod(true));
              ~~~
              

            - **2) 不同且未使用的 arguments。**不同的 strategies 可能需要不同的 arguments，或者并不使用 overridden method 中定义的所有 arguments。此外，新的 strategies 可能需要其他 arguments，这将需要在整个 hierarchy 中做出 change。

            - 解决这个问题最简单的方式是 pass 一个包含必要 parameters 的 aggregate type。每个 strategy 只会使用这个 aggregate 中所需的 fields。

            - 这里是一个重写后的 interface`SendingMethod`。method *send* 接收一个 Message 的 instance，其中包含不同的 fields。Fields 是 public 的，只是为了简短。

            - 
              ~~~
              interface SendingMethod {
              
                  void send(Message message);
              }
              
              class Message {
              
                  public String from;
                  public String to;
                  public String title;
                  public String text;
                  public byte[] attachment; // attachment data just like an image or something else
              }
              ~~~
              

            - **3) 多个 methods。**一个 strategy 可能有多个 methods。例如，`PaymentStrategy` 可以包含为 order 付款以及退款的 methods。可以把 strategy 分成两个独立的。但有时，拥有一个带多个 methods 的 strategy 更好。

          - 结论

            - 当我们有多个 algorithms 来执行一个 task，并且我们想在 runtime 选择其中任何一个 algorithm 时，**Strategy** pattern 很有用。当 algorithms 的数量增加时，这个 pattern 尤其好，因为它把 algorithms 与 client code 隔离开来。然而，这个 [design pattern](https://hyperskill.org/learn/step/3556) 通过添加多个额外的 classes 使系统变得复杂。
