# Abstract factory

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Creational patterns

###### Abstract factory

          - 想象你是某个 factory 的老板*，*任何生产你能想象到的任何产品的 factory。你有一个正在被使用的完美的 creational algorithm。然而，有一天你决定扩展业务，在另一个城市再开一个 factory。这意味着你必须为旧的和新的 factories 封装你的 creational algorithm。这就是 *Abstract Factory* 所涉及的内容。

          - Abstract Factory pattern

            - **Abstract Factory** 是 creational patterns 之一。它封装 related 或 dependent objects 的 creational process。这里最有趣的是，不需要指定这些 objects 的 [concrete classes](https://hyperskill.org/learn/step/5732)。

            - ![](../../media/20f0cf0db07a3d593217f139b6d5c1fcd5835b100676fe39133472bc519b6173.png)

            - 让我们进入正题，创建一个 *TableFactory*。我们想成为一家杰出的公司，所以像 IKEA 一样，我们将生产易于搭建的东西。因此，也有必要创建 *ToolsFactory*。在开始实现之前，澄清 *Abstract Factory* 的定义很重要。这个 pattern 是 creational，所以一般来说，它不应该修改所提供的 objects，它应该只是以简单的方式提供它们。

          - 示例：TableFactory

            - 首先，让我们定义我们的 *Table* interface 以及它的 *Kitchen* 和 *Office* implementations：

            - 
              ~~~
              interface Table {
                  String getTable();
              }
              
              public class KitchenTable implements Table {
                  @Override
                  public String getTable() {
                      return "This is a kitchen table";
                  }
              }
              
              public class OfficeTable implements Table {
                  @Override
                  public String getTable() {
                      return  "This is an office table";
                  }
              }
              ~~~
              

            - 其次，我们需要将为完整套件提供的 tools：

            - 
              ~~~
              interface TableTools {
                  String getTool();
              }
              
              public class KitchenTableTool implements TableTools {
                  @Override
                  public String getTool() {
                      return "These are kitchen table tools";
                  }
              }
              
              public class OfficeTableTool implements TableTools {
                  @Override
                  public String getTool() {
                      return "These are office table tools";
                  }
              }
              ~~~
              

            - 第三，是时候创建一个 *AbstractFactory* 了。我们拥有 relational objects 所需的全部部件。例如，*KitchenTableTools* 与 *KitchenTable* 相关。这意味着我们需要在 *TableFactory* 中封装 creational process，最终我们就会得到 **Abstract Factory** pattern。

            - 
              ~~~
              interface TableFactory {
                  Table makeTable();
                  TableTools makeTableTools();
              }
              
              public class KitchenTableFactory implements TableFactory {
                  @Override
                  public Table makeTable() {
                      return new KitchenTable();
                  }
              
                  @Override
                  public TableTools makeTableTools() {
                      return new KitchenTableTool();
                  }
              }
              
              public class OfficeTableFactory implements TableFactory {
                  @Override
                  public Table makeTable() {
                      return new OfficeTable();
                  }
              
                  @Override
                  public TableTools makeTableTools() {
                      return new OfficeTableTool();
                  }
              }
              
              ~~~
              

            - 最后，让我们测试我们创建的东西。两位幸运的顾客来到我们的商店，一位 *cook* 和一位 *office manager*。他们想买用于工作的 tables。

            - 
              ~~~
              Table table;
              TableTools tableTools;
              
              TableFactory kitchenTableFactory = new KitchenTableFactory();
              TableFactory officeTableFactory = new OfficeTableFactory();
              
              System.out.println("-I work as a cook. I need a kitchen table");
              System.out.println("-Got It! Give me a sec,- Calling the KitchenTableFactory. - Bring me the KitchenTable with KitchenTableTools");
              Thread.sleep(5000);
                      
              table = kitchenTableFactory.makeTable();
              tableTools = kitchenTableFactory.makeTableTools();
              
              System.out.println(table.getTable() + "\n" + tableTools.getTool());
              System.out.println("-There they are!\n");
              Thread.sleep(5000);
              
              System.out.println("-I am an office manager. I need an office table");
              System.out.println("-Got It! Give me a sec,- Calling the OfficeTableFactory. - Bring me the OfficeTable with OfficeTableTools");
              Thread.sleep(5000);
                      
              table = officeTableFactory.makeTable();
              tableTools = officeTableFactory.makeTableTools();
              
              System.out.println(table.getTable() + "\n" + tableTools.getTool());
              System.out.println("-There they are!");
              ~~~
              

            - 最终的输出是：

            - 
              ~~~
              -I work as a cook. I need a kitchen table
              -Got It! Give me a sec,- Calling the KitchenTableFactory. - Bring me the KitchenTable with KitchenTableTools
              This is a kitchen table
              These are kitchen table tools
              -There they are!
              
              -I am an office manager. I need an office table
              -Got It! Give me a sec,- Calling the OfficeTableFactory. - Bring me the OfficeTable with OfficeTableTools
              This is an office table
              These are office table tools
              -There they are!
              ~~~
              

          - 结论

            - 我们实现了一个控制 creational process 的 *TableFactory*。每个 factory implementation 都封装了它的 product。例如，*KitchenTableFactory* 封装了 *KitchenTable* 和 *KitchenTableTools*。好处之一是我们能确保得到与相应 *Table* 匹配的正确 *TableTools*。

            - 1) Abstract Factory 提供一个 interface（或 [abstract class](https://hyperskill.org/learn/step/5732)），用于创建一族 related objects，而无需指定它们的 concrete classes。

            - 2) Abstract Factory 基于 composition：object creation 发生在一个通过 factory interface（或 abstract class）访问的 method 中。

            - 3) Abstract Factory 通过减少运行代码中 classes 的 concrete dependencies 来确保 low coupling 。
