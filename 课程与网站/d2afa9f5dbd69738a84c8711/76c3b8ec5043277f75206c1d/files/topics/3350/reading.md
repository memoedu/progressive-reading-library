# Reentrant lock

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### Reentrant lock

          - 在 concurrent programming 的领域中，多个 threads 同时 execute，synchronize 对 shared resources 的 access 对于确保 data integrity 和防止 race conditions 是至关重要的。Java 为此提供了强大的工具，例如 `ReentrantLock` 和 `ReentrantReadWriteLock`。

          - Main concept

            - 在 concurrent programming 中，`ReentrantLock` 作为 synchronization 的强大工具。超越了传统 `synchronized` keyword 的能力，`ReentrantLock` 提供了一种健壮的机制来控制对 shared resources 的 access。

            - 其效用的核心是 "reentrancy" 这一特性，它允许一个 thread 多次 acquire 同一个 lock。这一特性支持安全的 nested synchronization，并有助于规避 deadlocks，从而增强代码的灵活性。显式的 lock acquisition 和 release 提供了 fine-grained synchronization，允许 threads 在 shared resource 的不同部分上并发 operate，同时保持顺序和完整性。

            - 
              ~~~
              ReentrantLock reentrantLock = new ReentrantLock();
              ~~~
              

            - 虽然 `ReentrantLock` 在提供对 critical sections 的 exclusive access 方面表现出色，但 `ReentrantReadWriteLock` 将 synchronization 推进了一步。它认识到并非所有 thread 交互都需要相同程度的 exclusivity。通过实现 `ReadWriteLock` interface，`ReentrantReadWriteLock` 允许多个 threads 并发 read 一个 shared resource，同时在任何给定时刻只允许一个 thread write 该 resource。这个 lock 对于在 reader threads 多于 writer threads 的情况下提高 concurrency 和 performance 特别有用。此外，你还可以选择使用 `ReentrantLock` 来满足其他 synchronization 需求。

            - 
              ~~~
              ReentrantReadWriteLock reentrantReadWriteLock = new ReentrantReadWriteLock();
              ~~~
              

            - 将 locks 划分为 read locks 和 write locks 是 multithreaded programming 中的一个重要概念，尤其是在处理被频繁 read 但很少 update 的数据时。考虑这样一种情况：你有一个充当 cache 的 data structure。如果你通过 `synchronized` keyword 使用 full synchronization，那么在任何时刻只有一个 thread 能够 read 或 write 数据。这可能导致显著的延迟，尤其是当你有许多频繁 read 数据的 threads 时。

            - 现在让我们考虑同样的情况，但使用 `ReentrantReadWriteLock`。在这种情况下，如果一个 thread 想要 write 数据，它会 acquire write lock。在此期间，没有其他 thread 能够 read 或 write 数据。然而，如果一个 thread 想要 read 数据，它会 acquire read lock。如果另一个 thread 也想要 read 数据，它同样可以 acquire read lock，即使该 lock 已被另一个 thread 持有。这允许多个 threads 同时 read 数据，在 read operations 远比 write operations 频繁的场景中极大地提高 performance。

          - Fair 或 non-fair threads

            - `ReentrantLock` class 提供了一个带有单个 boolean parameter 的 constructor，通常称为 "fair flag"。这个 flag 决定该 lock 应以 fair 还是 non-fair mode 运行。

              - `fair=true`：当你用这个 flag 设为 `true` 来 instantiate 一个 `ReentrantLock` constructor 时，该 lock 以 fair mode 运行。在这种 mode 下，当多个 threads 等待 acquire 该 lock 时，它们按照请求的顺序被授予 access。Fair mode 在你希望确保 threads 不会经历无限期等待、并以 first-come, first-served 的方式获得 acquire 该 lock 的机会的场景中很有用。

              - `fair=false(default)`：当你创建一个 fair flag 设为 `false` 的 `ReentrantLock` 时，该 lock 以 non-fair mode 运行。在这种 mode 下，thread access 没有保证的顺序；threads 被允许以更任意的方式 acquire 该 lock。这可能导致某些 threads 经历更长的等待或被不成比例地偏向。与 fair mode 相比，non-fair mode 可以提供更好的 performance 和 throughput，但它可能导致 thread scheduling 的可预测性和公平性降低。

            - 
              ~~~
              import java.util.concurrent.locks.ReentrantLock;
              
              public class FairnessExample {
                  public static void main(String[] args) {
                      ReentrantLock fairLock = new ReentrantLock(true); // Creating a fair lock
                      ReentrantLock nonFairLock = new ReentrantLock(); // Creating a non-fair lock
              
                      ReentrantReadWriteLock reentrantReadWriteLock = new ReentrantReadWriteLock(true);
                      ReentrantReadWriteLock reentrantReadWriteLock = new ReentrantReadWriteLock();
                  }
              }
              ~~~
              

          - Class 的 methods

            - `ReentrantLock` class 提供了用于 acquire 该 lock 以及在不 blocking 的情况下 attempt 去 acquire 该 lock 的 methods。

              - `lock()`：Acquires 该 lock，如果该 lock 不可用则 blocking 当前 thread。这个方法应在 `try` block 内使用，以确保在 `finally` block 中正确 unlocking。

              - `tryLock()`：在不 blocking 的情况下 attempts 去 acquire 该 lock。如果成功 acquire 了该 lock 则返回 `true`，否则返回 `false`。当你希望尝试 acquire 一个 lock 并在该 lock 不能立即获得时继续执行替代操作时，这很有用。

              - `unlock()`：Releases 之前由某个 thread 使用 `lock()` method acquire 的该 lock。

              - `getHoldCount()`：Queries 当前 thread 对该 lock 的 holds 数量。对于每一个未被 `unlock()` action 平衡的 `lock()` 或 `lockInterruptibly()` action，thread 对该 lock 都有一个 hold

              - `getQueueLength()`：Returns 等待 acquire 该 lock 的 threads 数量。

            - 使用 locks 时的一个推荐做法是将 `lock()` call 包含在 `try` block 中，并将 `unlock()` call 包含在相应的 `finally` block 中。这确保该 lock 总是被 release，即使 critical section 内发生 exception。`finally` block 中的 `unlock()` call 确保正确的 resource management 并防止 deadlocks。

            - 
              ~~~
              ReentrantLock lock = new ReentrantLock();
              lock.lock();  // Acquire the lock (within a try block)
              try {
                  // Critical section
              } finally {
                  lock.unlock();  // Release the lock (within a finally block)
              }
              ~~~
              

            - 你也可以使用 `tryLock()` 来 attempt 去 acquire 一个 lock 而不 blocking 当前 thread：

            - 
              ~~~
              if (lock.tryLock()) {
                  try {
                      // Critical section
                  } finally {
                      lock.unlock();
                  }
              } else {
                  // Handle alternative action if lock is not available
              }
              ~~~
              

            - `ReentrantReadWriteLock` offers 与 `ReentrantLock` 相同的方法，但也包含额外的方法：

              - `readLock()`：充当一种特殊的通行证，允许多个 threads 同时 read 一个 shared resource。当一个 thread 持有 `readLock` 时，它表明自己只是在 reading 而并未 modifying 该 resource。

              - `writeLock()`：专用于 exclusive 用途。它类似于被授予 author 的角色，author 可以 add、modify 或 rewrite 一本书的内容。同一时间只允许一个 thread 持有 `writeLock`。

              - `getReadLockCount()`：返回当前持有的 read locks 数量。这不仅包括已 acquire read lock 的 threads 数量，还包括这些 acquisitions 的总数。单个 thread 可以多次 acquire read lock，且每次 acquisition 都会被计数。

              - `getWriteHoldCount()`：查询当前 thread 在此 lock 上的 reentrant write holds 数量。对于每个未被 unlock action 匹配的 lock action，writer thread 都会在该 lock 上持有一个 hold。

            - 
              ~~~
              ReentrantReadWriteLock rwLock = new ReentrantReadWriteLock();
              ReentrantLock readLock = rwLock.readLock();
              ReentrantLock writeLock = rwLock.writeLock();
              ~~~
              

            - 如果一个 thread 已 acquire `writeLock`，那么在该 `writeLock` 被 released 之前，其他任何 thread 都无法 acquire 它或 `readLock`。这是因为同一时间只允许一个 thread 持有 `writeLock`。

            - 另一方面，如果一个 thread 已 acquire `readLock`，其他 threads 仍然可以 acquire `readLock`，即使它正被第一个 thread 持有。然而，在所有 `readLock` 的实例都被 released 之前，任何 thread 都无法 acquire `writeLock`。这使得多个 threads 能够同时 read 数据，同时确保 writes 是 exclusive 的。

          - 用法示例

            - 我们将展示一个示例，演示 `ReentrantLock` 和 `ReentrantReadWriteLock` 中 lock reentrancy 的概念。在实践中，应谨慎使用 recursive locking，以避免代码中出现潜在的 deadlocks 或不必要的复杂性。

            - 
              ~~~
              public class RecursiveLockExample {
                  private static final Lock lock = new ReentrantLock();
              
                  public static void main(String[] args) {
                      recursiveMethod(5);
                  }
              
                  private static void recursiveMethod(int count) {
                      lock.lock();
                      try {
                          if (count > 0) {
                              System.out.println("Count: " + count);
                              recursiveMethod(count - 1); // Recursive call
                          }
                      } finally {
                          lock.unlock();
                      }
                  }
              }
              ~~~
              

            - 在这个示例中，`recursiveMethod` 在执行其操作之前 acquire 该 lock，然后在 `finally` 块中 release 该 lock。该方法在持有 lock 的同时递归地调用自身。

            - 接下来，我们将展示一个涉及 `ReentrantReadWriteLock` 的示例：

            - 
              ~~~
              import java.util.concurrent.locks.ReentrantReadWriteLock;
              
              public class Cache {
                  private Map<String, String> cache = new HashMap<>();
                  private ReentrantReadWriteLock lock = new ReentrantReadWriteLock();
              
                  public String readFromCache(String key) {
                      lock.readLock().lock();
                      try {
                          return cache.get(key);
                      } finally {
                          lock.readLock().unlock();
                      }
                  }
              
                  public void writeToCache(String key, String value) {
                      lock.writeLock().lock();
                      try {
                          cache.put(key, value);
                      } finally {
                          lock.writeLock().unlock();
                      }
                  }
              }
              ~~~
              

            - 在这个示例中，`readFromCache` 方法在访问 cache 之前 acquire read lock。这允许多个 threads 同时从 cache 中 read。`writeToCache` 方法在 modifying cache 之前 acquire write lock。这确保在 cache 被更新期间，没有其他 threads 能够 read 或 write。

          - 结论

            - `ReentrantLock` 和 `ReentrantReadWriteLock` 都提供了 "fairness" 这一宝贵特性，允许 threads 按照请求的顺序 acquire locks。这些 locks 提供了诸如 `lock`、`unlock` 和 `tryLock` 等必要方法，以确保对 shared resources 的 concurrent access 进行精确控制。此外，`ReentrantReadWriteLock` 通过引入 `readLock()` 和 `writeLock()` 方法扩展了这一功能，巧妙地满足了在 reading 与 writing 操作之间取得平衡至关重要的场景。作为维护 synchronization integrity 的最佳实践，强烈推荐使用久经考验的 try-finally 块方法，以确保 locks 被一致且负责任地 released。
