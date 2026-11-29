# Initialization blocks

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Classes and objects

###### Classes and members

###### Initialization blocks

            - Static initialization block

              - 一个 **static initialization block** 是 enclosed 在 braces `{}` 中、并且前面有 `static` keyword 的 code block：

              - 
                ~~~
                static {
                    // code
                }
                ~~~
                

              - 它用于 initialize **[static fields](https://hyperskill.org/learn/step/3533)** 和 **constants**，就像 constructors 帮助 initialize [instance fields](https://hyperskill.org/learn/step/3533) 一样。我们可以在一个 [static methods](https://hyperskill.org/learn/step/3533) 中 create objects 并 invoke [static block](https://hyperskill.org/learn/step/3533)。

              - 这里有一个 example。

              - 
                ~~~
                import java.util.Date;
                
                public class StaticInitBlockExample {
                
                    private static String stringField;
                    private static Date dateField;
                
                    private static final String A_STRING_CONSTANT;
                
                    static {
                        stringField = getEmptyString();
                        dateField = new Date();
                        A_STRING_CONSTANT = "unknown";
                    }
                
                    private static String getEmptyString() {
                        return "empty";
                    }
                }
                
                ~~~
                

              - 一个 class 可以有多个 static blocks，它们会按照在 source code 中出现的顺序被 executed。在第一个 block 中 initialized 的 values 会被后面的 blocks overwritten。

              - 但问题是，哪一个更早 performed —— 对 static fields 的 direct assignment 还是 static block？

              - 看下面的 example。

              - 
                ~~~
                public class StaticInitOrderExample {
                
                    static int field = 30; // the first assignment
                
                    static {
                        field = 50; // the second assignment
                    }
                }
                ~~~
                

              - 首先，对 static field 的 direct assignment 被 performed。之后，static block 被 executed。如果你 print `field` 的 value，它会等于 50。

              - **Note,** it's impossible to access instance fields and methods in a **static block**.

              - 一个 static initialization block 对整个 class 只 executed 一次，而不是对 class 的每个 instance 都 executed。

            - Instance initialization block

              - 还有一个 **[instance initialization block](https://hyperskill.org/learn/step/3533)**。它用于 initialize instance data members。每当 class 的一个 object 被 created 时，它都会 run。一个 instance initialization block 是 enclosed 在 braces `{}` 中的 code。

              - 
                ~~~
                class InstanceInitBlockExample {
                
                    private int field;
                
                    {
                        field = 40;
                    }
                }
                ~~~
                

              - 当然，我们也可以直接给 fields assign values：

              - 
                ~~~
                private int field = 40;
                ~~~
                

              - 但如果我们需要在一个 constructor 被 invoked 之前 perform 更复杂的 logic，写一个 instance initialization block 会很方便。例如，当我们需要 fill 一个 array 时，instance initialization block 很有用：

              - 
                ~~~
                class ArrayInitExample {
                
                    private int[] array;
                
                    { 
                        System.out.println("Before the constructor");
                
                        array = new int[10];
                        for (int i = 0; i < array.length; i++) {
                            array[i] = i * i;
                        } 
                    }
                    
                    public void print() {
                        for (int num : array) {
                            System.out.printf("%d ", num);
                        }
                    }
                }
                ~~~
                

              - **instance initialization block** 会在 class 的任何 constructor 之前被 executed（但在 superclass constructors 之后）。java compiler 会把这个 block 作为 constructor 中的第一条 [statement](https://hyperskill.org/learn/step/3533) 来 invoked，位于其他 statements 之前。

              - 这个 class 的所有 instances 都会在 creation 期间被 initialized。这里有一个 example：

              - 
                ~~~
                public class UsingArrayExample {
                    public static void main(String args[]) {
                        ArrayInitExample obj = new ArrayInitExample();
                        obj.print();
                    }
                }
                ~~~
                

              - 这段 code 输出：

              - 
                ~~~
                Before the constructor
                0 1 4 9 16 25 36 49 64 81 
                ~~~
                

              - 你可以写任意多个 initialization blocks。它们会按照在你的 code 中出现的顺序被 performed。

              - **Note,** static class members can be accessed in an **instance initialization block**.
