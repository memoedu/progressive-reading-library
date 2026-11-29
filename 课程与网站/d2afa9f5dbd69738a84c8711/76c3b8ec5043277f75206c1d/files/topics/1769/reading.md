# Memento

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Behavioral patterns

###### Memento

          - 有时你需要对某个 object 的 state 进行 take a snapshot，以实现 undo 或 rollback mechanism。如果你正在处理一个 text、一个 graphical editor 或一个 turn-based game，这会很有用。

          - 通常，objects 会 encapsulate 它们的 internal state，使其无法从外部访问，这意味着你不能只是复制某个 object 的 [private fields](https://hyperskill.org/learn/step/16528) 并保存到外部。为了解决这个任务并避免这个问题以及其他一些潜在问题，有一种 design pattern 叫做 **Memento**。

          - Memento

            - Memento 是经典的 [behavioral patterns](https://hyperskill.org/learn/step/16528) 之一，它旨在便于 saving 和 restoring 某个 object 的 state，而不破坏 [encapsulation](https://hyperskill.org/learn/step/16528) principle。这个 pattern 引入了三个 objects，即 **Originator**、**Caretaker,** 和 **Memento**， 如下图所示，它们各自负责执行一项特定的任务。

            - ![](../../media/3804fdfa0d1cd8296975538565902ae13bb1cb794d7c74d30d5b947c9086c25b.png)

            - 根据这个 diagram，Originator 是那个其 state（由若干 private fields 表示）要被 save 的 object。Originator 可以 take snapshots 它的 state 并将它们 save 到名为 Mementos 的特殊 objects 中。它还可以从提供的 Memento restore 它之前的状态。

            - Memento 是一个 data object，它包含 Originator 的 state 的一个 snapshot。它不会 expose 已保存的 state，因此除了 Originator 之外没有其他 object 可以访问它。此外，Memento 的 fields 可以是 immutable 的，这可以防止已保存的 state 被意外修改。

            - Caretaker 是一个 object，负责调用 Originator 的相应 methods 来 create Mementos，并从已保存的 snapshot restore Originator 的 state。Caretaker 还可以将 Originator 的 state changes 的历史保存为 Memento objects 的 collection。

            - 如你所见，Originator 的 state 保持 encapsulated，并且 Originator 的 internal logic 被简化了，因为它不必决定如何以及何时 save 和 restore 它的 state。这种方法的一个缺点是，当 Originator 必须 create 大的 Mementos 来 save 它的 state，并且 Caretaker 必须保留 Originator 的 state changes 的长历史时，会出现高内存消耗。

          - Implementation

            - 让我们看看在实践中如何 implement Memento pattern。让我们创建一个简单的 text editor：

            - 
              ~~~
              class Editor {
                  private String text = "";
                  private int textSize = 12;
                  private int textColor = 0x000000;
              
                  public void setText(String text) {
                      this.text = text;
                  }
              
                  public void setTextSize(int textSize) {
                      this.textSize = textSize;
                  }
              
                  public void setTextColor(int textColor) {
                      this.textColor = textColor;
                  }
              
                  @Override
                  public String toString() {
                      return "Editor{" +
                              "text='" + text + '\'' +
                              ", textSize=" + textSize +
                              ", textColor=" + String.format("0x%06X", textColor) +
                              '}';
                  }
              }
              ~~~
              

            - 使用我们的 editor，我们可以更改 text，以及 text size 和 color。此外，我们可以使用被重写的 `toString` method 来 peek 这个 editor 的 state。`Editor` class 将是我们的 Originator。

            - 接下来，我们需要创建一个将充当 Memento 的 class。我们称它为 `EditorState`。为了 preserve encapsulation，我们可以让它成为 `Editor` class 内部的 nested static class，并将其 fields 和 constructor 设为 private，以便只有 `Editor` 可以访问它们。此外，我们必须向 `Editor` class 添加所需的方法，以便能够 create snapshots 并 restore 它的 state。

            - 
              ~~~
              class Editor {
                  private String text = "";
                  private int textSize = 12;
                  private int textColor = 0x000000;
              
                  public void setText(String text) { this.text = text; }
              
                  public void setTextSize(int textSize) { this.textSize = textSize; }
              
                  public void setTextColor(int textColor) { this.textColor = textColor; }
              
                  @Override
                  public String toString() {...}
              
                  public EditorState getState() {
                      return new EditorState(text, textSize, textColor);
                  }
              
                  public void setState(EditorState state) {
                      this.text = state.text;
                      this.textSize = state.textSize;
                      this.textColor = state.textColor;
                  }
              
                  static class EditorState {
                      private final String text;
                      private final int textSize;
                      private final int textColor;
              
                      private EditorState(String text, int textSize, int textColor) {
                          this.text = text;
                          this.textSize = textSize;
                          this.textColor = textColor;
                      }
                  }
              }
              ~~~
              

            - 作为下一步，让我们创建一个将充当 Caretaker 的 class：

            - 
              ~~~
              import java.util.ArrayDeque;
              import java.util.Deque;
              
              class EditorHistory {
                  private final Editor editor;
                  private final Deque<Editor.EditorState> history = new ArrayDeque<>();
              
                  EditorHistory(Editor editor) {
                      this.editor = editor;
                  }
              
                  public void save() {
                      history.push(editor.getState());
                  }
              
                  public void undo() {
                      if (!history.isEmpty()) {
                          editor.setState(history.pop());
                      }
                  }
              }
              ~~~
              

            - 它有一个对我们 `Editor` class 的 reference、一个 `EditorState` objects 的 collection，以及两个 methods：`save` 和 `undo`，用于 manipulate `Editor` 的 state。

          - Running the code

            - 现在是时候测试我们的代码了：

            - 
              ~~~
              class Main {
                  public static void main(String[] args) {
                      Editor editor = new Editor();
                      EditorHistory history = new EditorHistory(editor);
              
                      history.save();
                      editor.setText("Hello, world!");
              
                      history.save();
                      editor.setTextSize(24);
              
                      history.save();
                      editor.setTextColor(0x00FF00);
              
                      System.out.println(editor);
                  }
              }
              ~~~
              

            - 我们创建了 `Editor` 和 `EditorHistory` 的 instances，并对 `editor` 的 state 做了一系列更改，在每次更改之前 save 它的一个 snapshot。如果我们运行这段代码，我们将得到以下输出：

            - 
              ~~~
              Editor{text='Hello, world!', textSize=24, textColor=0x00FF00}
              ~~~
              

            - 现在让我们尝试逐步 undo 这些更改：

            - 
              ~~~
              history.undo();
              System.out.println(editor);
              
              history.undo();
              System.out.println(editor);
              
              history.undo();
              System.out.println(editor);
              ~~~
              

            - 以下是我们得到的结果：

            - 
              ~~~
              Editor{text='Hello, world!', textSize=24, textColor=0x000000}
              Editor{text='Hello, world!', textSize=12, textColor=0x000000}
              Editor{text='', textSize=12, textColor=0x000000}
              ~~~
              

            - 所有更改都被逐一 undone！

          - Conclusion

            - Memento 是一种 behavioral pattern，用于 save 一个 object 的 state，同时 preserving 它的 encapsulation。由于直接访问 state 会暴露它的 implementation details，所以当你需要对一个 object 或 object 的一部分的 state 进行 snapshot，以便之后 restore 该 state 时，可以使用它。这个 pattern 的经典实现由三个 objects 组成：state 被 save 的 Originator、存储 state 的 Memento，以及负责 save Memento 但无法访问其 internal state 的 Caretaker。
              保留许多 snapshots 可能需要大量 memory，但可以通过限制同时保留的 snapshots 数量来避免这个问题。
