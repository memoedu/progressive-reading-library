# Environment variables

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Operating systems

###### Multithreading and multiprocessing

###### Environment variables

        - 从你的 programming journey 开始，你就一直在使用 variables。你可能想过，是否存在由 operating system 或 environment 定义的 variables，其他 programs 在其之上运行。确实存在这样的 variables，它们是 operating system 的重要组成部分。让我们来看看 environment variables。

        - Environment variables

          - **Environment variables** 是在通常的 computer program 之外设置的 variables。这是借助 operating system 完成的，它允许我们在更大的上下文中 define、edit、save 和 use 这样的 variables。顾名思义，environment variable 是由 name/value pair 组成的 variable。与你在 code 或 terminal 中用来 define 的 variables 不同，environment variables 可能根据其 scope 在整个 OS 中可访问。

          - 你 program 中的 variables 及其包含的 value 决定了你 program 的 functioning。类似地，这些 environment variables 决定了在你 computer 上运行的 processes 的 behavior。Environment variables 在不同的 operating systems 中有不同的 implementations 和 syntax。

        - Environment variables 如何工作？

          - 每个 process 都有自己独立的一套 environment variables。这个 process 在创建时从其 parent process 获取这套 environment variables。这个 process 将能够按需使用这些 environment variables 中包含的 values。

          - 在 Unix 中，environment variables 在 system startup 期间由指定在 startups 运行的 scripts 初始化。在 Microsoft Windows 中，每个 environment variable 的 default value 存储在 Windows registry 中，或在 `AUTOEXEC.BAT` file 中设置。

          - 在 Unix 和 Unix-like systems 中，environment variables 是 case-sensitive 的。你可以使用 variable name 前面的 `$` sign 来 retrieve value。然而，在 DOS 或 Windows 中，environment variables 不是 case-sensitive 的。你可以通过在 variable name 前后使用 `%` sign 来 retrieve 这些 environment variables。

          - 现在你知道了 environment variables 是什么以及它们如何工作。让我们来看看你最初为什么会想要 environment variables。

        - 为什么使用 environment variables？

          - 由于 environment variables 在整个 system 中关联，你可以在 system 中的多个 programs 和 necessities 中 access 和 use 它们。这带来了许多优势，例如 data 的 separation、environment-specific values 的 easy management，以及更好的 security。

          - 你可能需要在多个 environments 中处理 projects。比如在 local development environment、production environment，或者也可能是 testing environment 中。与其在 code 中放置 environment-specific values，不如使用为相应 environment 定义的 environment variables。

          - Environment variables 还降低了可能需要在 code 中包含 sensitive data 的风险。像 passwords、tokens 和 API keys 这样的 data 不应耦合在将被共享甚至托管在多个地方的 code 中。

          - Environment variables 也用于存储 system 的 functioning 所必需的 data。这些 variables 影响某些 processes 将如何 behave。你可能也注意到了像 `PATH`、`TEMP` 或 `HOME` 这样的 environment variables。这些 variables 持有具有不同用途的 values。例如，`TEMP` 存储 processes 可能临时存储 files 的 location，`HOME` 存储 user 的 home directory 的 location。

          - 如你所知，processes 有自己的 environment variables，并且只与它们的 child processes 共享它们。这意味着 environment variables 可以用作向 child processes 传递 data 和 preferences 的 communication 手段。

        - Conclusion

          - Environment variables 是 operating system 不可或缺的一部分。在某种意义上，environment variables 是 operating system 的 variables。因此，理解 environment variables 让你离理解 operating system 如何 function 以及你如何利用它们更进一步。
