# Default methods

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Interfaces and abstract classes

###### Default methods

            - 正如你可能记得的，interface methods 默认是 abstract 的。这意味着它们不能有 body。相反，它们只是声明一个 [signature](https://hyperskill.org/learn/step/11354)。然而有一种 method 可以有 body。这样的 methods 被称为 `default`，并且自 Java 8 起可用。

            - 带 body 的 Methods

              - [Default methods](https://hyperskill.org/learn/step/11354) 与 abstract 的相反。它们有一个 implementation：

              - 
                ~~~
                interface Feature {
                    default void action() {
                        System.out.println("Default action");
                    }
                }
                ~~~
                

              - 为了表示一个 method 是 `default`，保留了关键字 `default`。记住，一个 interface method 默认被视为 `abstract`。所以你需要通过在带 body 的 methods 前放置 `default` 关键字来显式指明这一点，否则会发生 compilation error。

              - 尽管 default methods 已被实现，你不能像 `Feature.action()` 那样直接从 interface 调用它们。你仍然需要一个实现了该 interface 的 class 的 object：

              - 
                ~~~
                class FeatureImpl implements Feature {
                }
                ...
                
                Feature feature = new FeatureImpl();
                feature.action(); // Default action
                ~~~
                

              - 如果你想在 class 中自定义一个 default method，只需像普通 method 一样 override 它：

              - 
                ~~~
                class FeatureImpl implements Feature {
                    public void action() {
                        System.out.println("FeatureImpl-specific action");
                    }
                }
                ...
                
                Feature feature = new FeatureImpl();
                feature.action(); // FeatureImpl-specific action
                ~~~
                

              - 有时 default methods 非常庞大。为了使分解这样的 methods 成为可能，Java 允许在 interface 内声明 private methods：

              - 
                ~~~
                interface Feature {
                    default void action() {
                        String answer = subAction();
                        System.out.println(answer);
                    }
                
                    private String subAction() {
                        return "Default action";
                    }
                }
                ~~~
                

            - 为什么需要它们

              - 正如 Interface 主题中提到的，interface 的主要思想是声明 functionality。Default methods 扩展了这一思想。它们不仅声明 functionality，还实现它。主要原因是支持 backward compatibility。让我们考虑一个例子。

              - 假设你编写一个游戏，其中有几种类型的 characters。这些 characters 能够在一个 map 内移动。这由 `Movable` interface 表示：

              - 
                ~~~
                interface Movable {
                    void stepAhead();
                    void turnLeft();
                    void turnRight();
                }
                ~~~
                

              - 所以我们有了这个 interface 以及许多实现它的 classes。例如，一个 `Batman` character：

              - 
                ~~~
                class Batman implements Movable {
                    public void stepAhead() {...}
                    public void turnLeft() {...}
                    public void turnRight() {...}
                }
                ~~~
                

              - 然后你决定 characters 应该能够转身。这意味着你需要将 `turnAround` method 添加到 `Movable`。你可以为所有实现该 interface 的 classes 实现这个 method。另一种方式是在 interface 中声明一个 `default` method。这样你就不必在所有 classes 中实现它。

              - 另一个情况变得更糟的例子是当我们谈论属于 Java standard library 的 interfaces 时。假设 Java maintainers 决定在下一个 release 中用一个新 method 增强一个常用 interface。这意味着如果你要升级 Java 版本，并且你的代码中有实现该 interface 的 classes，你必须实现这个新 method。否则，你的代码将无法 compile。

              - 有时 default methods 有助于避免 code duplication。确实，在我们的情况中，`turnAround` methods 对所有 classes 可能看起来相同。

              - 
                ~~~
                interface Movable {
                    void stepAhead();
                    void turnLeft();
                    void turnRight();
                
                    default void turnAround() {
                        turnLeft();
                        turnLeft();
                    }
                }
                ~~~
                

              - 如果你想为 `Batman` 自定义一个 default implementation，只需 override 它：

              - 
                ~~~
                class Batman implements Movable {
                    public void stepAhead() {...}
                    public void turnLeft() {...}
                    public void turnRight() {...}
                    public void turnAround() {
                        turnRight();
                        turnRight();
                    }
                }
                ~~~
                

            - The diamond problem

              - 假设我们有另一个 interface `Jumpable`，它表示跳跃的能力。该 interface 包含用于原地跳跃以及向左和向右转身跳跃的 abstract methods。它还有一个 `default` method，用于与 `Movable` 具有相同 signature 的转身跳跃。

              - 
                ~~~
                interface Jumpable {
                    void jump();
                    void turnLeftJump();
                    void turnRightJump();
                    default void turnAround() {
                        turnLeftJump();
                        turnLeftJump();
                    }
                }
                ~~~
                

              - `Spiderman` 同时具有 `Movable` 和 `Jumpable` 的能力，所以它的 class 实现了两个 interfaces。注意两个 interfaces 都有具有相同 signature 的 `default` method `turnAround`，但 implementations 不同。应该为这个 class 选择哪一个？为了避免歧义，compiler 强制 programmer 显式提供 implementation，否则它会引发 compilation exception。

              - 
                ~~~
                class Spiderman implements Movable, Jumpable {
                    // define an implementation for abstract methods
                    public void stepAhead() {...}
                    public void turnLeft() {...}
                    public void turnRight() {...}
                    public void jump() {…}
                    public void turnLeftJump() {...}
                    public void turnRightJump() {...}
                
                    // define an implementation for conflicting default method
                    public void turnAround() {
                        // define turnaround for Spiderman
                    }
                }
                ~~~
                

              - 你也可以选择其中一个 default implementations，而不是编写自己的。

              - 
                ~~~
                class Spiderman implements Movable, Jumpable {
                    ...
                    public void turnAround() {
                        Movable.super.turnAround();
                    }
                }
                ~~~
                

              - 一个 class 实现具有相同 signature 的 default method 的不同 interfaces 的问题被称为 **the** **[diamond problem](https://hyperskill.org/learn/step/11354)**。

            - Conclusion

              - 有些 interface methods 有一个 body。这样的 methods 被称为 default，并且在它们的 signature 之前有 `default` keyword。支持 default methods 的 main idea 是提供 backward compatibility。这允许你在不改变所有 implement 这个 interface 的 classes 的情况下，向现有的 interface 添加 new methods。记住，如果一个 class implements 多个 interfaces，并且其中一些有一个具有相同 signature 的 default method，你必须在 class 中为这个 method 定义 implementation。发生这种情况是因为 compiler 无法决定应该使用什么 implementation。
