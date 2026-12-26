---
schema_version: 1
kind: episode
id: "crossing:bili-bv12atf6eet9"
show_id: crossing
episode_key: bili-bv12atf6eet9
episode_number: null
slug: bili-bv12atf6eet9-kevin-ding
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV12AtF6EEt9/
title: "【十字路口】AI 下半场，不会只剩一个超级模型｜对谈 Kevin Ding：Pyromind 创始人/CEO【视频播客】"
navigation_title: "Kevin Ding · 强化学习服务"
catalog_keyword: "Pyromind"
published_at: "2026-08-31T00:00:00+08:00"
duration_ms: 2935000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: kevin-ding
    name: Kevin Ding
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV12AtF6EEt9/
    title: "【十字路口】AI 下半场，不会只剩一个超级模型｜对谈 Kevin Ding：Pyromind 创始人/CEO【视频播客】"
    preferred: true
    identifiers:
      bvid: BV12AtF6EEt9
      aid: "117170650549053"
      cid: "41343978395"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "AI 下半场，不会只剩一个超级模型｜对谈 Kevin Ding：Pyromind 创始人/CEO"
    identifiers:
      guid: "6a90fc5e1352af56ff3d48af"
      apple_podcasts_id: "1729552193"
      episode_id: "1000786835783"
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
    sha256: "a092629355e891dff8bb8813f247cb93c1f854a474081cfba38138a693d124d7"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "a092629355e891dff8bb8813f247cb93c1f854a474081cfba38138a693d124d7"
  generated_at: "2026-12-26T07:02:00.414567Z"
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
    generated_at: "2026-12-26T07:02:00.414567Z"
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
      last_end_ms: 2933560
      max_edge_gap_seconds: 30
      rendered_lines: 1416
      source_duration_ms: 2935000
      source_segments: 1416
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】AI 下半场，不会只剩一个超级模型｜对谈 Kevin Ding：Pyromind 创始人/CEO【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-08-31 · [B 站正片](https://www.bilibili.com/video/BV12AtF6EEt9/)
- 主播为杨远骋（Koji）。
- 嘉宾为Kevin Ding。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

Kevin Ding 回看 Pyromind 服务企业客户时遇到的难题，训练平台能省下搭机器的力气，但客户还得告诉模型什么算做得好，并在订单变化后继续检查它的表现。

## 章节概览

- [00:06:17] 训练跑起来之后，人还在忙什么
- [00:10:25] 第一次进厂为什么还得派人
- [00:23:28] 怎样判断一个需求值得接
- [00:27:55] 小模型还得知道自己何时该求助

## 核心议题

- 一条看似从来没变过的生产线，为什么会让昨天还能用的质检模型逐渐失准？
- 一个问题先交给本机的小模型，它要学会什么，才知道该自己答还是请大模型接手？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6a90fc5e1352af56ff3d48af`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
