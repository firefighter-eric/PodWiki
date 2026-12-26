---
schema_version: 1
kind: episode
id: "crossing:bili-bv1asuqz6eha"
show_id: crossing
episode_key: bili-bv1asuqz6eha
episode_number: null
slug: bili-bv1asuqz6eha-sand-ai
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1aSUQz6EHA/
title: "【十字路口】巨头环伺之下，如何做出世界第一的视频模型？｜对谈 Sand AI，复盘 MAGI-2 的几个关键决策【视频播客】"
navigation_title: "李凌志、王佳 · MAGI-2 的训练取舍"
catalog_keyword: "MAGI-2"
published_at: "2026-12-24T00:00:00+08:00"
duration_ms: 4346000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: li-lingzhi
    name: 李凌志
    aliases: []
    role: guest
  - id: wang-jia
    name: 王佳
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1aSUQz6EHA/
    title: "【十字路口】巨头环伺之下，如何做出世界第一的视频模型？｜对谈 Sand AI，复盘 MAGI-2 的几个关键决策【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1aSUQz6EHA
      aid: "117836269750242"
      cid: "44710956552"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "巨头环伺之下，如何做出世界第一的视频模型？｜对谈 Sand AI，复盘 MAGI-2 的几个关键决策"
    identifiers:
      guid: "6b2bf692ee39310e2e0bb421"
      apple_podcasts_id: "1729552193"
      episode_id: "1000809101477"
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
    sha256: "ef2d74f8920cb6ad040d7391f4176f23b65b8aba733ed2ecba96ea97f7f686ee"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "ef2d74f8920cb6ad040d7391f4176f23b65b8aba733ed2ecba96ea97f7f686ee"
  generated_at: "2026-12-26T06:36:57.332437Z"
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
    generated_at: "2026-12-26T06:36:57.332437Z"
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
      last_end_ms: 4344540
      max_edge_gap_seconds: 30
      rendered_lines: 1997
      source_duration_ms: 4346000
      source_segments: 1997
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】巨头环伺之下，如何做出世界第一的视频模型？｜对谈 Sand AI，复盘 MAGI-2 的几个关键决策【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-12-24 · [B 站正片](https://www.bilibili.com/video/BV1aSUQz6EHA/)
- 主播为杨远骋（Koji）。
- 嘉宾为李凌志、王佳。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

为让创作者能拿参考素材拍出更长的片段，Sand AI 调整了 MAGI-2 的训练目标、评测方法和团队分工，李凌志与王佳讲述了这些决定是怎么做出的。

## 章节概览

- [00:02:42] 创作者带进来的参考图怎么评
- [00:10:18] 为什么要留下带字幕的画面
- [00:34:09] 从五秒演示走向影视创作
- [00:40:08] 谁来追查一次训练异常

## 核心议题

- 一条带字幕、镜头晃动的视频，究竟该不该进入训练集？两位嘉宾解释了删掉这类素材可能损失什么。
- 从凌晨排查异常到发现机房湿度过高，团队的亲历让人看到，训练稳定性也取决于算法以外的条件。

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6b2bf692ee39310e2e0bb421`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
