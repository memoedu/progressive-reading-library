# Callable and Future

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Task processing

###### Callable and Future

          - 这个 Callable interface

            - 有时你不仅需要在 executor 中 execute 一个 task，还需要将这个 task 的 result 返回给 calling code。用 `Runnable` 是可以做到的，但很不方便。

            - 为了简化这一点，executor 支持另一类 task，名为 `Callable`，它 returns 这个 result 并且可能 throw 一个 exception。这个 interface 属于 ` java.util.concurrent` package。让我们来看看它。

            - 
              ~~~
              @FunctionalInterface
              public interface Callable<V> {
                  V call() throws Exception;
              } 
              ~~~
              

            - 如你所见，它是一个 generic interface，其中 [type parameter](https://hyperskill.org/learn/step/4905) `V` 决定了 result 的 type。由于它是一个 [**functional interface**](https://hyperskill.org/learn/step/4905)，我们可以将它和 [lambda expressions](https://hyperskill.org/learn/step/4905) 以及 [method references](https://hyperskill.org/learn/step/4905) 一起使用，也可以实现 classes。

            - 这里有一个 `Callable`，它 emulates 一个 long-running task 并 returns 一个被“calculated”的 number。

            - 
              ~~~
              Callable<Integer> generator = () -> {
                  TimeUnit.SECONDS.sleep(5);
                  return 700000;
              };
              ~~~
              

            - 同样的 code 可以用 inheritance 重写，但那比 lambda 有更多 boilerplate。

          - Submitting 一个 Callable 并 obtaining 一个 Future

            - 当我们 submit 一个 `Callable` 给一个 [executor service](https://hyperskill.org/learn/step/4905) 时，它无法直接 return 一个 result，因为 `submit` method 不会等到 task 完成。相反，executor 会 returns 一个特殊的 object，称为 `Future`，它 wraps 实际的 result，而这个 result 甚至可能还不存在。这个 object 表示一个 asynchronous computation（task）的 result。

            - 
              ~~~
              ExecutorService executor = Executors.newSingleThreadExecutor();
              
              Future<Integer> future = executor.submit(() -> {
                  TimeUnit.SECONDS.sleep(5);
                  return 700000;
              });
              ~~~
              

            - 在 task 完成之前，实际的 result 并不存在于 `future` object 中。要检查它，有一个 method `isDone()`。如果你在获得一个新的 `future` 之后立即调用它，它很可能 returns `false`。

            - 
              ~~~
              System.out.println(future.isDone()); // most likely it is false
              ~~~
              

          - Getting 一个 task 的实际 result

            - 只能通过使用 `get` method 从 *future* 中 retrieve 这个 result。

            - 
              ~~~
              int result = future.get();
              ~~~
              

            - 当 computation 已经完成时，它 returns 这个 result，否则会 blocks 当前 thread 并 waits 这个 result。这个 method 可能 throw 两个 [checked exceptions](https://hyperskill.org/learn/step/4905)：`ExecutionException` 和 `InterruptedException`，为简洁起见我们在此省略。

            - 如果一个 submitted task 执行 infinite loop 或等待 external resource 太久，那么调用 `get` 的 thread 将在这段时间内一直被 blocked。为了防止这种情况，还有一个带 waiting timeout 的 overloaded version of `get`。

            - 
              ~~~
              int result = future.get(10, TimeUnit.SECONDS); // it blocks the current thread 
              ~~~
              

            - 
              在这种情况下，calling thread 最多 waits 10 seconds 等待 computation 完成。如果 timeout 结束，这个 method 会 throws 一个 `TimeoutException`。

          - Cancelling 一个 task

            - `Future` class 提供了一个名为 `cancel` 的 [instance method](https://hyperskill.org/learn/step/4905)，它 attempts 去 cancel 一个 task 的 execution。这个 method 比乍看之下要复杂得多。

            - 如果这个 task 已经 completed、已经 canceled，或者由于其他原因无法被 canceled，那么这次 attempt 将 fail。如果成功，并且在这个 method 被 invoked 时这个 task 尚未 started，那么它将永远不会 run。

            - 这个 method 接受一个 `boolean` parameter，它决定执行这个 task 的 thread 是否应该被 interrupted 以尝试停止这个 task（换句话说，是否停止已经 running 的 task）。

            - 
              ~~~
              future1.cancel(true);  // try to cancel even if the task is executing now
              future2.cancel(false); // try to cancel only if the task is not executing
              ~~~
              

            - 由于传入 `true` 涉及 interruptions，因此只有当一个 executing task 正确处理 `InterruptedException` 并检查 flag `Thread.currentThread().isInterrupted()` 时，它的 cancelation 才能得到保证。

            - 如果某人对一个已成功 canceled 的 task 调用 `future.get()`，这个 method 会 throws 一个 unchecked `CancellationException`。如果你不想处理它，可以通过调用 `isCancelled()` 来检查一个 task 是否被 canceled。

          - 使用 Callable 和 Future 的优势

            - 我们在这里学习的 approach 允许我们在 obtaining 一个 `Future` 与 getting 实际 result 之间做有用的事。在这个时间间隔内，我们可以向一个 executor submit 若干 tasks，并且只有在那之后才 wait 所有 results 被 aggregated。

            - 
              ~~~
              ExecutorService executor = Executors.newFixedThreadPool(4);
              
              Future<Integer> future1 = executor.submit(() -> {
                  TimeUnit.SECONDS.sleep(5);
                  return 700000;
              });
              
              Future<Integer> future2 = executor.submit(() -> {
                  TimeUnit.SECONDS.sleep(5);
                  return 900000;
              });
              
              int result = future1.get() + future2.get(); // waiting for both results
              
              System.out.println(result); // 1600000
              ~~~
              

            - 如果你有一台现代计算机，这些 tasks 可能被 parallel executed。

          - 方法 invokeAll 和 invokeAny

            - 除了上面描述的所有 features 之外，还有两个有用的 methods 用于向一个 executor submit 成批的 `Callable`。

              - `invokeAll` 接受一个准备好的 callables collection 并返回一个 *futures* collection；

              - `invokeAny` 也接受一个 callables collection 并返回其中一个已成功 completed 的 result（不是 *future*！）。

            - 这两个 methods 也都有 overloaded versions，它们接受一个 execution timeout，这在现实生活中经常需要。

            - 假设我们需要在分开的 tasks 中 calculate 若干 numbers，然后在 `main` thread 中 sum up 这些 numbers。使用 `invokeAll` method 很容易做到。

            - 
              ~~~
              ExecutorService executor = Executors.newFixedThreadPool(4);
              List<Callable<Integer>> callables =
                      List.of(() -> 1000, () -> 2000, () -> 1500); // three "difficult" tasks
              
              List<Future<Integer>> futures = executor.invokeAll(callables);
              int sum = 0;
              for (Future<Integer> future : futures) {
                 sum += future.get(); // blocks on each future to get a result
              }
              System.out.println(sum);
              
              ~~~
              

          - 总结

            - 让我们总结关于 `Callable` 和 `Future` 的信息。

            - 要 get 一个在 `ExecutorService` 中 executed 的 asynchronous task 的 result，你必须 execute 三个 steps：

              - create 一个表示 `Callable` task 的 object；

              - 向一个 `ExecutorService` submit 这个 task 并 obtain 一个 `Future`；

              - 当你需要时 invoke `get` 以 receive 实际的 result。

            - 使用 `Future` 允许我们不必 block 当前 thread，直到我们确实想 receive 一个 task 的 result。也可以 start 多个 tasks，然后 get 所有 results 以便在当前 thread 中 aggregate 它们。除了让你的程序更具响应性之外，如果你的计算机支持 threads 的 parallel execution，它还会加速你的 calculations。

            - 你也可以使用一个 `future` 的 methods `isDone`、`cancel` 和 `isCancelled`。但在使用它们时要小心 exception handling。不幸的是，我们无法在本课内给出所有可能的 recipes 和 best practices，但它们会随着更多经验而来。最重要的事情，尤其是在 multi-threaded programming 中，是阅读 documentation。
