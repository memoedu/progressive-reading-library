# 现实的细节之多令人惊讶｜Reality has a surprising amount of detail

---

## 正文

## I.

我爸爸在 18 岁时从哥伦比亚移民到北美，想要寻找寻找更好的生活。对我和哥哥来说，这意味着经常得站在外面挨冻。我爸爸改善自己境遇的首选办法，是改善地块；而我和哥哥则被“自愿”征召，帮忙修整我们拥有的 buildings。

就这样，我在青少年时期花了大量时间 replacing fences、digging trenches，以及 building flooring 和 sheds。如果说我从这些 building 中学到了什么，那就是 reality 有着多得惊人的 detail。

事实证明，这解释了为什么人们那么容易最终陷入 intellectually stuck 的状态。即使他们确实是自己领域里世界上最优秀的人，也不例外。

不妨先考虑一下 building 一段 basement stairs。Stairs 乍看相当 simple，而且从 high level 来看，它们确实是 simple 的：不过是两块 long、wide 的 parallel boards（2” x 12” x 16’）、一些用作 stairs 的 boards，以及每一级 stair 两侧各一个用于支撑的 angle bracket。但当你真正开始 building 时，就会发现其中有多得惊人的 nuance。

你首先会注意到，实际上有相当多的 subtasks。即使从 high level 来看，你也必须先按 correct angles 来 cut 这些 2x12s 的 both ends；然后将一些 u-brackets screw in 到 main floor 上，以 hold the stairs in place；再将这些 2x12s screw in 到 u-brackets 中；然后 attach 用于 stairs 的 angle brackets；最后再 screw in 这些 stairs。

<table class="image"><caption>那些该死的 stairs。</caption><tbody><tr><td><img src="https://johnsalvatier.org/assets/stairs-diagram.jpg" alt="Those goddamn stairs."></td></tr></tbody></table>

接下来你会注意到，上述每个 steps 都会 decomposes 成若干 steps，其中有些因为 materials 和 task 的 properties，以及你自身和 tools 的 limitations，而有一些棘手的 details。

你遇到的第一个 problem 是，把你的 2x12s cutting 成 right angle 有点 complicated，因为没有什么显而易见的办法可以 trace 出 correct angles。你要么发挥创意（_确实有_办法 trace 出来），要么翻出你的 trig 课本，弄清楚如何 calculate 这些 cuts 的 angle 和 position。

你大概还会想查一查，stairs 的 reasonable angles 是什么。cutting 时看起来 reasonable 的样子，可能和让人感觉 safe 的样子并不一样。另外，在这些 2x12s 上 cutting 那个 angle 时，你大概会想为 circular saw attach 一个 guide，因为 cut 必须相当 straight。

等你准备动手时，很快就会发现，要让 stair boards 全都处于 same angle 并不是 trivial 的事。你需要某种东西，能非常 consistently 地给出相对于 main board 的 angle。有了它，并且 drawn 好 lines 之后，你可能会沮丧地发现，那块看起来 straight 的 board 并没有_那么_ straight。Lumber 在制成后会 warps，因为它是在 new 且 wet 时 cut 的，现在却更 dryer 了，所以没有任何 lumber 是 perfectly straight 的。

等你回到 lumber 商店，买来一些 straighter 的 2x12s，再 redrawn 好你的 lines，就可以开始 screwing in 你的 brackets 了。这时你会发现，尽管它们在_开始时_是与所画的 lines aligned 的，但在 screwing them in 之后，你的 angle brackets 就不再那么 straight 了，因为 screws 没有相当 straight 地进入，现在反而把 bracket tightly secure 在了 wrong angle 上。你可以先 drilling guide holes 来解决这个问题。另外，你还得把它们移动大约一英寸，因为要让一个 screw 在同一个 hole 里以不同于第一次的方式进入，基本上是不可能的。

现在，你终于可以 screw in 那些 stair boards 了。如果你的 screws 是 longer than 2” 的，就得换一批，否则它们会从 board 的 top 戳出来，扎到你的脚。

在每个 step 和每个 level，都有大量会带来实质后果的 detail。

人很容易想：“那又怎样？”然后把这些 details 当作无关紧要的东西，或认为它们只是 stair carpentry 特有的。它们**确实是** stair carpentry 特有的；正是这一点使它们成为 details。但有着数量惊人的 meaningful details，这件事_并不_只是 stairs 特有的。近距离亲身接触 reality 时会遇到令人惊讶的 detail，这几乎是一种 universal property。

只要留心，你到处都能看到这一点。例如，你大概有过这样的经历：第一次做某件事，也许是种菜，也许是第一次使用 Haskell package，却因为遇到了那么多烦人的障碍而感到沮丧。后来你练习得更多了，又会对自己说：“天啊，原来一直都这么简单，我也不知道自己当初为什么费了那么大劲。”我们遇到了 universe 的一种 fundamental property，却误以为那是个人的不足。

如果你是 programmer，你可能会认为 programming 的 fiddliness 是 programming 的一种 special feature，但实际上，一切都是 fiddly 的，只是你初来乍到时才会注意到这种 fiddliness，而在 programming 中，你更常做以前没做过的事。

你可能认为，事物那种 fiddly 的 detailiness 仅限于 human centric domains，而 physics 本身则是 simple 且 elegant 的。在某种意义上，这是真的——physical laws 本身往往相当 simple——但这些 laws 的 manifestation 却经常是 complex 且 counterintuitive 的。

## II. 盯着锅里的水 Boiling

考虑一下 water 的 boiling。这很 straightforward，water 在 100 °C 时 boils，对吧？

不过，stairs 看起来也很 simple，所以我们还是再检查一下。

设想你身处 1800’s 初期，手里只有一支粗糙、没有刻度的 mercury thermometer，正试图弄清楚 temperature 的 physics。

走到炉子旁，在锅里放一些 water，开始 heating 这些 water，并在它 heats 的过程中仔细观察。

_（我建议真的去做一遍）_

你首先可能会注意到，许多 small bubbles 正在锅的 surface 上 gathering。这是 boiling 吗？water 还没有那么 hot；你甚至还能把手指伸进去。接着，bubbles 会更快地 appear，并开始 rising，但不知为什么，它们看起来像是“unboiling”。然后，你会开始看见一小片一小片的 bubble storms，也开始听到嘶嘶声。这是 Boiling 吗？算是吧？它其实_看起来_不太像 boiling。bubble storms 逐渐 grow larger，并开始 releasing 更大的 bubbles。最后，bubbles 变得很大，随着 bubbles 开始到达 surface，water 的 surface 也变得 turbulent。我们似乎终于到了真正的 boiling。我猜，这就是 boiling point 了？这似乎有点奇怪，如果之前发生的那些事情不是 boiling，那又是什么？

更麻烦的是，如果你用的是 glass pot 而不是 metal 锅，water 就会在 higher temperature 时 boil。如果你用 sulfuric acid 来 cleaned 那个 glass vessel，以 remove 所有 residue，你会发现，在 water boils 之前，你可以把它 heat 得高得多；而当它确实 boil 时，它会以一阵阵小型的 boiling explosions 的方式 boils，并且 temperature 会 fluctuates unstably。

更糟的是，如果你把一滴 water trap 在另外两种 liquids 之间并 heat 它，你可以把 temperature raise 到至少 300 °C，却什么也不发生。这简直有点像是在嘲弄“water 在 100 °C 时 boils”这句话。

原来，“boiling”比你想象的要 complicated 得多。

这种多得惊人的 detail 并不仅限于“human”或“complicated”的 domains；从 space travel 到 sewing，再到你对自身 mind 的 internal experience，它几乎是这一切的一种 universal property。

## III. Invisible 与 Transparent 的 Detail，以及陷入 Intellectually Stuck

你也许又会想：‘那又怎样？我想事物确实是 complicated，但我遇到 details 时留意一下就行；没必要专门思考这个问题。’如果你做的是 relatively simple 的事情，是人类已经做了很久的事情，那么往往确实如此。但如果你正在尝试做 difficult 的事情，做尚不知道是否 possible 的事情，那就不是这样了。

你的 mission 越 difficult，就会有越多 details 是为了 success 而必须理解的。

你也许希望这些出人意料的 details 与你的 mission 是 irrelevant 的，但事实并非如此。其中一些最终会成为关键。Wood 的 warp tendency 意味着，trace 一个 cut 比 calculate 它的 length 和 angle 更 accurate。superheating liquids 的 possibility 意味着，在 industrial processes 中 boiling liquids 时，使用 [packed bed](https://en.wikipedia.org/wiki/Packed_bed) 很重要，以免你的 process 变得 highly inefficient 和 unpredictable。一个 _full_ 是 fuel 的 rocket 与一个 empty 的 rocket 之间巨大的 weight difference 意味着，一个 reusable rocket 如果不能 throttle down 到其 original thrust 的一个 very small fraction，就不能 hover；而这又意味着，它必须 very precisely 地 plan 它的 trajectory，才能恰好在 reaches the ground 的时刻 achieve 0 velocity。

<table class="image"><caption>关于 colonizing the universe 的一些重要 details。</caption><tbody><tr><td><img src="https://johnsalvatier.org/assets/colonizing-the-universe.png" alt="Some important details for colonizing the universe."></td></tr></tbody></table>

你也许还希望，遇到重要的 details 时，它们自然会是 obvious 的，但事实也并非如此。这样的 details 并不会 _automatically_ 变得 visible，即使你正直接碰上它们。相反，事情可能只是显得 messy 和 noisy。在 thermometry 的早期，使用 brandy 和其他 liquors 制成的 ‘Spirit’ thermometers 曾得到普遍使用。它们甚至曾被考虑用作 thermometers 的 potential standard fluid。直到 18th century 的 Swiss physicist Jean-André De Luc 开展了细致的工作，physicists 才意识到，alcohol thermometers 是 highly nonlinear 的，而且会随着 concentration 而 highly variable，而 concentration 本身又很难 measure。

你大概也有过这样的经历：试着做一件事，因为一直不奏效而越来越沮丧，过了一段时间后，才终于意识到，你的 solution method 根本不可能奏效。

还有一种方式可以看出，留意到正确的 details 有多难：不同的人最终会留意到 _不同的_ details。我和哥哥曾经跟爸爸一起为 garage built 一组 stairs，遇到了一个问题：如何 determining 在哪里 cut 那些 long boards，才能让它们以 correct angle 放置。跟这个问题较劲了一阵之后（我说的确实是较劲，一块 16’ long board 可是很 heavy 的），我们争论了起来。我记得 trig 里有办法求出 angle，所以我想去翻出 textbook，思考一下。爸爸说：‘不，不，不，我们直接 trace 它吧’，坚持认为我们能想出该怎么做。

我继续争论，因为我觉得自己是对的。我对他十分恼火，他也对我十分恼火。回头想想，我认为自己看到了我们所做之事的 fundamental difficulty，而我觉得他并没有理解这一点（看看 stairs 的图片，试试你能不能看出来）；他只听到了‘我们 draw 几张 diagrams，再 compute 这个 angle’，却不觉得那是 solution。我想，如果他理解了我看到的东西，他会更愿意 draw 几张 diagrams。但与此同时，他也明白，diagrams 和 math 并不 account for wood 的 shape，而我没有意识到这一点。如果我们能把这些想法说清楚，本来可以达成共识。Drawing 一张 diagram 大概是个好主意，但 computing 那个 angle 大概不是。然而，接下来的 3 小时里，我们一直在互相生气。

在你留意到重要的 details 之前，它们当然基本上是 invisible 的。你很难把注意力放在它们身上，因为你甚至不知道自己在找什么。但在你看到它们 _之后_，它们很快就会深深融入你对世界的 intuitive models，以至于基本上变得 transparent。你还记得学习骑自行车或开车时那些至关重要的 insights 吗？那些让你擅长自己所擅长之事的 details 和 insights 呢？

这意味着，人真的很容易陷入 _stuck_。Stuck 在自己当前观察和思考事物的方式中。Frames 是由那些在你看来重要的 details 构成的。你尚未留意到的重要 details 对你而言是 invisible 的，而你 _已经_ 留意到的 details 则显得完全 obvious，你的目光直接穿过了它们。这一切都让你很难想象，自己怎么会漏掉重要的东西。

所以，如果你问一个 anti-climate change 的人（或一位 climate scientist）：‘什么能让你相信自己错了？’你很可能会得到这样的回答：‘如果最后发现我这一方所有的 data 都是 faked 的’，或者其他对 evidence 极其苛刻的要求，而不是‘如果我留意到我方 data 的 details 中存在许多重要的 mistakes，而我的同事又不愿谈论这些，我就会开始怀疑’。第二种情况远比第一种更可能发生，但如果你不密切留意，就永远不会看到它。

如果你正试图做 impossible 的事情，这种 effect 应该让你 _彻骨生寒_。这意味着，就在此时此刻，你可能已经 intellectually stuck，evidence 就摆在眼前，而你却看不见。

这个问题并不容易解决，但也并非不可能。我自己已经大体解决了它。改进的方向很明确：寻找世界上那些你平常不会留意到的 detail。散步时，留意一朵花中出乎意料的 detail，或者 road 上的 seams 暗示了这条 road 是如何 built 的。与某个聪明、却又显得 _错得那么离谱_ 的人交谈时，弄清哪些 details 在他们看来重要，以及为什么。在工作中，留意那场会议如果不是 Sarah 指出了那一件事，其实就不会有多少成果。学习时，留意哪些 details 真正改变了你的思考方式。

如果你不想陷入 stuck，就努力去 perceive 那些你尚未 perceived 的东西。

[评论](http://lesswrong.com/r/discussion/lw/p0a/reality_has_a_surprising_amount_of_detail/)

---

## 原文

## I.

My dad emigrated from Colombia to North America when he was 18 looking looking for a better life. For my brother and I that meant a lot of standing outside in the cold. My dad’s preferred method of improving his lot was improving lots, and my brother and I were “voluntarily” recruited to help working on the buildings we owned.

That’s how I came to spend a substantial part of my teenage years replacing fences, digging trenches, and building flooring and sheds. And if there’s one thing I’ve learned from all this building, it’s that reality has a surprising amount of detail.

This turns out to explain why its so easy for people to end up intellectually stuck. Even when they’re literally the best in the world in their field.

Consider building some basement stairs for a moment. Stairs seem pretty simple at first, and at a high level they are simple, just two long, wide parallel boards (2” x 12” x 16’), some boards for the stairs and an angle bracket on each side to hold up each stair. But as you actually start building you’ll find there’s a surprising amount of nuance.

The first thing you’ll notice is that there are actually quite a few subtasks. Even at a high level, you have to cut both ends of the 2x12s at the correct angles; then screw in some u-brackets to the main floor to hold the stairs in place; then screw in the 2x12s into the u-brackets; then attach the angle brackets for the stairs; then screw in the stairs.

<table class="image"><caption>Those goddamn stairs.</caption><tbody><tr><td><img src="https://johnsalvatier.org/assets/stairs-diagram.jpg" alt="Those goddamn stairs."></td></tr></tbody></table>

Next you’ll notice that each of those steps above decomposes into several steps, some of which have some tricky details to them due to the properties of the materials and task and the limitations of yourself and your tools.

The first problem you’ll encounter is that cutting your 2x12s to the right angle is a bit complicated because there’s no obvious way to trace the correct angles. You can either get creative (there _is_ a way to trace it), or you can bust out your trig book and figure out how to calculate the angle and position of the cuts.

You’ll probably also want to look up what are reasonable angles for stairs. What looks reasonable when you’re cutting and what feels safe can be different. Also, you’re probably going to want to attach a guide for your circular saw when cutting the angle on the 2x12s because the cut has to be pretty straight.

When you’re ready to you will quickly find that getting the stair boards at all the same angle is non-trivial. You’re going to need something that can give you an angle to the main board very consistently. Once you have that, and you’ve drawn your lines, you may be dismayed to discover that your straight looking board is not _that_ straight. Lumber warps after it’s made because it was cut when it was new and wet and now it’s dryer, so no lumber is perfectly straight.

Once you’ve gone back to the lumber store and gotten some straighter 2x12s and redrawn your lines, you can start screwing in your brackets. Now you’ll learn that despite _starting_ aligned with the lines you drew, after screwing them in, your angle brackets are no longer quite straight because the screws didn’t go in quite straight and now they tightly secure the bracket at the wrong angle. You can fix that by drilling guide holes first. Also you’ll have to move them an inch or so because it’s more or less impossible to get a screw to go in differently than it did the first time in the same hole.

Now you’re finally ready to screw in the stair boards. If your screws are longer than 2”, you’ll need different ones, otherwise they will poke out the top of the board and stab you in the foot.

At every step and every level there’s an abundance of detail with material consequences.

It’s tempting to think ‘So what?’ and dismiss these details as incidental or specific to stair carpentry. And they **are** specific to stair carpentry; that’s what makes them details. But the existence of a surprising number of meaningful details is _not_ specific to stairs. Surprising detail is a near universal property of getting up close and personal with reality.

You can see this everywhere if you look. For example, you’ve probably had the experience of doing something for the first time, maybe growing vegetables or using a Haskell package for the first time, and being frustrated by how many annoying snags there were. Then you got more practice and then you told yourself ‘man, it was so simple all along, I don’t know why I had so much trouble’. We run into a fundamental property of the universe and mistake it for a personal failing.

If you’re a programmer, you might think that the fiddliness of programming is a special feature of programming, but really it’s that everything is fiddly, but you only notice the fiddliness when you’re new, and in programming you do new things more often.

You might think the fiddly detailiness of things is limited to human centric domains, and that physics itself is simple and elegant. That’s true in some sense – the physical laws themselves tend to be quite simple – but the manifestation of those laws is often complex and counterintuitive.

## II. Boiling A Watched Pot

Consider the boiling of water. That’s straightforward, water boils at 100 °C, right?

Well the stairs seemed simple too, so let’s double check.

Put yourself in the shoes of someone at the start of the 1800’s, with only a crude, unmarked mercury thermometer, trying to figure the physics of temperature.

Go to your stove, put some water in a pot, start heating some water, and pay attention as it heats.

_(I suggest actually doing this)_

The first thing you’ll probably notice is a lot of small bubbles gathering on the surface of the pot. Is that boiling? The water’s not that hot yet; you can still even stick your finger in. Then the bubbles will appear faster and start rising, but they somehow seem ‘unboiling’. Then you’ll start to see little bubble storms in patches, and you start to hear a hissing noise. Is that Boiling? Sort of? It doesn’t really _look_ like boiling. The bubble storms grow larger and start releasing bigger bubbles. Eventually the bubbles get big and the surface of the water grows turbulent as the bubbles begin to make it to the surface. Finally we seem to have reached real boiling. I guess this is the boiling point? That seems kind of weird, what were the things that happened earlier if not boiling.

To make matters worse, if you’d used a glass pot instead of a metal one, the water would boil at a higher temperature. If you cleaned the glass vessel with sulfuric acid, to remove any residue, you’d find that you can heat water substantially more before it boils and when it does boil it boils in little explosions of boiling and the temperature fluctuates unstably.

Worse still, if you trap a drop of water between two other liquids and heat it, you can raise the temperature to at least 300 °C with nothing happening. That kind of makes a mockery of the statement ‘water boils at 100 °C’.

It turns out that ‘boiling’ is a lot more complicated than you thought.

This surprising amount of detail is is not limited to “human” or “complicated” domains, it is a near universal property of everything from space travel to sewing, to your internal experience of your own mind.

## III. Invisible vs. Transparent Detail And Getting Intellectually Stuck

Again, you might think ‘So what? I guess things are complicated but I can just notice the details as I run into them; no need to think specifically about this’. And if you are doing things that are relatively simple, things that humanity has been doing for a long time, this is often true. But if you’re trying to do difficult things, things which are not known to be possible, it is not true.

The more difficult your mission, the more details there will be that are critical to understand for success.

You might hope that these surprising details are irrelevant to your mission, but not so. Some of them will end up being key. Wood’s tendency to warp means it’s more accurate to trace a cut than to calculate its length and angle. The possibility of superheating liquids means it’s important to use a [packed bed](https://en.wikipedia.org/wiki/Packed_bed) when boiling liquids in industrial processes lest your process be highly inefficient and unpredictable. The massive difference in weight between a rocket _full_ of fuel and an empty one means that a reusable rocket can’t hover if it can’t throttle down to a very small fraction of its original thrust, which in turn means it must plan its trajectory very precisely to achieve 0 velocity at exactly the moment it reaches the ground.

<table class="image"><caption>Some important details for colonizing the universe.</caption><tbody><tr><td><img src="https://johnsalvatier.org/assets/colonizing-the-universe.png" alt="Some important details for colonizing the universe."></td></tr></tbody></table>

You might also hope that the important details will be obvious when you run into them, but not so. Such details aren’t _automatically_ visible, even when you’re directly running up against them. Things can just seem messy and noisy instead. ‘Spirit’ thermometers, made using brandy and other liquors, were in common use in the early days of thermometry. They were even considered as a potential standard fluid for thermometers. It wasn’t until the careful work of Swiss physicist Jean-André De Luc in the 18th century that physicists realized that alcohol thermometers are highly nonlinear and highly variable depending on concentration, which is in turn hard to measure.

You’ve probably also had experiences where you were trying to do something and growing increasingly frustrated because it wasn’t working, and then finally, after some time you realize that your solution method can’t possibly work.

Another way to see that noticing the right details is hard, is that different people end up noticing _different_ details. My brother and I once built a set of stairs for the garage with my dad, and we ran into the problem of determining where to cut the long boards so they lie at the correct angle. After struggling with the problem for a while (and I do mean struggling, a 16’ long board is heavy), we got to arguing. I remembered from trig that we could figure out angle so I wanted to go dig up my textbook and think about it. My dad said, ‘no, no, no, let’s just trace it’, insisting that we could figure out how to do it.

I kept arguing because I thought I was right. I felt really annoyed with him and he was annoyed with me. In retrospect, I think I saw the fundamental difficulty in what we were doing and I don’t think he appreciated it (look at the stairs picture and see if you can figure it out), he just heard ‘let’s draw some diagrams and compute the angle’ and didn’t think that was the solution, and if he had appreciated the thing that I saw I think he would have been more open to drawing some diagrams. But at the same time, he also understood that diagrams and math don’t account for the shape of the wood, which I did not appreciate. If we had been able to get these points across, we could have come to consensus. Drawing a diagram was probably a good idea, but computing the angle was probably not. Instead we stayed annoyed at each other for the next 3 hours.

Before you’ve noticed important details they are, of course, basically invisible. It’s hard to put your attention on them because you don’t even know what you’re looking for. But _after_ you see them they quickly become so integrated into your intuitive models of the world that they become essentially transparent. Do you remember the insights that were crucial in learning to ride a bike or drive? How about the details and insights you have that led you to be good at the things you’re good at?

This means it’s really easy to get _stuck_. Stuck in your current way of seeing and thinking about things. Frames are made out of the details that seem important to you. The important details you haven’t noticed are invisible to you, and the details you _have_ noticed seem completely obvious and you see right through them. This all makes makes it difficult to imagine how you could be missing something important.

That’s why if you ask an anti-climate change person (or a climate scientist) “what could convince you you were wrong?” you’ll likely get back an answer like “if it turned out all the data on my side was faked” or some other extremely strong requirement for evidence rather than “I would start doubting if I noticed numerous important mistakes in the details my side’s data and my colleagues didn’t want to talk about it”. The second case is much more likely than the first, but you’ll never see it if you’re not paying close attention.

If you’re trying to do impossible things, this effect should _chill you to your bones_. It means you could be intellectually stuck right at this very moment, with the evidence right in front of your face and you just can’t see it.

This problem is not easy to fix, but it’s not impossible either. I’ve mostly fixed it for myself. The direction for improvement is clear: seek detail you would not normally notice about the world. When you go for a walk, notice the unexpected detail in a flower or what the seams in the road imply about how the road was built. When you talk to someone who is smart but just seems _so wrong_, figure out what details seem important to them and why. In your work, notice how that meeting actually wouldn’t have accomplished much if Sarah hadn’t pointed out that one thing. As you learn, notice which details actually change how you think.

If you wish to not get stuck, seek to perceive what you have not yet perceived.

[Comments](http://lesswrong.com/r/discussion/lw/p0a/reality_has_a_surprising_amount_of_detail/)