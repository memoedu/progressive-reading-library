# States of a thread

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Basics of threads

###### States of a thread

          - 在其 life cycle 中，一个 thread 的 state 会发生变化。这既由 programmer 的 actions 引起，也由 operating system 的 internal events 引起。在本课中，我们将考虑一个 thread 的 possible states 以及 operating system (OS) level 的一些 features。

          - Thread.State enum

            - 在 Java 中，一个 thread 的 state 由 `Thread.State` enum 表示，它有六个 possible values：

              - `NEW`：类 `Thread` 的一个 instance 已被 created，但它尚未 started；

              - `RUNNABLE`：一个 thread 正在 JVM 中 executing，但它可能在 waiting for 诸如 processor 之类的 OS resources；

              - `BLOCKED`：一个 thread 被 blocked，正在 waiting for 一个 monitor lock（我们稍后会考虑它）；

              - `WAITING`：一个 thread 正在 waiting for 另一个 thread 无限期地 perform 一个 task（例如，不带 timeout 的 join）；

              - `TIMED_WAITING`：一个 thread 正在 waiting for 另一个 thread 一段指定的 waiting time（例如，sleep、带 timeout 的 join）；

              - `TERMINATED`：当一个 thread 的 `run` method 完全 executes 自身或发生一个 uncaught exception 时，该 thread 被 terminated。一旦一个 thread terminates，它就永远不会回到它的 runnable state。

            - 要获取一个 thread 的 current state，有一个 instance method `getState()`。

            - 让我们看看这些 states 如何根据 programmer 的 actions 而改变。

            - 
              ~~~
              Thread worker = ... // new worker to make a difficult task
              System.out.println(worker.getState()); // NEW
                       
              worker.start(); // start the worker
              System.out.println(worker.getState()); // RUNNABLE
              
              worker.join();  // waiting for completing the worker
              System.out.println(worker.getState()); // TERMINATED
              ~~~
              

            - 当一个 thread 被 created 时，它的 state 是 `NEW`。当一个 thread 被 started 时，它的 state 是 `RUNNABLE`（method `run ` 可能尚未被 called）。最后，当一个 thread 被 completed 时，state 是 `TERMINATED`。与此同时，`main` thread 在 invoking `thread.join()` method 之后也经历了 state `WAITING`（无限期长）。

          - 一个 thread 的（几乎）真实 lifecycle

            - 上面讨论的 states 是 Java 视角所特有的。一个 thread 的 real lifecycle 略有不同。举例来说，`RUNNABLE` state 实际上比它看起来更复杂。在这个 state 中，一个 thread 实际上可能在 running，也可能 ready to run。

            - 下面你可以看到与 OS terminology 相关的一个 thread 的 simplified lifecycle。该 diagram 包含五个 states 以及使 thread 从一个 state 跳到另一个 state 的 events。请不要把这些 states 与 Java 中对应的 states 混淆（那些是 UPPERCASE）。

            - ![](../../media/4cdcd2c1186bd2d1ab0ced4a7e8e9d1139dc7f24c780ae30a1bab691a1d273d5.png)

            - **operating system 中一个 thread 的 simplified lifecycle**

            - 在 [initialization](https://hyperskill.org/learn/step/4883) 之后，thread 处于 ready to run 状态（**Ready**）。**[thread scheduler](https://hyperskill.org/learn/step/4883)** 的职责是给一个 thread 一些时间片段来 run（**Running**），然后再次把它移到 **Ready**。这用于在多个 threads 之间并发地共享 processor time。否则，一个 thread 可能 capture 所有可用的 processor time。

            - **Waiting** state 意味着一个 thread 暂时 inactive（例如，一个 thread 可能在 waiting for 另一个 thread 或 completing I/O）。处于这个 state 的一个 thread 无法继续它的 execution，直到它被移到 **Ready** state。实际上，这个 state 是一组不同的 states，我们将在接下来的主题中考虑。

            - 当然，threads 的 real life cycle 比我们讨论的还要复杂。例如，**Waiting** state 实际上同时对应多个 states。目前，对 threads 实际如何工作有一个简化的 view 就足够了。
