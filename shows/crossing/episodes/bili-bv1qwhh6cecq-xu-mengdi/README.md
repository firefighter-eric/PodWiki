---
schema_version: 1
kind: episode
id: "crossing:bili-bv1qwhh6cecq"
show_id: crossing
episode_key: bili-bv1qwhh6cecq
episode_number: null
slug: bili-bv1qwhh6cecq-xu-mengdi
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1qwhh6cECq/
title: "【十字路口】“我看到了 Scaling Law 的信号\" | 对谈清华叉院助理教授徐梦迪：具身智能、世界模型、真正的泛化【视频播客】"
navigation_title: "徐梦迪 · 机器人如何举一反三"
catalog_keyword: "上下文学习"
published_at: "2026-09-21T04:16:47+08:00"
duration_ms: 4836000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: xu-mengdi
    name: 徐梦迪
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1qwhh6cECq/
    title: "【十字路口】“我看到了 Scaling Law 的信号\" | 对谈清华叉院助理教授徐梦迪：具身智能、世界模型、真正的泛化【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1qwhh6cECq
      aid: "117305203755547"
      cid: "42695721044"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "“我看到了 Scaling Law 的信号” | 对谈清华叉院助理教授徐梦迪：具身智能、世界模型、真正的泛化"
    identifiers:
      guid: "6ab0504f0916f6f8b4466ece"
      apple_podcasts_id: "1729552193"
      episode_id: "1000790849942"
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
    sha256: "8daadb0f00e372cf06df01cabc333198c756568ff85b9dbc452da2f052a0a852"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "8daadb0f00e372cf06df01cabc333198c756568ff85b9dbc452da2f052a0a852"
  generated_at: "2026-12-26T07:01:59.662067Z"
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
    generated_at: "2026-12-26T07:01:59.662067Z"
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
      last_end_ms: 4831040
      max_edge_gap_seconds: 30
      rendered_lines: 1982
      source_duration_ms: 4836000
      source_segments: 1982
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】“我看到了 Scaling Law 的信号" | 对谈清华叉院助理教授徐梦迪：具身智能、世界模型、真正的泛化【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-09-21 · [B 站正片](https://www.bilibili.com/video/BV1qwhh6cECq/)
- 主播为杨远骋（Koji）。
- 嘉宾为徐梦迪。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

徐梦迪用切蛋糕、拿杯子和收衣服三个动作，解释机器人怎样从已有经验出发，在陌生人家里学会一套新的做法，以及研究者该怎么判断它真的学会了。

## 章节概览

- [00:24:25] 工具能做什么，名字只说了一部分
- [00:49:47] 为什么平均误差会掩盖一次失败
- [00:56:37] 让机器人学会我家的规矩
- [01:04:05] 先决定要学什么，再决定采什么

## 核心议题

- 一台机械臂在二十步里有十七步做得很准，为什么仍然可能连杯子都拿不起来？
- 同样是收衣服，有人喜欢叠成方块，有人爱卷起来，机器人怎样才能跟着一户人家的习惯做事？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6ab0504f0916f6f8b4466ece`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
