# Interruptions

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Task processing

###### Interruptions

          - 一个 thread 在它的 `run` method stops 时 terminates。有时你可能不得不 terminate 一个正在被 executed 的 task，例如在 shutting down 一个带有多个 threads 的 application 时。Java 提供了一种称为 **interruptions** 的 mechanism，用于 requesting 一个 thread 去 stop 或去做别的事情。Interruption 并不 force 一个 thread 立即 react，而是 notifies 它关于这样的 demand。

          - interrupt() 和 isInterrupted()

            - 在一个 `Thread` class 的 instance 上 Invoking `interrupt()` method 会把它的 interrupted flag 设置为 `true`。

            - 
              ~~~
              Thread thread = ...
              thread.interrupt(); // interrupt this thread
              
              ~~~
              

            - 对这个 event 的 reaction 由被 interrupted 的 thread 自身决定。一个常见的情况是 stop 这个 execution，尽管一个 thread 可能直接 ignore 它。

            - 取决于一个 thread 的当前 state，interruptions 会被不同地 handled。Invoking `thread.interrupt()` 会导致一个`InterruptedException`，如果这个 thread 正在 sleeping 或 joining 另一个 thread。否则，唯一会发生的事情就是 interrupted flag 会被设置为 `true`。

            - 这里是一个关于一个 thread 可能如何处理一个 interruption 的 example：

            - 
              ~~~
              public class CustomThread extends Thread {
              
                  @Override
                  public void run() {
                      while (!isInterrupted()) {
                          try {
                              doAction();
                              Thread.sleep(1000); // it may throw InterruptedException
                          } catch (InterruptedException e) {
                              System.out.println("sleeping was interrupted");
                              break; // stop the loop
                          }
                      }
                      System.out.printf("%s finished", getName());
                  }
              
                  private void doAction() {
                      // something useful
                  }
              }
              ~~~
              

            - 
              当这个 thread 正在 running 时，一个 interruption 可能发生在 run method 内的任何 statement 上，包括 checking 这个 loop 的 condition、performing `doAction` 以及 during sleep。如果这个 thread 正在 sleeping，`Thread.sleep(1000)` 会 throws 一个被 handled 的 `InterruptedException`。在其他情况下，这个 loop 会根据 condition 在下一个 iteration 被 stopped。

            - 如果你更倾向于 implementing `Runnable` 而不是直接 extending `Thread`，你可以在 run method 内使用 [static method](https://hyperskill.org/learn/step/4881) `Thread.interrupted()`。这与前一个 method 之间的主要区别在于，这个 static method 会把 interruption status 重置为 `false`。

          - 一个 example：带 interruption 的 counting

            - 作为一个 example，我们将考虑一个 task，它在这个 thread 未被 interrupted 时 counts numbers。

            - 
              ~~~
              class CountingTask implements Runnable {
              
                  @Override
                  public void run() {
                      System.out.println("Start counting");
                      int i = 1; // the first number to print
              
                      try {
                          while (!Thread.interrupted()) {
                              System.out.println(i);
                              i++;
                              Thread.sleep(1000); 
                          }
                      } catch (InterruptedException e) {
                          System.out.println("Sleeping was interrupted");
                      }
                      System.out.println("Finishing");
                  }
              }
              ~~~
              

            - 在这个 implementation 中，`sleep` 几乎占用了全部时间，interruption 常常会在 sleeping 期间发生。如果这个 program 没有打印字符串 **"Sleeping was interrupted"**，那就意味着这个 thread 是在 work 期间被 interrupted 的，而不是在 sleep 期间。

            - 在 `main` method 中，我们创建一个 thread 来 perform 这个 task，然后 interrupt 这个 thread。

            - 
              ~~~
              public class InterruptionDemo {
              
                  public static void main(String[] args) throws InterruptedException {
                      Thread counter = new Thread(new CountingTask());
                      counter.start();
                      Thread.sleep(5000L);
                      counter.interrupt();
                      counter.join();
                  }
              }
              
              ~~~
              

            - **Note** 在 `main` method 中，sleep 和 join methods 在被 interrupted 时都可能 throws 一个`InterruptedException`。这里省略对它的 handling 只是为了简洁。

            - 这个 program 的 output 是：

            - 
              ~~~
              Start counting
              1
              2
              3
              4
              Sleeping was interrupted
              Finishing
              ~~~
              
