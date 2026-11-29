# Data Access Object for JDBC

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Data Access Object for JDBC

        - 几乎所有的 software applications 都使用来自不同 sources 的 foreign data。这些 sources 可以是 databases、files 以及许多其他东西。来自这些 sources 的 data 可以以特定于每个 source 的不同方式被 accessed、modified 和 saved。

        - **Data Access Object**（**DAO**）是一个 **structural pattern**，它声明一个用于 access 和 modify data 的 interface。这个 interface 可以包含各种用于处理 data 的 methods。一些最流行的 methods 是 `read`、`delete`、`create` 和 `update`（**CRUD** methods）。一旦声明了 interface，你需要为每个特定的 data source 创建一个 implementation。一个 implementation 在底层隐藏了 data access methods 中的差异。Client code 使用 DAO interface 而不是特定的 implementation。因此，client code 对底层 data source 一无所知。这允许你只需选择正确的 implementation，就能在 application code 中与任何 data source 一起工作。

        - 带有 in-memory data source 的 DAO

          - 假设我们有一个 class `Developer`。这个 application 将与 `Developer` 的 objects 一起工作：

          - 
            ~~~
            public class Developer {
                private int id;
                private String name;
            
                // constructor
                // getters and setters
            
                @Override
                public String toString() {
                    return "Developer: [Id " + id
                            + ", Name : " + name + " ]";
                }
            }
            
            ~~~
            

          - 对于 `Developer` 的 object，让我们创建一个 DAO interface：

          - 
            ~~~
            public interface DeveloperDao {
                List<Developer> findAll();
                Developer findById(int id);
                void add(Developer developer);
                void update(Developer developer);
                void deleteById(int id);
            }
            ~~~
            

          - 这个 DAO interface 定义了在创建的 class objects 上执行 `create`、`read`、`update` 和 `delete` operations 的 abstract methods。这个 interface 具有高度的 abstraction。没有任何与特定 data source 相关的细节。

          - 让我们创建一个实现 `DeveloperDao` interface 的 class `InMemoryDeveloperDao`：

          - 
            ~~~
            public class InMemoryDeveloperDao implements DeveloperDao {
            
                // list is working as a data source
                private final List<Developer> developers;
            
                public InMemoryDeveloperDao() {
                    this.developers = new ArrayList<>();
                    System.out.println("Developers data structure created");
                }
            
                @Override
                public List<Developer> findAll() {
                    return new ArrayList<>(developers);
                }
            
                @Override
                public Developer findById(int id) {
                    Developer found = findByIdInternal(id);
                    if (found == null) {
                        System.out.println("Developer: Id " + id + ", not found");
                        return null;
                    }
                    System.out.println("Developer: Id " + id + ", found");
                    return new Developer(found.getId(), found.getName());
                }
            
                @Override
                public void add(Developer developer) {
                    developers.add(developer);
                    System.out.println("Developer: Id " + developer.getId() +
                            ", name: " + developer.getName() + " added");
                }
            
                @Override
                public void update(Developer developer) {
                    Developer found = findByIdInternal(developer.getId());
                    if (found != null) {
                        found.setName(developer.getName());
                        System.out.println("Developer: Id " + developer.getId() + ", updated");
                    } else {
                        System.out.println("Developer: Id " + developer.getId() + ", not found");
                    }
                }
            
                @Override
                public void deleteById(int id) {
                    Developer found = findByIdInternal(id);
                    if (found != null) {
                        developers.remove(found);
                        System.out.println("Developer: Id " + id + ", deleted");
                    } else {
                        System.out.println("Developer: Id " + id + ", not found");
                    }
                }
            
                private Developer findByIdInternal(int id) {
                    for (Developer developer : developers) {
                        if (id == developer.getId()) {
                            return developer;
                        }
                    }
            
                    return null;
                }
            }
            ~~~
            

          - `InMemoryDeveloperDao` class 实现了创建、更新、读取和删除 `Developer` objects 所需的所有 methods。一个 objects 的 `List` 被用作简单的 data source。

          - 我们为 `findAll` method 返回 list 的一个 copy，为 `findById` method 返回 `Developer` object 的一个 copy。这帮助我们 encapsulate data 并保护原始 data 免受 modification。要 modify object，应使用 interface 的 `update` method。

          - 让我们看一个 client code 的示例，其中使用 `InMemoryDeveloperDao` 来演示 Data Access Object pattern 的用法。

          - 
            ~~~
            public class DaoPatternDemo {
                public static void main(String[] args) {
                    // Initialize InMemoryDeveloperDao
                    DeveloperDao developerDao = new InMemoryDeveloperDao();
            
                    // add the data
                    developerDao.add(new Developer(
                             0, "Ada")); // Developer: Id 0, name: Ada added
                    developerDao.add(new Developer(
                             1, "Rob")); // Developer: Id 1, name: Rob added
            
                    // print all developers
                    for (Developer developer : developerDao.findAll()) {
                        System.out.println(  // Developer: [Id 0, Name : Ada ]
                                developer);  // Developer: [Id 1, Name : Rob ]
                    }
            
                    // find developer by id
                    developerDao.findById(0);  // Developer: Id 0, found
                    developerDao.findById(10); // Developer: Id 10, not found
            
                    // update developer data
                    Developer developer = developerDao.findById(0); // Developer: Id 0, found
                    developer.setName("Adelaida");
                    developerDao.update(developer); // Developer: Id 0, updated
            
                    //delete the developer
                    developerDao.deleteById(0); // Developer: Id 0, deleted
                    developerDao.deleteById(10); // Developer: Id 10 not found
                    developerDao.findById(0); // Developer: Id 0, not found
                }
            
            }
            ~~~
            

          - 这个示例向我们展示了 DAO pattern 的行为。在这种情况下，[main method](https://hyperskill.org/learn/step/20188) 只是使用 instance `DeveloperDao` 来对多个 `Developer` objects 执行 CRUD operations。interface 的 [method signatures](https://hyperskill.org/learn/step/20188) 独立于 `Developer` class 的内容。如果你向 `Developer` class 添加一个额外的 field，则无需对 `DeveloperDao` 或使用它的 classes 进行更改。这个过程最重要的方面是 `DeveloperDao` 如何隐藏关于 objects 如何被 stored、updated 和 removed 的所有 low-level information。

          - 在生产应用中，没有人会把 data 保存在 `List` 或其他 `Collections` 中。让我们看看 DAO pattern 如何与 databases 一起工作。

        - 带有 JDBC implementation 的 DAO

          - 在这一部分，我们将基于基本的 **JDBC API** 创建一个 data layer。要使用 JDBC access 一个 database，我们使用要连接的 database 的 JDBC URL。让我们引入执行 SQL queries 的 helper `DbClient` class：

          - 
            ~~~
            public class DbClient {
                private final DataSource dataSource;
            
                public DbClient(DataSource dataSource) {
                    this.dataSource = dataSource;
                }
            
                public void run(String str) {
                    try (Connection con = dataSource.getConnection(); // Statement creation
                         Statement statement = con.createStatement()
                    ) {
                        statement.executeUpdate(str); // Statement execution
                    } catch (SQLException e) {
                        e.printStackTrace();
                    }
                }
            
                public Developer select(String query) {
                    List<Developer> developers = selectForList(query);
                    if (developers.size() == 1) {
                        return developers.get(0);
                    } else if (developers.size() == 0) {
                        return null;
                    } else {
                        throw new IllegalStateException("Query returned more than one object");
                    }
                }
            
                public List<Developer> selectForList(String query) {
                    List<Developer> developers = new ArrayList<>();
            
                    try (Connection con = dataSource.getConnection();
                         Statement statement = con.createStatement();
                         ResultSet resultSetItem = statement.executeQuery(query)
                    ) {
                        while (resultSetItem.next()) {
                            // Retrieve column values
                            int id = resultSetItem.getInt("id");
                            String name = resultSetItem.getString("name");
                            Developer developer = new Developer(id, name);
                            developers.add(developer);
                        }
            
                        return developers;
                    } catch (SQLException e) {
                        e.printStackTrace();
                    }
            
                    return developers;
                }
            }
            ~~~
            

          - 我们使用 `run` method 在 database 中创建和更新 data。`select` method 用于 selecting data。

          - 可以复用一个 model class，它表示 developer database 的 `Developer` table 的单个 row。让我们使用我们之前编写的 `Developer` DAO 和 `DeveloperDao` interface。

          - 
            ~~~
            public class Developer { ... }
            
            public interface DeveloperDao { ... }
            ~~~
            

          - 现在我们更新功能，借助 `DbClient` class methods 在 `DbDeveloperDao` class 中创建所有 `DeveloperDao` interface methods。

          - 
            ~~~
            public class DbDeveloperDao implements DeveloperDao {
                private static final String CONNECTION_URL = "jdbc:sqlite:developer.db";
            
                private static final String CREATE_DB = "CREATE TABLE IF NOT EXISTS DEVELOPER(" +
                        "id INTEGER PRIMARY KEY," +
                        "name TEXT NOT NULL);";
                private static final String SELECT_ALL = "SELECT * FROM DEVELOPER";
                private static final String SELECT = "SELECT * FROM DEVELOPER WHERE id = %d";
                private static final String INSERT_DATA = "INSERT INTO DEVELOPER VALUES (%d , '%s')";
                private static final String UPDATE_DATA = "UPDATE DEVELOPER SET name " +
                        "= '%s' WHERE id = %d";
                private static final String DELETE_DATA = "DELETE FROM DEVELOPER WHERE id = %d";
            
                private final DbClient dbClient;
            
                public DbDeveloperDao() {
                    SQLiteDataSource dataSource = new SQLiteDataSource();
                    dataSource.setUrl(CONNECTION_URL);
            
                    dbClient = new DbClient(dataSource);
                    dbClient.run(CREATE_DB);
                    System.out.println("Developers data structure create");
                }
            
                @Override
                public void add(Developer developer) {
                    dbClient.run(String.format(
                            INSERT_DATA, developer.getId(), developer.getName()));
                    System.out.println("Developer: Id " + developer.getId() +
                            ", name: " + developer.getName() + " added");
                }
            
                @Override
                public List<Developer> findAll() {
                    return dbClient.selectForList(SELECT_ALL);
                }
            
                @Override
                public Developer findById(int id) {
                    Developer developer = dbClient.select(String.format(SELECT, id));
            
                    if (developer != null) {
                        System.out.println("Developer: Id " + id + ", found");
                        return developer;
                    } else {
                        System.out.println("Developer: Id " + id + ", not found");
                        return null;
                    }
                }
            
                @Override
                public void update(Developer developer) {
                    dbClient.run(String.format(
                            UPDATE_DATA, developer.getName(), developer.getId()));
                    System.out.println("Developer: Id " + developer.getId() + ", updated");
                }
            
                @Override
                public void deleteById(int id) {
                    dbClient.run(String.format(DELETE_DATA, id));
                    System.out.println("Developer: Id " + id + ", deleted");
                }
            }
            ~~~
            

          - 这个 class 中的 SQL code 被写为 `Strings`，并作为 parameters 在 `DbClient` [class methods](https://hyperskill.org/learn/step/20188) 中使用。

          - 最后，是 DAO package 中所有 classes 和 methods 的 test harness。这只是一个带有 main method 的简单 class，可以在 command console 或 IDE 中作为 Java application 运行。`DaoPatternDbDemo` 中的所有 code 与 `DaoPatternDemo` class 中的相同。

          - 
            ~~~
            public class DaoPatternDbDemo {
                public static void main(String[] args) {
                    DeveloperDao developerDao = new DbDeveloperDao(); // Developers data structure create
            
                    // use the code from the DaoPatternDemo class
                }
            }
            ~~~
            

          - 结果，`Developer` object 被成功创建（`id` 由 DAO 设置）。Methods 可以通过它们的 `id` 找到一个 `Developer`，更新它们的 `name`，列出所有 `Developers`，并通过 `id` 删除一个 `Developer`。

          - 用于处理这种 type of data store 的 `DbDeveloperDao` class。我们 application 的其余部分不需要 changes，并按预期 works。

        - Conclusion

          - DAO 为处理 data source 所需的 access mechanism 声明一个 interface。这个 data source 可以是任何东西，例如，一个简单的 file、in-memory data，以及可以借助 JDBC API 使用的各种 databases。

          - DAO 向其 clients 完全 hides data source 的 implementation details。由于 DAO 提供给其 clients 的 interface 在 data source 的 underlying implementation changes 时不会改变，这个 pattern 允许 DAO 适应不同的 storage schemes，而不影响 clients 或 business components。这个 DAO pattern 没有指定我们应该在 interface 中描述哪些 methods 并相应地 implement。

          - 本质上，DAO 充当 application code 与 data source 之间的 adapter。这允许你 customize 与 database 配合工作的 implementation，而无需在其他 modules 中做 changes，或者完全用一个 implementation 替换另一个。
