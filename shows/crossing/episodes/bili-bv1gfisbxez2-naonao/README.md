---
schema_version: 1
kind: episode
id: "crossing:bili-bv1gfisbxez2"
show_id: crossing
episode_key: bili-bv1gfisbxez2
episode_number: null
slug: bili-bv1gfisbxez2-naonao
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1GfiSBXEz2/
title: "2026，AI视频「大年」将至｜对谈OiiOii创始人闹闹：亲历微信与字节后，如何抓住下一波机会？"
navigation_title: "闹闹 · AI 动画创作"
catalog_keyword: "OiiOii"
published_at: "2026-01-08T11:18:00+08:00"
duration_ms: 3981549
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: naonao
    name: 闹闹
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1GfiSBXEz2/
    title: "【十字路口】2026，AI视频「大年」将至｜对谈OiiOii创始人闹闹：亲历微信与字节后，如何抓住下一波机会？【视频播客】 ➤ 我认为 2026 会是 AI +"
    preferred: true
    identifiers:
      bvid: BV1GfiSBXEz2
      aid: "115857279682714"
      cid: "35254635934"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "2026，AI视频「大年」将至｜对谈OiiOii创始人闹闹：亲历微信与字节后，如何抓住下一波机会？"
    identifiers:
      guid: "695d9741c1e012a7abb9ebc2"
      apple_podcasts_id: "1729552193"
      episode_id: "1000744043977"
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
    sha256: "ae2a0d09ffdc4e5bd23c8faba464816aa7d7cf86fd702de425d7aad695aa99a2"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  selection_status: selected
  sha256: "ae2a0d09ffdc4e5bd23c8faba464816aa7d7cf86fd702de425d7aad695aa99a2"
  generated_at: "2026-12-26T08:35:56.346237Z"
  translations: []
  options:
    max_sentence_characters: 160
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 17
    final_leaf_chunk_count: 17
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 69632
    token_budget_scope: adaptive-bisect-per-leaf-v2
  quality:
    source_chunks: 17
    aligned_chunks: 17
    alignment_items: 20880
    sentence_segments: 591
    source_segments: 591
    refined_segments: 591
    rendered_blocks: 135
    rendered_lines: 591
  performance:
    model_load_seconds: 0.18
    transcription_seconds: 152.371
    prompt_tokens: 52067
    generation_tokens: 13841
    attempt_prompt_tokens: 52067
    attempt_generation_tokens: 13841
    generation_call_count: 17
    prompt_tokens_per_second: 341.713
    generation_tokens_per_second: 90.838
    aligner_load_seconds: 0.216
    alignment_seconds: 23.322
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
    generated_at: "2026-12-26T08:35:56.346237Z"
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
      planned_chunk_count: 17
      final_leaf_chunk_count: 17
      adaptive_split_count: 0
      adaptive_split_algorithm: adaptive-low-energy-bisect-v1
      adaptive_min_leaf_samples: 320000
      adaptive_max_depth: 4
      adaptive_max_split_count: 64
      adaptive_energy_window_samples: 1600
      adaptive_quantization: pcm-s16-round-half-away-v1
      adaptive_tie_break: energy-center-left-v1
      effective_total_token_budget: 69632
      token_budget_scope: adaptive-bisect-per-leaf-v2
    quality:
      source_chunks: 17
      aligned_chunks: 17
      alignment_items: 20880
      sentence_segments: 591
      source_segments: 591
      refined_segments: 591
      rendered_blocks: 135
      rendered_lines: 591
    performance:
      model_load_seconds: 0.18
      transcription_seconds: 152.371
      prompt_tokens: 52067
      generation_tokens: 13841
      attempt_prompt_tokens: 52067
      attempt_generation_tokens: 13841
      generation_call_count: 17
      prompt_tokens_per_second: 341.713
      generation_tokens_per_second: 90.838
      aligner_load_seconds: 0.216
      alignment_seconds: 23.322
local_audio_cache:
  path: .cache/media/crossing/bili-bv1gfisbxez2-naonao/source.m4a
  metadata_path: .cache/media/crossing/bili-bv1gfisbxez2-naonao/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T06:51:23.153142Z"
  verified_at: "2026-12-26T06:51:23.153142Z"
  size_bytes: 79520065
  duration_ms: 3981549
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  sha256: ea1b21e83f1e864ff4eaf76a3c7102491c7ed1ca943847661c6c02c595cc9328
last_verified_at: '2026-12-26'
---

# 2026，AI视频「大年」将至｜对谈OiiOii创始人闹闹：亲历微信与字节后，如何抓住下一波机会？

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。登录播放器未提供中文字幕轨，使用 B 站公开音轨在本机转写和对齐。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-01-08 · [B 站正片](https://www.bilibili.com/video/BV1GfiSBXEz2/)
- 主播为杨远骋（Koji）。
- 嘉宾为闹闹。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

闹闹从一段小螃蟹打篮球的动画讲起，回顾 OiiOii 团队放下刚做好的制作流程、重新接入 Sora 2 的决定，也谈到内测时那些只想给一个人做一部片子的用户。

## 章节概览

- [00:09:29] 八个镜头和九张图
- [00:11:41] 一次让团队改方向的试片
- [00:16:18] 什么地方值得停一下
- [00:23:03] 谁会收到这条动画

## 核心议题

- 八个镜头要准备九张图，团队当时怎样把它们接成一条故事线？
- 为什么有时两个镜头接得越顺，故事反而越平？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `695d9741c1e012a7abb9ebc2`。发布日期和时间码取自 B 站视频版。B 站原题末尾有截断，本页采用发布者播客目录的完整标题。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
