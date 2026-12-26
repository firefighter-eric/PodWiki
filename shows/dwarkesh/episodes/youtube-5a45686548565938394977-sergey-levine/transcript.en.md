# Are the big labs about to eat robotics? – Sergey Levine

[00:00:00] Today I'm chatting with Sergey Levine, who is a professor of computer science at UC Berkeley and one of the co-founders of Physical Intelligence, which is a robotics model company.  
[00:00:08] And he's widely regarded as one of the world's leading experts in reinforcement learning.  
[00:00:12] I think the big question that people have right now about robotics models is just whether it will end up being the same thing that the labs are doing, or very closely descendant from what the labs are doing,  
[00:00:23] in the way that say their computer use models are descendant from the models they're developing.  
[00:00:28] And this is maybe like a deeper question, just about like will there be an intelligence explosion, where the labs are trying to develop AIs that are really good at doing ML research.  
[00:00:38] And one of the tasks of ML research is developing data efficient algorithms that make an AI really good at say rapidly learning a new video game.  
[00:00:46] And it seems like the skill which in humans allows us to rapidly learn a new video game is very linked to the skill which allows us to rapidly learn to teleoperate a new piece of robotics hardware,  
[00:00:55] much better than current software, current models can like teleoperate a piece of robotics hardware.  
[00:01:01] And so if that's the case, a vision that you could have is there's going to be what happened in mathematics happen to ML next year or in 2028.  
[00:01:09] And when that happens, you'll have AIs that are basically can like learn to operate robots about as well as humans can learn to operate robots within a matter of like hours to days.  
[00:01:19] What do you think?  
[00:01:19] What do you think that vision?  
[00:01:20] There's a lot wrapped up in that question.  
[00:01:22] I think that a big part of it is the extent to which the AI problem is a data problem or an algorithms problem.  
[00:01:30] So basically, that comes down to like what's the right lesson to learn from the the past, you know, five to ten years of AI research.  
[00:01:39] If we look at the progress in the field, there's definitely progress on algorithms, but on the whole, a lot of the capabilities are driven more by data than they are by algorithms.  
[00:01:49] And I think there's actually like a very fundamental reason why that's the case.  
[00:01:53] So insofar as your algorithm is better than random guessing, it's because your algorithm, you know, broadly construed your model or whatever, it's because it knows something about the domain that it's in.  
[00:02:04] The more your model understands about the world, the world that it's in, the more effectively it can acquire behaviors or solve problems in that world.  
[00:02:13] And the problem is that we often can't train our models on the entire universe, not even on on this planet, because you know the universe is really big, the planet is really big,  
[00:02:23] so we pick some slice of that.  
[00:02:24] And then the game that we can play is okay, how do we pick that slice so that when we use only that slice, we get good results on like the thing we really want.  
[00:02:33] No.  
[00:02:34] Right.  
[00:02:34] And that's basically the problem of data, right?  
[00:02:37] The the thing that we've seen again and again is that we can build very good solutions in domains where we get data.  
[00:02:49] So language is a great example of this because you can get lots of language data.  
[00:02:52] Computer vision, it was actually harder, but you can also get computer vision data, and with like a bit more work, you can get it into a form where it's effective.  
[00:03:00] Domains like math and code are very good because you can essentially auto generate lots of data.  
[00:03:06] But there are other domains that are much harder, right?  
[00:03:08] So there's a reason why, for instance, your favorite AI assistant will produce like infuriating writing that everybody can recognize instantly as being AI generated,  
[00:03:19] because that's that's a much harder domain to train on directly, because you train on directly, you need to actually show your writing to people and see how they react and stuff like that.  
[00:03:27] It's not impossible, it's just harder.  
[00:03:29] So I think there's a reason why we see this sort of like jagged frontier of capabilities.  
[00:03:33] And I think what it points to is that data is important.  
[00:03:36] I do want to address one important point, which is this doesn't mean that you can't have a really powerful kind of meta learning system that learns to adapt very effectively.  
[00:03:45] It doesn't mean that at all.  
[00:03:47] I think you can have that system.  
[00:03:48] I think the key is that system needs to really understand the universe that it's in.  
[00:03:53] So ironically enough, getting lots of data to really understand a particular universe is what enables you to then master other skills with less data.  
[00:04:01] Yeah, that makes sense.  
[00:04:02] I mean.  
[00:04:02] I guess it just comes down to a question about what will it be generalizing from, and how good can we expect that generalization to be?  
[00:04:11] Like within the domains in which AIs are trained, I think their meta learning is like quite exceptional.  
[00:04:17] You know, obviously, if anybody's used a coding agent, they're able to get it to write code and even do things like beyond writing code that are quite different from anything that was plausibly in the data distribution.  
[00:04:27] Now the I think what the labs are anticipating doing is that now we have these agents which are really good at basically building simulations, building video games,  
[00:04:37] building animated motion graphics that are derived from a game engine that they wrote themselves or built in Blender or something.  
[00:04:44] You know, hypothetically, I think you could do is like, hey, here's a video of the world, rederive that video just from code, including all like the contact forces and dynamics and deformation and everything,  
[00:04:55] such that a judge cannot tell the difference between the real video and like the simulation.  
[00:04:59] And you know, you might think that this seems implausible or something, but it just seems like the models have got incredibly good at like simulation over the last few months.  
[00:05:06] The way they've got incredibly good at math, and so you could have like just like maybe more progress over the course of six months or a year on like this kind of simulation.  
[00:05:13] It just seems like it would be very powerful, and it might still not be as good as the real world, but it just like the generalization gap would be much smaller,  
[00:05:19] such that like getting really good at the task of manipulating hardware in these simulated worlds would, with slight amounts of fine tuning, at least theoretically,  
[00:05:29] lead to AIs that are like really good at like you know adapting in simulated worlds to new kinds of hardware, new kinds of tasks that they do in those simulated worlds,  
[00:05:36] and then also the task of like building simulations that really replicate the physical world and the dynamics of the physical world.  
[00:05:42] And then like it seems, then the generalization gap seems like within the bounds of what we can expect out of deep learning, especially out of like the further progress in ML that might hypothetically happen as a result of RSI.  
[00:05:53] I think building simulation is very useful, and I think that this is a a tool that's going to be tremendously useful for a lot of robotics problems.  
[00:06:02] But there is a there is a challenge here.  
[00:06:04] I could explain this challenge maybe with an example.  
[00:06:06] So you know, a few years back, when people really started using AI assistance when ChatGPT came out and so on, one of the dominant ways to train LLMs with RL was with RLHF.  
[00:06:18] And RLHF was a really good idea because with RLHF you could actually get a model to generate text that people like.  
[00:06:24] But one of the things that people quickly noticed is that when the LLM is trained to generate text that sort of like looks right, that you know essentially tricks people into thinking that it's good,  
[00:06:33] sometimes it's good, but sometimes it'll like kind of produce things that look reasonable and very convincing, but are actually completely wrong.  
[00:06:39] It's hallucinations.  
[00:06:40] Yeah.  
[00:06:41] Now these days that situation is a lot better, and one of the things that really changed is LLMs are increasingly trained for actual outcomes.  
[00:06:50] This is sometimes referred to as RL from verifier feedback or whatever you want to call it, but it's essentially like RL, like actual RL, and that works a lot better because when you train it for outcomes,  
[00:07:00] it actually achieves the task, like the coding agents trained like actually produce working code rather than just produce code that is indistinguishable to you from good code.  
[00:07:09] And I think that's a very important lesson, which is that the objective that you optimize for really matters.  
[00:07:14] The trouble with getting a robot to actually do something is like it really needs to do that thing in the situation that it's situated in.  
[00:07:22] And it's not that simulation is like uniquely hard in that in that respect.  
[00:07:25] Like if you train it in an overly contrived laboratory environment, you actually get the same problem.  
[00:07:30] So you have to optimize the right objective.  
[00:07:32] And the trouble is that like the better your model gets, and the better your algorithm gets, the more effectively it optimizes objective.  
[00:07:39] So you end up in like an arms race.  
[00:07:40] And again, this is like not a new thing.  
[00:07:43] This this actually has happened before in other domains, and it's not it's not a bad thing either because every time this has happened, it has yielded very useful tools.  
[00:07:50] Like RLHF was very good.  
[00:07:53] It it was a useful tool, but it was a part of the solution.  
[00:07:55] And I think that these kinds of things that produce plausible outputs can be a part of the solution.  
[00:08:00] But I think there's more that's needed, and what's needed is to really optimize the objective that you want to accomplish.  
[00:08:04] Yeah.  
[00:08:05] I know we're getting in a rabbit hole, but I'm so tempted to keep going deeper in this rabbit hole because this is the part that I find especially interesting.  
[00:08:11] Because I think all these other questions about like timelines and hardware and whatever ultimately come down to this deeper question, which I think you are one of the world-leading experts on.  
[00:08:22] Like, what is intelligence now can be trained.  
[00:08:24] So it's worth going deeper into this.  
[00:08:26] I mean, this when you say RLVR gets past this sort of gap from simulation because you're actually optimizing for the thing you want.  
[00:08:38] I don't know if that's the best way to describe it because actually you are training in simulation, right?  
[00:08:43] Like my understanding is that the way these models are mostly learning or doing RL is not that like end users are using Claude to do something and the model is like learning from that.  
[00:08:51] It's really like there's all these environment companies that are basically making simulations and those simulations are generalizing to real things that users want.  
[00:08:59] And so I understand it's a different kind of like generalization gap because it's still both things happening on a computer.  
[00:09:06] But in one case you have like an actual user who might like want a different thing and is like interacting with it and changing the software and changing its feedback.  
[00:09:12] And in another case it's just like all you know fake judgment calls by LLMs.  
[00:09:16] So, anyways, I don't know.  
[00:09:18] I feel like the simulation real gap to kind of we can cross it, right?  
[00:09:21] I think I think that example actually illustrates the point because it is actually the user interactions that are probably the kind of the roughest edge, right?  
[00:09:31] Like this is maybe a bit too much of a tangent, but LLMs should in principle understand a lot about people because they're trained on stuff that people produced.  
[00:09:40] So you would think that of all the things that an LLM would be excellent at, it's like intuitive psychology, like understanding how users think and intuiting their intent.  
[00:09:51] But this is actually not that easy, and I think it's because it's actually quite a struggle to train the models to bring that knowledge to bear without that that that interaction.  
[00:10:01] Now they're still very useful.  
[00:10:02] Like you can still get them to do lots of things, but it is I think very illuminating as to where the rough edges are.  
[00:10:07] The freeform writing is another example or AI assistants.  
[00:10:11] Like these are all domains that have progressed quite a bit, but they have not seen nearly as much of an explosion as domains that are very verifiable.  
[00:10:21] Yeah, yeah.  
[00:10:22] Okay, so what is going to be different about because obviously all the foundation labs like OpenAI, Anthropic, etc.  
[00:10:27] Are going are spinning up robotics teams.  
[00:10:31] What is going to be different about the way you guys are approaching the challenge of building robotics models?  
[00:10:37] I am certainly not the only one that's going to say that data is really important.  
[00:10:40] In fact, probably if you talk to most people that work on foundation models, they'll agree with that statement.  
[00:10:44] And I don't think there's any reason why other companies can't do the same thing that physical intelligence is doing because if it's about data, like that's not that's not a deep,  
[00:10:54] profound realization.  
[00:10:55] But you know that's always the case with with technology development, right?  
[00:10:59] Like you know, in the end, you have to actually put the focus on that topic, execute on it really well, and get it to really work.  
[00:11:08] I think one there's there's one thing that is different, which is that I think robotics more so than other domains will be greatly improved by being able to leverage experience from deployed robotic systems for the reason that it'll be much more plentiful than other data sources.  
[00:11:26] And that's that is a big difference between robotics and other areas, right?  
[00:11:28] Because if we're talking about computer vision, well, you can get lots of images from the web.  
[00:11:33] If you're talking about autonomous driving, well, people drive cars all the time.  
[00:11:36] But in robotics, because there isn't a huge deployment base of robots, there is a lot more power in creating kind of a a self-improvement loop, something where you can actually leverage experience from deployed systems to make your models better.  
[00:11:50] And I think that is to some extent unique in robotics.  
[00:11:54] Yeah, in that world, if the data flavor was what matters, it seems like the company which is able to manufacture the most amount of robots.  
[00:12:03] Would, or at least make it so that the the if a robot is manufactured, it is their models which are deployed, and the telemetry shared with them would be in a position to win.  
[00:12:16] I mean, there's a question of what happens at the level of companies at the level of countries.  
[00:12:19] It is a widely known fact that almost all the robotics equipment manufactured today is being manufactured in China.  
[00:12:27] At the level of companies, it does seem like Anthropic sitting on 200 billion dollars of cash is like, you know, I don't know how much it costs to manufacture robots or spin up the factories and stuff.  
[00:12:39] But then, then if it just becomes like an industrial question of who can make the car factories, but for robots, it does seem like it will be this industrial kind of process that either China or like these really big companies would be in a position to absorb.  
[00:12:53] It's a very interesting question.  
[00:12:54] I mean, I think there's no doubt that at some level robotics is an industrial problem.  
[00:12:57] It's just an industrial problem that is very deeply tied to the underlying tech.  
[00:13:02] And depending on how the tech evolves, the industrial problem changes, right?  
[00:13:06] But you know, it's it's not always the case that whoever has the most money ends up with a better solution, right?  
[00:13:15] In the, you know, it used to be that Anthropic had a lot less money than OpenAI, for example, and yet they managed pretty well.  
[00:13:21] And it used to be that OpenAI had less money than Google.  
[00:13:23] So the the tech matters.  
[00:13:26] The other thing is, you know, robotics is.  
[00:13:30] I think it's very tempting for people to think of robots in a very homogeneous way, like you kind of think of a robot as basically like a mechanical version of a person.  
[00:13:39] But I don't think that's the future that we're going to get.  
[00:13:41] I think the future we're going to get is kind of like what we saw with computers, that you know you could have a computer that sits on your desk, you have a laptop,  
[00:13:47] you could have a computer in your pocket, and there isn't like one archetype of a computer.  
[00:13:53] And what really made computing explode and become so ubiquitous was a nice way to decompose it into a hardware problem and a software problem.  
[00:14:02] And the operating system, incidentally, is what enables that, right?  
[00:14:04] The operating system makes it possible for lots of people to innovate on computer hardware, for other people to innovate on applications using their understanding of that application domain,  
[00:14:12] and to have this interface that supports that.  
[00:14:15] And I think that interface for a robot would be this intelligence layer.  
[00:14:19] Interesting.  
[00:14:20] So you could imagine a situation where you are like, okay, everybody else buys the robots, but if you want to get the highest throughput, you you want to basically you you have it you want it doing a job,  
[00:14:33] like you wanted you know packaging food or moving things around in a warehouse or something.  
[00:14:37] And if you use Py's models, then you'll just get like higher throughput out of that robot.  
[00:14:43] You'll just be like 10% more efficient, or they like make less mistakes or something.  
[00:14:47] And in exchange for getting 10% more tasks done with the same amount of capital equipment, you're willing to give Py the ability to like learn on that data, and then like that data ends up being something that like then makes so that like now your model is like 20% better than the competitors at like getting tasks done in the same amount of time or something like that.  
[00:15:05] Yeah, and there's lots of ways that this kind of thing could work.  
[00:15:07] I don't I don't think I could like produce an entire business model in a in a 30 second answer, but but I think that you know it may it may be that things will work differently.  
[00:15:18] It may be that there will be some sort of consortium shared data, whatever.  
[00:15:24] Like there's there's there's many ways to imagine that kind of stuff playing out.  
[00:15:27] But I think that what what I'm fairly convinced of is that a future where robotics really works is going to be heterogeneous in the sense that we'll want many different kinds of robots,  
[00:15:40] and where data from robots will be important for making models better.  
[00:15:45] One reason that it's hard to catch all the bugs in your software is that even simple programs have this combinatorial explosion of things that can go wrong, and you can't enumerate these things and test them out one by one.  
[00:15:56] Nor can you hope to just stumble upon them.  
[00:15:58] In random rollouts, you need a way to intelligently reduce the search space in order to make testing tractable.  
[00:16:05] That's why my sponsor, Antithesis, runs your software inside a deterministic computer that they use to actively steer your tests towards bugs.  
[00:16:14] This steering relies on AlphaGo-style tree search, except the win condition is breaking your software.  
[00:16:20] To choose its moves, Antithesis uses heuristics built up from years of building and testing distributed systems.  
[00:16:27] The team behind Antithesis previously built FoundationDB, which is the database that powers iCloud.  
[00:16:33] To score its positions, Antithesis checks whether it's reached new code or a rare state or a situation new flag is important.  
[00:16:40] So a high-scoring position usually means that it's in an under-explored part of your software state space, which is exactly where bugs are most likely to hide.  
[00:16:49] When it reaches a position like that, Antithesis saves the exact moment and forks dozens of parallel timelines, searching thoroughly enough that you can either find a bug or gain confidence that there isn't one.  
[00:17:01] Go to antithesis.com/torquesh to learn more.  
[00:17:05] How do you think about the progress you've seen in robotics, not only over the last two years that you've been doing physical intelligence, but maybe over the last 15 years that you've been doing machine learning research?  
[00:17:21] Yeah, so I guess if we go back about 15 years, this was you know right around the time when deep learning was taking off, and the big milestone around that time,  
[00:17:32] which was 2016, a few years later, was AlphaGo, and I think that one of the dominant ideas in robotic learning at that time was the idea that we could have robots learn from scratch through autonomous interaction and actually get to some like interesting level of performance,  
[00:17:55] and that was a very radical idea at the time, like you know that was coming on the heels of a different wave of AI technologies.  
[00:18:03] So kind of the deep learning transformation, this was around the time when there was a lot of excitement about deep RL, and the idea was well, you could like turn on the machine and we'll start moving and do a bunch of stuff kind of from scratch.  
[00:18:13] And I think that was a good idea, but it was an idea that was missing something.  
[00:18:16] So I worked on this quite a bit.  
[00:18:17] Back then, we had this project that was nicknamed the Arm Farm at Google, where we set up lots of robots in a room and we had them exploring.  
[00:18:25] And I think it was a very interesting set of experiments to do that showed some very nice results, like you actually get interesting behaviors through exploration,  
[00:18:32] but it was missing something.  
[00:18:34] And what it was missing was prior knowledge.  
[00:18:38] It was missing an understanding of the world.  
[00:18:40] So you could have a system that could try out a bunch of stuff and it could do really well at motor skills like picking up objects, but what you couldn't do is you couldn't tell it like,  
[00:18:47] hey, now figure out how to cook a meal, for instance.  
[00:18:51] So what I think was perhaps the most important transformation after that is the the coming together of robotics and foundation models, and this happened in the 2020s,  
[00:19:02] and this was basically the event that most directly inspired us to start Physical Intelligence as a company.  
[00:19:11] The the idea at the time was well, okay, there were LLMs, and LLMs were really good at getting semantic knowledge, and in the early 2020s, people also figured out how to take LLMs and connect them to vision,  
[00:19:27] get them to actually perceive the world, and that was very powerful.  
[00:19:30] It was actually quite a radical idea compared to how computer vision had been done previously to that, because now instead of having a vision system that is trained for a specific task like classifying ImageNet,  
[00:19:40] you get kind of a general-purpose vision system.  
[00:19:42] So the idea was well, let's take all of the all of the stuff about having robots explore the world and collect experience and connect it with the prior knowledge in language models in the same way that vision had been connected to language models.  
[00:19:54] And it was a in robotics context.  
[00:19:57] This was a very weird idea because robotics, you know, on the surface looks about as far away from LLMs as it could get.  
[00:20:04] Now, of course, these days we wouldn't see it that way.  
[00:20:06] But back then, this was considered kind of a really strange thing to do.  
[00:20:09] But it turned out to work really well.  
[00:20:10] And what what the reason it worked well is that it kind of patched that hole in traditional robotic learning, which was the hole of prior knowledge.  
[00:20:18] And once you bring to bear prior knowledge, and you can have a machine that goes out into the world and does stuff, then essentially what you get is the beginnings of a solution to what is probably the hardest problem in robotics,  
[00:20:33] which is the problem of robustness.  
[00:20:34] Okay, so robustness.  
[00:20:35] What does that mean?  
[00:20:36] That means that you can put a robot onto the world, and it can do some complex task, and it will do it reliably.  
[00:20:44] And that basically breaks down into two parts: the thing it's supposed to do, the expected case, should work really well.  
[00:20:50] And then when something goes wrong, the unexpected case, it should handle it with common sense.  
[00:20:55] So if you practice something, if you get lots of data for it, then you do a really good job of the expected case, and that's really really important.  
[00:21:00] But if you have common sense, then you can also handle the unexpected case because if something goes wrong, you're like, hey, okay, I was supposed to be assembling this thing,  
[00:21:07] but I dropped this part.  
[00:21:08] So what I do?  
[00:21:09] Well, I should pick it up off the floor, and maybe if it needs to be clean, maybe I should like you know clean it off or something, right?  
[00:21:13] So that's the common sense.  
[00:21:14] And if you get both of those things together and integrate them properly, then you can have an actual robust system.  
[00:21:21] And that's what put us on the on the path that we're on now.  
[00:21:24] Okay, so I want to hear your perspective on what maybe the next two to five years will look like in robotics, maybe in AI generally.  
[00:21:35] Like, what kinds of landmarks can we expect?  
[00:21:38] Will the progress in robotics look more like what we've seen in say mathematics, where we went from getting you know high school level performance to superhuman within a matter of like a year or two,  
[00:21:50] or will it look something like personal assistance, where it's like, yeah, there's, or maybe creative writing, as you mentioned, yeah, there's like progress over time,  
[00:21:56] but it's not really clear how how far it's getting, and it's certainly not getting to like broadly human level extremely rapidly.  
[00:22:04] It's a very nuanced question because robotics is in some ways easier and in some ways a lot harder.  
[00:22:10] I think that a major milestone that will probably be an inflection is when there are a lot of robots out in the world.  
[00:22:22] Insofar as AI is a data problem, robotics has a very tough version of that problem.  
[00:22:26] And robots that are out there in the world in large numbers will to a large extent bridge that problem.  
[00:22:34] But that means that right now we're we're going to see seemingly slower progress in terms of robots being around us until there's enough of them, and then it takes off.  
[00:22:43] The more technical part of this, um, I think last time we talked, I gave you some non-answer about the number.  
[00:22:51] I'll still give you a non-answer, but I think I said something like, oh, like you know, single digits, right?  
[00:22:56] Until there's like robots that are actually practically usable.  
[00:22:58] Single digit years, sorry.  
[00:22:59] Yeah, yeah.  
[00:23:01] I think if anything, these things are progressing faster than I would have thought.  
[00:23:04] And what what I want to emphasize here is I think there's stages to this.  
[00:23:08] There is a bootstrapping stage where the problem is like how do you get something to be useful enough?  
[00:23:14] And then there is the continual improvement stage.  
[00:23:17] Now, to me, the continual improvement stage is by far the most interesting because that's like that's kind of what I would call real AI.  
[00:23:21] AI that actually improves continually through its experience, explores the world, learns more things about it.  
[00:23:28] You know, like the this is not the most economically relevant thing, but the thing I would be most excited about is like the first time that we send an AI powered robot to go explore another planet.  
[00:23:37] Like that would be amazing because then it's truly exploring and finding things that no human had ever seen.  
[00:23:42] Yeah.  
[00:23:43] You know, while that's maybe a whimsical example, I think it illustrates a point that it's actually the continual improvement phase that is the most powerful because that's when you can have machines that figure out how to do things that people could never figure out.  
[00:23:53] They could figure out how to control embodiments that people can maybe think of building, but could never think of controlling.  
[00:24:01] And that's that's that's the most important part.  
[00:24:03] And then to bootstrap that, we need to get that robustness problem really nicely squared away.  
[00:24:09] Get machines that are really good at doing the thing that they're supposed to do in distribution, and have the common sense to and repertoire of skills to recover from the unexpected.  
[00:24:17] But but I do want your sense of like how fast these things are going to happen because you know somebody can be listening to this, and I think, or I I am listening to this,  
[00:24:26] and I want to know should I expect basically next year having robots that are like capable of going to an Airbnb and then a guest has just left and they turn over the whole thing,  
[00:24:37] clean everything, and it's ready for the next guest, or something like get an unopened IKEA box of like a random piece of furniture and have to assemble it.  
[00:24:45] Is this the kind of thing that we can expect?  
[00:24:48] I know it's obviously a probability.  
[00:24:50] You know, things may or may not happen, but is this like a plausible thing in a year, in five years, as you see things unfold?  
[00:24:56] What when?  
[00:24:57] I'm going to slightly evade your question for the for the reason that I I honestly don't know the answer, but I do think I could say a few things about those examples and maybe something a little bit more satisfying to to make it up to you.  
[00:25:07] So for your two examples, interestingly enough, the IKEA furniture example is probably infinitely easier than the Airbnb example.  
[00:25:15] Why?  
[00:25:15] Well, because with the IKEA furniture, you kind of know what you're getting, and all you have to do is deal with that that domain.  
[00:25:21] Whereas with the Airbnb, you could find anything in there.  
[00:25:23] Yeah.  
[00:25:23] And I think that example, it's a very.  
[00:25:25] I think you gave two very nice examples.  
[00:25:27] I think it kind of illustrates why there's so much uncertainty because it's the unpredictable nature of the real world that results in the complexity.  
[00:25:34] And there's a big difference here between let's say a coding agent and a robot, because with a coding agent, it is a to a large extent a human in the loop process.  
[00:25:43] Even a very autonomous coding agent, like if you're going to delegate some some large thing to it, it's working with a person or a human team and things like that.  
[00:25:51] Like you know, there's a reason why coding agents haven't fully supplanted all human software engineers.  
[00:25:57] But with a robot, the value really comes from letting it clean the Airbnb on its own, because if it requires you know a team of people that are working with it,  
[00:26:04] sort of defeats the point.  
[00:26:05] Yeah.  
[00:26:05] So I think the IKEA furniture stuff will happen much sooner.  
[00:26:09] The Airbnb thing will happen much later.  
[00:26:11] Is the IKEA thing plausible to you in a year?  
[00:26:14] Yeah, I think so.  
[00:26:15] I think that there's there's a lot of asterisks attached to that, which is well, is it like any IKEA item that you bring to your home and drop in front of a robot,  
[00:26:25] or is it you know a fixed set of items?  
[00:26:28] But I think in general, this is a much much more manageable problem.  
[00:26:32] Yeah.  
[00:26:32] This I mean that would be pretty wild because I think people are not anticipating that in a year or two you could have.  
[00:26:39] I don't know.  
[00:26:40] I've like assembled IKEA furniture.  
[00:26:41] It's like it takes a human.  
[00:26:43] It's like a hour long task.  
[00:26:46] It's it like requires manipulating lots of things in subtle ways.  
[00:26:49] I'm sorry, I'm I'm not bragging about assembling IKEA furniture.  
[00:26:52] I I can believe you're excellent IKEA furniture.  
[00:26:55] But I I do want to double click on something there because I think what you're bringing up is a very there's like a very interesting aspect of the robotics problem wrapped up in that,  
[00:27:02] which is one would think that to do a task that takes an hour, you just need very good skills for each of the stages of that task.  
[00:27:10] Yeah.  
[00:27:10] That is not true.  
[00:27:12] To do a task that takes an hour, you need a huge repertoire of skills to handle all the things that will go wrong.  
[00:27:18] So and and this is like little stuff that we hardly think about because people are so good at this.  
[00:27:22] But you know, if you you pick up the little screw and then you drop it and it rolls under the couch, right?  
[00:27:28] What are you going to do, right?  
[00:27:30] So you know, generally people aren't too perturbed by this because you know how to move a couch out of the way and you know how to get the screw.  
[00:27:35] But the point is that each of those little each of the stages has these branching points with a million possibilities that need to happen.  
[00:27:41] Yeah.  
[00:27:42] And that's why general purpose models are so important because if you have a general purpose model that has a broad repertoire of motor skills.  
[00:27:50] Then it can correct all those mistakes and do tasks that take a really long time, but if it can only do the stages of the task, then you're exponentially less likely to finish the task the longer it is.  
[00:28:01] Yeah, I I am a bit confused about this way of thinking about it because so you guys just released your new model Pi one, and one of the things you guys talked about in the announcement is that I'm sure people have seen this meter horizon length thing where the you know the length of the programming task that AIs can do has been increasing over time as measured by how long it would take a human to do that same task.  
[00:28:22] And you guys are seeing a similar trend in robotics, but it's a bit confusing.  
[00:28:25] Or the fact that that's happening is not confusing.  
[00:28:27] The confusing thing is like how to think about it because it's sort of over determined that AIs in general are really getting much better at keeping track of plans over long periods of times.  
[00:28:37] Like we just talked to Astro or Fable, it can just like look at an image and be like, hey, that screw rolled under the couch.  
[00:28:42] You probably need to move the couch now.  
[00:28:44] That's like the next step.  
[00:28:45] Whereas an AI maybe two years ago wouldn't have that same ability to put together a long put together a plan and deal with mistakes.  
[00:28:52] And it feels like the missing thing is just that like low level motor policy or like actually figuring out how to move the couch and figuring out how to grab the screw from under the couch and sneak it in there and things like that.  
[00:29:02] So maybe that's the wrong way to think about it, but it does seem like the it's a short horizon thing that's a bottleneck.  
[00:29:07] No, and like the other thing is kind of over determined from general AI progress.  
[00:29:10] It's a it's a bit of both, and let me try to think of a concise way to answer this.  
[00:29:16] So it comes down to how you represent the world.  
[00:29:20] So the the problem is that the real world doesn't present clean abstractions.  
[00:29:26] So if you if you're implementing a piece of code, you would have clean abstractions.  
[00:29:30] You'd have an API, and you you know every time you call every time you make a call to like add two numbers together, you're going to get the the sum of those two numbers.  
[00:29:37] You're not going to like randomly get division some of the time.  
[00:29:40] The the real world basically never has clean abstractions.  
[00:29:44] There's a one example I can give you.  
[00:29:46] This is actually like a real thing that we encountered when we were evaluating Pi one.  
[00:29:50] Is we have this cooking task, and one of the ingredients that we have in our in our evaluation set is this plastic container with mushrooms with a with a plastic piece of film on top,  
[00:29:58] and you have to peel it back.  
[00:30:00] I really hate these things because I you know the little tab always breaks off, and you have to like fumble with it for a while.  
[00:30:05] And this is like a nice example of a case where the low level physical behaviors really tie very deeply to high level planning, because you could say, okay, maybe what I should do is I should just grasp this little plastic tab and pull on it.  
[00:30:18] Okay, fine.  
[00:30:18] Maybe sometimes you pull on it and it works.  
[00:30:20] Sometimes it doesn't work.  
[00:30:21] Sometimes the little tab breaks off, and you have to do something different.  
[00:30:24] Sometimes it's not there to begin with, and you have to fumble with some other piece.  
[00:30:27] And sometimes you have to decide that like, hey, this isn't working.  
[00:30:29] Let me like get a knife and like slice it open.  
[00:30:31] And the problem is that those decisions are very intimately tied to the low level behaviors.  
[00:30:36] So you know it's certainly if I was doing this, I can't just like look at the thing and say like, oh, I'm going to have to get the knife.  
[00:30:42] I try with it play play with it a little bit, and the other thing is I hardly have to think about it.  
[00:30:47] Like sort of the the physical representation just sort of like yeah come to mind.  
[00:30:51] It's it's always very hard to describe these things for exactly the same reason why it's hard to implement them, which is we represent the world in these very physical ways because it's so intuitive to us.  
[00:31:03] Yeah.  
[00:31:04] And because they're so intuitive, we can't explain it in words.  
[00:31:08] In fact, it actually goes the other way.  
[00:31:10] We actually use physical analogies to help us intuit complex abstract concepts because the physical stuff is just so natural to us.  
[00:31:17] We'll say like, hey, that company has a lot of momentum, or that person hit like a wall in the in their research, and these are bizarre things to say if you think about them logically,  
[00:31:27] but they completely make sense to us because it's so natural to us to think that way.  
[00:31:31] Yeah, I mean that's really interesting, and I get your point.  
[00:31:35] So this brings us back to the question we started with, which is will the Foundation Labs just eat the software part of this puzzle?  
[00:31:42] So I get your point that if you're thinking about Astro controlling a robot, maybe it's like me.  
[00:31:46] I'm like I won't open this cabinet, and I go tell my like Siamese twin to like open the door, and then I do the thinking about like, well, the cabinet door open properly or not.  
[00:31:55] And it would be better if the whole thing was unified.  
[00:31:57] I wonder how we think about things like Skydive that just came out the other day.  
[00:32:01] This is OpenAI's native computer use agent, which I think they said is five hertz, so it's just like incredibly rapidly able to take actions on your computer.  
[00:32:11] But we don't know how it's trained or how it works.  
[00:32:13] But it seems like it interleaves audio, video, taking actions, understanding what's happening on the computer, what you're asking it to do, all at once, in the kind of way in which which is getting closer to the way humans,  
[00:32:25] you know, think and operate their body at the same time.  
[00:32:28] Do you feel like that is coming close to the kind of architecture which would be applicable to robotics as well?  
[00:32:35] Yeah, I think it's not an accident that the perception capabilities of of these kind of AI agents have increased at around the same time when companies really started focusing on computer use.  
[00:32:46] That's not an accident at all.  
[00:32:48] And I I think this like really to me supports this idea that understanding action and interaction is really fundamental to kind of real AI AI that really deeply solves the kind of problems that people can solve.  
[00:33:04] So I think I think it's a very nice illustration.  
[00:33:06] I think that the the lesson I would take away from it is like that's very good.  
[00:33:10] And what we need to do is we need to go to the next level.  
[00:33:12] We need to go to the point where we have systems that are trained by understanding interaction in the physical world, the kind of interaction that we can do intuitively and without the necessarily relying on the clean abstractions.  
[00:33:24] So, but I think there is a very important lesson there.  
[00:33:25] And I think the really important lesson is that if you train for interaction for for actions, then that really drives a lot of this kind of deeper understanding.  
[00:33:35] There's this very well known experiment on the development of visual acuity in kittens.  
[00:33:43] So the so some researchers took juvenile cats and they put them in this contraption where basically you have two two cats.  
[00:33:52] One of them gets to walk around and look at stuff.  
[00:33:54] The other one is sitting in a little basket so that it sees everything that the first cat sees, but it doesn't get to actually control the movement.  
[00:34:02] So basically, one of them controls the experiences of the other.  
[00:34:04] And what the researchers did is they they they let them do their thing for a while.  
[00:34:10] These were juvenile cats, so it was like during the critical period when they're developing basically their ability to see.  
[00:34:16] And then after they had their their little experience, they they do a test of visual acuity, basically figure out how well did their visual system develop.  
[00:34:22] And they're both seeing the same thing, but one of them is controlling the motions.  
[00:34:24] And what they found is that the cat that was passive develops much worse visual acuity than the one that was controlling the movements.  
[00:34:30] You know, to me, the lesson from this kind of stuff is that I think it offers a hint as to why people can learn things seemingly very efficiently.  
[00:34:40] Why you know a four year old can develop more sophisticated motor control than the best robots we can build.  
[00:34:46] That even though the total amount of data might seem like it's not as large, the quality of the experience is very high because you're controlling what you do in the world,  
[00:34:56] observing its consequences, and it's coming at you with the kind of the full richness of the physical experience.  
[00:35:02] This is a this is kind of an abstract thing because you know this is this is not something that we've seen happen with learning purely from language.  
[00:35:11] Language sort of like distills out human experience into a particular form that's very convenient for for learning.  
[00:35:17] But I think it's kind of like the tip of the iceberg.  
[00:35:18] There's sort of the iceberg of all the cognitive abilities you get, and the part above the water is the part that we can express in these kind of symbolic ways,  
[00:35:26] and the part below the water is all the stuff that it turns out to be very hard, but it's very hard for us to express.  
[00:35:31] So there's a bunch of reasons why you might want to vibe code some internal tools at work.  
[00:35:36] For example, maybe you want to consolidate all your customer information in one place.  
[00:35:40] You want to get your deal information from Salesforce, your billing history from Stripe, your usage data from Snowflake.  
[00:35:45] Right now, companies basically have two options for giving vibe coded apps access to internal data.  
[00:35:51] One option is to have IT set up custom connections and permissions per app.  
[00:35:56] This keeps data secure, but slows everything down.  
[00:35:59] The other option is to just let employees wire their apps directly to company tools.  
[00:36:04] This is fast, but it's a huge security risk.  
[00:36:07] You end up with apps with no login or access controls.  
[00:36:10] My sponsor, WorkOS, built Atlas to give companies a third option.  
[00:36:16] Your IT department connects tools like Salesforce and Stripe to Atlas ahead of time.  
[00:36:21] That way, if your app needs to connect to one of those tools, your agent can send a request through Atlas, and IT can just press yes or no.  
[00:36:28] Once your app is ready, Atlas will host it.  
[00:36:30] So if your colleagues want to use it, they can log in with their company credentials.  
[00:36:34] Because Atlas works with your identity provider, it already knows your existing roles and groups.  
[00:36:39] So if you end up launching that customer dashboard, you can give it just to the sales team while keeping everyone else out without having to set up permissions yourself.  
[00:36:48] Atlas is in early access.  
[00:36:50] Get access at workos.com/atlas.  
[00:36:52] Here's how I see the cruxes in this like robotics conversation.  
[00:36:59] There is this one crux of well, if you get an intelligence explosion and you have this learning algorithm, they can really rapidly learn to do robotics.  
[00:37:06] Is that is that how you get wide diffusion of robotics, or is it going to be similar to the way in which AIs got better at say coding or math or these other knowledge work skills,  
[00:37:16] where it's you know they're really derpy, they're really short horizon at first, and then they have to get better and better in this like fledgling way.  
[00:37:23] And I guess that is just an open question that depends on whether we're going to get some intelligence explosions soon.  
[00:37:28] In the world where we don't, I think the deployment and diffusion of AIs in knowledge work has a lot of interesting and hard to anticipate ex ante lessons about about the economy.  
[00:37:46] Honestly, like one of these things is the difference between being able to do tasks and doing jobs end to end.  
[00:37:53] It's been very striking that you have these benchmarks like GDP val and you have AIs that are getting more than fifty percent on GDP val, which is supposed to be like the face value or the face promise of this kind of benchmark is that if you can master this benchmark and you can like do all the jobs,  
[00:38:10] but that's clearly not the case, right?  
[00:38:11] As far as economists can tell, there's been very little impact from current AIs on white collar employment.  
[00:38:18] And so that's interesting to consider in the context of robotics, where I don't know, maybe robotics is a different kind of domain where maybe just this kind of like ability to reliably do singular tasks is enough to fully automate many jobs.  
[00:38:31] But I wonder if you think about that, where we've seen these things are like you know they can like make you a spreadsheet and they can like make you a cool video,  
[00:38:38] but I'm not like I'm gonna I can this can replace my video editor or this can replace an accountant.  
[00:38:43] So I'm not an economist, I'm not very well positioned to talk about the economic part of this, but from an AI standpoint, there's there's an interesting I think lesson to be learned from this.  
[00:38:53] I think there's a reason why this is the case, and the reason is that the more you go from an individual task like writing a piece of code to what would be an entire job that a person might do,  
[00:39:06] the harder it is to kind of put it in a box.  
[00:39:09] The harder it is to delineate its boundaries, right?  
[00:39:12] You know, something I'm very familiar with a a person working on building AI systems.  
[00:39:19] You know, their job might involve writing a bunch of code, running a bunch of experiments, but it might also involve like going and figuring out where to get data,  
[00:39:27] and it might involve like going and interviewing somebody for to to to hire them to to join the company, and it might involve like many other things.  
[00:39:35] Going on a podcast.  
[00:39:37] That's right.  
[00:39:38] And basically, once you expand those boundaries enough, eventually they encompass a very large fraction of the kinds of things that you see in in the greater wider world,  
[00:39:50] and it's hard to to like put them inside this box of like oh, you're just writing software.  
[00:39:54] So I so I think it is part of that theme.  
[00:39:56] Now, what does that imply for robots?  
[00:39:59] I think in the long run, I'll start with like the big picture, and then I'll talk about the smaller picture.  
[00:40:03] In the long run, in terms of the big picture, I am very optimistic, perhaps a little bit irrationally so, that AI systems that are trained on embodied physical experience—the kind of experience that we ourselves used to learn—will see the world more like how we see it.  
[00:40:20] And I think that that will be that'll bring us much closer to AI systems that reproduce some of our flexibility and some of our adaptability.  
[00:40:28] So I think, in terms of the big picture, the true reason why I work on robotics is because I think that that is the way to get AI systems that are as flexible as humans are.  
[00:40:38] But in terms of the smaller picture, I think that there's there's no reason to think that robots won't be useful if they can act in a partially independent way.  
[00:40:50] So certainly, there are some places where you just kind of want to like throw them out there and forget about it.  
[00:40:54] There's other cases where they might be working on a team with people.  
[00:40:57] They might be working under partial oversight and things like that, and that's actually a good thing.  
[00:41:01] Like that's the kind of environment where we won't see like mechanical people walking onto a job site.  
[00:41:08] What we will see is increasingly more and more sort of ubiquitous automated work all around us, supporting what people already do.  
[00:41:16] And this is not just like sort of like a politician's answer to say like oh everything will be okay, but this is actually my answer based on exactly the observations you you made about how this has panned out in other domains.  
[00:41:25] Yeah, another interesting thing that's happened is that we have AIs that can do many parts of what a mid tier software engineer does, but importantly, not all parts of it.  
[00:41:35] And yet, what has happened is not that like all the accountants or large amounts of lawyers and large amounts of software engineers have gotten laid off.  
[00:41:44] Instead, the economic impact is just that like the mom and pop accounting shop just works the exact same as it used to before, but now every Jane Streeter is using a million dollars of claw tokens or something,  
[00:41:54] right?  
[00:41:55] And so this intensification has been, I think, a counterintuitive aspect about how AIs have been deployed in knowledge work so far.  
[00:42:04] And I wonder what the analogous thing is for robotics, where I think in the naive way we think about automation is that there's this tide that is like slowly replacing individual humans with robots.  
[00:42:17] But I wonder if there's going to be some intensification thing, or like what what is the intensification thing in robotics look like?  
[00:42:22] It's a very good question.  
[00:42:23] I I think it takes a great deal of imagination to to answer that.  
[00:42:27] I don't think I have enough imagination to like answer it accurately, but just to kind of you know share a few thoughts about this.  
[00:42:33] I do think that personal computers are a really nice analogy.  
[00:42:36] Like you know, before personal computers were a thing, the way people thought about computing is like it's an industrial device.  
[00:42:41] It's the size of a room.  
[00:42:42] You get it and you use it to solve like some really difficult problem.  
[00:42:45] Like you're going to use it to like crunch through a bunch of numbers for building your like space rocket or something.  
[00:42:50] But when personal computers became a thing, you just stick them everywhere.  
[00:42:52] Like you have a computer in your refrigerator.  
[00:42:55] Your refrigerator probably doesn't need a computer, but it makes it like a little bit nicer.  
[00:42:58] Yeah.  
[00:42:58] So now imagine that physical stuff becomes that ubiquitous.  
[00:43:03] Like you could have a robot arm whose sole job is to be in your refrigerator to like sort the different foods that you keep there.  
[00:43:09] Yeah.  
[00:43:10] No other job at all besides that, right?  
[00:43:12] You could you know you you go to to the grocery store and there's robots that will like you know pack your groceries and bring things to you and stuff like that.  
[00:43:19] And there could be different robots for different jobs, very very heterogeneous, but running a a model that that sort of understands physical interaction.  
[00:43:29] So it's almost like it's hard to imagine.  
[00:43:30] It's probably as hard for us to imagine it now as it would have been to imagine personal computers in like the 60s and 70s.  
[00:43:36] But I think you know if we look back on that, perhaps like the lesson we should take away is that it won't pan out in the kind of like science fiction way of like mechanical people replace normal people.  
[00:43:48] It'll pan out in this way where it sort of becomes ubiquitous all around us, and we'll be sitting around in like 2050 asking where are all the robots when we're like surrounded by robots on all sides.  
[00:43:57] Yeah, I think that part of that seemed correct, but I do feel like the difference between the physical world.  
[00:44:02] And the knowledge work world is that explosions in digital space just don't really have the same impact.  
[00:44:11] If you like write a million times the amount of code, because you are bottlenecked on the physical world in many cases, not nothing much happens.  
[00:44:20] Whereas if there is broad physical automation, I think it's pretty likely that you have an explosion in the productive capacity of the economy, where you have factories building factories.  
[00:44:33] You know, if you have the kind of thing that's happening in coding happening in the physical world, where like labor is automating, including the labor to not just like build factories,  
[00:44:40] but to like mine and to like transport things and do logistics and everything.  
[00:44:46] The t here is a question of whether that'll be reflected in GDP, but at least the physical productive capacity, the physical production of the economy would like radically expand,  
[00:44:54] and I just feel like that would feel different in a way that just more knowledge work doesn't feel different.  
[00:44:59] Well, I would hope so, but you know, if we're talking about day to day life, right?  
[00:45:04] Like, I guess let me put it this way: if you go out on the street in San Francisco, you'll see lots of Waymo's driving around, right?  
[00:45:14] You'll see a lot of robots controlling cars, but would you say that the experience of having a car has changed drastically?  
[00:45:21] I don't know.  
[00:45:22] I feel like if the the Waymo feels more like a compiler from the seventies or something, whereas really the thing I am imagining is like a swarm of clawed agents,  
[00:45:31] but for the physical world, you know, you are like I bought this plot of land, and then you come back a month later, and t here is like a McMansion on it.  
[00:45:37] I mean, I am sure over time there will be significant changes to the to the industrial stuff that most people don't see, right?  
[00:45:43] And I suspect that in reality those changes will have more to do with things that aren't being done now actually being possible, less so than things that are being done,  
[00:45:56] staying exactly the same, but just with humans being replaced by robots.  
[00:45:58] Yeah, which is like I think what we usually see with tech.  
[00:46:00] What we usually see with tech is not just like a one to one replacement.  
[00:46:03] This was a person, now it's a machine, but we see an expansion of what can be done, and usually that expansion creates more demand for people to do things because now t here is like all these other things that we as a human civilization can accomplish.  
[00:46:14] I mean, there might be in the sense of this is this is getting beyond just raw raw AI conversation, but I think it's worth mentioning that might be true up to a point,  
[00:46:23] but you know, unless there are tasks which we just like for humans to do for their own sake, like we want a human opera singer or ballerina, like full physical automation does mean it is like different from previous kinds of productivity improvements.  
[00:46:39] Whereas if you can do everything you can do, I think it's like bad news for humans as laborers.  
[00:46:45] It might still make us wealthy if t here is redistribution, or if just like the economy grows and your stock market valuation grows.  
[00:46:51] I mean, this is a question that I think a lot of people in the audience will have: Why is it good to automate physical human labor?  
[00:46:57] Yeah, I think it's a totally fair question.  
[00:46:59] The way I'd answer it is this: that there are a lot of things that could be done to create economic productivity, make life better, you know, what what what have you,  
[00:47:13] and some of those things are physical things, some of them are not, and some fraction of those things are being done now, right?  
[00:47:20] Increasing the availability of physical work means that we collectively can do more of those things, right?  
[00:47:28] So, my my literal answer to your question is like that's why it's good because there are more things that could be done.  
[00:47:34] Now, I think that it's inevitable as technology progresses that the things that people do will change.  
[00:47:40] That that that that goes without question.  
[00:47:43] I think it's also true that because technology progresses unpredictably, we won't necessarily know how it will change.  
[00:47:49] That's what makes technology quite scary sometimes.  
[00:47:51] But on the flip side, if you look at how we've benefited from technological advances in the past, basically in the end, people always found some way to make technological progress be a net positive for us.  
[00:48:04] Stepping back, I think it is an intellectually coherent position, and one that I myself hold, which is that automating physical production is good, but it will still result in most people losing their jobs,  
[00:48:18] because unlike previous technology, this is not just taking a part of what humans do.  
[00:48:22] The promise of AGI is to do everything that humans can do, and there might be certain things where people are hired just because people want people around, but like realistically,  
[00:48:33] it really does seem like if you can actually do even the even the thing like the barista does, even the thing that the mechanic does, that it would result in a lot of jobs lost in a way that wouldn't come back,  
[00:48:43] but it would just result in so much wealth that if you live in a society that is democratic and can do redistribution, that everybody would be better off.  
[00:48:50] But I think it's worth just being honest about that is the end state, which like might still be a net improvement over now, where I think a lot of people have to do jobs that either they don't make that much money from or which they don't like.  
[00:49:01] But I think one where it's like, well, there will be like these new jobs.  
[00:49:05] I think it's at least I find it less plausible that that will actually happen.  
[00:49:10] I mean, it's a valid point.  
[00:49:11] I think part part of why it's sometimes misleading to think about these things purely in terms of the end state is that the journey to get there might be quite complex,  
[00:49:23] right?  
[00:49:24] So you know, there could be all sorts of end states to the same extent for for software automation, right?  
[00:49:30] But as as you pointed out before, we haven't seen a world where all software engineers suddenly find themselves out of a job.  
[00:49:37] But at the same time, the nature of the software engineering work is changing dramatically, and and who knows how it'll change the next year, the year after that.  
[00:49:43] But in that case, I just think it's because we haven't, as you mentioned, we haven't actually automated the job of a software engineer.  
[00:49:48] Yeah, that's right.  
[00:49:49] And we we might get there in a year or two, but you know, if like Microsoft really thought that Claude could do everything that software engineers would do, I really do think those software engineers would get fired,  
[00:50:00] and they wouldn't.  
[00:50:03] Yeah, there's like not some new thing that a 40 year old IT person is going to like figure out how to do.  
[00:50:08] Yeah, my my point is that the the path, like the the actual course of events in the future, it's very hard to predict from imagining an end state of a infinitely capable AI system,  
[00:50:22] or even an AI system with some hypothetical future capability, because in reality, what tends to happen is that exactly as you observed before, that some capabilities become really good,  
[00:50:33] whereas others become you know progress more slowly, and you get this kind of jagged frontier with these things, and and the dynamics of how this evolves over time actually might end up mattering a great deal for us.  
[00:50:46] So some of those dynamics might evolve very quickly, some more slowly.  
[00:50:49] Yeah, I don't want to get hung up on this because I want to ask you about actual robotics research, but the reason I wanted to clarify this is just like I think sometimes people in the tech industry are just not being straight up about what the promise of this technology is.  
[00:51:02] Like it is like capital will substitute for labor, and there there will be like vast amounts of abundance if there is like significant redistribution, or if just like the wealth your wealth in the stock market grows a bunch.  
[00:51:14] But I think sometimes people hide the ball and say like, well, there will be all these like new jobs, and I think that's like not really where the technology is like promising.  
[00:51:21] I think that's a valid point.  
[00:51:23] I do think that there's a subtlety there that is important, which is oftentimes what we get is not replacement, but we get some kind of we get some new capabilities.  
[00:51:34] Like that's certainly what we had with with computing.  
[00:51:36] Yeah.  
[00:51:36] So I think your point is very valid.  
[00:51:38] That I do think that we should be upfront about the potential for technology to displace jobs, like that is absolutely a thing.  
[00:51:46] But at the same time, I think we should not fall into the trap of thinking of AI advances as direct replacement, because AI advances lead to new capabilities.  
[00:51:58] It's not like a a one dimensional line where you you trade off like this is the fraction of things that humans do, and this is the fraction of things that machines do.  
[00:52:05] In reality, you get.  
[00:52:06] More stuff being done.  
[00:52:07] Yeah, yeah.  
[00:52:08] I mean, I agree that will happen as well.  
[00:52:10] But one of the things I expect is, you know, one of the reasons the frontier labs are so gung ho about robotics is that they want to stamp out gigawatts.  
[00:52:18] They want to build more and more data centers, and this is maybe one of the ways that this intensification happens, where there's thousands of people that are required to build a data center or to wire it up,  
[00:52:29] including things which I think your current models are like starting to show some promise out of, you know, wiring things together and stuff.  
[00:52:35] This is like a large fraction of the labor in building a data center is just wiring the rack together or wiring the rack to other racks, and I feel like people have this idea that the way the highest value use case of robotics is like a household robot or something,  
[00:52:49] but it might just be actually if you can save a week in getting a data center up, that's like worth tens of millions of dollars, if not more.  
[00:52:58] It's interesting to think about like the ways in which the first robots will actually be applied.  
[00:53:02] It is interesting, and and I think that you know one of the things that's important to keep in mind is that flexibility is a very important determining factor in in what the robot can do,  
[00:53:11] meaning that what prevents robots from being able to do more things than are done currently with traditional automation is not just the ability to carry out like one specific skill,  
[00:53:23] like in your data center example, it's not just their ability to like plug or unplug a cable, it's their ability to deal with all of the unexpected things that happen in those domains.  
[00:53:32] As far as home robots, the the thing that's interesting about that about home robots is that in some sense that's one of the extreme points on the spectrum in terms of the amount of complexity that you have to deal with,  
[00:53:44] and from an AI standpoint, this is really interesting because humans are remarkably good at dealing with that kind of complexity, and machines generally are much less good at it.  
[00:53:53] So I think that from that standpoint, that this presents a really interesting challenge, but also more practically, it I think is a very good motivation for why we should work on general purpose systems because the general it's it's actually the generality that's holding back the robots from doing all these other things.  
[00:54:09] In order to build AIs for trading, my sponsor Jane Street ends up doing a bunch of research on the science of deep learning.  
[00:54:16] That's because they train their own multi-trillion parameter models from scratch, and they often care about different capabilities and tradeoffs than what most of the ML literature focuses on.  
[00:54:25] Two Jane Street researchers, Alex and Nitia, recently published a blog post about some of the science they've been doing.  
[00:54:31] In this case, studying the scaling laws for data weighting, which is just a practice of emphasizing some training data over the rest.  
[00:54:39] I'll link to the full post in the episode notes.  
[00:54:42] But at a high level, they found evidence to suggest that classic scaling laws do not hold for data weighting.  
[00:54:48] Small models ignore weighting because they only have space to learn concepts that generalize across the training data.  
[00:54:54] Medium-sized models, on the other hand, are sensitive to weighting, but as you keep scaling up, large models start ignoring it again.  
[00:55:02] They have enough capacity to just learn everything.  
[00:55:04] If you're excited by this sort of work, Jane Street is always hiring.  
[00:55:07] Check out their research and engineering roles at JaneStreet.com/slash/thorakash.  
[00:55:11] What does the hardware quality and quantity look like right now?  
[00:55:19] If we do have models in a year or two, which will be maybe you don't think this will happen in a year or two.  
[00:55:26] I am actually just curious about when you expect this to happen, but comparable to a human teleoperating a robot.  
[00:55:32] If you had to give like a median year that might happen.  
[00:55:34] I think the reason that it's hard for me to answer that question is I I wonder if that's not quite the right metric because the if you have data of a human teleoperating a robot for that thing,  
[00:55:45] then it's a fairly easy problem.  
[00:55:47] But if you don't, then it's a harder problem.  
[00:55:48] Yeah, suppose you don't.  
[00:55:49] It's just like fully general.  
[00:55:51] It's like if you personally were teleoperating a robot, I I would have no preference between like you teleoperating a robot and this high five point nine.  
[00:55:59] But but in that case, that question is equivalent to saying when will you have a machine that has all the capabilities of a person?  
[00:56:04] Yeah, because you know you you can you can teleoperate a robot to do.  
[00:56:11] If the robot is sufficiently capable to do most anything that you could do yourself in your life, yeah.  
[00:56:15] So, so I think that in that case, your question is equivalent to asking when will we have AI that is as capable as a human in all domains?  
[00:56:21] Yeah.  
[00:56:22] That's a that's a very big question.  
[00:56:24] I don't think I have a more a more informed answer for you than than anybody else in that respect.  
[00:56:28] So I think these things are progressing very quickly, but at the same time, as I mentioned before, the depth of human capability, particularly for the things that are really hard for us to simulate,  
[00:56:38] really hard for us to generate automatically, the depth of human capability there is like quite large.  
[00:56:42] There's something deep there, and I wonder I wonder if I could like elicit it.  
[00:56:47] But maybe it's worth just staying on the hardware for one second.  
[00:56:51] So the way you phrase that your answer there suggests that you think hardware is not the bottleneck.  
[00:56:56] If you think teleoperation gives you everything that humans can do, I I wouldn't say that hardware is not the bottleneck, but it depends on what what you're considering a bottleneck for.  
[00:57:06] I think hardware is not the bottleneck for development of AI technology, but certainly it'll be the case once robotic foundation models are capable enough that we will want to develop better hardware to automate particular things.  
[00:57:22] Yeah.  
[00:57:22] Right.  
[00:57:23] So maybe if you're doing construction, perhaps you want a robot that's like 40 feet tall and can lift objects that that weigh you know 10 tons.  
[00:57:30] And if you're performing surgery, you want a robot that's tiny and has really small end effectors, right?  
[00:57:35] So basically, to kind of turn this question around, I think it's more like the AI progress will make it easier for us to experiment with all sorts of hardware that actually solves the problem we want to solve without worrying about how it's going to be controlled.  
[00:57:50] Yeah.  
[00:57:51] So you are the world expert here, and what's going to happen with the robotic models?  
[00:57:54] And I appreciate your epistemic humility in not wanting to give a specific year, but can you give us something on the lines of Hey, are we seeing kinds of you know GPT three type scaling laws where it's clear that some recipe,  
[00:58:08] if scaled up enough, would give us certain perplexity?  
[00:58:11] Perplexity is obviously not on the y-axis here, but I'm curious what is the y-axis?  
[00:58:15] What's the x-axis?  
[00:58:16] So we thought about the the y-axis question quite a bit.  
[00:58:21] It's very hard to figure out what actually goes on the y-axis if you want to quantify robot capability in a very general way.  
[00:58:29] It's easier if you want to just solve the technical problem of like figuring out okay how many parameters do I need, how much data you need, like that stuff is doable.  
[00:58:35] But if you want to quantify capability, that's tough.  
[00:58:38] After we thought about it for for a while, we decided let's try to quantify capability in terms of the duration of a task that the robot can do.  
[00:58:48] And there's a subtle reason why that's a good metric because what we really want to quantify is flexibility and generality.  
[00:58:55] Like, can it do lots of things, and can it intelligently decide what to do in the moment?  
[00:58:59] The reason that task duration you've done correctly is a reasonable proxy for this is that the longer your task is, the more things go wrong.  
[00:59:08] So it's actually the things going wrong that are the interesting bit.  
[00:59:11] If you can make a task arbitrarily long in a boring way, I could just say okay move your arm up and down five million times.  
[00:59:16] So you don't want to do that.  
[00:59:18] But if you pick a task that that is realistic and that has many steps, then the reason that measures generality is each of those steps has some probability of something unexpected happening,  
[00:59:28] and your ability to recover basically quantifies the degree to which you have a large enough repertoire of skills and also the common sense to deploy that repertoire.  
[00:59:37] So that that I think is is a good metric.  
[00:59:39] There might be a better metric, but that one seems pretty nice so far.  
[00:59:42] And when we apply that metric to to our models, well, one thing that we learned is that our old models are not very good.  
[00:59:50] So that's reasonable.  
[00:59:52] But the other thing that we saw is that the improvements we had been making to our model over the the summer in the last few months actually made them rapidly increasing capability.  
[01:00:00] And those improvements to a very large extent come from improving the model's ability to connect understanding to behavior.  
[01:00:07] So, not just in having much finer dexterity, although it does have finer dexterity too, but specifically in the ability to connect common sense, like looking at the scene and figure out,  
[01:00:16] okay, here is what's going wrong, to the ability to actually correct it.  
[01:00:19] And that's that's interesting because, in some ways, this is closest to this idea of extracting representations from your experience that help you understand the world,  
[01:00:32] specifically help you ground things, help you connect knowledge bases.  
[01:00:35] Now, of course, from there we can ask the question, okay, how will this improve in the future?  
[01:00:38] So, right now, if we actually look at how models have changed in the last few months, we see very rapid improvement on that metric.  
[01:00:47] Now, it's sort of easy to say, okay, the line is going up into the right, therefore it'll go up into the right faster.  
[01:00:53] But of course, the next thing you want to ask is, okay, well, what's going to actually make it progress?  
[01:00:56] And I think this is a place where we have guesses, but I don't think we have concrete answers.  
[01:01:02] Certainly, more data helps to progress.  
[01:01:04] Probably, model size helps to progress as well.  
[01:01:06] But I think that's to be answered.  
[01:01:08] I mean, I am curious how good they are in things which are not demos or which are the kinds of tasks you specifically trained them for, where you guys have this footage where it's you know wiring things together or it's in this kitchen and it's like making zucchini.  
[01:01:23] But if I had this in the studio and it was on treads, could I say, hey, there is some fiction books in this nonfiction section.  
[01:01:31] Go find them and put them in the other shelf and reorganize things.  
[01:01:33] Yeah.  
[01:01:34] So the way that we set up the evaluation for for the the task horizon is we we actually generate prompts synthetically.  
[01:01:45] The way that we generate the prompts, we basically told an LLM like, hey, you know, here is like here is what you've got.  
[01:01:54] Like these are these are the objects.  
[01:01:55] This is the scene, etc.  
[01:01:56] Here is like a picture of it, and propose a variety of tasks for the robot to do.  
[01:02:01] Now, it doesn't do all those tasks.  
[01:02:02] There is a large fraction of those for which it fails.  
[01:02:05] But the point is that those tasks are actually generated synthetically to provide broad coverage.  
[01:02:11] We can quantify afterwards, like you know, what fraction of those generated prompts are novel, meaning that they're not present in a training set.  
[01:02:17] And there, it's kind of obvious what happens, which is that like the really short stuff, which is like pick up the cup, you know, a lot of that is present in training.  
[01:02:23] But as you get longer, rapidly, you get to less and less of it.  
[01:02:26] Where for the longest tasks, none of them are present in training.  
[01:02:29] Yeah.  
[01:02:30] So it sounds like the answer is no.  
[01:02:31] Well, I I don't know.  
[01:02:32] I'd have to test it.  
[01:02:33] So there is certainly some tasks that will work and some tasks that will not work.  
[01:02:36] Yeah.  
[01:02:37] And and the the you know it's like the the the the meter plot that you mentioned before, right?  
[01:02:41] So the idea is that you quantify what is the duration at which some fraction of tasks succeed.  
[01:02:46] Yeah.  
[01:02:47] Well, it's interesting because Edgar Mendis, when he was on the podcast, that it's an extremely asymmetric, or it really depends on the domain.  
[01:02:54] The meter graph and knowledge work, where it's some tasks like mathematics, it's like maybe a century of human equivalent time, and then some tasks like being your personal assistant,  
[01:03:05] it might be on the order of like five minutes.  
[01:03:06] And I wonder if a similar thing is true in robotics.  
[01:03:10] That's a very good point, and certainly if we added, you know, prompts for repairing underwater cables or something, okay, probably would be like zero percent because that's so different from anything that that we've done.  
[01:03:22] And you know, I think that maybe the useful and constructive way to think about this is the purpose of that exercise at this stage is not actually to show that we have the best possible model in the world;  
[01:03:37] is to show that we have a recipe.  
[01:03:39] Right.  
[01:03:39] Once you have the recipe, then you can apply.  
[01:03:41] So if you want to do repair of underwater cables, then you know, presumably you need to figure out some way to get the model to understand that domain.  
[01:03:47] Yeah.  
[01:03:48] Stepping back from physical intelligence and even robotics, I want to ask you, as an RL researcher, this question.  
[01:03:55] So it seems like one of the key advantages that digital minds should have eventually is the ability to learn from vastly more experience.  
[01:04:05] Than a human can experience over their lifetime, where a human lives for seventy years and or learns over the course of seventy years, whatever new skills and domains that they might need to master,  
[01:04:16] whereas AIs that are as data efficient as humans could just like, you know, you could have like millions of deployed AIs that are doing physical work, that are doing cognitive work,  
[01:04:25] that are learning new domains, and so you could just have way, way more amortized expertise and skill.  
[01:04:33] So as an RL researcher, I want to ask you, how are you thinking about this problem of learning from deployed experience?  
[01:04:38] Is it a real problem in the sense that can?  
[01:04:41] I think a lot of people have this perspective that, while in-context learning is, you know, you were thinking at a level of like you needed weight updates from experience,  
[01:04:50] what you really needed was just a meta-learning algorithm that is amortized in the form of these neural network weights that is really good at adapting.  
[01:04:58] You you actually you had this famous paper you know about the building a model that is really good at meta-learning, and then that's what we've done with in-context learning.  
[01:05:06] That whenever some new user is using this to do something on their computer or like build a new program, the AI can really rapidly iterate on feedback and understand what's happening and make plans.  
[01:05:16] As a sort of level of like algorithms, I wonder if you think you see another step change in AI capabilities from this problem being solved, or does it feel like that's actually the wrong way to think about it because it's like already solved?  
[01:05:26] I think in the long run, weight updates are actually really important if you want continual learning to really work, because what what you would like to do via continual learning is learn new things,  
[01:05:38] like gain new knowledge, and when you when you gain new knowledge, you should also be connecting it to all the things you've learned before.  
[01:05:45] So you might learn something that kind of allows you to see something from their past in a new way, but but I think that actually both of those things are very useful because if you can adapt very quickly with essentially short-term memory,  
[01:05:58] which is what in-context learning is, then you can much more quickly explore some new domain.  
[01:06:05] So if you make a mistake, certainly in motor control, it happens all the time.  
[01:06:08] If you make one mistake, you'd like to do it differently the next time.  
[01:06:11] Yeah.  
[01:06:11] Right.  
[01:06:12] So being able to change very quickly like that, like that's going to come from keeping track of context, but ruminating on that experience and reconceptualizing in a way that connects to everything else you've learned so far should come from weight updates.  
[01:06:27] And I think I think you actually do need both of those things because in the long run, like here's kind of the optimistic view of this.  
[01:06:33] In the in the long run, if we can get AI that improves continually, it should be able to find things, explore the world, discover things that people never discovered,  
[01:06:46] and it's kind of crazy to imagine that everything that it will need in its weights is stuff that we know today.  
[01:06:51] Yeah.  
[01:06:52] Right.  
[01:06:52] So I think that this this ability to do weight updates from continual experience will be important.  
[01:06:57] I think there are many ways it could be set up.  
[01:07:00] You know, again, I'm a reinforcement learning researcher.  
[01:07:02] I tend to view the world through the lens of reinforcement learning, but I don't think the particular algorithm is like the thing that's set in stone.  
[01:07:08] I think the key is the model should get better, the whole model.  
[01:07:11] Yeah.  
[01:07:11] As somebody who has been doing RL research for ten, fifteen years, I mean, for the audience who does, if they don't know, you did some of the foundational work in getting deep reinforcement learning to work in the in the last decade,  
[01:07:23] and so now we have LLMs that are maybe the majority of their compute is in reinforcement learning, and that's getting them to do all this crazy mathematics.  
[01:07:34] They're now transformed software engineering, and it seems like the way that this training happens is just very, you know, some like some derivative of this like very basic reinforcement learning of hey,  
[01:07:46] if you did the thing correctly, you get more reward, and if you did it wrong, you get less reward, either with modifications.  
[01:07:53] Is that surprising to you?  
[01:07:54] Would you have expected if I went back to twenty sixteen Sergey and I told them this is how we got RL to work on LLMs?  
[01:07:59] Is that what is that what you would expect it or yeah?  
[01:08:01] What's your sense on how things have shaken out?  
[01:08:03] I I think it generally makes sense.  
[01:08:08] I don't quite remember what I expected ten years ago, but the reason that it makes sense is that policy gradient methods are, you know, it's basically kind of like the purest way to instantiate gradient ascent or gradient descent for large models.  
[01:08:24] For any RL method, you basically need two parts: you need a model, and you need a way to optimize that model.  
[01:08:33] And the way that RL for LLMs works today is that we we use policy gradient methods to optimize the model, and the model is generally constructed by hand or or synthesized from you know existing human designed parts.  
[01:08:49] And that makes sense because that then you know that your model is is a good model because you built it, and then you know that the algorithm is going to work because it's just a straight up gradient ascent method.  
[01:09:01] The part where that becomes difficult is when you can't construct the model, right?  
[01:09:05] And again, to our earlier discussion, I think that's exactly where you start seeing all the gaps.  
[01:09:10] So what I would say is it makes total sense that that recipe works, and I think that that the utility of that recipe is very dependent on having that model.  
[01:09:20] The model in this case, just to be clear, means like your coding environment or whatever.  
[01:09:23] Maybe final question: What has been the biggest surprise over the last ten years?  
[01:09:27] I think actually one of the things that that has been surprising to me is the way the coding agents have panned out, both in terms of what they're good at and what they're less good at.  
[01:09:35] I mean, I think in hindsight it's sort of easy to say like, hey, it's kind of obvious, but but to me it was actually surprising because on the one hand, coding agents are really good at figuring out some consequences of their actions,  
[01:09:53] right?  
[01:09:53] They can, you know, it's very hard for for me as a as a computer programmer to like look at code I've written and just like imagine like, okay, this is going to run and this is not going to run.  
[01:10:01] Whereas coding agents seem to be very good at it, and they're very good at also you know running the smoke tests and testing things and so on.  
[01:10:06] But at the same time, like I am actually kind of surprised by what you said before that there hasn't been more automation.  
[01:10:14] That there's this kind of like weird fuzzy line between what a coding agent can do and what a person needs to kind of like spoon feed it.  
[01:10:21] Yeah.  
[01:10:21] And I think it's it is easy to kind of go back and like rationalize, yeah, this is why it's happening this way.  
[01:10:26] But it is interesting, and I think and I think there's something there about what AI is, what's sort of like an easy problem for AI, and what's a hard problem for AI.  
[01:10:38] Sergey, thanks so much for being on the podcast.  
[01:10:40] Thank you.  
