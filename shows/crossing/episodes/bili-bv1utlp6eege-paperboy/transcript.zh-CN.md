# 【十字路口】人类和 AI Agent 的最佳配合方式，还没被发明｜对谈 Paperboy 【视频播客】

[00:00:00] Hi  
[00:00:00] 我是 Koji  
[00:00:01] 那本周十字路口呢  
[00:00:02] 我们请到的嘉宾是Paperboy的创始人 John Yang  
[00:00:05] 以及他们的一位founding engineer Jett  
[00:00:07] 陈啊  
[00:00:08] 你好  
[00:00:08] 二位  
[00:00:09] 欢迎来到十字路口  
[00:00:10] Hello  
[00:00:10] Coach  
[00:00:11] 哈喽  
[00:00:11] 在这里也给大家说明一下  
[00:00:13] 因为这样用英文表达会比较自然的  
[00:00:15] 所以我们这一期内容会比较中英夹杂  
[00:00:18] 我们同时有音频和视频啊  
[00:00:20] 如果大家这个需要的话  
[00:00:21] 可以去看视频  
[00:00:22] 看视频的我们就会配字幕和字幕的翻译啊  
[00:00:25] 帮助大家理解  
[00:00:26] 我们还是从十字路口的传统快问快答开始哈  
[00:00:29] 有请二位的年龄  
[00:00:30] Oh i'm twenty one  
[00:00:32] 19  
[00:00:33] 你们的毕业院校  
[00:00:35] Maybe a a pratt institute as study architecture  
[00:00:38] 呃  
[00:00:39] 我是上海新欢双语学校高中毕业  
[00:00:41] 然后现在在CMU读大一  
[00:00:43] 大一刚结束  
[00:00:44] 你们的MBTI和星座是什么呃  
[00:00:47] ISTJA双子座  
[00:00:49] INTJ处女座  
[00:00:50] 创业之前你们做了一些什么paper  
[00:00:53] boy是我第二家公司  
[00:00:54] 我的第一家公司叫million嗯  
[00:00:56] 我们是在react ecosystem里  
[00:01:00] 做了很多开源的dev tools  
[00:01:03] 然后我们做了一个全名叫sam dollar deaf  
[00:01:05] 普通人可以用一句话去输入一个URL  
[00:01:08] 然后做出和任何网站一模一样的一个UI  
[00:01:11] and呃milani was in y c win twenty four  
[00:01:14] 我在PBOARD之前是个高中生  
[00:01:16] 我比较喜欢做开源项目  
[00:01:18] 然后我喜欢打CTF  
[00:01:19] 我做了一个东西叫earth kit  
[00:01:22] 你拍一个照片  
[00:01:23] 然后我用这个多模态去推测这照片在哪里  
[00:01:27] 拍出来的  
[00:01:27] 会比就传统的纯神经网络的模型会更好  
[00:01:31] 那是哪一年啊  
[00:01:32] 差不多一两年前  
[00:01:34] 那我们来介绍一下这个Paperboy  
[00:01:36] 是一个什么样的产品  
[00:01:37] Paperboy company just started broadly with the mission of  
[00:01:44] I am trying to figure out  
[00:01:46] 我最喜欢的嗯  
[00:01:48] 和AI一起合作的方式  
[00:01:49] 我对去年呃  
[00:01:52] you know做了same以后  
[00:01:53] the manus以后呃  
[00:01:56] 用过的产品都有那么一些不爽  
[00:01:59] 所以i Paperboy just started with me  
[00:02:01] Trying to hack around um  
[00:02:02] And different approaches to try to figure out  
[00:02:04] How to solve um  
[00:02:06] There are technical problems here um  
[00:02:08] But also form factor like  
[00:02:10] 我不应该需要把自己的文件  
[00:02:14] 还有email  
[00:02:15] 还有all this personal information丢到一个聊天框里  
[00:02:19] 我如果需要和别人一起合作  
[00:02:23] 同时跟一个 Agent 对话  
[00:02:25] This should be very easy way for me to for us to collaborate um  
[00:02:29] Within the same um  
[00:02:31] context window agents  
[00:02:33] 如果知道了我的很多信息以后  
[00:02:35] 他应该可以啊proactive的提前去帮我做一些事情  
[00:02:40] 但是现在的cha windows中  
[00:02:42] You really can't do it  
[00:02:44] 然后还有就是现在所有产品啊都是ah session based  
[00:02:48] so session1多  
[00:02:50] 你就找不到过去  
[00:02:51] 你要从哪个conscious window继续聊下去了  
[00:02:54] So just all kinds of these problems  
[00:02:56] I think where generally speaking the gap between model  
[00:03:00] Capabilities and deployment  
[00:03:02] And uh  
[00:03:03] I i feel like there was still a large opportunity to to explore  
[00:03:08] Innovate  
[00:03:08] Uh on the product experience  
[00:03:10] Um and enhance the names  
[00:03:12] Paperwork products  
[00:03:13] 我们待会会展开一下啊  
[00:03:14] 但我们先把快问快答做完呃  
[00:03:16] 您的融资情况是什么呃  
[00:03:18] We raised four point seven mail at twenty five  
[00:03:22] 哦够呃  
[00:03:23] 收入和利润呢现在还没有发布对吧  
[00:03:25] 呃  
[00:03:26] Zero and negative growth margins  
[00:03:28] And we lose money everyday  
[00:03:29] 我们估计什么时候会发布产品  
[00:03:31] 大家用到so shift the prototype to friends  
[00:03:33] And that's like our uh agent that learns from os activities  
[00:03:37] But uh their cost issues  
[00:03:39] It's too expensive  
[00:03:40] It doesn't really work um  
[00:03:42] So the next iteration of this products  
[00:03:44] We're trying to wrap it up by this month  
[00:03:46] And um  
[00:03:48] It's gonna try  
[00:03:48] We're gonna try to go to market again  
[00:03:50] and我们发播客的时候会放一个这个链接在下面  
[00:03:53] 大家感兴趣可以去这个sign up一下  
[00:03:56] Oh yeah  
[00:03:56] You guys will see it  
[00:03:57] i think when this podcast come out sure好  
[00:04:01] 然后咱们目前团队规模呢  
[00:04:02] 现在有12个全职呃员工  
[00:04:05] 然后是十位engineer er  
[00:04:07] 我记得第一次见到这样的时候  
[00:04:08] 你给我看了一个文档  
[00:04:09] 那个文档应该是你写出来  
[00:04:11] 给内部去开会的时候用的一个会议文档啊  
[00:04:14] 当时第一句话就是  
[00:04:15] 你说人类和AI配合工作的最佳的方式  
[00:04:19] 很可能还没有被发明出来  
[00:04:21] 写这句话的时候  
[00:04:22] 你看到了什么  
[00:04:23] 然后到今天  
[00:04:24] 你觉得你看到的事情有发生一些变化吗  
[00:04:26] 要so that dog is uh  
[00:04:30] The one  
[00:04:31] i prepared for our very first all hands啊  
[00:04:33] 那个时候公司就我杜哥陈 Jett思维  
[00:04:39] and11月30号  
[00:04:42] And yeah  
[00:04:43] I think so we just started working with one thesis  
[00:04:46] Which is the best way to work with ai  
[00:04:48] Hasn't been invented  
[00:04:50] And we have shot at um  
[00:04:52] Being the team that figures out that way  
[00:04:54] So chriser started really trying to figure out  
[00:04:56] What's the best way to code the ai and um  
[00:05:00] They have been largely successful things  
[00:05:02] So i think the first company to really approach on that goal um  
[00:05:06] And they figured out um  
[00:05:08] How important it was to you know  
[00:05:10] Focus on that go post before everybody else  
[00:05:13] 你问我那个从这句话说到现在  
[00:05:15] 还有什么新的学习  
[00:05:17] I think what's call is  
[00:05:18] 这其实是一个moving goal post uh  
[00:05:21] Instead of market expectation  
[00:05:22] You can't really reacher  
[00:05:25] You can only keep getting better um  
[00:05:27] Because every time you come up with something  
[00:05:28] New  
[00:05:29] Right everybody else see it  
[00:05:30] And if the ill other teams have taste um for users  
[00:05:34] Have taste um there were no um  
[00:05:36] And and they will see the friction points  
[00:05:38] Or i'll always be frictions um  
[00:05:40] And so all you have to do you just keep getting better  
[00:05:41] So i think it's it's really moving goal post  
[00:05:44] And to go with since  
[00:05:45] I  
[00:05:45] You know open clock came out  
[00:05:47] We have clock cowork  
[00:05:48] which is anthropics NO对  
[00:05:50] 所以其实最近很多访者感到有一点绝望  
[00:05:53] 就因为在这个创业的过程中  
[00:05:55] 不断有新的王炸出现呀  
[00:05:58] 正好其实你们在这个从创立公司到现在  
[00:06:01] 这半年又是变化非常剧烈的半年好  
[00:06:04] 从cloud code到OpenClaw  
[00:06:07] 然后再到arms呃  
[00:06:09] 所以你的感受是什么  
[00:06:10] 就是你一开始想象的要做的东西  
[00:06:12] 和今天在做的东西  
[00:06:14] 有  
[00:06:14] 因为不断的这些新的庞然大物的出现  
[00:06:17] 而发生剧烈的变化吗  
[00:06:19] 还真没有什么剧烈的变化  
[00:06:20] 是因为i think the problem space comes from people  
[00:06:24] How i think about this problem space from  
[00:06:27] And a technical form product one of you is three categories of problems  
[00:06:31] You have the technology of agents  
[00:06:33] Being able to actually learn from the users environment  
[00:06:36] Uh it has to be integrated into what it user  
[00:06:39] Already works  
[00:06:40] Where the data comes from lots of the files on your  
[00:06:43] Computer and integrations  
[00:06:44] And then the second thing is you have to be personalized  
[00:06:48] So personalization  
[00:06:49] Means you don't really have to prompt it  
[00:06:50] As much you can trust it to work on  
[00:06:52] You know more and more complex and difficult things  
[00:06:55] You can trust it to make more higher stakes decisions  
[00:06:58] And it also means being more reliable um  
[00:07:02] And that means you know you can actually use motto  
[00:07:04] And and just keep running it for longer and longer periods  
[00:07:07] And also uh from a sign point of view  
[00:07:10] It needs to be extremely intuitive to use  
[00:07:12] You shouldn't have to learn it as like a new tool  
[00:07:14] If your agents are proactive  
[00:07:17] They can bring up new ideas by themselves  
[00:07:19] What is the form that holds all these proactive outputs together  
[00:07:24] It has to be within an environment  
[00:07:25] And it needs to be personalized  
[00:07:27] And needs to be collaborate  
[00:07:28] Well with your system team  
[00:07:29] So when you look at um new tools that come out  
[00:07:33] There's not really a new dimension things come out yet  
[00:07:36] Because these three dimensions are limited by human teams  
[00:07:39] 我们要不要非常简单的安利一下大家  
[00:07:41] 就是为什么要用Paperboy  
[00:07:43] 因为听我们播客的很多人  
[00:07:45] 可能已经是众多的cloud code或者minus  
[00:07:48] 或者这个什么ENT的用户啊  
[00:07:51] 为什么要在这个时候给Paperboy一次机会来用  
[00:07:53] 你们呀  
[00:07:54] so呃现在clock hohmanus to meet their kind of the  
[00:07:59] Most successful forms of agents out there  
[00:08:01] They are session based  
[00:08:03] And there are one to one like prompt based  
[00:08:06] So these are two very important um factors here  
[00:08:09] Session base means in their sidebar  
[00:08:11] There is a bunch of you know you have workspaces  
[00:08:14] Which are projects and eper project  
[00:08:16] You have a bunch of sessions right  
[00:08:18] And every time  
[00:08:19] You want demolito do something neil  
[00:08:20] You have you start a new session  
[00:08:22] And you categorizing into a workspace  
[00:08:23] Okay  
[00:08:24] The second thing is um  
[00:08:26] The way  
[00:08:26] You interact with the model is you prompted something  
[00:08:29] And you wait  
[00:08:30] But then you just send another message and another uh assistern  
[00:08:34] Assisted when returns and another message  
[00:08:36] You know um the problem with this is one  
[00:08:39] The agent is reactive you have to be very specific  
[00:08:42] You can create a bunch of skills or  
[00:08:45] Like dog agent or md files to describe um  
[00:08:48] Sort of what you're doing  
[00:08:49] But you have to actively maintain that  
[00:08:52] And it doesn't matter  
[00:08:53] How much effort you keep into maintaining  
[00:08:55] That is very difficult to translate  
[00:08:57] Everything  
[00:08:58] You know about your tastes and judgment  
[00:08:59] And um  
[00:09:00] What you believe is the best way to do things into these raw text files  
[00:09:04] That's one nomitation  
[00:09:05] And the second thing is like sessions are not continuous  
[00:09:07] And it sucks it sucks to have like hundreds  
[00:09:11] Think many people  
[00:09:12] Even maybe have a couple of thousands sessions now  
[00:09:14] And i know in the past um  
[00:09:16] There are some sessions where the information in that context  
[00:09:20] Window might have actually contained some very valuable insights  
[00:09:23] But if i didn't save it  
[00:09:24] If it didn't save it direct um  
[00:09:26] Deliberately like here  
[00:09:27] This is the most important part across all these different sessions  
[00:09:31] We're working on this project  
[00:09:33] This is what we need to take away um  
[00:09:35] Take what this into the future that session kind of just gets lost  
[00:09:39] Yeah  
[00:09:39] So to me  
[00:09:40] That's like  
[00:09:41] So what a Paperboy  
[00:09:42] Yeah  
[00:09:42] So we handle kind of these two problems head on one is  
[00:09:46] The agents have to learn by themselves from observing  
[00:09:49] How you use for computer  
[00:09:51] And that includes all the information and of your screen shells  
[00:09:54] Your keystrokes  
[00:09:55] Mouth movements your meetings  
[00:09:56] Which includes videos and audio um  
[00:09:59] Your browser histories or eye message uh  
[00:10:01] And of course you choose to give access um to Paperboy  
[00:10:04] What you wanted to get it um  
[00:10:06] And the second thing is that it needs to exist in chats uh  
[00:10:10] With persistent conversation  
[00:10:12] Histor that are much longer than a context window  
[00:10:17] Um  
[00:10:18] And the chest nebe searchable  
[00:10:19] And the then because standard platform is really like  
[00:10:23] Okay  
[00:10:23] You're just like opening your ems  
[00:10:25] Sage to your  
[00:10:26] Opening your wechat  
[00:10:27] And you have a bunch of chats  
[00:10:28] Yeah  
[00:10:28] Um and i go to child to  
[00:10:30] Keep having a conversation with the participants in that chat  
[00:10:33] 我觉得还有一点就是说补充一下  
[00:10:35] 关于前面就是session  
[00:10:36] 还有context window的事情  
[00:10:37] 其实现在类似呃cloud code minus这种产品  
[00:10:40] 他们你可以argue说他们有无限的context window  
[00:10:43] 因为他们有compassion呃  
[00:10:45] 然后其实也有更新的产品  
[00:10:47] 就比如说呃一家叫interaction公司出的Poke呃  
[00:10:50] Zo computer  
[00:10:51] 甚至OpenClaw  
[00:10:52] 他们也都是以一种就是嗯你不存在session  
[00:10:55] 但是你一直是一个chat的形式去做这个agent and  
[00:10:58] human的这个呃interaction  
[00:11:00] 但是其实对于Paperboy来说  
[00:11:02] 就是我们和这类产品的一个主要的一个区分点  
[00:11:05] 是说这些产品他们就是他们context的来源  
[00:11:08] 其实主要是啊要么是基于用户和这个agent的  
[00:11:11] 过去的这个chat history  
[00:11:12] 你纯粹从这里去like learn  
[00:11:14] 然后还有个就是说如果用户给这些agent  
[00:11:17] 就比如说啊你的email或者你的messages之类的话  
[00:11:20] 他们也可以就是说通过读这些email去逐渐的去嗯  
[00:11:24] 更加personalized  
[00:11:24] 去学习关于这些用户的更多信息啊  
[00:11:27] 但是我们一开始做的prototype  
[00:11:29] 其实也试图去导出用户所有的微信聊天数据  
[00:11:32] 或者说IMESSAGE的所有聊天数据  
[00:11:34] 但是我们很快就发现  
[00:11:36] 这其实并不是一个非常SCALABLE的方式  
[00:11:38] 然后最SCALABLE的方式  
[00:11:39] 其实是通过观测用户在日常使用他的电脑  
[00:11:42] 就是从一个OS层面的一个形式呃  
[00:11:45] 去collect呃  
[00:11:45] 这个user data  
[00:11:46] 然后就是我们其实发现这样子的话  
[00:11:49] 会对用户每天就是做什么事情  
[00:11:51] 有一个非常非常全面的了解  
[00:11:52] 而且就是你按照信息的这个浓度来说  
[00:11:55] 用户的一般的computer use  
[00:11:56] 他信息的浓度是非常高的  
[00:11:59] 你只要观察用户  
[00:12:00] 比如说用电脑用个差不多60分钟  
[00:12:02] 就可以学习到用户很多的信息啊  
[00:12:04] 但是如果你只观察用户  
[00:12:06] 过去60分钟的微信聊天数据  
[00:12:07] 其实学不到太多东西  
[00:12:09] 所以说我们很早的就是BTS  
[00:12:12] 就是说通过OS层面的这个context  
[00:12:14] 去做这个user adaptation  
[00:12:17] 嗯其实十字路口之前有一期播客的嘉宾  
[00:12:19] LJELLY的founder啊  
[00:12:20] 他们其实在做的也是一个Mark  
[00:12:22] 或者一个windows的桌面客户端  
[00:12:24] 然后以此来capture  
[00:12:26] 用户尽可能多的上下文和电脑使用习惯  
[00:12:28] 然后最近open AI应该也出了这个chronicle  
[00:12:32] 对啊这也是类似的一个想法  
[00:12:34] 就是用桌面客户端来抓尽可能多的上下文  
[00:12:37] 所以你们在做的时候和大家是类似的  
[00:12:40] 这个实践吗  
[00:12:41] 还是你们有什么不一样的一些想法和做法  
[00:12:44] 从Mac还有用户使用的电脑上去  
[00:12:47] Try ch raw data in a processing into memories  
[00:12:49] That is a general thing is going to happen  
[00:12:53] Not just to start up stir deliberately focused on it  
[00:12:57] Like your jelly  
[00:12:58] But codex clock  
[00:13:00] Cowork  
[00:13:01] Clock code  
[00:13:01] They're all gonna  
[00:13:02] Do it  
[00:13:03] It's sort of like de most obvious  
[00:13:06] Next frontier of contacts available  
[00:13:09] You know  
[00:13:09] But of course  
[00:13:10] How people treat that loss streaming data  
[00:13:13] And how it gets process will happen very differently  
[00:13:16] What you choose to  
[00:13:17] And how you choose to structure that information is directly related to um  
[00:13:22] The application of the agents  
[00:13:24] Yeah  
[00:13:25] So what the in what every individual agent  
[00:13:27] And what your application  
[00:13:29] I should decide to help the user on  
[00:13:30] You shouldn't probably structure  
[00:13:32] And and like you  
[00:13:33] You can't compress the raw  
[00:13:35] Acg activity stream in same ways  
[00:13:36] And so yeah  
[00:13:37] Like just that along you're probably gonna have like for a company  
[00:13:42] That's hyperfocused for example on studying um  
[00:13:46] How a user replies to emails  
[00:13:48] Right then they're probably  
[00:13:49] Gonna have a different memory structure  
[00:13:50] Whatever way of compressing the ram  
[00:13:52] Email is that to learn from the action  
[00:13:54] Space is big enough that there is enough room  
[00:13:56] Right now to be able to be the first to get to that js  
[00:13:59] Really understanding who  
[00:14:00] The user is across all your application  
[00:14:02] Surfaces  
[00:14:03] Across their relationships  
[00:14:04] And then you can sort of model  
[00:14:06] What the user actually does within a day  
[00:14:08] Yeah  
[00:14:09] It's just uh that capability along  
[00:14:12] I think  
[00:14:12] It's it's just gonna be so obvious  
[00:14:14] Everyone's jumping into that  
[00:14:16] But depends on the application  
[00:14:17] There's room to you know customize and change the algorithm  
[00:14:21] 我也认为现在就通过收集用户评估数据  
[00:14:23] 或者computer is呃  
[00:14:24] 去build这个context  
[00:14:26] 已经一定程度上成为了一个行业共识  
[00:14:28] 然后后面更重要的就是说你在这个范式下  
[00:14:31] 你具体去做什么事情  
[00:14:33] 目前像是codex或者说类似little bird这种  
[00:14:36] 他们会把这个屏幕数据当做一个context layer啊  
[00:14:40] 就比如说对cortex chronicle  
[00:14:41] 它其实目前的use case是说  
[00:14:43] 你可以通过就是收集用户屏幕数据  
[00:14:45] 去学习用户一般是怎么去develop这个application的  
[00:14:49] 如果你呃你的use case不一样  
[00:14:50] 它确实就你最后这个pipeline也会不一样  
[00:14:53] 我觉得这是一个非常非常新的一个domain  
[00:14:55] 然后你在基础的就是收集用户屏幕数据  
[00:14:59] 还有收集就是computers情况下  
[00:15:01] 你其实还可以干非常非常多的其他的事情  
[00:15:03] 然后这个呃需要非常多的就是engineering  
[00:15:06] 还有research啊  
[00:15:07] 就比如说你如何去做最好的productive agents  
[00:15:10] 你是在预测用户下一个key stroke  
[00:15:12] 还是说预测用户过敏一个小时去干什么  
[00:15:14] 还是说去预测什么其他的事情  
[00:15:16] 这些都是relatively  
[00:15:17] 就是没有被这么好export1些呃  
[00:15:20] Problem space  
[00:15:21] 然后目前其实我认为也没有任何人发现一个  
[00:15:24] 就说绝对最最好的一个recipe去干这件事情  
[00:15:27] 所以说我觉得目前就是对于一个公司来说  
[00:15:30] 去探索这个诶诶over还是个非常好的选择  
[00:15:33] 那如果今天用户安装了Paperboy  
[00:15:35] 他立即会比如说在第一个小时  
[00:15:38] 甚至在前面5分钟  
[00:15:40] 他能够感受到的这个价值最大的是什么  
[00:15:43] 你们期待用户在第一时间感受到的差异和价值  
[00:15:47] 然后从而能够留下来  
[00:15:48] 就这一个highlight点是什么  
[00:15:51] We're probably gonna start with a meeting  
[00:15:54] prep and一个小时  
[00:15:56] 其实很重要的是  
[00:15:57] 你要demonstrate to user  
[00:15:59] 一个框架of what your producan do you know  
[00:16:01] How to set expectation one thing for my boy  
[00:16:04] It's got better along way  
[00:16:05] You use it  
[00:16:05] And so you just sort of need that initial period  
[00:16:08] Where the user trusted to to learn  
[00:16:10] Oh yeah  
[00:16:11] And so you can open up  
[00:16:12] You can see a chat box and not a chat box like a prom box  
[00:16:17] But a literal um chat window and once  
[00:16:21] You give a permissions to say a calendar  
[00:16:23] You emails  
[00:16:24] It's going to start reading  
[00:16:26] Where you get it  
[00:16:26] And then it's going to kind of  
[00:16:28] Sort of be asking a little bit of a question about who  
[00:16:30] You are from the context of reading value  
[00:16:32] And then it's gonna start  
[00:16:34] Giving you a couple suggestions like hey  
[00:16:37] I see this meeting coming up  
[00:16:38] Do moments to look into that for you  
[00:16:39] Yeah  
[00:16:40] 这方面其实我觉得UNLUNA最hellish pokey  
[00:16:42] Pook by interaction  
[00:16:44] They sort of figured out the recipe here  
[00:16:45] Which is well  
[00:16:46] You just connect to the users  
[00:16:47] Um existing context  
[00:16:48] And you need to show the user  
[00:16:51] Un agent that can actually engage with the personality and  
[00:16:55] Proactively um in a non annoying matter  
[00:16:59] Um to help the user  
[00:17:00] So you get the user into this expectation that we are  
[00:17:03] The asian that can actually text you um in a way that makes sense  
[00:17:07] Yeah  
[00:17:07] Yeah  
[00:17:07] Yeah  
[00:17:08] 你们二位或者整个团队用Paperboy用了多久了  
[00:17:12] 在你们自己用的过程中  
[00:17:13] 有没有什么就可以分享的一些  
[00:17:15] Aha moment  
[00:17:16] Yeah  
[00:17:17] So vivian um  
[00:17:19] It's also here  
[00:17:20] Hello  
[00:17:20] Yeah  
[00:17:21] Vivian  
[00:17:21] It's it's very funny  
[00:17:22] so she joined from呃  
[00:17:24] 小红书  
[00:17:25] 他之前在红山的月  
[00:17:27] So we we have a vivien's Paperboy  
[00:17:30] Uh is communivivian uh  
[00:17:31] My Paperboys in uh is called Auto John  
[00:17:34] And the existing slack  
[00:17:35] Right  
[00:17:35] Now  
[00:17:36] You know all the time  
[00:17:38] Teammates on Paperboy will just ask Auto John questions  
[00:17:42] So it's able to handle all incoming questions  
[00:17:44] And help teammates uproduct team  
[00:17:46] Design team  
[00:17:47] Find the help that they need  
[00:17:48] And for a vivian for example  
[00:17:49] Vivian does a lot of recruiting work  
[00:17:51] And so like Mini Vivian is d recruiting intern for her on the team  
[00:17:56] Because miniavian actually understands  
[00:17:58] Everything that i have ever said to it  
[00:18:00] Uh across meetings  
[00:18:02] You know slack  
[00:18:03] Which includes my judgment  
[00:18:04] And taste on what kind of candidates  
[00:18:07] We're trying to hire  
[00:18:08] And where one source from it's able to a lot more  
[00:18:11] Actually help vivian surface  
[00:18:13] These candidates across github song shu  
[00:18:16] You know twitter um  
[00:18:17] So think that saved her a lot of time  
[00:18:19] I think vivian sends february has not used cloud  
[00:18:23] She can't use cloud  
[00:18:24] Because it just doesn't know you can't use cloud to research  
[00:18:27] Candidates for you like you  
[00:18:28] Just there are so many things  
[00:18:30] You would have to tell it about the judgment of the person  
[00:18:33] 是因为他有了更多的context  
[00:18:35] 所以你其实在给他prompt的时候  
[00:18:37] 你甚至可以不prompt  
[00:18:39] Yeah  
[00:18:39] I hate prompting um  
[00:18:41] 从same开始  
[00:18:42] 我like i just did not want to prompt  
[00:18:45] I think prompting is such a  
[00:18:47] I mean you have to communicate  
[00:18:48] But people we don't think in problems  
[00:18:51] We send text  
[00:18:52] You know  
[00:18:52] And we expect the other person to know  
[00:18:55] What we're talking about  
[00:18:56] And we enjoy our relationship  
[00:18:58] When the communication is high bandwidth  
[00:19:00] We also enjoy  
[00:19:01] I think the smart people enjoy being told what  
[00:19:03] We don't know um especially when we don't know  
[00:19:06] What we don't know  
[00:19:07] Yeah  
[00:19:07] And today's models are smarter than who  
[00:19:10] We are um  
[00:19:12] So yeah  
[00:19:13] Frankly  
[00:19:13] I look forward to the day  
[00:19:14] When you know  
[00:19:15] I can just slay back  
[00:19:16] And uh or john being the smarter  
[00:19:18] Higher or iq existence than i am your mother come  
[00:19:21] OK然那Jett 呢你有些什么样的aha moment  
[00:19:25] 在用Paperboy的过程中  
[00:19:26] 首先就是确实很多时候和JO的那个auto jun聊天  
[00:19:30] 会比和john聊天好  
[00:19:31] 但你在和他Auto John  
[00:19:32] 就他的这个agent替身对话的时候  
[00:19:34] 你会担心他的这个意义  
[00:19:36] 指目前还不能完全的代表价  
[00:19:39] 而从而产生一些misunderstanding  
[00:19:41] So the way  
[00:19:42] I look at it not just because we are creator self  
[00:19:45] This thing  
[00:19:45] But like it  
[00:19:46] The user has to be responsible for your agent  
[00:19:49] Eventually  
[00:19:50] So what how older john gets set up  
[00:19:52] It's not just like you know one day boom  
[00:19:55] You have this existence that you can bridge the slack  
[00:19:57] Yeah  
[00:19:57] There is an onboarding process  
[00:19:59] Where the agent does actually ask you questions  
[00:20:01] And then ask questions like  
[00:20:03] Okay  
[00:20:03] How much allowed to share this specific person  
[00:20:06] Right by default  
[00:20:07] And mirors like for example  
[00:20:08] I share a lot with yet  
[00:20:09] Maybe i don't share as much with a new engineering higher  
[00:20:13] And the asian actually knows that from observing all my chat  
[00:20:16] 而且我觉得就是一般和一个人interact  
[00:20:18] 其实分很多种九种  
[00:20:20] 你是可能就成分的话  
[00:20:21] 我有的时候会纯粹就比如说和账在聊天  
[00:20:24] 或者说我需要去做一个事情  
[00:20:26] 就是我没有权限  
[00:20:27] 我需要这样去approve一个东西  
[00:20:29] 这些东西我觉得目前可能是就是我不会去和auto  
[00:20:32] 这样说的  
[00:20:33] 但是实际上就是在工作场景中  
[00:20:35] 你很多时候和对方的一些呃communication  
[00:20:38] 是说这样他有整个对Paperboy一个公司的context  
[00:20:41] 然后我作为一个工程师  
[00:20:43] 或者我作为一个IC  
[00:20:44] 就我每天需要  
[00:20:45] 就是我如何能对这个公司产生最大价值  
[00:20:48] 我去做什么research  
[00:20:49] 或者说做什么engineering也是最有用的  
[00:20:51] 然后这个时候就因为这个agent  
[00:20:53] 其第一就是factually  
[00:20:54] 他有账  
[00:20:55] 有的大部分context  
[00:20:56] 然后第二他通过观测账工作的时候  
[00:20:59] 他的heuristic  
[00:21:00] 其实和这样的heuristic是比较类似的  
[00:21:03] 所以说就是我在做决策的时候  
[00:21:05] 就关于context  
[00:21:06] 还有就是说关于heuristic方面的东西  
[00:21:08] 就觉得这东西其实我觉得auto jun是比较有用的  
[00:21:12] 而其他的那个aha woman  
[00:21:13] 其实对于我来说  
[00:21:14] 我第一个航母问其实比较早  
[00:21:16] 就是我们做出text complete的时候  
[00:21:18] 其实对于我呃平常编程的时候就已经挺有用的  
[00:21:22] 因为我平常用的现在有很多AI terminal很火  
[00:21:26] 但是就AI命令行很火  
[00:21:27] 但实际上就是那些命令行不如就是很多啊  
[00:21:31] 传统的命令行做的就是来流畅  
[00:21:33] 但是传统命令行那些app很多时候并没有  
[00:21:35] 就是AI integration  
[00:21:36] 然后很多时候你去写脚本的时候会很烦  
[00:21:39] 但是我们做出text composition的时候  
[00:21:41] 我完全可以就是说写完一堆代码  
[00:21:43] 然后我要去发一个gets commit的时候  
[00:21:45] 我直接就是说我是在命令行里面输入at pb comments  
[00:21:49] 然后它就会自动把这个整个commit message写好  
[00:21:53] 然后我enter就可以发个commit诶  
[00:21:55] 这要不要稍微展开讲一讲  
[00:21:56] 就这是什么样的feature  
[00:21:57] 因为刚开始我没有介绍到哦  
[00:21:59] OKOK我们PV就是开发流程  
[00:22:01] 大概是说我们先把究极操作系统  
[00:22:04] 这个用户数据到就是说有一个比较好的memory系统  
[00:22:07] 这一套做出来了  
[00:22:08] 然后我们做出这套系统出来之后  
[00:22:10] 我们其实在工程上就有一个类似  
[00:22:12] 就是framework  
[00:22:14] 你都会有一个就是比较好的一个markdown document  
[00:22:16] 这个markdown document它是会适时更新的  
[00:22:19] 包括这个用户的职业  
[00:22:20] 它包括用户就过去几天做了什么  
[00:22:22] 他也包括用户过去几秒钟  
[00:22:24] 几分钟做了些什么事情  
[00:22:26] 然后离用户就是说现在在做事情越近  
[00:22:29] 他那个granularity  
[00:22:30] 他那个就是颗粒度会更好  
[00:22:32] 就是有更细对更细  
[00:22:35] 所以说我们PAPAGENT一直会有这个context  
[00:22:38] 然后我们有了这对context之后  
[00:22:40] 我们其实在做的事情就是我们在寻找应用场景  
[00:22:44] 然后我们找到第一个就是说比较好的应用场景  
[00:22:47] 就我们可以在操作系统任何一个地方去做一个  
[00:22:50] 类似自动补全auto complete  
[00:22:52] 就比如说你在发微信的时候  
[00:22:54] 你可以就是说在你的文字框里面输入  
[00:22:56] 就是at pb  
[00:22:57] 这是个激活词  
[00:22:58] 然后后面就是输入一个比较简短的一个  
[00:23:01] Instruction  
[00:23:01] 或者说prompt  
[00:23:02] 就比如说你可以说你也可以不输入  
[00:23:04] 也可以不输入  
[00:23:05] 他就会猜你  
[00:23:06] 在这个时候你艾特我就找我了对吧  
[00:23:08] 对你不输入  
[00:23:09] 他也会猜一猜  
[00:23:10] 你此刻找我是要我来干嘛  
[00:23:12] 对  
[00:23:13] 因为他有这个context  
[00:23:14] 比如说有一个同事过来  
[00:23:15] 可能我不需要对他说什么  
[00:23:17] 就一个眼神他就懂了  
[00:23:18] 为什么我在找他  
[00:23:19] that's great aractually对  
[00:23:20] 就比如说你很多时候你和你的就是工程师  
[00:23:23] 你并不希望就是描述  
[00:23:24] 你只要点一下屏幕  
[00:23:26] 就你指下屏幕  
[00:23:26] 他就知道就是看这对  
[00:23:28] 看这他一看就哦就这个问题对嗯对  
[00:23:31] 然后当时Paperboy已经差不多达到这个效果  
[00:23:34] 所以说就不管你在回微信的时候  
[00:23:36] 做任何事情的时候  
[00:23:37] 他都会就是适时的有这个context  
[00:23:39] 然后对于我来说的话  
[00:23:40] 就是说在命令行里面  
[00:23:44] 然后他可以直接把整个pr description  
[00:23:47] 都给你做出来  
[00:23:48] 然后很多时候我发现他那个pr  
[00:23:50] 实际上会比cursor或者说hot q  
[00:23:52] 传统的那些就是会好  
[00:23:54] 因为很多时候我开发一个  
[00:23:56] 就比如说比较大的feature  
[00:23:58] 或者说就是一会在和coco打交道  
[00:24:00] 一会我在微信里面和john去发什么消息  
[00:24:03] 然后一会我在浏览器里面去做research  
[00:24:05] 其实我也可以把这所有的这个context  
[00:24:07] 都聚合在一起  
[00:24:08] 然后并以一个pr的形式去给我做这个draft  
[00:24:11] 然后我会发现就他这个对我去做什么事情的  
[00:24:15] 这个理解程度  
[00:24:16] 会比就是任何GG单应用context的这个的这种  
[00:24:20] Agent或者AI会好很多嗯  
[00:24:23] 还有吗  
[00:24:24] 我自我怀疑我有ADHD  
[00:24:25] 然后我在工作的时候很容易就是分心  
[00:24:28] 我经常就是在那个talk扣的时候  
[00:24:31] 旁边会看hacker news  
[00:24:32] 然后hacker news如果有什么比较有意思的article  
[00:24:35] 我可能就是点那个article  
[00:24:37] 然后点到20  
[00:24:37] 我看了30分钟回来  
[00:24:39] 就是COLO  
[00:24:39] 可能已经结束了十几分钟了  
[00:24:41] 其实对于这种情况  
[00:24:42] 就是我  
[00:24:43] 我记得我当时是我每天晚上就是会让peer boy  
[00:24:46] 就类似给我一个report  
[00:24:47] 就说我今天到底有多efficient  
[00:24:49] 我让他回去  
[00:24:50] 就是相当于骂我  
[00:24:51] 我什么时候就是不够高兴  
[00:24:52] 我什么时候分神了  
[00:24:53] 我觉得对于我来说  
[00:24:54] 就是我平常工作的时候  
[00:24:56] 当我知道就是pp在盯着我工作的时候  
[00:24:58] 我会效率更高啊  
[00:25:00] 就是不是  
[00:25:01] A large portion of my job  
[00:25:03] Now is to use different products  
[00:25:06] And and also to do research and talk to people  
[00:25:08] Unfortunately  
[00:25:09] Can't cold as much as i used to anymore  
[00:25:11] But you know payment boy is great  
[00:25:13] Because it actually keeps all that difference like information  
[00:25:18] Granularity  
[00:25:18] Sources in like in in this head right  
[00:25:21] And so like when i wanna go learn about something  
[00:25:24] When i wanna like for example  
[00:25:26] 呃  
[00:25:26] 去学习微信的历史  
[00:25:28] 还有各种不同的network effects  
[00:25:30] Businees  
[00:25:31] Um  
[00:25:32] You know sort of the successes and failures after the research  
[00:25:35] I want to actually connect a bad to Paperboy at that point  
[00:25:37] I really have a bunch of  
[00:25:39] Just like things is happening in my head  
[00:25:41] And i need something to kind of like help me read it through  
[00:25:44] Yeah  
[00:25:44] It's like electing the dots  
[00:25:46] Yeah  
[00:25:47] Yeah  
[00:25:47] And then even tell me  
[00:25:48] Wait have you thought about this  
[00:25:49] Real quick  
[00:25:49] You know you tried this  
[00:25:51] You know  
[00:25:52] Maybe a couple of month ago  
[00:25:53] And this is the product form um  
[00:25:55] And these are the problems that you recognize the product  
[00:25:57] Right like  
[00:25:57] I know about these things  
[00:25:59] But there when you're doing like that  
[00:26:01] Sort of thinking across difference planes  
[00:26:05] You can do it  
[00:26:07] Manually  
[00:26:07] I should just send myself in from the  
[00:26:09] The  
[00:26:09] You know piece of paper  
[00:26:10] I can sketch it out  
[00:26:11] But it's a lot faster to be  
[00:26:14] Would have a very small model that knows me to help me through that process  
[00:26:18] 诶  
[00:26:19] 这里有一个例子嘛  
[00:26:20] 就是最近一次给你这样的inspiration或者一个  
[00:26:23] 所以呃i mean typer boy  
[00:26:25] We started working on this  
[00:26:26] New the latest interface  
[00:26:28] Two weeks ago  
[00:26:28] It was um  
[00:26:30] So i'm talking a lot about problems  
[00:26:31] We had for example  
[00:26:32] If you're shipping pepperboard to vc  
[00:26:35] Nbc is definitely part of our cp  
[00:26:36] They want a personal cm module  
[00:26:38] They want like meetings coming up module  
[00:26:41] The ones like deals of the quarter or deals from module  
[00:26:44] They want to keep track of everything  
[00:26:46] That's happening across all other performer companies  
[00:26:48] They want to keep track of their relationship to l peace right  
[00:26:51] And so maybe you can ship like a sidebar  
[00:26:54] Where you have these like existing modules in place  
[00:26:56] But then any questions like  
[00:26:58] Okay  
[00:26:58] We know this sting works for operators  
[00:27:00] For founders for real estate salesman  
[00:27:03] They all need a different sidebar  
[00:27:06] So what do we do do we ship these things as skills  
[00:27:09] As plugins as recipes right  
[00:27:13] And allow the user to like pick  
[00:27:15] Which one they want to add into the product h  
[00:27:18] 所以你在思考这个问题  
[00:27:19] That don't make paper  
[00:27:20] boy也当doesn't make a lot of sense to me right  
[00:27:22] So a pip boy went out to me that it was sort of like what application  
[00:27:29] Do we use that is  
[00:27:31] What you obviously had needed list  
[00:27:33] But it's infinite list  
[00:27:35] But it's actually not annoying  
[00:27:36] And then it came back to sort of the  
[00:27:38] I am idea  
[00:27:38] Which is when you think about uh  
[00:27:40] What's going on our eye message in wechat today  
[00:27:43] Uh  
[00:27:43] Which are especially in china  
[00:27:44] There are contacts  
[00:27:45] And there are a bunch of group chats  
[00:27:47] And then there are a group chats  
[00:27:48] Where is sort of like  
[00:27:49] Maybe you have like three people  
[00:27:50] Okay  
[00:27:51] It's just three people  
[00:27:52] But like your earth  
[00:27:53] Three people people can have four group chats for different topics  
[00:27:55] Yeah  
[00:27:55] It's actually a very intuitive way for people to  
[00:27:58] Organize their topics  
[00:28:00] And things are going on actually  
[00:28:02] 我们每一期播客会拉一个新的group  
[00:28:03] Yeah  
[00:28:04] yeah好  
[00:28:04] 每个group里面是固定的几个  
[00:28:06] 因为经常好几期播客在同时做后期的处理啊  
[00:28:09] 然后一开始发现在一个群里面会超级混乱  
[00:28:11] 所以每次我们开一个新的播客  
[00:28:13] 就开一个新的group  
[00:28:14] 大家同时进这个新group  
[00:28:16] Yeah  
[00:28:16] And the great thing about i am is  
[00:28:18] 你不在那个group里聊天了  
[00:28:20] 他就被推掉了  
[00:28:21] 你也可以选择右键或者滑一下那个隐藏right  
[00:28:25] I i did all the time  
[00:28:26] So my wechenroll like this inbox  
[00:28:28] Uh  
[00:28:29] So that was kind of inspiration  
[00:28:31] We know we also need an inbox feature  
[00:28:35] So what if we don't design an inbox feature  
[00:28:37] We just turn  
[00:28:39] What is the thing that itself is an inbox  
[00:28:43] It's an i am  
[00:28:44] so that's kind of how the latest interface came about对  
[00:28:46] 所以其实我们在讲的时候  
[00:28:47] 如果大家没有用过Paperboy  
[00:28:49] 可能就需要一些脑补啊  
[00:28:51] 就我们已经安利了非常多Paperboy  
[00:28:53] 与众不同的功能特性  
[00:28:55] 以及很独特的一些这个交互的理念和设计  
[00:28:59] 那正好也在这里  
[00:29:00] 我们来讨论一下  
[00:29:01] 就是其实像我们刚才讲到的  
[00:29:03] 就是capture  
[00:29:04] 所有的context这是一个共识  
[00:29:06] 大家都会做  
[00:29:07] 然后我们刚才提到的一些这个新的交互的范式  
[00:29:10] 或者一些思考  
[00:29:11] 我觉得其实如果他真的make sense  
[00:29:14] 我觉得大家也会很快的追上来啊  
[00:29:17] 补上来  
[00:29:17] 所以想问问二位怎么看待竞争  
[00:29:20] 就你们觉得最主要的竞争对手是谁  
[00:29:22] 以及你们如何  
[00:29:23] 这个在竞争里面保持持续的优势和差异  
[00:29:26] Only two that matters today are open ai and anthropic  
[00:29:30] Everybody else is behind them right  
[00:29:32] And they have all the advantages  
[00:29:34] They actually own a models  
[00:29:36] Anthropic on new computer now  
[00:29:38] And they have great distribution  
[00:29:40] All  
[00:29:41] We can pray for is  
[00:29:43] We're like closer  
[00:29:44] You know where we have some edge in taste  
[00:29:48] You know where we beat them to you know  
[00:29:50] Sort of this new interface  
[00:29:52] And all that is for it's for individuals  
[00:29:55] And and proexperience  
[00:29:57] That's not go away  
[00:29:58] But then also the second thing is enterprise um  
[00:30:00] They were definitely want to go into enterprise  
[00:30:02] I mean  
[00:30:02] It's where the money is  
[00:30:04] 我一开始其实想做的第一个产品是AI slack  
[00:30:07] But that was our answer  
[00:30:08] Uh initially to what to build  
[00:30:11] If the best way to work with agents  
[00:30:13] Haven't been in land yet  
[00:30:14] 呃  
[00:30:14] 所以这也是现在非常热门的一个这个赛道  
[00:30:17] 就是有很多的产品都在尝试解决  
[00:30:19] 当agent进入团队以后  
[00:30:21] 我们应该build一个什么样的产品去工作  
[00:30:23] 所以你怎么看  
[00:30:25] 现在市场上一些这个大家讨论比较多的产品  
[00:30:28] 比如说SLOCK  
[00:30:29] Monica  
[00:30:30] MOX等等等等啊  
[00:30:32] 有没有你想讲的  
[00:30:33] Well  
[00:30:34] First of all  
[00:30:34] I love slock  
[00:30:35] I think richard is brilliant has a great background  
[00:30:39] His cold fund is a great  
[00:30:40] And now they're building up a product team  
[00:30:41] As well  
[00:30:42] The hard part about ai slack  
[00:30:44] And this is for my personal pub  
[00:30:47] How do you get enterprise to switch  
[00:30:49] And i slack the business one of them  
[00:30:50] Makes sense is you have to sell it to a team  
[00:30:53] Yeah  
[00:30:53] It's a team  
[00:30:54] That's paying for it and for enterprise  
[00:30:57] If there is a way to export opafter data from slack  
[00:31:00] And and import it into slack  
[00:31:02] And one to one experience  
[00:31:03] Then maybe can work  
[00:31:04] And but you you know you still have to build a bunch of connectors  
[00:31:08] And like integrators for all the other data  
[00:31:10] The enterprise has  
[00:31:11] Yeah  
[00:31:12] Step in for work is scolong way  
[00:31:13] The second thing is a slacks  
[00:31:16] Honestly  
[00:31:16] Not a great product  
[00:31:18] You know uh like if you just try to build interface  
[00:31:21] That's similar to slack with channels and threats to me  
[00:31:26] I don't enjoy using it  
[00:31:27] I still well  
[00:31:29] You know obviously at at a skill  
[00:31:31] You kind of have to switch to it  
[00:31:32] Because nothing better excess right now  
[00:31:34] But it's not enjoyable product to use  
[00:31:36] So that's all on the on the user side  
[00:31:37] And getting adoption side  
[00:31:39] And then there's the agents as jeet said  
[00:31:41] We don't believe that you know in the learning rates of the agents  
[00:31:46] If the only sources study  
[00:31:48] Gets for uh understanding  
[00:31:50] How to work with people comes from the messages  
[00:31:53] You sent to that people with jobs are busy  
[00:31:57] They do not have time um to care about training agents  
[00:32:01] They expect things to work for them out of the box  
[00:32:04] They expect the problem to keep getting better um  
[00:32:08] So and the reason we went away from slack is that  
[00:32:11] It's just like the agency  
[00:32:13] Slack is still  
[00:32:14] We need more context for them to learn  
[00:32:16] You know naturally cool  
[00:32:18] 我觉得SC其实还是有蛮多  
[00:32:20] 就是network effect  
[00:32:21] 就像前面这样说  
[00:32:22] 来阻止  
[00:32:23] 就是他们被新的那个被新的player去替代掉的  
[00:32:27] 就比如说slack  
[00:32:27] 它其实还有一个功能叫external connections  
[00:32:29] 目前就是所有比较认真的公司  
[00:32:32] 其实都会用slack  
[00:32:33] 然后公司和公司之间的交流  
[00:32:34] 其实现在很大程度上并不是email  
[00:32:37] 而是通过excee connections去进行  
[00:32:39] 然后这个是很难被替代的  
[00:32:40] 因为我觉得下次肯定还有就很多其他的这种呃  
[00:32:43] integration方面的这些network effect  
[00:32:45] 就和现在微信一样  
[00:32:46] 让他们到一个就是某种程度上  
[00:32:48] 不可替代的一个方式  
[00:32:50] 然后相比就是如果你去把Agent呢作为一个确实  
[00:32:53] A layer above  
[00:32:54] 更加就是在OS层面  
[00:32:56] 或者说和slack  
[00:32:57] 形成一个互补形式的一个东西的话  
[00:33:00] 我觉得反而会有更好的一个这个adoption story  
[00:33:03] 所以这是你们在做的事情吗  
[00:33:04] 就是尝试去和slack有一些互补  
[00:33:07] We are we assumed that initially  
[00:33:10] If you try to go in enterprise  
[00:33:11] It will be communicating on slack um  
[00:33:13] If you're building aa slack  
[00:33:14] Right now  
[00:33:14] You can't really try to sell ad thing to a team  
[00:33:17] Larger than maybe fifty people  
[00:33:18] How much it would take for them to switch off a slack  
[00:33:21] It'll be a bit of work  
[00:33:22] And it makes more sense again to bring the agents to  
[00:33:26] Where people already work um  
[00:33:27] Instead of trying to replace and build everything from scratch  
[00:33:30] 我只有注意到这个Paperboy  
[00:33:32] 目前的官网啊  
[00:33:33] 产品还没有发布  
[00:33:34] 但是里面放了一篇blog post  
[00:33:36] 然后这个标题叫做the last interface  
[00:33:39] 然后在那篇blog里面其实有提到这个five  
[00:33:42] Kinds of speed  
[00:33:43] 有五种不同的速度  
[00:33:45] 可以稍微展开一下  
[00:33:46] 我理解这背后好像是在讲  
[00:33:48] 你们如何理解今天的这个context layer  
[00:33:51] 还有整个memory system等等  
[00:33:53] Yeah  
[00:33:53] I want going into too much detail  
[00:33:55] Because actually the choice of you  
[00:33:57] Saying five isn't because we only have like five layers  
[00:34:00] It's just because that almost like a sensible uh  
[00:34:03] Categation  
[00:34:04] The boring things like if you think about  
[00:34:07] Okay  
[00:34:07] So in sf um  
[00:34:09] There is a nonprofit called the lg nail foundation  
[00:34:12] And uh  
[00:34:13] It's found this stuart brand has published something  
[00:34:15] Called hae layers  
[00:34:16] So it's sort of like at the top  
[00:34:19] It's like fashion  
[00:34:19] And then just like commerce  
[00:34:21] Politics  
[00:34:22] Uh or governance  
[00:34:24] And then infraa  
[00:34:25] And then like uh civilization like nature  
[00:34:27] And these are six paces that changes at different velocities  
[00:34:32] So fashion  
[00:34:32] Obviously changes  
[00:34:33] The fastest to nature  
[00:34:34] You know our understanding is that it doesn't really change  
[00:34:37] Right physics  
[00:34:38] And the world is made up of these kind of different places  
[00:34:41] And sort of all have a relationship with each other  
[00:34:43] And they you know the reflexive relationships  
[00:34:45] Between a every layer  
[00:34:47] And a largely to make up our society  
[00:34:49] I have been kind of fascinated with that since high school  
[00:34:52] And it's made it  
[00:34:54] Kind of its influenced definitely  
[00:34:55] My world view of like  
[00:34:56] What is the world that we live in both the natural and social sites  
[00:35:00] And um  
[00:35:02] You know when i think about  
[00:35:03] What's actually efficient and working skill  
[00:35:05] Um for representing this world that we live in in the agents world  
[00:35:10] You need these different  
[00:35:11] You know pace layers too  
[00:35:12] 咿呀呀  
[00:35:13] 所以还蛮有趣的  
[00:35:14] 那什么会对应着  
[00:35:16] 比如说nature不变的是没有对应着  
[00:35:18] like fashion是一直在变的  
[00:35:20] 你觉得对于产品来说  
[00:35:22] 如果你把就是说用户做这些task的那个  
[00:35:25] 长度去呃  
[00:35:26] 做一个分类的话  
[00:35:27] 其实会有蛮多不同的种类  
[00:35:29] 就比如说用户在微信上回一条消息  
[00:35:32] 他只需要一秒钟或者说十秒钟  
[00:35:34] 然后我们就这是spectrum的一端  
[00:35:36] 然后spectrum的另一端  
[00:35:37] 可能是说用户去读十个非常非常长的一个report  
[00:35:41] 然后去做一个business decision  
[00:35:43] 去做一个决策  
[00:35:44] 然后这个可能要花个几个小时  
[00:35:46] That's probably like closer to the left side to the long side  
[00:35:49] Is more like over month  
[00:35:51] Yeah  
[00:35:51] like over over嘛呀  
[00:35:53] 就basically有有个spectrum  
[00:35:54] 然后我们认为就这个spectrum  
[00:35:56] 我觉得它每一段都会去背这个  
[00:35:58] like some kind of AI h去augment或者说自动化掉  
[00:36:02] 但是每一端他们需要去做的事情  
[00:36:03] 其实不一定是一样的  
[00:36:05] 如果你要去自动化  
[00:36:06] 就是说用户回复微信的这个task的话  
[00:36:08] 你有可能最好的form factor  
[00:36:10] 是说你点到那个微信的回复界面  
[00:36:12] 你会自动去pop一个auto complete  
[00:36:14] 这个是我们已经在做的  
[00:36:15] 但是你随着这个time horizon就越来越长  
[00:36:18] 其实说你产品形态就会越来越不确定  
[00:36:21] 你去自动化用户一个几个小时task  
[00:36:23] 这个最好的form factor是什么  
[00:36:25] 这个其实就目前还是一个  
[00:36:27] 非常值得被探索的一个区域  
[00:36:29] 我们也很感兴趣  
[00:36:30] 但其实在录这一期播客之前  
[00:36:32] 我和Paperboy的团队也有一些交流啊  
[00:36:34] 然后发现团队里面好几个成员都有讲  
[00:36:36] 说  
[00:36:37] 他们认为每次和JM沟通的时候  
[00:36:39] 感觉不到他是04年的  
[00:36:41] 就觉得他有超越年龄的这个成熟  
[00:36:44] 我其实也有这样的感觉啊  
[00:36:45] 我想就是问一下  
[00:36:46] 这样你觉得自己的这样的这个状态  
[00:36:49] 它是怎么来的  
[00:36:50] 是因为你过去做了什么  
[00:36:52] 或者看了什么  
[00:36:53] 或者被什么激发激励  
[00:36:55] I think i'm still a pretty childish person  
[00:36:58] Especially with chat around  
[00:36:59] You know we have a lot of fun together  
[00:37:02] I think you're old ha ha ha  
[00:37:04] I think for the team at least  
[00:37:06] I definitely just have a passion for business  
[00:37:08] You know we are trying to do something very hard  
[00:37:11] In a very short amount time  
[00:37:17] 这要怎么做到呢  
[00:37:19] 这个呃失易行难  
[00:37:20] 我made that starts from me  
[00:37:22] Like my number one job is to bring  
[00:37:27] You know to the team  
[00:37:29] What like define  
[00:37:30] What success looks like  
[00:37:31] And we will make sure that the context  
[00:37:34] Every person have about their goals  
[00:37:36] And you know  
[00:37:36] How they're actually operating or complete  
[00:37:39] And um accurate actually even for me  
[00:37:41] The best part of being able to start  
[00:37:43] A company is to get to learn  
[00:37:45] So much of what i've always wanting to explore  
[00:37:47] And just understand about the world  
[00:37:49] And that curiosity has probably been  
[00:37:53] Biggest driver for mainstsince high school  
[00:37:55] You know between high school and college and other a couple of internships  
[00:37:58] And all that are at different companies  
[00:38:01] I just do different type of problem  
[00:38:04] Solving activities  
[00:38:05] And then million obviously  
[00:38:07] We started in the b to b business right selling  
[00:38:10] Yeah  
[00:38:11] The web performance  
[00:38:12] You know pr bots to large enterprises  
[00:38:15] And then you know  
[00:38:16] We learns like that is a difficult business to scale  
[00:38:19] We as twenty year olds are not good at you know  
[00:38:22] Skilling up of enterprise relationships  
[00:38:25] So since then i think i i on this trajectory  
[00:38:27] I'm just trying to learn about  
[00:38:28] Okay  
[00:38:29] What are the markets that actually makes sense for different players  
[00:38:35] And the way i like learns is not just for startups  
[00:38:37] But across different business scales to like founder market fit  
[00:38:41] Yeah  
[00:38:42] Team team market fit um  
[00:38:44] So i think market picking one of the most important  
[00:38:47] If not the most important and trait of a founder early on  
[00:38:50] Just making sure that you understand what you are going into  
[00:38:53] Where are all the leverage points  
[00:38:55] You know where are all  
[00:38:56] Sort of the challenges coming down on you  
[00:38:58] And then you can actually go build a team  
[00:39:00] And then it's a prole experience  
[00:39:02] You know funding customers technology  
[00:39:04] 所以这里有什么可以分享的吗  
[00:39:06] 就是如何去choose the market  
[00:39:08] The right market  
[00:39:09] Yeah  
[00:39:10] I think about to say a bunch of common sense again  
[00:39:12] But it has to be big enough  
[00:39:13] And this big isn't just dollar sign  
[00:39:17] But how sustainable is the market  
[00:39:19] And that skill has to keep increasing  
[00:39:21] So your team can continuously develop your products and your market position  
[00:39:27] Across the decade  
[00:39:28] So when i look at you know the most successful products in history  
[00:39:31] It's never a single product  
[00:39:33] It's actually sort of like a product  
[00:39:35] Lineup where the expectation is when you build a stain  
[00:39:39] It's gonna take maybe a decade forward to get to a form where  
[00:39:42] It's really mouse consumer or everybody's using it  
[00:39:45] Yeah  
[00:39:45] That that's the first thing  
[00:39:47] You gotta start with the problem close to you  
[00:39:48] It's all just sort of like it to me  
[00:39:49] A method of understanding market  
[00:39:52] But then you need a lot of history to be able to understand  
[00:39:54] If the business dynamics  
[00:39:55] You know the the economics are actually favorable  
[00:39:58] And there there have been success cases in the past  
[00:40:01] Or not  
[00:40:01] Yeah  
[00:40:02] There's so many details  
[00:40:03] And i think i am just barely scratching the surface  
[00:40:05] Yeah  
[00:40:06] Paper bois  
[00:40:06] Just my chance kind of prove out  
[00:40:08] What i know  
[00:40:09] Yeah  
[00:40:10] Paperboy应该是第一次做CEO啊  
[00:40:12] 因为上一家公司是扣房的对  
[00:40:14] 所以做CEO之后  
[00:40:16] 你觉得自己最大的变化是什么  
[00:40:19] Man's hard  
[00:40:20] I got own everything  
[00:40:21] I mean a cofounder  
[00:40:22] You  
[00:40:22] You definitely feel that too  
[00:40:23] I got frustrated when an engineer for example  
[00:40:26] Waste like an afternoon  
[00:40:28] But ceo i am actually a personally can cause to company  
[00:40:31] The most amount of money  
[00:40:33] Because i have so much leverage right  
[00:40:35] If i say  
[00:40:35] We go do this  
[00:40:36] And that is actually not a good idea for like like  
[00:40:39] Just it's the position where literally all of your ideas  
[00:40:42] Can have such a large cost on and rewords  
[00:40:45] And then as the team skills obviously  
[00:40:48] Who do actually to hire  
[00:40:49] You know where did they come from  
[00:40:51] And then once start hired  
[00:40:52] How do you who you know continuously improve together  
[00:40:56] Forty individual  
[00:40:57] And for the team um  
[00:40:59] You know making sure  
[00:40:59] Every person's obviously on the road that they they deserve  
[00:41:02] I feel like these are basic management skills  
[00:41:04] This is basically  
[00:41:05] My first time as manager too  
[00:41:06] So allow that i have to figure out on the spot  
[00:41:09] How do you give performance reviews  
[00:41:12] How do you have one on once  
[00:41:13] How do you make sure that you know  
[00:41:15] Sometimes uh  
[00:41:16] I have to just talk to the team leader right  
[00:41:18] And not to every one in micromanage  
[00:41:20] 那你是从哪里来学这些这个管理技巧  
[00:41:24] 刚才提到怎么开会  
[00:41:26] 怎么做  
[00:41:26] one one怎么做  
[00:41:27] performance review是用什么方式在学呢  
[00:41:30] before Paperboy的ah one stint  
[00:41:33] Ahead were actually stayed a biologer company with a manus  
[00:41:36] A man has been pn  
[00:41:38] Pn is an amazing amazing c to i mean  
[00:41:40] I haven't worked with any other  
[00:41:41] You know real engineering managers  
[00:41:43] But he is a great engineering manager  
[00:41:45] And we've had the opportunity  
[00:41:47] When i managed to have a couple one of the ones  
[00:41:48] Where i just ask them  
[00:41:49] All  
[00:41:49] The questions i want to ask well  
[00:41:51] How do you organize everyone thing male  
[00:41:53] And then also spend time just like reading  
[00:41:55] I think the best management book  
[00:41:56] Have ever written still  
[00:41:57] Just like high output management by any grove uhand then  
[00:42:00] Then horowitz  
[00:42:01] You know he has to the thing  
[00:42:03] Hard thing about the hard things  
[00:42:05] And then bill campbell  
[00:42:06] The trillion dollar coach  
[00:42:07] Great biography  
[00:42:08] And uh  
[00:42:10] I got myself a ceo coach  
[00:42:11] We made it weekly for like an hour  
[00:42:14] That's helped me a lot especially like the first few cause  
[00:42:16] Just helping me having a space  
[00:42:19] sort of to talk about all of the specific problems that i have嗯  
[00:42:22] 你怎么找到他的UINDUSTRIINTRO  
[00:42:24] Okay  
[00:42:25] Yeah  
[00:42:25] Uh  
[00:42:25] It's actually the same coach  
[00:42:26] Fourty estor two  
[00:42:28] 可以  
[00:42:28] 这个大概介绍一下他是谁吗  
[00:42:30] Yeah  
[00:42:30] It's like a the coach youself  
[00:42:32] Uh  
[00:42:32] She was an xvc executive  
[00:42:34] And like a large coa  
[00:42:35] Bunch of large corporations for many years  
[00:42:37] And she's like an expert for kind of first time ceo coaching  
[00:42:41] And i never tried getting a therappss  
[00:42:44] Before cause i never like believed in therapy  
[00:42:47] You know can learn about how therapies work  
[00:42:49] Right  
[00:42:49] You just kind of go in and talk about your emotions  
[00:42:51] But a coach is so much better  
[00:42:52] Because you can't obviously talk about your emotions  
[00:42:55] But then you can actually also talk about business  
[00:42:57] You can talk about everything  
[00:42:58] That's happening the business and talk you  
[00:43:00] You know it's confidential  
[00:43:01] Also  
[00:43:02] It's been really fun to use Paperboy  
[00:43:04] Oh with the coaching  
[00:43:06] Cause cause Paperboy listens to the cause  
[00:43:09] And it can actually help me follow up of things  
[00:43:12] Ead i committed to doing on cause  
[00:43:13] And organizing everything u  
[00:43:15] 所以你们怎么看  
[00:43:16] 比如说在今天  
[00:43:17] 因为一开始你们说有十个人对吧  
[00:43:20] 但其实今天不是每个团队都有那么多人的  
[00:43:23] 你们的其实这个team size并不小  
[00:43:26] 嗯所以我也比较好奇  
[00:43:27] 就是在你们看来  
[00:43:28] 在今天有那么多的工具AI agent的情况之下  
[00:43:32] 去build一个团队  
[00:43:34] 和过去我们做一个产业或产品团队  
[00:43:36] 又有哪些特别大的变化在发生  
[00:43:39] If you try to make  
[00:43:40] It's serious infraum structure  
[00:43:43] Build out unique people  
[00:43:44] Who understanding for a  
[00:43:45] I think we hired two kinds of people on engineering side  
[00:43:49] One is like Jett  
[00:43:50] Who are like young high iq  
[00:43:52] Creative prototypes of out of every problem  
[00:43:54] He sees  
[00:43:55] And then second kind is like you gota be real solid  
[00:43:58] Which should do you gottto understand the systems  
[00:43:59] You gota understand os  
[00:44:01] So we hired this guy out aw  
[00:44:03] Who worked on  
[00:44:04] Like windows kernels for you know the aabbs like infrah for the running winner  
[00:44:09] I don't think dance  
[00:44:10] Gonna go away  
[00:44:11] Anytime  
[00:44:11] Soon the the human experts  
[00:44:13] 其实这个呃建的现在大一对吧对  
[00:44:16] 就我们看到硅谷有一些公司  
[00:44:17] 比如POONTEER直接给高中生offer  
[00:44:20] 让他们不要读大学了  
[00:44:21] 直接工作  
[00:44:22] 因为认为在AI时代不需要大学了  
[00:44:25] 那很显然其实Jett 也是优秀的这个大一学生  
[00:44:28] 但你也在Paperboy 是 founding engineer  
[00:44:31] 那你为什么现在还要读大学啊  
[00:44:33] Is called chinese parents  
[00:44:35] 意义的话  
[00:44:35] 其实对于大部分人来说  
[00:44:36] 大学还是能提供非常大的意义的  
[00:44:38] 因为至少我在CMU这边看见  
[00:44:40] 就大部分其实呃和我同龄的人  
[00:44:42] 他们其实并不是很确定未来想要做什么事情  
[00:44:45] 然后你在不确定的情况下  
[00:44:47] 就是你可以做的是什么  
[00:44:48] 你可以提升你自己的就是technical能力  
[00:44:50] 上大学是个比较好的一个选项  
[00:44:53] 就学业只会占你就相对比较少的一个时间  
[00:44:55] 你大部分其他时间就是说是你自己决定的  
[00:44:58] 然后相当于4年的时间去做这个exploration  
[00:45:02] 然后这个4年的时间其实是对于大部分来说  
[00:45:04] 会是比较有用的  
[00:45:06] 但是同时就如果你在上大学的时候  
[00:45:09] 已经很确定你想要做什么事情  
[00:45:11] 然后并且就是说你做事情这个方面确实机会  
[00:45:14] 我觉得辍学也是一个理性的选择  
[00:45:16] 对这个john你作为一个非常年轻的founder  
[00:45:19] 也是first time founder  
[00:45:20] 你怎么吸引到同学们愿意加入你的  
[00:45:24] 就是你要怎么说服大家  
[00:45:26] 是的这什么方面吸引到我  
[00:45:28] 你关注到我说  
[00:45:29] 因为对大家来说  
[00:45:30] 职业选择是非常重要的  
[00:45:32] 这个人生投资嘛  
[00:45:33] 很多时候你选一个founder  
[00:45:34] 也是你有intercept  
[00:45:36] 你有slope  
[00:45:37] 然后很多时候slope比intercept重要很多  
[00:45:40] 然后我觉得这样是一个就是high slope的founder  
[00:45:43] 呃  
[00:45:43] 怎么说  
[00:45:44] 就是他现在就如果你看他的这个  
[00:45:46] track record的话  
[00:45:47] 他现在就差不多比我大  
[00:45:49] 所以相当于他就是在一个很小的时间内  
[00:45:52] 就是说实践了特别多比较厉害的事情  
[00:45:54] 然后就这一定程度上它是比较呃就比较有agency  
[00:45:59] 然后就是他这个可以很快的去学习  
[00:46:01] 然后并且可以去做非常多的新事情  
[00:46:03] 然后对于一个创业者来说  
[00:46:05] 这个arguably是最重要的一个quality  
[00:46:07] 就是说你得要能你头脑清醒  
[00:46:09] 你得要能就是很快的去适应各种的情况  
[00:46:12] 就首先你得要认为他是一个就是good founder  
[00:46:15] 对于我来说  
[00:46:16] 就首先我和john已经就是工作的比较久  
[00:46:19] 所以说就是我在和他合作  
[00:46:20] 我有比较高的confidence  
[00:46:21] 说就是我们可以就是比较顺畅的合作  
[00:46:24] 然后这样他也有不错的research engineering  
[00:46:27] 甚至product这个taste  
[00:46:28] 然后我觉得就说和他在工作的过程中  
[00:46:31] 我可以就是吸取很多这种经验  
[00:46:32] 然后让我个人也有更好的成长  
[00:46:35] 我个人觉得这样还是就算比较  
[00:46:37] 就是charismatic的一个人哦  
[00:46:40] 大型表白现场  
[00:46:42] PRECI的钱一样  
[00:46:44] 所以这样你自己怎么看  
[00:46:45] 你有没有就是有一些方法被你抽象总结出来  
[00:46:49] 比如你现在去而PROACH一个新的candidate  
[00:46:52] 你会有一些什么样的方法去说服他  
[00:46:54] I treat every kind of the individually  
[00:46:56] And uh  
[00:46:57] There's not like a square destic too  
[00:46:59] It has to be mutual  
[00:47:00] I  
[00:47:00] I never like to sell the company to a candidate like art cell  
[00:47:04] And now recruiting is one thing  
[00:47:07] What's more important is about my reliability  
[00:47:10] I think  
[00:47:11] And that's the thing i actually pay a lot of attention to  
[00:47:13] It's just like after i recruit somebody  
[00:47:15] Can i actually deliver  
[00:47:17] What i tell them  
[00:47:18] Can i carry that  
[00:47:19] And be able to make sure that i deliver on  
[00:47:22] You know what the team needs time and time again  
[00:47:24] You gotta pick people work grades man  
[00:47:27] You can't talk to mediocre people  
[00:47:29] And and you can tell out from the conversations  
[00:47:31] As well  
[00:47:31] Or of passwor  
[00:47:32] And what's especially important is like the past life  
[00:47:35] Decisions  
[00:47:36] I really like to learn about you know if they're older  
[00:47:38] They have a decades  
[00:47:39] Sort of of decisions behind them  
[00:47:41] and嗯you can really learn a lot  
[00:47:42] Because you can't you can't fake that  
[00:47:44] 可不可以分享一下你们最喜欢用的这个AI产品  
[00:47:48] 除了Paperboy  
[00:47:50] Yeah  
[00:47:50] Still love cursor man  
[00:47:51] I still don't use codex  
[00:47:53] 我特别喜欢codex  
[00:47:55] Yeah  
[00:47:55] Coser has always been a great inspiration  
[00:47:58] Uh to me  
[00:47:58] I i'm really happy for them  
[00:48:00] But i helped the what a reacquisition that happens  
[00:48:03] go through啊  
[00:48:04] 这JN第一次创业做COFOUNDER的时候  
[00:48:06] 做BILIN  
[00:48:07] 那个时候其实有一个收购的offer  
[00:48:08] 来自DAVIN的那家公司cognition  
[00:48:11] Yeah  
[00:48:11] There were other offers too like from brazil and like century  
[00:48:15] Wow u  
[00:48:15] 所以当时这个你们都没有接这些offer啊  
[00:48:19] 然后当时可以讲讲在面临这样的收购offer的时候  
[00:48:21] 你们是怎么思考决策  
[00:48:24] 以及你现在回头看  
[00:48:25] 你是跟appreciate当时的决定  
[00:48:27] 还是你会有一些遗憾  
[00:48:28] 那么首先these are aqua hires  
[00:48:30] You know whatever offers for the talent  
[00:48:32] It's not gonna be a lot of money  
[00:48:33] Okay  
[00:48:34] And you're you know you're joining the companies  
[00:48:36] And it's sort of just like another employee  
[00:48:38] And you have to work on somebody else's ideas  
[00:48:40] I have never been interested in debt todamage  
[00:48:42] So if you ask me to join  
[00:48:44] Century or join recell or join  
[00:48:46] You know cognition as an individual  
[00:48:47] I think i wouldn't do it right  
[00:48:49] So it doesn't really make sense  
[00:48:50] If you can stay independent  
[00:48:52] And if you can achieve your dreams like i stay in a pen  
[00:48:54] You should stay in a pen right  
[00:48:56] That's whatever founder wants  
[00:48:58] 嗯好我们再说回来  
[00:48:59] 刚才你提到了你最喜欢的产品是cursor嗯  
[00:49:03] 然后是codex  
[00:49:05] 嗯啊啊可不可以讲讲为什么是codex  
[00:49:07] 而不是cloud code  
[00:49:09] Cloud code  
[00:49:10] 它理念不一样  
[00:49:11] 就是他那个相当于以最ambitious的形式  
[00:49:13] 就是说你未来就是说这个software engineer或者怎么work  
[00:49:17] 我觉得coco  
[00:49:18] 他那个最重要的东西是体现opus有多好  
[00:49:21] 不是说他那个命令行有多好  
[00:49:23] 我appreciate那个opus的模型  
[00:49:24] 我不是很appreciate  
[00:49:25] coco那个DI本身cortex我喜欢他几个点  
[00:49:28] 一个就是说它核心的Agent的是开源的  
[00:49:31] 它的命令行  
[00:49:32] 还有那个整体的Agentloop  
[00:49:33] 它实际上都放在GITHUB上啊  
[00:49:35] 然后如果你用他们那个桌面端的app的话  
[00:49:37] 把那个桌面端的app去和  
[00:49:39] 就比如说coco那个桌面端app  
[00:49:40] 比他那个整个app  
[00:49:42] 就是他那个craft的水平就是会非常非常好  
[00:49:45] 他们前面买了一个团队叫sky  
[00:49:47] 然后sky就是他们是做apple shortcuts的那个团队  
[00:49:50] 然后OpenAI  
[00:49:51] 就是会还是这种人去做一个非常polish的产品  
[00:49:53] 然后你去看codex的话  
[00:49:55] 你会发现他们就比如最近出了一个叫codex  
[00:49:58] pets的一个东西  
[00:49:59] 就非常POLLISH  
[00:50:00] 也很好玩  
[00:50:00] 然后包括codex的computer use  
[00:50:03] Browser use  
[00:50:03] 其实都做的非常polish  
[00:50:05] 然后我觉得codex其实也是第一个  
[00:50:08] 就是高并形式的  
[00:50:09] 就是说你不同Agent的同时去工作的一个东西  
[00:50:12] 当做主要UI的一个产品  
[00:50:14] 然后也PERS出来  
[00:50:15] 然后还有就是OpenAI在那个influence层面  
[00:50:18] 其实比ANTHROPIC优势大非常多  
[00:50:20] 所以说如果你用codex的话  
[00:50:22] 模型大差不差  
[00:50:24] 但是稳定很多  
[00:50:25] Size  
[00:50:26] 就是OpenAI在info上面其实可以subsidize  
[00:50:28] 更多的compute  
[00:50:29] 然后and trafic他们现在就是投资的不够  
[00:50:32] 所以他们没法subsidize  
[00:50:33] 然后导致了一系列风波  
[00:50:35] 就比如说你的ripple里面有什么OpenClaw  
[00:50:38] 或者说hermes agent  
[00:50:39] 然后coco可能会直接收你十倍的价格  
[00:50:42] 反正就Anthropic现在因为computer受限  
[00:50:44] 去做很多奇怪的操作  
[00:50:45] 如果可以买他们的这个secondary  
[00:50:48] 就你可以买他们的股票哦  
[00:50:50] 你现在会买OpenAI还是买ANTHROPIC  
[00:50:52] 还是你会各三期开买还是怎么样  
[00:50:55] 我感觉我会买OpenAI  
[00:50:57] All in open ai  
[00:50:58] 可能就是比如说open ai80%  
[00:51:00] 然后按SR费20%  
[00:51:01] OK什么原因呢  
[00:51:03] 就是他们两个公司都会do very well  
[00:51:05] 但是我更喜欢OpenAI在做的事情  
[00:51:08] 我觉得ANTHROPHIC做的最好的事情  
[00:51:10] 是他们的INTERPRETABILITY  
[00:51:12] 还有他们的social impacts  
[00:51:13] 那两个部门做的非常非常好  
[00:51:14] 然后我特别喜欢那两个东西  
[00:51:16] 但是Anthropic在就比如说很多模型  
[00:51:18] 我觉得他们过于opinion  
[00:51:20] 就是说用户该怎么用这个language mod  
[00:51:22] 会非常就比如说不管是道德上  
[00:51:25] 还是具体使用习惯上会非常OPINIATE  
[00:51:27] 然后相比之下  
[00:51:28] OpenAI的理念是说  
[00:51:30] 就是在一个最小的一个局限性之下  
[00:51:33] 就是用户想要怎么用这个模型就怎么用  
[00:51:36] 然后我个人会比较libertarian  
[00:51:39] 我会喜欢就是OpenAI这种更加UNIOPINIATED的  
[00:51:42] 这种values啊  
[00:51:44] 然后还有就是我觉得open员  
[00:51:45] 在computer上面会占优势  
[00:51:47] 所以说i'm not gonna  
[00:51:48] If i make an investment decisions  
[00:51:50] I'm not gonna buy either of them  
[00:51:52] At the current valuation  
[00:51:53] but i actually prefer啊  
[00:51:55] Anthropics  
[00:51:55] I think safety  
[00:51:56] Commitment  
[00:51:57] Safety  
[00:51:57] 那你们怎么看  
[00:51:58] 就是模型吞噬一切这个说法  
[00:52:01] 我觉得你完全可以argue  
[00:52:02] 就是很多公司会提供差不多的模型  
[00:52:05] 然后产品的差异性还是在产品公司里面  
[00:52:08] 就是这不一定会是真的  
[00:52:10] 但是我觉得这是一个possible的  
[00:52:12] 然后还有cursor  
[00:52:13] 我觉得是一个不错的一个example  
[00:52:15] 就是他们一开始是产品公司  
[00:52:17] 但是现在他们既是产品公司  
[00:52:19] 又是模型公司  
[00:52:20] 他们现在可以用XAI的这个computer去  
[00:52:22] 就是frontier coding model  
[00:52:24] 所以我觉得就是公司不能把自己局限为  
[00:52:27] 就是模型公司还是产品公司  
[00:52:29] It's usually both  
[00:52:30] 就如果给你们一笔虚拟的资金去做投资  
[00:52:33] like3000000美金  
[00:52:35] 那可以投三个团队身边认识的三个人呃  
[00:52:40] Slock is good  
[00:52:41] 嗯哼嗯  
[00:52:41] Just bon richard uh  
[00:52:43] You know robotics companies  
[00:52:45] Just i think that's definitely  
[00:52:46] Gonna be big  
[00:52:47] And then info um people who are focus on info  
[00:52:50] And then i believe the biggest company similar to cursor  
[00:52:56] Is gonna come out a consumer  
[00:52:58] It's not gonna come out on enterprise  
[00:52:59] Ai um  
[00:53:00] It's gonna come out a consumer  
[00:53:01] And obviously Paperboys in that market  
[00:53:03] Because i followed have leaf  
[00:53:04] But yeah  
[00:53:05] Consumers is just such a big market there so many opportunities  
[00:53:09] 我觉得robotics我也会特别讲通  
[00:53:12] 因为我觉得就是在ping就是这一类呃  
[00:53:15] 去ultimate knowledge work产品之后  
[00:53:17] 很有可能最大的市场就是用这个model capability  
[00:53:20] 去净化物理世界的之类这种opportunity  
[00:53:22] 然后还有一个就是安全  
[00:53:23] 因为我觉得就是首先AI加security是个非常好的领域  
[00:53:27] 这个DEMD基本上是infinite的  
[00:53:29] 就只要模型越强的talker和defender能力都会变强  
[00:53:32] 而很多时候这种公司就是我觉得他market也非常大  
[00:53:35] All the problem with that is  
[00:53:36] How do you compete with anthropic  
[00:53:38] Getting into that business  
[00:53:39] Anthropic  
[00:53:39] OpenAI肯定会有最好的模型  
[00:53:41] 问题是就是你有最好模型之后  
[00:53:43] 你下一个optimization layer是什么  
[00:53:46] 你是做比较好的harness吗  
[00:53:47] 你是把人类security research的各种  
[00:53:50] 就是gristic bake到Agent里面  
[00:53:52] 还说你去做INFA  
[00:53:54] 就比如说非常庞大的一个moi agent系统  
[00:53:57] 去不断的去挖这些漏洞  
[00:53:59] 我觉得这个探索空间会非常大  
[00:54:01] 就比如说就你这个产品挖的漏洞  
[00:54:04] 会比另外一个产品  
[00:54:05] 比如说多个10%  
[00:54:06] 那么你这个产品就是非常有用的  
[00:54:08] 这是一个非常meritocratic的一个market  
[00:54:11] 所以我觉得这是个不错的  
[00:54:12] We haven't talked about long horizon ebells yet  
[00:54:15] But yeah  
[00:54:16] Hardly shipped the sting right long horizon law  
[00:54:18] And that i think um the other john yon shipped this new like sweet bench  
[00:54:23] Yeah  
[00:54:23] Uh today or like recently  
[00:54:25] You know reproducing complete cobasis from instead of docks  
[00:54:27] Or expects  
[00:54:28] That's not gonna go away  
[00:54:30] 我觉得安全能力对于国家安全  
[00:54:32] 是非常非常重要的一个事情  
[00:54:34] 但我觉得就是对于创业来说  
[00:54:35] 这也是非常好的一个opportunity  
[00:54:37] 因为就是模型最强的人  
[00:54:39] 他有这个incentive去把这个模型说  
[00:54:42] 只有我们自己国家可以用这个东西  
[00:54:44] 那么相当于你其他国家怎么搞呢  
[00:54:46] 你其实很多很多不同的  
[00:54:48] 就是国家或者说内集团都需要这种模型  
[00:54:52] 所以说这个market是非常大的啊  
[00:54:54] 我们最后问个问题  
[00:54:56] 你会期待就一年后的这个此刻  
[00:55:00] Paperboy是一个什么样的状态  
[00:55:02] 你有一些什么样的期待  
[00:55:04] 或者你有一些什么样的这个害怕做错的事  
[00:55:07] Well hope we're not losing money  
[00:55:08] Everyday anymore i want to keep hiring the best people  
[00:55:11] I can find so the talent density needs to be higher  
[00:55:14] Than you know what we were we at today  
[00:55:17] I mean  
[00:55:17] There's so much specifics  
[00:55:18] We can talk about  
[00:55:19] But i think from a team and like business point of views  
[00:55:21] Just that we actually need cash flow  
[00:55:23] And we need to keep building a better team  
[00:55:26] OK好  
[00:55:27] 谢谢二位  
[00:55:28] 谢谢谢  
[00:55:28] 非常开心好嗯拜拜  
