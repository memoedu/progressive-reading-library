# Happens-before

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Synchronization

###### Happens-before

          - Current-day servers 和 desktop computers 都配备了 multicore CPUs。这些 processors 促进了 application programming 中的 concurrency，这推动了 multithreading，从而在我们的 applications 中实现更高的 efficiency 和 productivity。Single-core CPUs 也采用 multithreading，例如在支持 multiuser access 时。这种 access 需要使用 **concurrency** —— 两个 tasks 在重叠的时间段内推进。与各自带有自己一套 data 的 processes 不同，threads 在彼此之间共享 data，由于 threads 需要更少的 overhead management，从而为 program 提供 efficiency。在 threads 之间共享 variables 且不需要它们之间的 external communication，使 multi-threaded applications 更容易。

          - 随着这一进步，我们现在必须考虑各种制造商提供的不同种类的 computer CPU architectures。这些可能在 register、memory 和 caching schemes 上有所不同，这随后由于对 application data 可能的 nonstandard access 而成为 language developers 的一个问题。虽然对 single-threaded applications 来说不是大问题，但对 multithreading programs 来说却成为一个主要关切。当 variables 和 objects 被一个 thread 修改并被其他 threads 访问时，问题就出现了。由于上述 architecture 的原因，data values 的 consistency 可能不处于稳定状态 —— 一个 thread 看到 variables 的方式可能与另一个 thread 看到的有所不同。同样，一个 object 的 state 对其他 threads 来说可能显得不同。本主题将解释 Java language 为处理这一重要问题而强制执行的一套 rules。这些 rules 统称为 **happens-before**。

          - Shared data 未被 synchronized

            - Synchronization 不会自动发生。这有各种原因。一个 memory model 控制不同 threads 看到 program 的 variables 的条件。memory models 有不同的层级。具有最低保证的 memory model 是 JVM 运行其上的 processor architecture。这个 model 位于 stack 的底部，并将提供 thread safety 的责任移交给 operating system、compiler 和 JRE。这个 memory model 明确地为更高层的组件提供 special instructions，以增强 multithreading activities 所需的 shared memory guarantees。这些由 hardware memory model 提供的 special instructions 被称为 memory barriers，并将被 **Java Memory Model** —— **JMM** 所采用。JMM 与 processor architecture memory model 协同工作，并保证 memory [variable](https://hyperskill.org/learn/step/29027) visibility。**The Java Virtual Machine** —— **JVM** —— 负责处理 JMM 与 hardware architecture 之间的任何差异。这是通过使用前面提到的 memory barriers 来完成的。将这一切结合起来，一方面，我们需要 hardware 拥有最大自由度以尽可能高效，另一方面，JVM 必须在任意数量的 processor architectures 上运行。

            - 至此，我们有了一个精心编排的 scheme，试图在 multithreaded shared data 中操纵 variables 和 code objects，期望获得 program code 所规定的 sequential order。这也使该 language 能够履行其 platform independence 和 portability 的承诺。到目前为止，这些 memory models 并未提供编写 concurrent multithreading programs 所需的 sequential consistency。在本主题的这一点上，多个 threads 的 synchronization 不可能实现的主要原因可以归结为一个术语，称为 reordering。**Reordering** 是一组导致 multithreaded programs 中不正确结果的 reasons。属于这一类别的事件有 delayed operations、out-of-order operations 和 race conditions。JMM 也有可能允许 reordering issues，因为它并非设计用来捕获所有 synchronization requirements。Reordering 发生在不同的 memory model 层级，并且是意外 program behavior 的原因。Compilers 和 runtime engines 也可以执行 reordering 以优化 program code。这些 actions 可能迫使 JMM 不遵守其 visibility guarantees。为了克服我们迄今遇到的所有这些缺点，让我们阐明所有这些 multithreading issues 的解决方案。关键在于 **synchronization** 的概念。

            - Synchronization 阻止妨碍 JMM visibility guarantees 的 reordering operations。**action** 这一术语用于描述 JMM 在 threads 内所做的。JMM actions 包括 variable read 和 write、monitor locks 和 unlock，以及 thread start 和 join operations。由于我们使用的是 procedural language，我们的 code instructions 必须按顺序运行。为了维护其保证，在 JMM 内定义了 partial ordering。例如，如果我们有 actions A1、A2、A3 和 A4，一个 partial ordering 是 A1 happens-before A2，然后 A2 happens-before A3。Action A4 不在该 ordering 中，可能在此之前或之后发生，因为它未被选为 critical，且其顺序不影响其他 operations。这种 partial ordering 被称为 **happens-before**。你可以把 happens-before 看作由 JMM 定义的一组 rules，必须应用这些 rules 才能实现正确 synchronized 的 program。Program order 是第一条在单个 thread 内强制顺序的 happens-before rule。例如，Thread T1 可能正在执行 actions A1 和 A2。可以保证 T1 运行 A1 和 A2，就如同它们按 program order 执行一样。这个例子在单个 thread 中执行，该 thread 可能经历 reordering，与多个 threads 时发生的情况相同。program order rule 保证每个 action happens-before 单个 thread 或多个 threads 上的所有后续 actions。

          - Volatile keyword

            - 各种 language mechanisms 都采用 happens-before。其中之一是使用关键字 `volatile`。`volatile` 保证多个 threads 对 field 的一致访问，其唯一保证是 visibility。声明为 volatile 的 shared variable 只能与 assignment operation 一起使用。这使得该 mechanism 成为较弱的 synchronization tool，因为它不使用任何 locks。对 volatile variable 的 access 保证按 program order 执行。关于 field 的 `volatile` 的 rule 是：一次 write happens-before 每一次后续的 read。

            - 还有其他方式提供 happens-before。但首先，让我们看一个通过使用 `volatile` 关键字展现 [sequential](https://hyperskill.org/learn/step/8419) consistency 的示例 program。让我们看一个 single-pump gas station。pump 为向 customer 分配的每一 gallon 更新 tank。pump 和 tank 在单独的 threads 中运行，volatile variable `tankFuel` 在 main thread 中运行。如果我们如下所示移除 `volatile` 关键字，我们就不再拥有 visibility guarantee。

            - 
              ~~~
              public class GasStation {
                
                   public static int tankFuel = 10; // volatile keyword is required
              
                   public static void main(String[] args) {
              
                   }
              }
              ~~~
              

            - variable `tankFuel` 正是需要使用 `volatile` 关键字的地方，以解决 visibility issue。现在我们有了由 `volatile` 关键字的 happens-before rule 的承诺所保证的 visibility guarantee。

            - 
              ~~~
              1    public class GasStation {
              2    
              3        public static volatile int tankFuel = 10;  // working program due to volatile
              4        //public static int tankFuel = 10;         // broken program due to no volatile
              5    
              6        public static void main(String[] args) {
              7    
              8            new GasTank().start();
              9            new GasPump().start();
              10       }
              11   }
              ~~~
              

            - 在 class `GasTank` 中，修改由以下内容执行：

            - 
              ~~~
              GasStation.tankFuel--;
              ~~~
              

            - 运行 class `GasTank` 的 thread 是唯一对 variable `tankFuel` 进行修改的 thread。

            - 
              ~~~
              1    public class GasTank extends Thread {
              2    
              3        @Override
              4        public void run() {
              5    
              6            while (GasStation.tankFuel > 0) {
              7                System.out.println("Tank available fuel: " + GasStation.tankFuel);
              8                GasStation.tankFuel--;
              9    
              10               try {
              11                   Thread.sleep(10);
              12               }
              13               catch (InterruptedException e) {
              14                   e.printStackTrace();
              15               }
              16           }
              17       }
              18   }
              ~~~
              

            - 下面的 class `GasPump` 仅对 volatile `tankFuel` variable 执行 reads。它将始终反映最新的 value。

            - 
              ~~~
              1    public class GasPump extends Thread {
              2    
              3        @Override
              4        public void run() {
              5            int fuel = GasStation.tankFuel;
              6            while (fuel > 0) {
              7                if (fuel != GasStation.tankFuel) {
              8                    System.out.println("Pump available fuel: "
              9                                        + GasStation.tankFuel);
              10                   fuel = GasStation.tankFuel;
              11               }
              12           }
              13       }
              14   }
              ~~~
              

            - 下图表示 variable `tankFuel` 如何被安全地 write 并随后 read。随着 program 运行，`tankFuel` 将正确反映其修改后的 value。

            - ![](../../media/ea0f1926f9c274d294f7c002bf9a2c1d29f8d9c58adbdd76a02a972fa02a4a7b.png)

            - 这个 single-pump gas station 得益于使用 `volatile` 关键字，因为其 synchronization requirements 较低（修改单个 variable）。由 JMM 定义的 partial ordering 或 happens-before rule 被 [volatile keyword](https://hyperskill.org/learn/step/29027) 所使用。实际上，这守护了 read/write actions，从而保护了 `tankFuel` variable 免受 corruption。

            - ![](../../media/360863619fc97e6990c8cd1a17ca1587ba5bb92b1e2cceacdf2113a147fdfdea.png)

          - Synchronized keyword

            - Java 的 keyword `synchronized` 是该语言的另一种 mechanism，它提供对 object methods 的 exclusive locking。每个 Java object 都有一个 [intrinsic lock](https://hyperskill.org/learn/step/29027)，当使用 `synchronized` keyword 时，它 protects 一个 method。这防止了多个 threads 以不正确的顺序对 mutable variables 进行 changes。通过使用这个 synchronization mechanism，我们正在运用 happens-before。这反过来为程序提供了在 concurrent programs 中进行准确的 sequential operations 所需的 order。仅仅通过使用这个 synchronization mechanism，我们就获得了编写一段 program code 时所期望的对 program variables 和 objects 的 safety。`synchronized` guarantees 了 **visibility** 和 **atomicity** 两者。

            - 下一个 example 转向一个更复杂的 mechanism，以保证一个 correctly synchronized program。让我们引入一个与之前探讨的简单 single-pump 相比的新 gas station。这个 gas station 将配备多个 pumps，每个都在单独的 threads 中运行，从而造成一种 variable modifications 会来自不止一个 thread 的情况。现在有必要找到一个更好的 synchronization solution。在下面的 program 中，`synchronized` keyword 将是我们的选择。

            - 如你所见，每个 pump 都将访问整个 gas station 的单个 tank。只有两个 pumps 是 active 的，但可以添加更多。

            - 
              ~~~
              1    public class GasStation {
              2    
              3        public static void main(String[] args) {
              4    
              5            Tank tank = new Tank(100);
              6            Pump pump1 = new Pump(tank);
              7            Pump pump2 = new Pump(tank);
              8    
              9            Runnable fillup1 = () -> pump1.pumpFuel(10);
              10           Runnable fillup2 = () -> pump2.pumpFuel(10);
              11   
              12           new Thread(fillup1,"car").start();
              13           new Thread(fillup2, "truck").start();
              14       }
              15   }
              ~~~
              

            - 与我们之前使用的 `volatile` keyword 不同，这个 program 使用 `synchronized` keyword 来 protect 对 method `setFuel()` 的使用。这个 method 修改 class `Tank` 中的 variable `fuel`。`synchronized` keyword 将运用两条 happens-before rules 来履行其职责：program order 和 monitor lock。任何时候都只有一个 thread 能访问 shared resources。

            - 
              ~~~
              1    public class Tank {
              2    
              3        private int fuel;
              4    
              5        public Tank(int fuel) {
              6            this.fuel = fuel;
              7            System.out.printf("Fuel remaining %d\n",this.fuel);
              8        }
              9    
              10       public synchronized void setFuel() {
              11           String name = Thread.currentThread().getName();
              12   
              13           try {
              14               Thread.sleep(10);
              15           } catch (InterruptedException e) {
              16               throw new RuntimeException(e);
              17           }
              18   
              19           this.fuel--;
              20           System.out.printf("Filling up %5s, fuel remaining: %1d\n",
              21                                                   name, this.fuel);
              22       }
              23   }
              
              ~~~
              

            - 在 `Pump` class 中，method `pumpFuel()` 调用 [synchronized method](https://hyperskill.org/learn/step/29027) `tank.SetFuel`。任何调用这个 method 的 gas station pump 都将被迫遵守 `synchronized` keyword 所运用的 happens-before rules。

            - 
              ~~~
              1    public class Pump {
              2    
              3        private final Tank tank;
              4        
              5        public Pump(Tank tank) {
              6            this.tank = tank;
              7        }
              8    
              9        public void pumpFuel(long fuel) {
              10           while (fuel > 0) {
              11               tank.setFuel();
              12               fuel--;
              13           }
              14       }
              15   }  
              ~~~
              

            - 下面的 diagram 表示 Gas Station 的 time frame，不同的 pumps 轮流更新 tank fuel variable。这些 threads 参与 mutual exclusion，因为每个 thread 轮流访问 synchronized method `setFuel`。

            - ![](../../media/8999c7e6b17ca80faf243a179cab1a5b36f52029ab3b774a34dfceb263a63c74.png)

          - Monitors

            - Java 中的 monitor 是该语言所使用的 synchronization scheme 的一部分。它是术语 **intrinsic lock** 的同义词。Monitors 对每个 object 都可用，因为它们内置于每个 object 中。Monitors 强制对 object 的 state 和 visibility 进行 exclusive access。**monitor-lock** rule 阐明了 object 上的 lock、unlock 和 subsequent lock 之间的 happens-before relationship。对先前 monitor 的 unlock happens-before 对同一 monitor 的每个 subsequent lock。一个 thread 可以 lock 或 unlock 一个 objects monitor。

          - Object initialization

            - [Object initialization](https://hyperskill.org/learn/step/29027) 也需要有一个 happens-before relationship 来保护它们免受 object inconsistencies 的影响。当一个 thread 内对一个刚创建的 object 进行 reference 时，术语 **publishing** 描述的是使这个 reference 对其他 threads 可见的行为。这个 object 现在可以通过其 reference variable 使用。Objects 只有在完全 constructed 时才能被 published。这将确保一个稳定的 object。新 object 包含可能被写入的 fields，而 JMM 提供的 happens-before guarantees 被用来提供 safe publication，防止新 object 中出现 stale fields。此外，happens-before guarantees 允许 reference variable assignment 具有正确的 value。由于 reordering 始终是一种可能，只有在执行了适当的 synchronization 时才有 guarantees。

          - Thread start and join

            - 当你启动一个 Java program 时，main thread 是第一个自动运行的。在这个 main thread 内，我们可以创建额外的 "child" threads。一旦其 task 完成，新创建的 thread 将 terminate，随后 main thread 将 finish。这是一个关于 multi-threading program 中所发生情况的非常简单的 example，通常会发生更复杂的 scenarios。

            - 启动一个 thread 需要使用 `Thread` class。`Thread` class 有几个 methods 来管理在 program 生命周期中任何时候运行的所有已创建的 threads。创建一个新 thread 是通过使用 `start` method 创建一个新 thread object 来完成的。通过在一个 statement 中调用 `start`，我们在调用的 [statement](https://hyperskill.org/learn/step/29027) 及其所有先前的 statements 与新 thread 执行的每个 statement 之间有一个 happens-before relationship。在包含 `start` 的 statement 之前对 variables 所做的任何 changes 都将对新 thread 中的所有 statements 可见。当新 thread 完成其 task 后，通常会调用 `Thread` class 的 method join，并发生返回到 main thread。在调用 `join` 之后，该 thread 停止其 execution。现已终止的 thread 先前执行的所有 statements 与随后将在 main thread 中执行的任何 statements 之间有一个 happens-before relationship。

          - Conclusion

            - 不同的 CPUs 具有针对 performance 优化的非标准 memory models。这种对 performance 的关注使 program code 面临产生不正确 results 的风险。Reordering 是用来归组由于不正确的 program order 而损害 program execution 的主要原因的术语。语言中提供并内置了 synchronization mechanisms 来弥补这些不太清晰的陷阱。JMM 定义了一组称为 happens-before 的 rules，以解决 multi-threaded applications 中遇到的问题。每当可能出现 multithreaded synchronization 问题时，都必须应用这些 rules。这种考虑将产生可靠的 results，保证 program 所需的 accuracy。
