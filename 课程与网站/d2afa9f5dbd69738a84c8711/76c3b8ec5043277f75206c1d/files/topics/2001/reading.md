# Records

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Records

            - 有时你会在项目中遇到专门用于存储数据的类。对于这些类，布局总是相同的：你有你的 variables、[getters](https://hyperskill.org/learn/step/18329)，以及一个接收创建对象所需全部信息的 constructor，而且在大多数情况下，你还会想要 override `toString()`、`equals()` 和 `hashCode()` 方法。这正是 **Records** 来拯救你的地方。

            - Records

              - 一个 **record** 和类一样，是在 Java 中 [declare](https://hyperskill.org/learn/step/18329) 一个新类型的方式。现在你可能会想，既然我们已经有类来做同样的工作，为什么还需要 records。答案是 boilerplate code，或者更准确地说，是 boilerplate reduction。与 Lombok 之类的东西最大的区别在于，Records 有语言级别的支持，这意味着你不需要任何第三方依赖，因此它们用起来更有吸引力。它们基本上开箱即用就是 value objects，因为它们是 immutable 的：一旦创建，它们的状态就无法被修改。

            - 定义 records

              - 一个新的 Java Record 用 `record` 关键字声明，后面跟着 record 的名称，并以括号结尾。现在让我们创建一个名为 `User` 的空 record。它看起来会是这样：

              - 
                ~~~
                record User() {
                    // empty body
                }
                ~~~
                

              - 好，现在我们创建了第一个 record，但它目前还不是特别有用。让我们给 User 一个 username 和一个 password。我们通过在括号内写 variables 来实现这一点：

              - 
                ~~~
                record User(String username, String password) {
                    // empty body
                }
                ~~~
                

              - 现在我们的 `User` record 有了一个 username 和一个 password variable，但 getters 和 constructor 在哪里呢？它们由 Java Compiler 自动生成。

              - 现在让我们看看这段代码的 `class` 实现：

              - 
                ~~~
                public final class User {
                
                    private final String username;
                    private final String password;
                
                    public User(String username, String password) {
                        this.username = username;
                        this.password = password;
                    }
                
                    public String username() {
                        return username;
                    }
                
                    public String password() {
                        return password;
                    }
                
                    @Override
                    public boolean equals(Object obj) {
                        if (obj == this)
                            return true;
                        if (obj == null || obj.getClass() != this.getClass())
                            return false;
                        var that = (User) obj;
                        return Objects.equals(this.username, that.username) &&
                                Objects.equals(this.password, that.password);
                    }
                
                    @Override
                    public int hashCode() {
                        return Objects.hash(username, password);
                    }
                
                    @Override
                    public String toString() {
                        return "User[" +
                                "username=" + username + ", " +
                                "password=" + password + ']';
                    }
                
                
                }
                ~~~
                

              - 在这里我们可以看到 records 的优势：它们大大减少了编写 boilerplate code 的需要。

            - 自定义 constructors

              - 虽然 constructor 是自动为我们生成的，但我们仍然可以自定义它的实现：

              - 
                ~~~
                public record User(String username, String password) {
                    public User {
                        if (username == null || password == null) {
                            throw new IllegalArgumentException("Username and password must not be null");
                        }
                    }
                }
                ~~~
                

              - 注意 constructor 的写法。与类 constructor 不同，record constructor 没有 formal parameter list：相反，它只是 access modifier，后面跟着 record 的名称，并以花括号结尾。这种 constructor 类型被称为 **compact constructor。**

            - 自定义 getters

              - records 中的 getters 以它们返回的 variable 命名。在上面的例子中，`username` 的 getter 名称会是 `username()`。现在我们可以通过简单地重复相同的方法签名并在花括号中插入我们的代码来自定义这些 getters：

              - 
                ~~~
                public record User(String username, String password) {
                
                  public String username() {
                    return username.toUpperCase(Locale.ENGLISH);
                  }
                }
                ~~~
                

            - Record Patterns

              - Java 21 引入了 **Record Patterns**，这是一个强大的增强功能，允许你在 pattern matching 中直接 deconstruct record values。Record patterns 可以用类似 destructuring 的语法从 record 中 extract values。它与 `instanceof` 无缝配合：

              - 
                ~~~
                Object obj = new User("alice", "secret");
                
                if (obj instanceof User(String username, String password)) {
                    System.out.println("Username: " + username);
                    System.out.println("Password: " + password);
                }
                ~~~
                

              - Records 也与 `switch` 无缝配合：

              - 
                ~~~
                static void printUser(Object obj) {
                    switch (obj) {
                        case User(String username, String password) -> 
                            System.out.println("User: " + username);
                        default -> 
                            System.out.println("Not a User");
                    }
                }
                ~~~
                

              - 这种无缝集成允许在单一步骤中同时进行 type checking 和 data extraction。除此之外，record patterns 还支持 nesting，允许你在单行中 deconstruct 深度结构化的数据。

              - 
                ~~~
                record Name(String first, String last) {}
                record User(Name name, String password) {}
                
                Object obj = new User(new Name("Alice", "Smith"), "secret");
                
                if (obj instanceof User(Name(String first, String last), String password)) {
                    System.out.println("First name: " + first);
                    System.out.println("Last name: " + last);
                }
                ~~~
                

              - 这在解析 JSON、处理 ASTs 或浏览 domain models 等应用中特别有用，因为这些场景中你经常要处理 nested data。

            - 特性与限制

              - 那么 records 的 limitations 是什么？首先，它们不能 extend 一个 class。不过，你仍然可以在另一个 class 内部 declare 它们。它们也是 implicitly final，这意味着它们不能是 abstract，也不能被任何其他 class extended，但你仍然可以用它们 implement interfaces。下一个 restriction 是，除了 record signature 中的那些之外，你不能 declare instance fields，而这些也是 immutable，所以一旦它们被创建，你就不能 change 一个 record 的 values。它们仍然可以是 generic，并且拥有 static components（methods、fields 和 initializers）以及 constructors 和 [instance methods](https://hyperskill.org/learn/step/18329)。它们也与 annotations 兼容。

              - 让我们再总结一下。Records **cannot**：

                - be abstract；

                - extend classes；

                - declare [instance fields](https://hyperskill.org/learn/step/18329)；

                - be extended by classes。

              - 另一方面，records **can**：

                - be declared inside a class；

                - implement interfaces；

                - be generic；

                - be compatible with annotations；

                - have static components；

                - have constructors；

                - have instance methods。

            - Conclusion

              - Records 是在 Java 中 declare 一个 type 的新方式，类似于 classes。使用 records，我们可以减少 immutable data classes 的 boilerplate code，因为大部分代码由 compiler 生成。它们在语言层面受到支持，因此不需要任何 third-party dependencies 就能工作。
