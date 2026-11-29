# Containers

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Operating systems

###### Virtualization and containerization

###### Containers

        - Containers 让 applications 在几乎任何 environment 中工作，提供 quick deployments 和 reproducible builds。Containers 让我们使用 virtualization 在 non-native operating systems 上 run applications。例如，你可以在 Windows 或 macOS 上 run Linux applications。

        - 什么是 containers？

          - 如果一种技术允许在 isolation 中 running application processes 及其 dependencies，我们就称它为 **container technology**。Container technology 简化了 building production-ready applications，并提供 high-level tools 来创建 packed with all dependencies 的 software。

          - ![](../../media/31336ce7e05600d58111c03c3e9e131caa8a39f9ad926a4ec7e248070e20a037.png)

          - Containers 最重要的 feature 是 isolation。Applications 的各种 dependencies、libraries 和 files 被 packed 进一个 container。这样，在一个地方工作的 application 可以在任何 environment 中工作。同一个 application 的不同 configurations 通过 environment variables 变得可用。

          - 多个 containers 可以在一台机器上运行，而 host 的 operating system 在 core 中被 isolated。简而言之，containers 尽管体积小，却能处理任何 task，并消除了购买额外 storage space 的需要。

          - Container management software 的例子有 [*Docker*](https://www.docker.com/)*,* [*Google Kubernetes Engine*](https://cloud.google.com/kubernetes-engine)*,* [*Microsoft AKS*](https://azure.microsoft.com/en-us/products/kubernetes-service)*,* [*AWS Fargate*](https://aws.amazon.com/fargate/)。

        - Containers 解决什么问题？

          - Containers 帮助我们克服诸如以下的问题：

            - 缺失的 libraries、不同 applications 的不同 versions，或错误的 application dependencies。

            - 在同一台计算机上运行的 programs 之间的 port conflicts。

            - 一个 application 对 processor 和 memory-style resources 的过度使用。

            - installing、starting、stopping 和 uninstalling applications 的困难。

        - 它们是如何做到的？

          - 要理解 containers 如何完成这样的 tasks，让我们深入它们的 internals。

          - ![](../../media/33f2a9458dd309ee60381b2c07119110d0c062e58f27cccc32f0ea0ee09d238d.png)

          - Container technology 的三大支柱是 namespaces、control groups 和 union file systems。**Namespaces** 通过限制 containers 能看到和访问的内容，提供它们自己对底层 Linux system 的 view。当你 run 一个 container 时，containers 会创建该特定 container 将使用的 namespaces，并拥有多个呈现不同 operating system 信息的 namespaces。例如，*MNT* namespace 限制一个 container 可以使用的 mounted file systems，而 *USER* namespace 在每个 container 中 isolates users。

          - **Control groups** 也称为 ***cgroups***。这是一个 Linux kernel feature，它 isolates、prioritizes 并 calculates 一组 processes 的 resource usage（*CPU, memory, disk I/O, network, etc.*）。Control groups 还可以对 usage 施加严格限制，确保 containers 只使用它们需要的 resources，并在必要时对一个 container 可以使用的 resources 设置限制。

          - Containers 中使用的 **Isolated Union file systems** 是可堆叠的。这个 system 有助于避免每次你 deploy 一个新 container 时重复数据。

        - Containers 有哪些 advantages？

          - Containers 有许多 advantages。近年来它们也受到相当多用户的青睐。那么 containers 的 advantages 是什么？

            - 用 containers deploy 一个现有 service 只需几次点击或几条 commands。另一方面，你可能需要学习如何正确 configure containers，这需要时间和练习。

            - 有了描述一个 container 的 content 的 file，我们可以用仅仅几条 commands 来 start 新的 containers，或者用已经在 running 的 applications 来 create 更多的 containers。

            - 在使用 containers 时遵循某个 pipeline，就能提供一个 consistent 的 test environment。

            - 多亏了 container 和 cloud technologies 的大规模普及，companies 可以轻松地在几乎任何 cloud provider 中 deploy 它们的 software。

        - Conclusion

          - 总而言之，containers 每年都变得更 popular，因为它们让事情更 lighter、更 faster。你在这个 topic 以及接下来的 topics 中将学到的内容，会在 software development 的所有领域都有用，因为 containers 正变得越来越 common。
