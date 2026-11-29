# Detecting annotations

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Other concepts

###### Annotations

###### Detecting annotations

            - 我们已经了解了 annotations 是什么以及它们何时被使用。你还记得其中任何一个吗？Java library 中最常用的是 `@Deprecated` 和 `@Override`，但 third-party libraries 中还有许多其他 annotations。例如，Spring library 中有很多，还有一个用于 testing Java classes 的有用 `@Test` annotation。你可以快速浏览[这个页面的 code examples](https://dzone.com/articles/key-java-annotations-to-build-full-spring-boot-res)，只是为了看看它们在实践中可能被使用的频率。现在让我们弄清楚它们实际上如何工作，以及当它们存在时会发生什么 magic。

            - `getDeclaredAnnotations` method

              - 实际上，annotations 只是 markers：它们表明某个 class、method 或 field 具有 special properties。这些 annotations 在 compiling 或 running 程序时借助 reflection 被进一步 analyzed。

              - 让我们看看下面的 class：

              - 
                ~~~
                class Item {
                    @Deprecated
                    public static final int maxItems = 100;
                    public static int inStock = 19;
                
                    private String name;
                    protected int basePrice;
                
                    public Item(String name, int basePrice) {
                        this.name = name;
                        this.basePrice = basePrice;
                    }
                
                    public String getName() {
                        return name;
                    }
                
                    public int getPrice() {
                        return (int) (basePrice * getMarkUp());
                    }
                
                    public boolean haveSuchAmount(@Deprecated int amount) {
                        return inStock >= amount;
                    }
                
                    @Deprecated
                    protected double getMarkUp() {
                        double markUp = 0.1;
                        // ... connecting to the remote server
                        return 1 + markUp;
                    }
                
                    @Override
                    public String toString() {
                        return getName() + " " + getPrice();
                    }
                }
                ~~~
                

              - 为了清晰起见，建议 deprecate 一个 method 而不是它的 parameters。

              - 它有 三个 `@Deprecated` annotations 和 一个 `@Override` annotation。让我们尝试通过使用 reflection 来 analyze 它们。

              - 为了处理 annotations，`Class`、`Method`、`Field` 和 `Constructor` classes 具有 `getDeclaredAnnotations()` method，它 returns 一个 `Annotation` objects 的 array。这个 method returns 一个 array，而不是一个 object，因为多个 annotations 可以被 applied 到单个 field 或 method。如果你点击上面的链接，那里的第一个示例会在 class 之前包含一大堆六个 annotations！

              - `Annotation` class 提供了一个有用的 method，叫做 `annotationType`，它 returns 一个表示该 annotation 的 `Class` object。如果你需要访问该 annotation 的所有 elements 或只是获取它的 name，它会很有用。

            - Code example

              - 让我们执行以下代码。这里我们遍历我们的 `Item` class 的所有 methods 和 fields 的 names，并 apply `getDeclaredAnnotations()` method 来获取它们的 annotations，并将它们打印在相应 names 旁边：

              - 
                ~~~
                Class itemClass = Item.class;
                
                for (Field field : itemClass.getDeclaredFields()) {
                    for (Annotation annotation : field.getDeclaredAnnotations()) {
                        System.out.print(annotation + " - ");
                    }
                    System.out.println(field.getName());
                }
                
                for (Method method : itemClass.getDeclaredMethods()) {
                    for (Annotation annotation : method.getDeclaredAnnotations()) {
                        System.out.print(annotation + " - ");
                    }
                    System.out.println(method.getName());
                }
                ~~~
                

              - 看看 output：

              - 
                ~~~
                @java.lang.Deprecated(forRemoval=false, since="") - maxItems
                inStock
                name
                basePrice
                toString
                getName
                @java.lang.Deprecated(forRemoval=false, since="") - getMarkUp
                getPrice
                haveSuchAmount
                ~~~
                

              - 你可以看到，尽管我们的 class 中有三个 annotations 的 instances，我们却只 output 了其中两个。`@Deprecated` 如我们所料地出现在 `maxItems` field 和 `getMarkUp` method 所在的行中。然而，由于某种原因，这里没有 `@Override toString` 行。让我们自己试着找出原因，并以此方式更多地了解 annotations 和 reflection。我们可以假设 @Override 的缺失与它的 method 有关：实际上，`toString` 不是在这个 class 中 declared 的，而是在 `Object` 中。为了检验我们的假设，让我们使用另一个 method 来获取 [class methods](https://hyperskill.org/learn/step/8112) `getMethods`。你可能还记得，它 returns 该 class 的所有 public methods，包括 inherited 的那些。

              - 
                ~~~
                for (Method method : itemClass.getMethods()) {
                    for (Annotation annotation : method.getDeclaredAnnotations()) {
                        System.out.print(annotation + " - ");
                    }
                    System.out.println(method.getName());
                }
                
                ~~~
                

              - 如果我们的 conjecture 是正确的，这一次我们将得到 `toString ` method 的 `@Override` annotation。但看看我们通过上面的 snippet 得到了什么：

              - 
                ~~~
                toString
                getName
                getPrice
                haveSuchAmount
                wait
                wait
                wait
                equals
                @jdk.internal.HotSpotIntrinsicCandidate() - hashCode
                @jdk.internal.HotSpotIntrinsicCandidate() - getClass
                @jdk.internal.HotSpotIntrinsicCandidate() - notify
                @jdk.internal.HotSpotIntrinsicCandidate() - notifyAll
                ~~~
                

              - 不过，有些地方还是不对！如你所见，我们现在得到了四个带有不熟悉 annotations 的 methods，而 `toString` method 仍然没有 annotation。我们不要关注那些包含 *jdk* 和 *internal* 这些词的，我们目前无意去那里，只是为了可信度而将它们 reproduce 出来。注意，这一次我们根本没有得到 `getMarkUp` method，因为它是 *protected*。

              - 因此我们可以得出结论，原因在于 annotation 本身的性质。确实，`@Override` annotation 是一个 compile-time annotation，在 compilation 之后不存在于 class file 中。而 `@Deprecated` 在程序的 execution 期间存在，这意味着它是一个 runtime annotation。

            - Conclusion

              - Reflection package 提供了从 source code 中 retrieve annotations 的功能。`Class`、`Field` 和 `Method` classes 具有 `getDeclaredAnnotations` method，它 returns 一个 configured runtime annotations 的 list。其他 annotations 在 runtime 不可用，因为 compiler 会 erases 它们。
