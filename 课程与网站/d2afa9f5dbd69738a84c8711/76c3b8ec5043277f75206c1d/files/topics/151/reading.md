# Infinity and Not a Number

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Infinity and Not a Number

        - Java 为 [floating-point types](https://hyperskill.org/learn/step/3494) 提供了三个特殊值（`float` 和 `double`）：`+Infinity`、`-Infinity` 和 `NaN`。这些值出现在不同的情况下，并且可以直接赋值给这些类型的 [variables](https://hyperskill.org/learn/step/3494)。它们被用于 mathematical operations 中，以表示某个结果超出了可表示数字的上界或下界，例如当将一个正数除以零，或从另一个数中减去一个非常大的数时。

        - Infinity

          - `Double.POSITIVE_INFINITY` 是一个大于任何数的 constant。

          - 
            ~~~
            double posInf = Double.POSITIVE_INFINITY;  // +Infinity
            
            double anotherPosInf = +1 / 0.0;          // it's +Infinity, not an exception
            
            double posInfAgain = anotherPosInf + 100; // +Infinity again
            ~~~
            

          - 在 Java 中，当我们写一个除以 real zero `0.0` 的 expression 时，不会发生错误。我们也可以将一个 real value 除以 `0`。

            - `Double.NEGATIVE_INFINITY` 是一个小于任何数的 constant。

          - 
            ~~~
            double negInf = Double.NEGATIVE_INFINITY; // -Infinity
            
            double negInfAgain = negInf * 100;       // The result is -Infinity
            
            double anotherNegInf = -1.002 / 0.0;     // It is also -Infinity
            ~~~
            

          - 在这种情况下也没有错误。

          - 一般来说，对一个 infinity value 和一个 regular value 执行的 sum 和 product 运算会返回具有相同符号的 infinity。对于 subtract、remainder 和 division 运算，结果还取决于 operands 的顺序。

        - NaN

          - `Double.NaN` 是一个特殊的 constant，它表示一个 undetermined value（例如 `0 / 0`）。它不等于任何 floating-point 或 integer number。`NaN` 是 **Not a Number** 的缩写。

          - 
            ~~~
            double nan = Double.NaN;         // the NaN constant
            
            double anotherNan = 0.0 / 0.0;   // it's the NaN, not an exception
            
            ~~~
            

          - 此外，这个值也会在对 infinity values 进行某些 operations 之后出现。

          - 
            ~~~
            double nan = Double.NEGATIVE_INFINITY + Double.POSITIVE_INFINITY;     // NaN
            
            double nanToo = Double.POSITIVE_INFINITY - Double.POSITIVE_INFINITY;  // Also NaN
            
            double notANan = Double.POSITIVE_INFINITY + Double.POSITIVE_INFINITY; // it's +Infinity!
            ~~~
            

          - 任何带有 `NaN` 的 [arithmetic operation](https://hyperskill.org/learn/step/3494) 都会产生 `NaN` 作为结果。实际上，arithmetic operations 的结果并不违背常识。

          - `float` 类型具有相同的特殊值：`Float.POSITIVE_INFINITY`、`Float.NEGATIVE_INFINITY`、`Float.NaN`。arithmetic operations 的结果与我们上面讨论的相同。

        - 结论

          - 理解 Java 中 float 和 double 的 `+Infinity`、`-Infinity` 和 `NaN` 这些概念，对于处理 mathematical operations 中的异常情况至关重要。这些特殊值有助于防止程序崩溃，并提供了一种优雅处理结果无法表示或未定义的情况的方法。妥善管理这些异常情况可以带来更健壮、更可靠的 Java 程序。
             
