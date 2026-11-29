# State

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Behavioral patterns

###### State

          - 有时你需要创建一个 class，它的 behavior 取决于其 object 的当前 state。如果 state 很少且它们之间没有复杂的 transitions，一个 if-else statement 或一个 switch statement 就足够了。但随着 state 的数量增长、它们的 logic 变得更复杂，这个 class 的 code 可能开始看起来更像 spaghetti 并且难以 extend。**State design pattern** 也许能帮你避免这类 mishaps。

          - 问题

            - 设想你正在编写一个程序，模拟一个 observer 与一只 wild animal 之间的 interaction。假设这只 animal 可以处于两种 state 之一，calm 和 angry，并根据它当前所处的 state 对 observer 作出 react。我们必须记住，之后我们可能想要更详细地模拟这只 animal 的 behavior，并添加更多 state，例如 frightened、hungry、tired 等。

            - 首先，我们将确定这只 animal 在不同 state 下的 behavior，以及它如何从一个 state transition 到另一个 state。让我们假定，当这只 animal 是 calm 时，它在草丛中 rests；当它是 angry 时，它 chases 这个 observer。为简单起见，让我们确定这只 animal 的当前 state 会在一段时间后 changes。我们将用下面的 class 来表示它：

            - 
              ~~~
              class Animal {
                  private String state = "calm";
              
                  public void observe() {
                      if (state.equals("calm")) {
                          System.out.println(this + " is lying in the grass.");
                      } else {
                          System.out.println(this + " is chasing you. Run away!");
                      }
                  }
              
                  public void onTimePassed() {
                      if (state.equals("calm")) {
                          state = "angry";
                      } else {
                          state = "calm";
                      }
                  }
              
                  @Override
                  public String toString() {
                      return "Animal";
                  }
              }
              ~~~
              

            - 现在让我们测试我们的 `Animal` implementation：

            - 
              ~~~
              class Main {
                  public static void main(String[] args) {
                      Animal animal = new Animal();
                      for (int i = 0; i < 4; i++) {
                          animal.observe();
                          animal.onTimePassed();
                      }
                  }
              }
              ~~~
              

            - 我们将得到这样的 output：

            - 
              ~~~
              Animal is lying in the grass.
              Animal is chasing you. Run away!
              Animal is lying in the grass.
              Animal is chasing you. Run away!
              ~~~
              

            - 不错！但如果我们试图用新的 behavior 来 extend 这个 class、添加更多 state 和/或 state changes 的 announcements，我们就会遇到一些问题。如果 behavior 变得更复杂，这个 class 的规模就会增长。如果 behavior 变得更多样，这个 class 就会有太多 responsibilities。这正是 State design pattern 来解救我们的地方。

          - 模式的思想

            - State design pattern 帮助我们避免上述问题。其思想是引入一个 abstraction，用来表示一个 class 的不同 state。这个 abstraction 将描述用于封装每个 state 的 logic 的 classes 的 common interface。这将允许这个 class 的一个 instance 根据其 state 来变化其 behavior。对 clients 来说，看起来就像这个 object 的 class 在 runtime 期间 changes。下图展示了 State pattern 的 UML diagram。

            - ![](../../media/c226011f12ea535629c1f4279fe10922e627c9b3764f6a2b92e27f2f53506c60.png)

            - 让我们逐一过一遍这个 diagram 的所有 elements。`Context` 定义了一个用于与 clients 交互的 interface，并存储一个指向 `ConcreteState` object 的 reference，该 object 表示 `Context` 的当前 state。`State` 定义了一个 interface，用于封装与 `Context` 的某个 concrete state 相关联的 behavior。`ConcreteState` classes 实现 `State` interface，并确定与 `Context` 的某个特定 concrete state 相关联的 behavior。state 之间的 transitions 既可以在 `Context` 中定义，也可以在 `ConcreteState` classes 中定义。后一种选择更灵活，但要求 `ConcreteState` 拥有一个指向 `Context` 的 reference，以便设置其当前 state。它还要求任何 `ConcreteState` class 至少知晓另一个 `ConcreteState`。

            - 现在让我们把 State pattern 应用到我们的 `Animal` class 上，并通过在 `Animal` object 进入一个新 state 时添加 announcements 来稍微 extend 它。

          - 模式实现

            - 首先，我们为不同的 state 定义一个 common interface。这个 interface 将对应我们在上一节看过的 diagram 中的 `State`：

            - 
              ~~~
              interface State {
              
                  void observe(); // used to observe the current behavior of Animal
              
                  void onStateEntry(); // invoked when the state changes
              
                  void onTimePassed(); // triggers the change of the state
              }
              ~~~
              

            - `Animal` class 将对应 diagram 中的 `Context`。我们将向它添加一个 `State state` field 用于存储当前 state，以及相应的 setter。我们将把对 `observe` 和 `onTimePassed` methods 的 invocations 委托给表示当前 state 的 object 的相应 methods。

            - 
              ~~~
              class Animal {
                  private State state;
              
                  public void observe() {
                      state.observe();
                  }
              
                  public void onTimePassed() {
                      state.onTimePassed();
                  }
              
                  public void setState(State state) {
                      if (this.state == null) {
                          this.state = state; // no announcement on initial assignment
                      } else {
                          this.state = state;
                          this.state.onStateEntry();
                      }
                  }
              
                  @Override
                  public String toString() {
                      return "Animal";
                  }
              }
              ~~~
              

            - 之后，我们为这两个 state 创建 `State` interface 的 implementations。它们中的每一个都将对应 diagram 中的一个 `ConcreteState`。在这个例子中，我们选择让 state objects 定义它们到另一个 state 的 transition 何时以及何地发生。

            - 下面是 "calm" state 的 implementation：

            - 
              ~~~
              class CalmState implements State {
                  private final Animal animal;
              
                  CalmState(Animal animal) {
                      this.animal = animal;
                  }
              
                  @Override
                  public void observe() {
                      System.out.println(animal + " is lying in the grass.");
                  }
              
                  @Override
                  public void onStateEntry() {
                      System.out.println(animal + " calms down and stops.");
                  }
              
                  @Override
                  public void onTimePassed() {
                      animal.setState(new AngryState(animal));
                  }
              }
              ~~~
              

            - 而下面是 "angry" state 的 implementation：

            - 
              ~~~
              class AngryState implements State {
                  private final Animal animal;
              
                  AngryState(Animal animal) {
                      this.animal = animal;
                  }
              
                  @Override
                  public void observe() {
                      System.out.println(animal + " is chasing you. Run away!");
                  }
              
                  @Override
                  public void onStateEntry() {
                      System.out.println(animal + " has spotted you.");
                  }
              
                  @Override
                  public void onTimePassed() {
                      animal.setState(new CalmState(animal));
                  }
              }
              ~~~
              

            - 现在我们终于准备好测试我们的新 implementation 了！

          - 展示

            - 让我们用与之前相同的方式来测试 `Animal` class 的 behavior：

            - 
              ~~~
              class Main {
                  public static void main(String[] args) {
                      Animal animal = new Animal();
                      animal.setState(new CalmState(animal));
              
                      for (int i = 0; i < 4; i++) {
                          animal.observe();
                          animal.onTimePassed();
                      }
                  }
              }
              ~~~
              

            - 现在让我们 run 这段 code 并看看 output（这次当这个 animal 的 state changes 时，我们会显示 announcements）：

            - 
              ~~~
              Animal is lying in the grass.
              Animal has spotted you.
              Animal is chasing you. Run away!
              Animal calms down and stops.
              Animal is lying in the grass.
              Animal has spotted you.
              Animal is chasing you. Run away!
              Animal calms down and stops.
              ~~~
              

            - 我们可以通过添加 `State` 的其他 implementations 并定义它们的 transitions 来 extend 这个 animal 的 behavior。

          - Conclusion

            - 当你的 class 的 behavior 取决于它当前的 state 并在 runtime 期间 changes，或者当你的 class 的 methods 有大量 [if-else statements](https://hyperskill.org/learn/step/19054) 时，State pattern 会有帮助。然而，这个 pattern 要求你创建额外的 interfaces 和 implementations，并且如果你的 class 只有很少且很少 changes 的 states，可能会导致 code 的 excessive complexity。如果在合适的 cases 中使用，这个 pattern 允许通过添加由新的 classes 表示的更多 states 来 easy extension 这个 class，这些 classes encapsulate 必要的 behavior。
