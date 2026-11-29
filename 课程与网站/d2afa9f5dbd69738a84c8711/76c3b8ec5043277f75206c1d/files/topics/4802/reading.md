# Stream gatherers

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functional streams

###### Stream gatherers

          - Java 的 Stream API 早在 Java 8 中引入，从根本上改变了你处理 collections 的方式。通过支持像 `map()`、`filter()` 和 `reduce()` 这样富有表现力的 functional-style operations，它帮助你写出更简洁、更可读的代码。然而，你可能遇到过这样的情况：固定的 built-in operations 集合对于复杂的数据转换来说就是不够用。

          - Java 24 引入了一个改变游戏规则的功能来解决这个问题：**Stream Gatherers**。这一新增功能允许你定义自己的 custom intermediate operations，为你的 stream pipelines 解锁新的可能性。

          - Stream Gatherers 在 Java 22 中作为 preview feature 在 [**JEP 461**](https://openjdk.org/jeps/461) 下引入，并在 Java 24 中作为 standard feature 在 [**JEP 485**](https://openjdk.org/jeps/485) 下最终确定。

          - 什么是 Stream Gatherers？

            - 把一个 standard stream pipeline 想象成一条带有固定工位的装配线：一个用于 filtering，一个用于 mapping，等等。一个 **gatherer** 就像是一个自定义的、可编程的工位，你可以把它插入到那条线的中间任何位置。

            - 与 `Collector` 不同——它是一个 **terminal operation**，会结束 stream——`Gatherer` 是一个 **intermediate operation**。这意味着它可以在流中途 transform stream 的 elements，然后再将它们向下游传递给下一个 operation。这一区别至关重要。

            - 借助 Gatherers，你可以实现复杂的、有状态的 operations。它们很灵活，支持不同种类的数据转换：

              - **one-to-one**：逐个 transform 每个 element，类似于熟悉的 `map()` operation。

              - **many-to-one**：将许多 elements 归约为单个结果，就像对一组数字求和。

              - **one-to-many**：将单个 element 拆分成若干个新的 element，就像把一句话拆成单词。

              - **many-to-many**：处理多个 input elements 以产生多个 output elements，其中关系不是 one-to-one。例如，消费 6 个 elements 以产生 2 个 lists。

            - 例如，你可以：

              - 将 elements 分组为固定大小的 chunks。

              - 创建滑动或重叠的数据 windows。

              - 计算 running totals 或其他累积值。

              - 甚至基于特定条件提前停止（short-circuit）stream。

            - 这种灵活性使得处理复杂的数据处理任务变得容易得多，而这些任务以前用标准 Stream API 是繁琐或低效的。

          - 内置 gatherers

            - Java 24 提供了一个工具类 `java.util.stream.Gatherers`，其中包含若干预构建的常见 gatherers。让我们来探索其中一些。

              - `windowFixed(int windowSize)`：`windowFixed()` gatherer 是一个 **many-to-many** operation，它将 stream elements 分批为固定大小的非重叠 lists。当你需要分批（chunks）处理数据时，这很有用。

              - 它接受一个参数：

                - `windowSize`：一个 `int`，它指定每个 batch 的 size。

              - 设想你有一个 log entries 的 stream，并且你想以三个为一批来处理它们：

              - 
                ~~~
                import java.util.List;
                import java.util.stream.Gatherers;
                import java.time.LocalDateTime;
                
                public class FixedWindowExample {
                    public static void main(String[] args) {
                        List<LogEntry> logs = List.of(
                            new LogEntry(LocalDateTime.now(), "INFO", "User logged in"),
                            new LogEntry(LocalDateTime.now(), "INFO", "Viewed dashboard"),
                            new LogEntry(LocalDateTime.now(), "WARN", "API response slow"),
                            new LogEntry(LocalDateTime.now(), "INFO", "Updated profile"),
                            new LogEntry(LocalDateTime.now(), "ERROR", "Database connection failed"),
                            new LogEntry(LocalDateTime.now(), "INFO", "User logged out")
                        );
                
                        System.out.println("Processing logs in fixed batches of 3:");
                        logs.stream()
                            .gather(Gatherers.windowFixed(3))
                            .forEach(batch -> {
                                System.out.println("--- New Batch ---");
                                batch.forEach(log -> System.out.println("  " + log.message()));
                            });
                    }
                
                    private record LogEntry(LocalDateTime timestamp, String level, String message) {}
                }
                ~~~
                

              - 这段代码接受一个 logs 的 list，并使用 `windowFixed(3)` 将它们分组为 lists，每个 list 包含三个 `LogEntry` objects。

              - 这将输出：

              - 
                ~~~
                Processing logs in fixed batches of 3:
                --- New Batch ---
                  User logged in
                  Viewed dashboard
                  API response slow
                --- New Batch ---
                  Updated profile
                  Database connection failed
                  User logged out
                ~~~
                

              - `windowSliding(int windowSize)`：`windowSliding()` gatherer 是一个 **many-to-many** operation，它创建固定 size 的 elements 的 overlapping windows。也就是说，这个 gatherer 从你的 stream 中取出 elements 并将它们分组为 sliding、overlapping 的 lists。每个 list 恰好有 `windowSize` 个 elements。

              - 关键在于，这个 gatherer 在 stream 的开头不会 emit **partial windows**；它会等到拥有足够的 elements 来形成第一个 full window。也就是说，在收集到足够的 elements 填满第一个 full window 之前，它不会给你任何结果。之后，每个新的 element 都会将 window 向前 **slides**，丢弃最旧的 element 并加入最新的。例如，`windowSliding(3)` 在处理三个 elements 之前不会 emit 它的第一个 list。

              - 这对于诸如计算 sliding window 上的 average 或识别完整的、sequential 的 data blocks 中的 patterns 之类的任务很有用。

              - 它接受一个参数：

                - `windowSize`：一个 `int`，指定 sliding window 的最大 size。

              - 假设你有一个 server response times 的 stream。并且你想先将它们分组为 3-element 的 sliding windows，然后计算每个 window 的 average：

              - 
                ~~~
                import java.util.List;
                import java.util.stream.Gatherers;
                
                public class SlidingWindowExample {
                    public static void main(String[] args) {
                        List<Integer> responseTimes = List.of(120, 135, 131, 145, 150, 142, 130);
                
                        // --- Step 1: Create the windows and show the intermediate result ---
                        System.out.println("Step 1: The windows created by Gatherers.windowSliding(3)");
                        List<List<Integer>> windows = responseTimes.stream()
                            .gather(Gatherers.windowSliding(3))
                            .toList();
                            
                        windows.forEach(System.out::println);
                
                        // --- Step 2: Process the list of windows to get the averages ---
                        System.out.println("\nStep 2: The calculated average of each window");
                        windows.stream()
                            .map(window -> window.stream().mapToInt(Integer::intValue).average().orElse(0.0))
                            .forEach(avg -> System.out.printf("Average: %.2f ms%n", avg));
                    }
                }
                ~~~
                

              - 在这里，`windowSliding(3)` 只有在第三个 element（`131`）被处理之后才开始 emit lists，从而创建第一个 window `[120, 135, 131]`。

              - 这将输出：

              - 
                ~~~
                Step 1: The windows created by Gatherers.windowSliding(3)
                [120, 135, 131]
                [135, 131, 145]
                [131, 145, 150]
                [145, 150, 142]
                [150, 142, 130]
                
                Step 2: The calculated average of each window
                Average: 128.67 ms
                Average: 137.00 ms
                Average: 142.00 ms
                Average: 145.67 ms
                Average: 140.67 ms
                ~~~
                

              - **注意：**averages 的 output stream 比 response times 的 input stream 更短。这是因为 `windowSliding()` 只有在第一个 full window 可用之后才产生 output。要计算一个对每个 input element（包括开头的 partial windows）都有值的 "true moving average"，你需要实现一个 **custom gatherer**。

              - `scan(Supplier initial, BiFunction scanner)`：`scan()` gatherer 是一个 **one-to-one** operation，它执行 cumulative operation，产生一个 intermediate results 的 stream。这也被称为 prefix scan。当你想要查看一个 aggregation 如何随时间累积时，它很有用。

              - 它接受两个参数：

                - `initial`：一个 `Supplier`，它提供 accumulation 的 starting value。

                - `scanner`：一个 `BiFunction`，它接受当前的 accumulated result 和下一个 stream element，并返回新的 accumulated result。

              - 让我们使用 `scan()` 来创建 log messages 的 running summary：

              - 
                ~~~
                import java.util.stream.Stream;
                import java.util.stream.Gatherers;
                
                public class ScanExample {
                    public static void main(String[] args) {
                        Stream<String> messages = Stream.of("Login", "View", "Update", "Logout");
                
                        System.out.println("Running user action summary:");
                        messages.gather(Gatherers.scan(
                                () -> "Actions: ", // Initial value
                                (summary, action) -> summary + action + " -> " // Accumulator
                            ))
                            .forEach(System.out::println);
                    }
                }
                ~~~
                

              - 这段代码做了什么：

                - 你有一个 **stream of strings**：`"Login"`、`"View"`、`"Update"`、`"Logout"`。

                - 你使用 `Gatherers.scan()` 来 **build up a running summary** 这些 actions，随着你 go through 这个 stream。

                - 在每个新的 action 之后，它显示这个 summary 的“current progress”。

              - `scan(Supplier initial, BiFunction scanner)` 是这样工作的：

                - **Initial value**：`() -> "Actions: "`

                  - 在任何东西开始之前，这个 summary string 以 `"Actions: "` 开始。

                - **Accumulator function**：`(summary, action) -> summary + action + " -> "`

                  - 每次一个 new action 从 stream 到来时，它用末尾的 `" -> "` 将其 appends 到这个 summary。

                  - Example：如果 summary = `"Actions: Login -> "`，并且下一个 action 是 `"View"`，那么 new summary = `"Actions: Login -> View -> "`。

              - 这将输出：

              - 
                ~~~
                Running user action summary:
                Actions: Login -> 
                Actions: Login -> View -> 
                Actions: Login -> View -> Update -> 
                Actions: Login -> View -> Update -> Logout -> 
                ~~~
                

              - `fold(Supplier initial, BiFunction folder)`：这个 `fold()` gatherer 是一个 **many-to-one** operation，它 reduces 整个 stream 到一个单一的 final result。与 `scan()` gatherer 不同，它只在所有 stream elements 都被 processed 之后才 outputs 这个 final value。

              - 它在概念上类似于 `reduce()` terminal operation，但它作为一个 **intermediate operation** 起作用。这意味着它产生一个 single-element stream，可以被传递给其他 downstream operations。

              - 它接受两个 parameters：

                - `initial`：一个 `Supplier`，它为这个 aggregation 提供 initial value。

                - `folder`：一个 `BiFunction`，它将当前的 aggregated result 与下一个 stream element 结合起来。

              - 现在，让我们使用 `fold()` 将来自一个 stream 的几个 words join 成一个单一的 final string：

              - 
                ~~~
                import java.util.stream.Stream;
                import java.util.stream.Gatherers;
                
                public class FoldExample {
                    public static void main(String[] args) {
                        Stream.of("Java", "Stream", "Gatherers")
                              .gather(Gatherers.fold(
                                  StringBuilder::new,
                                  (sb, word) -> sb.append(word).append(" ")
                              ))
                              .forEach(System.out::println);
                    }
                }
                ~~~
                

              - 注意这个 `fold()` operation 如何 processes 来自这个 stream 的所有 words，但只在最后 emits 一个单一的 final result。

              - 这将输出：

              - 
                ~~~
                Java Stream Gatherers 
                ~~~
                

              - `mapConcurrent(int maxConcurrency, Function mapper)`：这个 `mapConcurrent()` gatherer 是一个 **one-to-one** operation，它让你并行地对 stream elements 应用一个 function，可能加速慢速 operations（如 I/O-bound 或 computationally intensive tasks）的 processing。在这个 method 中，你指定 maximum level of concurrency。

              - 它接受两个 parameters：

                - `maxConcurrency`：一个 `int`，它 sets 要并行运行的最大任务数。

                - `mapper`：一个要 apply 到每个 stream element 的 `Function`。

              - 设想你需要通过调用一个缓慢的外部服务来 enrich 每条 log entry。`mapConcurrent()` 能帮你更快地完成这件事。

              - 
                ~~~
                import java.util.List;
                import java.util.stream.Gatherers;
                import java.time.LocalDateTime;
                
                public class MapConcurrentExample {
                    // Simulate a slow network call
                    private static String enrichLog(LogEntry log) {
                        try {
                            Thread.sleep(500); // Simulate 500ms delay
                        } catch (InterruptedException e) {
                            Thread.currentThread().interrupt();
                        }
                        return "Enriched: " + log.message();
                    }
                
                    public static void main(String[] args) {
                        List<LogEntry> logs = List.of(
                            new LogEntry(LocalDateTime.now(), "INFO", "User logged in"),
                            new LogEntry(LocalDateTime.now(), "INFO", "Viewed dashboard"),
                            new LogEntry(LocalDateTime.now(), "WARN", "API response slow"),
                            new LogEntry(LocalDateTime.now(), "INFO", "Updated profile"),
                            new LogEntry(LocalDateTime.now(), "ERROR", "Database connection failed"),
                            new LogEntry(LocalDateTime.now(), "INFO", "User logged out")
                        );
                
                        long startTime = System.currentTimeMillis();
                        System.out.println("Enriching logs concurrently (max 4 parallel tasks)...");
                
                        logs.stream()
                            .gather(Gatherers.mapConcurrent(4, MapConcurrentExample::enrichLog))
                            .forEach(System.out::println);
                
                        long duration = System.currentTimeMillis() - startTime;
                        System.out.println("Total time: " + duration + " ms");
                    }
                
                    private record LogEntry(LocalDateTime timestamp, String level, String message) {}
                }
                ~~~
                

              - 通过将 concurrency 设为 4，你可以同时 process 最多四个 `enrichLog()` calls，与顺序的 `map()` operation 相比显著减少总执行时间。

          - Implementing 一个 custom gatherer

            - 虽然内置的 gatherers 很有用，但这个特性的真正潜力在于创建你自己的。Implementing 一个 custom `Gatherer` 让你能为自己的 stream pipelines 定义高度特定的逻辑。

            - 要 build 一个 custom gatherer，你首先需要理解定义任何 gatherer 行为的四个基本组件。把它们想象成装配线（stream）上一位专门工人的 **building blocks** 或 **instructions**。当你 create 一个 custom gatherer 时，你通过提供这四条关键指令（函数）的自己的版本，来定义这位工人的整个 workflow：

              - `initializer()`（可选）：这是 **setup** 阶段。它创建并返回 gatherer 将使用的初始 state object。在我们的装配线类比中，这就像工人在开始工作前拿起一个“空盒子”。这个“盒子”可以是该 operation 需要的任何东西：一个空的 `List` 或 `Map`、一个简单的 counter，甚至一个 custom object。

              - `integrator()`（必需）：这是主要的 **processing** 循环。对于沿线下行的每个 item，这条指令告诉工人该做什么：update state（那个“盒子”），并决定是否向下游 send 一个 result。这与 collector 不同，collector 只产生单个最终 result，而 integrator 可以在任何时候 emit intermediate results。例如，在每个 element 之后或在一组 elements 之后。正是这种灵活性允许 many-to-many 行为，例如 running totals、sliding windows 或 chunked outputs。

              - `combiner()`（可选）：这处理 parallel streams 的 **teamwork**。如果两个工人同时 processing items，这条指令告诉 supervisor 如何将他们部分填充的 boxes merge 成一个单一且一致的 box。

              - `finisher()`（可选）：这是 **cleanup** 步骤。当最后一个 item 已经通过后，这条指令告诉工人将他们最终的、部分填充的 box 向下游 send，从而不留下任何工作。

            - 在我们的类比中，工人的私有“workspace”或“box”在技术上称为 **state object**。这是 gatherer 在 elements 之间跟踪信息的地方。

            - 你可以 implement `Gatherer` interface，通过提供最多四个决定其行为的函数，来定义适合你特定需求的 custom logic。`Gatherer<T, A, R>` interface 使用三个 generic types 来定义整个 operation：

              - `T`（Input Type）：沿装配线下行的 **items** 的类型（例如 `LogEntry`）。

              - `A`（State Type）：工人的 **box** 或 workspace 的类型。

              - `R`（Result Type）：向下游 send 的 **finished boxes** 的类型（例如一个 `List<LogEntry>`）。

            - 现在，让我们 build 一个 custom gatherer 来解决一个经典问题，这个问题用传统的 Stream API 出了名地棘手：将 stream 中共享同一 property 的连续 elements 分组。例如，把连续的 `INFO` logs 捆绑在一起，然后是连续的 `WARN` logs，依此类推。

            - 让我们把我们的 gatherer 称为 `groupConsecutiveBy()`。这个逻辑本质上是 sequential 的，因为它必须将每个 element 与紧挨在它前面的那个进行比较。

            - 与其直接 implement `Gatherer` interface 来 create 一个 custom gatherer，通常更方便的是使用 `Gatherer` interface 中的某个 factory methods。`Gatherer` interface 为此提供了两个主要的 factories：

              - `Gatherer.of()`：用于创建可能 **parallelizable** 的 gatherers。

              - `Gatherer.ofSequential()`：用于创建 **sequential-only** 的 gatherers。

            - 因为我们的 `groupConsecutiveBy` operation 是 sequential（意味着它们依赖元素的顺序且无法 parallelized），所以 `Gatherer.ofSequential()` 是适合这项工作的工具：

            - 
              ~~~
              import java.util.ArrayList;
              import java.util.List;
              import java.util.function.Function;
              import java.util.stream.Gatherer;
              import java.util.stream.Stream;
              import java.time.LocalDateTime;
              
              public class CustomGathererExample {
                  public static <T, K> Gatherer<T, ?, List<T>> groupConsecutiveBy(Function<? super T, ? extends K> classifier) {
                      // Private class to hold the gatherer's state
                      class State {
                          List<T> currentGroup = null;
                          K currentKey = null;
                      }
              
                      // Using `Gatherer.ofSequential()` for a gatherer that is not parallelizable
                      return Gatherer.ofSequential(
                          State::new, // Initializer: creates a new State object
                          (state, element, downstream) -> { // Integrator: processes each element
                              K key = classifier.apply(element);
                              if (state.currentGroup == null) {
                                  state.currentGroup = new ArrayList<>();
                                  state.currentKey = key;
                              }
              
                              if (!state.currentKey.equals(key)) {
                                  downstream.push(List.copyOf(state.currentGroup)); // Push the completed group
                                  state.currentGroup.clear(); // Start a new group
                                  state.currentKey = key;
                              }
              
                              state.currentGroup.add(element);
                              return true; // Continue processing
                          },
                          (state, downstream) -> { // Finisher: handles the very last group
                              if (state.currentGroup != null && !state.currentGroup.isEmpty()) {
                                  downstream.push(List.copyOf(state.currentGroup)); // Push the final group
                              }
                          }
                      );
                  }
              
                  public static void main(String[] args) {
                      Stream<LogEntry> logs = Stream.of(
                          new LogEntry(LocalDateTime.now(), "INFO", "User logged in"),
                          new LogEntry(LocalDateTime.now(), "INFO", "Viewed dashboard"),
                          new LogEntry(LocalDateTime.now(), "WARN", "API response slow"),
                          new LogEntry(LocalDateTime.now(), "WARN", "Deprecated method used"),
                          new LogEntry(LocalDateTime.now(), "WARN", "High memory usage"),
                          new LogEntry(LocalDateTime.now(), "INFO", "User logged out"),
                          new LogEntry(LocalDateTime.now(), "ERROR", "DB connection failed")
                      );
              
                      System.out.println("Grouping consecutive logs by level:");
                      logs.gather(groupConsecutiveBy(LogEntry::level))
                          .forEach(System.out::println);
                  }
              
                  private record LogEntry(LocalDateTime timestamp, String level, String message) {}
              }
              ~~~
              

            - **integrator** 检查当前 log 的 level 是否与前一个不同。如果不同，它就把已完成的 group pushes downstream 并开始一个新的。 **finisher** 确保最后一个 group 也被 pushed。

            - 这将输出：

            - 
              ~~~
              Grouping consecutive logs by level:
              [LogEntry[..., level=INFO, message=User logged in], LogEntry[..., level=INFO, message=Viewed dashboard]]
              [LogEntry[..., level=WARN, message=API response slow], LogEntry[..., level=WARN, message=Deprecated method used], LogEntry[..., level=WARN, message=High memory usage]]
              [LogEntry[..., level=INFO, message=User logged out]]
              [LogEntry[..., level=ERROR, message=DB connection failed]]
              ~~~
              

          - 组合 gatherers

            - 你可以把两个或更多 gatherers 组合成一个，以执行 multi-stage transformations。可以把它想象成 LEGO 积木。与其构建一个巨大而复杂的 custom gatherer，你可以把两个更小的标准 gatherers 拼接在一起，创建一个具有组合功能的新 gatherer。

            - 这是通过 `Gatherer.andThen(Gatherer anotherGatherer)` method 完成的。要记住的关键规则是，下面两条语句是等价的：

            - 
              ~~~
              // Calling gather() sequentially
              stream.gather(gathererA).gather(gathererB);
              
              // Composing gatherers with andThen()
              stream.gather(gathererA.andThen(gathererB));
              ~~~
              

            - 使用 `andThen()` 是一种将一系列 gathering operations 融合为单个可复用的 `Gatherer` object 的方式。

            - 让我们创建一个执行两个步骤的 composed gatherer：

              - **Windowing：**首先，它把 log entries 分组为每批 3 个。

              - **Summarizing：**其次，它接收 batches 的 stream 并创建一个单一的 summary string。

            - 下面的示例先应用 `windowingGatherer()`，然后立即对其输出应用 `summarizingGatherer()`，全部都在单个 `gather()` operation 内完成。它还展示了等价的 sequential `gather()` calls，以证明它们产生相同的结果。

            - 
              ~~~
              import java.util.List;
              import java.util.stream.Gatherer;
              import java.util.stream.Gatherers;
              import java.util.stream.Stream;
              import java.time.LocalDateTime;
              
              public class ComposingGatherersExample {
                  public static void main(String[] args) {
                      List<LogEntry> logs = List.of(
                          new LogEntry(LocalDateTime.now(), "INFO", "User logged in"),
                          new LogEntry(LocalDateTime.now(), "INFO", "Viewed dashboard"),
                          new LogEntry(LocalDateTime.now(), "WARN", "API response slow"),
                          new LogEntry(LocalDateTime.now(), "INFO", "Updated profile"),
                          new LogEntry(LocalDateTime.now(), "ERROR", "DB connection failed"),
                          new LogEntry(LocalDateTime.now(), "INFO", "User logged out"),
                          new LogEntry(LocalDateTime.now(), "INFO", "Final entry")
                      );
              
                      // Gatherer 1: Groups logs into windows of 3
                      Gatherer<LogEntry, ?, List<LogEntry>> windowingGatherer =
                          Gatherers.windowFixed(3);
              
                      // Gatherer 2: Takes a stream of lists and creates a summary string from their sizes
                      Gatherer<List<LogEntry>, ?, String> summarizingGatherer =
                          Gatherers.fold(() -> "Batch sizes: ",
                                         (summary, window) -> summary + window.size() + ";");
              
                      // Use the composed gatherer
                      String summary = logs.stream()
                          .gather(windowingGatherer.andThen(summarizingGatherer))
                          .findFirst()
                          .orElse("");
              
                      System.out.println("Summary from composed gatherer:");
                      System.out.println(summary);
              
                      // The result is identical to calling gather() sequentially
                      String sequentialSummary = logs.stream()
                          .gather(windowingGatherer) // First gather produces Stream<List<LogEntry>>
                          .gather(summarizingGatherer) // Second gather consumes that stream
                          .findFirst()
                          .orElse("");
              
                      System.out.println("\nSummary from sequential gather calls:");
                      System.out.println(sequentialSummary);
                  }
              
                  private record LogEntry(LocalDateTime timestamp, String level, String message) {}
              }
              ~~~
              

            - 这将输出：

            - 
              ~~~
              Summary from composed gatherer:
              Batch sizes: 3; 3; 1; 
              
              Summary from sequential gather calls:
              Batch sizes: 3; 3; 1; 
              ~~~
              

            - 如你所见，`andThen()` 提供了一种简洁的方式，将 multi-stage gathering process 封装为单个逻辑单元。

          - 结论

            - Stream Gatherers 是对 Java Stream API 的重大增强，提供了一种标准化、简洁的方式来实现复杂的、有状态的 intermediate operations，而这些操作以前很难或不可能在单个 pipeline 中表达。

            - 下面是它们关键特性的概述：

              - **Intermediate operations**：Gatherers 在流中间操作，在将元素传递到下游之前对其进行转换，这与 `Collectors` 不同，后者是 terminal 的。

              - **Stateful processing**：它们可以跨元素维护状态，从而实现诸如 `windowFixed()`、`windowSliding()` 以及对连续项进行 grouping 等复杂逻辑。

              - **Fully customizable**：你可以实现 `Gatherer` interface 来定义针对你特定需求定制的 custom logic，解决标准操作未涵盖的问题。

              - **Built-in implementations**：Java 24 提供了 `java.util.stream.Gatherers` utility class，其中包含针对 common patterns 的 ready-to-use solutions。

              - **Concurrency support**：你也可以为 parallel streams 设计 gatherers，以 boost performance。你可以通过实现一个 `combiner()` 来让你的 custom gatherers parallel-ready，或者针对 common concurrent tasks 利用像 `mapConcurrent()` 这样的 built-in concurrent operations 来做到这一点。

            - 由于这些 properties，当你面对用像 `map()` 和 `filter()` 这样的 standard operations 来解决显得 awkward 或 inefficient 的 stateful stream processing challenges 时，**Stream Gatherers** 是理想的工具。在 Gatherers 之前，这些问题往往需要复杂的 custom collectors，或者把 stream 拆分成多个 less-readable steps。Gatherers 在 stream pipeline 本身之内提供了一种干净得多、更 integrated 的 solution。

            - 如需更深入的了解，请查看官方 [**JEP 485**](https://openjdk.org/jeps/485) 以及 [**Java 24 documentation**](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/java/util/stream/Gatherer.html)。Happy gathering！
