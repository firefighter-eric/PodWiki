---
schema_version: 1
kind: episode
id: "crossing:bili-bv1fvdpbtebb"
show_id: crossing
episode_key: bili-bv1fvdpbtebb
episode_number: null
slug: bili-bv1fvdpbtebb-agent-harness
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1FVdpBTEbB/
title: "当我们讨论 Agent Harness 时，我们究竟在讨论什么？ | 深度对谈: Minimax × Hermes Agent"
navigation_title: "阿岛、择因、Tommy Eastman · 智能体运行环境"
catalog_keyword: "Hermes"
published_at: "2026-04-18T19:00:00+08:00"
duration_ms: 5116000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: adao
    name: 阿岛
    aliases: []
    role: guest
  - id: zeyin
    name: 择因
    aliases: []
    role: guest
  - id: tommy-eastman
    name: Tommy Eastman
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1FVdpBTEbB/
    title: "当我们讨论 Agent Harness 时，我们究竟在讨论什么？ | 深度对谈: Minimax × Hermes Agent"
    preferred: true
    identifiers:
      bvid: BV1FVdpBTEbB
      aid: "116425071265790"
      cid: "37801102048"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "当我们在讨论 Harness 的时候，我们在讨论什么 | 深度对谈: Minimax × Hermes Agent"
    identifiers:
      guid: "69e96b5b1e94ae6921ee3c2b"
      apple_podcasts_id: "1729552193"
      episode_id: "1000764151431"
workflow:
  metadata: verified
  summary: draft
  transcript: machine
summary_basis:
  - complete-machine-transcript
summary:
  path: summary.zh-CN.md
  language: zh-CN
  source_transcript:
    path: transcript.zh-CN.md
    engine: bilibili-subtitles
    model: bilibili-ai-subtitle-zh
    selection_status: selected
    sha256: "3841198626e8d136740019c231fd55eeb8779f9d35939497270f00301a482376"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "3841198626e8d136740019c231fd55eeb8779f9d35939497270f00301a482376"
  generated_at: "2026-12-26T07:03:44.356674Z"
  translations: []
asr_artifacts:
  raw:
    path: asr/bilibili-subtitles/raw.json
    git_ignored: false
    format: podwiki-bilibili-subtitle-raw-json-v1
  refined:
    path: asr/bilibili-subtitles/refined.json
    git_ignored: false
    format: podwiki-bilibili-subtitle-refined-json-v1
  transcript:
    path: asr/bilibili-subtitles/transcript.zh-CN.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
  renderer: scripts/import_bilibili_subtitles.py
asr_runs:
  - id: bilibili-subtitles
    selection_status: selected
    engine: bilibili-subtitles
    model: bilibili-ai-subtitle-zh
    generated_at: "2026-12-26T07:03:44.356674Z"
    artifacts:
      raw: asr/bilibili-subtitles/raw.json
      refined: asr/bilibili-subtitles/refined.json
      transcript: asr/bilibili-subtitles/transcript.zh-CN.md
    options:
      acquisition_method: platform-ai-subtitle
      access_context: authenticated
      language: zh-CN
    quality:
      first_start_ms: 40
      last_end_ms: 5115420
      max_edge_gap_seconds: 30
      rendered_lines: 2458
      source_duration_ms: 5116000
      source_segments: 2458
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 当我们讨论 Agent Harness 时，我们究竟在讨论什么？ | 深度对谈: Minimax × Hermes Agent

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-04-18 · [B 站正片](https://www.bilibili.com/video/BV1FVdpBTEbB/)
- 主播为杨远骋（Koji）。
- 嘉宾为阿岛、择因、Tommy Eastman。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

MiniMax 的阿岛、择因和 Hermes Agent 的 Tommy Eastman 从一个常见的失望聊起，助手昨天做对了一件事，怎样让它今天还做得对，并让团队里其他人也用得上这套经验？

## 章节概览

- [00:05:14] 昨天做对的事怎样留下来
- [00:23:03] 新同事第一天需要什么
- [00:28:15] 谁在两次长回复之间传话
- [00:50:41] 技能怎么走出第一个人的电脑

## 核心议题

- 交给助手的事明明没变，为什么隔天再问一次，用户又得从头教？
- 几名助手一起工作，什么时候能省下人来回传话的时间，什么时候一个就够了？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `69e96b5b1e94ae6921ee3c2b`。发布日期和时间码取自 B 站视频版。这次直播对谈由发布者同步收录为播客正式单集。B 站中文轨保留了以英语进行的部分交流，双语段落和专名仍需人工复核。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
