# Reactive programming concepts

## Computer science

### Programming languages

#### Java

##### Code organization

###### Reactive programming concepts

      - 现代 applications 在 performance 和 response rate 方面正变得越来越 demanding。为了响应新的 requirements，unusual paradigms 正变得 helpful。在本 topic 中，我们将讨论最重要的 paradigms 之一：**[reactive programming](https://hyperskill.org/learn/step/0)**。

      - 什么是 reactive programming

        - Reactive programming 是一种基于处理 [events](https://hyperskill.org/learn/step/0) 这一理念的 paradigm。所谓 event，我们指的是系统中实时发生的事情。它可以是 air temperature、bank account balance updates、email messages、mobile phones 上的 notifications、用户点击 website、HTTP requests 等等。一串 events 构成一个 data stream。Reactive programming 允许 observing data streams，并在一个 value is emitted 时 reacting。

        - 为了对 changes 做出 react，programmer 声明如何处理 incoming events。这段 code 将在稍后、一旦一个 event is emitted 时被执行。这样的 code 也被称为 **asynchronous**。

        - 让我们考虑几个 reactive programming 有用的情形。

      - 传统的 approach

        - 让我们考虑一个由 2 个 components 通过 HTTP protocol 通信的 web application。处理 requests 的传统 approach 假定为每个 incoming request 保留一个 thread。例如，web server 有一个专门的 thread pool 来处理 HTTP requests。一旦一个 request 到来，就从 thread pool 中取出一个 available thread 来处理该 request，并一直使用到该 request 的 completion。

        - 设想 Component A 从用户那里收到一个 request，处理它，并向 Component B 发送另一个 request。该 component 的 thread 被 blocked，并等待 Component B 完成该 request。此外，这个 thread 不能被其他 requests 复用——在这段等待时间内它纯粹是无用的。

        - ![](../../media/b6ab6f40fa2beadef27c87f86b3677fb3efe3d3a7540e20b1378a21387e80790.png)

        - 请求另一个 component 并不是 thread 处于 **idle** 的唯一例子。一个 thread 可能向 database 发起 request，或者只是被 I/O operations 或 heavy calculations 所 blocked。传统 approach 还有另一个 limitation。如果 request rate 很高，就需要大量的 threads。否则，incoming requests 的 queue 只会不断增长。这意味着 Java process 将消耗大量 memory。

      - Reactive 解决方案

        - 有一种方法可以避免与 thread blocking 相关的 overheads：reactive programming。它依赖 asynchronous logic，在可能的情况下提供 non-blocking interactions。Non-blocking operations 也被称为 **asynchronous operations**。

        - 让我们回到前面的例子，展示在 reactive programming approach 的情况下它会是什么样子。Component A 向 Component B 发送一个 asynchronous request。这意味着 Component B 会立即响应，但不会返回该 operation 的 result。也就是说，Component A 的 thread 不会被 blocked，并且在 Component B 处理该 request 期间可以被复用。一旦 Component B 完成该 request，它就把 operation result 发送回 Component A。

        - ![](../../media/2420346d28a9cd8fc7a7f5c3d4bb74528fba9e78ba88470d423d17d5f36db665.png)

        - 在这种情况下，就 reactive programming 而言，一个 data stream 只有一个 event。Component A observes 这个 data stream，并有一些逻辑来处理该 event。一旦 Component B 完成它的部分，它就把该 event pushes 到 data stream。最后，Component A 收到关于该 event 的 notification，并异步地完成处理。

      - Publisher-subscriber pattern

        - 让我们看另一个情形，其中 reactive programming 使 application 的 architecture 更清晰、更有效。假设有一个 weather station，每 5 分钟检查一次 air temperature。该 station 向 external clients 暴露 API，以向公众提供 measurements 的 results。它可以是一个显示当前 weather 的 website。这样的 website 有一个特定的 thread，每 5 分钟请求一次 API。这是传统的方式：

        - ![](../../media/de8296a32745fe644ba5665dff757a39fee7771994536d6c84a3377752dc8ebe.png)

        - 
           在 reactive programming approach 中，每个 client subscribes 到 air temperature 的 changes。一旦该 value 被 changed，clients 就会收到关于它的 notification。这有助于避免每 5 分钟打扰 weather station，即使 temperature 仍然相同。与此同时，在 air temperature 发生变化时，clients 会得到更新。这样的 pattern 在有许多 clients 的情况下尤其有价值。同一个 subscriber 也可以 subscribes 到许多 publishers。

        - ![](../../media/18b1306ffb7cf76c900a9c38fdb0e0ff789a276fc4344bc1b5f9c233a6c30846.png)

      - Reactive streams 标准化

        - Java 中有几个 libraries 实现了 reactive programming paradigm。最流行的有 [RxJava](https://github.com/ReactiveX/RxJava)、[Project Reactor](https://github.com/reactor/reactor-core)，以及 Java 9 中引入的 Java standard API。尽管这些 libraries 由不同的作者创建，它们有很多共同之处。此外，它们都遵循 [reactive streams initiative](https://github.com/reactive-streams/reactive-streams-jvm)，该 initiative 试图通过引入 API 来标准化 reactive programming paradigm 的实现。

        - Reactive streams initiative 声明了 3 个 basic interfaces：`Publisher`、`Subscriber` 和 `Subscription`。让我们基于 weather station 的例子来看它们。为了保持 tuned，`Subscriber` 通过调用其 `subscribe` method 来 subscribes 到 `Publisher`。为了管理 data streams，`Subscriber` 使用 `Subscription`，这使得 suspend 或 request data 成为可能。一旦不再需要 data，该 subscription 就可以被 canceled。

        - ![](../../media/48f906c738d2d9ed7d8b86adbfb2b50f0aaa8dfb59fab0ea2663131eb64683a6.png)

        - `Subscriber` 有 4 个 methods。`onSubscribe` 定制一个在 subscription 到 publisher 之后被调用的 method。也许最流行的 method 是 `onNext`。它在每个 incoming event 上被 triggered，并用于处理它。在我们的例子中，client 取一个 incoming value，并更新其 website 上的 air temperature。`onError` method 用于处理 errors。如果 `Publisher` 由于某种原因无法提供正确的 value，它可能引发一个 error。一旦 data stream handling 完成，`onComplete` method 就被 invoked。

        - ![](../../media/7fad73451e66b2d66102e0b279042d4647741d62baeb067fafc0ab126866a793.png)

      - Conclusion

        - Reactive programming 是一种基于 data streams 的 paradigm。随着对现代 [software applications](https://hyperskill.org/learn/step/0) 的需求不断增长，它正变得越来越流行。在许多情况下，它有助于 save resources，并使 architecture 更清晰。在 Java 中有许多 reactive programming 的 implementations。最流行的是 RxJava 和 Project Reactor。它们都基于 Reactive streams 提供的 API —— 一项 implementation standardization 的 initiative。它有 3 个 basic interfaces：`Publisher`、`Subscriber` 和 `Subscription`。
