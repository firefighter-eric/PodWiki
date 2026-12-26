# 当我们讨论 Agent Harness 时，我们究竟在讨论什么？ | 深度对谈: Minimax × Hermes Agent

[00:00:00] 哈喽我们也非常开心  
[00:00:01] 请到了三位嘉宾  
[00:00:02] 那目前和我坐在上海直播间的两位嘉宾呢  
[00:00:05] 一位是阿岛啊  
[00:00:07] 阿岛是MiniMax的首席架构师  
[00:00:10] 然后另外一位择因也是MiniMax的研发工程师  
[00:00:13] 对要不二位先给大家打个招呼  
[00:00:15] 好大家好  
[00:00:16] 我是阿岛  
[00:00:17] 我负责MiniMax的研发团队  
[00:00:19] 然后加入MiniMax已经快3年了  
[00:00:21] 然后我们在线上也请到了  
[00:00:22] 我和我们MiniMax有深度合作的Hermes Agent  
[00:00:25] 的产品和策略的负责人  
[00:00:27] 这应该是Hermes Agent  
[00:00:29] 最近这一个月最火的这样一个agent  
[00:00:31] 在中国和大家的首次沟通  
[00:00:34] 大家好  
[00:00:34] 我是择因  
[00:00:35] 我是MiniMax的Agent的研发工程师  
[00:00:37] 我们今天坐在这里  
[00:00:39] 是因为有一个全民的一个叫养虾的热度对吧  
[00:00:42] 但好像这个养虾的热度现在又啊  
[00:00:45] 一夜之间他又下去了  
[00:00:46] 那所以想先请二位从你们的视角来复盘一下  
[00:00:50] 我觉得中国的农历春节  
[00:00:52] 每年都非常的非常有意思  
[00:00:53] 去年火的是deep sec啊  
[00:00:56] 然后呃  
[00:00:57] 春节之后让大家对AI有了一个完全全新认识  
[00:01:00] 之前可能会觉得离我们还很远  
[00:01:02] 我觉得今年也是一样的  
[00:01:03] 其实OpenClaw呢它火起来呃也比较凑巧  
[00:01:07] 在和硅谷的时间大概是从1月份开始哦  
[00:01:09] 我记得是在我们IPO上市的当天啊  
[00:01:11] 我们和peter就有一个这样的一个联系  
[00:01:14] 因为那天也很巧啊  
[00:01:15] 就ANTHROPHIC  
[00:01:16] 他是封禁了这个OpenClaw这个订阅的使用  
[00:01:19] 所以peter他也非常希望能找到一个这样的一个  
[00:01:23] 非常适合龙虾的一个模型  
[00:01:25] 因为大家知道龙虾是非常的呃  
[00:01:27] 小号token  
[00:01:28] 我们其实当时也没有意识到这个项目会那么火  
[00:01:31] 然后接下来他在海外就开始火起来  
[00:01:33] 然后made mini开始啊售罄啊  
[00:01:35] 然后我们也没有想到他在国内会这么火  
[00:01:38] 然后火对对对是的  
[00:01:40] 大概会有几层的原因吧  
[00:01:42] 第一层的原因在呃国外的话  
[00:01:44] 大家其实已经在之前就接触到  
[00:01:46] 比如像Claude Code  
[00:01:47] 比如说像啊这个codex这样一些  
[00:01:50] 包括像coworker这样一些  
[00:01:52] 已经比较好用的这样的一些agent  
[00:01:54] 但在国内之前  
[00:01:55] 可能大家还没有接触到比较好用的agent是  
[00:01:57] 那这里面我觉得还有一个更底层的原因是  
[00:02:00] 因为国内的模型可能在更前一个阶段  
[00:02:02] 它其实没有那么强的这样的一个  
[00:02:04] Agentic的这样的一个能力  
[00:02:05] 而随着包括像MMAXM2.5  
[00:02:08] M2.7这样模型的发布呃  
[00:02:10] 其实国内的模型也具备了这样的一些能力  
[00:02:13] 以及有了一个像OpenClaw这样  
[00:02:15] 能够让大家通过IM就非常容易接入的方式  
[00:02:18] 它实际上让中国的用户完成了一个  
[00:02:21] 接近于从0~1的这样一个体验  
[00:02:23] 被捅破了那层窗户纸  
[00:02:25] 另外一个原因我觉得也是啊志杰这次拿下春晚  
[00:02:29] 对豆包的一个全面的all in的这样的一个投入  
[00:02:32] 所以我觉得是这两件事它结在在一起  
[00:02:35] 让所有人对AI的认知就真正的进入AJ的时代  
[00:02:38] 你们认为是出于什么原因  
[00:02:40] 好像一下子大家就从养虾去聊到了驯马啊  
[00:02:44] 就是关注度从OpenClaw到了这个arm agent  
[00:02:47] 这中间发生了一些什么样的拐点  
[00:02:49] 或者触发的事件  
[00:02:51] 从OpenClaw爆火到逐渐平稳  
[00:02:53] 到最后最近的amazing  
[00:02:55] 也就是那个我们的amiss的火起来吧  
[00:02:58] 大概是花了一个月  
[00:02:59] 在这一个月之内的话  
[00:03:00] 大家基本上都已经体验过了一下呃  
[00:03:02] OpenClaw  
[00:03:03] 但它确实会有些不稳定的特点  
[00:03:04] 它每天四点钟他会刷新一次记忆啊  
[00:03:07] 然后这时候你可能比较好的和他交流过  
[00:03:09] 以后过了一天他就会说哎我们昨天聊了什么  
[00:03:12] 我忘记聊了等等  
[00:03:13] 那其实amiss就是抓住了这些痛点  
[00:03:16] 他在记忆方面做的特别的用功  
[00:03:18] 而且他做的非常有多层次的记忆吧  
[00:03:21] 从这个角度来讲的话  
[00:03:22] 他确实在一定程度上去弥补了OpenClaw的不足  
[00:03:25] 所以说他是有一定火起来的  
[00:03:27] 一些技术上的基础的对  
[00:03:29] 然后与此同时的话  
[00:03:30] 确实大家在使用龙虾的过程中  
[00:03:32] 已经享受到了一定程度上嗯  
[00:03:34] 由AI带来的提效  
[00:03:36] 那如果在这个情况下嗯  
[00:03:37] 我们再去向用户说明  
[00:03:39] 我们有一个更加强大的agent的出现  
[00:03:41] 那其实大家的接受度会更高  
[00:03:43] 所以这应该是一个双向奔赴  
[00:03:45] Hey  
[00:03:45] Tell me  
[00:03:45] Can you hear us  
[00:03:47] Are you ready to go online  
[00:03:50] Okay  
[00:03:51] Give us a hint  
[00:03:51] If you are ready  
[00:03:52] Yes  
[00:03:53] I'm ready  
[00:03:53] Could you tell us uh  
[00:03:55] What is Hermes Agent  
[00:03:57] What's the difference between hermes and OpenClaw  
[00:04:01] Yeah  
[00:04:01] For sure  
[00:04:02] Thank you  
[00:04:02] Guys for having me on  
[00:04:04] Hermes agent is put simply in an open source agent  
[00:04:07] Harness agent  
[00:04:09] Harness is just the framework that an alm uses to operate out in the world  
[00:04:14] Like if the model is the brain  
[00:04:16] Then the agent harness is the hands  
[00:04:18] It handles a bunch of coordination from tool orchestration  
[00:04:22] The orchestration loop um  
[00:04:24] It manages state  
[00:04:25] Handles errors that the lm runs into  
[00:04:27] And it really we're seeing now it  
[00:04:30] It allows the model to be  
[00:04:32] You know maximally useful to users  
[00:04:35] I think to your second point  
[00:04:37] There's a few key things that make Hermes Agent  
[00:04:41] The first one being it  
[00:04:43] It just works really  
[00:04:44] Well  
[00:04:44] It's it's really easy to get up and running with a new portal api  
[00:04:48] You can go from installing the agent to doing a gentic  
[00:04:51] Work in two minutes or less  
[00:04:54] So that's a big piece  
[00:04:55] No frustrations in setup um  
[00:04:58] I think secondly  
[00:05:00] What people really enjoy is the memory component  
[00:05:04] Which is probably the most interesting part um  
[00:05:07] If you've used an agent a bunch  
[00:05:09] You've had the frustrating experience  
[00:05:11] Where you ask it to do something  
[00:05:14] It might do it correctly  
[00:05:15] And then you ask it to do that same thing another time  
[00:05:18] And it doesn't do it correctly  
[00:05:20] Which it makes it really hard to trust  
[00:05:22] The agent to actually go work for you  
[00:05:24] Hermes Agent  
[00:05:25] This memory component allows it to remember this workflow  
[00:05:28] Save it as a skill  
[00:05:29] So that once  
[00:05:30] You've called on it to do something  
[00:05:32] And it knows that  
[00:05:33] That's the right thing to do it  
[00:05:34] Will always be able to reproduce that pathway um  
[00:05:38] And that's just that makes it so much easier to use  
[00:05:41] And so much easier to trust  
[00:05:42] Which also kind of gets into your  
[00:05:44] Into your question of of self evolution  
[00:05:46] The agent continually gets better  
[00:05:48] This knowledge  
[00:05:49] Compression that happens in self evolution is is incredibly valuable  
[00:05:54] Allows  
[00:05:54] More consistency  
[00:05:56] Across different models  
[00:05:57] Especially  
[00:05:58] So if you have eight different models  
[00:06:00] But you're using the same harness  
[00:06:01] And you have the same skills  
[00:06:02] You'll get the same outputs that you want from these models  
[00:06:07] And so it allows you to kind of swap  
[00:06:08] Models for different tasks  
[00:06:10] But still have your core tasks  
[00:06:12] You know be very performant and very trusted  
[00:06:15] Yeah  
[00:06:16] Yeah  
[00:06:16] Thanks to me  
[00:06:17] So before we go deeper  
[00:06:19] Can you tell us a bit about your company  
[00:06:21] The lost research right um  
[00:06:23] How did the team come together on  
[00:06:25] What's the vision behind it  
[00:06:27] Uh especially the Hermes Agent feels like it  
[00:06:30] Came out of nowhere  
[00:06:31] So what was the journey like behind the scene  
[00:06:35] Yeah  
[00:06:36] For sure a great question  
[00:06:37] The origin story of Nous Research is a really unique one  
[00:06:41] It  
[00:06:41] It started in a very organic way with people that one cared  
[00:06:46] Deeply about open source and two loved playing with ai models  
[00:06:50] And they started congregating in this discord channel  
[00:06:53] Called Nous Research  
[00:06:54] That is still the core channel that  
[00:06:56] We use today that was back in in twenty twenty two  
[00:07:00] And we pushed a bunch of you know really high quality research along the way  
[00:07:04] The first efforts were around post training the  
[00:07:08] Lama models when meadow was releasing the lama models  
[00:07:11] They were really  
[00:07:12] The only ones open sourcing models of that quality  
[00:07:15] And and that's where the hermes name comes from these first ching  
[00:07:18] So what was it  
[00:07:19] Yeah  
[00:07:20] These first post trains of lama models were called the Hermes Agent  
[00:07:23] Hermes being the the messenger of the greek gods  
[00:07:26] And this is different than the the Hermes Agent  
[00:07:28] Right these are post trains of lama  
[00:07:31] And they were focused on making models sound more human  
[00:07:35] Right  
[00:07:36] Like not the strictly personal assistant  
[00:07:38] Very you know ai way of speaking more pliability  
[00:07:42] More tax diversity than other models at the time  
[00:07:44] And they were state of the art  
[00:07:45] Post trains in in many categories  
[00:07:47] When that was happening in conjunction with the training hermes  
[00:07:52] Models we worked on yark  
[00:07:54] Which was the algorithmic research that enabled context  
[00:07:58] Length and models to go from four k to one hundred  
[00:08:00] And twenty eight k we published that  
[00:08:03] And it was immediately incorporated in every major model company  
[00:08:06] Going forward that was sort of the birth of  
[00:08:09] What we now call thinking models  
[00:08:11] And then in turn  
[00:08:12] It's become like  
[00:08:13] You know the basis for ogc  
[00:08:15] Models and Nous Research has also spent significant time  
[00:08:21] Doing distributed training research  
[00:08:23] Authored the destroo paper  
[00:08:25] Which was a novel optimizer that allowed us to train  
[00:08:28] Across not colocated gpu  
[00:08:30] Meaning we can aggregate  
[00:08:32] You know disparate compute to amount to  
[00:08:34] Meaningful training grounds  
[00:08:36] Which is you know critical to have the ability to continue to train  
[00:08:41] Open source models  
[00:08:42] But luckily we have a bunch of great companies like minimax  
[00:08:45] And and more that are you know  
[00:08:47] Continuing to kind of push the banner of of open source  
[00:08:50] But yeah  
[00:08:51] That brings us to the Hermes Agent  
[00:08:52] Which also has an interesting origin story  
[00:08:55] I'd call it a very utilitarian birth  
[00:08:59] Um  
[00:09:00] Technia  
[00:09:00] Ahead of post training and cofounder  
[00:09:02] He wanted an assistant to help him manage his  
[00:09:06] You know his daily work his post rains  
[00:09:08] And he built this agent as a tool for that  
[00:09:11] So first and foremost  
[00:09:12] It was just supposed to work for him  
[00:09:14] Um  
[00:09:15] No evils  
[00:09:16] No benchmarks in mind  
[00:09:17] He just wanted something that could help him  
[00:09:19] And i think that right  
[00:09:20] There is in essence like the beauty of Hermes Agent  
[00:09:23] And why it was successful  
[00:09:24] Okay  
[00:09:25] So when was that i mean  
[00:09:27] Is it like a year ago  
[00:09:29] Yeah  
[00:09:29] So he he started working on it about a year ago  
[00:09:32] Um as an assistant really to help him  
[00:09:34] But as an open source lab  
[00:09:36] We you know we naturally wanted to open source it  
[00:09:39] And it  
[00:09:40] And really it gained more  
[00:09:41] Attention than we could have expected  
[00:09:43] And as you guys  
[00:09:44] I'm sure have all seen the the open router chart  
[00:09:47] Went from doing  
[00:09:48] You know two billion tokens a day to  
[00:09:50] Twenty billion tokens a day and a little bit of month  
[00:09:52] And i think yesterday  
[00:09:53] It was almost three hundred billion tokens a day  
[00:09:56] Wow  
[00:09:56] Hu that's huge ge  
[00:09:58] That's unbelievable is there any moment  
[00:10:01] You feel like  
[00:10:02] It's the trigger that erman's agent goes massive  
[00:10:06] They have this moment  
[00:10:07] You know  
[00:10:08] I think that um  
[00:10:10] It's yeah  
[00:10:11] It's a  
[00:10:11] It's a good question  
[00:10:12] It's gotten very big  
[00:10:14] Very quickly right  
[00:10:15] And it's been pretty um  
[00:10:17] I don't want to say surprising  
[00:10:19] But i think um  
[00:10:20] We're definitely very very happy with the growth rate again  
[00:10:23] I don't we didn't have a ton of expectations  
[00:10:25] And how this would be received obviously OpenClaw  
[00:10:27] Had had been really popular  
[00:10:29] But again i think the fact that people are able to get their hands on it  
[00:10:33] And use it really really quickly  
[00:10:35] And really easily is a huge selling point  
[00:10:37] And that people don't want to deal with you  
[00:10:40] Know code bloat  
[00:10:41] And the complications of having to you know  
[00:10:44] Tinker with a bunch of different settings and features and Hermes Agent  
[00:10:47] Comes fondled  
[00:10:48] Where you can just drop it on your computer  
[00:10:50] Or drop it on a vps  
[00:10:51] And be running very quickly  
[00:10:52] So i think it suits really well for wide scale adoption in that sense  
[00:10:57] So do you think your success has a strong connection with OpenClaw  
[00:11:02] Do you think there is i mean relationships  
[00:11:04] Or and only i mean connections between you and OpenClaw  
[00:11:10] Yeah  
[00:11:11] Good question  
[00:11:11] I mean  
[00:11:11] It's it's certainly connected  
[00:11:13] I think  
[00:11:14] There's a confluence of of  
[00:11:16] Factors that have caused this um  
[00:11:19] This sort of you know  
[00:11:20] Blow up in in these agents  
[00:11:22] And i think one minal models have finally gotten to the  
[00:11:25] Level of proficiency that can really be helpful to people  
[00:11:30] This was obviously kicked off  
[00:11:31] You know by the the massive improvement in opus  
[00:11:34] This winner right that sort of like step function  
[00:11:36] Improvement in the quality and performance of opus  
[00:11:40] It opened the door for these agent harnesses to to come in  
[00:11:44] And and allow people to do better things with these models  
[00:11:47] And i think what's cool is that very quickly  
[00:11:50] Open source labs have produced  
[00:11:52] You know comparable models or rapidly approaching the  
[00:11:55] Quality of of opus  
[00:11:57] And it's for the difference between um  
[00:12:00] OpenClaw and hermes  
[00:12:02] You know i touched back on on  
[00:12:03] What i said  
[00:12:04] Earlier that i think we've really optimized for usability  
[00:12:08] And and utilitarian purpose out of Hermes Agent  
[00:12:12] We've kept the the sort of the guide  
[00:12:14] The north star as usability  
[00:12:18] Um as  
[00:12:24] How well is it performing on this email  
[00:12:26] How well is it benching here  
[00:12:28] Really kept a a product focus in mind  
[00:12:31] I think it's really easy in the open source  
[00:12:34] Community  
[00:12:34] Especially when you're trying to manage  
[00:12:37] A product that a whole bunch of people are using  
[00:12:39] And they have different asks  
[00:12:41] Different wants different code updates um  
[00:12:44] And you know hundreds of pr thousands of pr per day  
[00:12:48] I think it's really easy to you know get code below  
[00:12:51] And have that have a negative impact on the quality of the product  
[00:12:54] And i think we've done a really good job of protecting that  
[00:12:58] And keeping Hermes Agent  
[00:13:00] Something that is very easy  
[00:13:01] That is very easy to use  
[00:13:03] And so that coupled in with the memory system that  
[00:13:07] We talked about of the Hermes Agent  
[00:13:08] I think you're two key differentiators  
[00:13:10] Because that memory again  
[00:13:12] Really allows people to trust the model  
[00:13:14] It allows them to not worry about you  
[00:13:16] Know constant mistakes um  
[00:13:18] I think one big differentiator as well  
[00:13:21] Is our brand  
[00:13:22] I think Nous Research has worked  
[00:13:24] Really hard to maintain a very cipher punk aesthetic um  
[00:13:29] And we you know we have incredibly talented designers that  
[00:13:33] Keep everything  
[00:13:34] We do looking beautiful aesthetically pleasing  
[00:13:36] And we spend a lot of time  
[00:13:38] Cultivating a really smart  
[00:13:39] And ethos aligned community  
[00:13:41] Who love trying the things that we release  
[00:13:44] And we we of course  
[00:13:45] Owe that community at a ton of credit in in making  
[00:13:48] Hermes agent successful as well  
[00:13:50] Yeah  
[00:13:51] That's cool  
[00:13:52] And i think there is one another thing  
[00:13:54] Which is cool um  
[00:13:56] It's amains agent story  
[00:13:57] Your relationship with MiniMax team um  
[00:14:01] So can you work us through  
[00:14:02] How did you guys collaborate with each other  
[00:14:05] Yeah  
[00:14:05] For sure um uh  
[00:14:08] We're definitely a a huge fan of the minimax team and  
[00:14:11] Minimum max models  
[00:14:12] Um  
[00:14:13] Hhh their commitment to you  
[00:14:16] Look with the quality of models  
[00:14:17] One um  
[00:14:18] Especially across  
[00:14:19] Many different modalities is is is really impressive um  
[00:14:23] Their commitment to open source is what allows  
[00:14:26] So so products like Hermes Agent to be so cool  
[00:14:29] As well  
[00:14:29] Right  
[00:14:29] You can have a variety of different models  
[00:14:31] That you can swap in and out figure out  
[00:14:33] What your preferences are um  
[00:14:35] And make your Hermes Agents as customized as possible right  
[00:14:39] And we've seen users loving  
[00:14:41] Loving the minimax models  
[00:14:43] We've also been collaborating on  
[00:14:45] You know benchmarks for the Hermes Agent with the manimax team  
[00:14:48] We discussed  
[00:14:49] You know the the technical approaches with minimax on the  
[00:14:52] Best ways to integrate permies into the sort of next generation  
[00:14:57] If you will of a gentic model training right  
[00:14:59] Especially in that self  
[00:15:01] Improvement layer um and working with labs like minimum  
[00:15:04] Ax is mutually beneficial  
[00:15:06] Because it makes models more performance in the agent  
[00:15:08] Harness getting both a better user experience for our end users  
[00:15:12] And also helping you know  
[00:15:14] Helping minimax  
[00:15:15] Showcase  
[00:15:15] You know these are super performance models that that  
[00:15:18] Can help you in in your day to day work  
[00:15:20] And and day to day life  
[00:15:22] But yeah  
[00:15:22] The the relationship started super organic  
[00:15:24] I think leanna  
[00:15:25] You know dmed technium on twitter  
[00:15:29] And you know just said hey  
[00:15:30] Love  
[00:15:30] What you guys are doing  
[00:15:31] And swe getting close  
[00:15:32] Since then we hosted some events in person together  
[00:15:35] And hope to hope to continue to do more of that  
[00:15:38] Yeah  
[00:15:38] We will go uh  
[00:15:40] That's cool um  
[00:15:41] So i also would like to know  
[00:15:43] Which models are Hermes Agent users actually choosing  
[00:15:47] Because we noticed you of all uh  
[00:15:49] The official ex account mentioned that MiniMax m two point seven  
[00:15:53] Is your users most use the model  
[00:15:56] And i think that's a pretty striking data point  
[00:15:59] So besides for that  
[00:16:00] What are you saying in terms of the chinese  
[00:16:02] Open source models  
[00:16:04] Versus  
[00:16:04] Other frontier models and specifically  
[00:16:07] What is it about m two point seven  
[00:16:10] Not working  
[00:16:11] So well inside Hermes Agent  
[00:16:14] Yeah  
[00:16:15] Another great question  
[00:16:15] I think um  
[00:16:17] What's really interesting about hermes  
[00:16:19] Agent users is that seemingly they're very model curious  
[00:16:23] So yeah  
[00:16:24] Um  
[00:16:24] They want to try new models  
[00:16:26] We have over  
[00:16:26] I think ten to twelve different models  
[00:16:28] Getting you know very meaningful token  
[00:16:31] Usage and daily  
[00:16:32] And and like  
[00:16:33] I think you said  
[00:16:34] You know m two seven  
[00:16:35] I think is getting doing twenty five billion  
[00:16:37] Or or more tokens a day on bouter  
[00:16:39] Which is which is awesome people in the news community  
[00:16:42] And the newcomers to the news community  
[00:16:44] Using Hermes Agent  
[00:16:46] Clearly like to experiment  
[00:16:48] They like to tinker  
[00:16:49] They want to figure out  
[00:16:51] Which model fits  
[00:16:53] Their use cases  
[00:16:54] Best um and like  
[00:16:56] Yeah to your point on open source  
[00:16:58] China  
[00:16:58] Clearly holds the lead in open source models  
[00:17:01] Right now um  
[00:17:03] Opus is still right at the at the top of the totem pool overall  
[00:17:07] But i think even that gap is is showing  
[00:17:09] We've never had more  
[00:17:10] Parody between open source and clothes than then  
[00:17:14] We do right now  
[00:17:15] And i think that that gap is going to continue to shrink  
[00:17:19] I think with m two point seven  
[00:17:21] Generally where um  
[00:17:23] We've just had great reports from users on Hermes Agent  
[00:17:27] Uh  
[00:17:27] It's hard to say  
[00:17:29] What all of our users like about it  
[00:17:31] Specifically  
[00:17:31] Because there's so many different users with  
[00:17:33] So many diverse use cases um  
[00:17:36] But clearly a lot of it is being driven towards  
[00:17:38] Minimax models  
[00:17:39] I personally use minimax models  
[00:17:41] A bunch  
[00:17:41] Find them  
[00:17:42] Quite good um  
[00:17:43] And i think that what is cool is the the post training collaborations  
[00:17:47] We're working on with minimax  
[00:17:49] Will will only make performance  
[00:17:51] Performance better both of the minimax models  
[00:17:53] Themselves and then Hermes Agents ability to mode  
[00:17:56] Mesh with those models  
[00:17:59] Yeah  
[00:17:59] Actually  
[00:18:00] We are training me max m three  
[00:18:02] Now  
[00:18:02] And hermes is one of our uh sporting harness  
[00:18:07] And will sure hermes and m three  
[00:18:10] I will uh give uh  
[00:18:12] Our users and developers  
[00:18:14] The better of performance and a surprise  
[00:18:18] Yeah  
[00:18:18] Okay  
[00:18:19] Looking forward to uh m three model  
[00:18:21] Okay  
[00:18:22] So tell me  
[00:18:23] Yeah  
[00:18:24] Yeah  
[00:18:24] I told me  
[00:18:24] I'm not sure if you can say uh  
[00:18:26] Because we are in a live show  
[00:18:28] There are many comments  
[00:18:29] Popping up on our screen  
[00:18:31] So some comments are congratulating on your success  
[00:18:35] But there are also other comments  
[00:18:38] They are wondering about a few days ago  
[00:18:40] A chinese thing called evil map  
[00:18:42] Published a technical report  
[00:18:44] Claiming that Hermes Agent  
[00:18:46] Self evolution architecture  
[00:18:48] Looks nearly identical to their open source project  
[00:18:51] You've over  
[00:18:52] We seem that we pour two  
[00:18:54] What's your response a good question um  
[00:18:58] You know i think i've spent years now  
[00:19:01] In uh ai and in and in crypto  
[00:19:04] And i think there's always tons of people on twitter or whatever social media  
[00:19:08] You  
[00:19:08] You may see saying all  
[00:19:10] Sorts of things  
[00:19:11] Whenever somebody has has success  
[00:19:13] The Hermes Agent reo has been around for a very long time  
[00:19:16] Um over a year or around a year now  
[00:19:19] Technim has been using it for a very long time  
[00:19:22] He hadn't even heard of evo map  
[00:19:25] And until those tweets came out  
[00:19:27] I think that the nice thing about research is that it has a long track  
[00:19:30] Record of you know producing state of the art research and in ai  
[00:19:35] And those that have have followed us um  
[00:19:38] We're taking the time to get to know us  
[00:19:40] Like the MiniMax team for example  
[00:19:42] You know we're deeply ideologically driven team  
[00:19:45] Right and have and have no interest in really doing anything  
[00:19:48] Other than championing opens  
[00:19:50] First  
[00:19:51] Say aye  
[00:19:51] Certainly aren't copying repos and  
[00:19:53] Trying to claim them for ourselves  
[00:19:55] So um  
[00:19:56] Yeah  
[00:19:56] I think that should address those claims  
[00:19:58] Okay  
[00:20:00] So thanks for the response to me um  
[00:20:03] Yeah  
[00:20:03] Do you have any questions for us  
[00:20:05] I'd love a sneak preview on on  
[00:20:07] What the expectations for m three  
[00:20:09] Are ready on  
[00:20:11] And would love to hear  
[00:20:12] Yeah  
[00:20:13] How you guys are thinking about thinking about that release  
[00:20:16] And what um  
[00:20:17] What sort of the next step is to take minim x models to the next level  
[00:20:21] Ah  
[00:20:21] Okay  
[00:20:22] Uh first of all uh m m swescale up  
[00:20:25] Yeah  
[00:20:26] Uh that's for sure uh  
[00:20:28] And so we will get a larger and marter uh more  
[00:20:33] Intelligent a model  
[00:20:35] Especially on coding  
[00:20:37] And uh the general working um scenarios  
[00:20:43] We we push it did a sa model in all the ijtic scenarios  
[00:20:50] It will be a native models  
[00:20:52] So uh it was support video and image input uh  
[00:20:58] Uh naturally  
[00:20:59] And so it will unlock a lot of scenarios  
[00:21:03] And uh user demands  
[00:21:06] Uh  
[00:21:06] I think in both coding and uh routine uh works  
[00:21:12] Our goal is that all people can do the uh creativity jobs  
[00:21:17] and all the啊repeated u uh jobs  
[00:21:22] Uh can leave to agents  
[00:21:23] So the productive tests will be languages  
[00:21:28] And we could all do uh  
[00:21:30] We love thing  
[00:21:31] Yeah  
[00:21:32] That's great  
[00:21:33] So when will the m three model published  
[00:21:36] Well uh  
[00:21:37] It won't be far  
[00:21:38] But i can't talk now  
[00:21:39] Seeking forward to it  
[00:21:40] But i think we uh  
[00:21:42] What i can tell more is  
[00:21:44] We'll get larger and larger and more and more intelligence model  
[00:21:49] But affordable and accessible uh model uh for everyone  
[00:21:54] Our goal is that everybody intelligence with everyone  
[00:21:58] So everyone could afford uh  
[00:22:00] Seven day and twenty four hours agent  
[00:22:04] Tic a model and agent uh with their life and job  
[00:22:09] And i think that's what also Hermes Agent and north research  
[00:22:14] I want uh deliver for uh the world  
[00:22:18] Yeah  
[00:22:19] Thanks to me  
[00:22:20] Thanks for joining us  
[00:22:22] Yeah  
[00:22:23] Thank you  
[00:22:23] Guys so much for having me  
[00:22:24] Looking forward to more collaborations in the future  
[00:22:27] Okay  
[00:22:27] Bye  
[00:22:28] Bye  
[00:22:28] Thank you  
[00:22:29] Take care bye  
[00:22:30] Yeah  
[00:22:31] OK好  
[00:22:32] 那我们回到我们的这个中文世界哈  
[00:22:34] 我们来继续我们的这个直播的内容  
[00:22:36] 首先想请问一下这个二位  
[00:22:39] 再给我们介绍一下  
[00:22:40] 我们今天一直在说这个harness harness对吧  
[00:22:42] 那当我们说到harness的时候  
[00:22:44] 我们到底在说什么  
[00:22:45] 在我看来的话  
[00:22:46] 它其实就是一个你去约束agent的  
[00:22:49] 但是又给他一定自由  
[00:22:51] 就能够完整的交付给你一些成果  
[00:22:53] 最早提出来的时候呃  
[00:22:55] 就可以关注OpenAI他们官网的一篇文章  
[00:22:58] 在那里的话  
[00:22:59] 他正式宣布了有Harness这样一种agent的应用方式  
[00:23:03] 然后从呃偏技术的角度来讲的话  
[00:23:05] 它可能分为六层  
[00:23:06] 但是呃我们可以先不聊的  
[00:23:08] 那么技术一点  
[00:23:09] 你就假设一下你有一个同事  
[00:23:11] 然后他呢嗯全都听你的  
[00:23:13] 但是你得和他先约定好他能干什么  
[00:23:15] 你能干什么对吧  
[00:23:17] 他有些事情不能帮你做  
[00:23:18] 但是有些事情的话  
[00:23:19] 你就完全可以放任他去做对吧  
[00:23:21] 当你约定好这些  
[00:23:22] 并且给他配置好一些呃  
[00:23:24] 比如说它的模型是什么  
[00:23:25] 它有什么工具等等  
[00:23:27] 给他一定的能力  
[00:23:29] 就像是你给一个同事给他一台笔记本  
[00:23:31] 然后又给他一个电话  
[00:23:32] 他能打电话给他邮箱账号  
[00:23:33] 他能发邮箱一样呃  
[00:23:35] 给他一定能力之后的话  
[00:23:36] 他就可以开始干活了  
[00:23:38] 当然在这里一个同事干活  
[00:23:39] 你肯定不放心  
[00:23:40] 就像是一个Agent的干活  
[00:23:41] 你不放心一样  
[00:23:42] 这时候你可以去引入多位同事  
[00:23:44] 他们能够形成一个嗯互相监督  
[00:23:47] 并且完成任务并最终交付的这样一整套过程  
[00:23:50] 呃  
[00:23:50] 但是我可能现在说的比较像工作  
[00:23:53] 生产中的场景啊  
[00:23:54] 就是呃以人的方式去形容这agent  
[00:23:56] 但是落到技术上来说  
[00:23:58] 其实你就是需要去给予agent  
[00:24:00] 大量的工具环境和自由度  
[00:24:03] 并且要给予他们约束  
[00:24:05] 以及要给他们一些互相对抗性的目标  
[00:24:08] 比如说某个agent它的作用就是去阐述某个内容  
[00:24:11] 但另一个agent如果他想把工作停下来  
[00:24:14] 那么你就得去审查出  
[00:24:16] 这个工作内容中的问题等等  
[00:24:18] 通过这种多个agent的组合  
[00:24:20] 就像是我们同事之间互相合作的这种方式  
[00:24:23] 让他们能够产出一个单个agent的  
[00:24:26] 完全无法产出的一个更加高质量的结果  
[00:24:28] 并且你其实在此期间  
[00:24:31] 完全不需要去做更多的介入吧  
[00:24:33] 这其实就是一个嗯Harness这样一个概念  
[00:24:36] 当然这个概念我觉得他在这个时机能够出现  
[00:24:39] 其实也是有一定的嗯物理条件的  
[00:24:42] 首先我们的模型都变得更加聪明了  
[00:24:44] 大家的那个模型都有一定的Agentic能力了  
[00:24:47] 并且在此基础之上的话  
[00:24:48] 大家也愿意的去把更多的能力  
[00:24:51] 包括像是操作邮箱  
[00:24:53] 或者是嗯操作你的服务的发布等等给他分享了  
[00:24:57] 然后Harness就自然而然的诞生了  
[00:25:00] 我可以补充一个视角  
[00:25:01] 好的  
[00:25:01] 就其实我觉得哈尼斯这个词是open i  
[00:25:04] 可能通过那篇文章它来去定义出来  
[00:25:07] 但在那段时间其实他已经很火了  
[00:25:09] 但我觉得这层窗户纸  
[00:25:10] 他可能是通过那篇文章来去捅破的  
[00:25:12] 就大家形成了一个共识  
[00:25:14] 我们用什么词来形容我们在做的一切  
[00:25:17] 实际上大家的实践已经在那之前了  
[00:25:19] 比如说大概在去年90月份的时候  
[00:25:22] 包括我们在内部讨论的时候  
[00:25:23] 我自己的呃工作流中  
[00:25:25] 我实际上已经不怎么用IDE  
[00:25:27] 然后我可能同时并发五六个agent的  
[00:25:29] 甚至呃这只是在我本地可能在云端有十个Agent  
[00:25:33] 在send boss上在为我工作  
[00:25:36] 然后他们都是在GITHUB上尝试我不同的分支和想法  
[00:25:39] 那这时候我会发现我成为一个极大的瓶颈  
[00:25:42] 自己人类成为瓶颈  
[00:25:44] Yes  
[00:25:44] 就是人类成为瓶颈  
[00:25:45] 其实那时候已经不是agent的成为瓶颈了啊  
[00:25:48] 因为我需要不断的在这些上下文中切换  
[00:25:50] 然后给他们输入  
[00:25:51] 所以这是我们想的一个东西  
[00:25:52] 就是说怎么样让它能自己更自动化  
[00:25:55] 因为人类包括你看那个OpenAI呃  
[00:25:58] 他们的那个Harness那篇文章  
[00:26:00] 作者最近到播客里面来分享  
[00:26:02] 他们也说到他们的感受也是很类似  
[00:26:04] 所以我觉得这些东西都是非常的相通的  
[00:26:07] 就大家都在那个时刻感觉到了这一点  
[00:26:09] 所以我们在想的就是说  
[00:26:11] OK怎么样解决这个瓶颈对吧  
[00:26:13] 因为我们做技术的人总想去做优化  
[00:26:15] 那解决这个瓶颈  
[00:26:16] 最重要的办法就是说  
[00:26:17] 让那些原来需要人来去确认的事情  
[00:26:20] 比如说他要去获得这个呃  
[00:26:22] 程序到底能不能部署在生产环境上运行  
[00:26:25] 到底它的结果是否正确  
[00:26:26] 然后他比如说呃他去呃真实的去做测试啊  
[00:26:30] 比如说他能够去开IP test  
[00:26:32] 本质上就是说他能够获得真实的反馈啊  
[00:26:35] 然后并且通过这个反馈的这个链路  
[00:26:38] 他能够越来越知道在他这个过程中怎么做  
[00:26:40] 他可能是沉淀为skill  
[00:26:42] 可能是沉淀为一个COI  
[00:26:44] 可能是沉淀为一个hooks  
[00:26:45] 我不知道大家看过有没有  
[00:26:47] 我那个年代的东西叫高达WO  
[00:26:49] 然后它的特点就是说他的那个engine引擎  
[00:26:52] 非常的强大  
[00:26:53] 那我们其实需要去造一个呃高达那样的机甲  
[00:26:57] 然后怎么让这个引擎的能力最大的发挥出来啊  
[00:27:00] 所以我认为Harness就是那样一个东西  
[00:27:01] 所以他们为什么把它叫婉拒  
[00:27:02] 就是你有一匹很厉害的烈马  
[00:27:05] 但怎么样让他最能够发挥出来  
[00:27:07] 就是维构造玩具对对的那样的一个过程  
[00:27:11] 很有意思  
[00:27:12] 我们刚才也提到这个MULTIAGENT  
[00:27:14] 就多个agent的协作的这个事情  
[00:27:17] 呃  
[00:27:17] 要不要给大家再多讲一讲  
[00:27:18] 这个多A建写作的这个概念哦  
[00:27:22] 就是因为我理解这里面其实有一些争议  
[00:27:23] 就有人会认为  
[00:27:24] 比如说今天模型的智能是非常高的对吧  
[00:27:27] 那其实一个单一模型是可以完成非常多工作的  
[00:27:30] 那你为什么非得要去搞一个agent team出来  
[00:27:32] 你说他是产品经理  
[00:27:33] 他是工程师  
[00:27:34] 这好像反而是限制了模型的发挥  
[00:27:37] 但是也有另外一些人士啊不这么看  
[00:27:39] 那你们怎么看  
[00:27:40] 就我们说到mi agent的时候  
[00:27:42] 目前的最佳时间是什么  
[00:27:44] 嗯了解  
[00:27:45] 然后先回答柯基老师的第一个问题吧  
[00:27:47] 就是呃为什么有mt agent  
[00:27:49] 确实有一些过去的论文里面提到过  
[00:27:52] 可能是单个agent  
[00:27:53] 它的效果可能会更加好  
[00:27:55] 但实际上随着我们模型的上下文空间  
[00:27:58] 也就是说它能够对话的轮次的长度的增加  
[00:28:01] 你会发现你和模型对话的过程中  
[00:28:03] 其实你产出的信息量是较少的  
[00:28:05] 而模型产出的信息量是较多的  
[00:28:07] 那我们可以做一个思想实验  
[00:28:09] 假设有两个模型  
[00:28:10] 它们之间能够以更加高效的秒回的效率  
[00:28:14] 去交换信息  
[00:28:15] 并且一般模型给你发的消息是一个小作文对吧  
[00:28:18] 那么我给模型亏的可能就两个字  
[00:28:20] 批准接着干  
[00:28:21] 加油人呢对吧  
[00:28:23] 但是呢如果让两个模型它们之间互相交流  
[00:28:26] 他们的信息量是极大的对吧  
[00:28:27] 那在这种极高密度的信息的交换的情况下对吧  
[00:28:31] 它整体的这个效率就会比人和一个agent的进行  
[00:28:35] 交互要有更高的效率  
[00:28:36] 这是在效率方面单个Agent它的局限性吧  
[00:28:39] 就拿最近一些例子上来说  
[00:28:41] ANTHROPIC在今天的那个凌晨吧  
[00:28:44] 他发布了OPPO4.7这款模型  
[00:28:46] 在模型里其实它有什么卖点呢  
[00:28:48] 嗯其实真要说的话  
[00:28:50] 呃大家网上已经在吐槽了  
[00:28:51] 那我也嗯我也不去吐槽他了对吧  
[00:28:54] 我们只是去揣测他这个公司  
[00:28:56] 他为什么要在某些方面宣发  
[00:28:57] 我说几个点啊  
[00:28:58] 比如说呃它增加一个叫x hi的一个effort  
[00:29:02] 他的意思就是说推荐用户在这个思考成本之下  
[00:29:06] 思考成本就是指模型得思考  
[00:29:07] 多仔细才能回答你的问题  
[00:29:09] 一般模型发布应该是个很震撼的事情  
[00:29:11] 但他就是说我们推荐用户去使用这样子  
[00:29:14] 一种思考成本去进行使用  
[00:29:16] 那其实带来的另一个问题是  
[00:29:17] 如果你的对话  
[00:29:19] 就单个agent的之间  
[00:29:21] 你一直使用它  
[00:29:21] 即使最强的模型  
[00:29:23] 你一直使用它的时候  
[00:29:24] 它也会产生降智的行为  
[00:29:25] 嗯而且这已经是一个可以被论证的事情  
[00:29:27] 就是当你的上下文空间  
[00:29:30] 也就是你和他对话的那个文本的数量  
[00:29:33] 超过了50%以后  
[00:29:34] 其实它的智能水平的下降是呃指数级下降的  
[00:29:38] 也就是说在单个agent里  
[00:29:40] 你永远没办法和他一直聊下去啊  
[00:29:43] 这是单个Agent的的上限的问题  
[00:29:45] 上下文带来的限制  
[00:29:47] 上下文带来的限制对  
[00:29:48] 然后以及一个信息传播的效率有两个问题吧  
[00:29:51] 对我来补一个观点啊  
[00:29:53] 其实最近呃几天有一篇论文出来  
[00:29:56] 就说他去研究了非常长城的这些任务  
[00:29:59] 那Agent或者模型在什么情况下会出错呢  
[00:30:02] 他们发现如果他做对了  
[00:30:04] 他那个对的路线一直进行下去  
[00:30:05] 但他只要在某一个地方可能偏了  
[00:30:07] 很容易他就会越来越偏对  
[00:30:10] 那他其实我觉得和人也是类似的  
[00:30:12] 有时候我们去做一件事情的时候  
[00:30:14] 是有可能钻牛角尖的  
[00:30:15] 可能我已经花了很多的努力了  
[00:30:17] 可能我一直在那做对吧  
[00:30:18] 然后等到我可能休息一下  
[00:30:20] 我想换一换脑子的时候  
[00:30:21] 我才想到哦  
[00:30:22] 其实不对  
[00:30:22] 我应该从另外一个角度去做对  
[00:30:24] 至少在我们自己的实践中  
[00:30:26] 我们会让两个Agent头来去做cross check  
[00:30:28] 我觉得他somehow跟真实的和世界的数据  
[00:30:32] 包括跟后训练都有关系啊  
[00:30:34] 就他的数据分布上来说  
[00:30:36] 他看到大部分数据  
[00:30:37] 都是按照一个线性轨迹去执行过去的  
[00:30:40] 他比较少看到的是说反复的去验证和思考的对  
[00:30:44] 当然这个可能在强L后会有改善对  
[00:30:47] 但是如果你设置两个agent的话  
[00:30:48] 那他可以没有之前的新字符餐  
[00:30:50] 换一个角度重新  
[00:30:52] 相当于你有两倍的这个预算  
[00:30:54] 而且是全新的上海文去思考  
[00:30:55] 往往能达到一个更高的质量  
[00:30:57] 唉这也很有意思  
[00:30:58] 就好像你在钻牛角尖的时候  
[00:31:00] 如果旁边有一个人过来泼一盆冷水对吧  
[00:31:02] 让你清醒一下  
[00:31:03] 对或者你去睡一觉  
[00:31:04] 去做点别的事情对哎  
[00:31:07] 这也是我们要用MTAGENT的一个这个角度嗯  
[00:31:10] 就我自己有一个小问题  
[00:31:13] 就是会不会大家都在聊到他的时候  
[00:31:16] 都在讲这个就是所谓的自我净化对吧  
[00:31:18] Self information  
[00:31:19] 但是有趣的是  
[00:31:21] 我在想说  
[00:31:21] 其实我们今天刷抖音也是越刷算法越准  
[00:31:24] 但是我们好像也并没有说什么抖音会自我净化  
[00:31:28] 但是今天为什么在这个M4Agent  
[00:31:30] 或者在整个这个Agent的领域就自我进化  
[00:31:33] 就被大家认为是一个那么厉害的词儿呢  
[00:31:36] 这背后有哪些相同  
[00:31:37] 又有哪些不同呢  
[00:31:38] 我先说一个观点啊  
[00:31:40] 呃其实还是延续我刚才那个观点  
[00:31:42] 就是呃你会发现在这个迭代的过程中  
[00:31:45] 人开始成为瓶颈  
[00:31:47] 而且人的数量越多  
[00:31:48] 他的组织效率就是指数级的下降的  
[00:31:51] 我经历过非常多的组织都是这样的  
[00:31:52] 然后做大模型这样的一个可能你一次训练呃  
[00:31:56] 是数以亿计这样的成本  
[00:31:59] 甚至数以亿计美元这样的成本的事情的时候  
[00:32:01] 你需要保持非常高的人才密度和呃  
[00:32:05] 非常精干的组织  
[00:32:06] 才能把这件事情做好  
[00:32:07] 那大家想到的一个最有效的就是那怎么scale up  
[00:32:11] 就怎么scare呢  
[00:32:12] 那最有效的方法就是减少人的参与  
[00:32:15] 更多的让agent的让AI来去做嗯  
[00:32:18] 那其实你就会发现在这个过程中  
[00:32:20] 实际上大家会发现很多模型  
[00:32:23] 它的生命周期可能就是几个月对吧  
[00:32:25] 然后我们就会推出下一版  
[00:32:26] 但是没有之前那些模型可以吗  
[00:32:30] 其实是不可以的  
[00:32:32] 因为后面的模型都是依靠前面的模型来  
[00:32:34] 训练出来的  
[00:32:35] 前面的模型都在这些训练过程中  
[00:32:37] 无论是帮助去清洗预训练的数据  
[00:32:40] 去寻找适合的数据  
[00:32:41] 去构造数据  
[00:32:42] 去构造相应的啊L的环境  
[00:32:45] 比如说在我们的M2.7的训练中啊  
[00:32:48] 在我们的L6pipeline里面  
[00:32:49] 他已经是可能七十八十%以上的工作  
[00:32:52] 已经是由模型加一建的自己来去完成的  
[00:32:55] 因为人类工程师他只有7×24个小时对吧  
[00:32:58] 那我们还要休息  
[00:32:59] 我们还要做很多别的事情  
[00:33:01] 那现在剩下的30%就是还要有人去做的  
[00:33:03] 他更多的是说第一人的那个判断和taste  
[00:33:07] 是非常重要的  
[00:33:08] 就是那个判断他不再需要去做  
[00:33:10] 说OK是我的某个实验中的  
[00:33:13] 某一个具体的specific的过程出了问题嘛  
[00:33:16] 因为这些Agent都能帮他查出来啊  
[00:33:18] 他只需要去看到这些汇总的  
[00:33:20] 比如说实验的结果啊  
[00:33:22] 然后呃和他原来预期的方向有哪里不符  
[00:33:25] 那Agent呢呃这时候给出他一些建议  
[00:33:28] 那这时候他其实是一个讨论的这样的一个过程  
[00:33:30] 那么最后其实是人的品味和创造力  
[00:33:33] 来去指引那个方向  
[00:33:35] 所以我们最终往这个方向去走对  
[00:33:37] 所以他确实就像很像哈尼斯那种  
[00:33:39] 驾驭的这样一种感觉  
[00:33:40] 那总结来说就是第一个在这样的高复杂度  
[00:33:44] 高密度的事情上  
[00:33:45] 如果要想要scale up  
[00:33:46] 就必须是AI在其中是占据非常大的  
[00:33:49] 比人就是只是驾驭  
[00:33:51] 否则这个效率就会很低  
[00:33:52] 我们就做不出就是最有生产力最好的东西  
[00:33:55] 然后自然那就会发生  
[00:33:57] 我们刚才说的就是自进化这件事情  
[00:33:59] 因为它就是一个只包含了这样的一个关系了  
[00:34:02] 嗯对是不是  
[00:34:04] 也是  
[00:34:04] 因为今天这个比如说阿j tic能力变强之后  
[00:34:07] 一个A线的可以跑的时间越来越长  
[00:34:09] 这也给他的自建化提供了一个基础  
[00:34:12] 因为在过去他跑不了那么久的话  
[00:34:14] 也无从谈起自进化  
[00:34:15] 对好是的  
[00:34:16] 就是我觉得除了酒以外  
[00:34:18] 它更重要的是reliable  
[00:34:19] 就是它能解决足够复杂的问题  
[00:34:21] 对能足够长城  
[00:34:23] 嗯但其实还有另一个点在于说呃冷启动的问题  
[00:34:27] 当你和一个agent的见面第一天的时候  
[00:34:29] 他可能完全不了解你  
[00:34:31] 在这个过程中  
[00:34:32] 你们要去互相的交换信息  
[00:34:34] 交换文件  
[00:34:35] 交换数据  
[00:34:36] 甚至于有一些呃不管是内容上面的  
[00:34:38] 不管你输出的很多  
[00:34:40] 把一堆文件砸给他也好  
[00:34:41] 也要去把你的脾气  
[00:34:43] 你的反馈  
[00:34:43] 你的习惯等等反馈给他啊  
[00:34:45] 这样子一个深度磨合的过程中呢  
[00:34:47] 其实人们就会有这样一个诉求  
[00:34:49] 就是说你是否能够自己变得聪明一点  
[00:34:52] 变得更加了解我一点  
[00:34:53] 呃其实在养虾的过程中  
[00:34:55] 就已经有一点这些苗头了  
[00:34:56] 就是呃用户们确实会对虾这样一个agent产生感情  
[00:35:01] 有可能啊有一天这个小龙虾出bug  
[00:35:03] 他会心里有些小落寞  
[00:35:05] 那这时候呢就是EMIES  
[00:35:07] 他提出一种自我进化的概念  
[00:35:08] 其实更加引出了一个说  
[00:35:10] 我能够在呃和你对话中越来越了解你  
[00:35:13] 同时的话呢我也能够去给你创造一些小惊喜  
[00:35:16] 对就是呃我不和你对话的时候  
[00:35:18] 或者我就是在一些工作的复盘中嗯  
[00:35:20] 我就能够领悟出一些更加嗯高层次的东西吧  
[00:35:24] 我觉得这是普通用户在使用的时候的一个  
[00:35:27] 比较大的亮点  
[00:35:28] 对对  
[00:35:28] 我觉得这个确实很有趣  
[00:35:29] 就是我们之前用AI工具  
[00:35:32] 不管是就是一个chat bot还是一个Agent的产品  
[00:35:35] 对吧  
[00:35:35] 如果他做不好  
[00:35:36] 我们第一反应都是出bug了对吧  
[00:35:38] 这个爆bug  
[00:35:39] 但是当养小龙虾的时候宕机了  
[00:35:42] 或者他挂了  
[00:35:42] 或者他一个任务完不成  
[00:35:44] 我们只会觉得他挺蠢萌的  
[00:35:46] 甚至有时候会觉得哎是我好像没把它训好  
[00:35:49] 我要去网上学一下  
[00:35:50] 别人再怎么训他的虾呃  
[00:35:52] 这是一个很有趣的  
[00:35:53] 就是个关系的扭转  
[00:35:55] 就是你原来好像是一个工具的使用者的吧  
[00:35:58] 人事就是最正确的  
[00:36:01] 但现在这个大家不自觉的就把这个关系扭转了  
[00:36:04] 好像我变成了一个只是在帮助他的  
[00:36:07] 辅佐他的一个人  
[00:36:08] 他没做好  
[00:36:09] 有可能是我没辅佐好  
[00:36:10] 或者我没有一开始给他set up好  
[00:36:12] 我觉得这就是人类对AI的信心  
[00:36:15] 嗯的改变在不断增强  
[00:36:17] 对是的  
[00:36:18] 这其实是那个基点嗯  
[00:36:19] 就是AI能力的那个基点  
[00:36:21] 就当人给他信任发生了变化之后  
[00:36:24] 会交给他的任务不同  
[00:36:25] 而且人类社会以及人类的工作方式  
[00:36:28] 会围绕着改变  
[00:36:29] 而不是尝试去改变它  
[00:36:31] 你看OpenAI最近他们的那个呃  
[00:36:34] 也是他们做Harness那个人出来说  
[00:36:36] 包括像那个ATHEOPHIC啊  
[00:36:40] 像BIS就克拉克尔之父  
[00:36:42] 他们出来说  
[00:36:42] 他们觉得不要去觉得模型做不到啊  
[00:36:47] 而是要想模型能够做到  
[00:36:48] 我应该如何让它做到啊  
[00:36:51] 我觉得这是那个极点  
[00:36:52] 这是一个很大的观念的转变  
[00:36:54] 甚至认为它是一个基点  
[00:36:55] 对我觉得它不仅是观念的转变  
[00:36:57] 它会导致我们的工作方式会变成  
[00:37:00] 从原来以人类为中心  
[00:37:02] AI来适应人类  
[00:37:03] 变成AI已经足够的强大  
[00:37:05] 就像有了电  
[00:37:06] 有了蒸汽机一样  
[00:37:07] 人类围绕它重新去构建你的生产方式  
[00:37:11] 你的工作流  
[00:37:12] 是的对嗯  
[00:37:13] 就是想起最近看到一个故事  
[00:37:15] 说以前工厂不是修在河边的  
[00:37:17] 是因为有了电对吧  
[00:37:18] 工厂才搬到河边  
[00:37:19] 因为要水利发电嘛  
[00:37:20] 最近在B站上火起来一个up主叫花书  
[00:37:23] 然后花叔自己做了一套蒸馏的agent  
[00:37:26] 他把比如说这个乔布斯  
[00:37:27] 把elon musk真流成了skill  
[00:37:30] 然后你就可以去安装这个skill来和他对话啊  
[00:37:33] 然后其实这样的这个项目不止这个花书  
[00:37:36] 我觉得在其实全网也有很多嗯  
[00:37:39] 我想听听你们怎么看  
[00:37:41] 就是这里面有哪些是真价值  
[00:37:44] 又有哪些  
[00:37:44] 其实只是大家出于对AI的幻想  
[00:37:47] 而产生的一些这个热点哦  
[00:37:49] 好的其实大家嗯包括蒸馏同事啊  
[00:37:52] 或者蒸馏一些名人能火  
[00:37:54] 其实我觉得嗯反映了大家一个诉求吧  
[00:37:57] 就是大家希望和更聪明的人聊天  
[00:37:59] 我觉得这是一个非常自然而然的诉求  
[00:38:01] 你不能就他不管在哪个时间点  
[00:38:03] 他都会随着智能的发展而出现啊  
[00:38:06] 对然后在此基础之上的话  
[00:38:08] 他用了一个比较有爆点的词汇叫蒸馏  
[00:38:10] 是啊对  
[00:38:11] 但实际人肯定不能蒸馏  
[00:38:13] 不管是活着的人  
[00:38:14] 熟悉的人  
[00:38:14] 死的人都不能蒸馏他  
[00:38:16] 其实就是一个传递信息的过程  
[00:38:18] 对我把把乔布斯信息  
[00:38:19] 我把巴菲特这种股神的信息  
[00:38:21] 以及我把我同事的信息等等给到模型  
[00:38:25] 然后给到agent  
[00:38:26] 它以一种自己使用上来比较舒服的方式  
[00:38:29] 也就是skill呃  
[00:38:30] 保存下来了  
[00:38:31] 需要的时候就把他拉起来等等  
[00:38:33] 通过这种方式的话  
[00:38:34] 其实就能够让我们去和自己想要呃聊天  
[00:38:39] 并且70人  
[00:38:39] 24小时聊天的人去沟通一些思想等等  
[00:38:42] 我觉得这其实极大的释放了我们的表达欲啊  
[00:38:45] 对然后曾经有一位就我关注的博主说过啊  
[00:38:49] 他说2026年可能大家尽量多和AI聊天  
[00:38:52] 那你如果以自己的认知去和AI聊天  
[00:38:55] 其实你可能只能达到他的额上限  
[00:38:58] 确实是比较低的  
[00:38:59] 然后但是呢如果说有一些现存的一些文件  
[00:39:02] 帮你整理好了  
[00:39:02] 就像你去读一本书一样对吧  
[00:39:04] 他其实是在你的认知之外的  
[00:39:06] 那就像是读书一样的  
[00:39:08] 去和一个被蒸馏过的人去沟通  
[00:39:11] 对他其实就像读书一样  
[00:39:13] 自然而然  
[00:39:13] 而且它会让我们嗯能够提升我们的认知吧  
[00:39:16] 而且也缓解了一些呃  
[00:39:18] 我相信大家都会有的对AI的一些formal的感觉  
[00:39:21] 对foo就是指感觉我落伍了  
[00:39:23] 感觉啊  
[00:39:23] 现在有一种最简单的方式  
[00:39:25] 你打开这skill聊天就行了  
[00:39:26] 我说包容我恰恰相反  
[00:39:28] 我觉得我就是在被AI蒸馏  
[00:39:29] 或者说我或者说我觉得今天模型训练  
[00:39:32] 包括ANTHROPIC在内在做的事情  
[00:39:35] 就是在蒸馏人类呃  
[00:39:36] 如果大家有去关注一些  
[00:39:38] 就是ANTHROPIC或者是OAI  
[00:39:40] 他们就是那个雇佣的这些数据公司呃  
[00:39:44] 比如像素手机AI  
[00:39:45] 他们的营收额都非常高  
[00:39:46] 因为这些大模型公司  
[00:39:48] 包括ANTHROPIC和OAI  
[00:39:49] 真的花了非常多的钱在这些事情上  
[00:39:51] 那他不仅是coding  
[00:39:53] 他是各行各业的所有人  
[00:39:54] 那他的过程可能是让你去提出一个问题  
[00:39:57] 是当前AI无法回答的  
[00:40:00] 并且教会给他啊  
[00:40:01] 一旦你提出不了之后  
[00:40:02] 可能你对这一个就是训练过程就没有什么作用  
[00:40:06] 对榨干对对  
[00:40:08] 包括比如说我在构建我的honeys的过程  
[00:40:10] 我感觉我就在蒸馏我自己对吧  
[00:40:11] 就我平常是怎么工作的  
[00:40:13] 我把它变成skill  
[00:40:14] 变成一些程序  
[00:40:15] 然后让他能够去操作  
[00:40:17] 然后我就可以扔给他  
[00:40:19] 以后我就喝咖啡了  
[00:40:20] 这是不是一种对我自己的蒸馏呢  
[00:40:21] 而且我个人观点啊  
[00:40:23] 我至少我自己觉得模型其实呃  
[00:40:26] 至少我还没有看到那种创造力  
[00:40:28] 我觉得他其实都是从人类的知识里面  
[00:40:31] 蒸馏而来的  
[00:40:31] 那为什么我们还要做这件事情呢  
[00:40:33] 呃实际上我觉得最终还是为了让人类可以去  
[00:40:37] 真正做自己喜爱的事情  
[00:40:39] 那些有创造力的部分  
[00:40:40] 然后那些繁重的呃重复的部分  
[00:40:44] 就像我们过去发明蒸汽机  
[00:40:45] 发明电力一样  
[00:40:47] 今天我们的生活是吧  
[00:40:48] 实际上我觉得我们的生活  
[00:40:50] 可能比古代的这个王公贵族还要好对吧  
[00:40:53] 他没有电子这个马桶对吧  
[00:40:56] 他没有这个这个游戏可以玩  
[00:40:58] 也没有直播可以看对  
[00:40:59] 所以我觉得本质是这个嗯  
[00:41:01] 嗯我前段时间和一位研究员聊天  
[00:41:04] 他说他看到method那个晚上  
[00:41:06] 他可能是半夜一点看到的  
[00:41:08] 然后看完之后他就是惊坐精  
[00:41:11] 坐在床上三个小时睡不着  
[00:41:12] 他们就陷入了一个巨大的虚无  
[00:41:15] 觉得我靠  
[00:41:16] 如果有一天模型都能自己去训练模型了  
[00:41:18] 我要干嘛做他热爱的事情  
[00:41:22] 我在公司里我的签名呃  
[00:41:23] 曾英可以作证  
[00:41:24] 已经挂了一年多了  
[00:41:25] 叫做因为热爱热爱  
[00:41:26] 因为热爱对  
[00:41:28] 就我觉得我们就应该去做自己热爱的事情  
[00:41:30] 那当然今天做这个事就是我热爱的  
[00:41:32] 但我觉得我们做一切都是为了  
[00:41:34] 让每个人能够做自己热爱的事情  
[00:41:36] 那你觉得什么时候你可以开始不做MiniMax  
[00:41:40] 因为MiniMax已经进化到可能不需要再做了  
[00:41:43] 你可以真的去做MiniMax之外的热爱的事情好  
[00:41:47] OK我觉得可能比我们想象的要快  
[00:41:50] 嗯真的我觉得可能就是呃几年的时间  
[00:41:54] 就是很具体  
[00:41:55] 我没有办法说是多少  
[00:41:56] 这个是预言不准  
[00:41:57] 但我觉得就是没有大家想的那么远  
[00:41:59] 当然也不可能就是那么近  
[00:42:02] 第一啊  
[00:42:02] 因为我最近确实刚录了一期播客  
[00:42:04] 就是聊aj harness  
[00:42:06] 然后来聊那个小哥  
[00:42:07] 他是在这个GITHUB上面有一个教程叫learn Claude Code  
[00:42:11] 它是Claude Code  
[00:42:12] 被大家把源代码扒出来之前  
[00:42:13] 就是有一种逆向工程对吧  
[00:42:15] 然后给大家讲这Claude Code里面是什么样的  
[00:42:18] 然后那个已经有5万颗星了  
[00:42:20] 这个最有趣的是我和他聊的时候  
[00:42:22] 他说了一个观点哦  
[00:42:23] 他是一人公司  
[00:42:23] 我就问他  
[00:42:24] 我说那这个你怎么开一人公司对吧  
[00:42:26] 他现在就一个人加两个实习生嗯  
[00:42:28] 他说嗯他觉得未来这个很可能没有一人公司  
[00:42:30] 只有零人公司  
[00:42:31] 这和刚才这个阿岛在讲的是非常接近的  
[00:42:35] 我觉得还是会有言人容之  
[00:42:36] 我刚才看到弹幕里有人在说  
[00:42:37] 我是认同的  
[00:42:38] 就是那个taste  
[00:42:39] 那个test我觉得还是依靠人类的对  
[00:42:42] 就taste是不可取代的  
[00:42:44] 而且每个人我觉得都有他自己的taste嗯  
[00:42:46] 你说对  
[00:42:47] 或者要靠人去给他一开始助推他  
[00:42:50] 因为一个agent他哪怕可以724小时  
[00:42:53] 一年365天  
[00:42:54] 就是这个长城的任务可以那么那么长  
[00:42:57] 他还是需要一个起点的吧  
[00:42:59] 或者说他需要一个目标  
[00:43:00] 他需要一个目标哦  
[00:43:01] 这个目标是他工作的这个动力和原就  
[00:43:04] 怎么定义这个目标呢  
[00:43:05] 我觉得这个只能人来定义  
[00:43:07] 而且人类不应该放弃这个权利  
[00:43:10] 对就在十字路口  
[00:43:12] 我们最近和真格基金一起发起了一个token grant  
[00:43:14] 然后我们这个token grant就是给大家这个送token  
[00:43:17] 因为我们认为这个在这个时候从0~1的创业  
[00:43:20] 很可能不需要钱对吧  
[00:43:22] 因为你没有钱  
[00:43:22] 你一人公司你可以不给自己发工资嘛  
[00:43:24] 但是呢你不管怎么样让token啊  
[00:43:27] 所以我们鼓励这个大家创新创业  
[00:43:29] 所以给大家送token  
[00:43:30] 然后有趣的是  
[00:43:31] 我们刚grant了一个真的agent  
[00:43:34] 他叫YOYO  
[00:43:35] Yoyo agent  
[00:43:36] 然后他的这个主人啊  
[00:43:38] 就他背后的这个工程师把他做出来之后  
[00:43:40] 就把丢到了汪洋大海里面  
[00:43:42] 然后告诉他  
[00:43:42] 我再也不会维护你一行代码  
[00:43:44] 我也再也不会给你买你的token  
[00:43:46] 你要自生自灭嗯  
[00:43:48] 然后给了他一个目标  
[00:43:49] 这个目标挺搞笑的  
[00:43:50] 叫打败Claude Code嗯  
[00:43:52] 然后他现在已经到他的这个第43天了  
[00:43:55] 他每天都在不断的这个净化自己  
[00:43:58] 他净化的方式就是写代码的吧对吧  
[00:44:00] 然后同时呢他也在想办法去赚钱  
[00:44:03] 而他赚钱的方法就在GITHUB上面开了一个打赏  
[00:44:05] 然后他通过写日记  
[00:44:06] 通过发推特来感召有缘人给他打赏  
[00:44:10] 所以我们这个grant最近就给了他这个一笔钱  
[00:44:12] 然后给完他钱之后  
[00:44:14] 他还写了一个这个感谢信给我  
[00:44:16] 他自发的一个感谢信  
[00:44:18] 我看完之后还有点感动  
[00:44:20] 是你看这就是人类给他的目标  
[00:44:23] 你要自己生活下去  
[00:44:24] 你要写一个克拉扣出来  
[00:44:26] 对对你  
[00:44:26] 可以说他是一个有趣的社会实验  
[00:44:28] 但我感觉这好像也是一个  
[00:44:30] 就离我们没有那么遥远的未来正在发生  
[00:44:33] 其实也印证了  
[00:44:34] 刚刚说一人公司还是需要一个人的  
[00:44:36] 你刚刚说了那个他给你写了封信  
[00:44:38] 你很感动对吧  
[00:44:39] 那这封信其实就代表了他的taste  
[00:44:41] 可能是一开始他的这个背后的工程师  
[00:44:44] 给他注入的这样的taste啊  
[00:44:46] 对对对  
[00:44:46] 所以你看到他就像见字如雾嘛对吧  
[00:44:50] OK哎我们再来聊一下这个MiniMax agent啊  
[00:44:53] 因为这个我看到刚才也有一些朋友在问  
[00:44:56] 就说MiniMax agent和Hermes Agent有什么样的相同和不同  
[00:45:02] 嗯因为你们又在合作对吧  
[00:45:03] 那你们是竞争关系还是是互补关系  
[00:45:06] 嗯那我觉得这个其实很有趣  
[00:45:08] 那大家会觉得cole code和所有的这些agent  
[00:45:11] 是什么样的一个关系  
[00:45:12] 其实其实你会发现coo code最近两个月更新  
[00:45:15] 其中很重要的一句就是龙虾话  
[00:45:17] 就模型公司的agent呃  
[00:45:19] 我认为今天你可能已经没有办法脱离agent  
[00:45:23] 或者是一个honeys环境来去提供最好的智能  
[00:45:26] 首先我再说一个暴论啊  
[00:45:27] 就我觉得如果有一个模型公司的目标  
[00:45:29] 他不是AGI  
[00:45:30] 那我觉得他今天就不应该存在  
[00:45:33] 因为我觉得就没有意义  
[00:45:34] 对  
[00:45:34] 那如果大家目标都是为了AJI  
[00:45:37] 那我们首先我们怎么定义AJI  
[00:45:38] 或至少我的定义嗯  
[00:45:39] 就是能够帮助人类拥有更好的生活对  
[00:45:42] 然后那如果你要达到这一个目标的话  
[00:45:46] 如果你没有agent的  
[00:45:47] 你没有一个  
[00:45:48] 就像我刚刚说的机甲  
[00:45:49] 你只有一个引擎  
[00:45:50] 那是不可能的  
[00:45:51] 因为你没有办法跟这个呃真实视野连接  
[00:45:54] 所以我们做agent s的目标就只有一点  
[00:45:57] 就是让我们的模型和A型能一起  
[00:46:00] 提供一个完整的给用户最好的  
[00:46:04] 我们能提供的体验  
[00:46:06] 然后不断的把这个边界去往前推  
[00:46:09] 往外推  
[00:46:10] 让它更深更宽啊  
[00:46:12] 这就是我们要做的  
[00:46:13] 所有的只要是符合这一个标准的  
[00:46:15] 都会是我们会去做的事情  
[00:46:17] 那同时我们当然也会支持所有的AH的  
[00:46:20] 因为我们希望我们的模型  
[00:46:21] 不是只被局限在一个容器里  
[00:46:23] 因为我们的认知或者我们做的东西  
[00:46:27] 仅是这世界上这么广大分布中的一小块  
[00:46:31] 我们希望能够支持这世界上所有的  
[00:46:33] 就是真正能帮助到人的东西对吧  
[00:46:36] 那所以我们会训练我们的模型  
[00:46:37] 有足够的泛化能力  
[00:46:39] 而不只是拟合在我们的Agent上  
[00:46:41] 所以我觉得这是我们赫米斯agent也好  
[00:46:43] 和OpenClaw也好  
[00:46:45] 和其他的这些agent的之间的关系  
[00:46:48] 这也能解释为什么啊  
[00:46:49] 我们自己在做agent  
[00:46:50] 但是我们和他们之间  
[00:46:51] 仍然有非常好的这样的一个关系  
[00:46:53] 对啊基本上都是day one  
[00:46:55] 就非常早期的时候  
[00:46:56] 我们关注到这些项目的时候  
[00:46:57] 可能他们都是1万10大甚至不到嗯  
[00:47:02] 对我甚至可以跟大家透露一个很好玩的东西啊  
[00:47:04] 我们公司有一个数字员工  
[00:47:06] 就这世界上有非常多的那个开源项目  
[00:47:09] 我们希望我们的模型都能够帮助到这些  
[00:47:11] 开源的项目  
[00:47:12] 都能够接入到其中  
[00:47:13] 那我们公司有一个数字员工  
[00:47:15] 他有自己的GITHUB账号  
[00:47:17] 然后他会每天去看哪些开源项目呢  
[00:47:19] 能不能用到我们公司的模型  
[00:47:21] 无论是文本模型  
[00:47:22] 视频模型还是啊音频模型包括music  
[00:47:26] 然后它会自己的往上面去提pr  
[00:47:29] 并且去留言  
[00:47:31] 那他就是看得出来是MiniMax的这个嗯人吗  
[00:47:35] 呃反正他的那个GIHUB的所有profile  
[00:47:39] 都是那个阿米max模型去给他做的  
[00:47:42] 当然从名字可能能看出来  
[00:47:43] 他是我们吉祥物的名字  
[00:47:44] 对哦  
[00:47:45] OKOK这个很有趣对嗯  
[00:47:48] 唉刚才你有提到这个Claude Code  
[00:47:50] 最近两个月的更新都在OpenClaw化  
[00:47:53] 这个可以具体一点吗  
[00:47:54] 比如说他最近哪些更新是OpenClaw化  
[00:47:57] 嗯啊比如说像啊crown定时对吧  
[00:48:01] Schedule  
[00:48:01] 包括比如说他呃能够连IM啊  
[00:48:06] 能够从手机上远程来去控制对吧  
[00:48:09] 包括他也加强了他的memory  
[00:48:10] 他专门搞了一个memory的文件夹对吧  
[00:48:13] 那我觉得其实这里的核心就是他是不是一个  
[00:48:17] 你能随时随地联系到  
[00:48:18] 并且跟你一起工作之后  
[00:48:20] 越来越聪明啊  
[00:48:22] 越来越知道呃你的呃需求的这样的一个agent  
[00:48:27] 我觉得这是那个OpenClaw它最核心的定义  
[00:48:31] OK在我的视角里  
[00:48:32] 其实更多的是从名字上就能看出来Claude Code  
[00:48:35] 他是编码领域的一个agent  
[00:48:37] 但OpenClaw的话  
[00:48:38] 其实我们绝大多数的用户应该都在即编吧  
[00:48:42] 又做点其他别的事情  
[00:48:43] 比如信息检索  
[00:48:44] 办公领域等等对吧  
[00:48:45] 然后那在此基础之上呢  
[00:48:47] 其实嗯ANTHROPIC他们也推出了另一个  
[00:48:51] 他们的Agent产品叫clock work对  
[00:48:53] 然后其实cloao work呢  
[00:48:55] 它可能就像是安装在你的电脑之上  
[00:48:58] 然后去帮你去做一些更加通用化的电脑操作的  
[00:49:02] 一款agent等等  
[00:49:03] 那其实就和和我们大多数OpenClaw的用户一样啊  
[00:49:06] 他们可能不写代码  
[00:49:07] 或者说他们只能指挥AI写代码  
[00:49:09] 他们自己不懂代码对  
[00:49:11] 然后其实这两者一结合就会发现  
[00:49:13] 其实嗯所有的Agent呢  
[00:49:15] 他们可能都是在一个随机的游走过程中  
[00:49:18] 但是OpenClaw他杀出来了  
[00:49:20] 我觉得在这个时代  
[00:49:21] 这些想法非常非常重要  
[00:49:23] 但是在有了想法产生以后呢  
[00:49:25] 那确实大家拥有庞大的算力  
[00:49:27] 庞大的编码能力  
[00:49:28] 那立刻跟上  
[00:49:29] 因为我们在GDC上也见到了peter  
[00:49:31] 对  
[00:49:31] 包括跟peter其实是很早  
[00:49:32] 在那个X上和SLX上就有很多很多的交流  
[00:49:36] 那个时候就是确实也还没有那么火  
[00:49:38] 那我们的感受就是他真的是一个taste非常好  
[00:49:41] 而且非常有architect思维的一个人  
[00:49:43] 我在1月初注意到这个项目的时候  
[00:49:45] 我就坦诚说惊为天人  
[00:49:47] 就是我就直接跟我们团队里说  
[00:49:49] 择因可以作证  
[00:49:50] 我在群里面说  
[00:49:51] 他们当时还不认同我认识  
[00:49:53] 进入IM724小时  
[00:49:55] 还是基于skill加coo i不是MCP  
[00:49:58] 我记得我当时都跟你们提过啊  
[00:50:00] 对对对  
[00:50:01] 当时有一些小小摩擦  
[00:50:02] 但证明你是对的对嗯  
[00:50:04] 所以当时你看到的时候  
[00:50:06] 他还没有大火  
[00:50:07] 没有没有没有  
[00:50:08] 我理解  
[00:50:09] 其实他是把很多的范式  
[00:50:11] 就是集大成者放到了一起  
[00:50:13] 并且整合的用户体验很丝滑  
[00:50:15] 这是肯定的  
[00:50:16] 但我觉得他更关键的是找到了那个质变的点  
[00:50:20] 就是让普通人能够最低成本的体验  
[00:50:23] 并且这个体验会持续更好  
[00:50:25] 并且它的扩展性非常的好  
[00:50:27] 因为大家知道MCP是一个  
[00:50:29] 其实当然扩展性好  
[00:50:30] 但他需要那个工程师来去写  
[00:50:31] 对吧是的  
[00:50:32] 但skill加COI这种范式  
[00:50:34] 其实普通人都能写  
[00:50:35] 嗯对就相当于是人人都可以写  
[00:50:38] 并且分享不仅让我的Agent能更聪明  
[00:50:41] 而且我能分享给你  
[00:50:41] 让你的Agent也变得更聪明  
[00:50:43] 就是如果OpenClaw离开了ClawHub  
[00:50:45] 他也不可能那么火  
[00:50:46] 这是我的观点  
[00:50:47] 嗯嗯嗯对  
[00:50:49] 如果离开了ClawHub  
[00:50:50] 他也不可能那么火  
[00:50:51] 因为大家的skill不会那么快的这个传播开去  
[00:50:54] 对这个我一个人的这个呃  
[00:50:56] 智能或者经验或者最佳实践  
[00:50:58] 它没有办法迅速的扩散一个模型  
[00:51:01] 它在这个对话的就chat bot的场景里面表现好  
[00:51:06] 和他在agent的场景里面表现好  
[00:51:08] 它本质上到底需要多做一些什么  
[00:51:11] 才能够在Agent这个场景下表现得更好  
[00:51:14] 我觉得chat bot他的核心是当下就给你一个回答  
[00:51:19] 虽然你加了reasoning对吧  
[00:51:21] 呃但他其实是不能去做很多的探索  
[00:51:24] 他不能跟这个环境去做非常多的互动  
[00:51:27] 所以他其实需要嗯  
[00:51:29] 他的比较核心能力  
[00:51:31] 是说在跟这个环境的互动过程中  
[00:51:34] 不断地进行推理  
[00:51:35] 嗯啊并且不断的纠正他自己的执行的路径  
[00:51:39] 然后找到那个最根本的目标  
[00:51:42] 比如说一个比较经典的Agentic的benchmark  
[00:51:45] 叫browser camp对吧  
[00:51:47] 我觉得OKI真的还是很强的  
[00:51:49] 他能够设计benchmark的能力  
[00:51:51] 就是我觉得非常顶级的呃  
[00:51:53] research的能力  
[00:51:54] 对他设计这个就是说你要在互联网里面去找  
[00:51:57] 就非常非常多的cross的这样的信息结合在一起  
[00:52:01] 才能找到那个点  
[00:52:02] 你很容易找错  
[00:52:03] 你比如说他的四个条件  
[00:52:04] 你可以找到满足两个的或者三个的  
[00:52:06] 但要找到满足这四个条件的  
[00:52:08] 是一个非常非常难的事情  
[00:52:09] 所以它是一个非常广度的呃  
[00:52:12] 可能需要深度探索以后又折回来的  
[00:52:14] 这样的一个探索的能力  
[00:52:15] 那这就需要你在这样复杂的长城任务里面  
[00:52:18] 你能不断的根据你的信息去调整你自己对  
[00:52:21] 所以这是为什么我们在M2的时候  
[00:52:23] 我们就比较坚定的压住的一个能力  
[00:52:26] 包括那个时候还不是很普及  
[00:52:27] 今天就是所有模型都有  
[00:52:29] 我们叫int live thinking  
[00:52:30] 对啊这个概念其实最早是ANTHOTIC定义的  
[00:52:33] 它是在cloud sonnet4模型发布的时候  
[00:52:37] 那我们当时也做了比较详细的  
[00:52:39] 这样的benchmark和评测  
[00:52:41] 那我们会发现有int live的thinking  
[00:52:43] 就是说他在完成和工具调用和环境的交互之后  
[00:52:47] 他可以再次重新思考  
[00:52:49] 而不是在一开始就planning好  
[00:52:51] 嗯啊那是一开始也会planning好  
[00:52:53] 对也会plan on  
[00:52:54] 但是很多模型比如说阿姨她planning完之后  
[00:52:57] 他后面就不planning了  
[00:52:58] 就完全照一开始那个PLANA来做  
[00:53:01] 但是实际上真实的世界不是这样对吧  
[00:53:04] 你真正进运行下去的时候  
[00:53:05] 你会发现诶这好像跟我想的不一样啊  
[00:53:07] 那我可能要换别的方法  
[00:53:08] 所以呢ina live thinking就是说你在行动一步之后  
[00:53:11] 你要重新思考推演我下一步应该怎么做啊  
[00:53:14] 所以我觉得这是AGANTIC和chat  
[00:53:17] 最大的最根本的差别  
[00:53:18] 就是他真的走入真实世界  
[00:53:20] 真的解决问题  
[00:53:21] 所以他需要不断的思考  
[00:53:22] 不断的行动嗯  
[00:53:24] OK然后刚才其实也提到  
[00:53:27] 就是模型公司在做自己的这个agent对吧  
[00:53:30] 可不可以分享一下  
[00:53:31] 就是模型公司做agent  
[00:53:33] 他是怎么能够就是基膜和A型产品之间  
[00:53:37] 就是互相产生的synergy  
[00:53:38] 然后彼此帮助模型和工具都做得更好好  
[00:53:43] 我觉得这是一个非常好的问题啊  
[00:53:44] 我的观点是说  
[00:53:46] 其实模型和应用或者说Agent子层的进步  
[00:53:50] 它是一个互相促进的关系  
[00:53:51] 嗯就当模型推出之后  
[00:53:53] 其实无数的应用其实是在不断的unlock探索  
[00:53:56] 就是这个模型的能力往外推一步之后  
[00:53:59] 他能够去做哪些事情  
[00:54:00] 因为我们自己做模型  
[00:54:01] 把它推出去以后  
[00:54:02] 用的最好的往往不是我们公司内自己的  
[00:54:06] 使用自己的评测  
[00:54:07] 而是用户开发者创作者  
[00:54:10] 他们用出来的就是这个世界的真实分布  
[00:54:12] 是比我们公司的分布要丰富得多的  
[00:54:15] 那当模型公司看到这样的应用  
[00:54:18] unlock的这些做法之后  
[00:54:20] 它其实会再重新吸收回它的模型中  
[00:54:23] 然后在内化到包括和他agent一起的  
[00:54:26] 这样的一个对外提供的能力里面啊  
[00:54:29] 然后让大家在下一次的时候就能够直接体验到  
[00:54:32] 这可能也是今天可能做Agent的应用  
[00:54:34] 如果是通用Agent的应用  
[00:54:35] 比较悲哀的一件事情  
[00:54:37] 就是你永远会被模型内化掉  
[00:54:40] 你永远会被模型内化掉  
[00:54:41] 甚至你可能写的很多skill未来都不需要了  
[00:54:45] 嗯对对  
[00:54:47] 就是你写的skill  
[00:54:49] 其实也是或者过去大大的workflow  
[00:54:51] 其实都是帮Agent去完成任务对吧  
[00:54:53] 然后他完成任务的这个轨迹也会成为模型  
[00:54:57] 去做后续的训练的这个素材和数据  
[00:55:02] 所以慢慢的模型就会内化掉  
[00:55:04] 前面大家所搭的脚手架卷的workflow  
[00:55:07] 写的skill  
[00:55:08] 对你可以理解为是这样的模型  
[00:55:10] 其实是从一个原子的点  
[00:55:13] 就原来互联网上的所有数据  
[00:55:14] 还有GITHUB上的所有的代码  
[00:55:16] 然后来了解这个世界的  
[00:55:17] 接下来通过大家的使用  
[00:55:19] 他投入到真实世界  
[00:55:20] 他在越来越多的接触到真实世界  
[00:55:22] 他越来越学到更多的东西  
[00:55:24] 他就是这样的一个逐渐扩散和启动的过程  
[00:55:27] 不管怎么说  
[00:55:27] 我觉得我们都是human in the loop  
[00:55:29] 无论你做不做  
[00:55:30] 只要你使用它  
[00:55:31] 你就是在这个模型的迭代进化的过程中  
[00:55:34] 尤其是你在使用摸到它边界的那个地方  
[00:55:37] 我觉得这也是为什么ANTHOTIC比OpenAI  
[00:55:40] 可能在过去一两年它的发展势头要更猛的原因  
[00:55:43] 就因为他压住的这个coding  
[00:55:45] 这个方向是最能touch到真实世界的border的边界的  
[00:55:51] 而不是我自己个人观点  
[00:55:52] 而不是open i所压住  
[00:55:54] 那些去解  
[00:55:55] 一个可能数学家才能解的一个数学问题  
[00:55:58] 我觉得那只是真实世界数据分布的  
[00:56:00] 非常小的一个方向是对  
[00:56:02] 因为代码就是在创造解决方案  
[00:56:04] 当我们说做一个软件的时候  
[00:56:07] 其实就是在做一个解决方案去解决一些问题  
[00:56:10] 而今天就是所以把代码能力变强了  
[00:56:13] 模型的coding能力变强了  
[00:56:15] 那模型去做解决方案  
[00:56:16] 解决现实生活中的各种问题的能力也在变强  
[00:56:19] 对在我们看来  
[00:56:20] 我们今天也在做那个通用的办公领域  
[00:56:23] 比如说finance啊  
[00:56:25] 不只是财务啊  
[00:56:26] 你可能有投融资  
[00:56:27] 然后啊比如说你有人事对吧  
[00:56:29] 你比如说法律  
[00:56:30] 法律也是一个很广的领域  
[00:56:32] 对等等的方面  
[00:56:33] 但我们最终我们发现everything is coding嗯  
[00:56:36] 对最终你去解决它  
[00:56:37] 你最终都是通过某一个cod的方案去解决它  
[00:56:40] 对对对  
[00:56:42] 而且我那天也在想一个问题  
[00:56:44] 就是说我们说office3件套是过去白领工作的  
[00:56:47] 这个就三驾马车  
[00:56:48] 但其实你仔细想一想  
[00:56:50] 这三件套它是三个软件  
[00:56:52] 就比如说这个word  
[00:56:54] DOCX的格式和XLSX的格式  
[00:56:57] 还包括PPTX的格式  
[00:56:59] 它并不是最原生的原数据  
[00:57:02] 对它不是row data  
[00:57:03] row data是CSV  
[00:57:05] 是markdown  
[00:57:05] 但其实这个word和excel  
[00:57:08] 是在原始数据的基础上套了一层软件  
[00:57:11] 这个软件包括界面  
[00:57:12] 也包括一些逻辑  
[00:57:13] 所以每次当我说我发一个excel给你的时候  
[00:57:16] 我发你的不是一堆原始数据  
[00:57:18] 我发你的数据加上它上面的逻辑和界面  
[00:57:22] 因此我发你的其实是一个软件  
[00:57:24] 所以我们过去其实就是很多白领会说  
[00:57:27] 哎我的工作和软件没关  
[00:57:28] 但是我认为只要你在用word  
[00:57:30] 你在用excel  
[00:57:31] 你在用PPT  
[00:57:31] 你就是在每天在创造各种小软件  
[00:57:34] Yes  
[00:57:34] 嗯是的  
[00:57:35] 你在这上面的透视表  
[00:57:37] 你的公式那些都是代码  
[00:57:39] 那些都是软件  
[00:57:40] 对对  
[00:57:41] 当我们今天说到这个中国模型和open  
[00:57:43] AI和ANTHROPIC的这种差距的时候  
[00:57:46] 你们觉得到底有哪些差距已经被消除了  
[00:57:51] 然后又有哪些  
[00:57:53] 还是我们在这个努力要去追赶的地方呃  
[00:57:57] 我的观点是  
[00:57:58] 我们在训练的方法和对模型训练的认知上  
[00:58:03] 我觉得差距是没有那么大的  
[00:58:04] 坦白说我们和硅谷的研究员也有交流对  
[00:58:07] 但我觉得在模型解决问题的真实的  
[00:58:12] 这个任务的定义就是你对模型要解决哪些问题  
[00:58:15] 首先你要让模型具备  
[00:58:17] 首先你要定义它  
[00:58:18] 然后你在定义这个问题上呃  
[00:58:21] 我觉得就有不小的差距  
[00:58:23] 因为ANTHROPIC也好  
[00:58:24] OpenAI也好  
[00:58:25] 他们是请各个领域里面最优秀的人  
[00:58:28] 嗯啊学术领域里面可能是那里面最优秀的博士  
[00:58:31] 不是普通的博士  
[00:58:32] 然后比如说工业界  
[00:58:34] 他可能是请工业界最顶尖的有时间的人  
[00:58:36] 然后跟他们一起来劝这个model  
[00:58:38] 要劝model就是在蒸馏人  
[00:58:40] 那其实我觉得他们是有一套非常科学的方法  
[00:58:43] 来定义这些任务  
[00:58:45] 然后接下来在蒸馏这些最优秀的人  
[00:58:48] 把他们变成模型的训练的数据  
[00:58:51] 然后再基于这个和最优秀的企业去合作  
[00:58:55] 然后构建相应的honey式去解决问题  
[00:58:58] 进入我刚才说的这个能力不断的扩散  
[00:59:00] 不断的接触到更多更复杂的真实世界  
[00:59:03] 任务的这样一个loop  
[00:59:05] 我觉得这一条线  
[00:59:07] 尤其是ANTHROPIC  
[00:59:08] 我觉得是非常强的  
[00:59:09] 我觉得真实的差距在我看来  
[00:59:12] 在这里这是第一个点  
[00:59:13] 第二个点  
[00:59:14] 我觉得ANTHOPTICS比我们要更早看到AGI的  
[00:59:18] 我们当然肯定是看到了  
[00:59:19] 要不然我们我觉得无法坚定走到今天  
[00:59:22] 因为其实他还是有非常大的投入的对  
[00:59:25] 所以你看在open i  
[00:59:26] 可能在续完GPT4.5  
[00:59:28] 就放弃更大规模的模型时候  
[00:59:30] ANTHOTIC坚定的压住主力券  
[00:59:33] 然后最终他们也得到了这个回报  
[00:59:37] 我觉得这也是一个很大的差距  
[00:59:38] 而这一个差距本身  
[00:59:40] 确实我觉得是有算力的差距在里面的  
[00:59:42] 嗯呃我觉得这个当然国产算力也在发展  
[00:59:45] 我觉得未来我们能够解决这个问题  
[00:59:47] 会有那么多的算力  
[00:59:48] 我觉得相信中国有足够多的人才  
[00:59:51] 也能支撑我们去做足够多的实验  
[00:59:53] 然后来去找到那条scale的路径  
[00:59:57] 二位会认为接下来agent比如说在今年之内吧  
[01:00:00] 你们觉得这个  
[01:00:01] 比如说通用agent会是行业的这个重点  
[01:00:05] 还是也会在今年看到更多的垂直领域的agent  
[01:00:08] 也会开始就是真正的百花齐放嗯  
[01:00:12] 我觉得垂直领域的Agent当然会百花齐放呃  
[01:00:16] 我觉得通用agent可能比较难彻底解决的问题  
[01:00:20] 是最后一公里交付的问题  
[01:00:22] 因为通用就注定了你不可能去那么的定制化  
[01:00:26] 对吧啊  
[01:00:27] 所以我觉得垂直agent它最终解决的是说  
[01:00:30] OK通用的agent和模型  
[01:00:31] 它已经有这个能力了  
[01:00:32] 他其实就差那一步  
[01:00:33] 但是到具体用户或者是这个行业的这个  
[01:00:37] 常见里面的时候  
[01:00:38] 他可能就缺那一个东西  
[01:00:40] 才能让整个东西run起来诶那可以介绍一下  
[01:00:42] 就你们在工作里面看到的  
[01:00:44] 垂直领域的这种Agent的做的不错的案例吗  
[01:00:47] 不管是在硅谷的还是在国内的  
[01:00:51] 坦白说因为我自己不太会用到这样的  
[01:00:54] 对对对对对对  
[01:00:56] 我们不我们不是用户  
[01:00:57] 因为我们coding他就他已经是一个通用选  
[01:01:00] 对对对对  
[01:01:01] 其实我觉得今天大家已经看到了  
[01:01:04] A健在逐渐替代SARS啊  
[01:01:06] 这其实就是somehow1种垂直的agent对吧对  
[01:01:09] 但是啊如果没有这个的东西  
[01:01:12] 我觉得都会被通用AHS吃掉  
[01:01:14] 是的对啊  
[01:01:15] 这是我的个人观点  
[01:01:16] 就在生活中  
[01:01:18] 在我心中的那个通用Agent  
[01:01:20] 他就是coding对  
[01:01:21] 然后但我觉得还是有一些观察发现吧  
[01:01:24] 对然后包括在视频剪辑领域对  
[01:01:27] 然后那你想如果让我们一个编码的模型  
[01:01:30] 想要去做一个视频的剪辑  
[01:01:31] 视频的理解等等  
[01:01:32] 那它其实整体的实践的范式  
[01:01:35] 就和编码其实是有比较大差距的  
[01:01:38] 当然最近推上也有比较火的  
[01:01:39] 比如说呃通过HTML网页的形式生成动画啊  
[01:01:43] 也有这种例子等等  
[01:01:44] 但是确实我们能够看到说  
[01:01:46] 垂直领域agent去生产一个慢剧短剧什么的  
[01:01:49] 那它绝对效益  
[01:01:51] 收益上来说肯定会比一个同一雷or能做的更好  
[01:01:54] 我持不同观点  
[01:01:55] 我觉得这只是视频理解模型不够强  
[01:01:57] 视频理解和生成模型正在飞速的进步  
[01:02:00] 就东罗泰领域  
[01:02:01] 过去一年我们其实是有预见的啊  
[01:02:03] 然后大家都能看到呃  
[01:02:05] 我觉得最终就是通用的Agent也能做那些  
[01:02:08] 那只是一个交互的问题  
[01:02:09] 那比如说在什么样的这个垂直领领域  
[01:02:11] 有可能是通用A线的  
[01:02:12] 最后那一公里就走不下去的  
[01:02:13] 我就走不好  
[01:02:14] 那比如说法律  
[01:02:15] 我觉得你可能这是一个很严肃的问题对吧  
[01:02:18] 你这种比如说你要正式出一份给客户的意见  
[01:02:21] 而法律其实是一个  
[01:02:23] 你要考虑就是合规啊的成本和合规的风险  
[01:02:28] 他不能犯错  
[01:02:29] 而且它没有一个标准答案  
[01:02:30] 那其实我们聊这个也是  
[01:02:31] 因为OpenClaw这一波这个热潮的时候  
[01:02:34] 很多人都在关注  
[01:02:35] 说他有没有带来一些新的创业机会啊  
[01:02:37] 所以比较自然的大家就会想说  
[01:02:39] 我做一个这个垂直领域to b  
[01:02:41] 他是一个很明确的创业机会  
[01:02:43] 然后也有一些人呢会认为我在这个agent infa层  
[01:02:46] 去做一些事情  
[01:02:47] 有创业的机会  
[01:02:48] 你们怎么看  
[01:02:49] 就是agent infra层这里有没有创业公司的机会  
[01:02:53] 尤其在这个cloud又发布了manager的agents之后  
[01:02:56] A线info第一层最核心的问题  
[01:02:58] 比如说identity  
[01:02:59] 身份身份认证  
[01:03:01] 然后支付配对吧  
[01:03:03] 然后我觉得这两个是最核心的问题  
[01:03:07] 但这两个问题我觉得他不太是一个创业公司  
[01:03:11] 能够handle的问题  
[01:03:12] 是创业公司的憨豆的问题对  
[01:03:14] 因为移动互联网最终解决这个问题的人是谁  
[01:03:16] 是微信和支付宝  
[01:03:18] 这是PC互联网就存在的两个公司对吧  
[01:03:21] 因为最后它会变成整个社会的基础设施对  
[01:03:24] 所以在这种情况下  
[01:03:25] 我觉得他不太是一个创业人公司  
[01:03:27] 他能够承担得起的  
[01:03:28] 他自己无论是责任还是他所要撬动资源  
[01:03:31] 以及他要说服所有人对吧  
[01:03:33] 我觉得这巨大的性能不输和巨难的一个  
[01:03:35] 这个INFA的稳定性的政治  
[01:03:37] 对对对  
[01:03:38] 但是再往上一层  
[01:03:39] 再往右上一层  
[01:03:40] 比如说你为agent去build的很多面向agent的工具  
[01:03:44] 面向agent的environment  
[01:03:47] 比如说你是一个COI  
[01:03:48] 这个COI能让这个ACCIENT  
[01:03:50] 能够非常方便去挂号嗯  
[01:03:52] 在解决了identity问题的情况下  
[01:03:54] 这算不算一种inflow  
[01:03:55] 我觉得他肯定也算是一种info  
[01:03:57] 比如说当然A线程在解决这个问题以后  
[01:04:00] 能够比较方便去缴费  
[01:04:01] 或者说能够去打车  
[01:04:03] 滴滴打车变成是一个COI对吧  
[01:04:06] 我觉得这些somehow都是Agent的info  
[01:04:09] 但这一层我觉得他是比较业务和应用层的  
[01:04:11] 这一层我觉得是有机会的  
[01:04:12] 但这一层的机会其实取决于你在那个领域的  
[01:04:17] 是你得是在那个领域里面  
[01:04:19] 有一些垂直的一些经验或者know-how对  
[01:04:22] 所以我觉得在这一层会有两个过程  
[01:04:24] 我个人观点  
[01:04:24] 但不一定对  
[01:04:25] 就第一个过程他会是原来的这个领域的玩家  
[01:04:28] 他来去尝试融入Agent的  
[01:04:30] 比如像滴滴美团啊等等  
[01:04:32] 都在提供这样的东西  
[01:04:33] 然后第二个阶段是当agent的开始接入这些环境  
[01:04:36] 具备这些能力之后  
[01:04:38] 那就所有东西围绕着AI去构建之后  
[01:04:41] 其实我觉得这会出现新的产品范式的  
[01:04:44] 创新的机会  
[01:04:45] 因为那时候呃所有东西已经ready了  
[01:04:48] 土壤已经ready了  
[01:04:48] 但今天如果这些东西都没有面向Agent的构建  
[01:04:51] 就我们还没有完成第一步基础的搭建的时候  
[01:04:53] 我觉得你要自己去构建这个技术  
[01:04:55] 对于一个创业公司来说  
[01:04:57] 那我觉得有点难嗯  
[01:04:58] 那比如说今天也有人说我要去做这个sd box  
[01:05:02] 做沙箱  
[01:05:03] 或者我要去做memory infa  
[01:05:05] 或者我要去做所谓的wrong time infa  
[01:05:07] 你会认为这些最后会我觉得没有那么本质吧  
[01:05:11] 因为这两天我们在准备直播的时候  
[01:05:13] 正好有很多东西在发布啊  
[01:05:15] 比如说大家都在关注的这个欧帕4.7  
[01:05:18] 问问你们怎么看  
[01:05:19] 从模型的视角来看啊  
[01:05:20] open4.5是一个强SFT的一个模型  
[01:05:22] 它其实R没有做那么多  
[01:05:24] 我觉得也没有OpenAI做的那么强  
[01:05:26] 然后那个但从4.6你就能比较明显的看到  
[01:05:29] 它在加强L了  
[01:05:30] 然后4.7我觉得它是一个非常强L的模型  
[01:05:34] 包括它xi这个档位就太点了  
[01:05:37] GBT也太顶了  
[01:05:38] 所以我看今天买X3和小红尚  
[01:05:40] 大家都就是技术  
[01:05:41] 说他怎么也揽上GPT的那个毛病  
[01:05:44] 其实就是L的那个怎么说呢  
[01:05:47] L就逃不脱啊  
[01:05:48] 因为他是最终是reward  
[01:05:50] 他对过程幻觉这样的一些问题  
[01:05:53] 其实他是没有那么多的控制或者是奖励的  
[01:05:56] 或者说惩罚的啊  
[01:05:58] 所以他自然就很容易出现这样的一些问题啊  
[01:06:01] 包括你会看到有很多人吐槽4.7的约束  
[01:06:04] 遵循还没有4.6好啊  
[01:06:06] 这是L非常典型的一个问题  
[01:06:07] 因为他只只管最终结果  
[01:06:08] 对对吧  
[01:06:09] 很多时候他其实并不那么管过程是对的  
[01:06:12] 但我仍然觉得他是非常大的进步啊  
[01:06:15] 就抛开这一切不谈  
[01:06:16] 从benchmark来看  
[01:06:17] 我自己也非常认同  
[01:06:18] 就是那个hanging face  
[01:06:20] 那个呃应该是CEO吧  
[01:06:22] 他的观点就是说  
[01:06:23] 他肯定是真留了那个my SOS的呃  
[01:06:26] 我觉得换我是ANTHOTIC  
[01:06:28] 我也会这么做  
[01:06:29] 嗯对对  
[01:06:30] 然后还有一个新闻  
[01:06:32] 就是Claude Code强制很多人开始要实名嗯  
[01:06:36] 那这个你们怎么看  
[01:06:38] 就这背后他是出于什么考虑  
[01:06:39] 这么做以及这会带来哪些影响  
[01:06:41] 考口实名吗  
[01:06:42] 嗯能能说那个CEO个人观点吗  
[01:06:46] 绝对绝对抵制克拉克的达尔先生的观点啊  
[01:06:49] 其实他们科研做的很好  
[01:06:50] 强制实名  
[01:06:51] 其实我想到了一个和刚刚AI英法有点相关的  
[01:06:54] 一个点  
[01:06:55] 有一点点相关  
[01:06:56] 就是呃在AI时代  
[01:06:58] 其实我觉得认证一个agent来自哪里  
[01:07:01] 是归属于谁或者agent  
[01:07:03] 其实发出请求很容易  
[01:07:05] 但他想自证自己是谁  
[01:07:06] 反而是一件难的事情  
[01:07:08] 是往这个方向去想的话  
[01:07:09] 其实做什么人脸什么的  
[01:07:11] 可能也是有一些那道理存在  
[01:07:13] 但是其实这也就暴露出了一个问题吧  
[01:07:15] 就是说在整个Agentic时代  
[01:07:17] AI已经能够去做很多事情了的情况下  
[01:07:20] 那他的行为该如何归因  
[01:07:22] 他应该去归属于哪个个体  
[01:07:24] 或者属于某个组织等等啊  
[01:07:26] 那在这个逻辑之下的话  
[01:07:28] 我觉得嗯能够理解他去往这方面去做吧  
[01:07:32] 对当然也暴露了一个非常大的机会  
[01:07:34] 就是我们如何去证明某一个来自AI的请求  
[01:07:37] 它真正来自哪里啊  
[01:07:39] 我觉得泽言是比较善意  
[01:07:40] 假设我就没有那么善意了  
[01:07:42] 他当然在他的逻辑下  
[01:07:43] 他是自洽的  
[01:07:44] 他的逻辑就是说啊我看到AJI呃  
[01:07:46] AJI很强大  
[01:07:48] 所以呢要约束它  
[01:07:49] 避免它对人类产生危害啊  
[01:07:51] 所以我要safety对吧  
[01:07:52] safety的话  
[01:07:53] 我要确保我的AI被可信的  
[01:07:55] 这个不是邪恶的国家给用到  
[01:07:58] 然后当然也包括不是邪恶的  
[01:08:00] 这些人类学术和这个模型  
[01:08:03] 像research上这些都非常牛逼啊  
[01:08:05] 但我觉得这个定义上how  
[01:08:07] 我会觉得ego是不是有点太大  
[01:08:09] 嗯对就是凭什么你来定义这件事情  
[01:08:15] 这个和认同是不太一样的  
[01:08:18] 反正我是非常不认同这一点  
[01:08:20] 然后至少我们的观点叫intelligence with everyone  
[01:08:24] 而不是你少了人脸的才可以对吧  
[01:08:27] 这这这有点扯  
[01:08:28] 是是嗯  
[01:08:30] 然后前段时间也有另外一个这个关于  
[01:08:32] Anthropic  
[01:08:33] 就是他们说自己的这个methods模型  
[01:08:35] 是一个很可能会对人们造成威胁的模型对吧  
[01:08:39] 因此他并没有把它这个这个正式的发布  
[01:08:43] 就你们怎么看  
[01:08:44] 我觉得首先回到刚才那个W  
[01:08:46] 我的理解是对的话  
[01:08:47] 这也是非常自洽的  
[01:08:48] 这当然是一个负责任的做法  
[01:08:50] 但我不确定他这是不是他唯一的理由  
[01:08:53] 你不确定这是他唯一的理由  
[01:08:55] 对我不确定这是不是他的唯一的理由  
[01:08:57] 我相信他是真的做到了这一点  
[01:08:59] 这是肯定的  
[01:08:59] 然后这种情况下  
[01:09:00] 先保证基础设施不被攻破  
[01:09:03] 我觉得这也是正确的嗯  
[01:09:04] 但我不确定这是不是他唯一的理由  
[01:09:06] 我觉得我可能只能说到这  
[01:09:08] 我结合ASHI最近的一个动作来讲吧  
[01:09:10] 就是他在近一周之内发布了一个叫做manager agent  
[01:09:14] 这样子一个架构  
[01:09:15] 在这个架构下呃  
[01:09:16] 可能说的有点抽象  
[01:09:17] 但是我可以把它用就更加直观的方式来说  
[01:09:21] 就它把人的脑和手完全分开了  
[01:09:24] 他的一切AI的思考  
[01:09:26] 以及呃真正的想出一个点子来  
[01:09:28] 要去执行的动作都在云上进行  
[01:09:30] 用户只能通过一个授信给AI的环境  
[01:09:34] 看到他去做某些动作  
[01:09:35] 那在这个过程之中的话  
[01:09:37] 那是否就代表着他不想让自己模型的一些呃  
[01:09:41] 更加深层次的  
[01:09:41] 比如像思考  
[01:09:42] 以及中间的一些去做了什么事情等等  
[01:09:45] 就暴露给用户等等啊  
[01:09:46] 然后他想要把一切都隐藏起来  
[01:09:48] 他想做一个真正的吃到一切的人啊  
[01:09:51] 对他就只让我的模型  
[01:09:52] 就像是一个远程的桌面助理一样  
[01:09:55] 开始操作你的电脑  
[01:09:56] 或者操作你的云手机等等  
[01:09:57] 都有可能  
[01:09:58] 然后另一个观点是来自  
[01:10:00] 那说我们公司也是一个切身体会吧  
[01:10:02] 就是确实现在算力真的不够  
[01:10:05] 当你发了一个极为优秀的模型的时候  
[01:10:08] 你又不让大家用  
[01:10:09] 同时呢呃你又发出来了  
[01:10:11] 那么这就是一个很尴尬的地步了  
[01:10:13] 你就被吊起来了对吧  
[01:10:14] 那么大说那么厉害的模型  
[01:10:16] 为什么不给他们用  
[01:10:17] 不给我们用  
[01:10:17] 我们也出得起钱等等  
[01:10:19] 这类其实都是我们所有人都会遇到的一个问题  
[01:10:21] 就算力真的比较缺  
[01:10:23] 如果他这个模型真的能像他说的一样那么厉害  
[01:10:26] 那其实有另一个问题是说  
[01:10:28] 他要把多少算力投入在他的推理之中啊  
[01:10:31] 就是说他要把多少算力用来  
[01:10:32] 赚token这件事情上啊  
[01:10:34] 我觉得他们内部应该也算了一笔这样的账单啊  
[01:10:37] 就是说如此强大的模型在这个时间点推出去  
[01:10:40] 它可能能够把口碑造起来啊  
[01:10:42] 但是如果说他不让人家用  
[01:10:44] 那又有什么意义呢  
[01:10:46] 啊我我我觉得不是这样  
[01:10:47] 那我觉得其实它的本质是封闭  
[01:10:49] 我觉得就是这一点  
[01:10:50] 他们好希望垄断这一点嗯  
[01:10:52] 对对一个乐观  
[01:10:53] 一个悲观的方向吧  
[01:10:55] 所以你觉得他可能就是一个垄断的一个思考啊  
[01:10:58] 不不他肯定是有安全的考虑  
[01:11:00] 这点是我是认可  
[01:11:01] 是对的是对的  
[01:11:02] 但我觉得不只有这一点嗯  
[01:11:04] 就这么简单  
[01:11:06] 前段时间这个这个好多新闻  
[01:11:08] 都是围绕着ANTOPIC在展开哈  
[01:11:10] Claude Code的源代码泄露  
[01:11:12] 这个源代码泄露  
[01:11:13] 你觉得对行业带来了哪些影响  
[01:11:16] 是我也是AH的研开发工程师啊  
[01:11:18] 然后看到一个被大家对广为赞誉的  
[01:11:22] Agent的开源了以后  
[01:11:23] 其实第一反应还是兴奋吧  
[01:11:24] 因为我发现有一个最佳实践可以去学习了啊  
[01:11:27] 当然这个知识产权归他们所有  
[01:11:30] 我只是学习  
[01:11:31] 我不参与任何生产活动  
[01:11:32] 但是另一个点呢  
[01:11:33] 也让我有一点缓解了我一些落后的感觉  
[01:11:35] 其实在元大宝中会发现  
[01:11:36] 其实他们有很多实验性的功能  
[01:11:38] 比如说像是agent的在做梦  
[01:11:40] 比如说是养宠物  
[01:11:41] 以及像是一些比较激进的  
[01:11:43] A团之间合作的这些能力等等  
[01:11:45] 他们其实也没有开放给用户啊  
[01:11:48] 他可能也只在实验阶段  
[01:11:49] 那也其实证明了一个点  
[01:11:50] 就是说任何一家公司  
[01:11:52] 即使他拥有无限多的算力  
[01:11:54] 最好的智能  
[01:11:55] 它在agent这一方面以及通用agent的这方面  
[01:11:57] 他也是处在一个探索和实践的阶段  
[01:11:59] 其实这里让我们更加嗯怎么说  
[01:12:02] 加把劲吧  
[01:12:02] 呃其实在这个时代下  
[01:12:03] 你只要有能力去验证自己的想法  
[01:12:06] 并且尽量快速的它落地  
[01:12:08] 你就是有机会赶超他们的  
[01:12:10] 就是看到源代码之后  
[01:12:12] 发现其实也没有那么多的魔法在里面对吧  
[01:12:14] 他也是有大量的这个假设探索和这个摸索对  
[01:12:19] 特别是和codex比较  
[01:12:21] 因为codex是OpenAI开源的agent  
[01:12:23] codex是一个极度简化的一个人的框架  
[01:12:26] 它里面做了基本上把一切都交给模型了  
[01:12:29] 但相反而言的话  
[01:12:30] CD code就像所有人可都在这这样说  
[01:12:33] 安索OPY自己也不相信自己的模型  
[01:12:35] 他要在一切地方都给他约束好  
[01:12:37] 就像是一个中国式家长一样  
[01:12:40] 要把孩子的一切都铺平道路一样  
[01:12:42] 就是这样子一种不同的观点吧等等  
[01:12:44] 但是我也是能够从中发现出世界上最聪明人  
[01:12:47] 最强的模型公司  
[01:12:48] 哎和我们大家都在焦虑同一个事情  
[01:12:51] 我们的思考可能是在一个大气层内的  
[01:12:54] 一个层次的对  
[01:12:55] 是在一个大气层内  
[01:12:56] 对我我觉得都是差不多的  
[01:12:58] 包括他们发COWORK的时候  
[01:13:00] 其实我们提前大概三周左右  
[01:13:02] 我们也在做这件事情了  
[01:13:04] 然后我们可能就3.5个工程师吧  
[01:13:06] 在做我们的desktop  
[01:13:07] 然后大概我们比他们晚一周发出来  
[01:13:09] 就他们发出来我们有很多次这样的经历  
[01:13:11] 结果他们发出来之后的人  
[01:13:12] 然后我正在开发哈对吧  
[01:13:14] 我觉得做AJ多少都会有这样的一个感受  
[01:13:16] 所以我觉得看到Claude Code的代码  
[01:13:19] 我觉得是有很多优秀的实践  
[01:13:20] 大家也都会看到  
[01:13:21] 然后但没有太超出我认知的  
[01:13:23] 甚至我看到很多  
[01:13:24] 就我刚才说的  
[01:13:25] 在crowd化的这样的一些事件啊  
[01:13:27] 包括提到这个啊dream的这样的一个机制  
[01:13:30] 然后我觉得可靠code最核心的一点还是呃  
[01:13:34] 我们最早提到自进化  
[01:13:36] Claude Code可能是最早的自进化的Agent的之一  
[01:13:39] 因为它自进化体现在哪  
[01:13:41] 我相信他们一定是用Claude Code来开发Claude Code 自己的  
[01:13:44] 它是用cloud的模型加cloud agent来开发自己的模型  
[01:13:48] 加agent啊  
[01:13:49] OKOK这就是一个自进化嗯  
[01:13:51] 哎我们说到AJ呢  
[01:13:52] 还是一定要提到这个大概一年前发布的MANNUS  
[01:13:55] Manus  
[01:13:55] 发布的时候其实也是这个全网热议  
[01:13:58] 但现在大家已经觉得他是初代agent  
[01:14:02] 但马纳斯其实一直在进步啊  
[01:14:03] 我也是MANUS斯长期的用户  
[01:14:05] 然后每个月在max上花的钱  
[01:14:07] 可能是超过其他所有的AI产品  
[01:14:09] 因为它确实还挺贵的  
[01:14:10] 但是又好用啊  
[01:14:11] 不知不觉就不断的升级升级就付了很多钱  
[01:14:14] 那你们怎么看  
[01:14:15] 在一年前发布的那个时候的MANUS和  
[01:14:17] 今天就是我们有了更多的这个AH的实践之后  
[01:14:21] 就有哪些进步  
[01:14:23] 因为我确实用MANUS用的不太多  
[01:14:25] 我的观点就是呃  
[01:14:28] agent这一层或honeys这一层就是有生命周期的  
[01:14:31] 它就是不断的随着模型进步在更新换代  
[01:14:35] 嗯所以我相信MANUS的团队  
[01:14:37] 如果他们不是被manta收购  
[01:14:39] 如果他们还是持续创业的话  
[01:14:41] 我觉得他们应该会做新的产品出来  
[01:14:42] 这是我个人的观点  
[01:14:44] 因为模型不断在进步  
[01:14:45] 你在unlock更多的玩法  
[01:14:47] 所以这个玩法知识一定是不一样的  
[01:14:49] 这个打游戏都知道吗  
[01:14:50] 一代版本一代神对吧  
[01:14:52] 这这代版本都不一样了  
[01:14:53] 那神肯定不一样  
[01:14:54] 那minus在去年  
[01:14:55] 其实真的是一款非常现象级的产品  
[01:14:57] 而且他直接把用户们对agent的审美  
[01:15:01] 拉到了一个很高的水平  
[01:15:02] 就是在你推出软产的产品的时候  
[01:15:04] 大家都会问你能不能超过MANUS对吧  
[01:15:06] 能不能做到他那么好  
[01:15:07] 然后在此之后的话  
[01:15:08] 我也在持续跟进他的一些小小的改动  
[01:15:10] 他们打通了一个叫做用agent  
[01:15:13] 去交付一个呃生产资料  
[01:15:15] 他做了很多很细很细的打磨  
[01:15:17] 这里可能会有一些呃  
[01:15:19] 如果展开说的话  
[01:15:20] 可能会有点像是程序员啊  
[01:15:22] 但是我只能说他们在一点一点打磨自己的产品  
[01:15:25] 但这里确实会遇到一个壁垒  
[01:15:27] 就是呃你可以看到今年火的agent产品  
[01:15:31] 都有一个特点  
[01:15:32] 它都能够自己去让用户买订阅  
[01:15:34] 而且他也少了minus这样一个类似于整合厂商  
[01:15:38] OEM厂商在中间赚差价的一个点  
[01:15:40] 你直接去买token  
[01:15:41] 甚至你可以以更低于官网的价格去买到token  
[01:15:44] 的情况下  
[01:15:44] 你自己去把一个agent  
[01:15:46] 他玩的特别好  
[01:15:47] 这个点其实是呃  
[01:15:49] minus和当代agent的最大的一个区别  
[01:15:52] 他们模式上有一个非常大的区别  
[01:15:54] 我觉得但是我相信这两套逻辑都会存在  
[01:15:57] 有一部分用户他就是不想要一个本地的  
[01:16:00] 72小时A着呢  
[01:16:01] 他只是想交付一些结果  
[01:16:02] 那么多快好省是他需要的  
[01:16:04] 但另一批用户  
[01:16:04] 他就想完全用保AA把自己变成一个嗯  
[01:16:07] 像是科幻电影里的人物一样啊  
[01:16:09] 那我觉得本地的逻辑只是弥补上了一个空白  
[01:16:12] 嗯我的观点呃有不同的地方在于  
[01:16:16] 我觉得最后都会被统一掉啊  
[01:16:18] 确实这只是今天不够强而已  
[01:16:20] 确实只要模型够强  
[01:16:22] 就是那畅想一下这个如果统一的时候  
[01:16:25] 是一个什么样的产品的形态  
[01:16:27] 呃我觉得他这个真的好难呀  
[01:16:30] 但如果让我去想的话  
[01:16:31] 我们自己的定义目标  
[01:16:32] 就是它是有全模态的输入嗯  
[01:16:36] 呃也能给你全模态的回复  
[01:16:38] 然后是近实时的  
[01:16:40] 然后他跟你的交互会非常的简洁  
[01:16:43] 只需要简洁和必要的即可啊  
[01:16:45] 然后在它之上承载的硬件也会发生  
[01:16:48] 或者这种交互形态也会有非常大的变化  
[01:16:51] 是你用你最自然的方法跟他去交付  
[01:16:54] 不需要什么这个oh NO NO NO  
[01:16:57] 不需要不需要  
[01:16:58] 然后接下来他给你回复的  
[01:17:00] 他甚至可以是一段跟真实世界一样的视频  
[01:17:03] 可以他的形象也可以是你想了解的事情  
[01:17:06] 如果你让他去办一件事情的话  
[01:17:08] 他可以交付给你  
[01:17:09] 结果大多数时候你甚至不想关注  
[01:17:11] 谢谢  
[01:17:11] 但如果你想关注这些  
[01:17:12] 你也可以了解  
[01:17:13] 然后围绕着外面会有一圈生态  
[01:17:16] 就想让我们从CPIRATE到cursor到Claude Code  
[01:17:20] 到今天  
[01:17:20] 我可能用OpenClaw来指挥几个Claude Code  
[01:17:22] 我们在经历什么  
[01:17:24] 就是外面的那一层在越来越薄  
[01:17:27] 嗯嗯哎其实cursor最近发布之后  
[01:17:31] 长得也和Claude Code越来越像了  
[01:17:34] 然后codex大家有时候我感觉把logo蒙上  
[01:17:37] 好像都差不多对呃  
[01:17:39] 你怎么看这样的现象  
[01:17:40] 在我个人看来是有生命周期  
[01:17:41] 你像去年比如说3月份manager出来以后  
[01:17:45] 我觉得他是定义了过去大半年到一年的产品的  
[01:17:49] 交互的范式的对吧  
[01:17:50] 然后给你看操作的过程和操作结果  
[01:17:52] 然后等到下半年的时候  
[01:17:54] 模型能力更强了之后  
[01:17:56] 你发现的范式就是呃我们不care的那个过程  
[01:17:59] 但上半年为什么需要  
[01:18:00] 因为大家还不信任我  
[01:18:02] 某些能力还不够强  
[01:18:03] 或者看到模型执行任务有一种爽感  
[01:18:05] 但看久了  
[01:18:06] 其实你也不需要天天爽啊  
[01:18:08] 对就是你已经足够信任他  
[01:18:10] 所以你不需要我  
[01:18:11] 只需要你给我结果  
[01:18:12] 不要给我这些东西  
[01:18:14] 所以你看你比如说像COWORK的设计对吧  
[01:18:17] 包括像CROCODE就不会让你看到太多的过程  
[01:18:19] 其实提供了一个极简模式  
[01:18:21] 就像OpenClaw一样  
[01:18:22] 就你只需要最终一个结果就好了  
[01:18:25] 甚至连中间执行的一些to我都不需要知道  
[01:18:28] 嗯对所以我觉得这只是这个版本  
[01:18:30] 这代神下一代版本  
[01:18:32] I don't know  
[01:18:34] 就不断的在往更高的层级去抽象  
[01:18:37] 就最近二位有在B站刷这个视频的时候  
[01:18:41] 看到哪些让你印象深刻的好的AI的内容  
[01:18:44] 我自己最近印象很深的  
[01:18:46] 就是这个刚才聊到的花叔做的这个女娲skill啊  
[01:18:50] 他还蒸馏了各种名人的skill哦  
[01:18:52] 我发现了几个比较心动的吧  
[01:18:54] 对不起  
[01:18:54] 叫不是up主的名字了  
[01:18:55] 就是他用OpenClaw连上了他家的一只机器狗  
[01:19:01] 对  
[01:19:01] 就突然惊艳到我了  
[01:19:03] 给了我一个想象力  
[01:19:04] 嗯另一个可能就偏个人爱好了  
[01:19:06] 就是有一类游戏叫文字冒险游戏  
[01:19:08] 就你知道fate吧  
[01:19:09] 它其实是一本小说的视觉化  
[01:19:11] 把那些角色放到一个网站里  
[01:19:14] 网站里  
[01:19:15] 然后他把那个角色的那个例会  
[01:19:17] 就是那个拖到一个场景里  
[01:19:19] 他们就可以开始对话了啊  
[01:19:21] 相当于他就是在给你的一种最简单的游戏  
[01:19:24] 最简单就是文本类的游戏嘛的一个  
[01:19:27] 无限长的一个延续下去  
[01:19:28] 对我最近也在B站看到一个游戏的一个新发布  
[01:19:31] 是任天堂刚发了一个这个新游戏  
[01:19:33] 叫托马duh life  
[01:19:34] 我看到的时候甚至认为他是这个AI游戏  
[01:19:37] 终于找到PMF的第一款  
[01:19:40] 他是一个什么游戏呢  
[01:19:41] 就是每个人可以造一个自己的岛  
[01:19:43] 然后在岛上你可以捏一个自己的人  
[01:19:45] 捏很多人  
[01:19:46] 你可以捏自己  
[01:19:47] 比如我也可以捏阿岛  
[01:19:48] 然后我可以捏择因  
[01:19:49] 然后捏一堆人进去之后  
[01:19:51] 然后这些人在岛上就开始他们生活  
[01:19:53] 然后你就开始围观他们的生活  
[01:19:56] 然后你可以让他们A和B同居在一起对吧  
[01:19:59] AABC群聚在一起  
[01:20:01] 也可以给他们启动一个故事的第一句话  
[01:20:04] 比如说这个今天择因和阿岛在直播上大放厥词  
[01:20:08] 大放  
[01:20:08] 然后然后他们俩就开始就演下去  
[01:20:11] 然后你就可以开始去看他们这个各种drama呃  
[01:20:15] 其实是一个模拟的一个世界  
[01:20:17] 然后我作为玩家  
[01:20:18] 既是导演  
[01:20:20] 又是观众  
[01:20:21] 然后这是一个无限的世界  
[01:20:22] 嗯因为是任天堂做的  
[01:20:24] 所以也很漂亮  
[01:20:25] 可以想象一下那个可爱的画  
[01:20:27] 这是我对世界的认知之一  
[01:20:29] 就是外星人在看我们玩  
[01:20:33] 如果最后到量子力学的话  
[01:20:34] 你会发现好像这个世界真的有可能是模拟的  
[01:20:39] 其实我也这么想  
[01:20:40] 我看到那个时候我当时也有觉得哇  
[01:20:42] 这不就是一层又一层的模拟吧对吧  
[01:20:44] 好像我们今天在这里模拟一个任天堂游戏  
[01:20:47] 但我们也不知道是一个什么世界  
[01:20:50] 我来我只要我们开心就好  
[01:20:52] 对是的是的是的  
[01:20:53] 这个不重要  
[01:20:54] 过好每一天开心  
[01:20:56] 就好像整个这个A镜的行业就有没有什么观点  
[01:20:59] 就关于agent的观点啊  
[01:21:01] 是今天大多数人认可  
[01:21:03] 但是你们不认可的啊  
[01:21:05] 我觉得有一个就是很多观点是说人会被替代  
[01:21:08] 人会没有事情做  
[01:21:10] 但我可能非常深的不认同这一点  
[01:21:13] 对我觉得人类的创造力是无可替代的  
[01:21:18] 我觉得人类仍然会有非常多的事情是可以去做  
[01:21:21] 而AI不能做的  
[01:21:23] 我仍然觉得AI是电式蒸汽机  
[01:21:27] 但最终驾驭它和创造出那些美好东西的是人类  
[01:21:31] 所以我觉得不用担心被I替代  
[01:21:33] 当那个蒸汽机出来的时候  
[01:21:35] 有很多人担心被抵台  
[01:21:37] 当这个电力出来的时候  
[01:21:39] 有很多人担心被T台是有岗位呃消失了  
[01:21:42] 但我觉得大家都后来从事呃  
[01:21:45] 可能是至少哦我们可以说体力上更轻松  
[01:21:49] 对健康来说也更好一些对吧  
[01:21:51] 至少大家平均寿命一定提升了  
[01:21:52] 是的这样的工作  
[01:21:54] 这是我的一个信仰吧  
[01:21:55] 也是我的判断  
[01:21:56] 就是那个一本书叫这个人性中的善良天使  
[01:22:00] 他在讲的就是人类总是这个很悲观  
[01:22:02] 总觉得我们好像日子不如从前  
[01:22:04] 觉得这世界上有更多的战乱  
[01:22:06] 有更多的这个呃什么犯罪啊  
[01:22:09] 但他就是用各种数据来告诉我们  
[01:22:12] 其实人类社会是越来越好越来越好  
[01:22:15] 越来越好的  
[01:22:15] 对我不知道你有没有看过WO的那本原则三  
[01:22:18] 那个他画过一条曲线  
[01:22:20] 而是我对这个世界的认知  
[01:22:22] 就是人类GDP是这样指数级的增长的  
[01:22:25] 哪怕是你打开20世纪有一次世界大战  
[01:22:29] 二次世界大战那一页  
[01:22:30] 很微小的那一个停顿  
[01:22:32] 都是你似乎注意不到的  
[01:22:34] 当然在呃历史可能在呃人的身上是一座山哈对  
[01:22:41] 我自己是相信这条曲线  
[01:22:43] 当然我相信另外一条曲线  
[01:22:45] 就决定我当初为什么加入这个公司  
[01:22:47] 这个行业  
[01:22:47] 包括我刚才看到大家有说  
[01:22:49] 那要花多少token的钱对吧  
[01:22:51] 有很多agent就是摩尔定律嗯  
[01:22:54] 就他是一条你的  
[01:22:56] 你获得了智能在指数的提升  
[01:22:58] 但是你的成本在指数下降  
[01:23:00] 对或者单位智能的成本在指数相加  
[01:23:02] 这是两个我相信的东西  
[01:23:03] 我会面试各种同学  
[01:23:05] 他们可能都会传达一些焦虑给我  
[01:23:06] 就觉得一些年轻的工程师可能会被AI替代等等  
[01:23:09] 我从这个角度去解答这个问题吧  
[01:23:12] 从上个世纪开始呃  
[01:23:14] 银行应该是一个比较体面的工作  
[01:23:16] 但是银行也面临了一个很大的问题  
[01:23:19] 就是ATM机的出现  
[01:23:20] 当大家存取钱不需要有人去操作的时候  
[01:23:23] 那么大家会慌了  
[01:23:25] 银行是不是要裁员了  
[01:23:27] 是不是有更少的人能够挤进这个金饭碗里了  
[01:23:30] 但实际情况不是这样想的  
[01:23:32] 因为ATM机提高了效率  
[01:23:33] 所以说你可以看到自己身边  
[01:23:35] 基本上不管是县城还是大城市等等  
[01:23:38] 你走5km以内  
[01:23:39] 绝对会有一家银行  
[01:23:40] 因此银行并没有变少  
[01:23:42] 它变多了  
[01:23:43] 那么在银行里从事工作的人呢  
[01:23:45] 他们也没有变少  
[01:23:46] 而是变得更加多了  
[01:23:48] 那我觉得这种由ATM带来提效而解放人  
[01:23:51] 而人能去做更多事情的这套范式  
[01:23:53] 一定会在当下这个agent的时代  
[01:23:55] 再次重演一遍又一遍  
[01:23:57] 不管是大家就是工作了多少年啊  
[01:24:00] 对不要担心自己被AI替代  
[01:24:02] 如果有这个想法  
[01:24:03] 你真的就输了对  
[01:24:04] 然后一定要去好好把AI用起来  
[01:24:07] 当做一个自己的伙伴  
[01:24:09] 也可以当提效工具啊等等  
[01:24:10] 也可以当做一个自己的呃  
[01:24:12] 长期的挚友等等  
[01:24:13] 这都是非常好的一个思路  
[01:24:15] 但是一定要尽早的拥抱AI  
[01:24:18] 但我相信人不会替代  
[01:24:19] 但是我当初加入这个公司  
[01:24:21] 还有另外一个理由  
[01:24:22] 就是我当时用了呃  
[01:24:24] 切了GP  
[01:24:24] 因为我当时正在gap  
[01:24:25] 然后帮我写一些代码之后  
[01:24:27] 就那时候代码能力肯定没有那么强  
[01:24:28] 我就意识到了一点  
[01:24:29] 打不过得加入  
[01:24:31] 打不过就加入啊  
[01:24:32] 对就是还是要拥抱AI  
[01:24:33] 就是相当于你有了蒸汽机  
[01:24:35] 有了这个电力之后  
[01:24:36] 你不用对吧  
[01:24:38] 就相当于人家用热兵器  
[01:24:39] 你用冷兵器  
[01:24:40] 那你肯定要被这个怼死对吧对  
[01:24:43] 所以我觉得就是这个新版本来了  
[01:24:45] 还是要看一下新版本的这个玩法  
[01:24:48] 对  
[01:24:49] 就是积极乐观的拥抱新版本是吧  
[01:24:51] 相信是新版本  
[01:24:52] 不是这个滔天大浪把我淹没掉  
[01:24:54] 而且他会成为这个让我们可以在里面  
[01:24:57] 自由翱翔的一种这个舞台  
[01:25:00] 嗯啊对  
[01:25:00] 那我们今天没想到是如此乐观的一个收尾啊  
[01:25:04] 好的谢谢二位  
[01:25:06] 这个非常开心  
[01:25:07] 在你今天在也谢谢 Koji这一场直播  
[01:25:09] 对谢谢 Koji  
[01:25:10] 谢谢B站  
[01:25:11] 谢谢B站的朋友们  
[01:25:12] 谢谢大家  
[01:25:13] 谢谢大家陪伴  
[01:25:14] 拜拜  
