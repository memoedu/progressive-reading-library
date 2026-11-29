# Characters

## Computer science

### Programming languages

#### Java

##### Basics

###### Operations on primitive types

###### Characters

        - `char` type 用于表示 letters（包括 uppercase 和 lowercase）、digits 以及其他 symbols。每个 character 只是一个用单引号括起来的 symbol。

        - 
          ~~~
          char lowerCaseLetter = 'a';
          char upperCaseLetter = 'Q';
          char number = '1';
          char space = ' ';
          char dollar = '$';
          ~~~
          

        - 这个 type 可以表示所有语言中的所有 characters，以及一些 special 和 computer symbols。它对应 **Unicode**（UTF-16）format。Unicode 是一种 computer encoding methodology，它为每个 character 分配一个 unique number。无论是什么语言，或在什么 computer platform 上，都无关紧要。这在全球化的网络世界中很重要，对于必须容纳多种语言和 special characters 的 computer systems 也很重要。Unicode 真正将所有这些统一为一个 single standard。

        - 用 codes 初始化 characters

          - 一个 character 也可以使用它在 [hexadecimal](https://hyperskill.org/learn/step/3514) code 来创建，该 code 位于 [the Unicode table](https://unicode-table.com/en/) 中。这个 code 以 `\u` 开头。

          - 
            ~~~
            char ch = '\u0040'; // it represents '@'
            System.out.println(ch); // @
            ~~~
            

          - 尽管我们使用一个 characters 序列来表示这样的一个 code，但这个 code 恰好表示一个 character。

          - 例如，capital Latin letters 的 hexadecimal codes 从 `'\u0041'` 到 `'\u005A'`，而 small Latin letters 的 codes 从 `'\u0061'` 到 `'\u007A'`。

          - `char` type 有一个 minimum value，编码为 `'\u0000'`，以及一个 maximum value，编码为 `'\uffff'`。

          - 也可以用 positive integer number 来初始化一个 char。

          - 
            ~~~
            char ch = 64;
            System.out.println(ch); // @
            ~~~
            

          - number `64` 恰好对应 Unicode hexadecimal code `'\u0040'`。

          - 任何 `char` variable 都可以被视为一个 unsigned integer value，范围从 0 到 65535。

        - 获取后续的 characters

          - 有两个 operators 用于对 integer numbers 进行 adding（`+`）和 subtracting（`-`），以便按照 Unicode order 得到 next 和 previous character。

          - 
            ~~~
            char ch = 'b';
            ch += 1; // 'c'
            ch -= 2; // 'a'
            ~~~
            

          - 也可以对两个 characters 进行 add 或 subtract。

          - 
            ~~~
            char ch = 'b';
            ch += 'a';
            ch -= 'b';
            System.out.println(ch); // prints 'a' without quotes
            ~~~
            

          - 实际上，这些 operations 操作的是 characters 的 codes，`'b'` 拥有 `'a'` 之后的 next code。

          - 可以使用 prefix 和 postfix 形式的 increment（`++`）和 decrement（`--`）operators。

          - 
            ~~~
            char ch = 'A';
            ch += 10;
            System.out.println(ch);   // 'K'
            System.out.println(++ch); // 'L'
            System.out.println(++ch); // 'M'
            System.out.println(--ch); // 'L'
            
            ~~~
            

        - Escape sequences

          - 有一些以反斜杠 `\` 开头的 special characters，它们被称为 escape 或 control sequences。它们没有对应的 symbols，也无法在键盘上找到。为了表示这样的 characters，我们使用一对 regular symbols。在程序中，这一对将被视为恰好一个具有相应 code 的 character。

            - `'\n'` 是 newline character；

            - `'\t'` 是 tab character；

            - `'\r'` 是 carriage return character；

            - `'\\'` 是 backslash character 本身；

            - `'\''` 是 single quote mark；

            - `'\"'` 是 double quote mark。

          - 这里有几个 examples：

          - 
            ~~~
            System.out.print('\t'); // makes a tab
            System.out.print('a');  // prints 'a'
            System.out.print('\n'); // goes to the new line
            System.out.print('c');  // prints 'c'
            ~~~
            

          - 这段 code prints：

          - 
            ~~~
              a
            c
            ~~~
            

          - 还有一个 character 用来表示单个 space `' '`。它只是一个 regular character，而不是 [escape sequence](https://hyperskill.org/learn/step/3514)。

        - Conclusion

          - `char`type 能表示所有语言的 characters 和 special symbols，这得益于它的 **Unicode** 支持。Characters 可以用它们的 hexadecimal Unicode codes 来初始化，这些 codes 由 `'\u'` 后跟 code 来表示。char type 的最小值是 `'\u0000'`，最大值是 `'\uffff'`。Characters 可以通过 arithmetic operations 来操作，以根据它们的 **Unicode** order 获取后续或前面的 characters。Escape sequences 以 backslash `'\'` 开头，用于表示键盘上没有对应 symbols 的 special characters。理解 `char`type 及其 capabilities 对于在 Java 中处理 textual data 是必不可少的。
