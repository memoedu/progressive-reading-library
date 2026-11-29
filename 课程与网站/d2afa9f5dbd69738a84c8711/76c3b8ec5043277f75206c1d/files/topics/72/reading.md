# Thread management

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Basics of threads

###### Thread management

          - 我们已经学习了如何通过在相应的对象上调用 `start` method 来 start 一个新的 thread。然而，有时我们需要在 thread 运行期间管理它的 lifecycle，而不是仅仅 start 它并让它独立运行。

          - 在本主题中，我们将探讨 multithreading programming 中两个常用的 method：`sleep()` 和 `join()`。这两个 method 都可能抛出一个 checked `InterruptedException`，为简洁起见我们在此省略。

          - Sleeping

            - [static method](https://hyperskill.org/learn/step/3619) `Thread.sleep()` 使当前正在执行的 thread 暂停执行指定的毫秒数。这个 method 高效地让 processor time 可供你的应用程序或计算机上运行的其他应用程序中的其他 thread 使用。

            - 在我们的教育平台中，我们会经常使用这个 method 来模拟 expensive calls 和 difficult tasks。

            - 
              ~~~
              System.out.println("Started");
              
              Thread.sleep(2000L); // suspend current thread for 2000 millis
                       
              System.out.println("Finished");
              ~~~
              

            - 让我们看看这段代码做了什么。首先，它打印 **"Started"**。然后当前 thread 被暂停 2000 毫秒（可能更长，但不会少于所示时间）。最终，thread 醒来并打印 **"Finished"**。

            - 让当前 thread sleep 的另一种方式是使用来自 `java.util.concurrent:` package 的特殊 class `TimeUnit`

              - `TimeUnit.MILLISECONDS.sleep(2000)` 执行 `Thread.sleep` 持续 2000 毫秒；

              - `TimeUnit.SECONDS.sleep(2)` 执行 `Thread.sleep` 持续 2 秒；

            - 还有更多现有的 period：`NANOSECONDS`、`MICROSECONDS`、`MILLISECONDS`、`SECONDS`、`MINUTES`、`HOURS`、`DAYS`。

          - Joining

            - `join` method 强制当前 thread 等待被调用 `join` 的那个 thread 完成。在下面的示例中，字符串 **"Do something else"** 直到该 thread 终止后才会被打印。

            - 
              ~~~
              Thread thread = ...
              thread.start(); // start thread
              
              System.out.println("Do something useful");
              
              thread.join();  // waiting for thread to die
              
              System.out.println("Do something else");
              ~~~
              

            - 这个 method 的 overloaded version 接受以毫秒为单位的 waiting time：

            - 
              ~~~
              thread.join(2000L);
              ~~~
              

            - 这用于避免等待过久，甚至在线程挂起的情况下无限等待。

            - 让我们考虑另一个示例。`Worker` class 是为了解决由 sleep 模拟的 "a difficult task" 而开发的：

            - 
              ~~~
              class Worker extends Thread {
                  
                  @Override
                  public void run() {
                      try {
                          System.out.println("Starting a task");
                          Thread.sleep(2000L); // it solves a difficult task
                          System.out.println("The task is finished");
                      } catch (Exception ignored) {
                      }
                  }
              }
              ~~~
              

            - 这里是 `main` method，其中 **main** thread 等待 `worker` 的完成。

            - 
              ~~~
              public class JoiningExample {
                  public static void main(String[] args) throws InterruptedException {
                      Thread worker = new Worker();
                      worker.start(); // start the worker
                     
                      Thread.sleep(100L);
                      System.out.println("Do something useful");
                      
                      worker.join(3000L);  // waiting for the worker
                      System.out.println("The program stopped");
                  }
              }
              ~~~
              

            - main thread 等待 `worker`，并且在 worker 终止或 timeout 被超过之前无法打印消息 `The program stopped`。我们确切知道的只有 `Starting a task` 先于 `The task is finished`，以及 `Do something useful` 先于 `The program stopped`**。**有几种可能的输出。

            - 第一种可能的输出（task 在 timeout 被超过之前完成）：

            - 
              ~~~
              Starting a task
              Do something useful
              The task is finished
              The program stopped
              ~~~
              

            - 第二种可能的输出（task 在 timeout 被超过之前完成）：

            - 
              ~~~
              Do something useful
              Starting a task
              The task is finished
              The program stopped
              ~~~
              

            - 第三种可能的输出（task 在 timeout 被超过之后完成）：

            - 
              ~~~
              Do something useful
              Starting a task
              The program stopped
              The task is finished
              ~~~
              

            - 第四种可能的 output（这个 task 在 timeout 被 exceeded 之后 completed）：

            - 
              ~~~
              Starting a task
              Do something useful
              The program stopped
              The task is finished
              ~~~
              
