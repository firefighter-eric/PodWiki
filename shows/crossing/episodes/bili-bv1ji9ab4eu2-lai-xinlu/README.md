---
schema_version: 1
kind: episode
id: "crossing:bili-bv1ji9ab4eu2"
show_id: crossing
episode_key: bili-bv1ji9ab4eu2
episode_number: null
slug: bili-bv1ji9ab4eu2-lai-xinlu
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1Ji9aB4Eu2/
title: "【十字路口】探秘 Claude Code，搞懂 Agent Harness｜对谈来新璐【视频播客】"
navigation_title: "来新璐 · 理解 Agent Harness"
catalog_keyword: "Harness"
published_at: "2026-05-06T00:00:00+08:00"
duration_ms: 2866000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: lai-xinlu
    name: 来新璐
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1Ji9aB4Eu2/
    title: "【十字路口】探秘 Claude Code，搞懂 Agent Harness｜对谈来新璐【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1Ji9aB4Eu2
      aid: "116493169789912"
      cid: "37972476159"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "探秘 Claude Code，搞懂 Agent Harness｜对谈来新璐"
    identifiers:
      guid: "69f2e83fbb3ffa11e59dec82"
      apple_podcasts_id: "1729552193"
      episode_id: "1000766263837"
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
    sha256: "b4d959b5f3bea79c587bb74c63d3e40e37a6c461ac9eea19f46ad700c7412f7f"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "b4d959b5f3bea79c587bb74c63d3e40e37a6c461ac9eea19f46ad700c7412f7f"
  generated_at: "2026-12-26T07:03:43.717714Z"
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
    generated_at: "2026-12-26T07:03:43.717714Z"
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
      last_end_ms: 2865560
      max_edge_gap_seconds: 30
      rendered_lines: 1380
      source_duration_ms: 2866000
      source_segments: 1380
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】探秘 Claude Code，搞懂 Agent Harness｜对谈来新璐【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-05-06 · [B 站正片](https://www.bilibili.com/video/BV1Ji9aB4Eu2/)
- 主播为杨远骋（Koji）。
- 嘉宾为来新璐。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

来新璐用多人接力写编译器的例子拆解 Agent Harness，解释模型怎样拿到工具、在工作中断后接着做，以及为什么负责验收的助手不该顺手把答案改了。

## 章节概览

- [00:07:09] 从想法到实际操作
- [00:09:32] 新窗口如何接上旧工程
- [00:11:00] 测试通过究竟证明了什么
- [00:35:02] 升级后能不能用上改进

## 核心议题

- 聊天窗口已经装不下前面的工作，下一轮模型怎样知道同伴改了哪些文件、还缺哪一步？
- 昨天为了照顾一个能力较弱的模型写下的操作顺序，明天会不会挡住更好的解法？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `69f2e83fbb3ffa11e59dec82`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
