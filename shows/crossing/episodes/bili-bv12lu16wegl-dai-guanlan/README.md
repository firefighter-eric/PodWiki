---
schema_version: 1
kind: episode
id: "crossing:bili-bv12lu16wegl"
show_id: crossing
episode_key: bili-bv12lu16wegl
episode_number: null
slug: bili-bv12lu16wegl-dai-guanlan
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV12Lu16wEgL/
title: "【十字路口】「模型能力已经够了，要卷就卷 infra」｜对谈戴冠兰：Runta 创始人【视频播客】"
navigation_title: "戴冠兰 · 模型基础设施"
catalog_keyword: "Runta"
published_at: "2026-08-10T00:00:00+08:00"
duration_ms: 3385000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: dai-guanlan
    name: 戴冠兰
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV12Lu16wEgL/
    title: "【十字路口】「模型能力已经够了，要卷就卷 infra」｜对谈戴冠兰：Runta 创始人【视频播客】"
    preferred: true
    identifiers:
      bvid: BV12Lu16wEgL
      aid: "117064182270460"
      cid: "40737901369"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "「模型能力已经够了，要卷就卷 infra」｜对谈戴冠兰：Runta 创始人"
    identifiers:
      guid: "6a773808c4079d62c57f5802"
      apple_podcasts_id: "1729552193"
      episode_id: "1000781259317"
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
    sha256: "00952cd34a726d0273563e479ef54f69bf93353fc3390585f18a189ae57908d7"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "00952cd34a726d0273563e479ef54f69bf93353fc3390585f18a189ae57908d7"
  generated_at: "2026-12-26T07:02:00.549737Z"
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
    generated_at: "2026-12-26T07:02:00.549737Z"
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
      last_end_ms: 3384380
      max_edge_gap_seconds: 30
      rendered_lines: 1609
      source_duration_ms: 3385000
      source_segments: 1609
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】「模型能力已经够了，要卷就卷 infra」｜对谈戴冠兰：Runta 创始人【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-08-10 · [B 站正片](https://www.bilibili.com/video/BV12Lu16wEgL/)
- 主播为杨远骋（Koji）。
- 嘉宾为戴冠兰。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

戴冠兰从一张员工用量排行榜和一封询价邮件讲起，解释 Runta 为什么关心智能体运行时占用多少资源、拿到哪些权限，以及出错后谁来负责。

## 章节概览

- [00:08:17] 用量榜怎样改变了使用方式
- [00:21:36] 跑完一段代码和持续工作有何差别
- [00:25:44] 写好邮件和按下发送键
- [00:32:44] 工程师面对的判断题

## 核心议题

- 一家公司鼓励员工放开手用模型，为什么又开始问每个人把额度花到了哪里？
- 执行几秒钟的代码和持续工作几天的助手，对承载它们的计算环境提出了哪些不同要求？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6a773808c4079d62c57f5802`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
