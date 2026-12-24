---
schema_version: 1
kind: show
id: luoyonghao
title: 罗永浩的十字路口
aliases: []
language: zh-CN
status: active
formats:
  - interview
topics:
  - business
  - technology
  - society
sources:
  - platform: bilibili
    kind: channel
    url: https://space.bilibili.com/538596213/
    preferred: true
    identifiers:
      mid: "538596213"
  - platform: apple-podcasts
    kind: podcast
    title: 罗永浩的十字路口
    url: https://podcasts.apple.com/cn/podcast/id1834069371
    preferred: false
    identifiers:
      apple_podcasts_id: "1834069371"
  - platform: rss
    kind: feed
    title: 罗永浩的十字路口
    url: https://feed.xyzfm.space/wmnkvmrpwuww
    preferred: false
    identifiers:
      feed_url: https://feed.xyzfm.space/wmnkvmrpwuww
  - platform: xiaoyuzhou
    kind: podcast
    title: 罗永浩的十字路口
    url: https://www.xiaoyuzhoufm.com/podcast/68981df29e7bcd326eb91d88
    preferred: false
    external_id: "68981df29e7bcd326eb91d88"
last_verified_at: 2026-11-09
---

# 罗永浩的十字路口

罗永浩主持的长对谈节目，从创业、科技与社会议题切入，记录企业家、研究者和行业实践者的经历与判断。

## 当前收录范围

- 2026-08-09 匿名核验的 Bilibili 官方“正片合集”（`season_id: 6259086`）共有 36 个完整播客视频，并与官方 RSS 当前 36 个单集逐一对应。
- 截至 2026-11-09，仓库已有 38 集可审计的单集元数据、总结与逐字稿，均列入下方 Web 主索引表，其中包括 2026-09-01 的手工耿一期。此前批量新增的 30 集保持 `metadata: verified`、`summary: draft`、`transcript: machine`，不代表已经人工审核。
- 官方“播客精选片段”（`season_id: 8315719`）以及账号内预告、切片、活动、大会、产品视频和其他非播客投稿均不在收录范围。

## 人工审核边界

- 30 集规范 `source.m4a` 与 media sidecar 已完成来源身份、大小、时长和 SHA-256 核验；媒体继续只保留在 Git 忽略的 `.cache/`。机器逐字稿与基于全文生成的总结均已完成，但仍需逐集核听、专名校对和高影响事实核查，完成前不得标记为 `reviewed`。
- 刘谦、杨笠、“无聊斋”、王晶及 6 集《X字路口》支线未发现发布者正式期号，继续保留来源 BVID 稳定键，不从发布日期或合集顺序补号。

## 本次更新核对（2026-11-08）

- 原增量窗口：北京时间 `2026-06-03T12:00:00+08:00` 至 `2026-11-08T22:45:14.002517+08:00`；Bilibili 匿名扫描保持 `partial`，不能据此判断没有更新。
- 官方正片合集报告总数 37，实际响应只有 36 条；窗口内观察到的 8 个 BVID 均已收录。后续列表返回 `-352`，频道页返回验证码，缺失槽位及完整窗口仍未核实。
- 经用户对[叶洪新完整单集](https://www.xiaoyuzhoufm.com/episode/6aea8204c96c8942ec16ee88)的精确授权，本批使用发布者官方小宇宙公开免费音频新增 **1** 集，当前正式索引 **38** 集。官方 RSS GUID 与 eid 相同；保留原标题，不推断正式期号或 BVID。
- 用户要求 Bilibili 可用时优先。旧视频的匿名音频传输探测成功，但目标发现仍受验证码及 HTTP 412 等限制，未能核实本集 BVID，因此采用已获授权的小宇宙来源；没有使用个人 cookies、修改代理或绕过访问控制。
- 完整本地 Qwen3-ASR 1.7B 与 ForcedAligner 生成 raw、aligned、refined、Markdown 和哈希链；根稿与 selected run 字节一致。全文通读后生成七段总结并核对全部时间码，状态为 `transcript: machine`、`summary: draft`，仍需人工核听、专名与事实核查。
- 本任务经明确授权在 Linux / RTX 5090 实测固定模型 revision；不代表仓库原要求的 RTX A2000 已获资格验证。短样本和完整长音频校验通过，既有单集产物不变。
- 原 inventory、响应和校验通过的 scan manifest 位于被忽略的 `.cache/scans/20261108T143900Z-three-shows/luoyonghao/`；补充官方小宇宙分页与精确授权证据在 `.cache/scans/20261108T165256Z-xiaoyuzhou-followup/` 和 `.cache/intake/luoyonghao/`。补充来源没有将原 Bilibili 扫描改为 complete。

## 单集

| 标题 | 播客名称 | 日期 | 总结链接 | 逐字稿链接 |
| --- | --- | --- | --- | --- |
| [张国伟×罗永浩！用貌似最不正经的方式，坚持生命中最认真对待的事](https://www.xiaoyuzhoufm.com/episode/6b0e25198006ecbdc5ffe607) | 罗永浩的十字路口 | 2026-12-01 | [总结](./episodes/xiaoyuzhou-6b0e25198006ecbdc5ffe607-zhang-guowei/summary.zh-CN.md) | [逐字稿](./episodes/xiaoyuzhou-6b0e25198006ecbdc5ffe607-zhang-guowei/transcript.zh-CN.md) |
| [【正片】纪录片导演陈晓卿×罗永浩！他一直被命运推着，却走出了自己的路](https://www.bilibili.com/video/BV182sM6gERA/) | 罗永浩的十字路口 | 2026-11-17 | [总结](./episodes/bili-bv182sm6gera-chen-xiaoqing/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv182sm6gera-chen-xiaoqing/transcript.zh-CN.md) |
| [徕芬科技创始人叶洪新×罗永浩！初中毕业后，我先造飞机去了......](https://www.xiaoyuzhoufm.com/episode/6aea8204c96c8942ec16ee88) | 罗永浩的十字路口 | 2026-11-04 | [总结](./episodes/xiaoyuzhou-6aea8204c96c8942ec16ee88-ye-hongxin/summary.zh-CN.md) | [逐字稿](./episodes/xiaoyuzhou-6aea8204c96c8942ec16ee88-ye-hongxin/transcript.zh-CN.md) |
| [【正片】手工耿×罗永浩！“村口的五金店里，出现了一个达达主义艺术家”](https://www.bilibili.com/video/BV1QutM6jEKd/) | 罗永浩的十字路口 | 2026-09-01 | [总结](./episodes/036-shougong-geng/summary.zh-CN.md) | [逐字稿](./episodes/036-shougong-geng/transcript.zh-CN.md) |
| [【正片】罗永浩的X字路口！我们能活到今天，多亏了祖传的势利眼](https://www.bilibili.com/video/BV1ukM26zESF/) | 罗永浩的十字路口 | 2026-08-06 | [总结](./episodes/bili-bv1ukm26zesf-x-shiliyan/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1ukm26zesf-x-shiliyan/transcript.zh-CN.md) |
| [【正片】零跑汽车朱江明×罗永浩！零跑汽车十年：不会讲故事的人，如何卖成了第一](https://www.bilibili.com/video/BV1iQ3F6oENZ/) | 罗永浩的十字路口 | 2026-07-31 | [总结](./episodes/035-zhu-jiangming/summary.zh-CN.md) | [逐字稿](./episodes/035-zhu-jiangming/transcript.zh-CN.md) |
| [【正片】罗永浩的X字路口！“精神病”失控大乱斗，强迫症、ADHD、攻击型人格障碍.......](https://www.bilibili.com/video/BV1Bagb6gEgN/) | 罗永浩的十字路口 | 2026-07-24 | [总结](./episodes/bili-bv1bagb6gegn-x-xinli-biaoqian/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1bagb6gegn-x-xinli-biaoqian/transcript.zh-CN.md) |
| [【正片】罗永浩的X字路口！一年一度装x大会](https://www.bilibili.com/video/BV1X4NY6hEUc/) | 罗永浩的十字路口 | 2026-07-15 | [总结](./episodes/bili-bv1x4ny6heuc-x-zhuangx/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1x4ny6heuc-x-zhuangx/transcript.zh-CN.md) |
| [【正片】罗永浩的X字路口！如果可以，你会删除伴侣出轨的记忆吗？](https://www.bilibili.com/video/BV1csNE6qEgi/) | 罗永浩的十字路口 | 2026-07-10 | [总结](./episodes/bili-bv1csne6qegi-x-chugui-jiyi/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1csne6qegi-x-chugui-jiyi/transcript.zh-CN.md) |
| [【正片】罗永浩的X字路口！不借钱给朋友，就会失去朋友失去钱！](https://www.bilibili.com/video/BV1h67B63EyE/) | 罗永浩的十字路口 | 2026-06-26 | [总结](./episodes/bili-bv1h67b63eye-x-jieqian/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1h67b63eye-x-jieqian/transcript.zh-CN.md) |
| [【正片】王晶×罗永浩！谁还记得大导演张彻楚原？我死了什么都不需要留下](https://www.bilibili.com/video/BV19vEd6hEpn/) | 罗永浩的十字路口 | 2026-06-11 | [总结](./episodes/bili-bv19ved6hepn-wang-jing/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv19ved6hepn-wang-jing/transcript.zh-CN.md) |
| [【正片】罗永浩的X字路口！当一群情绪不稳定的杠精讨论起情绪稳定](https://www.bilibili.com/video/BV1gUV46aEJG/) | 罗永浩的十字路口 | 2026-05-29 | [总结](./episodes/bili-bv1guv46aejg-x-qingxu-wending/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1guv46aejg-x-qingxu-wending/transcript.zh-CN.md) |
| [【正片】郑执×罗永浩！总是赶末班车的人，可以改进时间管理......也可以拥有一辆属于自己的车](https://www.bilibili.com/video/BV1wqLm67EY6/) | 罗永浩的十字路口 | 2026-05-21 | [总结](./episodes/028-zheng-zhi/summary.zh-CN.md) | [逐字稿](./episodes/028-zheng-zhi/transcript.zh-CN.md) |
| [【正片】李想×罗永浩！李想的理想：通过 AI 技术，让普通人也过上富豪的生活](https://www.bilibili.com/video/BV1LD5T6pEp4/) | 罗永浩的十字路口 | 2026-05-13 | [总结](./episodes/027-li-xiang/summary.zh-CN.md) | [逐字稿](./episodes/027-li-xiang/transcript.zh-CN.md) |
| [【正片】蔡康永×罗永浩！在残酷的世界寻找自在与和解、保持慈悲与真实（上）](https://www.bilibili.com/video/BV1ou9mBFEMZ/) | 罗永浩的十字路口 | 2026-04-29 | [总结](./episodes/026-cai-kangyong/summary.zh-CN.md) | [逐字稿](./episodes/026-cai-kangyong/transcript.zh-CN.md) |
| [携程梁建章 × 罗永浩：企业家与学者之间的“往返票”](https://www.bilibili.com/video/BV1TTdBBtErj/) | 罗永浩的十字路口 | 2026-04-17 | [总结](./episodes/025-liang-jianzhang/summary.zh-CN.md) | [逐字稿](./episodes/025-liang-jianzhang/transcript.zh-CN.md) |
| [【正片】“无聊斋” × 罗永浩的十字路口！喜剧工作者在AI时代可以多“活”几年](https://www.bilibili.com/video/BV1AeD4BkECi/) | 罗永浩的十字路口 | 2026-04-10 | [总结](./episodes/bili-bv1aed4bkeci-wu-liao-zhai/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1aed4bkeci-wu-liao-zhai/transcript.zh-CN.md) |
| [【正片】崔健×罗永浩！去天堂和去地狱，都要带上艺术家](https://www.bilibili.com/video/BV1wu9HBNE9y/) | 罗永浩的十字路口 | 2026-04-02 | [总结](./episodes/023-cui-jian/summary.zh-CN.md) | [逐字稿](./episodes/023-cui-jian/transcript.zh-CN.md) |
| [【正片】脱口秀演员杨笠×罗永浩！不想成为“靶心”，也无意成为“灯塔”](https://www.bilibili.com/video/BV1CFQUBME2v/) | 罗永浩的十字路口 | 2026-03-26 | [总结](./episodes/bili-bv1cfqubme2v-yang-li/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1cfqubme2v-yang-li/transcript.zh-CN.md) |
| [【正片】戏剧导演孟京辉×罗永浩！从“爱惹事的反叛者”，到戏剧乌托邦的建构者](https://www.bilibili.com/video/BV1ixPkzgEng/) | 罗永浩的十字路口 | 2026-03-05 | [总结](./episodes/021-meng-jinghui/summary.zh-CN.md) | [逐字稿](./episodes/021-meng-jinghui/transcript.zh-CN.md) |
| [【正片】“不开玩笑” × 罗永浩的十字路口！折腾未必会赢，但不折腾一定会后悔](https://www.bilibili.com/video/BV1kFA8z1E5s/) | 罗永浩的十字路口 | 2026-02-28 | [总结](./episodes/020-bu-kai-wanxiao/summary.zh-CN.md) | [逐字稿](./episodes/020-bu-kai-wanxiao/transcript.zh-CN.md) |
| [【正片】音乐人张玮玮×罗永浩！我们都是那个“混乱又伟大”的 90 年代的幸存者](https://www.bilibili.com/video/BV1MXFdzsEn2/) | 罗永浩的十字路口 | 2026-02-11 | [总结](./episodes/019-zhang-weiwei/summary.zh-CN.md) | [逐字稿](./episodes/019-zhang-weiwei/transcript.zh-CN.md) |
| [【正片】蒋奇明&双雪涛×罗永浩！如何成为飞行家](https://www.bilibili.com/video/BV1tJf9BLELs/) | 罗永浩的十字路口 | 2026-02-04 | [总结](./episodes/018-jiang-qiming-shuang-xuetao/summary.zh-CN.md) | [逐字稿](./episodes/018-jiang-qiming-shuang-xuetao/transcript.zh-CN.md) |
| [【正片】刘震云×罗永浩！有些玩笑含着泪也要开完](https://www.bilibili.com/video/BV1dtroBREij/) | 罗永浩的十字路口 | 2026-01-15 | [总结](./episodes/017-liu-zhenyun/summary.zh-CN.md) | [逐字稿](./episodes/017-liu-zhenyun/transcript.zh-CN.md) |
| [【正片】Lovart 创始人陈冕×罗永浩！且让我大闹一场，然后悄然离去](https://www.bilibili.com/video/BV14eiQBmEbN/) | 罗永浩的十字路口 | 2026-01-09 | [总结](./episodes/016-chen-mian/summary.zh-CN.md) | [逐字稿](./episodes/016-chen-mian/transcript.zh-CN.md) |
| [【正片】影石Insta360 创始人刘靖康×罗永浩！比生存更重要的是那些微小的念头](https://www.bilibili.com/video/BV1yhBjBSEzn/) | 罗永浩的十字路口 | 2025-12-25 | [总结](./episodes/015-liu-jingkang/summary.zh-CN.md) | [逐字稿](./episodes/015-liu-jingkang/transcript.zh-CN.md) |
| [【正片】导演大鹏×罗永浩！我这两辈子](https://www.bilibili.com/video/BV1jMqgBEERW/) | 罗永浩的十字路口 | 2025-12-17 | [总结](./episodes/014-da-peng/summary.zh-CN.md) | [逐字稿](./episodes/014-da-peng/transcript.zh-CN.md) |
| [MiniMax 创始人闫俊杰 × 罗永浩：大山并非无法翻越](https://www.bilibili.com/video/BV11NmtBzE36/) | 罗永浩的十字路口 | 2025-12-10 | [总结](./episodes/013-yan-junjie/summary.zh-CN.md) | [逐字稿](./episodes/013-yan-junjie/transcript.zh-CN.md) |
| [【正片】导演毕赣×罗永浩！清醒、深刻、独一无二的造梦者](https://www.bilibili.com/video/BV1ECSuBUEqt/) | 罗永浩的十字路口 | 2025-11-28 | [总结](./episodes/012-bi-gan/summary.zh-CN.md) | [逐字稿](./episodes/012-bi-gan/transcript.zh-CN.md) |
| [【正片】何同学×罗永浩！青年何同学的骄傲与烦恼](https://www.bilibili.com/video/BV1G7yGBvEqs/) | 罗永浩的十字路口 | 2025-11-20 | [总结](./episodes/011-he-tongxue/summary.zh-CN.md) | [逐字稿](./episodes/011-he-tongxue/transcript.zh-CN.md) |
| [【正片】魔术大师刘谦×罗永浩！你所不知道的刘谦](https://www.bilibili.com/video/BV1dqkZBhEz3/) | 罗永浩的十字路口 | 2025-11-11 | [总结](./episodes/bili-bv1dqkzbhez3-liu-qian/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1dqkzbhez3-liu-qian/transcript.zh-CN.md) |
| [【正片】贾樟柯×罗永浩！成为贾樟柯（上）](https://www.bilibili.com/video/BV1tWyyBDEmE/) | 罗永浩的十字路口 | 2025-10-29 | [总结](./episodes/009-jia-zhangke/summary.zh-CN.md) | [逐字稿](./episodes/009-jia-zhangke/transcript.zh-CN.md) |
| [【正片】名创优品叶国富×罗永浩！重塑线下购物，让人们重新爱上逛街！](https://www.bilibili.com/video/BV1xCWXzTE1U/) | 罗永浩的十字路口 | 2025-10-22 | [总结](./episodes/008-ye-guofu/summary.zh-CN.md) | [逐字稿](./episodes/008-ye-guofu/transcript.zh-CN.md) |
| [【正片】宋方金×罗永浩！故事必须有人讲下去](https://www.bilibili.com/video/BV1ogWqzCEQu/) | 罗永浩的十字路口 | 2025-10-17 | [总结](./episodes/007-song-fangjin/summary.zh-CN.md) | [逐字稿](./episodes/007-song-fangjin/transcript.zh-CN.md) |
| [【正片】影视飓风TIM×罗永浩！用影像打开世界的梦想家](https://www.bilibili.com/video/BV1B5xkzPEhx/) | 罗永浩的十字路口 | 2025-10-10 | [总结](./episodes/006-pan-tianhong/summary.zh-CN.md) | [逐字稿](./episodes/006-pan-tianhong/transcript.zh-CN.md) |
| [【正片】周鸿祎×罗永浩！近四小时高密度输出！周鸿祎深度谈 AI](https://www.bilibili.com/video/BV1hNJ1zLEb8/) | 罗永浩的十字路口 | 2025-09-24 | [总结](./episodes/005-zhou-hongyi/summary.zh-CN.md) | [逐字稿](./episodes/005-zhou-hongyi/transcript.zh-CN.md) |
| [【正片】五条人之仁科 × 罗永浩！近五个小时的变态超长对谈！](https://www.bilibili.com/video/BV1Lha9zCEJ4/) | 罗永浩的十字路口 | 2025-09-10 | [总结](./episodes/004-ren-ke/summary.zh-CN.md) | [逐字稿](./episodes/004-ren-ke/transcript.zh-CN.md) |
| [【正片】何广智×罗永浩！何广智：我到长安了](https://www.bilibili.com/video/BV1Jih9zjEEc/) | 罗永浩的十字路口 | 2025-09-01 | [总结](./episodes/003-he-guangzhi/summary.zh-CN.md) | [逐字稿](./episodes/003-he-guangzhi/transcript.zh-CN.md) |
| [【正片】何小鹏×罗永浩！何小鹏讲述从财富自由奔赴无尽地狱模式的创业故事](https://www.bilibili.com/video/BV1jTedzREds/) | 罗永浩的十字路口 | 2025-08-26 | [总结](./episodes/002-he-xiaopeng/summary.zh-CN.md) | [逐字稿](./episodes/002-he-xiaopeng/transcript.zh-CN.md) |
| [【正片】李想×罗永浩！四小时马拉松访谈！李想首度公开讲述25年创业之路](https://www.bilibili.com/video/BV1FwY4zkEef/) | 罗永浩的十字路口 | 2025-08-19 | [总结](./episodes/001-li-xiang/summary.zh-CN.md) | [逐字稿](./episodes/001-li-xiang/transcript.zh-CN.md) |
