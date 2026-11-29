# Exceptions in threads

## Computer science

### Programming languages

#### Java

##### Working with data

###### Multithreading

###### Basics of threads

###### Exceptions in threads

          - 如果你的 program 的其中一个 thread throws 一个 exception，而这个 exception 没有被 invocation stack 内的任何 method caught，那么这个 thread 将被 terminated。如果这样的 exception 发生在 single-threaded program 中，整个 program 将停止，因为一旦没有更多 **non-daemon** threads 剩下，JVM 就会 terminates 正在运行的 program。

          - 这里有一个小例子：

          - 
            ~~~
            public class SingleThreadProgram {
                public static void main(String[] args) {
                    System.out.println(2 / 0);
                }
            }
            ~~~
            

          - 这个 program outputs：

          - 
            ~~~
            Exception in thread "main" java.lang.ArithmeticException: / by zero
              at org.example.multithreading.exceptions.SingleThreadProgram.main(SingleThreadProgram.java:6)
            
            Process finished with exit code 1
            ~~~
            

          - code `1` 意味着这个 process 以 error 结束。

          - 如果在我们创建的一个 new thread 内部发生 error，整个 process 不会被停止：

          - 
            ~~~
            public class ExceptionInThreadExample {
                public static void main(String[] args) throws InterruptedException {
                    Thread thread = new CustomThread();
                    thread.start();
                    thread.join(); // wait for thread with exception to terminate
                    System.out.println("I am printed!"); // this line will be printed
                }
            }
            
            class CustomThread extends Thread {
            
                @Override
                public void run() {
                    System.out.println(2 / 0);
                }
            }
            ~~~
            

          - 尽管有 uncaught exception，这个 program 仍将 successfully completed。

          - 
            ~~~
            Exception in thread "Thread-0" java.lang.ArithmeticException: / by zero  at org.example.multithreading.exceptions.CustomThread.run(ExceptionInThreadExample.java:15)
            I am printed!
            
            Process finished with exit code 0
            ~~~
            

          - code `0` 意味着这个 process successfully finished。

          - 不同 threads 中的 exceptions 是独立处理的。当这个 process 有一个存活的 non-[daemon thread](https://hyperskill.org/learn/step/4882) 时，如果发生 uncaught exception，它不会被停止。不过，良好的做法仍然是处理 threads 中的 exceptions。
