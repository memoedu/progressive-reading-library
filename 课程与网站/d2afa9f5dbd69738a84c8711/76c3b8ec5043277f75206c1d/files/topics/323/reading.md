# Decorator

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Structural patterns

###### Decorator

          - 有时有必要对单独的 object 而不是整个 class 施加 additional responsibilities。一个用于在 user interface 中构建 graphics 的 library 应该能够添加新的 property，比如 frames 或新的 behavior（例如，scroll 到任意 element 的能力）。通过 inheritance 添加新的 responsibilities 是允许的。然而，这个 solution 是 static 的，因此不够 flexible。

          - Decorator

            - 更 flexible 的方法是把这个 component 放进另一个称为 **decorator** 的 object 中。Decorator 是一种 [structural pattern](https://hyperskill.org/learn/step/5216)，用于在不 extending functionality 的情况下动态地向一个 object 添加新的 responsibilities。这个 pattern 让你在 runtime 通过把一个 object 包装进一个 decorator class 的 object 来动态地改变它的 behavior。

            - Decorators 用于向所有 interface methods 添加一些不属于 core functionality 的 behavior。decorator pattern 完美适合以下任务：

              - caching 工作结果；

              - measuring methods 的 execution time；

              - user access control。

            - decorator pattern 有以下 components：

              - *Component* 是将从 decorators 获得新的 responsibilities 的 objects 的 interface；

              - *Concrete Component* 定义实现 Component interface 并将从 concrete decorators 获得新的 responsibilities 的 objects；

              - *Decorator* 持有一个对 Component 的 reference 并 overrides component methods；

              - *Concrete Decorator* extends Decorator class 并添加新的 functions、properties 或 state，而不创建新的 classes；

            - ![](../../media/a120bcb051168ad9ff22b921479f5b85ca4f144bb3d190315e3b2c5498bed63b.png)

            - 
              JDK 中的 decorator pattern：

              - Streams：java.io package；

              - Collections：java.util package。

          - Practical example

            - 让我们考虑一个更具体的 example。我们的 components 是必须完成一些 job 的 software developers，这就是为什么我们创建 Developer interface：

            - 
              ~~~
              public interface Developer {
              
                  public String makeJob();
              }
              
              ~~~
              

            - 接下来，我们创建一个 concrete developer：

            - 
              ~~~
              public class JavaDeveloper implements Developer {
              
                  public String makeJob() {
                      return "Write Java Code.";
                  }
              }
              
              ~~~
              

            - 现在，描述 developer decorator 以动态地向我们的 developers 添加 functionality：

            - 
              ~~~
              public class DeveloperDecorator implements Developer {
                  private Developer developer;
              
                  public DeveloperDecorator(Developer developer) {
                      this.developer = developer;
                  }
              
                  public String makeJob() {
                      return developer.makeJob();
                  }
              }
              
              ~~~
              

            - concrete decorator 是 senior java developer，他有一个重要的 additional responsibility：code review。

            - 
              ~~~
              public class SeniorJavaDeveloper extends DeveloperDecorator {
              
                  public SeniorJavaDeveloper(Developer developer) {
                      super(developer);
                  }
              
               
                  public String makeCodeReview() {
                      return "Make code review.";
                  }
              
                  public String makeJob() {
                      return super.makeJob() + " " + makeCodeReview();
                  }
              }
              
              ~~~
              

            - 第二个 decorator 是 team leader：这个 leader 是一个 developer，但 additionally 必须与 customers 进行 communicate 并 send weekly reports：

            - 
              ~~~
              public class JavaTeamLead extends DeveloperDecorator {
              
                  public JavaTeamLead(Developer developer) {
                      super(developer);
                  }
              
                  public String sendWeekReport() {
                      return "Send weekly report to customers.";
                  }
              
                  public String makeJob() {
                      return super.makeJob() + " " + sendWeekReport();
                  }
              }
              
              ~~~
              

            - 这里是 Decorator pattern 的最终 demo：

            - 
              ~~~
              public class Task {
              
                  public static void main(String[] args) {
                      Developer developer = new JavaTeamLead(
                                                new SeniorJavaDeveloper(
                                                    new JavaDeveloper()));
                      
                      System.out.println(developer.makeJob());
                  }
              }
              
              ~~~
              

          - Conclusion

            - decorator pattern 适用于以下情况：

              - 当你想要动态地向这个 object 添加新的 properties 和 functions 时；

              - 当 classes 的 extension 是 superfluous 时。
