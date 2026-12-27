# Linux 提交记录的 TF-IDF｜TF-IDF linux commits

---

## 正文

我很好奇不同的人在 Linux 中都做些什么，所以尝试从当前的 git repository 中 grabbing data，看看能否从 commit message data 中提取出这些信息。这里不包括他们切换到 git 之前的 history，因此只能追溯到 2005 年，不过这仍然是一段相当可观的 history。

下面列出了最频繁的四位 committers 最常使用的 words（在 commit messages 中），其中 users 按 commits 的 number 排列。

| User | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| viro | to | in | of | and | the |
| tiwai | alsa | the | \- | for | to |
| broonie | the | to | asoc | for | a |
| davem | the | to | in | and | sparc64 |

好吧，他们最常使用的 words 是 `to`、`alsa`、`the` 和 `the`。结果发现，Takashi Iwai (tiwai) 经常从事 audio (alsa) 方面的工作，而沿着这份列表往下看，我们可以看到 David Miller (davem) 第五常用的 term 是 `sparc64`，这相当有力地表明他做了很多 sparc 方面的工作。但这个 table 大部分都是 noise。人们当然总会使用 `to`、`in` 和其他 common words！把这些放进 table，提供的 information 为零。

处理这种情况有不少 standard techniques。其中一种是 explicitly filter out "stop words"，也就是我们不关心的 common words。遗憾的是，没有 manual intervention，这种方法就无法很好地处理这个 dataset。Standard stop-word lists 会漏掉 `Signed-off-by` 和 `cc` 之类的东西，而它们相当无趣。我们可以针对 commit messages 中的 common words 使用某个 threshold 来 generate 一份 custom list of stop words，但任何高到足以捕获所有 noise 的 threshold，也都会捕获 `null` 和 `driver` 这样常用却有趣的 terms。

幸运的是，手动做这件事只需要大约一分钟。做完之后，结果是不同 committers 的许多 top words 都相同。我就不再列出按 committer 划分的 top words 的 table 了，因为它只是把许多相同的 words 重复了许多次。下面改为给出移除了 stop words 的 top words 的 table（按使用该 word 的 commit messages 的 number 进行 ranked，而不是按 raw count）；它包含相同的 data，却没有按 committer 拆分所带来的额外 noise。

| Word | Count |
| --- | --- |
| driver | 49442 |
| support | 43540 |
| function | 43116 |
| device | 32915 |
| arm | 28548 |
| error | 28297 |
| kernel | 23132 |
| struct | 18667 |
| warning | 17053 |
| memory | 16753 |
| update | 16088 |
| bit | 15793 |
| usb | 14906 |
| bug | 14873 |
| register | 14547 |
| avoid | 14302 |
| pointer | 13440 |
| problem | 13201 |
| x86 | 12717 |
| address | 12095 |
| null | 11555 |
| cpu | 11545 |
| core | 11038 |
| user | 11038 |
| media | 10857 |
| build | 10830 |
| missing | 10508 |
| path | 10334 |
| hardware | 10316 |

好吧，看来 `arm` 方面已经有了大量工作，也有很多与 `memory`、`null`、`pointer` 等相关的东西。但如果想看每个人都在做什么，我们还需要别的办法。

这个别的办法可以是 penalizing 更 common 的 words，而不将它们 entirely eliminating。一个用于 normalize 的 standard metric 是 inverse document frequency (IDF)，`log(# of messages / # of messages with word)`。因此，我们不按 term count 或 term frequency 来 ordering，而是试着按 `(term frequency) * log(# of messages / # of messages with word)` 来 ordering，后者通常称为 TF-IDF[1](https://danluu.com/linux-devs-say/#fn:H)。这样得到的 words，是某个人使用、其他人却不常使用的。

下面列出了排名前 40 的 linux committers，以及根据 TF-IDF 得出的他们最常使用的 words。

| User | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| viro | switch | annotations | patch | of | endianness |
| tiwai | alsa | hda | codec | codecs | hda-codec |
| broonie | asoc | regmap | mfd | regulator | wm8994 |
| davem | sparc64 | sparc | we | kill | fix |
| gregkh | cc | staging | usb | remove | hank |
| mchehab | v4l/dvb | media | at | were | em28xx |
| tglx | x86 | genirq | irq | prepare | shared |
| hsweeten | comedi | staging | tidy | remove | subdevice |
| mingo | x86 | sched | zijlstra | melo | peter |
| joe | unnecessary | checkpatch | convert | pr\_ | use |
| tj | cgroup | doesnt | which | it | workqueue |
| lethal | sh | up | off | sh64 | kill |
| axel.lin | regulator | asoc | convert | thus | use |
| hch | xfs | sgi-pv | sgi-modid | remove | we |
| sachin.kamat | redundant | remove | simpler | null | of\_match\_ptr |
| bzolnier | ide | shtylyov | sergei | acked-by | caused |
| alan | tty | gma500 | we | up | et131x |
| ralf | mips | fix | build | ip27 | of |
| johannes.berg | mac80211 | iwlwifi | it | cfg80211 | iwlagn |
| trond.myklebust | nfs | nfsv4 | sunrpc | nfsv41 | ensure |
| shemminger | sky2 | net\_device\_ops | skge | convert | bridge |
| bunk | static | needlessly | global | patch | make |
| hartleys | comedi | staging | remove | subdevice | driver |
| jg1.han | simpler | device\_release | unnecessary | clears | thus |
| akpm | cc | warning | fix | function | patch |
| rmk+kernel | arm | acked-by | rather | tested-by | we |
| daniel.vetter | drm/i915 | reviewed-by | v2 | wilson | vetter |
| bskeggs | drm/nouveau | drm/nv50 | drm/nvd0/disp | on | chipsets |
| acme | galbraith | perf | weisbecker | eranian | stephane |
| khali | hwmon | i2c | driver | drivers | so |
| torvalds | linux | commit | just | revert | cc |
| chris | drm/i915 | we | gpu | bugzilla | whilst |
| neilb | md | array | so | that | we |
| lars | asoc | driver | iio | dapm | of |
| kaber | netfilter | conntrack | net\_sched | nf\_conntrack | fix |
| dhowells | keys | rather | key | that | uapi |
| heiko.carstens | s390 | since | call | of | fix |
| ebiederm | namespace | userns | hallyn | serge | sysctl |
| hverkuil | v4l/dvb | ivtv | media | v4l2 | convert |

这才像样。有些 common words 仍然出现了——如果手动设置 stop words，以 remove `cc` 和 `of` 之类的东西，结果确实还会 improved。不过，大体上我们已经能看出谁在做什么。Takashi Iwai (tiwai) 花了很多时间在 hda 领域，以及 workig 于 codecs，David S. Miller (davem) 在 sparc64 上花了很多时间，Ralf Baechle (ralf) 做了很多 mips 方面的工作，等等。话又说回来，有些人——但并非所有人——对其他人 `cc` 得如此频繁，以至于即使经过 `IDF` 的 penalized，它仍然出现在他们的前 5 名列表里，这也许也挺有意思。

我们还可以用它来看人们在 commit messages 中谈论的内容与他们 commit 的频繁程度之间的 distribution。

![谁关心 null？这些人！](https://danluu.com/images/linux-devs-say/null-percentile.webp)

这个 graph 的 x-axis 是人，y-axis 是 relative word usage（按 TF-IDF 进行 ranked）。在 x-axis 上，最频繁的 committers 在左边，最不频繁的在右边。在 y-axis 上，如果某位 committer 更频繁地使用 word `null`，points 就更高；如果这个人使用 word `null` 的频率更低，points 就更低。

![谁关心 POSIX？几乎没人！](https://danluu.com/images/linux-devs-say/posix-percentile.webp)

相对而言，几乎没有人从事 `POSIX` compliance 方面的工作。你确实可以把在 commit messages 中提到过 `POSIX` 的人逐个数出来。

写到这篇博客的这个位置，你可能会期待某种总结，或者至少一个模糊的观点。抱歉。没这回事。我做这个，只是因为 TF-IDF 是正在开设的 [Mining Massive Data Sets](https://www.coursera.org/course/mmds) 课程中介绍的无数 concepts 之一，而我知道，除非自己写一些 code，否则它不会真正留在脑子里。

如果你实在非要一个结论，那就是 TF-IDF 有时很有用，而且 apply 起来极其容易。你应该在该使用它的时候使用它（当你想看哪些 words 能 distinguish 不同的 documents/people 时），而不应该在不该使用它的时候使用它（当你想看 documents/people 之间有什么共同之处时）。完。

我正在尝试通过减少每篇博客花费的时间来多写一些，每次坐下来用 30-90 分钟一股脑地把东西写出来。如果有什么地方不清楚，或者根本就是错的，请[告诉我](https://twitter.com/danluu)。我是认真的。这篇花的时间远远超出了预算，但主要是因为，啊，data、tables 和 Julia 里的 bugs，而不是因为校对。我确信还有 bugs！

感谢 Leah Hanson 找出了这篇文章中的一堆写作错误，也感谢 Zack Maril 和我讨论了今后或许可以怎样 display 随时间发生的 change。

* * *

1.  其实我不明白，为什么这里的标准做法是 take the log。有时你想 take the log，是为了能处理更小的 numbers，或者为了能把一堆 multiplies convert 成一堆 adds，但这里这两种情况都不成立。如果你觉得这显而易见，请[告诉我](https://twitter.com/danluu)。[\[返回\]](https://danluu.com/linux-devs-say/#fnref:H)

---

## 原文

I was curious what different people worked on in Linux, so I tried grabbing data from the current git repository to see if I could pull that out of commit message data. This doesn't include history from before they switched to git, so it only goes back to 2005, but that's still a decent chunk of history.

Here's a list of the most commonly used words (in commit messages), by the top four most frequent committers, with users ordered by number of commits.

| User | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| viro | to | in | of | and | the |
| tiwai | alsa | the | \- | for | to |
| broonie | the | to | asoc | for | a |
| davem | the | to | in | and | sparc64 |

Alright, so their most frequently used words are `to`, `alsa`, `the`, and `the`. Turns out, Takashi Iwai (tiwai) often works on audio (alsa), and by going down the list we can see that David Miller's (davem) fifth most frequently used term is `sparc64`, which is a pretty good indicator that he does a lot of sparc work. But the table is mostly noise. Of course people use `to`, `in`, and other common words all the time! Putting that into a table provides zero information.

There are a number of standard techniques for dealing with this. One is to explicitly filter out "stop words", common words that we don't care about. Unfortunately, that doesn't work well with this dataset without manual intervention. Standard stop-word lists are going to miss things like `Signed-off-by` and `cc`, which are pretty uninteresting. We can generate a custom list of stop words using some threshold for common words in commit messages, but any threshold high enough to catch all of the noise is also going to catch commonly used but interesting terms like `null` and `driver`.

Luckily, it only takes about a minute to do by hand. After doing that, the result is that many of the top words are the same for different committers. I won't reproduce the table of top words by committer because it's just many of the same words repeated many times. Instead, here's the table of the top words (ranked by number of commit messages that use the word, not raw count), with stop words removed, which has the same data without the extra noise of being broken up by committer.

| Word | Count |
| --- | --- |
| driver | 49442 |
| support | 43540 |
| function | 43116 |
| device | 32915 |
| arm | 28548 |
| error | 28297 |
| kernel | 23132 |
| struct | 18667 |
| warning | 17053 |
| memory | 16753 |
| update | 16088 |
| bit | 15793 |
| usb | 14906 |
| bug | 14873 |
| register | 14547 |
| avoid | 14302 |
| pointer | 13440 |
| problem | 13201 |
| x86 | 12717 |
| address | 12095 |
| null | 11555 |
| cpu | 11545 |
| core | 11038 |
| user | 11038 |
| media | 10857 |
| build | 10830 |
| missing | 10508 |
| path | 10334 |
| hardware | 10316 |

Ok, so there's been a lot of work on `arm`, lots of stuff related to `memory`, `null`, `pointer`, etc. But if want to see what individuals work on, we'll need something else.

That something else could be penalizing more common words without eliminating them entirely. A standard metric to normalize by is the inverse document frequency (IDF), `log(# of messages / # of messages with word)`. So instead of ordering by term count or term frequency, let's try ordering by `(term frequency) * log(# of messages / # of messages with word)`, which is commonly called TF-IDF[1](https://danluu.com/linux-devs-say/#fn:H). This gives us words that one person used that aren't commonly used by other people.

Here's a list of the top 40 linux committers and their most commonly used words, according to TF-IDF.

| User | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| viro | switch | annotations | patch | of | endianness |
| tiwai | alsa | hda | codec | codecs | hda-codec |
| broonie | asoc | regmap | mfd | regulator | wm8994 |
| davem | sparc64 | sparc | we | kill | fix |
| gregkh | cc | staging | usb | remove | hank |
| mchehab | v4l/dvb | media | at | were | em28xx |
| tglx | x86 | genirq | irq | prepare | shared |
| hsweeten | comedi | staging | tidy | remove | subdevice |
| mingo | x86 | sched | zijlstra | melo | peter |
| joe | unnecessary | checkpatch | convert | pr\_ | use |
| tj | cgroup | doesnt | which | it | workqueue |
| lethal | sh | up | off | sh64 | kill |
| axel.lin | regulator | asoc | convert | thus | use |
| hch | xfs | sgi-pv | sgi-modid | remove | we |
| sachin.kamat | redundant | remove | simpler | null | of\_match\_ptr |
| bzolnier | ide | shtylyov | sergei | acked-by | caused |
| alan | tty | gma500 | we | up | et131x |
| ralf | mips | fix | build | ip27 | of |
| johannes.berg | mac80211 | iwlwifi | it | cfg80211 | iwlagn |
| trond.myklebust | nfs | nfsv4 | sunrpc | nfsv41 | ensure |
| shemminger | sky2 | net\_device\_ops | skge | convert | bridge |
| bunk | static | needlessly | global | patch | make |
| hartleys | comedi | staging | remove | subdevice | driver |
| jg1.han | simpler | device\_release | unnecessary | clears | thus |
| akpm | cc | warning | fix | function | patch |
| rmk+kernel | arm | acked-by | rather | tested-by | we |
| daniel.vetter | drm/i915 | reviewed-by | v2 | wilson | vetter |
| bskeggs | drm/nouveau | drm/nv50 | drm/nvd0/disp | on | chipsets |
| acme | galbraith | perf | weisbecker | eranian | stephane |
| khali | hwmon | i2c | driver | drivers | so |
| torvalds | linux | commit | just | revert | cc |
| chris | drm/i915 | we | gpu | bugzilla | whilst |
| neilb | md | array | so | that | we |
| lars | asoc | driver | iio | dapm | of |
| kaber | netfilter | conntrack | net\_sched | nf\_conntrack | fix |
| dhowells | keys | rather | key | that | uapi |
| heiko.carstens | s390 | since | call | of | fix |
| ebiederm | namespace | userns | hallyn | serge | sysctl |
| hverkuil | v4l/dvb | ivtv | media | v4l2 | convert |

That's more like it. Some common words still appear -- this would really be improved with manual stop words to remove things like `cc` and `of`. But for the most part, we can see who works on what. Takashi Iwai (tiwai) spends a lot of time in hda land and workig on codecs, David S. Miller (davem) has spent a lot of time on sparc64, Ralf Baechle (ralf) does a lot of work with mips, etc. And then again, maybe it's interesting that some, but not all, people `cc` other folks so much that it shows up in their top 5 list even after getting penalized by `IDF`.

We can also use this to see the distribution of what people talk about in their commit messages vs. how often they commit.

![Who cares about null? These people!](https://danluu.com/images/linux-devs-say/null-percentile.webp)

This graph has people on the x-axis and relative word usage (ranked by TF-IDF) y-axis. On the x-axis, the most frequent committers on the left and least frequent on the right. On the y-axis, points are higher up if that committer used the word `null` more frequently, and lower if the person used the word `null` less frequently.

![Who cares about POSIX? Almost nobody!](https://danluu.com/images/linux-devs-say/posix-percentile.webp)

Relatively, almost no one works on `POSIX` compliance. You can actually count the individual people who mentioned `POSIX` in commit messages.

This is the point of the blog post where you might expect some kind of summary, or at least a vague point. Sorry. No such luck. I just did this because TF-IDF is one of a zillion concepts presented in the [Mining Massive Data Sets](https://www.coursera.org/course/mmds) course running now, and I knew it wouldn't really stick unless I wrote some code.

If you really must have a conclusion, TF-IDF is sometimes useful and incredibly easy to apply. You should use it when you should use it (when you want to see what words distinguish different documents/people from each other) and you shouldn't use it when you shouldn't use it (when you want to see what's common to documents/people). The end.

I'm experimenting with blogging more by spending less time per post and just spewing stuff out in 30-90 minute sitting. Please [let me know](https://twitter.com/danluu) if something is unclear or just plain wrong. Seriously. I went way over time on this one, but that's mostly because argh data and tables and bugs in Julia, not because of proofreading. I'm sure there are bugs!

Thanks to Leah Hanson for finding a bunch of writing bugs in this post and to Zack Maril for a conversation on how to maybe display change over time in the future.

* * *

1.  I actually don't understand why it's standard to take the log here. Sometimes you want to take the log so you can work with smaller numbers, or so that you can convert a bunch of multiplies into a bunch of adds, but neither of those is true here. Please [let me know](https://twitter.com/danluu) if this is obvious to you. [\[return\]](https://danluu.com/linux-devs-say/#fnref:H)