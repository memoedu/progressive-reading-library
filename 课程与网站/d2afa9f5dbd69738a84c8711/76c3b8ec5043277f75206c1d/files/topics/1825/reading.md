# Introduction to API

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Software construction

###### Software architecture

###### Introduction to API

        - 你大概遇到过 abbreviation API。它几乎随处可见：在 software、Internet protocols、websites 中。这个 API 被许多 services 和 applications 使用。在本主题中，我们将了解它是什么、它有什么用途，以及它如何让 developers 的生活更轻松。

        - ![](../../media/a9fb362b8edb8d9f3c6a705f05748053897dce597dbf3818bea721c3b003078a.png)

        - 什么是 API

          - **API** 代表 **Application Programming Interface**。

          - 通常，当我们说 interface 时，我们指的是将 computer 连接到 user 的 user interface。然而，在这种情况下，我们谈论的是 computer 或一个 software 与另一个的连接。这也需要某种 interface，即 API。

          - API 是对不同 programs 可以相互 interact 的 ways 和 rules 的描述。API 的基本原理是：programs 具有某些 functions、classes、methods、structures，有时还有 constants，其他 programs 可以使用相应的 interface 来 access 它们。

          - 它并不打算由 end user 直接使用，除了在编写各种 applications 时将其纳入 software 的 programmer。这极大地简化了 development，因为使用 API calls，人们可以 execute 一个 program 的某些 functions，而无需确切知道它如何工作。

          - 例如，有人想为特定的 operating system 制作一个 application。将需要它的 API 来与这个 system 进行 interact。这样，developers 就不必花时间弄清楚 system 的内部结构。

          - 好了，现在你知道 API 是什么了。让我们弄清楚为什么我们需要使用它。

        - 为什么我们可能需要 API

          - 让我们列出 programmers 可能对使用 API 感兴趣的主要原因：

            - **这个 programming interface 提供了用于处理 software 的 tools**。例如，OpenAI 帮助你在 applications 中处理 sound libraries。所以，如果你想在你的 application 中使用 audio software，你不需要从头编写它。使用相应的 interface 连接到现成的就足够了。

            - **API 有助于 connect systems**。使用 API，你可以使用第三方 service account（如 Google、Facebook 等）log in 到 site。Payment systems 也以同样的原理工作，与 bank accounts 连接。

            - **API 提供 data security**。这个 programming interface 突出显示需要被保护的数据。因此，其他 programs 如果没有权限就不能使用它们。

            - **使用 API 降低了 software product 的成本**。应用 API 比创建你自己的 software 更有利可图。

          - 所以，这些就是人们可能需要使用 API 的主要原因。现在让我们谈谈如何使用它。

        - 使用 API

          - API 通常包含在某些 Internet protocol、software framework 或 operating system 的 standard functions calls 的描述中。它通常被实现为单独的 software library 或 operating system service。

          - ![](../../media/62945712081cfaae238f76ae0179540a0679076ddb1bf08cc04a9920833e7588.png)

          - 所以，有几种 API usage types。API 可能包含在：

            - **Libraries。**一个 library 是一组在 development 期间可重用的 ready-made codes，而它的 API 是这些 running codes 相互 interact 的方法。一个 API 可能由几个 libraries 组成。

            - **Frameworks。**一个 framework 可以基于多个 libraries，这些 libraries 实现多个 APIs。

            - **Operating systems。**一个 API 可以 specify 一个 application 与 operating system 之间的 interface。大多数 operating systems 向其他 programs 提供它们的 APIs，使它们能够 work with 这个 file system、render graphics、store data、use network capabilities、play audio 等等。

            - **Web API**。这些是供一个 web server 与这个 application 进行 interact 的 interfaces。

            - 还有 **remote APIs**。它们被需要来 manage remote resources，例如，具有相同 functionality 的 databases，无论 language 或 platform。一个这样的 API 是 Java Database Connectivity API，其中 Java Remote Method Invocation API 使用 Java Remote Method Protocol 来 allow calls to functions，这些 functions work remotely 但对 developer 来说 appear to be local。

          - 下面我们将描述 developers 使用 APIs 解决的最流行的 tasks。

        - 常见 tasks

          - 一个 API 可以有许多不同的 functions，而它们都取决于一个特定的 application area。通常，developers 在以下情况下需要 API：

            - **working with documents**。一个示例 API 是 Document Object Model (DOM)，它让你 experiment with 一个 web page 的 look。

            - **working with graphic data、video 或 audio**。例如，使用 Canvas 和 WebGL，可以 render 2D 和 3D graphics，而使用 Web Audio API，可以直接在 browser 中 create sounds。

            - **receiving data from the server**。使用这个 API，带有 weather、maps 和 currency converters 的 applications 被 embedded 在 site 上。

            - **reading data from devices**。这是 work on 某些 applications 所必需的。例如，要创建你自己的 navigator，你需要一个能够 read 这个 location 的 API。

            - **storing information for the user**。像 Web Storage API 这样的 APIs 提供在 client-side 上 store data 的 mechanisms。它是 cookies 的替代方案，具有更多 storage space。

        - 结论

          - 总而言之，

            - API 是一个 Application Programming Interface，它描述与其他 programs 进行 interact 的方式，

            - 使用 API 可以 connect to 现成的 software，以便在一个 application 中使用它并节省 development time，或者使用一个 third-party service account connect to 一个 system，

            - 有用于 libraries 和 frameworks、operating systems、web servers 和 web browsers 的不同 APIs，还有用于 manage remote resources 的 remote APIs，

            - Developers 可以将 APIs 用于各种 tasks，例如 working with video 和 audio、receiving data from the server、reading devices data 等等。
