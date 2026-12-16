# 独家对话亚马逊CTO Werner Vogels：全球最大云计算巨头，如何建造下一个AI时代？【101视频播客】

[00:00:02] 过去几年，全球科技巨头投入数千亿美元购买芯片、建设数据中心。  
[00:00:09] AI模型的能力不断提高，算力需求也在快速增长。  
[00:00:13] 然而，这些投资究竟能够带来多大的商业回报？  
[00:00:16] AI计算的成本还能以多快的速度下降？  
[00:00:19] 在英伟达之外，市场聚焦的还有一家处于AI算力竞赛核心的公司——亚马逊云科技（AWS）。  
[00:00:26] AWS is one of the world's largest.要理解它今天所处的位置，我们得先回到上一个计算时代。  
[00:00:35] 二十多年前，云计算还不是一个被广泛接受的概念。  
[00:00:40] 没有人能够确定把计算能力变成像水和电一样随时可以获取的公共基础设施究竟能不能成功。  
[00:00:47] 而今天我们硅谷幺零幺的对话嘉宾正是参与推动这一历史性转变的关键人物。  
[00:00:52] 他是亚马逊首席技术官Warner Vogels，被称为“云计算教父”。  
[00:00:56] 从一名研究分布式系统的计算机科学家到亚马逊CTO，他与Jeff Bezos、Andy Jassy以及一代工程师们共同推动了亚马逊云科技AWS的发展，也深刻影响了全球整个软件行业构建、部署和运行技术系统的方式。  
[00:01:13] Your worst day at Amazon?  
[00:01:15] Your site was down for twelve hours.  
[00:01:18] Yeah.  
[00:01:19] Because Oracle.  
[00:01:20] They weren't apologetic at all.  
[00:01:21] They said you should have tested better.  
[00:01:23] So we start to realize that we could do that ourselves.  
[00:01:25] We know how to build that.  
[00:01:26] But now these days, definitely know that we have AWS.  
[00:01:30] People realize how how big a technology powerhouse Amazon is.而二十年后的今天，我们正站在另一个重要的科技复兴时期。  
[00:01:38] 我有一些更重要的问题想要问Warner。  
[00:01:40] Why AWS?  
[00:01:42] What did you do?  
[00:01:43] Why?  
[00:01:43] What is your biggest lesson?  
[00:01:45] Do you see the competition actually is now getting more intense?  
[00:01:48] What's next for engineers?  
[00:01:50] 就在AI行业经历剧烈震荡的时候，亚马逊云科技却依然在加大投入。  
[00:01:56] 根据十月底公布的最新财报，亚马逊云科技第三季度收入达到四百六十亿美元，同比增长百分之三十九。  
[00:02:02] 但与此同时呢，亚马逊预计二零二六年全公司的现金资本开支将达到大约两千两百亿美元，其中大部分技术基础设施投资用于支持云业务的增长。  
[00:02:13] 这让公司自由现金流连续承压，也让华尔街质疑亚马逊云科技对算力的押注是否能换取它在AI算力上的长期稳定增长。  
[00:02:23] 而亚马逊云科技的野心也不只是购买更多的英伟达芯片和建设更多的数据中心。  
[00:02:29] 最值得关注的合作伙伴就是刚完成上市的Anthropic。  
[00:02:33] 早在二零二三年九月，亚马逊就开始投资这家大模型巨头，并且与之达成几项合作，来设计自己的AI芯片、训练和Inference。  
[00:02:42] 今年四月，Anthropic与亚马逊宣布扩大合作，计划未来十年在亚马逊云科技AWS的技术上投入超过一千亿美元，并且获取最高五吉瓦的算力容量。  
[00:02:53] 如果说二十年前亚马逊云科技改变了整个互联网行业获取计算能力的方式，那么今天所有人都紧盯着这家全球最大云巨头，想看看在市场情绪如此剧烈波动的时刻，它的下一步基础设施战略会往哪里布局？  
[00:03:09] Maybe that's why you're okay with Amazon not having the best frontier model and the best chips.  
[00:03:15] First of all, we have the best chips.  
[00:03:16] Now let's be honest.  
[00:03:18] You can build technology for technology's sake, but you will never actually make that technology applicable for people.  
[00:03:26] The way that people use technology is way more important.  
[00:03:30] Fear is a really bad decision maker, and quite a few of companies thinking about adopting AI pure out of fear of missing out, I'm going out of business if we don't do this nonsense.  
[00:03:42] You're not going out of business.  
[00:03:44] Yeah.  
[00:03:44] I believe that technology can play a good role in life as well, and solving these hard problems are are important to me.  
[00:03:51] Warner在中国行期间啊，在杭州接受了我们硅谷幺零幺的独家视频。  
[00:03:55] 品播客采访，我们的采访地点呢也非常有意思，在西溪湿地公园的一艘摇橹船上。  
[00:04:02] 我们回到他的起点，聊聊那些改变他人生的选择，AWS背后不为人知的故事，以及他一路走来形成的技术哲学。  
[00:04:10] 也想看看在云计算之后，人工智能时代究竟需要什么样的创造者？  
[00:04:16] 那么，以下就是我与Warner Vogels的对谈。  
[00:04:22] Thank you so much, Warner, for joining Silicon Valley 101.  
[00:04:25] Well, my pleasure, and we're in a beautiful spot here, aren't we?  
[00:04:27] It's so interesting because I know you're from Amsterdam, and it's a beautiful city with water, with boats, with interesting stories.  
[00:04:35] And it's so out here in Hangzhou.  
[00:04:37] Indeed, and now I'm I'm really enjoying being on the water.  
[00:04:41] You want to make me happy?  
[00:04:42] You put me in a boat.  
[00:04:48] Warner Vogels在全球技术社区的独特地位，并不只是因为他参与创造了云计算。  
[00:04:54] 如果你参加过亚马逊云科技的年度Re: Invent大会，你会知道他可能是科技行业里面最不像传统CTO的CTO之一了。  
[00:05:03] Please welcome the Vice President and CTO of Amazon.com, Dr.  
[00:05:09] Warner Vogels.  
[00:05:09] Warner在台上从来不发布产品，他的演讲更像是一场打磨了很久的科技思想呈现。  
[00:05:15] 他穿着印有摇滚乐队图案的T恤登台，音乐、电影、幽默和技术哲学都是演讲的一部分。  
[00:05:22] 他甚至会亲自出演为大会制作的短片。  
[00:05:25] 2023年，他把自己放进《黑客帝国》的世界，与电影中的架构师展开对话，引出AI时代的核心问题：如何去设计一套真正经济、高效、可持续的计算系统？  
[00:05:37] 2025年，他又坐进《回到未来》里的经典时间机器，探讨当AI能够编写代码，工程师的价值究竟在哪里？  
[00:05:45] 这一年也是他连续14年登上Re: Invent主题演讲舞台后的最后一次压轴演讲。  
[00:05:50] 有科技媒体形容，他已经成为极客世界的一种文化符号，是编程界的摇滚明星。  
[00:05:59] 我们与Warner的对话从他的Re: Invent演讲和20年前收到亚马逊来电的那一刻聊起。  
[00:06:06] I have been attending the Re: Invent conference for a few years, and I really enjoyed your talk as a final keynote every year.  
[00:06:14] You put in a lot of thoughts and creativity from the T-shirt you chose, from the movie you shot.  
[00:06:20] I can tell you enjoyed, you know, acting a little bit in the movie.  
[00:06:24] Yeah, it was great time.  
[00:06:25] I never knew that as a CTO, you very part important job part of your job is going to be be on camera.  
[00:06:32] Yeah, be an actor, be a photo model.  
[00:06:36] Yeah.  
[00:06:37] Um, but you know, I've taken it in stride and enjoy it.  
[00:06:40] Um, both my daughters are actresses, so probably runs in the family.  
[00:06:44] Yeah, yeah.  
[00:06:45] They actually give you a little acting class, I guess.  
[00:06:47] Or I taught them sort of, you know, how to be clever.  
[00:06:51] Back to 20 years ago, you were at Cornell, so you got a call from Amazon, and I know you almost turned down that call or you dismissed that call because you thought Amazon was just like a e-commerce,  
[00:07:07] just a bookshop.  
[00:07:08] How hard can it be?  
[00:07:09] So at least for that fault, and that showed my ignorance.  
[00:07:12] I did consulting for Microsoft and Sun Microsystems and companies like like that.  
[00:07:16] And then someone with Amazon calls to give a talk about my work, which is large-scale distributed systems.  
[00:07:21] And I thought, like, really, Amazon?  
[00:07:23] It's a bookshop.  
[00:07:24] How hard can it be?  
[00:07:25] And I think, you know what?  
[00:07:27] I'll go go give a talk there, and and if there's nothing interesting, I can go to Microsoft and actually talk to my colleagues there.  
[00:07:34] But one glimpse in Amazon's kitchen, and I was completely blown away because this was a company that had to build everything themselves.  
[00:07:42] They were operating at a scale that nobody else was operating at, and they were growing an order of magnitude each year, and no commercial software could actually use be used at that scale.  
[00:07:52] I immediately realized that this was an opportunity for me to sort of have real impact with technology.  
[00:07:59] In academia, you build technology for technology's sake.  
[00:08:03] Yeah, you you don't think about customers.  
[00:08:05] It's all about inventing new stuff.  
[00:08:07] But where at a company like Amazon, everything is one hundred percent customer driven.  
[00:08:13] You build things for real people, and that was an opportunity.  
[00:08:17] I wasn't going to pass up.  
[00:08:18] Take us back to the early days at Amazon.  
[00:08:21] I do want to mention a date, which is December twelfth, two thousand four.  
[00:08:25] You described it was your worst day at Amazon.  
[00:08:29] Christmas holiday shopping time.  
[00:08:31] Your site was down for twelve hours.  
[00:08:34] Yeah, was a nightmare for e-commerce company because Oracle.  
[00:08:41] Ah no, so it was indeed, and it showed sort of what I said earlier is that no commercial software could operate at Amazon scale.  
[00:08:48] And indeed, in those days, we had this thing called twenty-five dollar free shipping.  
[00:08:51] Yeah.  
[00:08:52] So we wanted to get your package on, but it would take two weeks.  
[00:08:55] So if you want to get your package still on time before Christmas, December twelfth was a cutoff date for that.  
[00:09:01] And it became so busy that our big database that ran on an Oracle rack cluster we shared this had a bug in it that would only trigger that high scale.  
[00:09:09] And I remember, yeah, we were dead in the water for twelve hours because that that took down everything, cost millions of dollars.  
[00:09:16] And indeed, the vendor comes, yeah, and sort of comes and talks to you because you think they're going to apologize, but they weren't apologetic at all.  
[00:09:23] They said you should have tested better.  
[00:09:25] Okay.  
[00:09:26] That didn't really that didn't really sit well with me, but but they were right because we were using commercial technology way out of bounds of what it was built for,  
[00:09:35] and that made me realize that sort of at Amazon, you know, this was sort of the last piece of technology that we were using from a vendor that we needed to start looking at how to build relational databases ourselves,  
[00:09:46] or at least figure out how are you using them, because in those days relational databases was the hammer for anything that had had data in it, and maybe other solutions were way more appropriate.  
[00:09:59] And yeah, I sent out one of my interns, Swami, and Swami is now by the way the VP of AI.  
[00:10:06] Yeah.  
[00:10:06] So if you ever think about getting an internship doing at Amazon, because there may be a great career ahead of you.  
[00:10:12] So I sent Swami out to figure out how are we actually using these databases, what is the use of of these databases within Amazon, and he came back that with seventy percent of the usage was not relational at all,  
[00:10:25] and so we built this.  
[00:10:26] We could build a key value store, as it is called, to actually solve the majority of our scaling issues around databases.  
[00:10:35] So we start to realize that we could do that ourselves.  
[00:10:37] We know how to build that, and we built something called Dynamo, which is sort of the first case of public technology that Amazon published to the outside world,  
[00:10:45] making them realize that Amazon was a powerhouse.  
[00:10:48] We were a technology company which just happened to do retail.  
[00:10:51] Remember that when when Jeff started Amazon, the word e-commerce didn't exist.  
[00:10:56] Yeah.  
[00:10:56] Yeah, no e-commerce websites were ever being built, and if you think about not only building an e-commerce website, but all these things that now every e-commerce operation has similarities,  
[00:11:07] recommendations, customers who bought X bought Y, reviews, all these kind of things were pioneered by Amazon, and the only way they were possible was through technology.  
[00:11:16] It just didn't look like that on the outside.  
[00:11:19] The only thing that customers think about, I want to click this button and I want a package on my doorstep.  
[00:11:24] Whatever sits in between is completely invisible for most people, and as such also for engineers often.  
[00:11:31] So hiring engineers was a challenge because they were thinking just like me at Amazon, like a bookshop.  
[00:11:36] Yeah.  
[00:11:37] But after that, we published our first sort of insight into our tech technology.  
[00:11:42] Hiring good engineers became a lot easier.  
[00:11:45] Great, but did you expect that AWS would be  
[00:11:48] Like a giant, a cloud giant, like it is today.  
[00:11:51] Back then.  
[00:11:51] Ah, it was still, I thought it was still big for me.  
[00:11:55] We were operating at a scale that I'd never seen in academia.  
[00:11:58] Yeah, we were thinking about building technology for very large scale systems.  
[00:12:04] And you would think in hundreds, where in Amazon you would think about tens of thousands or millions.  
[00:12:08] Definitely millions when you think about customers.  
[00:12:10] And so building technology for that is a very different story.  
[00:12:15] But the biggest shift also is there that it's not just about technology.  
[00:12:19] You build technology for people, instead of just for technology's sake.  
[00:12:23] Yeah, you build it because you want to make sure that the website is reliable.  
[00:12:27] You want to make sure that customers have a wide variety of products to choose from.  
[00:12:31] And so it's a very different type approach to technology where you serve customers.  
[00:12:37] That's the most important thing.  
[00:12:38] What technology for use for that is actually irrelevant.  
[00:12:41] Not for the ones that have to build it.  
[00:12:43] Yeah, but all that technology is invisible.  
[00:12:47] Yeah.  
[00:12:48] For for people everywhere.  
[00:12:50] So if you think about all the things that's in between that buy button and the package arriving on your doorstep, whether it is the fraud protection you get, whether it's the forecasting,  
[00:12:58] whether it is the million robots in the fulfillment centers, all these technologies are invisible to people.  
[00:13:06] And so, but now these days, definitely now that we have AWS, people realize how how big a technology powerhouse Amazon is.  
[00:13:18] 随着云计算服务大幅度降低获得基础计算能力的门槛，谁有资格建立一家科技公司的定义被彻底改写，而这也孕育出一代互联网革命浪潮。  
[00:13:30] 这其中的经典案例之一就是Netflix。  
[00:13:32] 2008年，Netflix因为一次严重的数据库故障，连续三天无法正常向用户邮寄DVD。  
[00:13:39] 这次事故最终促使Netflix做出了一项重要的决定，把自己的技术系统迁移到亚马逊AWS。  
[00:13:46] 这场迁移整整持续了七年。  
[00:13:48] 2016年年初，当Netflix终于完成核心流媒体系统的云迁移时，它的会员规模已经增长到了2008年的八倍，观看量增长了大约一千倍。  
[00:13:59] 同一年，Netflix还宣布把服务扩张到了一百三十多个新国家和地区。  
[00:14:04] 而这正是云计算给整个互联网行业带来的改变。  
[00:14:07] 在传统时代，一家公司想要扩张，就必须提前建设相应的计算基础设施。  
[00:14:13] 但AWS让计算能力变成了一种可以随时购买、按需扩张的服务。  
[00:14:18] 从Airbnb到Dropbox再到Netflix，一代互联网公司都受益于这种全新的基础设施模式。  
[00:14:25] 它降低了创业门槛，让小公司也拥有了获取大规模计算能力的机会，更改变了整个软件行业开发、部署和运营产品的方式。  
[00:14:34] 这种模式也让亚马逊云科技AWS成长为全球最大的云计算基础设施服务商。  
[00:14:41] And AWS has become now the biggest cloud provider.  
[00:14:45] I think you guys taking almost thirty percent of the global cloud market.  
[00:14:50] I'm sure people are curious, like why AWS, not like Google Cloud, not Microsoft being the biggest.  
[00:14:58] What did you do, right?  
[00:14:59] There's a number of different reasons.  
[00:15:01] We've always had a culture of looking at the technology that we've built.  
[00:15:05] What what else could we do with it?  
[00:15:06] That's that's one thing.  
[00:15:08] But but something that happened in in early two thousand early years of two thousand is that what was very popular was putting API on some of your core business processes and then see what innovation happens in the outside world.  
[00:15:20] So we put an API on the catalog, on search, browse, shopping cart, checkout, and amazing new companies were being built.  
[00:15:27] Comparison shopping, complete new interfaces, book bookshelves, great visuals.  
[00:15:32] As soon as one of these companies became successful, they all started to stutter in the execution.  
[00:15:38] Because now suddenly they needed to get five million dollars investment, and not to build a better product, but to buy hardware and to hire IT people.  
[00:15:47] Yeah.  
[00:15:47] All of these companies failed, and we were really.  
[00:15:50] really distraught by that because we had seen some really great innovation happening and we started to realize we solve this for ourselves maybe we can sort of use our knowledge of what we've built for ourselves internally also in the outside world and in the early days we really called that for companies that wanted to reach internet scale just like Amazon and probably our early days we really were more focused on younger businesses on on startups but as soon as we launched EC two which was compute enterprise started to figure out that that was way too good a deal for them as well they were mostly still running in their own data centers and the first users really were like sort of flow over have this extra capacity in in in Amazon if you need more scale and then you can release it again if you no longer need it that was a way too good a deal but slowly but surely enterprises started to realize that maybe they should move completely over to the cloud and become more cost effective and become more reliable so you know it's really sort of looking at sort of what is a new potential customer set what are the unique skills that we have and can we make a competitive difference you mentioned that Amazon now has a certain percentage of the market but in two thousand and nine we had a hundred percent of that market yeah because in in the first three years what now are competitors in those days they all were looking sort of like why is a bookshop selling servers they did that we showed you that that's our business yeah and it took quite a while for a significant change to happen there that other companies started to realize that this is way too good a business to be in because customers really don't want to think about hardware because hardware doesn't make them more competitive and you know hardware gets old yeah if you can do that from a company that shields you from all of those issues why not so yeah it's been it's been a wild ride in that sense yeah what is your biggest lesson my biggest lesson well something I mentioned really earlier you know that you can build technology for technology sake but you will never actually make that technology applicable for people the way that people use technology is way more important you know after all you build it for customers you build it for people that is very different we feel a very different focus than actually building just technology for technology sake you asked me why I joined Amazon and probably I joined Amazon because I was impressed by the scale and the technology challenges I stayed at Amazon because of the customer focus yeah it's a very different building technology for technology sake I lost interest in that pretty quickly because it's way more rewarding to build technology for people that real people are going to use and that you can help solve those problems that these customers are expecting yeah is that why you actually visited a lot of startups your clients absolutely yeah I saw many good many many and we did a whole documentary series about them yeah and indeed you know that's probably the pinnacle of of our customer base is those young businesses that what I started to realize is that there is a group of businesses out there that want to solve really hard human problems they're not interested in becoming billionaires they're interested in solving something that really matters to people and whether that is you know one of the first ones we did was this company in Jakarta that gave smallholder farmers an identity so they no longer needed to go to a loan shark to buy new seeds but could go to a bank or Bila is a company in Vermont that actually builds electric vertical takeoff and landing planes to transport organs for organ transport so they could fly into Boston and actually land on top of the hospital get the the organ and bring it to the place where it needs to be in absolutely no time so these are all hard problems that really impact humans.  
[00:19:47] Over time, I've become more and more convinced that the biggest impact that technology can have is actually looking at what are these hard problems.  
[00:19:56] Are we really solving them?  
[00:19:57] Because after all, I think the state of the world is not everything that technology has done has had the positive impact on on the world.  
[00:20:05] So I think we need to balance that out by making sure that technology also does good.  
[00:20:10] And if you look at sort of the the sustainability goals of the United Nations, so everybody should have access to healthcare, to education, to a good economic future.  
[00:20:19] I think there's a whole range of them.  
[00:20:21] Companies that actually focus on those issues will have a significant impact.  
[00:20:25] And what I definitely learned from those companies that I did in the Now Go Build series was that you can solve these hard problems and make a good buck at the same time.  
[00:20:35] So it's not just NGOs that actually do good.  
[00:20:38] It is actually companies that can solve really hard problems and have a good good life at the same time.  
[00:20:44] You probably won't become a billionaire.  
[00:20:47] Yeah.  
[00:20:47] And I always have thought that.  
[00:20:49] I mean, recently was I think it was in in in Hong Kong that I was asked like, what's your advice to startups?  
[00:20:56] Well, if you're if you're only doing a startup to become really filthy rich, you're probably not going to be successful.  
[00:21:02] You need to focus on your customers and your product.  
[00:21:04] You need to have passion for that solving that.  
[00:21:07] Otherwise, you'll never be successful.  
[00:21:09] You know that richness, the the unicorn thing, is a side effect.  
[00:21:13] It can't be your solely focus.  
[00:21:15] Take that a step further now, because I started to realize that definitely non-profit organizations that were trying to solve these these problems had a whole different problem set.  
[00:21:27] The the companies that we took in the Now Go Build video series were really companies that were commercial and that sort had a good technology department.  
[00:21:35] But if you look at sort of most of the non-profits, all their money goes to boots on the ground, while technology could help them a lot more.  
[00:21:43] So we started the CTO Fellowship, which is where me and my team mentor CTOs and technology leaders in non-profit organizations to make more efficient use of technology.  
[00:21:54] And we now have had a number of cohorts.  
[00:21:56] We did one on education.  
[00:21:57] We did one on healthcare.  
[00:21:59] We did one on disaster management, climate change, and so helping CTOs there make more effective use of technology to support their their mission.  
[00:22:08] That's great.  
[00:22:09] I think it's important to point out that you should focus on the customer instead of the technology or the revenue per se, because I think probably that's something happening in Silicon Valley.  
[00:22:20] A lot of startup founders they never walk out of Silicon Valley by just thinking about their ARR and their growth and fundraising.  
[00:22:27] Five years ago was blockchain.  
[00:22:29] Yes.  
[00:22:30] Now it's AI.  
[00:22:31] Nobody nobody talks about blockchain anymore.  
[00:22:37] 二十年前，亚马逊云科技解决的问题是能不能让创业公司不必购买服务器就拥有大公司的计算能力。  
[00:22:45] 而二十年后，AI行业正在面对类似却有更加极端的挑战。  
[00:22:50] 训练和运行最先进的大模型已经不只是租几台服务器的问题了。  
[00:22:54] 它需要成千上万甚至上百万颗的专用芯片，以及配套的高速网络、散热系统、电力和数据中心。  
[00:23:02] 这场竞争中，英伟达依靠GPU占据了极其重要的位置。  
[00:23:05] 但是AWS同样是其中的关键参与者。  
[00:23:08] 它很早就开始研发自己的芯片，Graviton用于通用计算，Trained用于面向AI训练，Evershia则面向AI推理。  
[00:23:16] 亚马逊的目标是让客户能够以更低的综合成本运行大规模的计算任务，同时减少对单一芯片供应商的依赖。  
[00:23:24] 在与英伟达GPU紧密合作的同时，它也下了重注去研发自己的芯片生态。  
[00:23:29] 这其中最重要的案例就是Androbec。  
[00:23:32] 二零二三年，亚马逊与Androbec宣布战略合作。  
[00:23:35] 此后，双方的合作不断扩大。  
[00:23:37] 到二零二六年四月，Androbec宣布未来十年将在AWS基础上投入超过一千亿美元，并且计划获取最高五吉瓦的算力总量。  
[00:23:46] 目前，Anthropic已经使用超过一百万颗Trainerium Two芯片训练和运行Claude。  
[00:23:51] 双方共同建设的Project Reunion超级计算机群初期就拥有接近五十万颗Trainerium Two芯片。  
[00:23:58] 接下来，Anthropic还会与亚马逊云科技旗下的Anaperna Labs芯片团队紧密合作，将Claude真实训练过程中遇到的问题反馈到下一代芯片的设计中。  
[00:24:08] 当然，Anthropic也并没有只选择AWS。  
[00:24:11] 大模型公司如今啊也是在把鸡蛋放在不同的篮子里。  
[00:24:15] 他们也同时使用谷歌TPU与英伟达GPU。  
[00:24:18] 那这也说明未来的算力竞争很有可能是多条技术路线并行的。  
[00:24:22] 二零二六年第三季度，AWS仍然是全球最大的云基础设施提供商，市场份额大约百分之二十六。  
[00:24:29] 微软和谷歌分别在百分之十九和百分之十六。  
[00:24:32] 但是今天的AWS面对的已经不只是传统云服务商，还有大量专门建设AI算力的新云公司New Cloud们，竞争正在变得异常激烈。  
[00:24:43] AWS is not a consumer company.  
[00:24:45] It's a business to business.  
[00:24:46] We help other companies be successful with AI.  
[00:24:50] And as such, you know, we have we play a very different role from the more consumer oriented companies like OpenAI and Anthropic and perplexity and Mistral, who have a clear consumer offering as well.  
[00:25:02] And we we don't do it.  
[00:25:03] We have Amazon Quick, but it's still more of a research tool for professionals, much more than a consumer operation.  
[00:25:12] So we build technology for other companies to be successful, which puts you in a really a unique position because you're only successful if your customers are successful.  
[00:25:23] Yeah.  
[00:25:24] And so you need to be invested in how they're using technology in the best possible way, in a way that is most efficient, that's most reliable, secure.  
[00:25:34] All these kind of things don't go out of the window just because we have some new form of AI.  
[00:25:40] And you know, five years ago, I wouldn't have predicted this this moment.  
[00:25:44] But we have already started asking each and every one of our teams how are you using AI to improve your operations?  
[00:25:50] How are you using AI to sort of serve your customers better?  
[00:25:54] And so as such, we have a long history already in this space, and and especially when it comes to security and protection of our customers, I think we have a really good reputation and a really good insights to hold up.  
[00:26:09] After all, security will be forever a number one investment area, and not only from a capital point of view, but also from a an intellectual capital point of view.  
[00:26:18] Yeah.  
[00:26:19] And and I think that's something that our customers realize.  
[00:26:24] And if they want to build their systems on AI, we've got all the technology for them to to do so.  
[00:26:29] As such, we're also technology independent there.  
[00:26:33] And Bedrock, which is the environment we have for customers that want to use generative AI, we have all the possible models in there.  
[00:26:40] OpenAI and Topic, you know, all the open source Chinese models, but also many more that can run on SageMaker's Jumpstart.  
[00:26:47] And so customers have a lot of choice because it's still a time where it's sort of uncertain what role this technology will really play in the future, and it gives an opportunity for customers to experiment,  
[00:27:01] figuring out do I really need this most expensive model, or is this really open source cheaper one just good enough?  
[00:27:10] And so those are the kind of things we help our customers with in that space.  
[00:27:12] I'm wondering when the moment you realized like the generative AI is going to be the next big thing, everybody needs compute, and AWS will play a very critical role in that.  
[00:27:23] How did you prepare the team for AWS to really build its moat in during the AI era?  
[00:27:30] Well, I think we already started to realize this way before, of course, the publicity started to happen.  
[00:27:38] Yeah.  
[00:27:38] Um, I I think one one of the biggest challenges with generative AI has been the fact that if you look at  
[00:27:44] past technology introductions, we took our time to introduce people to educate them before we released the tech technology.  
[00:27:52] One thing that happened with generative AI is that it was thrown in the lap of consumers without educating them what what the real capabilities were or what the risks were.  
[00:28:02] And a such education plays an extremely important role.  
[00:28:06] And given that we were quite advanced already in our use of AI, our engineers were really trained in this area.  
[00:28:13] And of course, t here is many advances happening, but you need to make sure that you know you your engineers or your business people have access to a certain set of capabilities on AI that are real vetted that you know what the capabilities are that a business person within Amazon Retail,  
[00:28:30] for example, can go to a centralized registry and says, "I have this problem.  
[00:28:35] I would like to be more efficient in this contract proposal writing." Then we have an internal registry where you basically go and say, "Oh, you should use these two tools for that." So thinking about how to make AI usable is as important as building the technology for itself.  
[00:28:52] And you know, ninety percent of what happens at customers is not AI; it's still their business processes.  
[00:28:59] We still have two hundred and fifty other services that customers really rely on.  
[00:29:03] You think about replicating a relational database over multiple regions around the world.  
[00:29:08] You still need a worldwide scalable relational database for for that.  
[00:29:13] That doesn't go out of the window suddenly because there is also AI.  
[00:29:18] Yeah, customers still need to build robotics.  
[00:29:20] Still need to innovate in sort of their their space.  
[00:29:24] After all, eighty percent of the world is not running in the cloud.  
[00:29:28] Yeah, there is still a significant business happening in terms of transforming people from their own mainframes and things like that into cloud services.  
[00:29:38] You know, can AI help there?  
[00:29:39] Yeah, but it's just a tool.  
[00:29:41] The work is still yours.  
[00:29:44] It's not the tools.  
[00:29:46] Yeah, if you build things using generative AI in a regulated environment, let's say financial services or healthcare or life sciences, if something goes wrong,  
[00:29:56] you are on the hook.  
[00:29:57] You can't say to the regulator, "Oh, that was AI." It's still you.  
[00:30:01] You are still responsible.  
[00:30:02] So, you know, verification, risk management, all of these things are incredibly important.  
[00:30:10] It's just that you know most of these stories are being played out in the media.  
[00:30:15] That's where CEOs and boards and CIOs often get their information from, and media lost a controversy, company X versus company Y, and things like that, which makes that sort of it's no real education happening there.  
[00:30:30] What are the real capabilities?  
[00:30:31] What are the real risks?  
[00:30:33] And that's something that we work closely with customers with saying, like, there is no shame in pushing this pause button for a moment and get yourself educated,  
[00:30:42] get your engineers educated, so that you know exactly what this technology can do for for for you, which is the most important thing because after all, you know,  
[00:30:52] fear is a really bad decision maker, and quite a few of companies thinking about adopting AI pure out of fear of missing out.  
[00:31:00] I am going out of business if we don't do this nonsense.  
[00:31:03] You are not going out of business.  
[00:31:05] Yeah, someone else that is using AI may become more competitive, but you are not going out of business immediately because you are not immediately adopting AI.  
[00:31:15] Make sure you know what you want to do with it.  
[00:31:17] There is one area where efficiency can play a big role.  
[00:31:21] Anything that has a lot of grunt work, I would say, let's say you know your your lawyer, you need to write this briefing, need to do all this research.  
[00:31:30] If an agent can go out and prepare all of that research for you, you win, yeah, because you can become more effective.  
[00:31:38] And that's where AI should be really playing the major role, amplifying.  
[00:31:44] The skills and the the power of humans, not just technology by itself, improve our creativity, improve our judgment, you know, help us explore our wisdom, things like that,  
[00:31:56] will become way more important because that's where the real successors will be.  
[00:32:00] But again, coming back, you know, education is a really important part of this, because you need to educate customers what what the consequences are of certain action.  
[00:32:09] And definitely now, companies are not only thinking about am I using AI in the right way, what are the capabilities, is it efficiency or do I want to do innovation,  
[00:32:20] but suddenly also start to realizing, oh wait, this is going to cost me real money.  
[00:32:25] Yeah.  
[00:32:25] And that's still a very grey area in the space of generative AI because these models are black boxes.  
[00:32:31] A few change a few words in the input set and you get a 10x cost in the output set.  
[00:32:35] And indeed, you know, development can go much faster today.  
[00:32:40] But if you think about the lifetime of software, the time to build something was always minuscule in compared to the time that the software needs to run.  
[00:32:49] Even if you build take a year without AI to build certain software, it still needs to run for five years or ten years.  
[00:32:56] Now maybe what would take a year, maybe you can do it in three months.  
[00:33:01] But you know, it still needs to run for five years.  
[00:33:04] So really thinking about the long term survivability of the software that you're building is crucial, and that needs human judgment.  
[00:33:11] That needs to be understanding and can we use the machine to check the machine?  
[00:33:17] Absolutely, there's a lot of practices and architectures around it that can help us there.  
[00:33:22] So you've argued that great engineering is about making the right trade-offs, not simply building the most powerful system.  
[00:33:31] So maybe that's why you're okay with Amazon not having the best frontier model and the best chips.  
[00:33:38] I think we are first of all we have the best chips.  
[00:33:41] Like let's be honest, they are Trainium and Inferencia, which are the two chipset that we have for AI.  
[00:33:47] But we've been building our own chips for it set for quite a while.  
[00:33:49] Graviton was a general purpose GPU CPU that we built, which again drives resource consumption down significantly.  
[00:33:56] And as such, customers get basically 40% better performance out of them at the same cost as the general models.  
[00:34:03] The same goes for Trainium and and Inferencia.  
[00:34:06] Yeah, they are both chipsets that allow dedicated AI processing at much lower cost than these general purpose GPUs.  
[00:34:18] Now that we've launched some technology that allows you to use PyTorch, which is the common programming approach for AI models to train them in, to run them on on our Trainium set without any modifications.  
[00:34:30] So you know this is important to make sure that customers you talk about trade-offs that customers really understand the trade-off between cost and performance,  
[00:34:41] cost and size, cost and sustainability.  
[00:34:44] Most organizations these days need to report to their boss to to the board about their resource usage because sustainability is becoming a very important part of our our world.  
[00:34:55] So being able to achieve the same performance at a much lower resource usage, much lower wattage, is is crucial.  
[00:35:04] And so any innovation what we do behind the scenes there, whether it's building our own hardware or building new software infrastructures, it's crucial to also thinking keep in mind that you need to trade off sustainability for performance.  
[00:35:19] And customers need to be aware of that.  
[00:35:22] Of course, you know, cost is an easy one.  
[00:35:24] Yeah, because if I would talk to the business, if we talk to Amazon retail, yeah, and say how available does your website does everything need to be, they will say four ninths,  
[00:35:34] ninety nine point nine percent there.  
[00:35:36] And then you explain to them how much that's going to cost them, how much you know that you have to replicate over three data centers and things like that.  
[00:35:43] And they suddenly go like, "Oh, wait, yeah, maybe I should be a bit smarter about that.  
[00:35:49] Which parts do always need to be available?  
[00:35:52] Search, browse, shopping cart, checkout, reviews.  
[00:35:56] Because if reviews are not online, nobody buys anything.  
[00:35:58] And those need to be four lines because they without that you're running for business.  
[00:36:02] But then there's things that are important for customers, like similarities, recommendations.  
[00:36:08] Customers bought X, bought Y, things like that.  
[00:36:11] Very important to customers, but not as important as that search and browse are.  
[00:36:16] Three lines, maybe we can do that cheaper.  
[00:36:17] Just replicate over two data centers.  
[00:36:19] Yeah.  
[00:36:20] And then there are things that actually if they're offline, don't really have an impact on your sales, like bestseller list and things like that.  
[00:36:27] Two lines.  
[00:36:28] Yeah, where here you make trade-offs between reliability and cost.  
[00:36:33] Because after all, in retail, cost is actually quite important because margins are razor thin.  
[00:36:38] That's always been the case.  
[00:36:40] You know, you have to make these trade-offs.  
[00:36:43] You have to figure out what are the non-functional requirements, things that are not really the business logic that you're building, but how reliable does it need to be?  
[00:36:52] What kind of performance does it really need to be this fast?  
[00:36:54] Yeah, of course, you can continue to engineer and make your web pages faster and faster, but at some moment there's a diminishing return on your investments.  
[00:37:03] Right.  
[00:37:04] And you need to find that spot, that sweet spot, where you're willing.  
[00:37:07] This is how much I'm willing to pay for it, and this is the performance that I'm getting.  
[00:37:11] But maybe the performance is just good enough, not the ultimate best.  
[00:37:14] What I've seen at with AWS, for example, performance doesn't necessarily be the absolutely fastest, but it needs to be predictable.  
[00:37:24] If it's predictable, customers can build their systems against it.  
[00:37:27] If it's all over the place, it becomes a nightmare for for customers.  
[00:37:31] So, performance is not always the most important thing.  
[00:37:35] Where you can predict how it performs is often more important.  
[00:37:38] Right.  
[00:37:39] Even for the models, right?  
[00:37:40] Not necessarily to chase like truly the fable level kind of.  
[00:37:45] Well, indeed, you know, customers are starting to figure out how much is this going to cost me all of this, yeah, and how what do I trade off?  
[00:37:52] And indeed, in the AI world, which models should I use at what cost?  
[00:37:56] What which which one is good enough?  
[00:37:58] Just because the media is all writing about model six point four and and whatever and all these, I just took a month off and I didn't read any tech publications during that month.  
[00:38:09] You come back, you go like, what happened?  
[00:38:12] Yeah, there are so many things.  
[00:38:14] Every week there's four new models or five new models.  
[00:38:17] Yeah.  
[00:38:17] If I get confused, I'm pretty sure my customers are confused as well.  
[00:38:20] Yes.  
[00:38:20] Yeah.  
[00:38:21] And the best way to get away from confusion and fear of missing out is to get yourself educated.  
[00:38:27] And I think that's something that definitely the early movers in generative AI didn't do.  
[00:38:34] They didn't educate customers.  
[00:38:36] Yeah.  
[00:38:36] Suddenly customers became completely confused that there was something called hallucinations.  
[00:38:41] What do you mean?  
[00:38:42] Yeah.  
[00:38:42] Now these things are not built for truth.  
[00:38:44] They're built for plausibility.  
[00:38:46] Yeah.  
[00:38:46] And that means that they don't know how to say I don't know.  
[00:38:49] They'll make something up.  
[00:38:50] Yeah.  
[00:38:51] But there's great areas where you can actually con con control this, and it's good enough.  
[00:38:56] If it's a summary from a conversation here, we can glance over it and say, "Yeah, that looks pretty accurate." But if it's marketing content that needs to go out to your customers,  
[00:39:05] maybe someone should read it before you send it out.  
[00:39:07] Yeah.  
[00:39:08] And not just relying the AI to actually produce that for you.  
[00:39:12] And I do think that AI-generated content, people start getting annoyed by it because people want authenticity, they want creativity, they want truth.  
[00:39:20] I just read an article about someone that used one of these AI detection tools on on websites to figure out how much.  
[00:39:27] They he started on LinkedIn.  
[00:39:28] Eighty percent of LinkedIn is AI-generated today.  
[00:39:31] Already?  
[00:39:31] Yeah.  
[00:39:32] Oh my goodness.  
[00:39:33] And so people, yes, us, sort of you, you read that, you go like, no, that's resistance is in there.  
[00:39:39] But then if you think about other and so there's a sliding scale of risk of these systems.  
[00:39:44] The more risk there is, think about.  
[00:39:46] financial consequences, or think about healthcare consequences, yeah, or civil rights being violated, or or things like that.  
[00:39:55] That's that those risks become higher.  
[00:39:57] In a search, it should be more human verification in the loop that these systems are actually doing exactly what you want to do, not more than that.  
[00:40:05] After all, you are responsible.  
[00:40:07] You're the owner.  
[00:40:07] You build it.  
[00:40:08] You own it.  
[00:40:09] Yeah.  
[00:40:10] And you can't have fifty thousand agents escaping and claiming that it was AI that did that.  
[00:40:15] No.  
[00:40:15] Yeah.  
[00:40:16] If that's the case, you didn't protect your sandboxes.  
[00:40:19] Well, well, well, well, well, not.  
[00:40:20] With AI now heading to the agent time, with when we talk about AI for discovery, AI for RSI, I only see more compute demand for that AI era.  
[00:40:33] Do you see the competition actually is now getting more intense?  
[00:40:36] This is this one thing that we have at Amazon.  
[00:40:39] Yeah.  
[00:40:40] We don't really necessarily care that terribly much about the competition.  
[00:40:43] Yeah.  
[00:40:43] Why?  
[00:40:43] Because if you care about your competition, you wait until they've built something.  
[00:40:48] By that time, you're too late.  
[00:40:49] Okay.  
[00:40:50] Yeah.  
[00:40:51] You really need to look at your customers.  
[00:40:53] Because if you look at your customers, you innovate over a dimension that is very different from your competitors.  
[00:41:00] You know, trying to imitate competitors is not customer centric.  
[00:41:03] Yeah.  
[00:41:04] We don't because you do something for the business, not for your customers.  
[00:41:09] And so keeping your eye on the on the customers, make sure that you may be not as effective, not as successful in the short term, but you will be the one that successful in the long term.  
[00:41:19] And it's all about the long term.  
[00:41:21] Remember that in in 1997, when Jeff wrote his first letter to shareholders, he laid out the principles of the company.  
[00:41:28] Of course, the first one is most popular.  
[00:41:30] You know, Amazon wants to be the earth's most customer centric company.  
[00:41:34] But you know, he wrote as the first line of definition: if you're a short term investor, do not invest in Amazon.  
[00:41:41] Yeah.  
[00:41:42] We're doing this for the long term.  
[00:41:43] We're willing to cannibalize our own business in the short term in exchange for long term customer commitment.  
[00:41:50] And that goes in AWS and around AI as well.  
[00:41:53] You know, it really continues thinking about what do we need to do in the long term.  
[00:41:59] We need to make sure that you know we have the right capacity in the long term that everyone around the world in all the different regions have access to this capacity.  
[00:42:09] And and a search, yes, we're building our own silicon.  
[00:42:12] We're building all these software environments for this to make sure our customers are successful, not because our competitors are doing something similar.  
[00:42:19] You'll see things happening at Amazon that you won't see anywhere else.  
[00:42:22] Why?  
[00:42:23] Because we're focusing on what's important to customers.  
[00:42:27] And we have this this technology space which is called automatic reasoning and formal verification, which plays an incredibly important role.  
[00:42:37] Nobody knows anything about that on the outside world.  
[00:42:39] You know, are our competitors using that?  
[00:42:42] Maybe, but we're really successful in securing our customers by using these technologies and proving to ourselves that we are protecting our customers.  
[00:42:51] AI编程正在改变软件行业最基础的工作方式，而亚马逊自己也在推动这种变化。  
[00:43:02] 2026年，亚马逊一位高级副总裁Beth Glattie分享了一段令人意外的经历。  
[00:43:07] 作为亚马逊全球人力资源负责人，他已经有25年没有亲自写过代码了，但是借助AI编程工具，他重新开始开发软件，甚至呢累积写出了超过十万行的代码。  
[00:43:18] 这就是AI正在给软件行业带来的变化，而AI编程的普及速度啊也相当惊人。  
[00:43:24] 根据Stack Overflow今年十月发布的全球开发者调查，百分之六十六的受访者已经在使用AI编程助手或者智能体，而另一份由代码质量平台Sonar发布的2026年调查就发现，百分之八十二的开发者认为AI让他们写代码的速度变得更快，而速度提升的同时，一个新的问题也开始浮现。  
[00:43:43] 百分之九十六的开发者并没有完全确信AI生成的代码在功能上正确。  
[00:43:48] 百分之三十八的人认为审查AI生成的代码比审查人类同事写的代码更加的费力。  
[00:43:54] Stack Overflow的调查还发现，只有百分之六点六的受访者愿意在包括重要工作决策在内的多种任务中信任AI。  
[00:44:02] 那一边是越来越强大的AI编程能力，另外一边却是开发者对代码质量越来越多的担忧。  
[00:44:09] 二零二六年十月，亚马逊甚至重新制定了内部软件工程师的岗位准则，强调工程师的价值不应该只用写了多少行代码、使用了多少AI工具来衡量，而是应该关注最终为客户创造了什么价值。  
[00:44:22] 这也让我很好奇啊。  
[00:44:23] 对于被很多开发者视为技术思想领袖的Warren Vogels来说，如果写代码不再是工程师最重要的能力，那么未来什么才是呢？  
[00:44:33] What's next?  
[00:44:34] We hire just as many junior engineers that we ever did.  
[00:44:37] But remember, a junior engineer that just comes out of school is not a developer.  
[00:44:42] It takes a year.  
[00:44:43] Yeah, it always took a year before because what do you do in school?  
[00:44:46] Do you ever have to work with a team?  
[00:44:49] Probably not.  
[00:44:51] That's not part of your computer science degree.  
[00:44:53] Or did you ever have?  
[00:44:55] Did you ever get an assignment like this is ten-year-old code?  
[00:44:59] Yeah, extend it.  
[00:45:00] That was never an assignment.  
[00:45:02] Everything in school was a green field.  
[00:45:04] Yeah.  
[00:45:05] And so, but that's the reality of software development.  
[00:45:09] How do you good teammate?  
[00:45:10] How can you work together with with other people?  
[00:45:13] How can you build technologies that are useful for customers?  
[00:45:18] Yeah.  
[00:45:18] How do you understand your customer?  
[00:45:20] Communication becomes incre increasingly important there.  
[00:45:24] So yes, we can we can generate software much faster than we could in the past.  
[00:45:29] We still need to verify it though.  
[00:45:32] Sixty percent of the code that is being checked checked in GitHub at the moment is AI generated, but only half of that has ever been verified by a human.  
[00:45:42] And actually, ninety percent of the developers don't really trust the code.  
[00:45:45] Yeah.  
[00:45:46] And and you know when when we were writing code ourselves, understanding of the system that you were building came with coding it, building it.  
[00:45:55] Yeah.  
[00:45:56] Now this this understanding needs to be created afterwards because you're still responsible for it.  
[00:46:01] It's still your system.  
[00:46:03] You better understand what it's doing and how it's being built.  
[00:46:06] So verification becomes incredibly important.  
[00:46:11] Now if humans need to be in the loop of everything, you miss out on some of the speed of development.  
[00:46:16] Right.  
[00:46:16] Yeah.  
[00:46:17] So you need to create a clear budget.  
[00:46:19] What do I need to verify?  
[00:46:21] And what do I not need to verify?  
[00:46:23] Again, what are the risks of this software going awry?  
[00:46:27] And you know, and you need to think about sort of modern technologies.  
[00:46:31] Now, one of the big we talked about agents earlier.  
[00:46:35] Agents take actions.  
[00:46:36] Yeah.  
[00:46:37] The bad actors are using this technology just as much as the good good guys are.  
[00:46:40] So bad guys will fire up fifty thousand agents.  
[00:46:43] They only need to find one path to a vulnerability to make these fifty thousand worthwhile.  
[00:46:49] So we internally also use fifty thousand agents.  
[00:46:53] The same agents.  
[00:46:55] The when you have built software, you apply these fifty thousand agents to to see what kind of are there vulnerabilities.  
[00:47:02] Yeah.  
[00:47:03] And if there is anything found, you cannot deploy your software.  
[00:47:05] So you need to find all these new methodologies to have a machine help you check the machine so that you can actually operate at machine speed.  
[00:47:12] But again, I want to make sure that everybody realizes that you will run your software much longer than that you deploy than that you build it.  
[00:47:21] Does it give you a competitive edge?  
[00:47:23] Maybe.  
[00:47:24] Yeah.  
[00:47:24] To make it faster, but it's even more important to build the right things for your customers because that's where you compete on.  
[00:47:32] A good example is not necessarily in AI, but in in retail.  
[00:47:37] So in Europe, the biggest fashion e-commerce operation is Zalando.  
[00:47:42] Yeah, really successful.  
[00:47:44] And is the biggest competitor to Amazon.  
[00:47:48] So, Landau wins 100% on AWS.  
[00:47:51] Why?  
[00:47:51] Because they realize you're not competing on infrastructure.  
[00:47:55] You're competing on your catalog.  
[00:47:57] You're competing what you do for your customers.  
[00:47:59] How convenient do you make it for them?  
[00:48:01] What kind of pricing do you charge?  
[00:48:03] Those things are important.  
[00:48:04] That's where you compete on.  
[00:48:05] You don't compete on infrastructure in in e-commerce.  
[00:48:08] Yeah.  
[00:48:09] And and as such, you know, those parts don't really matter.  
[00:48:12] It matters on what you do for your customers.  
[00:48:15] That creates competition.  
[00:48:17] And so, competition on infrastructure, is not where you want to be.  
[00:48:22] You want to be in what you do for your customers, because that's where you as a company will be successful in.  
[00:48:29] Are you worried about the engineers?  
[00:48:31] There's a term called a discaling.  
[00:48:33] Discaling.  
[00:48:33] Yeah.  
[00:48:35] People forget how to write code one day.  
[00:48:36] Yeah.  
[00:48:38] Um.  
[00:48:38] Well, now you need to know how to be really accurate in describing it in natural language.  
[00:48:44] Yeah.  
[00:48:45] Yes.  
[00:48:45] Remember, in the past, you know, we would have a programming language that clearly describes exactly what you want to do.  
[00:48:51] You put it in a compiler, and it generates machine code.  
[00:48:54] We don't look at the machine code anymore.  
[00:48:56] We trust that.  
[00:48:57] We trust that the compiler does the right thing because the input is structured.  
[00:49:01] Now, the input is unstructured.  
[00:49:03] It's ambiguous because our natural language is is ambiguous.  
[00:49:07] What is it?  
[00:49:08] I can say, it's 11:30.  
[00:49:10] It's not really true, but it's about 11:30.  
[00:49:12] That's fine for us.  
[00:49:14] Yeah.  
[00:49:15] We deal very well with ambiguity.  
[00:49:18] But we don't.  
[00:49:19] But it's not a good base for building exact systems.  
[00:49:23] So, you know, I've sat through many code reviews in my life.  
[00:49:26] Pre-generative AI generated code, you know, I would sometimes look at the screen and go, "That's amazing.  
[00:49:32] How did you build that?  
[00:49:34] How did you think of it, doing it like that?  
[00:49:36] " Really amplifying the sort of creativity that engineers generally have.  
[00:49:42] Remember, engineers have the best job in the world.  
[00:49:44] You can go to work even morning every morning and create something new.  
[00:49:48] There's almost no other job that has something like like that.  
[00:49:51] You know, so you look at the code, you go, "Wow, yeah, some real ingenuity is in there.  
[00:49:57] " Whenever I look at AI generated code, I don't see much ingenuity.  
[00:50:01] You know, it's pretty much all run of the mill.  
[00:50:04] And you know, you need to make sure that your input, your instructions to the machine, are almost as precise as that the programming language used to be.  
[00:50:13] So that still puts a lot of emphasis on building the right system.  
[00:50:16] Vibe coding, just vibing something and then putting it out in the world, is in my eyes just like gambling.  
[00:50:22] Yeah.  
[00:50:23] You pull the lever and you hope something good comes out.  
[00:50:26] Yeah.  
[00:50:27] Now, if this is your personal assistant that just manages your kid's schedule and and where whatever else you need to do, your shopping list and things like that,  
[00:50:37] that is just staying in your own environment.  
[00:50:39] Fine.  
[00:50:40] You know, you don't really think that terribly much about it.  
[00:50:42] But if you build a prototype that needs to go into production, maybe security, cost, reliability, all these things remain important.  
[00:50:51] Yeah.  
[00:50:52] And as such, engineers still need to have a bigger picture on it.  
[00:50:56] That's why a development environment, Kiro, actually starts off with what's called specs, the requirement specification, where you basically you tell customer stories in.  
[00:51:05] This is what I want my customers to do.  
[00:51:07] This is what, and so you are really describing not just build me this thing, but build me calendar or build me integration with my calendar.  
[00:51:16] You lay out really clearly exactly what you want the system to do, and then you get into a design phase where you describe what kind of architecture you do.  
[00:51:25] I want my system to build.  
[00:51:26] So, it's more than just a hundred words input.  
[00:51:30] Yeah.  
[00:51:31] You need to be ex.  
[00:51:32] You need to go to a much clearer specification of what you need to build.  
[00:51:37] If you don't do that, you have no control over the output.  
[00:51:40] Yeah.  
[00:51:40] I always make the the joke about sort of you say, "Let's go eat, Grandma."  
[00:51:46] 2014年，亚马逊推出了一款自己的智能手机，叫做Fire Phone。  
[00:51:46] 为了挑战苹果和安卓手机，亚马逊为它设计了特殊的3D显示效果，还试图把手机变成连接亚马逊购物和数字服务的入口。  
[00:51:46] 但是这款产品并没有取得成功。  
[00:51:46] 在2014年第三季度，亚马逊确认了一笔大约1.7亿美元的费用，主要与Fire Phone库存减值与供应商承诺有关。  
[00:52:28] 对于很多企业来说，这样的一次商业失败足以让整个组织在未来很长一段时间里变得更保守。  
[00:52:54] 但是贝索斯对创新有一套不太一样的理解。  
[00:52:58] 他认为很多公司之所以越来越难创新，并不是因为缺乏好想法，而是因为随着组织扩大，做任何决定都需要越来越多的审。  
[00:55:49] 在二零一六年的股东信中，贝索斯提出了一个很有名的管理概念，叫“双向门决策”。  
[00:55:55] 有些决定一旦做出就很难撤销，这些决定必须慎重。  
[00:55:59] 但是，更多商业决定其实是可以改变的。  
[00:56:02] 如果发现方向不对，就可以重新选择。  
[00:56:05] 因此呢，他提出，大部分决定不必等到收集了百分之一百的信息才行动。  
[00:56:10] 在获得大约百分之七十所需要信息的时候，就应该考虑做出决定，并且随时准备纠错。  
[00:56:16] 但还有一个原则叫做“disagree and commit”，就是呢，即使团队内部存在不同意见，在决定已经做出之后，依然应该共同推进执行。  
[00:56:25] 当然啊，这些原则不能保证每次创新都成功。  
[00:56:28] FirePhone的失败啊，正是一个明显的提醒。  
[00:56:31] 但是他们试图解决的是另外一种风险：当一家企业成长到数十万、上百万员工的规模时，如何避免组织本身阻碍创新？  
[00:56:40] 而Warner作为亚马逊二十多年的技术领导者，恰好经历了这家公司从互联网企业成长为全球科技巨头的整个过程。  
[00:56:48] 我也好奇，在AI时代，当一家拥有庞大业务和复杂组织的公司依然想保留创业时期的速度与冒险精神，它究竟依靠什么呢？  
[00:56:58] As you mentioned, you have this um engineering culture at Amazon around you build it, you run it, and the autonomous two pizza teams, right?  
[00:57:09] But like, does that philosophy twist a little bit during the AI era, or it should be the same?  
[00:57:15] First of all, I think stays the same because what we do, what we have in our culture, and first of all, I think culture gets gets done by osmosis.  
[00:57:24] You don't teach people culture, yeah.  
[00:57:26] You you teach it because you're part of it.  
[00:57:28] If you think about the hiring process at Amazon, for engineers, for example, we really figure out whether someone can program or not.  
[00:57:35] That's not the hard part.  
[00:57:37] We interview and we bring people on site for the interview.  
[00:57:41] We hire.  
[00:57:41] We interview them on on our culture.  
[00:57:44] Yeah, customer centricity.  
[00:57:47] Are you able to tell tell me about a situation where you disagreed with your boss and sort of and then the the the argument went against you?  
[00:57:56] How did you deal with that?  
[00:57:57] Yeah, and there's all these areas where you know we have leadership principles in which define our culture that we would interview on.  
[00:58:05] We interview on culture.  
[00:58:06] We don't interview on technology because that's that's the important part.  
[00:58:10] Yeah, and in a suit, you naturally hire people that fit into your culture that have a desire to be part of that culture.  
[00:58:19] And and of course, customer centricity is one of the most important part.  
[00:58:23] We build things for real people, and that you need to have people that want to do that.  
[00:58:27] Yeah, that really want to have an impact.  
[00:58:29] Probably COVID made it harder because suddenly you didn't have people in the room anymore.  
[00:58:35] And still, we needed to hire a lot of people because we were growing like mad.  
[00:58:39] And so that was clearly a phase in which, because people were not together in a room, the osmosis of of sort of the culture didn't really happen.  
[00:58:51] And so that is something that we clearly needed to rectify afterwards, getting people back in together in a room, so that the whole culture could start to bloom again.  
[00:59:00] Yeah, and and sort of that's I think at scale these things matter, but because our teams are really small, they're not forty or fifty people teams.  
[00:59:11] You know, they're they're ten to twelve people.  
[00:59:13] If teams are small, this osmosis of the culture happens automatically.  
[00:59:19] Yeah, but for that, they need to be in a room.  
[00:59:21] Yeah, yeah, and just only seeing each other on Zoom doesn't really bring the culture across.  
[00:59:27] And and you know, we're finding a balance between returning to the office and and what people can work at at at home because they enjoy that.  
[00:59:34] But you still need to get your people in the room now and then to make sure that this culture transformation happens.  
[00:59:40] And so it is a challenge for to keep a culture going at a certain scale, but because we're so decentralized, basically.  
[00:59:50] Almost thousands of small startups within one big company were able to keep each of those startups focused on on the mission and on the culture.  
[00:59:59] You mentioned the two pizza teams, right?  
[01:00:01] Can you elaborate that a little bit?  
[01:00:03] It's actually a thing from from Jeff Bezos.  
[01:00:05] Yeah, so Jeff rightfully so, just like everybody else, had had read the research.  
[01:00:10] As soon as teams get larger than ten to twelve people, you need to have meetings to understand what everybody else is doing.  
[01:00:18] Yeah, that's a waste of time.  
[01:00:19] Plus, if you want something that is called squim, which is a particular development methodology, in the morning you all stand in the hallway and look at the blackboard or the work being done.  
[01:00:29] You don't do that with forty people.  
[01:00:31] With ten people, everybody in the room knows what everybody else is doing.  
[01:00:34] Yeah.  
[01:00:35] And such, it allows you to move fast.  
[01:00:37] You can really innovate quickly because you don't have to worry about the biggest picture.  
[01:00:41] The most important job of a manager there is to shield the team from any external influences or external things they need to do, so that can really focus on their work.  
[01:00:51] And small teams can be highly effective because they only have to solve this one problem.  
[01:00:55] That didn't change.  
[01:00:56] Yeah, when we went from retail and the same culture happens in AWS teams are supposed to be in contact directly with their customer base and understand how the customers are using their product and then quickly iterate on that.  
[01:01:11] And we allow our customers, probably ninety percent of the time, to influence our roadmap.  
[01:01:16] Yeah, new features or technologies are being built purely from the feedback of customers.  
[01:01:22] Mostly also because in AWS we were building things in a way that nobody else has done before.  
[01:01:28] If you realize big technology companies when they would release their next release of software, take for example moving from Win three two two dot net that had everything in the kitchen sink in it,  
[01:01:38] everything.  
[01:01:39] That basically means that the technology that you're going to use, even though it's new for the for the builder, it's already five years old.  
[01:01:46] And we knew that cloud would dramatically change the way that we were building systems.  
[01:01:51] So instead of building a platform, we build small, loosely coupled systems.  
[01:01:56] That also meant that the teams behind it could be loosely coupled from each other.  
[01:02:01] Are they using each other's tech technologies?  
[01:02:02] Yes, absolutely.  
[01:02:04] But the focus really is on being small, being in in contact with my customers directly and innovate on their behalf.  
[01:02:12] And I think we're doing that pretty well.  
[01:02:14] We even often when we launched DynamoDB, our key values service, which is extremely popular, when we launched it, we launched it with a minimal feature set because we first wanted to figure out how customers actually going to use this.  
[01:02:28] Because customers will always surprise you.  
[01:02:30] They're always using things in a different way than that you think.  
[01:02:33] We really knew they wanted secondary indices, but it turned out that customers really wanted to have individual security controls on columns and rows.  
[01:02:41] I really hadn't thought about that.  
[01:02:43] Yeah, but that way became way more important to them than some of the other features which we thought they were going to use.  
[01:02:49] So you know, have this very tight feedback loop with your customers allows you to build really amazing technologies.  
[01:02:56] You mentioned like small teams.  
[01:02:58] It's easier for them to remain the culture and build the culture.  
[01:03:01] But Amazon AWS is now a giant.  
[01:03:03] You guys have how many people?  
[01:03:05] I'm think only what's publicly known is the number of employees we have at Amazon, which is one point six million.  
[01:03:11] One point six million people.  
[01:03:13] Oh, wow.  
[01:03:14] Yeah, but that includes workers in the fulfillment centers, people that maintain the data centers, things like that.  
[01:03:19] And of course, you know, our buyers and sellers and there's tons of areas, of course, that are not necessarily hardcore tech technology.  
[01:03:27] Although we do put our engineers together with our business people.  
[01:03:31] Yeah, I'm a strong believer in that.  
[01:03:33] One question about the leadership.  
[01:03:35] Can you share one story that maybe maybe Jeff disagreed with you, but you finally convinced him?  
[01:03:40] I don't know.  
[01:03:40] There were many cases where we disagreed.  
[01:03:42] So, but you know, as to computer, so first of all, as a CTO, never go and work for a CEO that has a computer science degree.  
[01:03:50] Yeah, you don't get away with anything.  
[01:03:53] Yeah, so that's one thing, you know, there was there was a bit of a balance there.  
[01:03:56] In the you know there were moments where Jeff had other concerns and other drivers than that I had.  
[01:04:01] For me, hiring engineers at Amazon retail was hard because everybody else in the outside world had the same idea as I had.  
[01:04:09] It's only a bookshop.  
[01:04:10] Yeah.  
[01:04:11] Jeff, however, was concerned that the real big innovations that we were doing would be helping our competitors.  
[01:04:17] And so really publicizing about this technology, which I thought was crucial, yeah, to help us hire more better developers, was sort of in conflict with what Jeff was thinking.  
[01:04:30] That will be solved up on eventually.  
[01:04:32] But I think I'm much more influenced by Jeff in a positive way because the way that he was thinking about business, about customers was radically different than what I had ever thought about.  
[01:04:44] So you often think about technologies being doing new things, yeah, things that nobody else has done before.  
[01:04:51] But one thing that Jeff really taught me is that sometimes you need to look at what never changes for your customer, not thinking but thinking new things for them,  
[01:05:00] but what is always important to your customers.  
[01:05:03] So in retail, that is, can I find my product?  
[01:05:06] How many products are there in the catalog?  
[01:05:08] Yeah, the more products in the catalog, the higher the likelihood that customer can find what they're looking for.  
[01:05:13] Cost.  
[01:05:14] Yeah, nobody's going to say, oh, I love Amazon.  
[01:05:16] I wish they were more expensive.  
[01:05:18] Not going to happen.  
[01:05:19] And convenience, make it easier for customers to get their products, to look for their products, to help them buy those products.  
[01:05:26] Those are things that will never change.  
[01:05:28] Ten years from now, they will be equally important.  
[01:05:31] Any innovation you do over these these the dimensions will forever help your customers.  
[01:05:37] You may still you still innovate, but you do it on things that will always be important for your customers.  
[01:05:43] The same goes in AWS.  
[01:05:45] Lots of innovations behind the scenes when it comes to security, when it comes to performance, when it comes to cost, when it comes to reliability.  
[01:05:53] Lots of innovations we do behind the scenes because those things will be forever important to our customers.  
[01:05:59] Security will be forever important.  
[01:06:02] Any ounce, every dollar we spent on that will forever be be benefiting our customers.  
[01:06:09] They're not necessarily the newest innovations, yeah, but they will be important because even if you when we talk about generative AI, we all talk about what we can do with it.  
[01:06:19] Make sure it's secure.  
[01:06:21] It performs well.  
[01:06:22] You have control over cost.  
[01:06:24] You have control over sustainability.  
[01:06:26] All those things will remain important regardless of what new things you build.  
[01:06:31] Those things we we need to continue to innovate over as well because they will be important for customers forever.  
[01:06:38] So innovation is not always doing the newest surprising thing, but is sometimes looking at what will never change for my customers, and that is clearly a Jeff thing.过去二十多年，  
[01:06:54] Warner Bros参与建设了全球最重要的数字基础设施之一。  
[01:06:58] 但我觉得他身上最特别的地方是他始终对技术之外的世界保持着非常强烈的好奇心。  
[01:07:04] 二零一八年，他开始拍摄了一档叫做Now Go Build的纪录片，亲自走访世界各地那些用技术解决真实问题的创业者。  
[01:07:13] 在菲律宾的一集里，他来到一个曾经遭受火山喷发影响的小镇。  
[01:07:17] 镜头里的Warner没有坐在科技公司的会议室里，而是穿着便装走在街头，身边跟着一群孩子。  
[01:07:23] 他给孩子们买冰淇淋，又坐下来与当地的志愿者聊天，了解他们如何利用开源地图技术，让那些原本没有被完整记录的社区出现在地图上，获得更多救援与公共服务的机会。  
[01:07:36] 在这档纪录片里，他走访的地方从印尼的稻田到日本的养老机构，再到欧洲的艺术家社区。  
[01:07:42] 他似乎很享受去了解那些不太可能登上硅谷科技新闻头条，但是却在一点点改变人们生活的创新。  
[01:07:50] 而这种关注也逐渐体现在他每年发布的技术预测清单里。  
[01:07:54] Warner呢有一个坚持了多年的习惯，每到年底，他都会写下自己对于下一年以及更远未来的技术预测。  
[01:08:01] 但有意思的是，这份清单并不只是AWS的产品路线图，也不只是简单的预测哪项技术会成为下一轮风口。  
[01:08:09] 比如说，二零二四年，他关注AI如何改变软件开发者的工作方式；二零二五年，当整个科技行业都在热议生成式AI的时候，他却把注意力放在了虚假信息、数字成瘾、清洁能源以及年轻一代如何重新定义工作的意义上。  
[01:08:24] 科技媒体TechCrunch当时还特别指出，“AI”这个词在他那一年的书面预测中只出现了三次。  
[01:08:31] 而在面对二零二六年的五项预测中，Warner把孤独和陪伴放在了第一位。  
[01:08:36] 他开始思考AI和机器人能不能帮助老年人减少孤独，技术能不能让教育真正的因人而异，以及未来的工程师为什么反而需要拥有更多艺术创造力和跨学科的能力。  
[01:08:48] 这些话题听起来和一家全球云计算巨头CTO的日常工作相距甚远，但是我想这恰恰体现了Warner非常独特的技术哲学。  
[01:08:57] 他相信技术进步，也愿意拥抱那些令人兴奋的新发明。  
[01:09:01] 但与此同时，他并不认为技术越先进，世界就一定会变得更好。  
[01:09:05] 对他来说，技术的意义最终还是要回到真实的人以及那些值得被解决的问题。  
[01:09:10] 所以在采访最后，我想把话题从AWS、AI芯片和软件工程转向Warner更加个人的一面。  
[01:09:17] 一个经历了二十多年技术革命，依然对未来保持乐观的人，为什么会如此的在意孤独、教育以及人与人之间的链接呢？  
[01:09:27] I do have a question about your prediction list.  
[01:09:30] I really enjoy reading the prediction, and in your recent list, you actually focus more on the human side, the loneliness, the companionship, education, and human connection.  
[01:09:42] Are these elements worried you?  
[01:09:45] Oh, definitely.  
[01:09:46] I have great respect for those organizations, whether it's profit or non-profit, that are solving really hard human problems.  
[01:09:54] I think loneliness is becoming an epidemic.  
[01:09:56] I visited Japan, and and the culture in Japan was that kids take care of their parents.  
[01:10:02] Yeah, and they come live with their kids, and they take care for the rest of their life.  
[01:10:07] Kids no longer want to do that.  
[01:10:09] They want to have a career.  
[01:10:10] They don't want to take care of their parents anymore.  
[01:10:12] And there's a shift happening in society where people.  
[01:10:15] What you want is that people stay independent longer and longer.  
[01:10:19] Can we help with technology there?  
[01:10:21] And it can be just something like medical side of it, or just taking care of people.  
[01:10:28] Can you build a bed that, or something in the bed, that if an elderly people goes to the bathroom in the middle of the night and they don't return within fifteen minutes,  
[01:10:38] you have an alarm go off somewhere.  
[01:10:39] And loneliness, you know, there's great research.  
[01:10:42] So can we?  
[01:10:43] You build inanimate objects?  
[01:10:45] Can we build a fake cat, yeah, that you can stroke, and with generative AI, you can have a conversation with it.  
[01:10:51] There's great research by Kate Darling at MIT that is how we treat inanimate objects as animated, as we give them names, we talk to them.  
[01:11:03] Yeah, we have a whole bunch of teddy bears at home that we continuously talk to.  
[01:11:06] Don't get me started.  
[01:11:08] But you know, for elderly people, you know, it often is that more and more from your family or from your friends pass away, and you become more and more lonely.  
[01:11:18] So these can we actually, we as technologists, can we help there?  
[01:11:22] Yeah, what what what can we do?  
[01:11:24] And and as such, I think you know, it's our task.  
[01:11:29] If I see you know how many bad things has happened around social media, for example, I I don't feel responsible that much because I didn't build social media systems.  
[01:11:41] Blame Zuckerberg.  
[01:11:42] But but I'm not blaming Zuckerberg.  
[01:11:44] But but you know, but you know, I still think that technology hasn't always had a positive impact on society.  
[01:11:52] Yeah, one of the things, for example, that that really worries me is that, you know, I see more and more parents.  
[01:11:58] If the kids were sitting in the back of the car, and they're going like, "Are we there yet?  
[01:12:02] " Yeah.  
[01:12:02] Give the iPads.  
[01:12:03] Yeah.  
[01:12:04] So kids are four years old.  
[01:12:06] They're better at manipulating YouTube than that you are.  
[01:12:09] Yeah.  
[01:12:09] And they're snacking continuously, which means that they are already addicted.  
[01:12:13] Their dopamine hits are getting to come to them over and over and over again.  
[01:12:17] But because of the snacking, which has which actually prepares kids to become addicts later.  
[01:12:23] Maybe not addicts on an internet technology, but maybe it's on drugs or on sex or on food or on anything else.  
[01:12:30] You know, because it's not impacting your dopamine system.  
[01:12:34] There's a second receptor called dopamine two that reduces your willpower.  
[01:12:38] So you will stand at the bus stop.  
[01:12:41] And what you see, and you know the bus is coming in two minutes.  
[01:12:44] What do people do?  
[01:12:44] They pull out their phone.  
[01:12:46] Yeah.  
[01:12:46] As if you can't stand somewhere for two minutes, you just stare at the sky.  
[01:12:50] Be a bit bored, maybe.  
[01:12:52] In the Dutch words, there is a word called "nixon," which means do nothing.  
[01:12:57] Yeah.  
[01:12:58] And if someone asks you, "What are you doing?  
[01:13:00] " and you say "nix" or "do nothing," they won't blame you.  
[01:13:02] They're they're jealous of you.  
[01:13:04] Yeah.  
[01:13:05] Because it allows you to clear your mind.  
[01:13:07] It allows you to be innovative.  
[01:13:09] It allows you to be compassionate.  
[01:13:11] It allows you to think about different things than just what's happening on that screen.  
[01:13:16] But my biggest worry is that the kids are now being exposed to the snacking, and we have will have addictive tendencies later on in life, which may hurt them significantly.  
[01:13:29] And so, yes, I am worried about the impact of technology on society.  
[01:13:32] But I'm also a tech optimist.  
[01:13:35] Yeah.  
[01:13:35] Just like many of the Asian people are, I believe that technology can play a good role in life as well.  
[01:13:41] And solving these hard problems are are important to me.  
[01:13:45] Yeah.  
[01:13:45] And and as such, when I'm writing my predictions, it's also being hopeful for a good future.  
[01:13:51] Yeah, exactly.  
[01:13:52] Thank you so much for your time, Warner.  
[01:13:54] I do have like 20 more questions for you, but unfortunately, we're running out of time.  
[01:13:59] Okay.  
[01:13:59] Really great to you know talk to you over the water here in Hangzhou.  
[01:14:03] Absolutely.  
[01:14:04] Beautiful day.  
[01:14:04] It's a joy.  
[01:14:04] Thank you very much.  
[01:14:05] Thank you so much.  
[01:14:06] 好了，那么以上呢就是我与Warner的对话，非常有意思的一次体验啊！  
[01:14:10] 虽然时间很有限，但是聊得非常开心。  
[01:14:13] 那就像Warner说的，二十年前，云计算改变了整个科技行业。  
[01:14:18] 它让任何一家初创公司都拥有计算能力，这也让Warner成为了云计算时代最重要的技术思想家之一。  
[01:14:26] 而如今AI时代，AWS这样的云巨头已经成为AI革命的基础。  
[01:14:31] 但是呢，Warner给我留下印象最深的那句话是：技术最重要的，永远不是技术本身，而是用技术的人如何用技术去改变世界。  
[01:14:40] 我们也很开心能够成为世界被技术改变的见证者。  
[01:14:44] 好了，那么以上就是本期视频的全部内容了。  
[01:14:47] 你们的留言、点赞和转发是支持我们硅谷幺零幺做好深度科技和商业内容的最佳动力。  
[01:14:52] 我是陈健，那我们就下期再见了，拜。  
