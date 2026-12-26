# 硅谷坐标 x Ion Stoica教授（Databricks、Anyscale、LMArena 联合创始人）｜开源vs闭源、基础设施创业的机会

[00:00:00] If you look at the trends, open source is going to become more and more popular, and it's going to close the gap.  
[00:00:05] But the other thing is that it's not necessary to close the gap.  
[00:00:09] I think the opportunities for the infra startups are always trying to identify some of the core problems and solve these problems and excel at that.  
[00:00:20] But post-training is going to continue to grow because it's so effective, improving the capabilities of already capable AI models for excelling in particular for particular tasks.  
[00:00:40] Ion, it's very nice to have you.  
[00:00:42] Thank you.  
[00:00:43] Very glad to be here.  
[00:00:46] So I think the message I delivered today was several points.  
[00:00:50] I think number one is that the infrastructure infrastructure is becoming increasingly complex for many reasons because the hardware is becoming much more complex,  
[00:01:02] application are becoming much more complex, the speed of innovation at the hardware level and application level are much has increased dramatically, and because people want to have ultimate efficiency because the very high cost of running these AI workloads,  
[00:01:20] it's everything is tight, it's tightly coupled, everything is integrated, so you need to develop and everything together as a big, big, big system.  
[00:01:33] So that's kind of number one.  
[00:01:35] I think the number two, I would say, is the fact that there has been a lot of discussion about AI breaching different systems, cybersecurity, and I think there's a question about how dangerous is AI for our society in general,  
[00:01:57] for the human.  
[00:02:00] And I think my position there is that we should take a step back and remind ourselves that at the end of the day, AI it's a system, a tool, and yes, it's very complex and it's going to behave in things in ways we do not expect.  
[00:02:17] It's not the first time we had complex systems before, like the internet and large distributed systems, which behaves in ways you do not expect.  
[00:02:27] And we should really focus on understanding as much as possible from all these attacks and use that understanding to improve the safety, to guide the systems, to achieve the goals we want.  
[00:02:43] But we should never forget that I think at the end of the day, there are tools, and these tools are there to improve our productivity and in general improve our life.  
[00:02:58] Yeah.  
[00:02:59] To address your first point, we have seen so many vertically integrated companies that optimize every layer of the AI stacks.  
[00:03:06] Where do you think are the opportunities for AI infra startups?  
[00:03:09] So I think you know the opportunities for the infra infra startups are always trying to identify some of the core problems and solve these problems and excel at that.  
[00:03:24] I think that you need to focus.  
[00:03:28] Also, you have a bigger opportunities when you are going to focus on new emerging problems, right?  
[00:03:36] So there are things like and many companies are doing.  
[00:03:41] What are these emerging problems, emerging workloads?  
[00:03:44] I think clearly one it's about post-training.  
[00:03:49] We've seen that for the past year or so, actually many companies going into that space, but post-training.  
[00:03:55] Is going to continue to grow because it's so effective in improving the capabilities of already capable AI models for excelling in particular for particular tasks,  
[00:04:10] right?  
[00:04:10] And it's also that's driven by the fact that right now there are a lot of open, very competitive open weights models, many coming from China, which you can use to post train to significantly improve their capabilities and exceed for certain tasks capabilities of the best proprietary models.  
[00:04:38] The other thing I think the other area will be data, especially multimodal data, because right now you are going to have many more more and more multimodal models and applications,  
[00:04:55] and I think that having better ways to process this kind of data together, video, images, text, sound, audio, I think it's going to be an increased challenge.  
[00:05:11] I think the third one, which kind of connects the two, it's in and you see that it's in robotic space, right?  
[00:05:20] In the robotic space, it's still early.  
[00:05:22] Many of these companies they still build their models, so have have having maybe an open source stack or a stack which is working well for robotic applications where is you know you don't build you know trillions parameters models.  
[00:05:44] It's a little bit more tractable.  
[00:05:45] I think that's kind of very very important, and it's an opportunity.  
[00:05:50] Another one I would say will be related also is the data.  
[00:05:54] It's a lot of it's a lot of challenge just moving the data around.  
[00:05:59] Right now, it's like when you do even when you do training because the scarcity of the GPUs and this AI chips in general.  
[00:06:11] Even if you are a big company, you are going to get resources and GPUs from different cloud providers.  
[00:06:17] Maybe you are going to build your own data centers.  
[00:06:20] So then you need to put this together, right, and to make it easy to use and to train across you know different data center, different clusters, and so forth.  
[00:06:31] And there is both how you train it, how you provide this a little bit more portability.  
[00:06:37] This is a little bit what SkyPilot is doing, and how you move data very efficiently, right, between this kind of location because a huge amount of data, right?  
[00:06:45] You train on tens of trillion tokens or even more.  
[00:06:51] So I think these are some kind of aspects.  
[00:06:54] We have seen, for example, the AI labs.  
[00:06:58] They are really competing head to head, and they are accelerating their pace of releasing new models.  
[00:07:04] And what do you think of the evolving landscape of those models, like frontier models versus open source models?  
[00:07:11] Do you think they will eventually catch up the gap?  
[00:07:15] And what is the moat defensibility?  
[00:07:17] Moat.  
[00:07:18] First of all, as you know, I am I am a strong believer in the open source.  
[00:07:23] A lot of things I've done, it's open source, and so therefore my opinion will be colored by that.  
[00:07:30] To answer your question, I think the moat of this of this the bigger the bigger labs, it's capital.  
[00:07:38] I think that as you can see, if others you can match their capital, or even if they have even less capital, but they have enough.  
[00:07:51] They can create competitive models.  
[00:07:54] That's why you do not have, even to this day, you do not have a lab which is absolutely dominating, right?  
[00:08:01] You can dominate for a few months, maybe, but then things are equalizing, right?  
[00:08:07] Everyone even forget, you know, forgot that at the end of the last year, so it was just a few months back, arguably the best model was Gemini, right?  
[00:08:18] Still remember that?  
[00:08:20] So remember that.  
[00:08:20] So, so from the proprietary models, right?  
[00:08:23] So you see how fast things are changing.  
[00:08:25] And now in February and so forth, it was, and for the several months was obviously was Claude, right?  
[00:08:33] Is Fable, then Fable, and then Astra, pretty good model right now for coding.  
[00:08:41] So it's maybe a little bit better now.  
[00:08:44] You have Opus 5.5,  
[00:08:45] also very good.  
[00:08:47] I'm talking about coding.  
[00:08:49] So history shows that no company so far has proven that you can build a moat other than the capital, which is very important.  
[00:09:00] And you have capital, and then you have revenue, right?  
[00:09:04] So that's a huge moat.  
[00:09:05] But in terms technologically, even if you look about Chinese models, right?  
[00:09:10] It was DeepSeek, right, in February last year, right?  
[00:09:13] Everyone was talking about that, amazed everyone.  
[00:09:16] But right now it's like you have GLM 5.3,  
[00:09:20] Kimi 3, which arguably are better than DeepSeek at least for some tasks.  
[00:09:26] So and this makes me also think because the labs at least haven't been able to accumulate this kind of a technical moat or something like that, at least visible one,  
[00:09:39] that open source has still a chance.  
[00:09:42] And I do hope that also some people will say that you look at the trends that open source is going to become more and more popular and is going to close a gap.  
[00:09:52] But the other thing is that it's not necessary to close a gap to what, because once you have for every task there is a threshold.  
[00:10:02] If the model is good enough, right, it's going to solve that task.  
[00:10:06] Then being ten times better for that task, ten times more capable for that task would not matter, okay?  
[00:10:13] You know, it's like a car.  
[00:10:15] If you get a car to to go safely with 100 miles per hour, this is what you need.  
[00:10:21] The fact that a car is going to go 300 miles per hour, it doesn't really matter for if that if your task is not to race but to go between San Santa Clara and San Francisco,  
[00:10:32] right, to drive.  
[00:10:33] So I think because of that you'll have more and more models and these many more open models being perfectly, you know, good enough or more than good enough for more and more tasks,  
[00:10:45] right?  
[00:10:46] And I think this is what you know some people like some companies like Vercel say say that well in the past few months it's like what they see from their routers AI,  
[00:10:57] you know, routers they see that it was a kind of a transition.  
[00:11:01] I don't remember exactly the numbers, but from 70%, you know, a few months back being proprietary models, now 70% it's open source models.  
[00:11:11] Steve Jobs says a lot about ultimately it all comes down to taste.  
[00:11:16] And do you think if taste is also a moat?  
[00:11:19] I absolutely think so.  
[00:11:20] The taste is a human, right?  
[00:11:22] Like for instance, this is always examples I give is that you can have two people and trying to provide you the same information to explain you the same concept,  
[00:11:35] hard concepts, right?  
[00:11:37] And then maybe you are going to find someone which is going to give you an explanation which you understand in 10, 15 minutes, whereas another one give you, you know,  
[00:11:48] an explanation of the same thing, right?  
[00:11:51] And you cannot.  
[00:11:52] Explain, you know, you cannot understand even after struggling three hours, right?  
[00:11:59] Or think about what people are are looking at when you look at when you use a device.  
[00:12:04] It's UX, right?  
[00:12:06] It's all Steve Jobs thing.  
[00:12:08] UX is very important, right?  
[00:12:10] The same device with a better UX, right?  
[00:12:13] It's much easier to use, right?  
[00:12:14] You can use more of its capabilities, right?  
[00:12:17] So in that sense, about the same thing with the models, the way they convey the answers, right?  
[00:12:24] What they tell us back, maybe they the way they may ask for clarification, the task we give them, it's extremely important, like the communication between humans,  
[00:12:35] right?  
[00:12:35] Most of the problems between humans are down to miscommunications, right?  
[00:12:41] So that's kind of for me is kind of this kind of the human nature, which you need.  
[00:12:46] As long as we build the systems for the humans, you need to take the humans, you know, needs into the account, and you need to meet the humans where they are.  
[00:12:56] And some kind, you know, this is in some, you know, at some extent also is what we call taste.  
[00:13:03] Yeah, can we say also the advantages or the moat of those different AI labs is because they also have talents who have better taste?  
[00:13:13] But if that were true, you wouldn't have so many models which are kind of switching the ranking every two months or whatever, right?  
[00:13:25] It's like, would you?  
[00:13:27] It's like when when when it was Google, Google dominated.  
[00:13:32] When it was Microsoft, Microsoft started dominating.  
[00:13:35] So you you you see it's like it's not happening like that.  
[00:13:39] It's and it seems that you have you have multiple labs which have similar capabilities in terms of I have to assume in terms of people, right?  
[00:13:49] So I I I don't think that's of course people are very talented and so forth, but I do think that the capital is a bigger one, especially if that you have capital,  
[00:14:04] you can attract the talents.  
[00:14:05] Look at how people move between all these kind of labs, right?  
[00:14:08] That's why I think that open source is so important because the open source ensures the diffusion of innovation.  
[00:14:14] It allows everyone to contribute, right?  
[00:14:16] That's a problem right now.  
[00:14:17] Each each of these labs, only people within the lab can contribute, right?  
[00:14:22] And that's why when open source is working, that's kind of the strength of the open source because you can have people in all the corner of the of the world contributing,  
[00:14:30] right?  
[00:14:31] Like I gave examples, Linux, right?  
[00:14:34] Linus, right?  
[00:14:35] Built Linux.  
[00:14:36] It's like, this didn't happen in the US, right?  
[00:14:39] So that's kind of things.  
[00:14:42] I think that's kind of the future.  
[00:14:43] I hope that we have more or more and more open AI, like you do have quite a bit in China, but even more, right?  
[00:14:53] It's not only open weights, open as much as possible, open data, open software, right?  
[00:15:00] All the software used to train, open evaluation, right?  
[00:15:04] And then everyone can contribute, and you know, everyone will benefit.  
[00:15:09] With so many model released, it's harder and harder to tell the quality of the models, and benchmark evaluation and reliability have become much more important.  
[00:15:18] And this is probably what you have been focused on.  
[00:15:21] Yeah, what is your vision for Arena?  
[00:15:23] I think Arena for me is like the ultimate goal is to help people build better AI.  
[00:15:31] By better AI, I mean more accurate, more reliable, more predictable, and of course, more cost effective.  
[00:15:42] And in order to do that, fundamentally, you need to evaluate.  
[00:15:47] How else I can do it?  
[00:15:48] How can I know for my task what is the best models for my task?  
[00:15:53] Without, without evaluation, right?  
[00:15:55] And then, arenas, you know, believe is that the best evaluations is done using real people who run their real tasks, right?  
[00:16:10] Try to solve real problems, their problems, and then expressing preferences, implicit or explicit, about how well models have done or agents have done in solving their task.  
[00:16:22] So it's real; it's not an artificial benchmark.  
[00:16:24] I'm not saying this.  
[00:16:25] Artificial benchmarks are important.  
[00:16:27] Static benchmarks are important, no question about that.  
[00:16:30] But we we do believe that without having the ultimate benchmarks, again, as long as we build systems for humans, the ultimate benchmarks is humans.  
[00:16:43] Yeah, I think this is very very helpful conversation today, and thank you very much.  
[00:16:48] Thank you, Ion.  
[00:16:49] Thank you.  
[00:16:49] Thank you so much.  
