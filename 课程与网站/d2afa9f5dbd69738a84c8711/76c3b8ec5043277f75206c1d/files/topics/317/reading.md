# Builder

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Creational patterns

###### Builder

          - 这个 design problem

            - 想象一个 pleasant situation：你在一家 restaurant 里，正在 making an order。这家 restaurant 有所有这些 signature dishes，其中每一道都由一组 ingredients 组成。可能会出现 guest 想要修改自己的 dish 的情况：假设你不吃 onion，或者对 peanuts 或某个其他 specific ingredient 过敏。那么 chef 就不得不动态地 change 一道 dish 的 properties。在这样的 situation 中，**Builder** design pattern 真的 saves the day。让我们看看它是怎么做到的。

            - 想象你在开发某个 GUI library。作为 developer，你尽力让你的 library 对之后会使用它的 application developers 来说方便。这个 library 有一个 alert dialog element，它包含 title、text、apply 和 cancel buttons、footer 以及 picture。你决定创建一个描述它的 class：

            - 
              ~~~
              class AlertDialog {
                  private String title;
                  private String text;
                  private String applyButton;
                  private String cancelButton;
                  private String footer;
                  private String picture;
              
                  AlertDialog(String title, String text, String applyButton, String cancelButton, String footer, String picture) {
                      this.title = title;
                      this.text = text;
                      this.applyButton = applyButton;
                      this.cancelButton = cancelButton;
                      this.footer = footer;
                      this.picture = picture;
                  }
              }
              ~~~
              

            - 要创建一个 instance，只需调用这个 constructor：

            - 
              ~~~
              AlertDialog alertDialog = new AlertDialog("title", "text", "applyButton", "cancelButton", "footer", "pathToPicture");
              ~~~
              

            - 假设某个 application developer 只需要一个带有 title 和 apply button 的 element。在这种情况下，你的 constructor 看起来并不友好，而且影响 code readability：

            - 
              ~~~
              AlertDialog alertNotification = new AlertDialog("Completed successfully", null, "Ok", null, null, null);
              ~~~
              

            - 为了避免 application code 中出现这样的 constructor calls，你创建对应的 constructor：

            - 
              ~~~
              class AlertDialog {
                  ...
              
                  AlertDialog(String title, String applyButton) {
                      this(title, null, applyButton, null, null, null);
              
                  ...
              }
              ~~~
              

            - 这个问题似乎解决了，但只持续到某个 application developer 决定创建一个带有另一种 elements 组合的 element 为止。在这种情况下，你也需要创建一个新的 constructor。于是 constructors 的数量又增长了。这样的 situation 被称为 constructor pollution。

            - 另一种方式是添加一个 default constructor `AlertDialog() {...}` 以及为每个 field 添加 setters：

            - 
              ~~~
              AlertDialog alertDialog = new AlertDialog();
              alertDialog.setTitle("Completed successfully");
              alertDialog.setApplyButton("Ok");
              ~~~
              

            - 它解决了这个问题，但如果 AlertDialog instances 必须是 immutable，这个 solution 就不起作用。

          - 这个 Builder pattern

            - **Builder** pattern 是一种 **creational** design pattern，用于将 complex object construction 与其 representation 分离。它可用于 step-by-step 地创建具有 specified structure 的 objects。主要好处是你可以避免所谓的 constructor pollution。

            - ![](../../media/123533719463765d8e9037d0635a6c6535fc9d1b85e8ca10a76ff1c44b5bbbe3.png)

            - 这个 [builder pattern](https://hyperskill.org/learn/step/5130) 具有以下 components：

              - **Builder** interface 描述 product construction 的各个 steps。每个 complex object 都需要一个 **Builder** class 的服务来生成 object instances。

              - **ConcreteBuilder** 实现 **Builder**，以生成 product 所需的 representation。它将 construct 并 assemble final product 的各个 parts，并提供用于 retrieve 它的 interface。这是跟踪 product 的 specific representation 的主要 component。

              - **Director** 使用 **Builder** class 管理 object creation process，并且它不会直接 create 并 assemble final complex object。

              - **Product** 是使用 concrete builder class 构建的 complex object，它包含 final user-requested representation。

            - 在我们的 example 中，我们将创建一个具有固定结构的简单 *AlertDialog*：*Title, Text, ApplyButton,* 和 *CancelButton.* 注意，Builder pattern 允许我们避免 fixed properties，但它不能允许扩展它们。你将在后面看到这一点。

          - Example

            - 只有两个 steps，但要保持警惕，因为第一个 step 内容多且强大。*AlertDialog* 的 implementation 包含它的 Builder：

            - 
              ~~~
              class AlertDialog {
                  private String title;
                  private String text;
                  private String applyButton;
                  private String cancelButton;
              
                  private AlertDialog(String title, String text, String applyButton, String cancelButton) {
                      this.title = title;
                      this.text = text;
                      this.applyButton = applyButton;
                      this.cancelButton = cancelButton;
                  }
              
                  @Override
                  public String toString() {
                      String str = "";
                      if (title != null) {
                          str += "The title is: \"" + title + "\"\n";
                      }
                      if (text != null) {
                          str += "The text is: \"" + text + "\"\n";
                      }
                      if (applyButton != null) {
                          str += "The applyButton is: \"" + applyButton + "\"\n";
                      }
                      if (cancelButton != null) {
                          str += "The cancelButton is: \"" + cancelButton + "\"\n";
                      }
              
                      return str;
                  }
              
                  static class Builder {
                      private String title;
                      private String text;
                      private String applyButton;
                      private String cancelButton;
              
                      Builder() {}
              
                      Builder setTitle(String title) {
                          this.title = title;
                          return this;
                      }
              
                      Builder setText(String text) {
                          this.text = text;
                          return this;
                      }
              
                      Builder setApplyButton(String applyButton) {
                          this.applyButton = applyButton;
                          return this;
                      }
              
                      Builder setCancelButton(String cancelButton) {
                          this.cancelButton = cancelButton;
                          return this;
                      }
              
                      AlertDialog build() {
                          return new AlertDialog(title, text, applyButton, cancelButton);
                      }
                  }
              }
              ~~~
              

            - 为简单起见，这个 example 不包含 **Builder** 和 **Director**。这里的 `Builder` 是一个 **ConcreteBuilder**。`AlertDialog` 是一个 **Product**。注意，我们将 constructor 设为 `private` 以防止直接使用。

            - 最后一步是 *TestDrive。*正如你在上面看到的，method *build()* returns 我们需要的 object。这是我们的 trigger，starting object creation，并作为 **Director** 工作。

            - 
              ~~~
              class TestDrive {
                  public static void main(String[] args) {
              
                      AlertDialog twoButtonsDialog = new AlertDialog.Builder()
                              .setTitle("Two buttons dialog")
                              .setText("You can use either `Okay` or `Cancel`")
                              .setApplyButton("Okay")
                              .setCancelButton("Cancel")
                              .build();
              
                      System.out.println(twoButtonsDialog);
              
                      AlertDialog oneButtonsDialog = new AlertDialog.Builder()
                              .setTitle("One button dialog")
                              .setText("You can use `Close` only")
                              .setCancelButton("Close")
                              .build();
              
                      System.out.println(oneButtonsDialog);
                  }
              }
              ~~~
              

            - 就是这样。尽管这个 example pattern code structure 与 UML 中描述的 pattern structure 不同，这是一个常见的 builder implementation。这个 pattern 看起来小且易于 implement，但它与其他 patterns 结合时极其有用，例如 *Composite* *pattern、*任何*[Factory pattern](https://hyperskill.org/learn/step/5130)**、*以及其他*。*最后，output 是：

            - 
              ~~~
              The title is: "Two buttons dialog"
              The text is: "You can use either `Okay` or `Cancel`"
              The applyButton is: "Okay"
              The cancelButton is: "Cancel"
              
              The title is: "One button dialog"
              The text is: "You can use `Close` only"
              The cancelButton is: "Close"
              
              ~~~
              

          - Conclusion

            - 我们已经创建了一个 encapsulated step-by-step creational process。此外，这个 builder 提供了以 variable set of steps 创建 object 并因此 instantiated properties 的机会（不同于 "one-step" Factory Patterns）。
