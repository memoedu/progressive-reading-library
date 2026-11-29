# JSON

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Standards and formats

###### Data formats

###### JSON

        - **JSON**（或 **JavaScript Object Notation**）是一种基于文本的 format，用于 storing 和 transmitting structured data。尽管它起源于 JavaScript 语言，它仍被认为是 language-independent：它几乎可与任何 programming language 一起工作。JSON 的 lightweight syntax 让你可以轻松地 store 和 send 从 numbers 和 strings 到 arrays 和 objects 的一切到其他 apps。你还可以通过将 arrays 相互 linking 来创建更复杂的 data structures。

        - Basic syntax 和 structure

          - JSON text 可以建立在两种 structures 之一上：

            - 一组 **key:value** pairs（associative array）；

            - 一个有序的 values 集合（array 或 list）。

          - JSON objects 写在 curly braces `{}` 中，它们的 key:value pairs 由 comma `,` 分隔。pair 中的 key 和 value 由 colon `:` 分隔。这里有一个例子给你：

          - 
            ~~~
            {
                "first_name": "Sophie",
                "last_name": "Goodwin",
                "age": 34
            }
            ~~~
            

          - 这里，你可以看到一些 JSON format 的 user data。

          - object 中的 keys 总是 strings，但 values 可以是七种 values 类型中的任何一种，包括另一个 object 或 array。

          - 注意，你不应在最后一个 key:value pair 之后放一个 comma（`,`）。

          - 同样，array 中的 value 可以是任何 type，包括另一个 array 或 object。这里有一个 array 的例子：

          - 
            ~~~
            ["night", "street", false, [ 345, 23, 8, "juice"], "fruit"]
            ~~~
            

          - 大多数情况下，一个 array 会包含相似的 elements。

          - JSON 不支持 comments。

        - Nested objects

          - JSON 是一种高度灵活的 format。你可以将 objects 作为 properties 嵌套在其他 objects 内：

          - 
            ~~~
            {
              "persons": [
                {
                  "firstName": "Whitney",
                  "lastName": "Byrd",
                  "age": 20
                },
                {
                  "firstName": "Eugene",
                  "lastName": "Lang",
                  "age": 26
                },
                {
                  "firstName": "Sophie",
                  "lastName": "Goodwin",
                  "age": 34
                }
              ]
            }
            ~~~
            

          - 如果 objects 和 arrays 包含其他 objects 或 arrays，data 具有 tree-like structure。

          - nested objects 完全独立，并且可能具有不同的 properties：

          - 
            ~~~
            {
              "persons": [
                {
                  "firstName": "Whitney",
                  "age": 20
                },
                {
                  "firstName": "Eugene",
                  "lastName": "Lang"
                }
              ]
            }
            ~~~
            

          - 但在实践中，这样的 objects 往往看起来相似。

        - camelCase vs. snake_case

          - 如果你仔细阅读了 JSON objects 的例子，你可能有一个挥之不去的问题：JSON 应使用什么风格的 compound word writing？

          - CamelCase 是一种风格，其中 compound words 连在一起没有 spaces，但短语内的每个 word 都以 capital letter 开头。这种风格被称为 camelCase，因为 word 内的 capital letters 类似 camel's humps。

          - 在 snake_case 风格下，compound words 用 underscore 来写。

          - JSON naming convention 的正确选择直接取决于你的 programming language 和 libraries。你可以同时使用 camelCase 和 snake_case；任何选择都将是有效的，但不要在一个 JSON 中混合它们。

        - JSON advantages

          - JSON 是 Internet 上一种广泛使用的 data exchange 格式，因为它有强大的 advantages：

            - compactness；

            - flexibility；

            - high readability，即使对远离 programming 的人也是如此；

            - 大多数 programming languages 都有用于 reading 和 creating JSON structures 的 functions 和 libraries。

          - JSON 是一种流行的格式，用于在网络上传输 structured data。当你将数据 serialize 为 JSON 时，你可以轻松地将其 deserialize 回来而不丢失任何信息。JSON 相对于 plain text 的主要 advantages 之一是，它允许你通过 nesting 和 key-value pairs 来描述 objects 之间的 relationships。你访问的许多 websites 很可能也使用 JSON。

          - JSON 的其他流行 applications 是 data storage 和其他程序的 configuration files。

        - Conclusion

          - 现在，你已经看到 JSON 易于理解和使用，这很棒，因为它是应用程序之间传输数据的一个便捷工具。在实际工作中，你可能不必自己创建 JSON files；你会从其他来源获得它们。但是，如果你想将代码保存在你的计算机上，请用 `.json` extension 保存这些文件。

          - 在 Hyperskill Blog 上的[What is data scraping and how to do it right](https://hyperskill.org/blog/post/what-is-data-scraping-and-how-to-do-it-right)中阅读更多相关内容。
