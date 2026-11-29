# Comparable

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Interfaces and abstract classes

###### Comparable

            - 在处理 data 时，你很可能需要以方便的方式对它进行 order。例如，你可能需要将 numbers 按 ascending order 排列、将 lines 按 alphabetical order 分组，并按 date、按 price 或按其他 custom characteristics 来 organize 你所处理的任何内容。

            - 在 Java 中，可以为任何类型的 data implement 各种 sorting algorithms。如果你必须处理 custom types、对 collection 的 elements 进行 sort，并尝试 compare 那些并非直接 comparable 的 objects，该怎么办？这正是 `Comparable` interface 派上用场的地方。在本主题中，我们将全面学习这个 interface 及其 `compareTo()` method。

            - 为 compare 做准备

              - 让我们看一个例子。我们创建了一个 `Integer` 的 [list](https://hyperskill.org/learn/step/14456)，添加了一些 elements，然后对它们进行了 sort。

              - 
                ~~~
                public static void main(String[] args) {
                    List<Integer> list = new ArrayList<>();
                    list.add(55);
                    list.add(13);
                    list.add(47);
                
                    Collections.sort(list);
                    System.out.println(list);
                }
                ~~~
                

              - 正如预期的那样，我们得到：

              - 
                ~~~
                [13, 47, 55]
                ~~~
                

              - 现在，让我们创建一个简单的 class `Car `，在其中我们想按 cars 的 numbers 对它们进行 sort。

              - 
                ~~~
                public class Car {
                    private int number;
                    private String model;
                    private String color;
                    private int weight;
                
                    // constructor
                
                    // getters, setters
                }
                ~~~
                

              - 现在我们尝试为 `main` method 编写一些代码，创建我们的 collection 并使用 `Collections.sort()` method 对它进行 sort。

              - 
                ~~~
                public static void main(String[] args) {
                    List<Car> cars = new ArrayList<>();
                    Car car1 = new Car(876, "BMW", "white", 1400);
                    Car car2 = new Car(345, "Mercedes", "black", 2000);
                    Car car3 = new Car(470, "Volvo", "blue", 1800);
                    cars.add(car1);
                    cars.add(car2);
                    cars.add(car3);
                
                    Collections.sort(cars);
                    System.out.println(cars);
                }
                ~~~
                

              - 结果，我们得到一个 compilation error：

              - 
                ~~~
                The method sort(List<T>) in the type Collections 
                  is not applicable for the arguments (ArrayList<Car>)
                ~~~
                

              - 原因在于，像 `Integer`、`String` 等标准 classes 实现了一个特殊的 interface，因此我们可以毫无问题地 compare 它们。至于我们的 custom class `Car`，它并非如此工作。让我们看看如何修复这一点。

            - Comparable interface

              - `Comparable` 提供了 `compareTo()` method，它允许将一个 object 与同类型的其他 objects 进行 compare。同样重要的是遵守这些条件：所有 objects 都能以最广泛使用的方式与同类型的其他 objects 进行 compare，这意味着 `compareTo()` 应当与 `equals` method 保持一致。一个 data 序列具有 **[natural ordering](https://hyperskill.org/learn/step/14456)**，如果对于每对 2 elements `a` 和 `b`，其中 `a` 位于 `b` 的左侧，该条件为真：`a.compareTo(b) <= 0`

              - 理解如何 compare 一个 `Integer` 或 `String` 很容易，因为它们已经实现了 `Comparable` interface，但我们如何 compare 我们 custom type 的 objects 呢？我们可以根据任务以不同方式进行。我们可以按任意单个 field 或多个 fields 对它们进行 compare。

              - 为了能够进行 sort，我们必须使用 `Comparable` interface 重写我们的 `Car` class。例如，我们可以按 `Car` objects 的 `number` 对它们进行 compare。以下是你如何 implement 它：

              - 
                ~~~
                public class Car implements Comparable<Car> {
                
                    private int number;
                    private String model;
                    private String color;
                    private int weight;
                
                    // constructor
                
                    // getters, setters
                
                    @Override
                    public int compareTo(Car otherCar) {
                        return Integer.valueOf(getNumber()).compareTo(otherCar.getNumber());
                    }
                
                }
                ~~~
                

              - 现在如果我们运行我们的新代码，就会得到正确的结果。

            - Implementing the compareTo method

              - 让我们谈谈 `compareTo()` method。它将当前 object 与作为 parameter 传入的 object 进行 compare。为了正确地 implement 它，我们需要确保该 method 返回：

                - 一个正整数（例如 1），如果当前 object 更大；

                - 一个负整数（例如 -1），如果当前 object 更小；

                - 零，如果它们相等。

              - 下面你可以看到一个示例，展示 `compareTo()` method 在 `Integer` class 中是如何 implement 的。

              - 
                ~~~
                @Override
                public int compareTo(Integer anotherInteger) {
                    return compare(this.value, anotherInteger.value);
                }
                
                public static int compare (int x, int y) {
                    return (x < y) ? -1 : ((x == y) ? 0 : 1);
                }
                ~~~
                

              - 对于实现 `compareTo()` method，还有一些其他规则。为了演示它们，设想我们有一个名为 `Coin:` 的 class

              - 
                ~~~
                class Coin implements Comparable<Coin> {
                    private final int nominalValue;    // nominal value
                    private final int mintYear;        // the year the coin was minted
                
                    Coin(int nominalValue, int mintYear) {
                        this.nominalValue = nominalValue;
                        this.mintYear = mintYear;
                    }
                
                    @Override
                    public int compareTo(Coin other) {
                        // This method we have to implement
                    }
                
                    // We consider two coins equal if they have the same nominal value
                    @Override
                    public boolean equals(Object that) {
                        if (this == that) return true;
                        if (that == null || getClass() != that.getClass()) return false;
                        Coin coin = (Coin) that;
                        return nominalValue == coin.nominalValue;
                    }
                
                    // getters, setters, hashCode and toString
                }
                
                ~~~
                

              - 让我们创建一些 `Coin` 的 objects。

              - 
                ~~~
                public static void main(String[] args) {
                
                    Coin big = new Coin(25, 2006);
                    Coin medium1 = new Coin(10, 2016);
                    Coin medium2 = new Coin(10, 2001);
                    Coin small = new Coin(2, 2000);
                }
                ~~~
                

              - 其中一条规则是让 `compareTo()` implementation 与 `equals()` method 的 implementation 保持一致。例如：

                - `medium1.compareTo(medium2) == 0` 应当具有与 `medium2.equals(medium1)` 相同的 boolean value

              - 如果我们 compare 我们的 coins，并且 `big` is bigger than `medium1` 且 `medium1` is bigger than `small`，那么 `big` is bigger than `small`：

                - `(big.compareTo(medium1) > 0 && medium1.compareTo(small) > 0)` implies `big.compareTo(small) > 0`

              - `big` is bigger than `small`，因此 `small` is smaller than `big`：

                - `big.compareTo(small) > 0` 和 `small.compareTo(big) < 0`

              - 如果 `medium1` is equal to `medium2`，它们都必须分别 bigger or smaller than `small` 和 `big`：

                - `medium1.compareTo(medium2) == 0` implies that `big.compareTo(medium1) > 0` 和 `big.compareTo(medium2) > 0` 或 `small.compareTo(medium1) < 0` 和 `small.compareTo(medium2) < 0`

              - 这将确保我们可以在 sorted sets 和 sorted maps 中安全地使用这样的 objects。

              - 在这种情况下，如果我们按 nominal value 来 compare 我们的 coins，就能满足所有这些 requirements：

              - 
                ~~~
                class Coin implements Comparable<Coin> {
                
                    // fields, constructor, equals, hashCode, getters and setters
                
                    @Override
                    public int compareTo(Coin other) {
                        if (nominalValue == other.nominalValue) {
                            return 0;
                        } else if (nominalValue < other.nominalValue) {
                            return -1;
                        } else {
                            return 1;
                        }
                    }
                
                    @Override
                    public String toString() {
                        return "Coin{nominal=" + nominalValue + ", year=" + mintYear + "}";
                    }
                }
                ~~~
                

              - 现在我们可以把这些 coins 添加到一个 list 中并对它们进行 sort：

              - 
                ~~~
                List<Coin> coins = new ArrayList<>();
                
                coins.add(big);
                coins.add(medium1);
                coins.add(medium2);
                coins.add(small);
                
                Collections.sort(coins);
                coins.forEach(System.out::println);
                ~~~
                

              - 在 output 中，我们可以看到这些 coins 已被成功 sorted：

              - 
                ~~~
                Coin{nominal=2, year=2000}
                Coin{nominal=10, year=2016}
                Coin{nominal=10, year=2001}
                Coin{nominal=25, year=2006}
                ~~~
                

            - Conclusion

              - 在本主题中，我们探讨了如何在自定义 classes 中使用 `Comparable` interface 来定义 natural ordering algorithms。我们还学习了如何正确实现 `compareTo` method。
