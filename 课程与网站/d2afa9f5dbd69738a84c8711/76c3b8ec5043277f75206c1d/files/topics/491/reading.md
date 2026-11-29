# Protected modifier

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Access control

###### Protected modifier

            - 你可能记得，一个 [access modifier](https://hyperskill.org/learn/step/6692) 描述了谁可以使用你的代码。Java 有四种不同的 access modifiers：

              - `private`：仅在 class 本身内部可访问；

              - `default`：对来自同一个 package 的 classes 可访问，也称为 **package-private**；

              - `protected`：对来自同一个 package 的 classes 以及任何 extending classes 可访问。

              - `public`：可以从任何地方被访问；

            - 你已经了解了其中大部分，但最引人注目的之一仍然是：`protected` access modifier。让我们把它放到你已经熟悉的 modifiers 之中：

            - ![](../../media/0d6892a25bdb03217173748521ac7d2e481981b1c850922ade2d39bde8a31b39.png)

            - 这个 modifier 表明只有 subclasses 和同一个 package 内的任何 classes 才能使用一个 class member。你不能 protect 一个 top-level class，也就是定义在 `.java` 文件中的独立 class，但你可以 protect 一个 inner one。这凸显了 proper package decomposition 的重要性。

            - 现在，让我们把 `protected` 与它相邻的 modifiers，`private` 和 **"**package-private**"** （`default`）进行对比。

            - Protected vs default

              -  把来自同一个 package 的 classes 想象成邻居，把 subclasses 想象成某个特定 class 的孩子。有些东西你可以与邻居分享或一起做，例如讨论一个 maintenance plan 或共用地下室。这些事物和 actions 会是 package-private （`default`）。

              - 也有一些事情你可以为孩子或亲密朋友做，比如借钱或在周日享受一次 park trip。这些 actions 会归入 `protected` 类别。

            - Protected vs private

              -  这个区别更简单：如果一个 [variable](https://hyperskill.org/learn/step/6692)、一个 method 或一个 [inner class](https://hyperskill.org/learn/step/6692) 仅由 class 本身使用，那么它就是 `private`；否则，它就是 `protected`。记住这条 guideline：

              - 使用适合特定 member 的最严格的 access level。

              - 如果你不确定其他 classes 是否需要使用这个 method，先把它设为 private。如果需要，你之后随时可以授予更多 access。

            - 示例

              - 现在让我们看看这一切在实践中如何运作。在下面的示例中，package `org.hyperskill.bluetooth` 有三个 classes：`Laptop`、`SmartPhone` 和 `SmartWatch`。这个 package 中的所有 gadgets 都可以通过 Bluetooth 连接。`Laptop` 有一个 method `receiveInfo()`，负责从已连接的 gadgets 获取任何信息。

              - 
                ~~~
                package org.hyperskill.bluetooth;
                
                public class Laptop {
                
                    private String info;
                
                    void receiveInfo(String info) {
                        this.info = info;
                    }
                
                }
                
                ~~~
                

              - `Laptop` class 只有一个 field `info`，它不能被直接访问，因为它被声明为 private。但来自同一个 package 的所有 classes 都可以调用 `receiveInfo` method 来访问它，该 method 被声明为 package-private（没有 modifier）。

              - 我们认为 `SmartPhone` 和 `SmartWatch` classes 用 `printNotification` method 扩展了同一个 `MobileGadget` class：

              - 
                ~~~
                package org.hyperskill.bluetooth;
                
                public class MobileGadget {
                
                    protected void printNotification(String data) {
                        System.out.println(data);
                    }
                }
                ~~~
                

              - `printNotification` method 对这个 class 的所有 subclasses 以及同一个 package 中的所有 classes（包括 `Laptop` class）都可访问。

              - `SmartPhone` class 可以访问 `Laptop` class 的 `receiveInfo` method 以及 `MobileGadget` class 的 `printNotification` method。

              - 
                ~~~
                package org.hyperskill.bluetooth;
                
                public class SmartPhone extends MobileGadget {
                
                    private Laptop connectedLaptop;
                
                    public SmartPhone() {
                        this.connectedLaptop = new Laptop();
                    }
                
                    private void sendInfoToLaptop(String info) {
                        printNotification("Sending info to laptop : "  + info);
                        connectedLaptop.receiveInfo(info);
                    }
                }
                ~~~
                

              - `SmartWatch` class 有一个 private method `countHeartRate`，它对其他 classes 不可用（即使是从一个“brother”class `SmartPhone` 中也不可用）。它还使用了 `Laptop` 的接收 info 的 method 以及一个 parent 的 method 来 print 这个 notification：

              - 
                ~~~
                package org.hyperskill.bluetooth;
                
                public class SmartWatch extends MobileGadget {
                
                    private int avgHeartRate;
                    private Laptop connectedLaptop;
                
                    public SmartWatch() {
                        this.avgHeartRate = 75;
                        this.connectedLaptop = new Laptop();
                    }
                
                    private int countHeartRate() {
                        System.out.println("Counting heart rate");
                        return avgHeartRate;
                    }
                
                    private void sendInfoToLaptop(String info) {
                        printNotification("Sending info to laptop : "  + info);
                        connectedLaptop.receiveInfo(info);
                    }
                }
                
                ~~~
                

              - 我们希望现在所有 modifiers 都清楚了！

              - 完整的 code example [available on GitHub](https://github.com/hyperskill/hs-java-samples/tree/master/src/main/java/org/hyperskill/samples/oop/protectedmodifier)。它有一个略有不同的 package structure，更接近一个真实 project。你可以在 GitHub web interface 中浏览它。你可以复制这段 code 并尝试修改它，以更好地理解这个 example。

            - 让我们 recap

              - 现在，是时候把所有 access modifiers 放在一起了：

              - ![](../../media/ab032e31ad6b855001658ea4212537e70cc41ab931af8dd4becb2f021174daee.png)

              - 这个 scheme 与之前相同，但现在这些问题都是针对 inheritance 来指定的。

            - Conclusion

              - 在本 topic 中，你学习了 `protected` access modifier、它在其他 access modifiers 中的位置，以及它与 `private` 和 **"**package-private**"** （`default`）modifiers 的区别。我们还通过一个 example 看到了这些 modifiers 如何工作，以及如何在它们之间进行选择。现在，是时候 practice 了！
