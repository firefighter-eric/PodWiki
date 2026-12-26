---
schema_version: 1
kind: episode
id: "crossing:bili-bv1a3yzz5e3c"
show_id: crossing
episode_key: bili-bv1a3yzz5e3c
episode_number: null
slug: bili-bv1a3yzz5e3c-zeng-xiaodong
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1A3yzz5E3C/
title: "端侧AI正在迎来历史性拐点？｜对话曾晓东：无界方舟创始人/CEO"
navigation_title: "曾晓东 · 端侧模型的机会"
catalog_keyword: "端侧AI"
published_at: "2026-11-25T11:40:59+08:00"
duration_ms: 4051000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: zeng-xiaodong
    name: 曾晓东
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1A3yzz5E3C/
    title: "【十字路口】【年终复盘③】用 Kimi 加速 Kimi：RSI 前夜，一个 AI  infra 人的 10 个 Aha Moments｜对话赵晨阳【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1A3yzz5E3C
      aid: "117674990372783"
      cid: "43902042549"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "端侧AI正在迎来历史性拐点？｜对话曾晓东：无界方舟创始人/CEO"
    identifiers:
      guid: "6b05b60544e24a385c034004"
      apple_podcasts_id: "1729552193"
      episode_id: "1000803830218"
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
    sha256: "dab21e31c5ed43034fbde4cdfb8492ee566accf7550d9b901ca9adc62c174ae8"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "dab21e31c5ed43034fbde4cdfb8492ee566accf7550d9b901ca9adc62c174ae8"
  generated_at: "2026-12-26T06:47:38.115172Z"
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
    generated_at: "2026-12-26T06:47:38.115172Z"
    artifacts:
      raw: asr/bilibili-subtitles/raw.json
      refined: asr/bilibili-subtitles/refined.json
      transcript: asr/bilibili-subtitles/transcript.zh-CN.md
    options:
      acquisition_method: platform-ai-subtitle
      access_context: authenticated
      language: zh-CN
    quality:
      first_start_ms: 0
      last_end_ms: 4047280
      max_edge_gap_seconds: 30
      rendered_lines: 1846
      source_duration_ms: 4051000
      source_segments: 1846
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 端侧AI正在迎来历史性拐点？｜对话曾晓东：无界方舟创始人/CEO

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-11-25 · [B 站正片](https://www.bilibili.com/video/BV1A3yzz5E3C/)
- 主播为杨远骋（Koji）。
- 嘉宾为曾晓东。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

一副耳机只卖一次，用户却可能每天调用模型，曾晓东从这笔持续发生的费用出发，解释无界方舟为什么要让模型在耳机盒、手机和笔记本上运行。

## 章节概览

- [00:05:42] 每卖出一副耳机，后面还有一笔账
- [00:16:29] 能装下和能流畅运行是两道题
- [00:39:33] 为什么要把推理框架打开
- [01:04:13] 最后一步是让普通人能装好

## 核心议题

- 给耳机加上语音助手，计算放在耳机盒、配对的手机还是云端？三个位置对应不同的硬件要求和后续费用。
- 一台电脑存得下模型，为什么回答起来依然很慢？从一次生成要搬多少数据入手，能听懂带宽怎样影响体验。

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6b05b60544e24a385c034004`。发布日期和时间码取自 B 站视频版。B 站稿件标题与赵晨阳那期重复。本页使用播客目录中的单集标题，视频开场、嘉宾和介绍均对应曾晓东访谈。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
