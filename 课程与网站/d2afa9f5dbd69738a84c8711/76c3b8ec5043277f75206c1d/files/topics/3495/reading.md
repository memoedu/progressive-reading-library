# CompletableFuture

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Task processing

###### CompletableFuture

          - Asynchronous programming 是现代软件开发中一个 essential 的部分。它允许 applications 并发地 execute tasks，提升 backend services 的 throughput、speed 和 scalability 及其 resource consumption。考虑以下 examples：

            - I/O-bound operations；

            - 到 third-party network services 的 Connections；

            - File operations 等等。

          - 在系统必须继续 processing 其他 tasks 而等待 time-consuming operations 结束的情况下，它证明是 invaluable 的。

          - 在本主题中，我们将更深入地探讨 asynchronous programming，并探索 `CompletableFuture` class，它提供了一个用于在 Java 中 crafting asynchronous code 的当代 API。

          - asynchronous programming 中的 Challenges

            - 伴随着 asynchronous programming 的巨大潜力而来的是其实现的 complexity。以下是遇到的一些 challenges：

              - **[Concurrency control](https://hyperskill.org/learn/step/36674)**：管理多个 execution threads 可能很复杂，尤其是在 sharing resources 或 data 时。proper synchronization 至关重要，以防止 race conditions、deadlocks 或 data inconsistencies 等问题。

              - **[Error handling](https://hyperskill.org/learn/step/36674)**：asynchronous code 的 errors 可能比 synchronous code 中的更难管理。异步抛出的 exceptions 可能不会传播到 main execution thread，使它们难以捉摸且更难处理。

              - **Debugging**：由于非线性的 execution flow，Debugging asynchronous operations 可能带来挑战。conventional debugging tools 通常是为 synchronous、sequential code 设计的，可能无法全面呈现 asynchronous application 的活动。

              - **Code complexity**：asynchronous code 可能迅速变得复杂且难以解读，尤其是在处理 nested callbacks 时，俗称 "callback hell"。这种 complexity 会使 code 更难维护和理解。

          - "Future" class 的 Limitations

            - Java 中 asynchronous programming 的初始方法是通过 `Future` class 引入的。虽然它作为管理 asynchronous operations 的机制，但它具有若干限制，妨碍了它的便利性。以下是更仔细的观察：

              - **Inability to manually complete**： `Future` class 不允许手动 complete 一个 `Future`。一旦你 instantiate 一个 `Future` task，它的 execution 就超出你的控制。

              - 
                ~~~
                ExecutorService executorService = Executors.newSingleThreadExecutor(); // creates a single thread
                Callable<String> asyncTask = () -> { //  task returns the string "Hello world" after 1 minute
                   int ONE_MINUTE = 60000;   
                   Thread.sleep(ONE_MINUTE);
                   return "Hello from future!";
                };
                Future<String> future = executorService.submit(asyncTask); // hope that future will be complete
                
                ~~~
                

              - 例如，没有机制为 `Future` set 一个 [default value](https://hyperskill.org/learn/step/36674)，或根据特定条件 complete 它。你不会找到类似 `future.complete("default string value")` 的方法。
                 

              - **No notification upon completion**：`Future` class 在 task completion 时不提供 notifications。虽然你可以使用 `Future.get()` 来 retrieve result，但这个方法会 halt 你程序的 execution。

              - 
                ~~~
                ExecutorService executorService = Executors.newSingleThreadExecutor(); // creates a single thread
                Callable<String> asyncTask = () -> { //  task returns the string "Hello from future" after 10 minutes
                    int TEN_MINUTES = 600000;
                    Thread.sleep(TEN_MINUTES);
                    return "Hello from future!";
                };
                Future<String> future = executorService.submit(asyncTask);
                
                try {
                    String result = future.get(); // this will block until the result is available
                } catch (InterruptedException | ExecutionException e) {
                    // Handle exception
                }
                
                ~~~
                

              - 此外，你无法向 `Future` attach 一个 callback function，以在 asynchronous task 完成后 trigger。
                 

              - **缺少** **[exception handling](https://hyperskill.org/learn/step/36674)**：当一个 `Future` task 遇到 exception 时，它被封装在一个 `ExecutionException` 中，并通过 `get()` method 表现出来。唯一的 error mitigation 方法是将 `get()` 包含在一个 `try-catch` block 中并管理常见的 `ExecutionException`。

              - 
                ~~~
                // FutureTaskExample.java
                Future<String> futureWithException = executorService.submit(() -> {
                    throw new RuntimeException("Exception while some operations!");
                });
                
                try {
                    String result = futureWithException.get(); // Throws ExecutionException
                } catch (InterruptedException | ExecutionException e) {
                    // Handle exception
                }
                
                ~~~
                

              - **Lack of support for merging futures**：`Future` class 不提供将多个 `Futures` amalgamate 为一个统一实体的 utilities。如果你正在处理各种 `Futures`，并希望在所有原始 tasks 完成时 generate 一个新的 `Future`，则必须手动 orchestration。

          - CompletableFuture API

            - `CompletableFuture` 是一个 Java class，它 simplifies 编写 asynchronous、non-blocking 和 multi-threaded code 的过程。

            - 在 Java 8 的 `java.util.concurrent` package 中引入，`CompletableFuture` enhances 原来的 `Future` class，addressing 我们之前讨论过的许多 limitations。

            - 让我们来 explore `CompletableFuture` API 提供的一些 key methods。

              - `get()`, `getNow()`, `complete()`

              - 这里有一个从 `CompletableFuture` object 中 retrieving results 的基本示例。

              - 
                ~~~
                CompletableFuture<String> completableFuture = new CompletableFuture<>(); // create CompletableFuture
                
                try {
                    // block the main thread, due to no value in completableFuture
                    // completableFuture.get();
                
                    // default value, when completableFuture is not completed
                    String defaultValue = completableFuture.getNow("value before complete future");
                
                    completableFuture.complete("value from future");
                    String valueAfterComplete = completableFuture.get(); // get value future was completed
                
                    System.out.println(defaultValue);
                    System.out.println(valueAfterComplete);
                } catch (InterruptedException | ExecutionException e) {
                    e.printStackTrace();
                }
                ~~~
                

              - 输出将会是：

              - 
                ~~~
                value before complete future
                value from future
                ~~~
                

              - `supplyAsync()`, `runAsync()`

              - `CompletableFuture` 的一个主要特性是它能够 run asynchronous operations。`supplyAsync()` 和 `runAsync()` 这两个 methods 允许 operations 在一个单独的 thread 中 execute，而不会 blocking 主线程。为了说明这一点，我们还会 display 正在执行代码的 thread：

              - 
                ~~~
                System.out.println("Main thread: " + Thread.currentThread().getName());
                CompletableFuture<Void> voidFuture = CompletableFuture.runAsync(() -> {
                    try {
                        int ONE_SECOND = 1000;
                        Thread.sleep(ONE_SECOND);
                        System.out.println("Void future thread: " + Thread.currentThread().getName());
                    } catch (InterruptedException e) {
                        throw new RuntimeException(e);
                    }
                });
                
                CompletableFuture<String> futureWithValue = CompletableFuture.supplyAsync(() -> {
                    try {
                        int ONE_SECOND = 1000;
                        Thread.sleep(ONE_SECOND);
                        System.out.println("Future with value thread: " + Thread.currentThread().getName());
                        return "Value from future after 1 second";
                    } catch (InterruptedException e) {
                        throw new RuntimeException(e);
                    }
                });
                
                System.out.println("Some info from main thread");
                voidFuture.get();
                String valueFromFuture = futureWithValue.get();
                System.out.println(valueFromFuture);
                ~~~
                

              - 输出将会是：

              - 
                ~~~
                Main thread: main
                Some info from main thread
                Void future thread: ForkJoinPool.commonPool-worker-1
                Future with value thread: ForkJoinPool.commonPool-worker-2
                Value from future after 1 second
                ~~~
                

              - `join()`, `isCancelled()`, `isDone()`

              - 接下来，我们将 examine 那些 check 一个 `CompletableFuture` object 状态的 methods。`join()` 这个 method 的功能与 `get()` 类似，但如果存在 underlying exception，它会 throws 一个 `CompletionException`。`isCancelled()` 和 `isDone()` 这两个 methods 指示这个 future 是否已经被 completed 或 canceled。下面是一个模拟 delayed operation 并使用这些 methods 的示例：

              - 
                ~~~
                CompletableFuture<String> future = CompletableFuture.supplyAsync(() -> {
                    try {
                        int ONE_SECOND = 1000;
                        Thread.sleep(ONE_SECOND); // simulate some delay
                    } catch (InterruptedException e) {
                        e.printStackTrace();
                    }
                    return "Hello from future after 1 second";
                });
                
                // check if task is done or canceled
                System.out.println("Future done      -> " + future.isDone());
                System.out.println("Future canceled -> " + future.isCancelled());
                
                // use join() to wait when the CompletableFuture will be finished and get the result
                String result = future.join();
                System.out.println("Join result      -> " + result);
                
                // check again if task is done or canceled
                System.out.println("Future done      -> " + future.isDone());
                System.out.println("Future canceled -> " + future.isCancelled());
                ~~~
                

              - 输出将会是：

              - 
                ~~~
                Future done      -> false
                Future canceled -> false
                Join result      -> Hello from future after 1 second
                Future done      -> true
                Future canceled -> false
                ~~~
                

              - `thenSupply()`, `thenApply()`, `thenRun()`, `thenAccept()`

              - 以 "then" 为前缀的 methods 通过 attaching callback functions 来 facilitate chaining operations。当 `CompletableFuture` completes 时，这些 functions 会被自动 invoked。

              - 
                ~~~
                CompletableFuture<String> completableFuture = CompletableFuture
                        .supplyAsync(() -> "thenApply(): First supply, ") // creates first supply
                        .thenApply(supplyResult -> supplyResult + "then first callback") //apply as many callback as you need
                        .thenApply(thenApplyResult -> thenApplyResult + "and second callback");
                
                System.out.println(completableFuture.get());
                
                CompletableFuture
                        .supplyAsync(() -> "thenAccept(): First supply, ")
                        .thenApply(supplyResult -> supplyResult + "then first callback")
                        .thenAccept(thenAcceptResult -> System.out.println(thenAcceptResult + " and accept the result"))
                        .get(); // return void CompletableFuture and apply the function with value from previous chain
                
                CompletableFuture
                        .supplyAsync(() -> "First supply, ")
                        .thenApply(supplyResult -> supplyResult + "then first callback")
                        .thenRun(() -> System.out.println("thenRun(): Just run separate function"))
                        .get(); // return void CompletableFuture and apply the function
                ~~~
                

              - 输出将会是：

              - 
                ~~~
                thenApply(): First supply, then first callbackand second callback
                thenAccept(): First supply, then first callback and accept the result
                thenRun(): Just run separate function
                ~~~
                

              - `thenApplyAsync()`, `thenAcceptAsync()`

              - 虽然前面讨论的 methods 能够 attachment 大量都在一个 thread 中 execute 的 callbacks，但有时 callbacks 需要在不同的 threads 中 run。对于这样的场景，以 "async" 为后缀的 methods 就派上用场了*。*

              - 这里是对比与 `thenApply()` 一起使用的 threads 和与 `thenApplyAsync()` 一起使用的 threads：

              - 
                ~~~
                System.out.println("Main thread: " + Thread.currentThread().getName());
                CompletableFuture
                        .supplyAsync(() -> Thread.currentThread().getName() + " | ")
                        .thenApply(supplyResult -> supplyResult + Thread.currentThread().getName() + " | ")
                        .thenAccept(thenApplyResult -> System.out.println(thenApplyResult + Thread.currentThread().getName()))
                        .get();
                ~~~
                

              - 我们观察到，在第一个示例中，所有 callbacks 都是使用同一个单独的 thread 来 executed 的：

              - 
                ~~~
                Main thread: main
                ForkJoinPool.commonPool-worker-1 | ForkJoinPool.commonPool-worker-1 | ForkJoinPool.commonPool-worker-1
                ~~~
                

              - 在第二个示例中，我们 employ `thenApplyAsync()` 和 `thenAcceptAsync()` 这两个 methods：

              - 
                ~~~
                System.out.println("Main thread: " + Thread.currentThread().getName());
                CompletableFuture
                        .supplyAsync(() -> Thread.currentThread().getName() + " | ")
                        .thenApplyAsync(supplyResult -> supplyResult + Thread.currentThread().getName() + " | ")
                        .thenAcceptAsync(thenApplyResult -> System.out.println(thenApplyResult + Thread.currentThread().getName()))
                        .get();
                ~~~
                

              - 在第二个示例的输出中，我们注意到 callback functions 使用了不同的 threads：

              - 
                ~~~
                Main thread: main
                ForkJoinPool.commonPool-worker-1 | ForkJoinPool.commonPool-worker-1 | ForkJoinPool.commonPool-worker-2
                ~~~
                

          - Error handling

            - 有两个 methods 可用于 handling 在 asynchronous chain operations 期间的 exceptions。下面提供的示例详细说明了它们的用法。

            - 
              ~~~
              int negativeNumber = -1;
              
              // example with exceptionally()
              CompletableFuture<String> future1 = CompletableFuture.supplyAsync(() -> {
                  if (negativeNumber < 0) {
                      throw new IllegalArgumentException("Number in future1 is negative!");
                  } else {
                      return "Integer is positive!";
                  }
              }).exceptionally(e -> { // catch only exception
                  System.out.println("Exception message: " + e.getMessage());
                  return "Exceptionally: Exception is caught";
              });
              System.out.println("Future1 response: " + future1.get());
              
              // example with handle()
              CompletableFuture<String> future2 = CompletableFuture.supplyAsync(() -> {
                  if (negativeNumber < 0) {
                      throw new IllegalArgumentException("Number in future2 is negative!");
                  } else {
                      return "Integer is positive!";
                  }
              }).handle((response, e) -> { // catch the response and the exception
                  if(e == null) return response; // if there is no exception, then just return response
                  System.out.println("Exception message: " + e.getMessage());
                  return "Handle: Exception is caught";
              });
              System.out.println("Future2 response: " + future2.get()); 
              ~~~
              

            - 在输出中，所有 exceptions 都被 caught：

            - 
              ~~~
              Exception message: java.lang.IllegalArgumentException: Number in future1 is negative!
              Future1 response: Exceptionally: Exception is caught
              Exception message: java.lang.IllegalArgumentException: Number in future2 is negative!
              Future2 response: Handle: Exception is caught
              ~~~
              

          - 带有多个 CompletableFuture 的 practical examples

            - 让我们深入探讨使用 `CompletableFuture` 的 practical examples。想象我们正在开发一个 food delivery service。我们将处理两个 scenarios：sequential asynchronous invocation 和 joining multiple instances。
              
              在第一个例子中，我们有 [main method](https://hyperskill.org/learn/step/36674) `createOrder()`。在其中，我们创建一个 `CompletableFuture` object，以及其他模拟各个 processes 的 methods。

            - 
              ~~~
              public static void main(String[] args) {
                  var futureOrder = createOrder("Pizza");
              
                  System.out.println("Waiting for Pizza...");
                  futureOrder.get();
                  System.out.println("Thread Main: " + Thread.currentThread().getName());
                  System.out.println("Order is done: " + futureOrder.isDone());
              }
              
              public static CompletableFuture createOrder(String product) {
                  return CompletableFuture
                          .supplyAsync(() -> placeOrder(product))
                          .thenApply(order -> sendConfirmation(order))
                          .thenAccept(confirmation -> setForDelivery(confirmation));
              }
              
              public static String placeOrder(String product) {
                  System.out.println("Thread place order: " + Thread.currentThread().getName());
                  Thread.sleep(500);
                  System.out.println("Order placed for " + product);
                  return product;
              }
              
              public static boolean sendConfirmation(String orderConfirmation) {
                  System.out.println("Thread Confirmation: " + Thread.currentThread().getName());
                  Thread.sleep(500);
                  System.out.println("Confirmation was sent for order " + orderConfirmation);
                  return Objects.equals(orderConfirmation, "Pizza");
              }
              
              public static void setForDelivery(boolean isConfirmed) {
                  System.out.println("Thread Delivery: " + Thread.currentThread().getName());
                  Thread.sleep(500);
                  if (isConfirmed){
                      System.out.println("Order is ready for delivery!");
                 }
              }
              ~~~
              

            - 输出呈现来自 methods 的 messages，并以订单被 fulfilled 时的最终 notification 结束：

            - 
              ~~~
              Waiting for Pizza...
              
              Thread place order: ForkJoinPool.commonPool-worker-1
              Order placed for Pizza
              
              Thread Confirmation: ForkJoinPool.commonPool-worker-1
              Confirmation was sent for order Pizza
              
              Thread Delivery: ForkJoinPool.commonPool-worker-1
              Order is ready for delivery!
              
              Thread Main: main
              Order is done: true
              ~~~
              

            - 在第二个例子中，假设已经下了几个 orders。你需要在它们全部 ready 时显示一条 message。我们将利用上一个例子中的 `placeOrder()` method：

            - 
              ~~~
              public static void placeAllOrders() {
                  var pizza = CompletableFuture.supplyAsync(() -> placeOrder("Pizza"));
                  var burger = CompletableFuture.supplyAsync(() -> placeOrder("Burger"));
                  var pasta = CompletableFuture.supplyAsync(() -> placeOrder("Pasta"));
              
                  var allOrders = CompletableFuture.allOf(pizza, burger, pasta);
              
                  // execute something when all "CompletableFuture" object will be completed
                  allOrders.thenRun(() -> System.out.println("All orders placed!"));
                  allOrders.join(); // get result of combined CompletableFuture
              } 
              ~~~
              

            - 结果，我们观察到每个 `CompletableFuture` 都有自己的 dedicated thread，并且它们可能以不同的 sequence 结束。然而，最终的 message 只有在所有 `CompletableFuture` objects 都结束之后才会显示。

            - 
              ~~~
              Thread place order: ForkJoinPool.commonPool-worker-2
              Order placed for Burger
              
              Thread place order: ForkJoinPool.commonPool-worker-3
              Order placed for Pasta
              
              Thread place order: ForkJoinPool.commonPool-worker-1
              Order placed for Pizza
              
              All orders placed!
              ~~~
              

          - Conclusion

            - `CompletableFuture` class 提供了一个强大的 tool，用于在 Java 中管理 asynchronous programming。
              它超越了 `Future` class 的 limitations，并为各种 operations 提供了一个 versatile API，例如：

              - 使用 `thenApply`、`thenAccept`、`thenCompose` 等 methods 创建一个 pipeline 来 chain operations。

              - 使用 `allOf` 组合来自不同 futures 的 results。

              - 使用 `exceptionally` 和 `handle` 处理 errors。

            - 通过掌握 `CompletableFuture`，你可以通过优化应用程序 resources 的 utilization 来显著提升 performance。
