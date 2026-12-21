concurrency bugs 重要吗？从 literature 中，我们知道，[distributed systems 中大多数 reported bugs](http://danluu.com/postmortem-lessons/) 的 causes 都非常 simple，而且可以通过 trivial tests 被 caught，即使我们只看那些 cause 非常严重的 failures 的 bugs，例如 cluster 的 loss 或 data corruption。filesystem literature 也呼应了这个 result——[一个查找完全未 implemented 的 error handling 的 simple checker，可以 find 数百个严重的 data corruption bugs](http://danluu.com/file-consistency/)。大多数 bugs 都是 simple，至少按 bug count 来 measure 时是如此。但如果按 debugging time 来 measure，情况就有些不同了。

仅就个人经验而言，我花在 debugging complex non-deterministic failures 上的时间，比其他所有 types 的 bugs 加起来还多。事实上，我花在 debugging 某些单个 non-deterministic bugs 上的时间（数周或数月），比其他所有 bug types 加起来还多。Non-deterministic bugs 很少见，但它们可能极难 debug，而且非常损害生产力。严重的 non-deterministic bugs 需要很长时间才能 debug，以至于在 tools 和 prevention 上投入相对较多的资源也可能值得[1](https://danluu.com/concurrency-bugs/#fn:S)。

让我们看看 academic literature 对 non-deterministic bugs 有什么说法。相关 literature 很多，因此我们先看一个研究得相对充分的 area，来缩小范围：concurrency bugs。我们将先看 single-machine concurrency bugs 的 literature，再看 distributed concurrency bugs。

### [Fonseca et al. DSN '10](http://concurrency.mpi-sws.org/dsn2010-concurrencybugs.pdf)

他们 studied 了 2003 至 2009 年的 MySQL concurrency bugs，并发现了以下情况：

#### non-deadlock bugs (63%) 比 [deadlock](https://en.wikipedia.org/wiki/Deadlock) bugs (40%) 更多

请注意，这些 numbers 的 sum 超过 100%，因为有些 bugs 被 tagged 了 multiple causes。这与 Lu et al. ASPLOS '08 paper（我们稍后会看）大致一致；那篇 paper 发现，他们 examined 的 bugs 中有 30% 是 deadlock bugs。

#### examined failures 中有 15% 是 semantic

这篇 paper 将 semantic failure defines 为一种“application 向 user 提供的 result violates 了该 application 的 intended semantics”的 failure。作者们还发现，“绝大多数 semantic bugs (92%) generated 了 application semantics 的 subtle violations”。由于其本身的性质，这些 failures 很可能被 undercounted——很难漏掉一个 deadlock，却很容易漏掉 subtle data corruption。

#### examined failures 中有 15% 是 latent

这篇 paper 将 latent defines 为那些“不会立即对 users 变得 visible”的 bugs。不出所料，这篇 paper 发现，latent failures 与 semantic failures 是 closely related；92% 的 latent failures 是 semantic，反过来也一样。92% 这个 number 让这一 finding 听起来比实际情况更加 precise——其实只是 12 个 semantic failures 中有 11 个是 latent，反过来也一样。它很容易就可能是 11 个中的 11 个 (100%)，或 12 个中的 10 个 (83%)。

这很有意思，但很难据此判断，这些 results 是否能 generalize 到不是 databases 的 projects，甚至不是 MySQL 的 projects。

### [Lu et al. ASPLOS '08](http://web1.cs.columbia.edu/~junfeng/10fa-e6998/papers/concurrency-bugs.pdf)

他们考察了 MySQL、Firefox、OpenOffice 和 Apache 中的 concurrency bugs。他们的一些 findings 是：

#### examined non-deadlock bugs 中有 97% 是 atomicity-violation 或 order-violation bugs

在 studied 的 74 个 non-deadlock bugs 中，51 个是 atomicity bugs，24 个是 ordering bugs，2 个被 categorized 为“other”。

MySQL 中的这个 bug 就是 atomicity violation 的一个 example：

Thread 1（线程 1）：

```
if (thd->proc_info)
  fputs(thd->proc_info, ...)
```

Thread 2（线程 2）：

```
thd->proc_info = NULL;
```

对于不熟悉 C 或 C++ 的读者，`thd` 是一个 pointer，而 `->` 是通过 pointer 来 access 一个 field 的 operator。thread 1 中的第一行 checks 该 field 是否为 null。第二行 calls `fputs`，后者 writes 该 field。其意图是仅 call `fputs`，条件为 if and only if `proc_info` 不是 `NULL`，但没有任何东西 preventing 另一个 thread 在 thread 1 的第一行与第二行“之间”将 `proc_info` setting 为 `NULL`。

与大多数 bugs 一样，这个 bug 在事后看来很明显，但如果我们看看最初的 bug report，[就会发现它在当时并不明显](http://bugs.mysql.com/bug.php?id=3596)：

> Description：我刚刚注意到，使用最新的 bk tree 时，MySQL 经常在 InnoDB code 中 crashes……如何 repeat：对于这个 crash 为什么 occurs，我仍然毫无头绪。

正如 large codebases 中常见的情况，这个 bug 被 diagnosed 之后，fixing 它比最初看起来更 complicated。这个 bug 在 2004 年得到了 partially fixed，随后[再次出现，并在 2008 年被 fixed](https://bugs.mysql.com/bug.php?id=38883)。[另一个 bug 的 fix 在 2009 年 caused 了一次 regression](https://bugs.mysql.com/bug.php?id=38816)，这次 regression 也在 2009 年被 fixed。那个 fix 又 introduced 了[一个在 2011 年被发现的 deadlock](https://bugs.mysql.com/bug.php?id=60682)。

下面这个来自 Firefox 的 bug 是 ordering bug 的一个 example：

Thread 1（线程 1）：

```
mThread=PR_CreateThread(mMain, ...);
```

Thread 2（线程 2）：

```
void mMain(...) {
  mState = mThread->State;
  }
```

`Thread 1` launches `Thread 2`，使用的是 `PR_CreateThread`。`Thread 2` assumes：由于 launched 它的那一行 assigned 给了 `mThread`，因此 `mThread` 是 valid。但 `Thread 2` 可以 start executing，而此时 `Thread 1` 还没有 assigned 给 `mThread`！作者们指出，他们将此称为 ordering bug，而不是 atomicity bug，尽管如果 thread 1 中的那一行是 atomic，这个 bug 就本可被 prevented；这是因为他们的“bug pattern categorization 是 based on root cause，而不考虑可能的 fix strategies”。

MySQL 中的这个 bug 是“other”bug 的一个 example，也是 studied 的仅有两个此类 bugs 之一：

Threads 1...n（线程 1...n）：

```
rw_lock(&lock);
```

Watchdog thread（看门狗线程）：

```
if (lock_wait_time[i] > fatal_timeout)
  assert(0);
```

当工作量超过预期时，这可能 cause 一个 spurious crash。请注意，这项 study 不考察 performance bugs，因此，如果一个 bug 中的 lock contention 导致运行慢得几乎停滞，但 watchdog 没有 kill 该 program，那么它就不会被考虑在内。

顺便说一句，这也许值得另写一篇文章：hardware 往往内置了 deadlock 或 livelock detection，而且当 lock condition 被 detected 时，hardware 通常会尝试将其推入一个可以继续 normal execution 的 state。在 detecting 并 breaking deadlock/livelock 之后，通常会以这样一种方式 logged 一个 error：如果在实验室中 caught 它，就会有人注意到，但外部客户不会看到。不知为什么，这种 strategy 在 software 世界里似乎很少见，尽管它在 software 中实现起来应该比在 hardware 中更容易。

[Deadlock occurs，if and only if 以下四个 conditions 为 true](https://en.wikipedia.org/wiki/Deadlock)：

1.  Mutual exclusion：至少一个 resource 必须以 non-shareable mode 被 held。在任意给定时刻，只有一个 process 可以 use 该 resource。
2.  Hold and wait 或 resource holding：一个 process 当前正在 holding 至少一个 resource，并 requesting 其他 processes 正在 held 的 additional resources。
3.  No preemption：一个 resource 只能由 holding 它的 process 自愿 released。
4.  Circular wait：一个 process 必须正在 waiting for 一个由另一个 process held 的 resource，而后者又正在 waiting for 第一个 process 来 release 该 resource。

这些 conditions 没有什么是 hardware 或 software 所独有的，而且在 software 中 build 能够 back off 和 replay、从而 relax (2) 的 mechanisms，比在 hardware 中更容易。总之，回到这项 study 的 findings。

#### 所 examined 的 concurrency bugs 中，96% 可以通过 fixing 2 个特定 threads 的 relative order 来 reproduced

这对 testing 来说听起来是个好消息。仅对 thread pairs 之间的 orderings 进行 Testing，比对所有 threads 之间的所有 orderings 进行 testing 要 tractable 得多。同样，所 examined 的 bugs 中，92% 可以通过 fixing 四次（或更少）memory accesses 的 order 来 reproduced。不过，这里存在某种 sampling bias——只有能够 reproduced 的 bugs 才能被 analyzed 以找出 root cause，而那些只需要两个 threads 之间的 ordering 或仅几次 memory accesses 的 bugs 更容易 reproduce。

#### 所 examined 的 deadlock bugs 中，97% 是由两个 threads waiting for 至多两个 resources 所 caused 的

此外，所 examined 的 deadlock bugs 中，22% 是由一个 thread acquiring 它自身 held 的 resource 所 caused 的。作者指出，对 acquisition 和 release sequences 进行 pairwise testing 应该能够 catch 大多数 deadlock bugs，而对 thread orderings 进行 pairwise testing 应该能够 catch 大多数 non-deadlock bugs。按字面来读，这一 claim 似乎有可能是 true 的；其中的 implication 似乎是，几乎所有 bugs 都可以通过某种 pairwise testing 被 caught，但考虑到所 studied 的 bugs 存在 sample bias，我对此有些怀疑。

我见过涉及许多相互牵连因素的 bugs，花了几个月才 track down。我见过最糟糕的 bug 消耗了将近一个 person-year 的时间。这类 Bugs 大多不会出现在这样的 studies 中，因为很少有工作能允许人花时间去追查如此难以捉摸的 bugs。究竟还有多少这样的 bugs，仍然是个 open question。

#### 注意事项（Caveats）

请注意，所 studied 的 programs 全部是用 C 或 C++ written 的，而且这项 study 早于 C++11。迁移到 C++11 并使用 atomics 和 scoped locks，很可能会大幅改变这些数字，更不用说迁移到完全不同的 concurrency model 了。有一些 academic work 探讨不同的 concurrency models 如何 affect bug rates，但这些 work 如何 generalizes 到像所 studied 的那些一样 large 且 mature 的 codebases，实际上并不清楚；而且，当 trial 涉及改变所使用的 fundamental primitives 时，large 且 mature 的 codebases 本身就很难用于 randomized trials。作者指出，所 examined 的 bugs 中，39% 本可以通过使用 transactional memory 来 prevented，但如果使用了 transactional memory，又可能 introduced 多少其他 bugs，则并不清楚。

### 工具（Tools）

还有其他关于 characterizing single-machine concurrency bugs 的 papers，但为了节省篇幅，我就略过它们了。也有关于 distributed concurrency bugs 的 papers，不过在谈到它们之前，我们先看看 literature 中用于 finding single-machine concurrency bugs 的一些 tooling。我觉得这些 papers 很有意思，尤其是 model checking 方面的 work，但现实地说，如果已经有现成的东西可用，我大概不会从头 build 一个 tool，所以我们来看看都有些什么。

#### HapSet 工具

使用 run-time coverage 来 generate 尚未 covered 的 interleavings。它出自 NEC labs；用 Google 搜索 `NEC labs HapSet` 会找到那篇 paper、[一些 patent listings](https://www.google.com/patents/US20120089873)，但找不到明显的 tool download。

#### [CHESS](https://chesstool.codeplex.com/) 工具

为每次 run 都 Generates threads 的 unique interleavings。他们声称，通过不 tracking state，checker 比原本会有的样子简单得多，而且他们能够通过一个无法在这短短一段里恰当描述的细节，避免 tracking state 的许多 disadvantages；感兴趣的话就读读那篇 paper 吧！它 Supports C# 和 C++。页面声称它 requires Visual Studio 2010，而且只用 32-bit code 做过 tested。我没有尝试过在现代 \*nix compiler 上 run 它，但根据我的经验，requiring Visual Studio 2010 意味着，要让它在现代 version 的 Visual Studio 上 running，需要花中等程度的力气；要让它在现代 version 的 gcc 或 clang 上 running，则需要花相当大的力气。简单地用 Google 搜索了一下，发现它可能受到 patent encumbered 的限制[2](https://danluu.com/concurrency-bugs/#fn:P)。

#### [Maple](https://github.com/jieyu/maple) 工具

使用 coverage 来 generate 尚未 covered 的 interleavings。对 pthreads 进行 Instruments。source 已放在 GitHub 上。这个 tool 可能仍然可用，我大概会在某个时候试一试，但它 depends on 至少一个老旧且显然已无人 maintained 的 tool（PIN，一个来自 Intel 的 binary instrumentation tool）。用 Google（或 Bing？）搜索 Maple 或 PIN，都会找到不少结果，其中有人甚至无法让这个 tool compile，更不用说使用这个 tool 了。

#### PACER 工具

使用 FastTrack algorithm 进行 Samples，以使 overhead 保持足够低，低到“可以考虑用于 production software”。讽刺的是，它是在 Jikes RVM 之上 implemented 的，而后者不太可能用于真正的 production software。我能找到的唯一一个指向确实可以 downloaded 的 tool 的 reference，是[一个完全不同的 pacer](https://github.com/pangloss/pacer)。

#### ConLock / MagicLock / MagicFuzzer 工具

有一系列 tools 来自同一个 group，他们声称使用各种 techniques 取得了不错的 results，但据我所知，这些 tools 的 source 都无法获取。有一个页面声称有某个 version 的 MagicFuzzer 可用，但它提供的是一个 binary 的 link，没有说明这个 binary 适用于什么 platform，而且这个 link 返回 404。

#### OMEN / WOLF 工具

我找不到这些 tools 的页面（除了它们的 papers），更不用说 download link 了。

#### SherLock / AtomChase / Racageddon 工具

又一系列看起来无处获取的 tools。

### 你确实可以轻松使用的 Tools

#### Valgrind / DRD / Helgrind 工具

对 pthreads 进行 Instruments，而且很容易使用——只需针对 binary，带上适当的 options（`-drd` 或 `-helgrind`）来 run valgrind。如果使用 C++11 threading，可能需要[做几处 tweaks](http://valgrind.org/docs/manual/drd-manual.html#drd-manual.C++11)。

#### [clang thread sanitizer](http://clang.llvm.org/docs/ThreadSanitizer.html) (TSan) 工具

可以 find data races。当 [happens-before](http://stackoverflow.com/questions/11970428/how-to-understand-happens-before-consistent) 被 violated 时会 Flags。可与 pthreads 和 C++11 threads 一起 Works。很容易使用（只需向 clang pass 一个 `-fsanitize=thread`）。

如此容易使用且确实能够获取，带来的一个 side effect 就是，[tsan 在现实世界中产生了非常大的影响](http://static.googleusercontent.com/media/research.google.com/en//pubs/archive/43217.pdf)：

> 一件有趣的事发生在 open source Chrome browser 中。已知 crashes 中，高达 15% 被 attributed to 仅仅一个 bug \[5\]，而这个 bug 事实证明很难理解——Chrome engineers 花了超过 6 个月 tracking 这个 bug，却没有成功。另一方面，TSAN V1 team 在一次 30 minute run 中就找到了这个 bug 的原因，甚至事先都不知道这些 crashes。这些 crashes 是由几个 reference counters 上的 data races 所 caused 的。一旦找到了这个原因，便很快做了一个相对 trivial 的 fix 并 patched in，随后这个 bug 就被 closed 了。

#### clang `-Wthread-safety`

这是一种 Static analysis，它使用 shared state 上的 annotations 来 determine state 是否未被 correctly guarded。

#### [FindBugs](https://en.wikipedia.org/wiki/FindBugs)

这是用于 Java 的 General static analysis，具有许多 features。它有 `@GuardedBy` annotations，与 `-Wthread-safety` 类似。

#### [CheckerFramework](http://types.cs.washington.edu/checker-framework/)

这是用于 writing checkers 的 Java framework。它有许多不同的 checkers。特别是在 concurrency 方面，它像 FindBugs 一样使用 `@GuardedBy`。

#### [rr](http://rr-project.org/)

它提供用于 debugging 的 Deterministic replay。它很容易获取和使用，而且看起来一直有人积极维护。它在 gdb 中 Adds 对 time-travel debugging 的 support。

#### [DrDebug](https://software.intel.com/en-us/articles/pintool-drdebug)/[PinPlay](https://sites.google.com/site/pinplaypldi2016tutorial/)

这是一个 General toolkit，可以为你提供用于 debugging 的 deterministic replay。它还提供 "dynamic slicing"，这种功能是 watchpoint-like 的：它可以告诉你哪些 statements affected 某个 variable，以及哪些 statements 会被某个 variable affected。目前仅适用于 Linux；声称很快就会提供 Windows 和 Android support。

### 其他 tools

这不是一份 exhaustive list——这方面有大量 literature，而且坦白说，在这个领域，我很不可能有时间自己 implement 一个 tool，因此，对我而言，阅读更多 papers 来了解那些必须由我自己 implement 的 techniques，并没有多少价值[3](https://danluu.com/concurrency-bugs/#fn:I)。不过，我很有兴趣听听还有哪些可用的 tools。

这件事有一点让我觉得很有意思：几乎所有介绍 academic tools 的 papers 都声称自己做了某种 novel 的事情，使它们能够 find 其他 tools 未能 found 的 bugs。然后，它们在某个 codebase 上 run 自己的 tool，并展示这个 tool 能够 finding 新的 bugs。但由于几乎没有人会去任何 codebase 上 runs 那些较早的 tools，你永远不会知道，某个较新的 tool 是否只 found 了某个较早的 tool 能够 catch 的 bugs 的一个 subset。

此外，在 papers 声称自己具有 novel 之处的方式上，你会看到 cycles（livelock？）。Paper I 会声称它做了 X。Paper II 会声称自己是 novel 的，因为它与 Paper I 不同，不需要做 X。然后，Paper III 又会声称自己是 novel 的，因为它与 Paper II 不同，做了 X。

### Distributed systems（分布式系统）

既然我们已经看过一些关于 single-machine concurrency bugs 的 literature，那么 distributed concurrency bugs 又如何呢？

### [Leesatapornwongsa et al. ASPLOS 2016](http://ucare.cs.uchicago.edu/pdf/asplos16-TaxDC.pdf)

他们研究了 Cassandra、MapReduce、HBase 和 Zookeeper 中的 104 个 bugs。让我们看一些 example bugs，这有助于澄清这项 study 使用的 terminology，也让 main findings 更容易理解。

#### Message-message race（消息与消息之间的竞态）

[这张 diagram](http://hadoop.apache.org/docs/current/hadoop-yarn/hadoop-yarn-site/YARN.html) 仅供参考，让我们对 MapReduce 中不同 parts 如何 fit together 有一个 high-level 的认识：

![MapReduce 的框图](https://danluu.com/images/concurrency-bugs/mapreduce_block_diagram.gif)

[在 MapReduce bug #3274 中](https://issues.apache.org/jira/browse/MAPREDUCE-3274)，一个 resource manager 向一个 node manager sends 一个 task-init message。随后不久，一个 application master 向同一个 node manager sends 一个 task-kill preemption。本意是让这个 task-kill message 来 kill 由 task-init message started 的 task，但 task-kill 可能 win the race，在 task-init 之前 arrive。这个 example 恰好是这样一种情况：来自不同 nodes 的两个 messages 正在 racing，以到达同一个 node。

例如，在 [MapReduce bug #5358](https://issues.apache.org/jira/browse/MAPREDUCE-5358) 中，一个 application master 向正在 running 一个 speculative task 的 node manager sends 一个 kill message，因为这个 task 的另一个 copy 已经 finished。然而，在这个 message 被 node manager received 之前，node manager 的 task 就 completes，导致一个 complete message 被 sent 给 application master，进而导致一个 exception，因为一个 `complete` message 是在 task 已经 completed 之后才被 received 的。

#### Message-compute race（消息与计算之间的竞态）

一个 example 是 [MapReduce bug# 4157](https://issues.apache.org/jira/browse/MAPREDUCE-4157)，其中 application master 向 resource manager unregisters。然后，application master 进行 cleans up，但这个 clean-up 会与 resource manager 通过 node managers 向 application 的 containers sending kill messages 的过程 races against，导致 application master 被 killed。请注意，这被 classified 为一个 race，而不是一个 atomicity bug；我们稍后会谈到这一点。

Compute-compute races 也可能发生，但它们不在这项 study 的 scope 之内，因为这项 study 只研究 distributed concurrency bugs。

#### Atomicity violation（原子性违例）

在这项 study 中，atomicity bugs 被 defined 为“每当一个 message 在一组 events 的中间 comes，而这组 events 是一个 local computation 或 global communication；但不包括 message 在这些 events 之前或之后 comes 的情况”。根据这个 definition，我们上面看到的 message-compute race 不是一个 atomicity bug，因为即使 message 在 "computation" started 之前 came，它仍然会是一个 bug。这个 definition 也意味着，在必须是 atomic 的 block 内部发生的 hardware failures 不被视为 atomicity bugs。

我能理解为什么要把那些 bugs define 为不同 types 的 bugs，但我觉得这有点违反直觉，因为我认为这些全都是不同种类的 atomicity bugs：它们都是由于 breaking up 某个需要是 atomic 的东西而造成的不同 bugs。

无论如何，按照这项 study 的 definition，[MapReduce bug #5009](https://issues.apache.org/jira/browse/MAPREDUCE-5009) 是一个 atomicty bug。一个 node manager 正在向 HDFS committing data。resource manager kills 这个 task，而这不会导致 commit state change。每当这个 node 尝试 rerun 这个 commit task 时，task 都会被 application manager killed，因为它认为已经有一个 commit 正在进行。

#### Fault timing（故障时序）

fault 被 defined 为一种 "component failure"，例如 crash、timeout 或 unexpected latency。paper 中有一处提到“诸如 machine crashes 之类的 hardware faults”，这似乎表明，某些可以被视为 software faults 的 faults，在这项 study 中被 defined 为 hardware faults。

总之，在这项 study 中，fault-timing issue 的一个 example 是 [MapReduce bug #3858](https://issues.apache.org/jira/browse/MAPREDUCE-3858)。一个 node manager 在 committing results 时 crashes。当这个 task 被 re-run 时，后续所有 commit 尝试都会 fail。

#### Reboot timing（重启时机）

在这项 study 中，reboots 被 classified 为与其他 faults 不同的类别。[MapReduce bug #3186](https://issues.apache.org/jira/browse/MAPREDUCE-3186) 展示了一个 reboot bug。

一个 resource manager 将一个 job sends 给一个 application master。如果 resource manager 在 application master 将一个 commit message sends 回 resource manager 之前被 rebooted，resource manager 就会 loses 它的 state 并 throws an exception，因为它正在 getting 一个 unexpected complete message。

他们的一些主要 findings 如下：

#### 所 examined 的 bugs 中，47% led to latent failures

与那篇发现所 examined 的 multithreading bugs 中有 15% 是 latent failures 的 DSN' 10 paper 相比，这是一个相当大的 difference。这有可能是一个 real difference，而不只是 confounding variable 所致，但很难从 data 中判断。

这与关于“local” concurrency bugs 的 studies 所发现的结果有很大 difference。我想知道，其中有多少仅仅是因为[人们大多甚至懒得对 non-distributed software 中与 hardware faults 有关的 bugs 进行 filing 和 fixing](http://danluu.com/file-consistency/#error-frequency)。

#### 所 examined 的 bugs 中，64% 是由单个 message 的 timing 所 triggered 的

44% 是 ordering violations，20% 是 atomicity violations。此外，> 90% 的 bugs involved 三个 messages（或更少）。

所 examined 的 bugs 中，32% 源于 fault 或 reboot timing。请注意，就这项 study 而言，一个 breaks up 本应是 atomic 的 block 的 hardware fault 或 reboot，并不被视为 atomicity bug——这里的 atomicity bugs 指的是 message 在需要是 atomic 的 computation 进行到中间时 arrives 的 bugs。

#### 70% 的 bugs 有 simple fixes

30% 通过 ignoring 那个 badly timed message 得到了 fixed，40% 通过 delaying 或 ignoring 那个 message 得到了 fixed。

#### Bug causes（缺陷成因）？

在 reviewing 这些 bugs 后，作者提出了一些会 lead to bugs 的 common fallacies：

1.  一个 hop 比两个 hops 更 faster
2.  零个 hops 比一个 hop 更 faster
3.  Atomic blocks 不会被 broken

关于 (3)，作者指出，不只是 hardware faults 或 reboots 会 break up atomic blocks——systems 也可以 send 会 break up 一个 atomic block 的 kill 或 pre-emption messages。我在 post-mortems 中经常见到、但这里没有列出的一种 fallacy，大意是“[bad nodes 显然就是 bad 的](https://en.wikipedia.org/wiki/Byzantine_fault_tolerance)”。一个经典例子是，某个 system 开始通过迅速 dropping queries 来“handling”它们，导致一个 load balancer 将 traffic shift 到那个 bad node，因为它 handling traffic 的速度实在太快了。

在这类 bugs 中，我最喜欢的一个来自 actual system 的例子发生在一个 ring-based storage system 中，其中的 nodes 可以对各自的 neighbors 做 health checks，并在 health check fails 时宣告应当将这些 neighbors dropped。一个 node 出了问题，dropped 了它所有的 storage，并开始将它的 neighbors reporting 为 bad nodes。它的 neighbors 注意到这个 bad node 是 bad 的，但由于这个 bad node 已经 dropped 了所有的 storage，它快得惊人，能在那些 good neighbors report 这个 bad node 之前先 report 它们。在 ejecting 它的 immediate neighbors 后，bad node 获得了新的 neighbors，并与这些新 neighbors raced，又因相同的原因 winning。这个过程不断 repeated，直到整个 cluster died。

### Tools（工具）

#### Mace（工具名称）

一组帮助你 build distributed systems 的 language extensions（基于 C++）。Mace 有一个 model checker，可以 check messages 的所有 possible event orderings，其间 interleaved 着 crashes、reboots 和 timeouts。Mace model checker 确实是 available 的，但据我所知，它要求使用 Mace framework，而大多数 distributed systems 都不是用 Mace written 的。

#### Modist（工具名称）

另一个 checks 不同 orderings 的 model checker。它仅 Runs independent actions 的一个 interleaving（partial order reduction），以避免 checking redundant states。它还会 interleaves timeouts。与 Mace 不同，它不会 inject reboots。看起来并不 available。

#### Demeter（工具名称）

与 Modist 类似，它也是一个 injects 相同类型 faults 的 model checker。它 Uses 一种不同的 technique 来 reduce the state space，我不知道该如何简洁地概括这种 technique。详情请参阅 paper。看起来并不 available。用 Google 搜索 Demeter，找到的是一些用于 model X-ray absorption 的 software？

#### SAMC（工具名称）

又一个 model checker。它可以 inject 多个 crashes 和 reboots。它利用对 system 的一些了解来避免 redundant re-orderings（例如，如果一系列 messages 对 reboot 被 injected 的时机是 invariant 的，system 就会尝试避免在每个 message 之间都 injecting 那个 reboot）。看起来并不 available。

#### Jepsen（工具名称）

与 non-distributed concurrency bugs 的情况一样，关于 academic tools 的 literature 非常多，其中大多数似乎都是研究生写的、尚未 made available 的 code。

当然还有 Jepsen，它没有任何相关的 academic papers，但它对现实世界的影响可能比其他任何一个 tools 都大，因为[它确实是 available 且有人 maintained 的](https://github.com/aphyr/jepsen)。还有 [chaos monkey](https://github.com/Netflix/SimianArmy/wiki/Chaos-Monkey)，但如果我的理解没错，与这里列出的其他 tools 不同，它不会尝试 create reproducible failures。

### Conclusion（结论）

是不是到这里就该有个 conclusion 了？我没有 conclusion。我们看了一些 literature，了解到了一些关于 bugs 的有趣信息，但这些信息未必能付诸行动。我们读到了一些有趣、却实际上并不 available 的 tools。另外，也有一些基于旧 techniques 的 tools，它们既 available 又有用。

例如，clang 的 TSan 中利用“happens-before”来 find data races 的想法，已经有很长的历史了。有[一篇 2003 paper](http://www.cs.columbia.edu/~junfeng/10fa-e6998/papers/hybrid.pdf) 讨论了“将两种此前已知的 race detection techniques——lockset-based detection 和 happens-before-based detection——combining，以 obtain 比单独使用 lockset-based detection 更少的 false positives”。这实际上就是 TSan v1 所做的，但到了 TSan v2，他们意识到，如果只使用 happens-before，这个 tool 的影响会更大，因为这样可以 avoids false positives，这意味着人们真的会使用这个 tool。不过，这样的工作不太可能变成一篇被 cited 无数次的 paper。对于看过 [afl](http://lcamtuf.coredump.cx/afl/README.txt) 如何 works 的人来说，这个故事应该很耳熟。AFL 是 emintently practical 的，而且对现实世界产生了非常大的影响，主要靠的是避开近期 literature 中那些花哨的 techniques。

如果你一定要有个 conclusion，那么也许 conclusion 就是：像 Kyle Kingsbury 或 Michal Zalewski 这样的个人，对整个行业产生了超乎寻常的影响；而你大概也可以在 testing 中选择一个尚未得到充分关注的领域，对整个行业产生大得出奇的影响。

[Rose Ames](https://github.com/rose) 让我多讲一些“大公司”的故事，所以接下来这些故事，就是要解释为什么我有一阵子没发博客了。直接原因是，我的 VP 一直在收到对我写作的负面评价。不过，这背后的原因说来话长。其中一部分是常见的情况：我本人收到的评价绝大多数都很正面，但我的经理收到的评价却正好相反，因为仅仅由于喜欢某人的文章就给对方经理发邮件，是件挺奇怪的事；但如果对方的文章真的触动了你的某根神经，你就可能会发封邮件。

这解释了为什么我的管理链中有人会收到有关我写作的邮件，却没有解释为什么那些邮件会发给我的 VP。原因是，我几个月前换了团队，而原本打算转入的部门招人超额，已经没有人员编制了。关于他们究竟超招了多少人，我听到的数字互相矛盾，从 10 或 20 人，到 10% 或 20% 都有（那个部门相当大，10% 会远远超过 20 人）；对于为什么会发生这种情况，听到的说法也互相矛盾（无心之失，还是某个小组意识到即将收紧招聘，于是尽可能多招人，把部门其余部分的招聘名额都占走）。总之，不知出于什么原因，我原本要去的部门至少多招了一个人，随后冻结了招聘。由于我的新经理没法把我招进那个部门，他就转到了一个还有空余人员编制的部门，再把我招进那个新部门。新部门碰巧是销售部门，也就是说，严格来讲我现在是做销售的；这对我的日常生活有些影响，因为有一些资源和技术讲座只有产品团队的人才能访问，不过那是另一个故事了。总之，出于一些我也不完全理解的原因，我比新经理更早加入那个部门，而在组织架构图更新之前的几个月里，我一直被显示为临时挂在 VP 名下，这意味着，任何想给我经理发封邮件的人，都会在通讯录里查找我，结果误把邮件发给了我的 VP。

单看每一封邮件，似乎都不是什么大事，但由于我和 VP 的接触不多，而且我不希望他只知道我是那个写东西会招来公司内部反对的人，所以我暂停写博客了一阵子。我当然也不希望自己的经理这样看我，但我和经理的交流足够频繁，至少不会只因这件事而被他记住。

我也在想，相比以前的雇主，在现在这家公司，是不是更容易出现给我的经理/VP 发这种邮件的情况。在其他公司，我从来没遇到过这种事（据我所知），但这里发生的总次数也足够少，可能只是巧合。

不过话说回来，我刚刚在读一个很有洞见的内部博客的往期文章时，碰到一则说明，其中提到，那个系列的博文之所以在内部发布，是因为作者发表了与官方口径相矛盾的文章，遭到了 [Sinofsky](https://news.ycombinator.com/item?id=11761437) 的责难，最终作者同意，凡是涉及 Sinofsky 职责范围的评论，都发邮件给 Sinofsky，而不再公开发表。不过，现在 Sinofsky 已经离开了，作者便想在内部分享那些原本会写成博文的邮件。

这种事在这里似乎并非罕见的偶发事件。就在我看到有关 Sinofsky 那件事的同时，我还碰到了一场讨论，争论一位 PM 是否有权要求某人删除应用商店中的负面评价。显然，一位 PM 发现有人在某个应用商店里给自己的产品打了差评，于是给评价者发邮件，告诉对方必须删除那条评价。不清楚那位 PM 是怎么发现评价者是我们公司员工的（难道每发现一条差评，他们都会去内部通讯录里搜索一下？），但他们不知怎么就是发现了，然后提出了要求。大多数人认为那位 PM 越界了，但除了那位 PM 之外，也确实有一些人认为，员工不应该在公开场合说任何可能被解读为对公司不利的话。

我感觉自己现在见到的这类事情，比在其他公司时更多，但这家公司实在太大了，很难判断任何人的个人经历是否具有普遍性。总之，既然现在组织架构图已经显示我向真正的经理汇报，我大概会重新开始写博客，也许我的经理会因此收到一些邮件。也许不会。

_感谢 Leah Hanson、David Turner、Justin Mason、Joe Wilder、Matt Dziubinski、Alex Blewitt、Bruno Kim Medeiros Cesar、Luke Gilliam、Ben Karas、Julia Evans、Michael Ernst 和 Stephen Tu 提供 comments/corrections。_

* * *

1.  前提是你打算 debug bugs。我认识一些在 startups 工作的人，他们会放弃那些看起来需要花几个小时以上才能 debug 的 bugs，因为他们的 todo list 已经足够长，实在抽不出这个时间。考虑到他们面临的 tradeoffs，这也许是正确的决定，但并不是对每个人来说都正确。[\[返回\]](https://danluu.com/concurrency-bugs/#fnref:S)
2.  US patent law 有件有意思的事：如果你 willfully infringing on a patent，就得支付 treble damages。这带来的一个直接结果是，我的三家全职雇主中有两家都非常强烈地建议我不要阅读 patents，所以我会避免阅读那些并非明显 frivolous 的 patents。我说的 frivolous，并不是指那些针对显而易见、任何 programmer 都可能独立发现的东西的 patents，因为这类 patents 往往仍会被 upheld 为 valid。我指的是针对[如何荡秋千](https://www.google.com/patents/US6368227)之类事情的 patents。[\[返回\]](https://danluu.com/concurrency-bugs/#fnref:P)
3.  我理解导致这种情况的 incentives，也不怨 researchers 通过顺应这些 incentives 来追求事业上的成功，但作为[一个地位卑微的 practitioner](http://sei.pku.edu.cn/~yaoguo/PhDReading07/parnas-review.pdf)，如果这些 incentives 能有所不同，那确实会很好。[\[返回\]](https://danluu.com/concurrency-bugs/#fnref:I)