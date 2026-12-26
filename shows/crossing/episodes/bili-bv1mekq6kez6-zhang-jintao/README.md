---
schema_version: 1
kind: episode
id: "crossing:bili-bv1mekq6kez6"
show_id: crossing
episode_key: bili-bv1mekq6kez6
episode_number: null
slug: bili-bv1mekq6kez6-zhang-jintao
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1meKq6KEz6/
title: "【十字路口】快一点！再快一点！快到世界能实时生成｜和生数科技张金涛聊：Vidu S1、推理加速、实时交互视频【视频播客】"
navigation_title: "张金涛 · 实时视频生成"
catalog_keyword: "Vidu"
published_at: "2026-07-20T00:00:00+08:00"
duration_ms: 2472000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: zhang-jintao
    name: 张金涛
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1meKq6KEz6/
    title: "【十字路口】快一点！再快一点！快到世界能实时生成｜和生数科技张金涛聊：Vidu S1、推理加速、实时交互视频【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1meKq6KEz6
      aid: "116945064034400"
      cid: "40091651715"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "快一点！再快一点！快到世界能实时生成｜和生数科技张金涛聊：Vidu S1、推理加速、实时交互视频"
    identifiers:
      guid: "6a5c6a91a3fec224d59fd014"
      apple_podcasts_id: "1729552193"
      episode_id: "1000777438785"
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
    sha256: "bd60b9f900f6b1ae92879cb649744f32b7ac12b74fa134f83bc0df3fbaf09a30"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "bd60b9f900f6b1ae92879cb649744f32b7ac12b74fa134f83bc0df3fbaf09a30"
  generated_at: "2026-12-26T07:02:00.938248Z"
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
    generated_at: "2026-12-26T07:02:00.938248Z"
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
      last_end_ms: 2470690
      max_edge_gap_seconds: 30
      rendered_lines: 1075
      source_duration_ms: 2472000
      source_segments: 1075
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】快一点！再快一点！快到世界能实时生成｜和生数科技张金涛聊：Vidu S1、推理加速、实时交互视频【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-07-20 · [B 站正片](https://www.bilibili.com/video/BV1meKq6KEz6/)
- 主播为杨远骋（Koji）。
- 嘉宾为张金涛。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

张金涛用 Vidu S1 的开发经历解释实时视频的速度门槛，单次计算更快只是第一步，模型还要持续跟上播放、回应新动作，并在许多人同时使用时保持稳定。

## 章节概览

- [00:05:50] 更快的硬件也要算得够准
- [00:07:39] 能少算的部分先找出来
- [00:12:09] 播放进度不会停下来等模型
- [00:25:53] 定制到哪一步才合适

## 核心议题

- 把十秒视频的生成时间从五十分钟缩到十分钟，离能和屏幕里的角色聊天还有多远？
- 显卡上明明有更快的计算单元，为什么直接把计算精度降下来，得到的画面却可能没法用？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6a5c6a91a3fec224d59fd014`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
