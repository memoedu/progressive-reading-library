# Introduction to logging

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software quality

###### Introduction to logging

        - 想象你正在调查一起抢劫案，并试图弄清楚发生了什么。你有证人，但他们的证词非常模糊，而且没有证据。要理清这样一团乱麻会非常困难。要是能有 surveillance cameras 的 recordings 来还原事件的 chronology 就好了……

        - 那么现在，假设你正在调查一个 bug，但在那种情况下你有什么“surveillance cameras”呢？显然，我们需要在 incident 发生之前与 program 相关的一切 records。另外，能知道它发生在哪个 operation 期间也会很好。所有这些 records 通常都保存在一个 log 中。那么什么是 log 呢？

        - Log

          - Logging 指的是在 application 的 execution 期间进行 recording 的行为。**Logs** 是给我们提供关于 software application 中 events 信息的 records。这个 record 可以是一条足以理解所发生 event 的 message，它可能包含一个 timestamp、一个 description 和一个 severity level。这些 events 可能是 user-generated 或 system-generated。我们使用一个 log file，或者有时使用 standard output 来生成这些 records。

          - 我们需要 logging 有几个原因。首先，当我们在后期 **troubleshooting** 我们的 application 时，它会节省大量时间。例如，如果 program 坏了或其中某处出了问题，那么我们可以在 log 中找到 error 发生的准确时刻。这使 debugging 过程容易得多。其次，借助 log 也可以追踪谁使用了 program。如果它是一个 site，比如说，就可以查出是谁发送了 requests。此外，logs 有助于 monitor 某个特定 system 的 operation，这使 verification 和 reporting 容易得多。这样，我们始终了解我们的 programs 如何工作以及它们表现如何。

          - 进行 logging 时有几件事需要考虑：*when do we log? what do we log? how do we log?* 让我们找出这些问题的答案。

        - When, What, and How

          - 正如我们上面提到的，有几个常见的原因会 generate logs：

            - troubleshooting

            - auditing

            - profiling

            - statistics

          - 我们 log 什么通常取决于 application。无论如何，我们应该能够通过 logs 理解一个 program 的 execution path。重要的是避免 excessive logging，因为它代价高昂。例如，没有必要 log 每个 method 的 start 和 end 及其 arguments，因为它们很容易追踪。Logs 旨在覆盖 server issues、database issues、networking issues、来自 unanticipated user inputs 的 errors、dynamically created objects 的 states、configuration values。

          - 在你的 log messages 中提供 contextual information 同样非常重要。通常，一个 program 的 success 或 failure 取决于 user inputs。因此，如有必要，你需要把它们放进你的 log messages 中。例如，在 authenticating 一个 user 时，log 所输入的 username。当你的 program 在 concurrent environment 中运行时，context 也很重要。在这种情况下，可以把 thread name 添加到 log message 中。

        - Log levels

          - 我们之前说过，很多重要信息可以添加到 log file 中。但它是哪种信息呢？有对应于公认的 logging levels 的不同类型：Debug、Info、Warn、Error、Fatal（从最不关键的 level 到最关键的 level）。

          - 让我们看看这些 log levels 是做什么用的。

          - **Debug** logs 用于 diagnose applications。Debugging messages 告诉我们 program 在某个 step 正在做什么，以及它作为这些 actions 的结果得到什么。例如，一条 message 可以包含关于某个 function 的 output 的信息，以便我们看出它是否应该被 fixed。

          - **Info** 用于 log 关于一个 application 的重要信息。它用于 log service start、service stop、configurations、assumptions。例如，关于刚刚在 website 上注册的 user 的信息。

          - **Warn** logs 被认为是 application failure 的第一层。它们通常用于 log 重复尝试 access 一个 resource、缺失 secondary data，或从 primary server 切换到 back-up server。例如，可以有一条关于可能与 server 断开连接的 message。然而，此时它并不影响 user。

          - **Error** log level 用于更 critical 的 problems。这些 kinds of issues 通常 affect 这个 operation 的 result，但不会 terminate 这个 program。Errors 被认为是 application failures 的第二 level。例如，可以有一条 message 说某个 user 无法 log in，因为 database 暂时 unavailable。

          - **Fatal** 是 application failures 的第三 level。它用于表示一个严重得多的 error，会导致 program 的 termination。这样的 message 可能说 program 完全 failed，而根据这次 failure 的 time 和 conditions，developers 可以找出如何 fix 这个 problem。

          - 很好，现在我们知道通常有哪些 bugs 被写入 log file。现在我们需要 display 这个 log。但应该 display 什么？为了让 log 可读且可理解，有一种特殊的 recording format。下面让我们进一步了解它。

        - Log Format

          - 要 investigate 一个 bug，我们需要知道它何时发生、有多严重，以及谁遇到了它。因此，log format 通常看起来像这样：

          - 
            ~~~
            [date time][log level][message]
            ~~~
            

          - 所以，它以 error 发生时的 date 和 time 开头。然后是 log level，最后是带有究竟发生了什么说明的 message。更具体地说，例如，如果我们想 monitor 谁在我们的 site 上 registers，我们需要带有 **Info** log level 的相应 logs。那么每当一个 user 向 site 发送 data 时，我们就会 log 一条关于这个 event 的 message。例如，在 February 2, 2021，一个昵称为 'demo' 的 user 在 3 pm registered 在这个 site 上。那么 log 会看起来像这样：

          - 
            ~~~
            [2021-02-02 15:00:00] [INFO] User 'demo' has registered
            ~~~
            

          - 而如果某个名为 'alex98' 的 user 因为某些 technical issues 无法 log in，我们会收到一条 **Error** message：

          - 
            ~~~
            [2021-02-02 01:00:10] [ERROR] User 'alex98' cannot log in because the database is temporarily unavailable
            ~~~
            

          - 因此，我们会知道 user 'alex98' 由于我们的 database 暂时 unavailable 而 failed to log in。我们已经 localized 这个 problem，并且确切知道我们需要做什么：check 这个 database 并 fix 它。

          -  这个 format 还有一个更复杂的版本，叫做 [**The Common Log Format**](https://en.wikipedia.org/wiki/Common_Log_Format)。

        - Conclusion

          - 所以，我们已经弄清了 logs 是什么以及它们有什么用。我们还了解了有哪些 types of logs，以及我们如何 issue 一条 log message。现在你可以开始使用 logs 来 monitor 你的 system 在任何给定时间的 operation。
