---
schema_version: 1
kind: episode
id: "crossing:bili-bv1wzh1zcego"
show_id: crossing
episode_key: bili-bv1wzh1zcego
episode_number: null
slug: bili-bv1wzh1zcego-agentbay
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1wZh1zcEgo/
title: "【十字路口】“让天下没有难做的 Agent” | 对谈旭卿（阿里云无影事业部总裁）、安陈（AgentBay 产品负责人）【视频播客】"
navigation_title: "旭卿、安陈 · 智能体的云端环境"
catalog_keyword: "AgentBay"
published_at: "2025-08-28T15:55:01+08:00"
duration_ms: 3961000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: xuqing
    name: 旭卿
    aliases:
      - 张献涛
    role: guest
  - id: anchen
    name: 安陈
    aliases:
      - 屈立威
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1wZh1zcEgo/
    title: "【十字路口】“让天下没有难做的 Agent” | 对谈旭卿（阿里云无影事业部总裁）、安陈（AgentBay 产品负责人）【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1wZh1zcEgo
      aid: "115105274727088"
      cid: "31997755941"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "“让天下没有难做的 Agent” | 对谈旭卿（阿里云无影事业部总裁）、安陈（AgentBay 产品负责人）"
    identifiers:
      guid: "689efce251528e172ad7f729"
      apple_podcasts_id: "1729552193"
      episode_id: "1000722297014"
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
    sha256: "60a617ab4b9b19b976b6cd6d2d6250d9bb93131d9751c958f86114661d97f244"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "60a617ab4b9b19b976b6cd6d2d6250d9bb93131d9751c958f86114661d97f244"
  generated_at: "2026-12-26T07:06:15.003335Z"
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
    generated_at: "2026-12-26T07:06:15.003335Z"
    artifacts:
      raw: asr/bilibili-subtitles/raw.json
      refined: asr/bilibili-subtitles/refined.json
      transcript: asr/bilibili-subtitles/transcript.zh-CN.md
    options:
      acquisition_method: platform-ai-subtitle
      access_context: authenticated
      language: zh-CN
    quality:
      first_start_ms: 180
      last_end_ms: 3960380
      max_edge_gap_seconds: 30
      rendered_lines: 1847
      source_duration_ms: 3961000
      source_segments: 1847
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】“让天下没有难做的 Agent” | 对谈旭卿（阿里云无影事业部总裁）、安陈（AgentBay 产品负责人）【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2025-08-28 · [B 站正片](https://www.bilibili.com/video/BV1wZh1zcEgo/)
- 主播为杨远骋（Koji）。
- 嘉宾为旭卿、安陈。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

阿里云无影的旭卿和安陈聊 AgentBay，把智能体接到任务之后的工作讲到了一台具体的电脑上，那里要能打开网页、运行程序、保留进度，还要分清哪些东西可以动。

## 章节概览

- [00:06:07] 从想法到能动手的环境
- [00:14:47] 自建还是买现成服务
- [00:21:02] 看见屏幕上真正发生的事
- [00:33:24] 在排队的究竟是谁

## 核心议题

- 给新同事配齐电脑和工具以后，换成一个智能体来上班，还得准备哪些条件？
- 一万个请求同时进来，为什么最后需要的运行环境可能远远超过一万份？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `689efce251528e172ad7f729`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
