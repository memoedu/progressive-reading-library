# Method references

## Computer science

### Programming languages

#### Java

##### Code organization

###### Functional programming

###### Functions

###### Method references

          - 如你所知，[lambda expressions](https://hyperskill.org/learn/step/3620) 允许你将 code 作为 data 使用，并把它作为 method 的 arguments 传递。另一种做法是使用 [method references](https://hyperskill.org/learn/step/3620)。它们通常比对应的 lambda expressions 更具可读性。此外，method references 迫使开发者将程序分解为一组职责范围清晰的短方法。

          - 用 method references 让代码更清晰

            - 所谓 method reference，我们指的是一个通过其名称引用某个特定 method、并且可以在我们需要时随时被调用的 function。method reference 的基本语法如下：

            - 
              ~~~
              objectOrClass :: methodName
              ~~~
              

            - 其中 `objectOrClass` 可以是一个 **class name** 或某个类的 **particular instance**。

            - 下面是一个例子，我们创建对 `Integer` 类的标准 [static method](https://hyperskill.org/learn/step/3620) `max` 的引用。

            - 
              ~~~
              BiFunction<Integer, Integer, Integer> max = Integer::max;
              ~~~
              

            - 这里，`Integer::max` 是对一个 static method 的 method reference。

            - 这段代码能工作，是因为 method `int max(int a, int b)` 的定义符合类型 `BiFunction<Integer, Integer, Integer>`：它们都表示接收两个 integer arguments 并返回一个 integer value。

            - 你可能已经知道，在这种情况下 `BiFunction<Integer, Integer, Integer>` 并不是创建合适对象的唯一方式。也可以使用 `IntBinaryOperator` 以及其他一些类。我们将在其他主题中讨论它们。

            - 现在我们有了 `max` 对象，可以通过调用 `apply` method 将其作为 function 使用。让我们调用它！

            - 
              ~~~
              System.out.println(max.apply(50, 70)); // 70
              ~~~
              

            - 因此，一旦赋值给一个对象，method reference 的工作方式就与 lambda expression 相同。

            - 下面是使用 lambda expression 创建同一对象的另一种方式：

            - 
              ~~~
              BiFunction<Integer, Integer, Integer> max = (x, y) -> Integer.max(x, y);
              ~~~
              

            - 如果你只需要调用一个标准 method 而不进行其他操作，建议使用 method references 而不是 lambda expressions。你的代码会更短、更具可读性，也更容易测试。

            - 注意，我们可以使用 method references 引用标准 methods 和我们自定义的 methods。

          - method references 的种类

            - 可以编写对 static methods 和 instance（non-static）methods 的 method references。

            - 一般来说，method references 有四种：

              - 对 static method 的 reference；

              - 对现有对象的 [instance method](https://hyperskill.org/learn/step/3620) 的 reference；

              - 对特定类型的对象的 instance method 的 reference；

              - 对 constructor 的 reference。

            - **1) Reference to a static method**

            - 一般形式如下：

            - 
              ~~~
              ClassName :: staticMethodName
              ~~~
              

            - 让我们看一下对类 `Math` 的 static method `sqrt` 的 reference：

            - 
              ~~~
              Function<Double, Double> sqrt = Math::sqrt;
              ~~~
              

            - 现在我们可以对 double values 调用 `sqrt` method：

            - 
              ~~~
              sqrt.apply(100.0d); // the result is 10.0d
              ~~~
              

            - `sqrt` method 也可以使用以下 lambda expression 来写：

            - 
              ~~~
              Function<Double, Double> sqrt = x -> Math.sqrt(x);
              ~~~
              

            - **2) Reference to an instance method of an object**

            - 一般形式看起来像这样：

            - 
              ~~~
              objectName :: instanceMethodName
              ~~~
              

            - 让我们看看对某个特定 string 的 `indexOf` method 的 reference 的示例。

            - 
              ~~~
              String whatsGoingOnText = "What's going on here?";
              
              Function<String, Integer> indexWithinWhatsGoingOnText = whatsGoingOnText::indexOf;
              ~~~
              

            - 以下是将其应用于不同 arguments 的结果：

            - 
              ~~~
              System.out.println(indexWithinWhatsGoingOnText.apply("going")); // 7
              System.out.println(indexWithinWhatsGoingOnText.apply("Hi"));    // -1
              ~~~
              

            - 如你所见，实际上我们始终处理的是从 context 中捕获的 `whatsGoingOnText` object。

            - 以下 lambda expression 的示例与上面的 reference 完全等价，可以让你更好地理解这种情况：

            - 
              ~~~
              Function<String, Integer> indexWithinWhatsGoingOnText = string -> whatsGoingOnText.indexOf(string);
              
              ~~~
              

            - **3) Reference to an instance method of an object of a particular type**

            - 以下是 reference 的一般形式：

            - 
              ~~~
              ClassName :: instanceMethodName
              ~~~
              

            - 在这种情况下，你需要将类的 instance 作为 function argument 传入。

            - 让我们关注以下对类 `Long` 的 method `doubleValue` 的 instance 的 reference：

            - 
              ~~~
              Function<Long, Double> converter = Long::doubleValue;
              ~~~
              

            - 现在我们可以对 long values 调用 `converter`：

            - 
              ~~~
              converter.apply(100L); // the result is 100.0d
              converter.apply(200L); // the result is 200.0d
              ~~~
              

            - 此外，我们可以使用以下 lambda expression 编写相同的 converter：

            - 
              ~~~
              Function<Long, Double> converter = val -> val.doubleValue();
              ~~~
              

            - **4) Reference to a constructor**

            - 这个 reference 有以下 [declaration](https://hyperskill.org/learn/step/3620)：

            - 
              ~~~
              ClassName :: new
              ~~~
              

            - 例如，让我们考虑我们的自定义类 `Person`，它有一个 field `name`。

            - 
              ~~~
              class Person {
                  String name;
              
                  public Person(String name) {
                      this.name = name;
                  }
              }
              ~~~
              

            - 这里有一个指向这个 class 的 constructor 的 reference：

            - 
              ~~~
              Function<String, Person> personGenerator = Person::new;
              ~~~
              

            - 这个 function 根据它们的 names 产生新的 `Person` objects。

            - 
              ~~~
              Person johnFoster = personGenerator.apply("John Foster"); // we have a John Foster object
              ~~~
              

            - 这里是做同样事情的对应的 lambda expression。

            - 
              ~~~
              Function<String, Person> personGenerator = name -> new Person(name);
              ~~~
              

            - 此外，我们将一起使用 lambda expressions 和 method references。

            - 更多实际的 examples 将在接下来的 topics 中探讨。目前，掌握 method references 的 general idea 和 syntax 就足够了。

          - Conclusion

            - 你已经学会了通过使用 method references 创建 function objects 的一种新方式。它与 lambda expressions 有很多共同之处，但允许编写更具可读性和分解性的 code。在本 topic 结束时，你应该记住所有四种 types of method references，并准备好在你需要将一段 code 传递到某个 method 中时在你的 programs 中使用它们。
