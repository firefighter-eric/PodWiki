---
schema_version: 1
kind: episode
id: "crossing:bili-bv1ys8x6femi"
show_id: crossing
episode_key: bili-bv1ys8x6femi
episode_number: null
slug: bili-bv1ys8x6femi-huang-yi
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1yS8x6fEmi/
title: "【十字路口】22 岁的具身 CEO、5 轮融资、过亿美元、“不知天有多高”、“一年吃了十年的苦”｜对谈黄一：萝博派对创始人/CEO【视频播客】"
navigation_title: "黄一 · 萝博派对创业记"
catalog_keyword: "萝博派对"
published_at: "2026-08-24T00:00:00+08:00"
duration_ms: 3772720
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: huang-yi
    name: 黄一
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1yS8x6fEmi/
    title: "【十字路口】22 岁的具身 CEO、5 轮融资、过亿美元、“不知天有多高”、“一年吃了十年的苦”｜对谈黄一：萝博派对创始人/CEO【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1yS8x6fEmi
      aid: "117144092151352"
      cid: "41213034727"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "22 岁的具身 CEO、5 轮融资、过亿美元、“不知天有多高”、“一年吃了十年的苦”｜对谈黄一：萝博派对创始人/CEO"
    identifiers:
      guid: "6a8aab34ef65145dfcc3ea11"
      apple_podcasts_id: "1729552193"
      episode_id: "1000785314199"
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
    sha256: "258e629a673d8f1a69ddea0606482d8a0920551bfedfc632912350d4815b203e"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  selection_status: selected
  sha256: "258e629a673d8f1a69ddea0606482d8a0920551bfedfc632912350d4815b203e"
  generated_at: "2026-12-26T07:42:33.839665Z"
  translations: []
  options:
    max_sentence_characters: 160
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 16
    final_leaf_chunk_count: 16
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 65536
    token_budget_scope: adaptive-bisect-per-leaf-v2
  quality:
    source_chunks: 16
    aligned_chunks: 16
    alignment_items: 21642
    sentence_segments: 598
    source_segments: 598
    refined_segments: 598
    rendered_blocks: 126
    rendered_lines: 598
  performance:
    model_load_seconds: 0.19
    transcription_seconds: 169.081
    prompt_tokens: 49336
    generation_tokens: 14293
    attempt_prompt_tokens: 49336
    attempt_generation_tokens: 14293
    generation_call_count: 16
    prompt_tokens_per_second: 291.79
    generation_tokens_per_second: 84.534
    aligner_load_seconds: 0.228
    alignment_seconds: 43.047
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
    generated_at: "2026-12-26T07:42:33.839665Z"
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
      planned_chunk_count: 16
      final_leaf_chunk_count: 16
      adaptive_split_count: 0
      adaptive_split_algorithm: adaptive-low-energy-bisect-v1
      adaptive_min_leaf_samples: 320000
      adaptive_max_depth: 4
      adaptive_max_split_count: 64
      adaptive_energy_window_samples: 1600
      adaptive_quantization: pcm-s16-round-half-away-v1
      adaptive_tie_break: energy-center-left-v1
      effective_total_token_budget: 65536
      token_budget_scope: adaptive-bisect-per-leaf-v2
    quality:
      source_chunks: 16
      aligned_chunks: 16
      alignment_items: 21642
      sentence_segments: 598
      source_segments: 598
      refined_segments: 598
      rendered_blocks: 126
      rendered_lines: 598
    performance:
      model_load_seconds: 0.19
      transcription_seconds: 169.081
      prompt_tokens: 49336
      generation_tokens: 14293
      attempt_prompt_tokens: 49336
      attempt_generation_tokens: 14293
      generation_call_count: 16
      prompt_tokens_per_second: 291.79
      generation_tokens_per_second: 84.534
      aligner_load_seconds: 0.228
      alignment_seconds: 43.047
local_audio_cache:
  path: .cache/media/crossing/bili-bv1ys8x6femi-huang-yi/source.m4a
  metadata_path: .cache/media/crossing/bili-bv1ys8x6femi-huang-yi/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T06:47:27.287611Z"
  verified_at: "2026-12-26T06:47:27.287611Z"
  size_bytes: 60558379
  duration_ms: 3772720
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  sha256: ad0fb6bf6a99c180388762e22f092b61da5ddca686aa346f491fe6f06ee65e78
last_verified_at: '2026-12-26'
---

# 【十字路口】22 岁的具身 CEO、5 轮融资、过亿美元、“不知天有多高”、“一年吃了十年的苦”｜对谈黄一：萝博派对创始人/CEO【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。登录播放器未提供中文字幕轨，使用 B 站公开音轨在本机转写和对齐。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-08-24 · [B 站正片](https://www.bilibili.com/video/BV1yS8x6fEmi/)
- 主播为杨远骋（Koji）。
- 嘉宾为黄一。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

黄一把创业第一年称作被压缩的人生，第一代机器人开源后招来的几位同路人、客户装箱时遇到的麻烦和有限的产能，接连改写了他对做硬件的判断。

## 章节概览

- [00:02:47] 第一笔外部资金到来之前
- [00:16:58] 一次谈了好几天的招募
- [00:19:35] 开源先帮他找到了人
- [00:32:23] 能动起来之后，先试试能否装回箱子

## 核心议题

- 一个自己都觉得没多大用处的原型，为什么会让团队决定继续开源？
- 学校买回一箱机器人散件，和客户收到一台可以反复使用的产品，分别需要团队把什么做好？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6a8aab34ef65145dfcc3ea11`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
