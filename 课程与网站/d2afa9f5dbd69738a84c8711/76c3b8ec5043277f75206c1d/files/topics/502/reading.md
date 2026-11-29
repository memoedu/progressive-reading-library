# Units of information

## Computer science

### Software development foundations

#### Computer science fundamentals

##### Standards and formats

###### Units of information

      - Throughout life，我们总能找到要 measure 的东西：为家人做饭所需的 food 的量、你想放进房间的那张 couch 的 length 和 width、我们的 weight 和 height。后者尤其令人兴奋：得知仅仅一年你就长高了整整 2 inches，真是太酷了！

      - 每次 measurement 都需要一个 instrument 及其自己的 **unit of measurement**。例如，body weight 用 scales 以 kilograms（或 pounds）来 measure，time 用 clocks 以 seconds 来 measure，等等。但人们如何 measure information 呢？

      - Bit：最小的 unit of information

        - 输入到 computer 中的 information 应当是 specific 且 unambiguous 的。长期以来，人们一直在使用 codes。其中最简单、最方便的是 digital 的。从花的名称到一周中的各天，任何 information 都可以以 numbers 的形式呈现。当使用 traditional computer 进行处理时，data 以数值方式 encoded 并存储在 files 中，最终由决定 computer 的 operational speed 的 electrical signals 来表示。

        - 为了便于区分，classical electronic computers 中使用两种 level 的 signals。其中一个对应数字 `1`，另一个对应 `0`。computer 上的任何 letter、sound 或 image 都由一组 numbers 表示。数字 `1` 和 `0` 被称为 **binary**。这些就是构成 computer 所理解并使用的 language 的 symbols。computer 上的任何 information 都由 binary digits 表示：`1`，意为“**there is a signal**”或**“there is a high signal”**；`0`，意为“**no signal**”或**“there is a low signal”**。

        - 最小的 unit of information 是 **bit** **(b)**。

        - machine binary code 的每一位都携带等于 one bit 的 information 量。它只能取两个 values 之一：`1` 或 `0`。用 bits 来 measure information 非常不方便，因为得出的 numbers 太大。

      - Byte：八个 bits 的 sequence

        - 就像人们不会用 grams 来衡量 ships 的 mass 一样，为了 measure information，人们也发明了更大、因而更方便的 units。

        - information 的 processing 在 processor 中进行。这是一种可以同时处理若干 bits 的 device（8、16、32、64、……）。如今大多数 computers 同时 process 8 bits 的 information，因此我们需要一个新的 unit of measurement，它被称为 **byte** **(B)**，意为 **8 bits**。

        - Bit 标记很容易与 byte 标记混淆。注意，bit 数量的缩写使用小写字母 **"b"**，而 bytes 则用大写 **"B"** 表示。

        - 不要混淆 bit 和 byte 的缩写，这一点很重要。小写 'b' 用于 bits，而大写 'B' 表示 bytes。这一区分很重要，因为把它们弄混可能导致严重的误解，尤其是在 measure data transfer rates 或 storage capacity 时。

      - 大的 units of information

        - 鉴于现代 computers 的 advanced capabilities，storage capacity 已经扩展，以容纳大得多的 units of information，超越了传统的 byte 尺度。

        - computer industry 历来至少在两个略有不同的 measurement systems 中使用 **kilobyte**、**megabyte** 和 **gigabyte** 这些 units，而这两个系统彼此略有矛盾。

          - 第一个是基于十进制的 system，它以十的幂来使用 bytes：**kilobyte**（10^3 bytes）、**megabyte**（10^6 bytes）、**gigabyte**（10^9 bytes），等等。这些 units 被 [International System of Units](https://en.wikipedia.org/wiki/International_System_of_Units)（SI）所使用。

          - 第二个是基于二进制的 system，它以二的幂来使用 bytes：**kibibyte**（2^10 bytes）、**mebibyte**（2^20 bytes）、**gibibyte**（2^30 bytes），等等。这个 system 曾被积极用于描述 computer memory。

        - 为了减少混淆，[International Electrotechnical Commission](https://en.wikipedia.org/wiki/International_Electrotechnical_Commission)（IEC）提议仅对基于十进制的 system 使用前缀 kilo、mega 和 giga。对于基于二进制的 system，他们引入了新的 prefixes：**kibi**、**mebi** 和 **gibi**。这里，'bi' 代表 binary。因此，一个 kibibyte（KiB）等于 1,024 bytes，以区别于等于 1,000 bytes 的 kilobyte（kB）。

        - 下面是一张表，列出根据现代国际标准常用的 units of information。

        - **SI metric**	**Symbol**	**Powers of ten**	**IEC metric**	**Symbol**	**Powers of two**
          Kilobyte	kB	10^3 B (1000 B)	Kibibyte	KiB	2^10 B (or 1024 B)
          Megabyte	MB	10^6 B (1000 kB)	Mebibyte	MiB	2^20 B (or 1024 KiB)
          Gigabyte	GB	10^9 B (1000 MB)	Gibibyte	GiB	2^30 B（或 1024 MiB）
          Terabyte	TB	10^12 B（1000 GB）	Tebibyte	TiB	2^40 B（或 1024 GiB）
          Petabyte	PB	10^15 B（1000 TB）	Pebibyte	PiB	2^50 B（或 1024 TiB）

        - 当然，这里并未列出所有 units of measurement。我们希望这个 classification 不会让你感到困惑。

      - 为什么这很重要？

        - 这个 distinction 可能看起来微不足道，但它在某些情境下会变得重要。

        - 例如，在购买 hard drive 时，你可能会注意到，一个标称为 1 TB 的 drive 连接到你的 computer 后只显示大约 931 GiB。这是因为 manufacturer 使用的是 decimal system（1 TB = 1,000 GB），而你的 operating system 使用的是 binary system（1 TiB = 1,024 GiB）。

        - 在 programming 中，了解这些 units 之间的 difference 也可能防止 bugs。例如，以 MiB 而不是 MB 来 allocating memory 可能导致被分配的 memory 数量不正确，进而可能引发 errors 或 performance issues。

        - 理解这些 units 有助于防止误解。

      - Measurement units conversion

        - 为了巩固你新获得的知识，让我们看一个相当典型的问题的解法，其中你需要将 **1 GiB** convert 为 **KiB**。当我们将较大的 units convert 为较小的 units 时，我们需要借助一种称为 multiplication 的 arithmetic operation：

        - 
          ~~~
          1 GiB = 1KiB * 1024 * 1024 = 1048576 KiB
          ~~~
          

        - 相应地，当你需要将小的 units convert 为大的 units 时，你使用 division。让我们试着将 **16384** bits convert 为 **KiB**：

        - 
          ~~~
          16384 bits = (16384 / 8) / 1024 = 2 KiB
          ~~~
          

        - 如果你想将 **1 GB** convert 为 **kB**，你应该将这个数乘以一千两次：

        - 
          ~~~
          1 GB = 1kB * 1000 * 1000 = 1000000 kB
          ~~~
          

        - 一个常见的错误是假设所有 "kB" measurements 都指 1,024 bytes。一些软件或硬件制造商可能用 "kB" 表示 1,000 bytes，从而导致混淆。最好始终核实上下文以避免误解。

        - 恭喜，现在你已经学习了 computer science 的一个基础主题，并准备好达到知识的新高度。

      - Conclusion

        - 总结一下：

          - 最小的 information unit 是 bit。

          - 一个 byte 由 8 bits 组成。

          - 为了在 computer science 中方便起见，我们使用基于二进制的 information units，例如 bytes、kibibytes、mebibytes 等。

          - 要将一个 kibibyte convert 为 bytes，我们需要将 1 乘以 $2 ^ {10}$；要将一个 mebibyte convert，我们需要将 1 乘以 $2 ^ {20}$，等等。

          - 知道何时使用 decimal（kB、MB）和 binary（KiB、MiB）units 可以防止混淆，尤其是在 storage 和 memory calculations 中。

        - 理解这些 fundamental units 及其正确用法可以让浏览 digital world 变得容易得多！
