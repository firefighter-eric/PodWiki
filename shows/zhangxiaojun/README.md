---
schema_version: 1
kind: show
id: zhangxiaojun
title: 张小珺商业访谈录
aliases: []
language: zh-CN
status: active
formats:
  - interview
topics:
  - business
  - technology
  - artificial-intelligence
sources:
  - platform: bilibili
    kind: channel
    url: https://space.bilibili.com/280780745/
    preferred: true
    identifiers:
      mid: "280780745"
  - platform: apple-podcasts
    kind: podcast
    url: https://podcasts.apple.com/podcast/id1634356920
    identifiers:
      apple_podcasts_id: "1634356920"
  - platform: rss
    kind: feed
    url: https://feed.xyzfm.space/dk4yh3pkpjp3
    identifiers:
      feed_url: https://feed.xyzfm.space/dk4yh3pkpjp3
  - platform: xiaoyuzhou
    kind: podcast
    title: 张小珺商业访谈录
    url: https://www.xiaoyuzhoufm.com/podcast/626b46ea9cbbf0451cf5a962
    preferred: false
    external_id: "626b46ea9cbbf0451cf5a962"
last_verified_at: 2026-11-09
---

# 张小珺商业访谈录

张小珺主持的商业与科技深度访谈节目，长期关注技术浪潮中的公司、人物与组织。

## 播客身份与收录范围

- 节目身份由官方 Apple Podcasts 页面与官方 RSS `https://feed.xyzfm.space/dk4yh3pkpjp3` 共同核实。
- 发布者 Bilibili 是混合内容频道，只收录与官方 RSS 在期号、标题、嘉宾和完整节目主体上可逐集对应的播客正片；频道内其他访谈、活动、片段或普通视频不因账号身份而自动收录。平台片头、片尾或剪辑节奏造成的时长差必须逐集留证，不能只凭“长视频”判定完整。
- 截至 2026-08-15 核验的 34 条 Bilibili 播客相关投稿中，30 集完整正片均已列入下方主索引；批量补录的 17 集与第 150 期当前为 `metadata: verified`、`summary: draft`、`transcript: machine`，仍需人工核听、专名校对和高影响事实核查，完成前不得标记为 `reviewed`。2026-08-27 又通过官方 RSS 与 Bilibili 正片逐集对应，新增第 152 期。
- 第 87、95、100 期为剪辑版，排除；第 108 期比官方 RSS 音频短 23 分 20 秒，且删减边界不明，暂不收录。
- 第 101 期 Bilibili 版比 RSS 短约 4 分 28 秒；发布者明确称其为“三小时访谈”，本地音频抽样又从 RSS 开头、连续正文采样点匹配到结尾，支持其为删去停顿或压缩节奏的完整官方视频播客版，而非高光短版。核验方法与边界保存在冻结 intake 证据中。
- 第 149 期原为仅有官方 RSS 的待核实项。本批经用户明确授权其精确官方小宇宙 URL，已核实公开免费完整音频；现已完成完整本地 Qwen 链与全文总结并进入索引，不猜测或补造 BVID。第 150 期已通过官方 RSS 的期号、嘉宾、纲要与时长匹配到发布者 Bilibili 正片。
- 第 152 期由官方 RSS 明确标为“学习播客”，并与发布者 Bilibili `技术之美` 播客合集中的完整正片在标题、嘉宾和时长上对应；登录态页面提供中文 AI 字幕。
- 第 153 期已于 2026-09-26 通过官方 RSS、小宇宙与 Bilibili 完整正片对应核实；B 站音轨比 RSS 展示时长长约 5 秒。平台返回字幕主题错配，经用户授权改用完整音频本地 Qwen ASR，逐字稿为 `machine`、总结为 `draft`，仍需人工核听与事实核查。

- 第 154 期于 2026-10-17 通过官方 RSS 与 Bilibili 完整正片的嘉宾、简介、章节及完整时长对应核实。匿名访问未发现可用字幕，使用完整音频生成本地 Qwen ASR；逐字稿为 `machine`，全文总结为 `draft`，仍需人工核听与事实核查。

## 本次更新核对（2026-11-08）

- 原增量窗口：北京时间 `2026-07-23T08:00:00+08:00` 至 `2026-11-08T22:45:14.002517+08:00`；必需 Bilibili 匿名发现面保持 `blocked`，不能报告“没有更新”。频道页返回验证码，列表返回 `-799`，未取得可信完整分页。
- 官方 RSS 的 158 条记录用于身份交叉核对，最新第 155 期已收录。本批经用户明确批准两个精确小宇宙 URL，作为本批来源例外，不修改节目常规 Bilibili 策略，也不将原扫描改为 complete。
- [151 苏庭灏](https://www.xiaoyuzhoufm.com/episode/6a8472b95aeb2a5712e8de78)：本批精确授权的官方小宇宙公开免费完整音频，已完成完整本地Qwen链与全文总结，保持 `machine` / `draft`。原生浮点降混的额外增益引发尾段覆盖误报；新运行显式记录 `normalized-rematrix-v1`，120秒归属块、5秒上下文，片尾豁免0秒，全部原门禁通过，根稿与selected运行稿字节一致。

- [149 刘子鸣](https://www.xiaoyuzhoufm.com/episode/6a69b07eb581962ce2bd4d97)：本批精确授权的官方小宇宙公开免费完整音频，现已完成完整本地Qwen链与全文总结，保持 `machine` / `draft`。新运行显式记录 `normalized-rematrix-v1`、官方 `forced-prefix-v1` 中文语言前缀，60秒归属块、8秒上下文，片尾豁免0秒；从原始完整音频重新转写，对齐及全部原门禁通过，没有事后翻译、截断item或修改旧raw。
- 本次新增 **2** 集，正式索引 **36** 集。全文分别通读苏庭灏723行、刘子鸣882行；61和60个不同的精确时间码引用通过自动核验。两集仍需人工核听、专名校对及高影响事实核查。

- Bilibili 旧视频传输探测成功并未提供这两集的可信 BVID；匿名目标发现仍受风控。本批没有个人 cookies、代理配置变更或访问控制绕过，保持用户的 Bilibili 可用时优先要求。
- 人工核听优先覆盖苏庭灏约 `01:09:17–01:09:50`、刘子鸣约 `01:27:55–01:30:05` 与 `00:13:48–00:15:58`，再核对首尾、接缝、说话人及术语。苏庭灏的论文、费用、学校与AI陪伴个案，以及刘子鸣的研究/任职经历、论文/定理、架构数字、融资及竞品路线仍需原始资料核查。自动门禁通过不等于人工审核完成。
- 原扫描 inventory、响应及校验通过的 `scan.json` 在 `.cache/scans/20261108T143900Z-three-shows/zhangxiaojun/`；补充官方小宇宙证据在 `.cache/scans/20261108T165256Z-xiaoyuzhou-followup/`。媒体、失败 raw、诊断与日志均保留在被 Git 忽略的 `.cache/`。

## 单集

| 标题 | 播客名称 | 日期 | 总结链接 | 逐字稿链接 |
| --- | --- | --- | --- | --- |
| [2026-2027跨年对谈：和Freda聊智能通缩、大模型一统江湖、投资的优美、VC二级化和AI时代古希腊人](https://www.xiaoyuzhoufm.com/episode/6b34bf2b73f16d796037cf3c) | 张小珺商业访谈录 | 2026-12-31 | [总结](./episodes/162-freda/summary.zh-CN.md) | [逐字稿](./episodes/162-freda/transcript.zh-CN.md) |
| [对斯坦福丛乐的6小时访谈：AI4S、科学史、鱼竿的重要性、孤独与反直觉、基因的秘密和人类教育的未来](https://www.xiaoyuzhoufm.com/episode/6b28e2f7f59d3cbe22727da9) | 张小珺商业访谈录 | 2026-12-21 | [总结](./episodes/161-cong-le/summary.zh-CN.md) | [逐字稿](./episodes/161-cong-le/transcript.zh-CN.md) |
| [齐俊元第二次创业的4小时访谈：洁癖、赛车、最乖的和最叛逆的、Personal Agent爆发脉络和新的网络](https://www.xiaoyuzhoufm.com/episode/6b1ac8891cf81347ed8c0e05) | 张小珺商业访谈录 | 2026-12-11 | [总结](./episodes/160-qi-junyuan/summary.zh-CN.md) | [逐字稿](./episodes/160-qi-junyuan/transcript.zh-CN.md) |
| [对数学家邓煜的3小时访谈：你会是最后的“纯人类”菲尔兹奖得主吗？我想恐怕是的](https://www.xiaoyuzhoufm.com/episode/6b0b07524f8498e1dc57b4d1) | 张小珺商业访谈录 | 2026-11-30 | [总结](./episodes/159-deng-yu/summary.zh-CN.md) | [逐字稿](./episodes/159-deng-yu/transcript.zh-CN.md) |
| [【2026年复盘】和沈驿康聊，黄仁勋、xAI内幕、RSI、持续学习、去中心化、预训练白盒、硅谷创业地图](https://www.xiaoyuzhoufm.com/episode/6b05746801b0ab432eddab62) | 张小珺商业访谈录 | 2026-11-25 | [总结](./episodes/158-shen-yikang/summary.zh-CN.md) | [逐字稿](./episodes/158-shen-yikang/transcript.zh-CN.md) |
| [复盘Personal Agent集体诞生背后：和蔡伟聊AI产品史、需求真伪、入口与未来想象](https://www.bilibili.com/video/BV1LjsC6mEyq/) | 张小珺商业访谈录 | 2026-11-18 | [总结](./episodes/157-cai-wei/summary.zh-CN.md) | [逐字稿](./episodes/157-cai-wei/transcript.zh-CN.md) |
| [《侠》｜对影之刃零制作人梁其伟6小时访谈](https://www.bilibili.com/video/BV1PNWD6LE5p/) | 张小珺商业访谈录 | 2026-11-13 | [总结](./episodes/156-liang-qiwei/summary.zh-CN.md) | [逐字稿](./episodes/156-liang-qiwei/transcript.zh-CN.md) |
| [和科沃斯钱程聊，父与子、企二代接班的样本与肌理、机器人、我内心的追寻](https://www.bilibili.com/video/BV1NtJB6TEkE/) | 张小珺商业访谈录 | 2026-10-21 | [总结](./episodes/155-qian-cheng/summary.zh-CN.md) | [逐字稿](./episodes/155-qian-cheng/transcript.zh-CN.md) |
| [对Dyna创始人Lindon Gao的3小时访谈：机器人世界的迷雾、分歧与抉择，修心、《沉思录》与王阳明](https://www.bilibili.com/video/BV1wgpy69Ekz/) | 张小珺商业访谈录 | 2026-10-15 | [总结](./episodes/154-lindon-gao/summary.zh-CN.md) | [逐字稿](./episodes/154-lindon-gao/transcript.zh-CN.md) |
| [和曾鸣聊产业史观：残酷的真相、会消亡的公司、优秀≠卓越、“OAI、Anth大概率不是原生时代大赢家”](https://www.bilibili.com/video/BV1XNtJ6UEmm/) | 张小珺商业访谈录 | 2026-09-03 | [总结](./episodes/153-zeng-ming/summary.zh-CN.md) | [逐字稿](./episodes/153-zeng-ming/transcript.zh-CN.md) |
| [领读Kimi K3技术报告：从架构创新聊起，注意力美学、多教师蒸馏和开源MoE](https://www.bilibili.com/video/BV1KZ8X6uEPL/) | 张小珺商业访谈录 | 2026-08-26 | [总结](./episodes/152-sun-yutao/summary.zh-CN.md) | [逐字稿](./episodes/152-sun-yutao/transcript.zh-CN.md) |
| [151. 17岁被2026年ICML收录论文的小少年：我bet开心！开心！开心！](https://www.xiaoyuzhoufm.com/episode/6a8472b95aeb2a5712e8de78) | 张小珺商业访谈录 | 2026-08-19 | [总结](./episodes/xiaoyuzhou-6a8472b95aeb2a5712e8de78-su-tinghao/summary.zh-CN.md) | [逐字稿](./episodes/xiaoyuzhou-6a8472b95aeb2a5712e8de78-su-tinghao/transcript.zh-CN.md) |
| [对英伟达研究副总裁刘洺堉的4小时访谈：Cosmos 3、世界模型、武术、黄仁勋影响我的，和你不需要击败所有对手](https://www.bilibili.com/video/BV1fmgj66EtD/) | 张小珺商业访谈录 | 2026-08-13 | [总结](./episodes/150-liu-mingyu/summary.zh-CN.md) | [逐字稿](./episodes/150-liu-mingyu/transcript.zh-CN.md) |
| [149. 亲历中美neo labs资本狂潮，和清华刘子鸣聊：AI for AI、机制可解释性和Max Tegmark](https://www.xiaoyuzhoufm.com/episode/6a69b07eb581962ce2bd4d97) | 张小珺商业访谈录 | 2026-07-31 | [总结](./episodes/xiaoyuzhou-6a69b07eb581962ce2bd4d97-liu-ziming/summary.zh-CN.md) | [逐字稿](./episodes/xiaoyuzhou-6a69b07eb581962ce2bd4d97-liu-ziming/transcript.zh-CN.md) |
| [对游凯超3小时访谈：开源Infra、和模型Co-design 、“如果vLLM失败，我们会后悔一辈子”](https://www.bilibili.com/video/BV18Qg96YE1W/) | 张小珺商业访谈录 | 2026-07-28 | [总结](./episodes/148-you-kaichao/summary.zh-CN.md) | [逐字稿](./episodes/148-you-kaichao/transcript.zh-CN.md) |
| [对华为半导体首席科学家廖恒的5小时访谈：一部昇腾史、18层宝塔与全球芯片恢弘30年史诗\| B站 x WAIC AI会客厅](https://www.bilibili.com/video/BV1nB3u6tERu/) | 张小珺商业访谈录 | 2026-07-25 | [总结](./episodes/bili-bv1nb3u6teru-liao-heng/summary.zh-CN.md) | [逐字稿](./episodes/bili-bv1nb3u6teru-liao-heng/transcript.zh-CN.md) |
| [和蚂蚁灵波沈宇军聊：机器人原生基础模型、大脑和本体的关系、预训练与数据scale up、老师汤晓鸥](https://www.bilibili.com/video/BV1cRK86zEpQ/) | 张小珺商业访谈录 | 2026-07-22 | [总结](./episodes/147-shen-yujun/summary.zh-CN.md) | [逐字稿](./episodes/147-shen-yujun/transcript.zh-CN.md) |
| [对Physical Intelligence柯丽一鸣4小时访谈：Pi的开源模型研究，机器人的江湖、族谱与主角](https://www.bilibili.com/video/BV12bNB6vEtt/) | 张小珺商业访谈录 | 2026-07-16 | [总结](./episodes/146-ke-liyiming/summary.zh-CN.md) | [逐字稿](./episodes/146-ke-liyiming/transcript.zh-CN.md) |
| [口述SpaceX开发史：和前高管洪力德聊，马斯克用人观、最大IPO、太空与AI、人类文明扩张前奏？](https://www.bilibili.com/video/BV1HfEy6jEUx/) | 张小珺商业访谈录 | 2026-06-12 | [总结](./episodes/145-hong-lide/summary.zh-CN.md) | [逐字稿](./episodes/145-hong-lide/transcript.zh-CN.md) |
| [对阳萌的4小时访谈：消费电子死与生、第三类公司、端侧模型、产品方法、游戏模式](https://www.bilibili.com/video/BV1dyE86bENz/) | 张小珺商业访谈录 | 2026-06-08 | [总结](./episodes/144-yang-meng/summary.zh-CN.md) | [逐字稿](./episodes/144-yang-meng/transcript.zh-CN.md) |
| [对何小鹏的第二次访谈：更大赌注、人形机器人Iron诞生、那场意外、技术剧变下CEO、GX和缝合怪](https://www.bilibili.com/video/BV1d4GU6wEDo/) | 张小珺商业访谈录 | 2026-05-28 | [总结](./episodes/143-he-xiaopeng/summary.zh-CN.md) | [逐字稿](./episodes/143-he-xiaopeng/transcript.zh-CN.md) |
| [对姚顺宇的4小时访谈：请允许我小疯一下！在Anthropic和Gemini训模型、技术预测、英雄主义已过去](https://www.bilibili.com/video/BV1YR5E6EE9o/) | 张小珺商业访谈录 | 2026-05-11 | [总结](./episodes/140-yao-shunyu/summary.zh-CN.md) | [逐字稿](./episodes/140-yao-shunyu/transcript.zh-CN.md) |
| [对罗福莉3.5小时访谈：AI 范式已然巨变](https://www.bilibili.com/video/BV1iVoVBgERD/) | 张小珺商业访谈录 | 2026-04-24 | [总结](./episodes/138-luo-fuli/summary.zh-CN.md) | [逐字稿](./episodes/138-luo-fuli/transcript.zh-CN.md) |
| [对洪乐潼的4小时访谈：AI for Math、把数学变成Lean、数学天书中的证明、直觉、被创造的与被发现的](https://www.bilibili.com/video/BV13BdfBoELd/) | 张小珺商业访谈录 | 2026-04-20 | [总结](./episodes/137-hong-letong/summary.zh-CN.md) | [逐字稿](./episodes/137-hong-letong/transcript.zh-CN.md) |
| [【数据的综述】和谢晨聊，新时代的石油、历史、版图、数据金字塔、定价与Recipe](https://www.bilibili.com/video/BV1sLX9B4EqD/) | 张小珺商业访谈录 | 2026-03-30 | [总结](./episodes/134-xie-chen/summary.zh-CN.md) | [逐字稿](./episodes/134-xie-chen/transcript.zh-CN.md) |
| [对谢赛宁的7小时马拉松访谈：世界模型、逃出硅谷与 AMI Labs](https://www.bilibili.com/video/BV1tew5zVEDf/) | 张小珺商业访谈录 | 2026-03-16 | [总结](./episodes/133-xie-saining/summary.zh-CN.md) | [逐字稿](./episodes/133-xie-saining/transcript.zh-CN.md) |
| [对星海图高继扬的3小时访谈：鲶鱼、曾国藩、机器人、Waymo与Momenta的两面、一只狼与许华哲的离开](https://www.bilibili.com/video/BV1arcjzpE1B/) | 张小珺商业访谈录 | 2026-02-13 | [总结](./episodes/132-gao-jiyang/summary.zh-CN.md) | [逐字稿](./episodes/132-gao-jiyang/transcript.zh-CN.md) |
| [印奇出任阶跃星辰董事长的访谈：聪明人的诱惑、取舍与超长链路淘汰赛](https://www.bilibili.com/video/BV1ZczaBJE58/) | 张小珺商业访谈录 | 2026-01-26 | [总结](./episodes/131-yin-qi/summary.zh-CN.md) | [逐字稿](./episodes/131-yin-qi/transcript.zh-CN.md) |
| [全球大模型第一股的上市访谈，和智谱 CEO 张鹏聊：敢问路在何方？](https://www.bilibili.com/video/BV1awiDBDEWS/) | 张小珺商业访谈录 | 2026-01-08 | [总结](./episodes/129-zhang-peng/summary.zh-CN.md) | [逐字稿](./episodes/129-zhang-peng/transcript.zh-CN.md) |
| [Manus 决定出售前最后的访谈：啊，这奇幻的 2025 年漂流啊…](https://www.bilibili.com/video/BV1knvYBDEjs/) | 张小珺商业访谈录 | 2025-12-30 | [总结](./episodes/128-ji-yichao/summary.zh-CN.md) | [逐字稿](./episodes/128-ji-yichao/transcript.zh-CN.md) |
| [朱啸虎现实主义故事的第三次连载：人工智能的盛筵与泡泡](https://www.bilibili.com/video/BV13AmpBiE2o/) | 张小珺商业访谈录 | 2025-12-09 | [总结](./episodes/122-zhu-xiaohu/summary.zh-CN.md) | [逐字稿](./episodes/122-zhu-xiaohu/transcript.zh-CN.md) |
| [对李想的第二次3小时访谈：CEO大模型、MoE、梁文锋、VLA、能量、记忆、对抗人性、亲密关系、人类的智慧](https://www.bilibili.com/video/BV1fiybB4EDU/) | 张小珺商业访谈录 | 2025-10-30 | [总结](./episodes/118-li-xiang/summary.zh-CN.md) | [逐字稿](./episodes/118-li-xiang/transcript.zh-CN.md) |
| [干货！开源一段论文探索之旅给大家](https://www.bilibili.com/video/BV1pkyqBxEdB/) | 张小珺商业访谈录 | 2025-10-28 | [总结](./episodes/117-xie-qingchi/summary.zh-CN.md) | [逐字稿](./episodes/117-xie-qingchi/transcript.zh-CN.md) |
| [和杨植麟时隔1年的对话：K2、Agentic LLM、缸中之脑和“站在无限的开端”](https://www.bilibili.com/video/BV1hFe1zSEXp/) | 张小珺商业访谈录 | 2025-08-27 | [总结](./episodes/113-yang-zhilin/summary.zh-CN.md) | [逐字稿](./episodes/113-yang-zhilin/transcript.zh-CN.md) |
| [对话禾赛李一帆：你仔细想行业的机会来自哪？是国家、民族的机会](https://www.bilibili.com/video/BV1vMtUzJEC7/) | 张小珺商业访谈录 | 2025-08-08 | [总结](./episodes/111-li-yifan/summary.zh-CN.md) | [逐字稿](./episodes/111-li-yifan/transcript.zh-CN.md) |
| [逐段讲解Kimi K2报告并对照ChatGPT Agent、Qwen3-Coder等：“系统工程的力量”](https://www.bilibili.com/video/BV1cc8kzmEBs/) | 张小珺商业访谈录 | 2025-07-31 | [总结](./episodes/110-zheng-boyuan/summary.zh-CN.md) | [逐字稿](./episodes/110-zheng-boyuan/transcript.zh-CN.md) |
| [Lovart创始人陈冕复盘应用创业这两年：这一刻就是好爽啊！！哈哈哈哈哈](https://www.bilibili.com/video/BV1N2uXzNEBa/) | 张小珺商业访谈录 | 2025-07-19 | [总结](./episodes/103-chen-mian/summary.zh-CN.md) | [逐字稿](./episodes/103-chen-mian/transcript.zh-CN.md) |
| [机器人泡沫了吗？和10亿美金创始人聊：资本轰炸下的具身智能真相](https://www.bilibili.com/video/BV1WLgQz8Enk/) | 张小珺商业访谈录 | 2025-07-02 | [总结](./episodes/106-wang-he/summary.zh-CN.md) | [逐字稿](./episodes/106-wang-he/transcript.zh-CN.md) |
| [95年，离职字节和Kimi，Agent创业：“融资风生水起，我如履薄冰”](https://www.bilibili.com/video/BV1PDKozTEZJ/) | 张小珺商业访谈录 | 2025-06-26 | [总结](./episodes/101-ming-chaoping/summary.zh-CN.md) | [逐字稿](./episodes/101-ming-chaoping/transcript.zh-CN.md) |
| [人类驯服可控核聚变还有多少路程？对能量奇点创始人杨钊3小时访谈](https://www.bilibili.com/video/BV17sNEz2ER8/) | 张小珺商业访谈录 | 2025-06-18 | [总结](./episodes/99-yang-zhao/summary.zh-CN.md) | [逐字稿](./episodes/99-yang-zhao/transcript.zh-CN.md) |
| [逐篇解析机器人基座模型和VLA经典论文——“人就是最智能的VLA”](https://www.bilibili.com/video/BV1q6RzYnENi/) | 张小珺商业访谈录 | 2025-04-07 | [总结](./episodes/98-chen-jianyu/summary.zh-CN.md) | [逐字稿](./episodes/98-chen-jianyu/transcript.zh-CN.md) |
| [逐篇讲解DeepSeek、Kimi、MiniMax注意力机制新论文——“硬件上的暴力美学”](https://www.bilibili.com/video/BV1ZmAQekEMc/) | 张小珺商业访谈录 | 2025-02-24 | [总结](./episodes/94-song-lin/summary.zh-CN.md) | [逐字稿](./episodes/94-song-lin/transcript.zh-CN.md) |
| [逐篇讲解DeepSeek关键9篇论文及创新点——“勇敢者的游戏”](https://www.bilibili.com/video/BV1xuK5eREJi/) | 张小珺商业访谈录 | 2025-02-12 | [总结](./episodes/91-he-junxian/summary.zh-CN.md) | [逐字稿](./episodes/91-he-junxian/transcript.zh-CN.md) |
