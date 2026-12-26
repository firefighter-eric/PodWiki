---
schema_version: 1
kind: episode
id: "crossing:bili-bv1ktfzzjeml"
show_id: crossing
episode_key: bili-bv1ktfzzjeml
episode_number: null
slug: bili-bv1ktfzzjeml-zhu-guangxiang
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1ktFZzJEML/
title: "【视频播客】Vibe Coding 下半场：四大天王，和想赢的人｜对话朱广翔：百度秒哒产品总经理【十字路口】"
navigation_title: "朱广翔 · 秒哒与应用开发"
catalog_keyword: "秒哒"
published_at: "2026-02-09T00:00:00+08:00"
duration_ms: 3294941
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: zhu-guangxiang
    name: 朱广翔
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1ktFZzJEML/
    title: "【视频播客】Vibe Coding 下半场：四大天王，和想赢的人｜对话朱广翔：百度秒哒产品总经理【十字路口】"
    preferred: true
    identifiers:
      bvid: BV1ktFZzJEML
      aid: "116033423738512"
      cid: "35905342106"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "Vibe Coding 下半场：四大天王，和想赢的人｜对话朱广翔：百度秒哒产品总经理"
    identifiers:
      guid: "6985820dc78b823892eb4642"
      apple_podcasts_id: "1729552193"
      episode_id: "1000748782243"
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
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: "a5dee57ccd4dbeae49d0914a8ae705458ce8a8a09a1453bd795d19d9c8b016f9"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  selection_status: selected
  sha256: "a5dee57ccd4dbeae49d0914a8ae705458ce8a8a09a1453bd795d19d9c8b016f9"
  generated_at: "2026-12-26T08:27:07.353231Z"
  translations: []
  options:
    max_sentence_characters: 160
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 14
    final_leaf_chunk_count: 14
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 57344
    token_budget_scope: adaptive-bisect-per-leaf-v2
  quality:
    source_chunks: 14
    aligned_chunks: 14
    alignment_items: 19633
    sentence_segments: 582
    source_segments: 582
    refined_segments: 582
    rendered_blocks: 112
    rendered_lines: 582
  performance:
    model_load_seconds: 0.438
    transcription_seconds: 198.882
    prompt_tokens: 43088
    generation_tokens: 13557
    attempt_prompt_tokens: 43088
    attempt_generation_tokens: 13557
    generation_call_count: 14
    prompt_tokens_per_second: 216.651
    generation_tokens_per_second: 68.166
    aligner_load_seconds: 0.218
    alignment_seconds: 21.271
  access_context: anonymous
asr_artifacts:
  raw:
    path: asr/qwen3-asr/raw.json
    git_ignored: false
    format: podwiki-raw-asr-json-v1
  aligned:
    path: asr/qwen3-asr/aligned.json.gz
    git_ignored: false
    format: podwiki-aligned-asr-json-v1
  refined:
    path: asr/qwen3-asr/refined.json
    git_ignored: false
    format: podwiki-refined-asr-json-v1
  transcript:
    path: asr/qwen3-asr/transcript.zh-CN.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
  renderer: scripts/render_asr_transcript.py
asr_runs:
  - id: qwen3-asr-1.7b-8bit
    selection_status: selected
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
    generated_at: "2026-12-26T08:27:07.353231Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
    options:
      max_sentence_characters: 160
      temperature: 0.0
      max_tokens_per_chunk: 4096
      chunk_duration_seconds: 240.0
      planned_chunk_count: 14
      final_leaf_chunk_count: 14
      adaptive_split_count: 0
      adaptive_split_algorithm: adaptive-low-energy-bisect-v1
      adaptive_min_leaf_samples: 320000
      adaptive_max_depth: 4
      adaptive_max_split_count: 64
      adaptive_energy_window_samples: 1600
      adaptive_quantization: pcm-s16-round-half-away-v1
      adaptive_tie_break: energy-center-left-v1
      effective_total_token_budget: 57344
      token_budget_scope: adaptive-bisect-per-leaf-v2
    quality:
      source_chunks: 14
      aligned_chunks: 14
      alignment_items: 19633
      sentence_segments: 582
      source_segments: 582
      refined_segments: 582
      rendered_blocks: 112
      rendered_lines: 582
    performance:
      model_load_seconds: 0.438
      transcription_seconds: 198.882
      prompt_tokens: 43088
      generation_tokens: 13557
      attempt_prompt_tokens: 43088
      attempt_generation_tokens: 13557
      generation_call_count: 14
      prompt_tokens_per_second: 216.651
      generation_tokens_per_second: 68.166
      aligner_load_seconds: 0.218
      alignment_seconds: 21.271
local_audio_cache:
  path: .cache/media/crossing/bili-bv1ktfzzjeml-zhu-guangxiang/source.m4a
  metadata_path: .cache/media/crossing/bili-bv1ktfzzjeml-zhu-guangxiang/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T06:51:17.409542Z"
  verified_at: "2026-12-26T06:51:17.409542Z"
  size_bytes: 31617370
  duration_ms: 3294941
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  sha256: d8df5aae62f0dda018814fae91b4b94f1ca835150d17cc96cc08b9a9388b1671
last_verified_at: '2026-12-26'
---

# 【视频播客】Vibe Coding 下半场：四大天王，和想赢的人｜对话朱广翔：百度秒哒产品总经理【十字路口】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。登录播放器未提供中文字幕轨，使用 B 站公开音轨在本机转写和对齐。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-02-09 · [B 站正片](https://www.bilibili.com/video/BV1ktFZzJEML/)
- 主播为杨远骋（Koji）。
- 嘉宾为朱广翔。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

写了二十年代码的朱广翔谈百度秒哒如何让不写代码的人交付一款应用，从一家门窗店的预览功能讲到产品需求怎么确认、改了十几轮以后还要怎样继续维护。

## 章节概览

- [00:11:59] 客户愿意为什么付钱
- [00:23:17] 把页面发给别人之后
- [00:29:21] 一句话离一份产品需求有多远
- [00:38:46] 为什么前几轮能改，后来却改不动

## 核心议题

- 一家门窗店已经有商品图片，为什么还愿意花钱让顾客上传自家客厅的照片？
- 用户只说了一句话就想做应用，秒哒为什么要先给他看一份可以修改的产品文档？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6985820dc78b823892eb4642`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
