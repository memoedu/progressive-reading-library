# Functional decomposition

## Computer science

### Programming languages

#### Java

##### Code organization

###### Methods

###### Functional decomposition

        - 你已经知道如何在 Java 中创建 simple methods。这是一项非常有用的技能，可以帮助你缩短代码、复用一些 operations，并让你的程序更易读。

        - 一步一步地，你的 programming tasks 变得越来越复杂，你的 methods 也是如此。尽管你可以创建一个被包裹在一个 solid method 甚至一个 `main` method 中的复杂程序，但更好的做法是把程序划分为若干更具体、易于阅读和理解的 methods。把一个复杂程序划分为 subroutines 的方法称为 **[functional decomposition](https://hyperskill.org/learn/step/10570)**。
          
          
          
          在本主题中，我们将看到如何把某个特定问题的 solution decompose 为 methods。

        - 解决 complex tasks

          - 把一些问题 decompose 为若干 subproblems 的想法本身相当直观。如果你想烤一个披萨，你不会只是把所有食材放进烤箱：相反，你会把这个过程拆分为一个个独立的任务——从制作面团到实际烘烤。*Functional* decomposition 与烤披萨无关，但它基于同样的原则：把一个 problem 拆分为称为 methods 的小块。

          - 让我们考虑一个例子。设想一个模拟 Smart home app 的程序。这个 app 用于控制可以远程访问的家用设备：无线音箱系统、灯、家庭安防、门锁，甚至机器人。假设我们有一个简单的 Smart home app，它可以执行三个 actions：打开或关闭音乐、开灯和关灯，以及控制门锁。让我们把这些 actions 视为我们计算机程序的组成部分。

          - 如果我们 decompose 这个 task，那么它的 algorithm 大体上可以这样描述：

            - Parse 输入数据（输入的 password）；

            - Check 这个 password 是否正确；

            - 询问用户他们想做什么；

            - 如果这个 action 受支持，就 perform 它。

          - 设想你把这个程序包裹在代码中，但没有使用任何 method。它的结构会是这样：

          - 
            ~~~
                    // ...
                    int password = 76543210;
                    String speakersState;
                    String lampState;
                    String doorState;
            
                    // reading the password
                    System.out.println("Enter password: ");
                    int passwordInput = scanner.nextInt();
            
                    // checking if the password is correct
                    if (passwordInput != password) {
                        System.out.println("Incorrect password!");
                    } else {
                        // asking the user what they want to do
                        System.out.println("Choose the object: 1 – speakers, 2 – lamp, 3 – door");
                        String action = scanner.next();
                        
                        switch (action) {
                            case "1":
                                // asking the user about speakers
                                
                                switch (speakersState) {
                                    case "on":
                                        // ...
                                    case "off":
                                        // ...
                                    default:
                                        // ...
                                }
                                break;
                            case "2":
                                // asking the user about lights...
                            case "3":
                                // asking the user about the door...
                            }
                    }
            ~~~
            

          - 尽管你看到的只是一个真实程序的截断版本，这段代码看起来仍然过于臃肿。与此同时，它对我们的问题运行得完全正常，我们本可以就这样保留它。然而，之后我们可能想根据自己的需求调整它或扩展它的 functionality。

          - 如果我们希望这段代码能为许多用户而不只是一个用户工作，或者扩展 actions 的数量、让它们更复杂，那该怎么办？这段代码的某些部分会有用，而某些部分可能会被删除。为了让这段代码不那么特定、更加灵活，我们可以使用 *functional* decomposition。

        - 把一个程序 decompose 为 methods

          - **Functional decomposition** 就是把一个 problem decompose 为若干 functions 或 methods 的过程。每个 method 完成一个特定的 task，这样我们就可以依次 perform 这些 methods 来得到我们需要的结果。当我们看一个 problem 时，我们需要思考哪些 actions 我们可能想重复多次，或者反过来，单独 perform。这就是我们得到所需 methods 的方式。结果是，这些 methods 更易于阅读、理解、复用、测试和调试。

          - 让我们再次看看我们的 Smart home app，弄清楚哪些步骤可以转化为独立的 methods。首先，我们可以把主要的 operations 分成三个 methods：一个 method 控制音乐，另一个开灯和关灯，第三个操作门锁。看看控制音乐的 method `controlMusic()`。

          - Methods `controlLight()` 和 `controlDoor()` 遵循相同的 algorithm。

          - 
            ~~~
            // method that turns the music on and off
            
            public static void controlMusic() {
                Scanner scanner = new Scanner(System.in);
                System.out.println("on/off?");
                String tumbler = scanner.next();
                if (tumbler.equals("on")) {
                    System.out.println("The music is on");
                } else if (tumbler.equals("off")) {
                    System.out.println("The music is off");
                } else {
                    System.out.println("Invalid operation");
                }
            }
            ~~~
            

          - 这些 controlling methods perform 我们 app 提供的主要 actions。当然，这些 actions 被大大简化了，但这里的主要目标是展示修改我们程序 functionality 的过程。

          - 为了让一切正常工作，我们需要创建一个检查 password 的 method。

          - 
            ~~~
            // method that verifies the password and gives access to Smart home actions if the password is correct
            public static void accessSmartHome() {
                Scanner scanner = new Scanner(System.in);
                final int password = 76543210;
                System.out.println("Enter password: ");
                int passwordInput = scanner.nextInt();
                if (passwordInput == password) {
                    chooseAction();
                } else {
                    System.out.println("Incorrect password!");
                }
            }
            ~~~
            

          - 此外，我们需要一个带有主菜单的 method，你可以在其中选择 action，因此我们创建了一个 method `chooseAction()`。这个 method 询问用户他们想 perform 哪个 action，并把控制权交给 perform 所选 action 的 method。

          - 最后，我们可以在 `main` method 中运行我们 decomposed 的 program，这个 method 在我们的 program 启动时被调用一次：

          - 
            ~~~
            public static void main(String[] args) {
                accessSmartHome();
            }
            ~~~
            

          - 这个 method 调用 `accessSmartHome`，它要求输入 password，并且如果它正确，就允许我们 manage 这个 Smart home。

        - 添加 new features

          - 现在，如果我们想添加另一个 action，我们所要做的就是定义带有这个 action 的 method。例如，我们有了一个新的 Smart device，一个 electric kettle。我们创建一个 method，它将它 switches on and off。为了获得对新 method 的访问，我们需要通过添加一个新的 case statement 来修改 `chooseAction()` method：

          - 
            ~~~
            // method that controls electric kettle
            public static void controlKettle() {
                // ...
            }
            
            // method with the main menu for choosing the action
            public static void chooseAction() {
                Scanner scanner = new Scanner(System.in);
            // adding case 4
                System.out.println("Choose the object: 1 – speakers, 2 – lamp, 3 – door, 4 – kettle");
                // ...
                    case 4:
                        controlKettle();
                        break;
                // ...
                }
            ~~~
            

          - 如你所见，我们现在有了一个真正 functioning 的 program，如果我们决定稍微改变它，它不会 fall apart。我们可以轻松地 test 单独的 components，因为它们被定义在单独的 methods 中。这也使得将来 support 这个 program 更容易。

        - 结论

          - 在本主题中，我们学习了 functional decomposition 的重要性。它被用来将一个 program 划分为若干个 methods。这种方法有很多优点。它帮助我们：

            - structure 这个 code；

            - 遵循这个 program 的 general logic；

            - 轻松地 make changes；

            - test 单独的 methods。

          - Functional decomposition 并不是一切的关键，但使用这种方法将帮助你创建整洁且易于理解的 programs，这些 programs 易于 work with。
