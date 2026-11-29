# Getters and setters

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Access control

###### Getters and setters

            - 在大多数情况下，一个 class 不会把它的 fields 暴露给其他 classes。相反，它通过所谓的 [accessor methods](https://hyperskill.org/learn/step/3599) 使其 fields 可访问。它们提供 [encapsulation](https://hyperskill.org/learn/step/3599)，它让你能够隐藏 implementation details 并控制 data access，从而确保 security。在本主题中，你将了解这种方法提供了哪些 advantages，以及如何正确使用它。

            - Data encapsulation

              - 根据 **data encapsulation** 原则，一个 class 的 fields 不能从其他 classes 直接访问。这些 fields 只能通过那个特定 class 的 methods 访问。

              - 为了访问 hidden fields，程序员编写特殊类型的 methods：**[getters](https://hyperskill.org/learn/step/3599)** 和 **setters**。Getters 只能 read fields，而 setters 只能 write（modify）fields。这两种 methods 都应该是 `public`。

              - 使用这些 methods 给我们带来了一些 advantages：

                - 一个 class 的 fields 可以被设为 read-only、write-only 或两者兼有；

                - 一个 class 可以完全控制 fields 中存储哪些 values；

                - 一个 class 的 users 不知道这个 class 如何存储它的 data，也不依赖于这些 fields。

            - Getters and setters

              - Java 不为 getter 和 setter methods 提供任何特殊 keywords。它们与其他 methods 的主要区别在于它们的 names。

                - **getters** 以 **get** 开头，后面跟着 variable name，并且 [variable](https://hyperskill.org/learn/step/3599) name 的首字母大写；

                - **setters** 以 **set** 开头，后面跟着 variable name，并且 variable name 的首字母大写。

              - 这个 convention 适用于除 `boolean` 之外的任何 type。boolean field 的 **getter** 以 **is** 开头，后面跟着 variable name。

              - **Example 1.** class `Account` 有四个 fields：`id`、`code`、`balance` 和 `enabled`。每个 field 都有一个 keyword **private**，以隐藏该 field，使其不能被其他 classes 直接访问。此外，这个 class 有 **public** getters 和 setters，用于通过这些 methods 访问 fields。

              - 
                ~~~
                class Account {
                
                    private long id;
                    private String code;
                    private long balance;
                    private boolean enabled;
                
                    public long getId() {
                        return id;
                    }
                
                    public void setId(long id) {
                        this.id = id;
                    }
                
                    public String getCode() {
                        return code;
                    }
                
                    public void setCode(String code) {
                        this.code = code;
                    }
                
                    public long getBalance() {
                        return balance;
                    }
                
                    public void setBalance(long balance) {
                        this.balance = balance;
                    }
                
                    public boolean isEnabled() {
                        return enabled;
                    }
                
                    public void setEnabled(boolean enabled) {
                        this.enabled = enabled;
                    }
                }
                ~~~
                

              - 在这里你可以看到 class `Account` 的不同 getters 和 setters。正如 convention 所述，boolean field `enabled` 有一个不同的 getter name：它以单词 `is` 开头，而不是 `get`。

              - 让我们创建这个 class 的一个 instance 并填充 fields，然后从 fields 中读取 values 并输出它们。

              - 
                ~~~
                Account account = new Account();
                
                account.setId(1000);
                account.setCode("62968503812");
                account.setBalance(100_000_000);
                account.setEnabled(true);
                
                System.out.println(account.getId());      // 1000
                System.out.println(account.getCode());    // 62968503812
                System.out.println(account.getBalance()); // 100000000
                System.out.println(account.isEnabled());  // true
                ~~~
                

              - 有时，**getters** 或 **setters** 可以包含更复杂的 logic。例如，**getters** 可能返回 non-stored values（在 runtime 计算），或者 **setters** 在某些情况下也可能根据变化 modify 另一个 field 的 value。但通常，getters 和 setters 只有最少的 programming logic。

              - **Example 2.** 在下面的 class 中，如果传入的 value 是 `null`，setter `setName` 不会 change 当前的 value。

              - 
                ~~~
                class Patient {
                
                    private String name;
                
                    public Patient(String name) {
                        this.name = name;
                    }
                
                    public String getName() {
                        return this.name;
                    }
                    
                    public void setName(String name) {
                        if (name != null) {
                            this.name = name;
                        }
                    }
                }
                ~~~
                

            - Conclusion

              - 为了限制外部代码对 fields 的访问，把它们设为 `private`，并编写合适的 **getters/setters**，只 **read/change** 你需要的 fields。编写它们时不要忘记使用 naming convention。

              - 注意，现代的 IDE（例如 **IntelliJ IDEA**）可以基于 class fields 自动 generate getters and setters。
