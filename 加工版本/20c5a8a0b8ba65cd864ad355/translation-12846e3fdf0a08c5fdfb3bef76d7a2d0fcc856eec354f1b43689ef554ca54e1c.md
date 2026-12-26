我们应该预期 enabling integer overflow checks 会带来多少 overhead？使用 compiler flag 或 built-in intrinsics，我们应该能够通过一个 conditional branch 来完成 check，这个 conditional branch 会根据 `add` 和 `sub` 所 set 的 overflow flag 进行 branches。如下这样的 Code

```
add     %esi, %edi
```

应该 turn into 如下这样的形式

```
add     %esi, %edi
jo      <handle_overflow>
```

Assuming 这个 branch 总是被 correctly predicted（对大多数 code 来说应该如此），这个 branch 的 costs 包括：executing 这个 correctly predicted not-taken branch 的 cost、这个 branch 在 branch history table 中造成的 pollution，以及 decoding 这个 branch 的 cost（在 x86 上，`jo` 和 `jno` 不会与 `add` 或 `sub` 进行 fuse，这意味着在 fast path 上，这个 branch 会占用每个 cycle 能从 decoded instruction cache 中取得的 4 个 opcodes 之一）。在 worst case 下，每个 `add` 或 `sub` 在 front-end limited 时的 penalty 大概不到 2x（这种情况可能出现在 tightly optimized loop 中，但一般应该很少见），再加上 branch history pollution 带来的一些难以确定的 penalty，而这在 microbenchmarks 中确实很难 measure。总体而言，我们可以用 2x 作为 total penalty 的悲观估计。

2x 听起来很多，但 applications 究竟花了多少时间在 adding 和 subtracting 上？如果我们看看最常用的“workstation” integer workloads 的 benchmark——[SPECint](http://www.spec.org/cpu2006/)，其 composition 大概是 40% 的 load/store ops、10% 的 branches，以及 50% 的其他 operations。在这 50% 的“其他” operations 中，可能有 30% 是 integer add/sub ops。如果我们粗略估计 load/store ops 的 cost 是 add/sub ops 的 10x，而其他 ops 的 cost 与 add/sub 一样，那么 add/sub 上 2x 的 penalty 应该会带来 `(40*10+10+50 + 12) / (40*10+10+50) = 3%` 的 penalty。branch 的 penalty 是 2x、add/sub ops 只比 load/store ops 快 10x，以及 add/sub ops 不比其余“其他” ops 更快，这些都是悲观的 assumptions，因此对大多数 workloads 而言，这个 estimate 应该偏高。

John Regehr 对 integer overflow checks 做过深入的 analysis，他估计 penalty 应该是[大约 5%](http://blog.regehr.org/archives/1154)，与我们随手粗略做出的 estimate 差不多。

一个 spec license 要花 $800，所以我们不花 $800 购买 SPECint，而是来 benchmark bzip2（它是 SPECint 的一个 component）。分别使用 `clang -O3`、`clang -O3 -fsanitize=signed-integer-overflow,unsigned-integer-overflow`（它在 overflow 时会 prints out 一个 warning），以及带有 undefined overflow checks 的 `-fsanitize-undefined-trap-on-error`（它会在 undefined overflow 时造成 crash）来 Compiling bzip2，再对我机器上碰巧存着的 1GB 的 code 和 binaries 进行 compressing 和 decompressing，我们得到了以下 results。

| options | zip (s) | unzip (s) | zip (ratio) | unzip (ratio) |
| --- | --- | --- | --- | --- |
| normal | 93 | 45 | 1.0 | 1.0 |
| fsan | 119 | 49 | 1.28 | 1.09 |
| fsan ud | 94 | 45 | 1.01 | 1.00 |

在 table 中，ratio 指的是 run times 的 relative ratio，而不是 compression ratio。`fsan ud, unzip` 与 `normal, unzip` 之间的 difference 实际上并不是 0，但如果以 whole seconds 来 measure，它就会 rounds 到 0。如果我们 enable 良好的 error messages，decompression 并不会 slow down 太多（45s v. 49s），但 compression 会慢得多（93s v. 119s）。如果我们 print out 友好的 diagnostics，integer overflow checking 对 compression 带来的 penalty 是 28%，对 decompression 则是 9%；但如果不这样做，penalty 就几乎为零。这怎么可能呢？Bzip2 通常会出现几次 unsigned integer overflows。即使我 patch 这个 code 来 remove 它们，使 diagnostic printing code path 永远不会被 executed，它仍然会造成很大的 performance hit。

我们来看看，只用如下这样的形式做一些 adds 时，penalty 会有多大

```
for (int i = 0; i < n; ++i) {
  sum += a[i];
}
```

在我的机器（一台 3.4 GHz Sandy Bridge）上，使用 `-fsanitize=signed-integer-overflow,unsigned-integer-overflow` 后，这实际会慢大约 6x。查看 disassembly 可以发现，normal version 使用 SSE adds，而 fsanitize version 使用 normal adds。好吧，对 unchecked SSE adds 与 checked adds 的对比而言，6x 听起来是可信的。

但如果我尝试同一个 loop 的不同 permutations，使 compiler 无法为 unchecked version 来 emit SSE instructions，使用 fsanitize 来 compiled 的 versions 仍然会有 4x-6x 的 performance penalty。由于这里涉及许多不同的 optimizations，包括 loop unrolling，我们来看一个只做 single add 的 simple function，以便更清楚地了解究竟发生了什么。

下面是一个对 two ints 进行 adds 的 function 的 disassembly，先使用 `-O3` 进行 compiled，再使用 `-O3 -fsanitize=signed-integer-overflow,unsigned-integer-overflow` 进行 compiled。

```
0000000000400530 <single_add>:
  400530:       01 f7                   add    %esi,%edi
  400532:       89 f8                   mov    %edi,%eax
  400534:       c3                      retq
```

compiler 对 `-O3` version 的处理是合理的。按照 standard AMD64 calling convention，arguments 通过 `esi` 和 `edi` registers 被 passed in，并通过 `eax` register 被 passed out。相比一条 inlined `add` instruction，这里有一些 overhead，因为我们必须把 result 进行 move 到 `eax`，然后从 function call 中 return；但考虑到这是一次 function call，这完全是合理的 implementation。

```
000000000041df90 <single_add>:
  41df90:       53                      push   %rbx
  41df91:       89 fb                   mov    %edi,%ebx
  41df93:       01 f3                   add    %esi,%ebx
  41df95:       70 04                   jo     41df9b <single_add+0xb>
  41df97:       89 d8                   mov    %ebx,%eax
  41df99:       5b                      pop    %rbx
  41df9a:       c3                      retq
  41df9b:       89 f8                   mov    %edi,%eax
  41df9d:       89 f1                   mov    %esi,%ecx
  41df9f:       bf a0 89 62 00          mov    $0x6289a0,%edi
  41dfa4:       48 89 c6                mov    %rax,%rsi
  41dfa7:       48 89 ca                mov    %rcx,%rdx
  41dfaa:       e8 91 13 00 00          callq  41f340
<__ubsan_handle_add_overflow>
  41dfaf:       eb e6                   jmp    41df97 <single_add+0x7>
```

compiler 对 `-O3 -fsanitize=signed-integer-overflow,unsigned-integer-overflow` version 的处理就不合理了。Optimization 高手 Nathan Kurz 对 clang 的 output 是这样说的：

> 这是糟糕的（尽管并不少见）compiler generated code。不知为何，compiler 决定用 %ebx 作为 add 的 destination。一旦这样做了，它就不得不做余下的这些事。问题在于，它为什么没有使用 scratch register，为什么觉得有必要做这个 move，以及如何才能防止它以后再这样做。你可能知道，%ebx 是一个 'callee save' register，意思是 function 在 returns 时，它必须具有相同的 value --- 因而需要 push 和 pop。如果 compiler 只是做 add，而不做额外的 mov，让 input 保持在它被 passed 时所在的 %edi/%esi 中（就像 non-checked version 所做的那样），这一切就没有必要了。我猜这是之前某个 optimization pass 的残留，但不知为何，%ebx 的幽灵留了下来。

然而，加入 `-fsanitize-undefined-trap-on-error` 后，这就会变成

```
0000000000400530 <single_add>:
  400530:       01 f7                   add    %esi,%edi
  400532:       70 03                   jo     400537 <single_add+0x7>
  400534:       89 f8                   mov    %edi,%eax
  400536:       c3                      retq
  400537:       0f 0b                   ud2
```

尽管这是一个很小、刻意构造的 example，但在其他使用允许 fsanitize 来 print out diagnostics 的 options 进行 compiled 的 code 中，我们也能看到各种 mis-optimizations。

虽然更好的 C compiler 在理论上可以做得更好，但这里 gcc 4.82 的表现并不比 clang 3.4 更好。首先，gcc 的 `-ftrapv` 只会 checks signed overflow。更糟的是，它并不能正常工作，[而且 ftrapv 的这个 bug 自 2008 年以来一直处于 open 状态](https://gcc.gnu.org/bugzilla/show_bug.cgi?id=35412)。尽管做的 checks 更少，而且也没有正确地做这些 checks，gcc 的 `-ftrapv` 在 bzip2 上造成的 slows down 程度仍然与 clang 的 `-fsanitize=signed-integer-overflow,unsigned-integer-overflow` 差不多，并且显著超过 `-fsanitize=signed-integer-overflow`。

总而言之，在 typical integer-heavy workloads 上，integer overflow checks 应该只带来百分之几的 cost；只要你不要求友好的 error messages，实际也确实如此。目前用于 produces 友好 error messages 的 mechanism，不知为何会在许多情况下把 optimizations 搞乱[1](https://danluu.com/integer-overflow/#fn:H)。

### 更新

在 clang 3.8.0 及之后的版本和 gcc 5 及之后的版本中，register allocation 似乎能按预期工作（尽管你可能需要 pass `-fno-sanitize-recover`。我还没有回头在 clang 和 gcc 的不同版本上 re-run 我的 benchmarks，但等有时间时，我想这样做。

### CPU internals 系列

-   [branch prediction 简史](https://danluu.com/branch-prediction/)
-   [80 年代以来新增的 CPU features](https://danluu.com/new-cpu-features/)
-   [实际 code 中 branches 和 integer overflow checking 的 cost](https://danluu.com/integer-overflow/)
-   [CPU 的 bugs](https://danluu.com/cpu-bugs/)
-   [为什么 CPU development 很难](https://danluu.com/hardware-unforgiving/)
-   [Verilog 糟透了，第 1 部分](https://danluu.com/why-hardware-development-is-hard/)
-   [Verilog 糟透了，第 2 部分](https://danluu.com/pl-troll/)

感谢 Nathan Kurz 对这一话题的评论，包括但不限于文中署名为他的那段引语；也感谢 Stan Schwertly、Nick Bergson-Shilcock、Scott Feeney、Marek Majkowski、Adrian 和 Juan Carlos Borras 纠正错别字，并提出使表述更清晰的建议。另外，特别感谢 Richard Smith，他向我指出了 `-fsanitize-undefined-trap-on-error` option。在 Richard 评论之后，本文更新了使用那个 option 得到的 results。另外，也感谢 Filipe Cabecinhas 注意到 clang 在 clang 3.8 中 fixed 了这一 behavior（该版本在本文发表约 1.5 年后发布）。

关于 clang 的 integer overflow checking implementation 为什么（还）不 fast，John Regehr [在这里有更多评论](https://plus.google.com/105487075784331805819/posts/dyKKLrW8jXb)。

* * *

1.  人们经常为 integer overflow checking [呼吁提供 hardware support](http://yosefk.com/blog/the-high-level-cpu-challenge.html)，而不只是现有的 overflow flag。这会增加每一块制造出来的 chip 的 expense 和 complexity，换来的却是在 best case 下，针对 optimized code，至多几个百分点的额外 performance。这也许值得——Intel 添加的许多 features，也只能让一部分 applications speed up 几个百分点。

    这经常被描述为一个先有鸡还是先有蛋的问题；如果 checks 没有那么 slow，人们就会使用 overflow checks，而要让 checks 变得 fast，hardware support 又是必要的。但对于绝大多数 applications，已经有 hardware support 能够实现足够好的 performance。它只是没有被利用起来，因为人们实际上并不关心这个问题。

    [\[返回\]](https://danluu.com/integer-overflow/#fnref:H)