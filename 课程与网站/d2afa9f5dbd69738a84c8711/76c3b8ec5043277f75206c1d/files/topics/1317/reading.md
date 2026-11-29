# YAML

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Standards and formats

###### Data formats

###### YAML

        - 想象具有复杂结构的对象。例如，你有一个大的 dictionary 或一个包含一堆其他值的 list。你需要在不丢失其结构的情况下保留这样的对象。换句话说，你想对它进行 serialize。如果 serialization 的 format 具有简单的 syntax 并且是 human-readable，那也很好。那么，让我们来认识一种著名的 data format，叫做 YAML。

        - ![](../../media/10695a98fa19a2aaf721df22c47e23997a3bbe1a68b98afe33af2c667e2dc949.png)

        - **YAML** 是 *YAML Ain't Markup Language***.** 的 recursive acronym。它是适用于所有 programming languages 的 human-readable data serialization standard。它通常用于 configuration files 以及存储和传输 data。如果你做任何与 software configuration 相关的事情，就很难避开 YAML。YAML files 的常见 extensions 是 *.yaml* 和 *.yml*。

        - 让我们更仔细地看看这门 language，以欣赏它所有的 simplicity 和 functionality。我们将过一遍 basic types、structures 和 syntax。

        - Basic data types

          - YAML 支持所有 essential data types，如 numbers、strings、booleans 等。它识别一些 language-specific data types，例如 dates、timestamps 和 special numerical values。因此，basic YAML data types 的列表包括：

            - *integers* ，如 15、123

            - *strings*，如 "15"、'Hello, YAML!'，可以用 double 或 single quotation marks 括起来

            - *floats*，如 15.033

            - *booleans*（true 或 false）

            - *null type*（null）

          - YAML 会自动检测 data 的 type，但用户可以使用 `!!` 指定他们需要的 type。例如，如果你需要指定 string *yes*，你需要写 `!!str yes`。

          - 现在你知道了 YAML 中的 basic data types。让我们弄清楚 structures 及其 syntax。

        - Maps

          - Mapping 由 key-value pairs 组成。例如：

          - 
            ~~~
            ---
            object: Book
            
            metadata:  
              name: Three Men in a Boat
              author: Jerome K Jerome 
              genre: humorous account
              
            published:
              year: 1889
              country: United Kingdom
            ~~~
            

          - 第一行是 separator。它是可选的，除非你试图在单个 file 中定义多个 structures。然后是一组 `key: value` pairs 作为一个 block。Pairs 被称为 *scalars*。syntax 干净而简单；通常的 format symbols，如 braces、square brackets、closing tags 或 quotation marks，都是不必要的。Scalars 是 colon-separated 的，并且 map elements 之间应该有一个 space。注意，在 YAML 中，indentation 总是用 spaces 完成，而不是 tabs。

        - Lists

          - YAML 中的 lists 是 objects 的 sequences，如下面的示例所示。

          - 
            ~~~
            animals:
              - cat
              - dog
              - bird
            ~~~
            

          - list 上的 items 数量不受限制。list 上的每个 item 都应以 hyphen 开头。Elements 与 parent 用 spaces 分隔；在 parent name 之后，应该有一个 colon。上面的示例表示 block style。在 flow style 中，list 看起来像这样：`[cat, dog, bird]`。

          - 这些就是 structures。接下来，我们将学习如何组合它们。

        - Combination

          - Maps 和 lists 可以 combined，因此可以有 maps of maps，或 maps of lists，或 lists of lists，或 lists of maps。让我们考虑一个 to-do map 的例子，其中 keys 是 weekends，values 是 lists of things to do during each day：

          - 
            ~~~
            weekend:
              saturday: 
                - order cleaning
                - order a pizza
                - watch new series
              sunday: 
                - go to yoga 
                - hang out with a friend 
            ~~~
            

          - 另外，如果你需要表示一个 preserves newlines 而不是 list 的 string，请使用 `|` character：

          - 
            ~~~
            saturday: |
              order cleaning
              order a pizza
              watch new series
            ~~~
            

          - 很好，现在你知道如何使用 structures 了。这里我们应该提到的最后一件重要的事情是 comments。

        - Comments

          - 可以向 YAML file 添加 comments。Comments 以 `#` 开头并持续到 newline。它们可以放在行中的任何位置，例如：

          - 
            ~~~
            # The comment
            metadata:  # this is metadata
              name: Three Men in a Boat
              author: Jerome K Jerome
              genre: humorous account
            ~~~
            

        - Conclusion

          - 总结一下，我们已经讨论了：

            - YAML 是一种 human-readable text-based format，让你可以轻松指定 configuration-type information

            - YAML supports integers、strings、floats、booleans 和 null data types

            - YAML 中有两种 data structures：lists 和 maps，它们也可以 combined

            - 可以向 YAML file 添加 comments

          - 让我们进入 tasks！
