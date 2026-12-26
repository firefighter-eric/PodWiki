---
schema_version: 1
kind: episode
id: "crossing:bili-bv1wqxpbueke"
show_id: crossing
episode_key: bili-bv1wqxpbueke
episode_number: null
slug: bili-bv1wqxpbueke-yu-wenyuan
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1wQXPBUEkE/
title: "【十字路口】「1 亿 TOKEN 俱乐部」挤爆了，AI 的燃料不够了｜对谈于文渊：阿里云百炼技术负责人【视频播客】"
navigation_title: "于文渊 · Token 供需"
catalog_keyword: "百炼"
published_at: "2026-03-30T00:00:00+08:00"
duration_ms: 1877000
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: yu-wenyuan
    name: 于文渊
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1wQXPBUEkE/
    title: "【十字路口】「1 亿 TOKEN 俱乐部」挤爆了，AI 的燃料不够了｜对谈于文渊：阿里云百炼技术负责人【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1wQXPBUEkE
      aid: "116299610981639"
      cid: "37013882722"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "「1 亿 TOKEN 俱乐部」挤爆了，AI 的燃料不够了｜对谈于文渊：阿里云百炼技术负责人"
    identifiers:
      guid: "69c24455521e5c0a80c3ff92"
      apple_podcasts_id: "1729552193"
      episode_id: "1000758055376"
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
    sha256: "423a83c6b9ce0dc986dcd503460bdccabc52e91e9b2c497b0382574770379e61"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: platform-ai-subtitle
  asr_script: scripts/import_bilibili_subtitles.py
  engine: bilibili-subtitles
  model: bilibili-ai-subtitle-zh
  selection_status: selected
  sha256: "423a83c6b9ce0dc986dcd503460bdccabc52e91e9b2c497b0382574770379e61"
  generated_at: "2026-12-26T07:03:45.003782Z"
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
    generated_at: "2026-12-26T07:03:45.003782Z"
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
      last_end_ms: 1876180
      max_edge_gap_seconds: 30
      rendered_lines: 836
      source_duration_ms: 1877000
      source_segments: 836
local_audio_cache: null
last_verified_at: '2026-12-26'
---

# 【十字路口】「1 亿 TOKEN 俱乐部」挤爆了，AI 的燃料不够了｜对谈于文渊：阿里云百炼技术负责人【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。B 站播放器的中文 AI 字幕提供了原始时间码。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-03-30 · [B 站正片](https://www.bilibili.com/video/BV1wQXPBUEkE/)
- 主播为杨远骋（Koji）。
- 嘉宾为于文渊。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

阿里云百炼技术负责人于文渊从重度编程用户的一天讲起，解释 Token 总量之外，为什么云平台更怕请求挤在同一刻，写出代码以后又有哪些事得留给工程师判断。

## 章节概览

- [00:06:34] 一亿 Token 能说明多少
- [00:07:33] 机器忙的时候人等了多久
- [00:13:25] 自己买卡之后还要算的账
- [00:18:12] 原型跑通之后的检查

## 核心议题

- 两个用户一天消耗的 Token 一样多，他们占用的算力和等待的时间也会一样吗？
- 如果企业自己买一批 GPU 就能把支出算清楚，为什么还会把模型推理交给外部平台？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `69c24455521e5c0a80c3ff92`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
