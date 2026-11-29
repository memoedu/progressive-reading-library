# Virtual threads

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Task processing

###### Virtual threads

          - Java 一直通过 platform threads 提供 multithreading 能力，它们通常是 operating system (OS) threads 之上的 thin wrappers。虽然强大，但它们带有 limitations。因此，OpenJDK 社区通过 [Project Loom](https://openjdk.org/projects/loom/) 向 Java 引入了一种 lightweight concurrency construct。这个 initiative 旨在通过贯穿整个 JDK 的 new features、APIs 和 optimizations 来普遍地引入 lightweight concurrency。Project Loom 的主要 feature 是 virtual threads，我们将在本主题中深入探讨。

          - Virtual threads 在 Java 21 中作为 preview 被引入，并在 **Java 22** 中通过 [JEP 444](https://openjdk.org/jeps/444) 稳定下来。

          - virtual threads 的需求

            - 在 virtual threads 被引入之前，Java 中的 multithreading 主要通过使用 `ExecutorService` 或扩展 java 中的 `Thread` class 等方式创建 platform threads 来实现。每个 platform thread 都映射到单个 operating system thread，限制了我们能创建的 threads 总数。使用 `Thread` 或 `ExecutorService` 创建数千个 concurrent platform threads 可能变得昂贵，因为 OS threads 数量有限，且每个都消耗内存。

            - 这给现代 applications 带来了挑战，例如 servers 或 reactive APIs，它们必须处理数万或数十万个 concurrent connections，其中大多数是 I/O-bound 的，并花时间等待（例如等待 database responses 或 network input 等）。

            - 为了解决这个问题，virtual threads 作为一种 lightweight、scalable threading model 被引入。从开发者的角度来看，virtual threads 的行为像 platform threads，但在底层要轻量得多。它允许我们将 Java threads 与 OS threads 解耦。由于 virtual threads 由 JVM 管理而非 operating system，它们创建起来更便宜，数千甚至数百万个可以共存于同一个 application 中。

          - 创建一个 virtual thread

            - 创建一个 virtual thread 就像使用带有 factory method 的 `Thread` API 一样简单。以下是如何启动一个基本的 virtual thread：

            - 
              ~~~
              Thread.startVirtualThread(() -> {
                  System.out.println("Running in a virtual thread!");
              });
              ~~~
              

            - 这会创建并启动一个运行你所提供 task 的 virtual thread。它与创建 platform thread 非常相似——但在底层，它是 lightweight 的，并且不会在整个持续时间内占用一个 OS thread。

            - 或者，你可以像这样显式地构建 thread：

            - 
              ~~~
              Thread virtualThread = Thread.ofVirtual().start(() -> {
                  System.out.println("Running in a virtual thread!");
              });
              ~~~
              

            - 就像 traditional threads 一样，virtual threads 并发运行并执行传递给它们的 task。

          - 将 virtual threads 与 executors 一起使用

            - virtual threads 在与 executors 结合时大放异彩，尤其是在运行大量 short-lived 或 blocking tasks 时。

            - 以下是如何使用一个为每个 task 创建新 virtual thread 的 executor：

            - 
              ~~~
              try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
                  for (int i = 0; i < 100_000; i++) {
                      executor.submit(() -> {
                          try {
                              Thread.sleep(1000);
                          } catch (InterruptedException e) {
                              throw new RuntimeException(e);
                          }
                          return "Task completed by " + Thread.currentThread();
                      });
                  }
              }
              ~~~
              

            - 这个 executor 为每个 task 创建一个全新的 virtual thread，从而实现巨大的 concurrency 而不会压垮 system resources。

          - virtual threads 与 platform threads 对比

            - 虽然 virtual threads 的行为像 traditional threads，但它们的 implementation 截然不同。它们由 Java Virtual Machine (JVM) 调度，而非 OS。这意味着 JVM 可以高效地暂停和恢复它们，而不会在 blocking calls（如 `sleep()`、`Socket.read()` 等）期间消耗 native thread。而在 traditional threading 中，如果一个 thread 执行 blocking operation（如从文件读取或等待 socket），OS thread 会被阻塞，在此期间它什么也不做，只是闲置。

            - $$\begin{array}{|l|l|l|}\hline
              \text{\textbf{Feature}} & \text{\textbf{Platform thread}} & \text{\textbf{Virtual thread}} \\ \hline
              \text{由什么 Backed by} & \text{OS thread} & \text{Java runtime（user-{}mode scheduling）} \\ \hline
              \text{Memory cost} & \text{比 virtual thread 高得多} & \text{Minimal（stack grows on demand）} \\ \hline
              \text{Creation time} & \text{相对较慢} & \text{非常快} \\ \hline
              \text{Ideal use case} & \text{Long-{}running tasks} & \text{Short-{}lived 或 blocking tasks} \\ \hline
              \text{Blocking behavior} & \text{占用 OS thread} & \text{以低成本 suspends，而不 blocking OS thread} \\ \hline
              \end{array}$$

          - 何时使用 virtual threads

            - 考虑到我们讨论过的所有内容，virtual threads 似乎比 Platform threads 更好，但情况并非总是如此。以下是 virtual threads 特别有效的场景：

              - 处理数千个 concurrent HTTP requests 的 Web servers；

              - 执行许多独立 I/O operations 的 Batch processing systems；

              - 每个 connection 都在自己的 thread 中运行的 Client-server models；

              - 像 crawlers、job schedulers 或 message brokers 这样的 concurrent utilities。

            - 现在让我们看一个小的 demonstration，它使用 virtual threads 并行启动 10,000 个 tasks：

            - 
              ~~~
              public class ManyVirtualThreads {
                  public static void main(String[] args) throws InterruptedException {
                      Runnable task = () -> {
                          try {
                              System.out.println("Hello " + Thread.currentThread());
                              Thread.sleep(1000);
                          } catch (InterruptedException e) {
                              Thread.currentThread().interrupt();
                          }
                      };
              
                      var threads = new ArrayList<>();
              
                      for (int i = 0; i < 10000; i++) {
                          Thread t = Thread.ofVirtual().unstarted(task);
                          t.start();
                          threads.add(t);
                      }
              
                      for (Thread t : threads) {
                          t.join();
                      }
              
                      System.out.println("All tasks completed");
                  }
              }
              ~~~
              

            - 这里，我们使用 `Thread.ofVirtual()` 来为 virtual threads 创建一个 builder。只有在使用 `.unstarted(task)` 之后，它才返回一个新的 virtual thread instance。然而这个 instance 还没有 started，所以要 start 它，我们可以单独调用 `start` method。每个 thread 运行之前定义的同一个 task。

            - 最后，我们遍历我们创建的每个 virtual thread，并对它们每一个使用 `join()` method。它阻塞 main underlying thread，直到每个 virtual thread `t` 已经 completed。这确保程序不会在所有 threads 完成它们的 sleep 之前过早终止。这很重要，因为 main thread 对 virtual threads 没有 dependency，除非显式提及，而且 JVM 不会为 background virtual threads 保持进程存活，除非它们被 joined 或通过 structured concurrency 或其他 management mechanism 注册。如果我们不使用 `join`，那么 main underlying thread 可能立即完成并打印 `All tasks completed`，即使许多或所有 virtual threads 仍在 sleeping。在某些情况下，程序甚至可能在所有 virtual threads 获得运行机会之前就终止。

            - 用 platform threads 试试这个，你的系统很可能会 run out of memory。使用 virtual threads，它轻松完成。作为经验法则，在 bottleneck 是 waiting 而不是 computing 的地方使用 virtual threads。

          - 使用 virtual threads 的 best practices

            - 以下是使用 virtual threads 时的一些关键 best practices：

              - 使用 per-task virtual threads —— 不要 pool 它们。Virtual threads 被设计为创建成本低廉。与其在 pools 中复用它们，你应该为每个 task 启动一个全新的 virtual thread。避免复用 virtual threads 或创建你自己的 pool，这会违背它们的目的。

              - 对 thread-local variables 要谨慎。Virtual threads 可能跨 carrier threads 迁移，这意味着它们运行的物理 OS thread 可能改变。如果你使用 `ThreadLocal`，当它切换 carriers 时，数据不会自动跟随 virtual thread。如果假设 thread-local state 在 blocking calls 之间持续存在，这可能导致 bugs。如果你依赖 `ThreadLocal`，评估替代方案，例如使用 scoped variables（计划在未来的 JEPs 中）或显式传递数据。

              - 避免与 monitors 进行 synchronization。大量使用 `synchronized` blocks 或 methods 可能阻塞 underlying carrier thread，降低 scalability。在适当的时候优先使用 `ReentrantLock` 或其他 non-blocking structures。

              - 不鼓励在同一个 executor 中混合 virtual 和 platform threads。保持 execution models 一致。在同一个 executor 中混合性能特征差异巨大的 threads 可能导致令人困惑的行为和 performance issues。

          - 观察 virtual threads

            - 理解你的 threads 在做什么，尤其是在生产环境中或 performance tuning 期间，是构建 concurrent applications 的关键部分。对于传统的 platform threads，像 thread dumps 或 profilers 这样的工具通常足以观察你的程序如何使用 threads。但说到 virtual threads，情况就变了：它们的行为、可见性和生命周期从根本上不同。

            - Virtual threads 被快速创建，通常成千上万，其中许多可能只存在短暂的一刻。这使它们非常高效，但也使它们更难以使用传统技术进行 monitor。那些假设 long-lived platform threads 的 observability tools 可能很快变得不堪重负，或者如果这些 threads 启动和完成得太快而无法被捕获，就会完全错过 virtual threads。

            - 不过，Java 确实提供了检查和分​​析你的 virtual threads 在做什么的方法。其中最强大的内置工具之一是 `jcmd` utility，它允许你通过发送 diagnostic commands 与正在运行的 Java process 交互。在许多其他功能中，`jcmd` 让你生成 thread dumps。这些 dumps 是 JVM 中当前所有活动 threads 的快照，包括 platform threads 和 virtual threads。

            - 以下是使用它的一种常见且有效的方法：

            - 
              ~~~
              jcmd <pid> Thread.dump_to_file -format=json <file_name>
              ~~~
              

            - 在这个 command 中：

              - `<pid>` 指的是你想检查的 Java application 的 process ID。

              - `Thread.dump_to_file` 是 dump 所有 threads 的特定 command。

              - `-format=json` 指定 thread dump 以 JSON format 保存，但是可选的。

              - `filename` 指的是 thread dump 将被保存到的 output file name。你还可以在这里包含文件的 path。

            - 你可以使用 `ProcessHandle.current().pid()` 获取你的 Java 程序的 `pid`。当你的带有 virtual threads 的程序正在运行时，使用获取到的 `pid` 执行上述 command，它就会生成一个详细的 file，其中列出 capture 时刻的每一个 live thread，包括它们的 names、stack traces 和 status（例如 runnable、waiting、blocked）。Virtual threads 会出现在这个 dump 中，不过如果你的 application 正在处理许多 concurrent tasks，它们的数量之多可能会令人惊讶。下面是 thread dump 的结果在 JSON viewer 中渲染后的样子（取自官方 OpenJDK documentation [JEP 444](https://openjdk.org/jeps/444)）：

            - ![](../../media/155a7b32009f9ddf0517b512ba68fc0cb1c4454d1124f87a943916357ae54b8c.png)

            - 让我们看一个你可以运行的小程序，看看 thread dump 是什么样子。下面的程序使用 `ProcessBuilder` 启动一个单独的 process，该 process 执行 `jcmd` command，将 thread dump data 以 JSON format 保存到名为 `ThreadDump.txt` 的 file 中。你可以尝试在 terminal 中手动运行 `jcmd` command，但这种方法更简单，并且能产生可靠的结果：

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) throws IOException, InterruptedException {
                      // Identify process id
                      System.out.println("PID: " + ProcessHandle.current().pid());
                      System.out.println("Press Enter to continue...");
                      System.in.read();
              
                      // Create many virtual threads easily
                      var threads = new Thread[1_000_000];
              
                      for (int i = 0; i < 1_000_000; i++) {
                          threads[i] = Thread.ofVirtual().start(() -> {
                              try { Thread.sleep(1000); } 
                              catch (InterruptedException e) { throw new RuntimeException(e); }
              
                              System.out.println(Thread.currentThread());
                          });
                      }
              
                      // Wait for all threads to complete
                      for (Thread t : threads) {
                          t.join();
                      }
              
                      System.out.println("\nAll virtual threads have terminated!");
                  }
              }
              ~~~
              

            - 首先我们识别并打印这个 Java 程序的 process id。这个 process id 将让我们能够为那个特定的 program instance 创建 thread dump。在用户希望通过按任意键继续之后，程序会创建一百万个 virtual threads，每个都 sleep 一秒。Sleep 一定时间可以确保这些 virtual threads 存活足够长的时间，从而出现在 thread dump 中。最后，所有 threads 都被 joined，这样 main program thread 就不会在所有 virtual threads 完成 execution 之前结束。当程序正在运行时，可以用这个 process ID 配合 `jcmd` command 来创建 thread dump。让我们假设程序打印出 `PID: 10056`，那么 command 会像这样：

            - 
              ~~~
               jcmd 10056 Thread.dump_to_file -format=json thread_dump.txt
              ~~~
              

            - 试一试，并评估你得到的结果。

          - 真实世界中的 use case：server-style applications

            - 假设我们想写一个 server，在单独的 thread 中处理每一个 HTTP request。Virtual threads 让你可以干净利落地做到这一点：

            - 
              ~~~
              ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor();
              
              try {
                  var server = HttpServer.create(new InetSocketAddress(8080), 0);
                  server.createContext("/", exchange -> {
                      executor.submit(() -> {
                          try {
                              String response = "Hello from virtual thread!";
                              exchange.sendResponseHeaders(200, response.getBytes().length);
                              exchange.getResponseBody().write(response.getBytes());
                              exchange.close();
                          } catch (IOException e) {
                              e.printStackTrace();
                          }
                      });
                  });
                  server.start();
              } catch (IOException e) {
                  throw new RuntimeException(e);
              }
              ~~~
              

            - 这里，`Executors.newVirtualThreadPerTaskExecutor()` 被用来为发往 server 的每一个 request 创建一个新的 virtual thread。创建 server 之后，我们使用 `server.createContext()` 为指向 root path `/` 的 HTTP requests 定义一个 handler。`exchange` object 表示传入的 HTTP request 和 response channel。对于每一个 request，我们可以直接创建新的 virtual threads，而不是使用 platform thread——那样我们就需要高效地管理和复用。所以使用 virtual threads 时，你不需要担心管理 thread pools。这个 server 会乐于一次接受数千个 requests，每一个都在它自己的 virtual thread 中，且 memory usage 极小。

          - 结论

            - Virtual threads 让你可以轻松地使用简单的 blocking logic 编写 scalable 且 maintainable 的 code，同时解锁并发处理数千或数百万个 tasks 的能力，标志着 Java 处理 concurrency 方式的一个转折点。总的来说，virtual threads 可以让你的 code 更具 scalability、更容易推理，尤其是对于 I/O-heavy workloads。
