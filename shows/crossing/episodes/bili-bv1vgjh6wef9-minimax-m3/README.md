---
schema_version: 1
kind: episode
id: "crossing:bili-bv1vgjh6wef9"
show_id: crossing
episode_key: bili-bv1vgjh6wef9
episode_number: null
slug: bili-bv1vgjh6wef9-minimax-m3
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1VGjh6WEf9/
title: "【十字路口】对话 MiniMax 闫俊杰：M3、10X 计划、10T 模型、和智能的终局【视频播客】"
navigation_title: "闫俊杰、张佳圆、何涛、虞扬 · M3 与智能体工程"
catalog_keyword: "MiniMax"
published_at: "2026-06-22T00:00:00+08:00"
duration_ms: 2283000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: yan-junjie
    name: 闫俊杰
    aliases:
      - IO
    role: guest
  - id: zhang-jiayuan
    name: 张佳圆
    aliases: []
    role: guest
  - id: he-tao
    name: 何涛
    aliases: []
    role: guest
  - id: yu-yang
    name: 虞扬
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1VGjh6WEf9/
    title: "【十字路口】对话 MiniMax 闫俊杰：M3、10X 计划、10T 模型、和智能的终局【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1VGjh6WEf9
      aid: "116787928697425"
      cid: "39301549692"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "对话 MiniMax 闫俊杰：M3、10X 计划、10T 模型、和智能的终局"
    identifiers:
      guid: "6a374ab075ba9e0c53368f7e"
      apple_podcasts_id: "1729552193"
      episode_id: "1000773616677"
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
    sha256: "978c2380758d34a5a8b0f2ef15307b368d3ed3bf0ce4ad5156c8e81bde3ac9c4"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "978c2380758d34a5a8b0f2ef15307b368d3ed3bf0ce4ad5156c8e81bde3ac9c4"
  generated_at: "2026-12-26T07:02:01.619639Z"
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
    generated_at: "2026-12-26T07:02:01.619639Z"
    artifacts:
      raw: asr/bilibili-subtitles/raw.json
      refined: asr/bilibili-subtitles/refined.json
      transcript: asr/bilibili-subtitles/transcript.zh-CN.md
    options:
      acquisition_method: platform-ai-subtitle
      access_context: authenticated
      language: zh-CN
    quality:
      first_start_ms: 80
      last_end_ms: 2281760
      max_edge_gap_seconds: 30
      rendered_lines: 1075
      source_duration_ms: 2283000
      source_segments: 1075
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】对话 MiniMax 闫俊杰：M3、10X 计划、10T 模型、和智能的终局【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-06-22 · [B 站正片](https://www.bilibili.com/video/BV1VGjh6WEf9/)
- 主播为杨远骋（Koji）。
- 嘉宾为闫俊杰、张佳圆、何涛、虞扬。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

在 MiniMax 的开发者活动现场，闫俊杰、张佳圆、何涛和虞扬从 M3 聊到软件交付，讨论写代码越来越容易之后，谁来决定该做什么、怎么验收、出了问题谁负责。

## 章节概览

- [00:04:15] 写和查可以由不同模型承担
- [00:10:26] 用户未必说得清自己需要什么
- [00:20:06] 先说清哪些功能不做
- [00:29:04] 好结果由谁定义

## 核心议题

- 为什么一套能完成许多任务的模型，在实际工作中还要请另一个模型来检查结果？
- 开源项目每天收到大量改动，维护者要先讲清哪些事，才能让陌生人写出的代码接得起来？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6a374ab075ba9e0c53368f7e`。发布日期和时间码取自 B 站视频版。发布者将 MiniMax Dev Meetup 现场对话作为正式播客单集发布。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
