# Timers

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Task processing

###### Timers

          - 当我们想要执行 time-related activities 时，就使用 `Timer` class，例如 scheduling 一个 task 在 specific time 运行，或在 specific time interval 之后 repeating 一个 task。当我们创建一个 [timer](https://hyperskill.org/learn/step/0) 时，我们通过一个叫做 `TimerTask.` 的 class 告诉它要运行哪些 code。这个 class 实现了一个叫做 `run` 的 method，它定义了当 `Timer` is triggered 时被执行的 code。这段 code 运行在与创建 `Timer.` 的 code 不同的 thread 中。为了实现一个 `Timer`，我们将创建一个 `TimerTask `，其中包含当 `Timer` is triggered 时要运行的 code。下面的 example 演示了我们如何创建一个 `TimerTask`，它在每次 `Timer` is triggered 时打印 "Hello!"。

          - 
            ~~~
            import java.util.Timer;
            import java.util.TimerTask;
            
            class TimerCode extends TimerTask {
                public void run() {
                    System.out.println("Hello!");
                }
            }
            ~~~
            

          - 一旦我们实现了自己的 `TimerTask`，就可以设置一个 `Timer` 来按需运行 task。

          - Timer scheduling

            - 我们可以使用一个 `Timer` object 的 `schedule` method 来 schedule 一个 `TimerTask` 执行。这个 method 有许多不同的 modes，但首先，我们来看如何 schedule 一个 task 在 specific date and time 运行一次。

            - 假设我们有一些 code，希望在程序启动 2 seconds 之后运行。为此，我们需要获取 current date and time 并给它加上 2 seconds。一旦我们得到了那个 time，就可以使用我们的 `Timer` 来 schedule 这段 code 的执行。下面的 code 展示了如何使用我们之前定义的 `TimerTask` 来完成这件事。

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) {
                      Timer timer = new Timer();
                      TimerTask task = new TimerCode();
              
                      LocalDateTime timeToExecute = LocalDateTime.now().plusSeconds(2);
                      Date execTime = Date.from(timeToExecute.atZone(ZoneId.systemDefault()).toInstant());
                      timer.schedule(task, execTime);
                  }
              }
              ~~~
              

            - 在这个 example 中，我们首先创建一个 `LocalDateTime` object，它存储用户系统上的 current time 加上两秒。这样，我们得到的时间就是应用程序启动时间之后两秒。然后我们把它转换成一个 `Date` object，以便它能与 `schedule` method 一起使用。当我们把 `LocalDateTime` 转换成 `Date` 时，我们使用 `ZoneId.systemDefault()` 指定 timezone。这将确保 `Date` 与运行该应用程序的人的 timezone 相匹配。这段 code 的结果是，我们的文本 "Hello" 在应用程序启动 2 seconds 之后打印到屏幕上。

          - Fixed-rate scheduling

            - 在上一节中，我们看到了如何使用 `schedule` method 在 specific time and date 运行一次 task。在本节中，我们将看到如何创建一个 task，它在 particular time and date 开始，然后以 fixed interval 重复。

            - 我们可以用两种方式设置 fixed-rate schedule。第一种是指定从程序启动开始的 delay 以及 task 重复的 interval。例如，如果我们想让 task 在程序开始 2 seconds 之后启动，并且每 3 seconds 重复一次，我们就会使用下面展示的 code。

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) {
                      Timer timer = new Timer();
                      TimerTask task = new TimerCode();
              
                      timer.schedule(task, 2000, 3000);
                  }
              }
              ~~~
              

            - 注意，`schedule` method 期望的时间单位是 milliseconds，所以我们使用 2000 milliseconds 表示 2 seconds，使用 3000 milliseconds 表示 3 seconds。如果我们想像之前那样在 specific date and time 开始执行我们的 code，我们可以把第二个 argument 替换成一个 `Date` object。下面的 code 展示了我们如何从 specific time 开始，以 4 seconds 的 fixed intervals 执行我们的 task。

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) {
                      Timer timer = new Timer();
                      TimerTask task = new TimerCode();
              
                      LocalDateTime timeToExecute = LocalDateTime.now().plusSeconds(2);
                      Date execTime = Date.from(timeToExecute.atZone(ZoneId.systemDefault()).toInstant());
                      timer.schedule(task, execTime, 4000);
                  }
              }
              ~~~
              

          - Canceling and exceptions

            - 一旦我们 schedule 了一个 fixed-rate `TimerTask`，我们最终可能想要停止它。为此，我们需要调用我们想要停止的 `TimerTask` 的 `cancel` method。

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) {
                      Timer timer = new Timer();
                      TimerTask task = new TimerCode();
              
                      timer.schedule(task, 2000, 3000);
                      task.cancel();
                  }
              }
              ~~~
              

            - 我们也可以使用我们的 `Timer` object 的 `cancel` method 来 cancel 与该 `Timer` 关联的所有 tasks。如果你想同时 cancel 多个 tasks，这是理想的做法。下面的 example 演示了我们如何将 `cancel` method 与我们的 `Timer` object 一起使用。

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) {
                      Timer timer = new Timer();
                      TimerTask task = new TimerCode();
                      TimerTask task2 = new TimerCode();
              
                      timer.schedule(task2, 0, 2000);
                      timer.schedule(task, 0, 1000);
                      timer.cancel();
                  }
              }
              ~~~
              

            - 在这个 example 中，一旦 `timer.cancel()` is called，`task` 和 `task2` 就会被停止。

            - 除了 canceling tasks 之外，我们还想考虑如果 task 由于 exception 意外崩溃会发生什么。如果我们创建了一个会抛出 exception 的 `TimerTask`，我们会看到 `TimerTask` 停止运行，并且当 exception is thrown 时我们的程序会崩溃。理想情况下，我们希望能够从任何发生的 exceptions 中恢复。为此，我们可以把我们的 `TimerTask ` code 包裹在一个 try-catch block 中。

            - 
              ~~~
              class TimerCode extends TimerTask {
                  public void run() {
                      try {
                          throw new IllegalArgumentException();
                      } catch (Exception ex) {
                          System.out.println(ex.getMessage());
                      }
                  }
              }
              ~~~
              

            - 当这段 code 抛出 exception 时，它会打印一条消息，并在下一个 scheduled time 再次运行。这对于我们正在寻找一个尚不存在的文件的情况是理想的。如果没有找到该文件，我们就 catch 这个 exception，并在之后该文件可能变得可用时再试一次。有时，如果 `TimerTask` 遇到 exception，我们想要 cancel 它。为此，我们可以使用之前讨论过的 `cancel` method。

            - 
              ~~~
              class TimerCode extends TimerTask {
                  public void run() {
                      try {
                          throw new IllegalArgumentException();
                      } catch (Exception ex) {
                          System.out.println(ex.getMessage());
                          this.cancel();
                      }
                  }
              }
              ~~~
              

            - 使用这段 code，一旦 exception 发生，我们的 `TimerTask` 就会 cancel。

          - Conclusion

            - 在本主题中，我们涵盖了创建 `Timer`s 和 scheduling `TimerTask`s 的主要要点。我们还看到了如何处理在 `TimerTask` code 中 catch 到的 exceptions。你现在知道如何在你的 code 中应用 timers 了！
