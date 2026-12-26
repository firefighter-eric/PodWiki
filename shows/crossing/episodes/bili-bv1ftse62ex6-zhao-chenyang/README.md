---
schema_version: 1
kind: episode
id: "crossing:bili-bv1ftse62ex6"
show_id: crossing
episode_key: bili-bv1ftse62ex6
episode_number: null
slug: bili-bv1ftse62ex6-zhao-chenyang
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1fTsE62Ex6/
title: "【十字路口】【年终复盘③】用 Kimi 加速 Kimi：RSI 前夜，一个 AI  infra 人的 10 个 Aha Moments｜对话赵晨阳【视频播客】"
navigation_title: "赵晨阳 · 用 Kimi 加速 Kimi"
catalog_keyword: "SGLang"
published_at: "2026-11-16T00:00:00+08:00"
duration_ms: 3986000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: zhao-chenyang
    name: 赵晨阳
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1fTsE62Ex6/
    title: "【十字路口】【年终复盘③】用 Kimi 加速 Kimi：RSI 前夜，一个 AI  infra 人的 10 个 Aha Moments｜对话赵晨阳【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1fTsE62Ex6
      aid: "117618736366294"
      cid: "43618470041"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "【年终复盘③】用 Kimi 加速 Kimi：RSI前夜，一个AI infra人的10个Aha Moments｜对话赵晨阳"
    identifiers:
      guid: "6af936ea14d01a26f8a9fd94"
      apple_podcasts_id: "1729552193"
      episode_id: "1000802091860"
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
    sha256: "76ab525e21150022306e053b77b08281412450bbf8ccbbc6b484bdde54c3726f"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "76ab525e21150022306e053b77b08281412450bbf8ccbbc6b484bdde54c3726f"
  generated_at: "2026-12-26T06:47:38.183679Z"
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
    generated_at: "2026-12-26T06:47:38.183679Z"
    artifacts:
      raw: asr/bilibili-subtitles/raw.json
      refined: asr/bilibili-subtitles/refined.json
      transcript: asr/bilibili-subtitles/transcript.zh-CN.md
    options:
      acquisition_method: platform-ai-subtitle
      access_context: authenticated
      language: zh-CN
    quality:
      first_start_ms: 160
      last_end_ms: 3982160
      max_edge_gap_seconds: 30
      rendered_lines: 1937
      source_duration_ms: 3986000
      source_segments: 1937
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】【年终复盘③】用 Kimi 加速 Kimi：RSI 前夜，一个 AI  infra 人的 10 个 Aha Moments｜对话赵晨阳【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-11-16 · [B 站正片](https://www.bilibili.com/video/BV1fTsE62Ex6/)
- 主播为杨远骋（Koji）。
- 嘉宾为赵晨阳。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

赵晨阳试着让 Kimi 为自己的推理引擎写代码，随即遇到一个更难的问题，怎样低成本地判断改动有没有用，又由谁为最后合入的代码负责？

## 章节概览

- [00:03:59] 让模型参与优化自己的运行方式
- [00:09:15] 好不好评，决定了能迭代多快
- [00:35:51] 从挑选出来的演示到眼前的任务
- [01:05:31] 生成代码以后谁负责

## 核心议题

- 从一款小型语音模型到一本小说，赵晨阳把自动评测有效的条件和它容易失灵的地方放在一起讨论。
- 一位曾经质疑智能体演示可信度的工程师，为什么在看到身边人操作老软件之后改变了用法？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6af936ea14d01a26f8a9fd94`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
