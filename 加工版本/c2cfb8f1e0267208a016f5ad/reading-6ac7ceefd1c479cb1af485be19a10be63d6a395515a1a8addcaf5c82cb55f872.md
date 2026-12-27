# 文件很难搞｜Files are hard

---

## 正文

我已经好几年没用 desktop email client 了。它们没有一个能 handle 我收到的 email 的 volume，而不至少偶尔 corrupting 我的 mailbox。Pine、Eudora 和 outlook 都曾 corrupted 我的 inbox，迫使我从 backup 进行 restore。为什么 desktop mail clients 会比 gmail 更不 reliable，尽管我的 gmail account 不仅 handles 的 email 比我在 desktop clients 上收到过的还多，而且还允许从全球多个地点 simultaneous access？Distributed systems 有一种不公平的优势，因为它们能以 desktop clients 做不到的方式 robust against total disk failure，但我遇到的 file corruption 问题没有一个源于 total disk failure。为什么我使用 desktop applications 的经历如此糟糕？

那么，可能 occur 哪些 failures 呢？Crash consistency（即使发生 crash 也 maintaining consistent state）大概是最容易考虑的 property，因为我们可以假定，从 filesystem 到 disk，一切都 works correctly；我们先考虑这一点。

### Crash Consistency（崩溃一致性）

Pillai et al. 在 OSDI '14 上有一篇 [paper](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-pillai.pdf) 和一次 [presentation](https://www.usenix.org/sites/default/files/conference/protected-files/osdi14_slides_pillai.pdf)，专门讨论在不发生 corruption 或 data loss 的情况下 save data 究竟有多难。

我们来看一个简单的 example，看看要以 robust against a crash 的方式 save data，需要做些什么。假设我们有一个 file，其中 contains 的 text 是 `a foo`，而我们想 update 这个 file，使其 contain `a bar`。pwrite function 看起来正是为这件事 designed 的。它 takes 一个 file descriptor、我们想 write 的内容、一个 length 和一个 offset。因此，我们可能会尝试

```
pwrite([file], “bar”, 3, 2)  // write 3 bytes at offset 2
```

会发生什么？如果一切顺利，这个 file 将 contain `a bar`，但如果在 write 期间发生 crash，我们可能得到 `a boo`、`a far`，或任何其他 combination。请注意，你可能应该把它看作一个关于 sectors 或 blocks、而非 chars/bytes 的 example。

如果我们想要 atomicity（也就是最终得到的要么是 `a foo`，要么是 `a bar`，而没有任何中间情况），一种 standard technique 是在一个 [undo log](http://www.cburch.com/cs/340/reading/log/index.html) file 中，为即将 change 的 data 制作一个 copy，modify 那个“真正的” file，然后 delete 这个 log file。如果发生 crash，我们可以从 log 进行 recover。我们可能会 write 出类似这样的内容

```
creat(/dir/log);
write(/dir/log, “2,3,foo”, 7);
pwrite(/dir/orig, “bar”, 3, 2);
unlink(/dir/log);
```

这应该能通过 undo log 实现从 crash 中 recovery，而不发生 data corruption，至少在我们使用 `ext3`，并且确保以 `data=journal` 来 mount 我们的 drive 时如此。但如果我们和大多数人一样，使用的是 default[1](https://danluu.com/file-consistency/#fn:D)，那就没这么幸运了——在 default `data=ordered` 下，`write` 和 `pwrite` syscalls 可以被 reordered，导致对 `orig` 的 write 发生在对 log 的 write 之前，这就违背了设置 log 的目的。我们可以 fix 这一点。

```
creat(/dir/log);
write(/dir/log, “2, 3, foo”);
fsync(/dir/log);  // don't allow write to be reordered past pwrite
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
```

这应该能强制事情按照 correct order 发生，至少在我们使用带有 `data=journal` 或 `data=ordered` 的 ext3 时如此。如果我们使用 `data=writeback`，那么在向 log 进行 `write` 或 `fsync` 期间发生的 crash，可能使 `log` 处于这样一种 state：filesize 已经为“bar”的 write 而被 adjusted，但 data 尚未被 written，这意味着 log 将 contain random garbage。这是因为在 `data=writeback` 下，metadata 会被 [journaled](https://en.wikipedia.org/wiki/Journaling_file_system)，但 data operations 不会，这意味着 data operations（比如向 file 中 writing data）相对于 metadata operations（比如为了 write 而 adjusting 一个 file 的 size）并不是 ordered 的。

我们可以在 creating 这个 log file 时，向其中 adding 一个 checksum，以此 fix 这一点。如果 `log` 的 contents 不 contain 一个 valid checksum，我们就知道自己遇到了上面描述的情况。

```
creat(/dir/log);
write(/dir/log, “2, 3, [checksum], foo”);  // add checksum to log file
fsync(/dir/log);
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
```

这是 safe 的，至少在 ext3 目前的 configurations 上如此。但对于一个 filesystem 而言，最终处于 log 从未被 created 的 state 是 legal 的，除非我们向 parent directory 发出一个 fsync。

```
creat(/dir/log);
write(/dir/log, “2, 3, [checksum], foo”);
fsync(/dir/log);
fsync(/dir);  // fsync parent directory of log file
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
```

这应该能在任何 Linux filesystem 上 prevent corruption，但如果我们想确保 file 确实 contains “bar”，就还需要在最后再进行一次 fsync。

```
creat(/dir/log);
write(/dir/log, “2, 3, [checksum], foo”);
fsync(/dir/log);
fsync(/dir);
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
fsync(/dir);
```

只要我们假定 `fsync` 确实 flushes to disk，这就会带来 consistent behavior，并 guarantees 我们的 operation 在 completed 之后确实 modifies 了 file。OS X 和某些 versions 的 ext3 有一种实际上并不 flush to disk 的 fsync。OS X 需要 `fcntl(F_FULLFSYNC)` 才能 flush to disk，而某些 versions 的 ext3 作为一种 optimization，只有在 [inode](https://en.wikipedia.org/wiki/Inode) changed 时才 flush to disk（对于向同一个 file 进行的 writes，这最多每秒才会发生一次，因为 inode mtime 具有 one second granularity）。

即使我们假定 fsync 向 disk 发出一个 flush command，有些 disks 也会 ignore flush directives，原因和 OS X 及某些 versions 的 ext3 上 fsync 被削弱的原因一样——为了在 benchmarks 中显得更好。如何 Handling 这一点超出了本文的范围，但 [Rajimwale et al. DSN '11 paper](http://www.researchgate.net/profile/Vijay_Chidambaram/publication/220958003_Coerced_Cache_Eviction_and_discreet_mode_journaling_Dealing_with_misbehaving_disks/links/54d0f0190cf29ca811040c8a.pdf) 及相关 work 涵盖了这个问题。

### Filesystem semantics（文件系统语义）

当作者们 examined ext2、ext3、ext4、btrfs 和 xfs 时，他们发现，为了 preserve consistency，code 必须如何被 written，在这些 filesystem 之间存在很大的 differences。他们 wrote 了一个 collects block-level filesystem traces 的 tool，并用它来 determine 哪些 properties 对特定 filesystems 不 hold。作者们谨慎地指出，他们只能 determine properties 何时不 hold——如果他们没有发现某个 property 的 violation，并不 guarantee 该 property 就 holds。

![不同的 filesystems 具有非常不同的 properties](https://danluu.com/images/file-consistency/fs_properties.webp)

Xs indicate 某个 property 被 violated。atomicity properties 基本上就是你预期的那样，例如，single sector overwrite 没有 X，意味着 writing 一个 single sector 是 atomic 的。作者们指出，single sector overwrite 的 atomicity 有时来自他们使用的 disks 的某个 property，而在某些 disks 上 running 这些 filesystems，并不能给你 single sector atomicity。ordering properties 也基本符合你从其名称得到的预期，例如，“Overwrite -> Any op”这一 row 中的一个 X，意味着一个 overwrite 可以与某个 operation 一起被 reordered。

他们在 created 一个用于 test filesystem properties 的 tool 之后，又 created 了一个 tool，来 check 是否有 applications rely on 任何可能 incorrect 的 filesystem properties。因为 invariants 是 application specific 的，作者们为每一个被 tested 的 application 都 wrote 了 checkers。

![一切都坏了](https://danluu.com/images/file-consistency/program_bugs.webp)

作者们在大多数被 tested 的 applications 中都 find 了问题，包括那些你真的希望能正常工作的东西，比如 LevelDB、HDFS、Zookeeper 和 git。在一次演讲中，一位作者指出，sqlite 的 developers 对这些问题有非常深刻的理解，但即便如此，也不足以 prevent 所有 bugs。那位演讲者还指出，version control systems 在这方面尤其糟糕，而且 developers 的态度相当松懈，使得作者们很容易在他们的 tools 中 find 大量问题。最常见的 error 类别，是 incorrectly assuming syscalls 之间存在 ordering。第二常见的 error 类别，是 assuming syscalls 是 atomic[2](https://danluu.com/file-consistency/#fn:A) 的。这些从根本上说，和人们在进行 multithreaded programming 时遇到的是同样的问题。对 re-ordering behavior 进行 Correctly reasoning，并正确地 inserting barriers，是很难的。但尽管 shared memory concurrency 被认为是一个需要极其谨慎对待的难题，writing to files 却没有受到同样的对待，即使它实际上在很多方面更难。

这里需要注意的是，虽然 btrfs 的 semantics 并不 inherently 比 ext3/ext4 更不 reliable，但在 btrfs 之上，有多得多的 applications 会 corrupt data，因为 developers 不习惯针对允许 directory operations 被 reordered 的 filesystems 来 coding（ext2 也许是最近一个允许那种 reordering 的、被广泛使用的 filesystem）。当人们开始使用具有 byte-level atomicity 的 NVRAM drives 时，我们大概也会看到类似程度的 bug exposure。人们几乎总是只 run 一些 tests，看看是否能正常工作，而不是确保自己 coding 所依据的是 POSIX filesystem 中 legal 的行为。

Hardware memory ordering semantics 通常有[完善的文档说明](https://danluu.com/new-cpu-features/#memory-concurrency)，使人很容易精确地 determine 哪些 operations 可以与哪些其他 operations 一起被 reordered，以及哪些 operations 是 atomic 的。相比之下，下面是 [ext manpage](http://man7.org/linux/man-pages/man5/ext4.5.html) 对它的三种 data modes 的说明：

> journal：所有 data 都会先被 committed 到 journal 中，然后才被 written 到 main filesystem 中。
> 
> ordered：这是 default mode。所有 data 都会先被 forced directly out 到 main file system，然后其 metadata 才被 committed 到 journal 中。
> 
> writeback：Data ordering 不会被 preserved——data 可能在其 metadata 已被 committed 到 journal 之后，才被 written 到 main filesystem 中。**据传这是** highest-throughput option。它 guarantees internal filesystem integrity，但它可能允许 old data 在 crash 和 journal recovery 之后出现在 files 中。

这个 manpage 居然真的引用了传闻。这就是我们现有 documentation 的水平。如果回头看我们的 example，其中我们必须 add 一个 `fsync`，位置在 `write(/dir/log, “2, 3, foo”)` 和 `pwrite(/dir/orig, 2, “bar”)` 之间，以 prevent reordering，我不认为从 manpage 的描述中能明显看出 `fsync` 的必要性。如果你看上面的 hardware memory ordering “manpage”，它明确地 defines 了 ordering semantics，而且它当然不依赖传闻。

这并不是说 filesystem semantics 在任何地方都没有文档说明。通过 [lwn](http://lwn.net/) 和 LKML，是有可能较好地了解其运作方式的。但翻查所有这些内容足够困难，以至于[人们对其运作方式进行漫长而不确定的讨论](http://austingroupbugs.net/view.php?id=672)仍然相当常见。外面流传的很多信息是错误的，而且即使某些信息在发布时是正确的，也常常会过时。

翻查存档时，我经常看到有人引用一篇 2005 年的帖子，以支持这样的说法：OS X `fsync` 与 Linux `fsync` 相同，而且 OS X `fcntl(F_FULLFSYNC)` 甚至比 Linux 上任何可用的东西都更 safe。即使在当时，我也不认为这对 2.4 kernel 成立，尽管它对 2.6 kernel 成立。但从大约 2008 年开始，使用 ext3 的 Linux 2.6 会对每次 fsync 都执行一次 full flush to disk（前提是 disk 支持，而且 filesystem 没有被特别 configured 为 barriers off）。

另一个问题是，你也经常会看到[这样的](http://lkml.iu.edu/hypermail/linux/kernel/0908.3/01481.html)对话：

**Dev 1**：就我个人而言，我关心 metadata consistency，而 ext3 documentation 表明 journal 会 protects 其 integrity。但在 broken storage devices 上并非如此，你仍然需要在那里 run fsck。  
**Dev 2**：正如 ext3 的作者们多年来多次说过的，无论如何，你仍然需要 periodically run fsck。  
**Dev 1**：这在哪里有文档说明？  
**Dev 2**：linux-kernel mailing list 的存档里。  
**Dev 3**：大概在 6-8 年前，我发过的 e-mail 帖子里。

这在哪里有 documented？哦，在 6-8 年前的某篇 mailing list post 里（也就是距今 12-14 年前）。我并不是想挑 filesystem devs 的毛病。与 LKML 的名声相比，我读过的那些帖子中的 fs devs 都相当有礼貌；他们慷慨地花费大量时间回答基本问题，而 expert fs devs 对提问者的耐心也令我印象深刻，但对外人来说，要翻遍十五年的 mailing list postings，弄清哪些仍然 valid、哪些已经 obsoleted，实在很难！

在他们的 OSDI 2014 talk 中，我们正在讨论的这篇 paper 的 authors 提到，当他们 reported 自己发现的 bugs 时，developers 往往会回答“POSIX 不允许 filesystems 那样做”，却无法指出任何具体的 POSIX documentation 来支持自己的说法。如果你关注过 Kyle Kingsbury 的 Jepsen 工作，这听起来可能很熟悉，只不过 devs 回答的是“filesystems 不会那样做”，而不是“networks 不会那样做”。考虑到外面有那么多错误信息，我觉得这是可以理解的。我自己并不是 filesystem dev，如果这篇文章中连一个 bug 都没有，我反而会有些惊讶。

### Filesystem correctness（文件系统正确性）

我们在 correctly saving data 这件事上已经遇到了大量 complexity，而这还只是触及了其中的皮毛。到目前为止，我们一直 assumed disk 能够 works properly，或者至少 filesystem 能够通过 [SMART](https://en.wikipedia.org/wiki/S.M.A.R.T.) 或其他某种 monitoring 来 detect disk 何时出现 error。在开始深入了解之前，我一直以为情况就是如此，但这个 assumption 结果完全是错的。

[Prabhakaran et al. SOSP 05 paper](http://research.cs.wisc.edu/wind/Publications/iron-sosp05.pdf) 相当详细地 examined 了 filesystems 如何 respond to disk errors。他们 created 了一个 fault injection layer，使他们能够 inject disk faults，然后 ran 诸如 `chdir`、`chroot`、`stat`、`open`、`write` 等，看看会发生什么。

在 ext3、reiserfs 和 NTFS 之中，reiserfs 最擅长 handling errors，而且它似乎是唯一一个在 design 期间将 errors 视为 first class citizens 的 filesystem。它在 reads 时向 user propagating errors，以及在 write failures 时 calling `panic`，基本上做得 consistent；后者会 triggers 一个 restart 和 recovery。这项 general policy 使 filesystem 能够 gracefully handle read failure，并在 write failures 时 avoid data corruption。不过，authors 发现了不少 inconsistencies 和 bugs。例如，reiserfs 不会 correctly handle indirect blocks 上的 read errors，而且会 leaks space；此外，某种特定类型的 write failure 不会 prevent reiserfs updating journal 和 committing transaction，这可能 result in data corruption。

Reiserfs 已经算是好的情况了。authors 发现，ext3 在大多数情况下 ignored write failures，而对于 read failures，它在大多数情况下会使 filesystem 变为 read-only。这看起来几乎与你想要的 policy 完全相反。Ignoring write failures 很容易 result in data corruption，而如果 read error 是 transient error，那么将 filesystem remounting 为 read-only 就是反应过度了（transient errors 很常见）。此外，ext3 在这三个 filesystems 中做的 consistency checking 最少，也最有可能不 detect error。在一次 presentation 中，其中一位 author 提到，ext3 code 中有很多地方没有 handled errors，却写着诸如“我真希望这里不会发生 write error”这样的 comments。

NTFS 则介于两者之间。authors 发现，它 built in 了许多 consistency checks，而且在向 user propagating errors 方面做得相当不错。不过，与 ext3 一样，它也 ignores write failures。

这篇 paper 对具体的 failure modes 有更多详细内容，但由于许多 bugs 已经 fixed，这些细节主要具有历史意义。

如果能看到这篇 paper 的更新版本，那就太好了。在一次 presentation 中，有位听众问是否有更新的信息。presenter 回答说，他们也很想知道现在的情况，但在 academia 中很难开展这类工作，因为 grad students 不想重复别人已经做过的工作，考虑到他们面对的 incentives，这也相当合理。开展 replications 需要大量工作，往往几乎与原来的 paper 一样多，而 replications 通常只能带来很少、甚至完全没有 academic credit。在许多情况下，incentives 与产生 real world impact 严重脱节，这就是其中之一。

[Gunawi et al. FAST 08](http://usenix.org/legacy/event/fast08/tech/full_papers/gunawi/gunawi_html/index.html) 是另一篇很值得在今天 replicated 的 paper。这篇 paper 延续了我们刚刚看过的那篇 paper，examines 不同 file systems 中的 error handling code，使用一个 simple static analysis tool 来查找 errors 被 thrown away 的情况。这篇 paper 对 Being thrown away 的 defined 非常宽松 --- 像下面这样的 code

```
if (error) {
    printk(“I have no idea how to handle this error\n”);
}
```

被认为是 _没有_ throwing away 这个 error。如果 program 的 execution flow 不 depend on 某个 returns error code 的 function 所 returned 的 error code，那么 Errors 就被认为是 ignored。

借助那个 tool，他们发现，大多数 filesystems 都会 drop 大量 error codes：

<table><tbody><tr><td><span></span></td><td colspan="2"><span></span><span><b>按 % Broken</b></span></td><td colspan="2"><span></span><span><b>按 Viol/Kloc</b></span></td></tr><tr><td><span></span><p><span>Rank</span></p></td><td><span>FS</span></td><td><span>Frac.</span></td><td colspan="2"><span>FS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Viol/Kloc</span></td></tr><tr><td><span></span><p><span>1</span></p></td><td><span>IBM JFS</span></td><td><span>24.4</span></td><td><span>ext3</span></td><td><span>7.2</span></td></tr><tr><td><span></span><p><span>2</span></p></td><td><span>ext3</span></td><td><span>22.1</span></td><td><span>IBM JFS</span></td><td><span>5.6</span></td></tr><tr><td><span></span><p><span>3</span></p></td><td><span>JFFS v2</span></td><td><span>15.7</span></td><td><span>NFS Client</span></td><td><span>3.6</span></td></tr><tr><td><span></span><p><span>4</span></p></td><td><span>NFS Client</span></td><td><span>12.9</span></td><td><span>VFS</span></td><td><span>2.9</span></td></tr><tr><td><span></span><p><span>5</span></p></td><td><span>CIFS</span></td><td><span>12.7</span></td><td><span>JFFS v2</span></td><td><span>2.2</span></td></tr><tr><td><span></span><p><span>6</span></p></td><td><span>MemMgmt</span></td><td><span>11.4</span></td><td><span>CIFS</span></td><td><span>2.1</span></td></tr><tr><td><span></span><p><span>7</span></p></td><td><span>ReiserFS</span></td><td><span>10.5</span></td><td><span>MemMgmt</span></td><td><span>2.0</span></td></tr><tr><td><span></span><p><span>8</span></p></td><td><span>VFS</span></td><td><span>8.4</span></td><td><span>ReiserFS</span></td><td><span>1.8</span></td></tr><tr><td><span></span><p><span>9</span></p></td><td><span>NTFS</span></td><td><span>8.1</span></td><td><span>XFS</span></td><td><span>1.4</span></td></tr><tr><td><span></span><p><span>10</span></p></td><td><span>XFS</span></td><td><span>6.9</span></td><td><span>NFS Server</span></td><td><span>1.2</span></td></tr></tbody></table>

他们在 ignored errors 旁发现的 Comments 包括：“我们应该 pass 任何 errors back 吗？”、“Error，skip block，然后听天由命。”、“没有办法向 user space reporting 从 ext3\_mark\_inode\_dirty() returned 的 error。所以 ignore 它。”、“Note：todo：log error handler。”、“我们对这里的 error 无能为力。”、“此时就 ignore errors 吧。除了试着继续下去，我们什么也做不了。”、“Retval 被 ignored 了？”以及“Todo：handle failure。”

有一点需要注意：在许多情况下，ignoring error 与其说本身就是 bug，不如说是 architectural issue 的 symptom（例如，ext3 在 checkpointing 期间 ignored write errors，是因为它没有任何 recovery mechanism）。但即便如此，这些 papers 的 authors 仍然发现了许多真正的 bugs。

### Error recovery（错误恢复）

每个得到广泛使用的 filesystem 都有会在 error conditions 下造成问题的 bugs，这就带来了两个问题。recovery tools 能否 robustly fix errors，以及 errors 多久 occur 一次？它们如何处理这些问题的 recovery？[Gunawi et al. OSDI 08 paper](http://usenix.org/legacy/events/osdi08/tech/full_papers/gunawi/gunawi_html/index.html) 考察了这一点，发现 fsck——一个用于 checking 和 repairing file systems 的 standard utility——“以 incorrect order 对某些 pointers 进行 checks and repairs . . . 此后 file system 甚至可能是 unmountable 的”。

到这里，我们知道，即使 underlying filesystem 是 correct 的，要以确保 files 的 robustness 的方式 write files 也相当困难；underlying filesystem 会有 bugs；而尝试 repair filesystem 的 corruption，可能会进一步 damage 它，甚至 destroy 它。errors 多久 happen 一次？

### Error frequency（错误频率）

[Bairavasundaram et al. SIGMETRICS '07 paper](http://bnrg.eecs.berkeley.edu/~randy/Courses/CS294.F07/11.1.pdf) 发现，取决于具体的 model，在两年内，5% 到 20% 的 disks 会有至少一个 error。有意思的是，其中许多都是 isolated errors——有 errors 的 disks 中，38% 只有单个 error，80% 的 errors 少于 50 个。[一项后续 study](https://www.usenix.org/legacy/events/fast08/tech/full_papers/bairavasundaram/bairavasundaram_html/main.html) 考察了 corruption，发现每年有 .5% 的 disks 发生了只能通过 checksumming 才 detected 的 silent data corruption，其中一个极差的 model 在一年内有 4% 的 disks 出现 corruption。

还值得注意的是，他们发现，某些 disk models 的 disks 之间，error rates 具有非常高的 locality。例如，有一个 disk model 在某个特定 sector 中的 error rate 非常高，使得许多形式的 RAID 对 redundancy 几乎毫无用处。

这也是一项很值得看到 replicated 的 study。[大多数关于 disk 的 studies 都关注整个 disk 的 failure rate](https://www.backblaze.com/blog/hard-drive-reliability-q3-2015/)，但如果你担心的是 data corruption，那么 non-failed disks 中的 errors 比 disk failure 更令人担忧，因为 disk failure 很容易 detect 和 mitigate。

### Conclusion（结论）

Files 很难处理。[Butler Lampson 曾说过](https://danluu.com/butler-lampson-1999/#parallelism)，当他们在 PARC 想出 threads、locks 和 condition variables 时，他们以为自己正在 creating 一种任何人都能使用的 programming model，但如今已有几十年的 evidence 表明他们错了。我们已经积累了大量 evidence，表明人类非常不擅长 reasoning about 这类问题，而这些问题与你 writing correct code 来同现有 filesystems 进行 interact 时遇到的问题非常相似。Lampson 建议，已知最好的 general purpose solution，是把你所有的 parallelism 都 package up 到一个尽可能小的盒子里，然后找个高手来 write 盒子里的 code。换到 filesystems 上，这就 equivalent to 说，作为 application developer，writing to files safely 已经难到应该通过某种 library 和/或 database 来完成，而不是直接 making syscalls。

如果你想要一个好的 default，Sqlite 在 reliability 方面相当不错。不过，有些人觉得，如果他们想要的只是一种 file-based abstraction，那么它就太 heavyweight 了。他们真正想要的，是一种用于 file abstraction 的 polyfill，能够在所有 filesystems 之上 works，而不必理解每个 filesystem 的不同 configurations（甚至不同 versions）之间的 differences。由于这样的东西还不存在，当没有现成的 library 足以满足需要时，你就需要对自己的 data 进行 checksum，因为你会遇到 silent errors 和 corruption。仅有的问题是，你是否 detect 这些 errors，以及当 corruption happens 时，你的 record format 是否只 destroys 单个 record，还是会 destroys 整个 database。据我所知，大多数 desktop email client developers 都选择了这样一条路：如果 corruption happens，就 destroying 你的所有 email。

这些 studies 也反复强调了这一点：[conventional testing 并不 sufficient](https://danluu.com/everything-is-broken/)。有好几次，一篇 paper 的 authors 写出了一个相对简单的 tool，就发现了数量庞大的 bugs。你不需要任何高深的 computer science 魔法来 write 这些 tools。那篇在 filesystem error handling 中发现大量 bugs 的 paper，其 error propagation checker 只有 4k LOC。如果你读了这篇 paper，就会看到 authors 指出，由于这个 tool 的 simplicity，它存在大量 shortcomings；但尽管存在这些 shortcomings，它仍能发现许多真正的 bugs。我在上一份工作中写过一个大致相似的 tool，用来 enforce 一些 invariants，而它真的只有两页 code。它甚至没有真正的 parser（它只是 line-by-line 地遍历 files，做一些 regexp matching，来 detect 那些只用 state machine 和 regexes 就能 detect 的简单 errors），但它发现的 bugs 足够多，以至于我第一次 ran 它时，节省的 development time 就已抵偿了投入。

我见过的几乎每个 software project，都有许多唾手可得的 testing 收益。非常基础的 [random testing](https://danluu.com/testing/)、[static analysis](https://danluu.com/pl-troll/) 和 [fault injection](https://aphyr.com/tags/jepsen)，基本上都能在你第一次使用时，就通过节省的 dev time 抵偿投入。

### Appendix（附录）

我在这里介绍的内容，可能还不到所引用 papers 中材料的 20%。下面简要介绍一下，你还能在这些 papers 和其他 papers 中找到哪些有意思的信息。

[Pillai et al., OSDI '14](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-pillai.pdf)：这篇 paper 对 crash consistency 所需条件的介绍，比本文详细得多。它还相当详细地介绍了 applications 究竟如何 fail，包括 traces 的 diagrams，指出每个 trace 中 embedded 的 false assumptions。

[Chidambara et al., FAST '12](http://static.usenix.org/legacy/events/fast12/tech/full_papers/Chidambaram.pdf)：同一组 filesystem primitives 同时负责 consistency 和 ordering。authors 提出了 alternative primitives，将这些 concerns 进行 separate，使其能够在 maintaining safety 的同时提供更好的 performance。

[Rajimwale et al. DSN '01](https://www.researchgate.net/publication/220958003_Coerced_Cache_Eviction_and_Discreet_Mode_Journaling_Dealing_with_Misbehaving_Disks)：你大概不应该使用会 ignore flush directives 的 disks，但万一你用了，这里有一个 protocol，使用 normal filesystem operations 来 forces 那些 disks 进行 flush。正如你可能预料到的，这样做的 performance 相当差。

[Prabhakaran et al. SOSP '05](http://research.cs.wisc.edu/wind/Publications/iron-sosp05.pdf)：它对 filesystem 针对 error 的 responses 的介绍，比本文涵盖的详细得多。authors 还讨论了 JFS，这是 IBM 为 AIX 开发的 filesystem。尽管它是为 high reliability systems 而 designed 的，但它并不比其他选择特别更 reliable。相关材料还在 [DSN '08](http://research.cs.wisc.edu/adsl/Publications/pointer-dsn08.pdf)、[StorageSS '06](http://research.cs.wisc.edu/adsl/Publications/trust-storagess06.pdf)、[DSN '06](http://research.cs.wisc.edu/adsl/Publications/vmdep-dsn06.pdf)、[FAST '08](http://research.cs.wisc.edu/adsl/Publications/parity-fast08.pdf) 和 [USENIX '09](http://research.cs.wisc.edu/adsl/Publications/envyfs-usenix09.pdf) 等中有进一步介绍。

[Gunawi et al. FAST '08](http://usenix.org/legacy/event/fast08/tech/full_papers/gunawi/gunawi_html/index.html) ：同样，对于 errors 何时被 dropped，以及他们如何编写 tools，这篇 paper 的介绍比本文详细得多。他们还提供了一些 call graphs，让你能够粗略衡量 filesystem 所涉及的 complexity。XFS call graph 尤其混乱，一位 author 在 presentation 中提到，一位 XFS developer 说，开发 XFS 很有意思，因为他们利用了每一个可能的 optimization opportunity，不管这会把事情弄得多么混乱。

[Bairavasundaram et al. SIGMETRICS '07](http://bnrg.eecs.berkeley.edu/~randy/Courses/CS294.F07/11.1.pdf)：其中有大量关于 disk error locality 和随时间变化的 disk error probability 的信息，是本文没有涵盖的。[FAST08 中的一篇后续 paper 有更多细节](http://research.cs.wisc.edu/adsl/Publications/corruption-fast08.pdf)。

[Gunawi et al. OSDI '08](http://usenix.org/legacy/events/osdi08/tech/full_papers/gunawi/gunawi_html/index.html)：这篇 paper 对 fsck 何时不起作用的介绍详细得多。在一次 presentation 中，一位 author 提到，fsck 是唯一一个曾经侮辱过他的 program。看来，如果你有一个 points to 某个 superblock 的 corrupt pointer，fsck 就会 destroys 这个 superblock（可能使 disk 变得 unmountable），对你说类似“你这个笨蛋，你肯定在 mounted disk 上 run 了 fsck”的话，然后就放弃了。在 paper 中，authors 使用 declarative model 对基本上整个 fsck 进行 reimplement，发现 declarative version 更短、更容易理解，也更容易 extend，代价是稍微 slower 一些。

Memory errors 不在本文讨论范围内，但 [memory corruption](https://danluu.com/why-ecc/) 可能 cause disk corruption。这尤其令人恼火，因为 memory corruption 可能使你对 bad data 计算 checksum，并 write 一个 bad checksum。也有可能 corrupt in memory pointers，而这往往会导致非常糟糕的后果。关于 ZFS 如何受到影响的更多内容，请参阅 [Zhang et al. FAST '10 paper](http://research.cs.wisc.edu/adsl/Publications/zfs-corruption-fast10.pdf)。有一种说法正在流传，认为 ZFS 能安全抵御 memory corruption，因为它会 checksums；但那篇 paper 发现，memory 中保存的关键内容并没有被 checksummed，而且 memory errors 在 real scenarios 中能够 cause data corruption。

sqlite devs 对 [documentation](https://www.sqlite.org/howtocorrupt.html) 和 [testing](https://www.sqlite.org/testing.html) 都很认真。如果我想 write 一个 reliable desktop application，我会先读 sqlite docs，然后找一些 core devs 聊聊。如果我想 write 一个 reliable distributed application，我会先去 Google 找份工作，然后阅读 GFS、Colossus、Spanner 等的 design docs 和 [postmortems](https://danluu.com/postmortem-lessons/)。开玩笑的，但也不全是。

我们完全没有涉及 formal methods，不过已经有各种尝试，旨在 formally verify filesystems 的 properties，例如 [SibylFS](https://sibylfs.github.io/)。

这份列表并不打算做到详尽无遗。它只是列出了一些我读过、并且觉得有意思的东西。

**更新**：许多人读了本文后建议，在第一个 file example 中，你应该采用简单得多的 protocol：把待 modified 的 file 进行 copying，放到一个 temp file 中，对 temp file 进行 modifying，然后对 temp file 进行 renaming，以 overwrite 原来的 file。事实上，这可能是我收到的关于本文最常见的评论。如果你认为这就 solves 了问题，我想请你停五秒钟，想想这样做可能有什么问题。

这样做的主要问题有：

-   rename 在 crash 时并不是 atomic 的。POSIX 说 rename 是 atomic 的，但这只适用于 normal operation，不适用于 crashes。
-   即使这个 techinque 有效，performance 也非常差
-   你如何 handle hardlinks？
-   metadata 可能 lost；在某些 filesystems 下，有时可以通过 ioctls 将其 preserved，但这样一来，仅仅为了 non-crash case，你就已经需要 filesystem specific code 了
-   等等。

这么多人以为这是这个问题的一个简单 solution，这一事实说明，这确实是一个人们很容易低估的问题——即使他们已被明确提醒，人们往往会低估这个问题！

**[这篇文章在截至 2017 年的 modern filesystems 上 reproduces 了这些 papers 的部分 results](https://danluu.com/filesystem-errors/)。**

**[这个 talk（transcript）包含一些较新的 results，并更详细地讨论了 hardware issues](https://danluu.com/deconstruct-files/)。**

感谢 Leah Hanson、Katerina Barone-Adesi、Jamie Brandon、Kamal Marhubi、Joe Wilder、David Turner、Benjamin Gilbert、Tom Murphy、Chris Ball、Joe Doliner、Alexy Romanov、Mindy Preston、Paul McJones、Evan Jones 和 Jason Petersen 提供的评论、指正与讨论。

* * *

1.  原来，[一些有商业支持的 distros](https://access.redhat.com/documentation/en-US/Red_Hat_Enterprise_Linux/6/html/Storage_Administration_Guide/ch-ext3.html)只 support `data=ordered`。哦，还有，我之前说 `data=ordered` 是 default，这只有在早于 2.6.30 时才成立。在 2.6.30 之后，有一个 config option，即 `CONFIG_EXT3_DEFAULTS_TO_ORDERED`。如果它没有被 set，default 就会变成 `data=writeback`。[\[返回\]](https://danluu.com/file-consistency/#fnref:D)
2.  需要 overwrite atomicity 的 cases 被 documented 为 known issues，而且所有这些 cases 都 assumed single-block atomicity，而不是 multi-block atomicity。相比之下，多个 applications（LevelDB、Mercurial 和 HSQLDB）存在严重的 data corruption bugs，其原因是 assuming appends 是 atomic。

    这似乎是一种常用 update protocol 的间接结果：其中 modifications 通过 appends 被 logged，然后 logged data 通过 overwrites 被 written。Application developers 会小心地 check for 并 handle 实际 data 中的 errors，但 log file 中的 errors 却经常被忽略。

    文中还讨论了其他一些 classes of errors；如果你在开发一个会 writes files 的 application，我建议阅读这篇 paper，了解其中的细节。

    [\[返回\]](https://danluu.com/file-consistency/#fnref:A)

---

## 原文

I haven't used a desktop email client in years. None of them could handle the volume of email I get without at least occasionally corrupting my mailbox. Pine, Eudora, and outlook have all corrupted my inbox, forcing me to restore from backup. How is it that desktop mail clients are less reliable than gmail, even though my gmail account not only handles more email than I ever had on desktop clients, but also allows simultaneous access from multiple locations across the globe? Distributed systems have an unfair advantage, in that they can be robust against total disk failure in a way that desktop clients can't, but none of the file corruption issues I've had have been from total disk failure. Why has my experience with desktop applications been so bad?

Well, what sort of failures can occur? Crash consistency (maintaining consistent state even if there's a crash) is probably the easiest property to consider, since we can assume that everything, from the filesystem to the disk, works correctly; let's consider that first.

### Crash Consistency

Pillai et al. had a [paper](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-pillai.pdf) and [presentation](https://www.usenix.org/sites/default/files/conference/protected-files/osdi14_slides_pillai.pdf) at OSDI '14 on exactly how hard it is to save data without corruption or data loss.

Let's look at a simple example of what it takes to save data in a way that's robust against a crash. Say we have a file that contains the text `a foo` and we want to update the file to contain `a bar`. The pwrite function looks like it's designed for this exact thing. It takes a file descriptor, what we want to write, a length, and an offset. So we might try

```
pwrite([file], “bar”, 3, 2)  // write 3 bytes at offset 2
```

What happens? If nothing goes wrong, the file will contain `a bar`, but if there's a crash during the write, we could get `a boo`, `a far`, or any other combination. Note that you may want to consider this an example over sectors or blocks and not chars/bytes.

If we want atomicity (so we either end up with `a foo` or `a bar` but nothing in between) one standard technique is to make a copy of the data we're about to change in an [undo log](http://www.cburch.com/cs/340/reading/log/index.html) file, modify the “real” file, and then delete the log file. If a crash happens, we can recover from the log. We might write something like

```
creat(/dir/log);
write(/dir/log, “2,3,foo”, 7);
pwrite(/dir/orig, “bar”, 3, 2);
unlink(/dir/log);
```

This should allow recovery from a crash without data corruption via the undo log, at least if we're using `ext3` and we made sure to mount our drive with `data=journal`. But we're out of luck if, like most people, we're using the default[1](https://danluu.com/file-consistency/#fn:D) -- with the default `data=ordered`, the `write` and `pwrite` syscalls can be reordered, causing the write to `orig` to happen before the write to the log, which defeats the purpose of having a log. We can fix that.

```
creat(/dir/log);
write(/dir/log, “2, 3, foo”);
fsync(/dir/log);  // don't allow write to be reordered past pwrite
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
```

That should force things to occur in the correct order, at least if we're using ext3 with `data=journal` or `data=ordered`. If we're using `data=writeback`, a crash during the the `write` or `fsync` to log can leave `log` in a state where the filesize has been adjusted for the write of “bar”, but the data hasn't been written, which means that the log will contain random garbage. This is because with `data=writeback`, metadata is [journaled](https://en.wikipedia.org/wiki/Journaling_file_system), but data operations aren't, which means that data operations (like writing data to a file) aren't ordered with respect to metadata operations (like adjusting the size of a file for a write).

We can fix that by adding a checksum to the log file when creating it. If the contents of `log` don't contain a valid checksum, then we'll know that we ran into the situation described above.

```
creat(/dir/log);
write(/dir/log, “2, 3, [checksum], foo”);  // add checksum to log file
fsync(/dir/log);
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
```

That's safe, at least on current configurations of ext3. But it's legal for a filesystem to end up in a state where the log is never created unless we issue an fsync to the parent directory.

```
creat(/dir/log);
write(/dir/log, “2, 3, [checksum], foo”);
fsync(/dir/log);
fsync(/dir);  // fsync parent directory of log file
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
```

That should prevent corruption on any Linux filesystem, but if we want to make sure that the file actually contains “bar”, we need another fsync at the end.

```
creat(/dir/log);
write(/dir/log, “2, 3, [checksum], foo”);
fsync(/dir/log);
fsync(/dir);
pwrite(/dir/orig, 2, “bar”);
fsync(/dir/orig);
unlink(/dir/log);
fsync(/dir);
```

That results in consistent behavior and guarantees that our operation actually modifies the file after it's completed, as long as we assume that `fsync` actually flushes to disk. OS X and some versions of ext3 have an fsync that doesn't really flush to disk. OS X requires `fcntl(F_FULLFSYNC)` to flush to disk, and some versions of ext3 only flush to disk if the the [inode](https://en.wikipedia.org/wiki/Inode) changed (which would only happen at most once a second on writes to the same file, since the inode mtime has one second granularity), as an optimization.

Even if we assume fsync issues a flush command to the disk, some disks ignore flush directives for the same reason fsync is gimped on OS X and some versions of ext3 -- to look better in benchmarks. Handling that is beyond the scope of this post, but the [Rajimwale et al. DSN '11 paper](http://www.researchgate.net/profile/Vijay_Chidambaram/publication/220958003_Coerced_Cache_Eviction_and_discreet_mode_journaling_Dealing_with_misbehaving_disks/links/54d0f0190cf29ca811040c8a.pdf) and related work cover that issue.

### Filesystem semantics

When the authors examined ext2, ext3, ext4, btrfs, and xfs, they found that there are substantial differences in how code has to be written to preserve consistency. They wrote a tool that collects block-level filesystem traces, and used that to determine which properties don't hold for specific filesystems. The authors are careful to note that they can only determine when properties don't hold -- if they don't find a violation of a property, that's not a guarantee that the property holds.

![Different filesystems have very different properties](https://danluu.com/images/file-consistency/fs_properties.webp)

Xs indicate that a property is violated. The atomicity properties are basically what you'd expect, e.g., no X for single sector overwrite means that writing a single sector is atomic. The authors note that the atomicity of single sector overwrite sometimes comes from a property of the disks they're using, and that running these filesystems on some disks won't give you single sector atomicity. The ordering properties are also pretty much what you'd expect from their names, e.g., an X in the “Overwrite -> Any op” row means that an overwrite can be reordered with some operation.

After they created a tool to test filesystem properties, they then created a tool to check if any applications rely on any potentially incorrect filesystem properties. Because invariants are application specific, the authors wrote checkers for each application tested.

![Everything is broken](https://danluu.com/images/file-consistency/program_bugs.webp)

The authors find issues with most of the applications tested, including things you'd really hope would work, like LevelDB, HDFS, Zookeeper, and git. In a talk, one of the authors noted that the developers of sqlite have a very deep understanding of these issues, but even that wasn't enough to prevent all bugs. That speaker also noted that version control systems were particularly bad about this, and that the developers had a pretty lax attitude that made it very easy for the authors to find a lot of issues in their tools. The most common class of error was incorrectly assuming ordering between syscalls. The next most common class of error was assuming that syscalls were atomic[2](https://danluu.com/file-consistency/#fn:A). These are fundamentally the same issues people run into when doing multithreaded programming. Correctly reasoning about re-ordering behavior and inserting barriers correctly is hard. But even though shared memory concurrency is considered a hard problem that requires great care, writing to files isn't treated the same way, even though it's actually harder in a number of ways.

Something to note here is that while btrfs's semantics aren't inherently less reliable than ext3/ext4, many more applications corrupt data on top of btrfs because developers aren't used to coding against filesystems that allow directory operations to be reordered (ext2 is perhaps the most recent widely used filesystem that allowed that reordering). We'll probably see a similar level of bug exposure when people start using NVRAM drives that have byte-level atomicity. People almost always just run some tests to see if things work, rather than making sure they're coding against what's legal in a POSIX filesystem.

Hardware memory ordering semantics are usually [well documented](https://danluu.com/new-cpu-features/#memory-concurrency) in a way that makes it simple to determine precisely which operations can be reordered with which other operations, and which operations are atomic. By contrast, here's [the ext manpage](http://man7.org/linux/man-pages/man5/ext4.5.html) on its three data modes:

> journal: All data is committed into the journal prior to being written into the main filesystem.
> 
> ordered: This is the default mode. All data is forced directly out to the main file system prior to its metadata being committed to the journal.
> 
> writeback: Data ordering is not preserved – data may be written into the main filesystem after its metadata has been committed to the journal. **This is rumoured to be** the highest-throughput option. It guarantees internal filesystem integrity, however it can allow old data to appear in files after a crash and journal recovery.

The manpage literally refers to rumor. This is the level of documentation we have. If we look back at our example where we had to add an `fsync` between the `write(/dir/log, “2, 3, foo”)` and `pwrite(/dir/orig, 2, “bar”)` to prevent reordering, I don't think the necessity of the `fsync` is obvious from the description in the manpage. If you look at the hardware memory ordering “manpage” above, it specifically defines the ordering semantics, and it certainly doesn't rely on rumor.

This isn't to say that filesystem semantics aren't documented anywhere. Between [lwn](http://lwn.net/) and LKML, it's possible to get a good picture of how things work. But digging through all of that is hard enough that it's still quite common [for there to be long, uncertain discussions on how things work](http://austingroupbugs.net/view.php?id=672). A lot of the information out there is wrong, and even when information was right at the time it was posted, it often goes out of date.

When digging through archives, I've often seen a post from 2005 cited to back up the claim that OS X `fsync` is the same as Linux `fsync`, and that OS X `fcntl(F_FULLFSYNC)` is even safer than anything available on Linux. Even at the time, I don't think that was true for the 2.4 kernel, although it was true for the 2.6 kernel. But since 2008 or so Linux 2.6 with ext3 will do a full flush to disk for each fsync (if the disk supports it, and the filesystem hasn't been specially configured with barriers off).

Another issue is that you often also see exchanges [like this one](http://lkml.iu.edu/hypermail/linux/kernel/0908.3/01481.html):

**Dev 1**: Personally, I care about metadata consistency, and ext3 documentation suggests that journal protects its integrity. Except that it does not on broken storage devices, and you still need to run fsck there.  
**Dev 2**: as the ext3 authors have stated many times over the years, you still need to run fsck periodically anyway.  
**Dev 1**: Where is that documented?  
**Dev 2**: linux-kernel mailing list archives.  
**Dev 3**: Probably from some 6-8 years ago, in e-mail postings that I made.  

Where's this documented? Oh, in some mailing list post 6-8 years ago (which makes it 12-14 years from today). I don't mean to pick on filesystem devs. The fs devs whose posts I've read are quite polite compared to LKML's reputation; they generously spend a lot of their time responding to basic questions and I'm impressed by how patient the expert fs devs are with askers, but it's hard for outsiders to troll through a decade and a half of mailing list postings to figure out which ones are still valid and which ones have been obsoleted!

In their OSDI 2014 talk, the authors of the paper we're discussing noted that when they reported bugs they'd found, developers would often respond “POSIX doesn't let filesystems do that”, without being able to point to any specific POSIX documentation to support their statement. If you've followed Kyle Kingsbury's Jepsen work, this may sound familiar, except devs respond with “filesystems don't do that” instead of “networks don't do that”. I think this is understandable, given how much misinformation is out there. Not being a filesystem dev myself, I'd be a bit surprised if I don't have at least one bug in this post.

### Filesystem correctness

We've already encountered a lot of complexity in saving data correctly, and this only scratches the surface of what's involved. So far, we've assumed that the disk works properly, or at least that the filesystem is able to detect when the disk has an error via [SMART](https://en.wikipedia.org/wiki/S.M.A.R.T.) or some other kind of monitoring. I'd always figured that was the case until I started looking into it, but that assumption turns out to be completely wrong.

The [Prabhakaran et al. SOSP 05 paper](http://research.cs.wisc.edu/wind/Publications/iron-sosp05.pdf) examined how filesystems respond to disk errors in some detail. They created a fault injection layer that allowed them to inject disk faults and then ran things like `chdir`, `chroot`, `stat`, `open`, `write`, etc. to see what would happen.

Between ext3, reiserfs, and NTFS, reiserfs is the best at handling errors and it seems to be the only filesystem where errors were treated as first class citizens during design. It's mostly consistent about propagating errors to the user on reads, and calling `panic` on write failures, which triggers a restart and recovery. This general policy allows the filesystem to gracefully handle read failure and avoid data corruption on write failures. However, the authors found a number of inconsistencies and bugs. For example, reiserfs doesn't correctly handle read errors on indirect blocks and leaks space, and a specific type of write failure doesn't prevent reiserfs from updating the journal and committing the transaction, which can result in data corruption.

Reiserfs is the good case. The authors found that ext3 ignored write failures in most cases, and rendered the filesystem read-only in most cases for read failures. This seems like pretty much the opposite of the policy you'd want. Ignoring write failures can easily result in data corruption, and remounting the filesystem as read-only is a drastic overreaction if the read error was a transient error (transient errors are common). Additionally, ext3 did the least consistency checking of the three filesystems and was the most likely to not detect an error. In one presentation, one of the authors remarked that the ext3 code had lots of comments like “I really hope a write error doesn't happen here" in places where errors weren't handled.

NTFS is somewhere in between. The authors found that it has many consistency checks built in, and is pretty good about propagating errors to the user. However, like ext3, it ignores write failures.

The paper has much more detail on the exact failure modes, but the details are mostly of historical interest as many of the bugs have been fixed.

It would be really great to see an updated version of the paper, and in one presentation someone in the audience asked if there was more up to date information. The presenter replied that they'd be interested in knowing what things look like now, but that it's hard to do that kind of work in academia because grad students don't want to repeat work that's been done before, which is pretty reasonable given the incentives they face. Doing replications is a lot of work, often nearly as much work as the original paper, and replications usually give little to no academic credit. This is one of the many cases where the incentives align very poorly with producing real world impact.

The [Gunawi et al. FAST 08](http://usenix.org/legacy/event/fast08/tech/full_papers/gunawi/gunawi_html/index.html) is another paper it would be great to see replicated today. That paper follows up the paper we just looked at, and examines the error handling code in different file systems, using a simple static analysis tool to find cases where errors are being thrown away. Being thrown away is defined very loosely in the paper --- code like the following

```
if (error) {
    printk(“I have no idea how to handle this error\n”);
}
```

is considered _not_ throwing away the error. Errors are considered to be ignored if the execution flow of the program doesn't depend on the error code returned from a function that returns an error code.

With that tool, they find that most filesystems drop a lot of error codes:

<table><tbody><tr><td><span></span></td><td colspan="2"><span></span><span><b>By % Broken</b></span></td><td colspan="2"><span></span><span><b>By Viol/Kloc</b></span></td></tr><tr><td><span></span><p><span>Rank</span></p></td><td><span>FS</span></td><td><span>Frac.</span></td><td colspan="2"><span>FS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Viol/Kloc</span></td></tr><tr><td><span></span><p><span>1</span></p></td><td><span>IBM JFS</span></td><td><span>24.4</span></td><td><span>ext3</span></td><td><span>7.2</span></td></tr><tr><td><span></span><p><span>2</span></p></td><td><span>ext3</span></td><td><span>22.1</span></td><td><span>IBM JFS</span></td><td><span>5.6</span></td></tr><tr><td><span></span><p><span>3</span></p></td><td><span>JFFS v2</span></td><td><span>15.7</span></td><td><span>NFS Client</span></td><td><span>3.6</span></td></tr><tr><td><span></span><p><span>4</span></p></td><td><span>NFS Client</span></td><td><span>12.9</span></td><td><span>VFS</span></td><td><span>2.9</span></td></tr><tr><td><span></span><p><span>5</span></p></td><td><span>CIFS</span></td><td><span>12.7</span></td><td><span>JFFS v2</span></td><td><span>2.2</span></td></tr><tr><td><span></span><p><span>6</span></p></td><td><span>MemMgmt</span></td><td><span>11.4</span></td><td><span>CIFS</span></td><td><span>2.1</span></td></tr><tr><td><span></span><p><span>7</span></p></td><td><span>ReiserFS</span></td><td><span>10.5</span></td><td><span>MemMgmt</span></td><td><span>2.0</span></td></tr><tr><td><span></span><p><span>8</span></p></td><td><span>VFS</span></td><td><span>8.4</span></td><td><span>ReiserFS</span></td><td><span>1.8</span></td></tr><tr><td><span></span><p><span>9</span></p></td><td><span>NTFS</span></td><td><span>8.1</span></td><td><span>XFS</span></td><td><span>1.4</span></td></tr><tr><td><span></span><p><span>10</span></p></td><td><span>XFS</span></td><td><span>6.9</span></td><td><span>NFS Server</span></td><td><span>1.2</span></td></tr></tbody></table>

Comments they found next to ignored errors include: "Should we pass any errors back?", "Error, skip block and hope for the best.", "There's no way of reporting error returned from ext3\_mark\_inode\_dirty() to user space. So ignore it.", "Note: todo: log error handler.", "We can't do anything about an error here.", "Just ignore errors at this point. There is nothing we can do except to try to keep going.", "Retval ignored?", and "Todo: handle failure."

One thing to note is that in a lot of cases, ignoring an error is more of a symptom of an architectural issue than a bug per se (e.g., ext3 ignored write errors during checkpointing because it didn't have any kind of recovery mechanism). But even so, the authors of the papers found many real bugs.

### Error recovery

Every widely used filesystem has bugs that will cause problems on error conditions, which brings up two questions. Can recovery tools robustly fix errors, and how often do errors occur? How do they handle recovery from those problems? The [Gunawi et al. OSDI 08 paper](http://usenix.org/legacy/events/osdi08/tech/full_papers/gunawi/gunawi_html/index.html) looks at that and finds that fsck, a standard utility for checking and repairing file systems, “checks and repairs certain pointers in an incorrect order . . . the file system can even be unmountable after”.

At this point, we know that it's quite hard to write files in a way that ensures their robustness even when the underlying filesystem is correct, the underlying filesystem will have bugs, and that attempting to repair corruption to the filesystem may damage it further or destroy it. How often do errors happen?

### Error frequency

The [Bairavasundaram et al. SIGMETRICS '07 paper](http://bnrg.eecs.berkeley.edu/~randy/Courses/CS294.F07/11.1.pdf) found that, depending on the exact model, between 5% and 20% of disks would have at least one error over a two year period. Interestingly, many of these were isolated errors -- 38% of disks with errors had only a single error, and 80% had fewer than 50 errors. [A follow-up study](https://www.usenix.org/legacy/events/fast08/tech/full_papers/bairavasundaram/bairavasundaram_html/main.html) looked at corruption and found that silent data corruption that was only detected by checksumming happened on .5% of disks per year, with one extremely bad model showing corruption on 4% of disks in a year.

It's also worth noting that they found very high locality in error rates between disks on some models of disk. For example, there was one model of disk that had a very high error rate in one specific sector, making many forms of RAID nearly useless for redundancy.

That's another study it would be nice to see replicated. [Most studies on disk focus on the failure rate of the entire disk](https://www.backblaze.com/blog/hard-drive-reliability-q3-2015/), but if what you're worried about is data corruption, errors in non-failed disks are more worrying than disk failure, which is easy to detect and mitigate.

### Conclusion

Files are hard. [Butler Lampson has remarked](https://danluu.com/butler-lampson-1999/#parallelism) that when they came up with threads, locks, and condition variables at PARC, they thought that they were creating a programming model that anyone could use, but that there's now decades of evidence that they were wrong. We've accumulated a lot of evidence that humans are very bad at reasoning about these kinds of problems, which are very similar to the problems you have when writing correct code to interact with current filesystems. Lampson suggests that the best known general purpose solution is to package up all of your parallelism into as small a box as possible and then have a wizard write the code in the box. Translated to filesystems, that's equivalent to saying that as an application developer, writing to files safely is hard enough that it should be done via some kind of library and/or database, not by directly making syscalls.

Sqlite is quite good in terms of reliability if you want a good default. However, some people find it to be too heavyweight if all they want is a file-based abstraction. What they really want is a sort of polyfill for the file abstraction that works on top of all filesystems without having to understand the differences between different configurations (and even different versions) of each filesystem. Since that doesn't exist yet, when no existing library is sufficient, you need to checksum your data since you will get silent errors and corruption. The only questions are whether or not you detect the errors and whether or not your record format only destroys a single record when corruption happens, or if it destroys the entire database. As far as I can tell, most desktop email client developers have chosen to go the route of destroying all of your email if corruption happens.

These studies also hammer home the point that [conventional testing isn't sufficient](https://danluu.com/everything-is-broken/). There were multiple cases where the authors of a paper wrote a relatively simple tool and found a huge number of bugs. You don't need any deep computer science magic to write the tools. The error propagation checker from the paper that found a ton of bugs in filesystem error handling was 4k LOC. If you read the paper, you'll see that the authors observed that the tool had a very large number of shortcomings because of its simplicity, but despite those shortcomings, it was able to find a lot of real bugs. I wrote a vaguely similar tool at my last job to enforce some invariants, and it was literally two pages of code. It didn't even have a real parser (it just went line-by-line through files and did some regexp matching to detect the simple errors that it's possible to detect with just a state machine and regexes), but it found enough bugs that it paid for itself in development time the first time I ran it.

Almost every software project I've seen has a lot of low hanging testing fruit. Really basic [random testing](https://danluu.com/testing/), [static analysis](https://danluu.com/pl-troll/), and [fault injection](https://aphyr.com/tags/jepsen) can pay for themselves in terms of dev time pretty much the first time you use them.

### Appendix

I've probably covered less than 20% of the material in the papers I've referred to here. Here's a bit of info about some other neat info you can find in those papers, and others.

[Pillai et al., OSDI '14](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-pillai.pdf): this papers goes into much more detail about what's required for crash consistency than this post does. It also gives a fair amount of detail about how exactly applications fail, including diagrams of traces that indicate what false assumptions are embedded in each trace.

[Chidambara et al., FAST '12](http://static.usenix.org/legacy/events/fast12/tech/full_papers/Chidambaram.pdf): the same filesystem primitives are responsible for both consistency and ordering. The authors propose alternative primitives that separate these concerns, allow better performance while maintaining safety.

[Rajimwale et al. DSN '01](https://www.researchgate.net/publication/220958003_Coerced_Cache_Eviction_and_Discreet_Mode_Journaling_Dealing_with_Misbehaving_Disks): you probably shouldn't use disks that ignore flush directives, but in case you do, here's a protocol that forces those disks to flush using normal filesystem operations. As you might expect, the performance for this is quite bad.

[Prabhakaran et al. SOSP '05](http://research.cs.wisc.edu/wind/Publications/iron-sosp05.pdf): This has a lot more detail on filesystem responses to error than was covered in this post. The authors also discuss JFS, an IBM filesystem for AIX. Although it was designed for high reliability systems, it isn't particularly more reliable than the alternatives. Related material is covered further in [DSN '08](http://research.cs.wisc.edu/adsl/Publications/pointer-dsn08.pdf), [StorageSS '06](http://research.cs.wisc.edu/adsl/Publications/trust-storagess06.pdf), [DSN '06](http://research.cs.wisc.edu/adsl/Publications/vmdep-dsn06.pdf), [FAST '08](http://research.cs.wisc.edu/adsl/Publications/parity-fast08.pdf), and [USENIX '09](http://research.cs.wisc.edu/adsl/Publications/envyfs-usenix09.pdf), among others.

[Gunawi et al. FAST '08](http://usenix.org/legacy/event/fast08/tech/full_papers/gunawi/gunawi_html/index.html) : Again, much more detail than is covered in this post on when errors get dropped, and how they wrote their tools. They also have some call graphs that give you one rough measure of the complexity involved in a filesystem. The XFS call graph is particularly messy, and one of the authors noted in a presentation that an XFS developer said that XFS was fun to work on since they took advantage of every possible optimization opportunity regardless of how messy it made things.

[Bairavasundaram et al. SIGMETRICS '07](http://bnrg.eecs.berkeley.edu/~randy/Courses/CS294.F07/11.1.pdf): There's a lot of information on disk error locality and disk error probability over time that isn't covered in this post. [A followup paper in FAST08 has more details](http://research.cs.wisc.edu/adsl/Publications/corruption-fast08.pdf).

[Gunawi et al. OSDI '08](http://usenix.org/legacy/events/osdi08/tech/full_papers/gunawi/gunawi_html/index.html): This paper has a lot more detail about when fsck doesn't work. In a presentation, one of the authors mentioned that fsck is the only program that's ever insulted him. Apparently, if you have a corrupt pointer that points to a superblock, fsck destroys the superblock (possibly rendering the disk unmountable), tells you something like "you dummy, you must have run fsck on a mounted disk", and then gives up. In the paper, the authors reimplement basically all of fsck using a declarative model, and find that the declarative version is shorter, easier to understand, and much easier to extend, at the cost of being somewhat slower.

Memory errors are beyond the scope of this post, but [memory corruption](https://danluu.com/why-ecc/) can cause disk corruption. This is especially annoying because memory corruption can cause you to take a checksum of bad data and write a bad checksum. It's also possible to corrupt in memory pointers, which often results in something very bad happening. See the [Zhang et al. FAST '10 paper](http://research.cs.wisc.edu/adsl/Publications/zfs-corruption-fast10.pdf) for more on how ZFS is affected by that. There's a meme going around that ZFS is safe against memory corruption because it checksums, but that paper found that critical things held in memory aren't checksummed, and that memory errors can cause data corruption in real scenarios.

The sqlite devs are serious about both [documentation](https://www.sqlite.org/howtocorrupt.html) and [testing](https://www.sqlite.org/testing.html). If I wanted to write a reliable desktop application, I'd start by reading the sqlite docs and then talking to some of the core devs. If I wanted to write a reliable distributed application I'd start by getting a job at Google and then reading the design docs and [postmortems](https://danluu.com/postmortem-lessons/) for GFS, Colossus, Spanner, etc. J/k, but not really.

We haven't looked at formal methods at all, but there have been a variety of attempts to formally verify properties of filesystems, such as [SibylFS](https://sibylfs.github.io/).

This list isn't intended to be exhaustive. It's just a list of things I've read that I think are interesting.

**Update**: many people have read this post and suggested that, in the first file example, you should use the much simpler protocol of copying the file to modified to a temp file, modifying the temp file, and then renaming the temp file to overwrite the original file. In fact, that's probably the most common comment I've gotten on this post. If you think this solves the problem, I'm going to ask you to pause for five seconds and consider the problems this might have.

The main problems this has are:

-   rename isn't atomic on crash. POSIX says that rename is atomic, but this only applies to normal operation, not to crashes.
-   even if the techinque worked, the performance is very poor
-   how do you handle hardlinks?
-   metadata can be lost; this can sometimes be preserved, under some filesystems, with ioctls, but now you have filesystem specific code just for the non-crash case
-   etc.

The fact that so many people thought that this was a simple solution to the problem demonstrates that this problem is one that people are prone to underestimating, even they're explicitly warned that people tend to underestimate this problem!

**[This post reproduces some of the results from these papers on modern filesystems as of 2017](https://danluu.com/filesystem-errors/).**

**[This talk (transcript) contains a number of newer results and discusses hardware issues in more detail](https://danluu.com/deconstruct-files/).**

Thanks to Leah Hanson, Katerina Barone-Adesi, Jamie Brandon, Kamal Marhubi, Joe Wilder, David Turner, Benjamin Gilbert, Tom Murphy, Chris Ball, Joe Doliner, Alexy Romanov, Mindy Preston, Paul McJones, Evan Jones, and Jason Petersen for comments/corrections/discussion.

* * *

1.  Turns out [some commercially supported distros](https://access.redhat.com/documentation/en-US/Red_Hat_Enterprise_Linux/6/html/Storage_Administration_Guide/ch-ext3.html) only support `data=ordered`. Oh, and when I said `data=ordered` was the default, that's only the case if pre-2.6.30. After 2.6.30, there's a config option, `CONFIG_EXT3_DEFAULTS_TO_ORDERED`. If that's not set, the default becomes `data=writeback`. [\[return\]](https://danluu.com/file-consistency/#fnref:D)
2.  Cases where overwrite atomicity is required were documented as known issues, and all such cases assumed single-block atomicity and not multi-block atomicity. By contrast, multiple applications (LevelDB, Mercurial, and HSQLDB) had bad data corruption bugs that came from assuming appends are atomic.

    That seems to be an indirect result of a commonly used update protocol, where modifications are logged via appends, and then logged data is written via overwrites. Application developers are careful to check for and handle errors in the actual data, but the errors in the log file are often overlooked.

    There are a number of other classes of errors discussed, and I recommend reading the paper for the details if you work on an application that writes files.

    [\[return\]](https://danluu.com/file-consistency/#fnref:A)