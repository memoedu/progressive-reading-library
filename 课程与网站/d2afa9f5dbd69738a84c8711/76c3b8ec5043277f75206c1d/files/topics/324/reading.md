# Factory method

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Creational patterns

###### Factory method

          - 如果你想理解 [factory patterns](https://hyperskill.org/learn/step/5761)，**Factory Method** **pattern** 是一个很好的起点。它可能是最简单的，也是最容易实现的。

          - 想象一种情况：你是一家工厂的 CEO。你很幸运，团队里有一位 qualified engineer，只要给出 specification：TYPE_A 或 TYPE_B*，*他就能在你的工厂里创建任何 type of product。这就是 Factory Method design pattern 所讲的内容。

          - 这个 pattern 定义了一个用于创建 object 的 interface，但把决定哪个 class 去 [instantiate](https://hyperskill.org/learn/step/5761) 留给 subclasses。简单来说，Factory Method 允许 class 把 [instantiation](https://hyperskill.org/learn/step/5761) delegate 给 subclasses。任何 factory 的目标都是让 client 摆脱创建 class instances 或 class hierarchy 的任务。Factory Method 是 **Template Method pattern** 的一个特例，即负责创建所需 type of object 的那个 variable step。

          - Factory Method 的结构

            - Factory Method pattern 具有以下 components：

              - `Creator`;

              - `ConcreteCreator`;

              - `Product`;

              - `ConcreteProduct`.

            - ![](../../media/efc86c054b3c0f8eec2402b061883e9eb8c95988c2a649c6d2077b29d549a9e0.png)

            - 这些 components 执行不同的 functions：

              - **Creator** 声明一个用于创建 product 的 abstract 或 virtual method。它在自己的 implementation 中使用 [factory method](https://hyperskill.org/learn/step/5761)。其中一些例子是 `HeroFactory`、`MusicFactory`、`FurnitureFactory`、`DBFactory`。

              - **ConcreteCreator** 实现一个返回 `ConcreteProduct` 的 factory method。例如，`RockMusicFactory`、`DoorFurnitureFactory`、`MongoDBFactory`。

              - **Product** 定义由 factory method 创建的 products 的 interface。例如，`Robot`、`Detail`、`Transport`、`Hero`、`File`、`Furniture`。

              - **ConcreteProduct** 确定一种特定的 type of products，例如 `RobotCleaner`、`ElfHero`、`MP3File`、`Detail13`。

            - 这个 pattern 在 JDK 中可用于 `java.util`、`java.io` 和 `javax.persistence`。

          - Practice example

            - 让我们把开头那个 abstract example 变得稍微更具体、更详细一些。如你所记得的，你是一家工厂的 CEO。假设这家工厂生产 tables：它们在家里确实不可或缺。你和一位 qualified employee 一起工作，他是一位 engineer，正如你可能已经猜到的，他就是你的 factory method。

            - 首先，让我们定义 [abstract class](https://hyperskill.org/learn/step/5761) `Table`*：*

            - 
              ~~~
              abstract class Table {
                  private String name;
              
                  Table(String name) {
                      this.name = name;
                  }
              
                  String getName() {
                      return name;
                  }
              
                  void attachLegs() {
                      System.out.println("Attaching Legs");
                  }
              
                  void attachTableTop() {
                      System.out.println("Attaching tabletop");
                  }
              }
              ~~~
              

            - 其次，我们应该定义两个具体的 tables：`TableOffice` 和 `TableKitchen` 这两个 classes。注意，这个 abstract class 有一个 constructor，这对经验不多的 Java developers 来说有时很棘手。

            - 
              ~~~
              class TableOffice extends Table {
                  TableOffice(String name) {
                      super(name);
                  }
              }
              
              class TableKitchen extends Table {
                  TableKitchen(String name) {
                      super(name);
                  }
              }
              ~~~
              

            - 第三，让我们创建我们的 factory。我们把它称为 `TableStore`*，*即 abstract `TableFactory` 的 implementation*：*

            - 
              ~~~
              abstract class TableFactory {
              
                  abstract Table createTable(String type);
              
                  Table orderTable(String type) {
                      Table table = createTable(type);
                      if (table == null) {
                          System.out.println("Sorry, we are not able to create this kind of table\n");
                          return null;
                      }
                      System.out.println("Making " + table.getName());
                      table.attachLegs();
                      table.attachTableTop();
                      System.out.println("Created " + table.getName() + "\n");
                      return table;
                  }
              }
              
              class TableStore extends TableFactory {
                  @Override
                  Table createTable(String type) {
                      if (type.equals("office")) {
                          return new TableOffice("Office Table");
                      } else if (type.equals("kitchen")) {
                          return new TableKitchen("Kitchen Table");
                      } else return null;
                  }
              }
              ~~~
              

            - 最后，这是我们的 `TestDrive` code 和 output：

            - 
              ~~~
              class TestDrive {
                  public static void main(String[] args) {
                      TableStore tableStore = new TableStore();
                      Table strangeTable = tableStore.orderTable("Mysterious table");
                      Table officeTable = tableStore.orderTable("office");
                      Table kitchenTable = tableStore.orderTable("kitchen");
                  }
              }
              ~~~
              

            - 
              ~~~
              Sorry, we are unable to create this kind of table
              
              Making Office Table
              Attaching Legs
              Attaching tabletop
              Created Office Table
              
              Making Kitchen Table
              Attaching Legs
              Attaching tabletop
              Created Kitchen Table
              ~~~
              

          - Conclusion

            - Factory Method pattern 在你需要以下情况时很有用：

              - 处理构造 objects 的复杂过程；

              - 减少为添加另一个 product 所需的时间；

              - 用一个 product 替换另一个 product。
                 
