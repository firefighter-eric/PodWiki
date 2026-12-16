---
schema_version: 1
kind: episode
id: moonuncle:bili-bv1pokhz9e6y
show_id: moonuncle
episode_key: bili-bv1pokhz9e6y
episode_number: null
slug: bili-bv1pokhz9e6y-li-haoyuan
release_type: regular
numbering:
  status: not-in-publisher-feed
  checked_at: '2026-12-16'
  source: publisher-page
title: 李浩源：存储，周期，硅谷，伯克利，GPU，Agent，机器人，云计算，大数据，开源，A16Z
navigation_title: 李浩源 · AI 时代存储周期与 Alluxio 创业
catalog_keyword: Alluxio
published_at: '2026-12-05T14:29:39+08:00'
duration_ms: 5218708
language: zh-CN
participants:
  - id: moonuncle
    name: 月球大叔
    aliases: []
    role: host
  - id: li-haoyuan
    name: 李浩源
    aliases:
      - Haoyuan Li
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: 李浩源：存储，周期，硅谷，伯克利，GPU，Agent，机器人，云计算，大数据，开源，A16Z
    url: https://www.bilibili.com/video/BV1Pokhz9E6y/
    preferred: true
    identifiers:
      bvid: BV1Pokhz9E6y
      aid: '117732251077370'
      cid: '44150491014'
      page: 1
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
    sha256: db69a2b1a195bd4ec4f2072603c4b17f74f9ff12d573c0e4f1d0cb4b05cf1733
transcript:
  path: transcript.zh-CN.md
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 22
    final_leaf_chunk_count: 22
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 90112
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-16T16:48:27.741241Z'
  access_context: anonymous
  quality:
    source_chunks: 22
    aligned_chunks: 22
    alignment_items: 23826
    sentence_segments: 538
    source_segments: 538
    refined_segments: 538
    rendered_blocks: 181
    rendered_lines: 538
  performance:
    model_load_seconds: 0.201
    transcription_seconds: 190.243
    prompt_tokens: 68239
    generation_tokens: 15884
    attempt_prompt_tokens: 68239
    attempt_generation_tokens: 15884
    generation_call_count: 22
    prompt_tokens_per_second: 358.694
    generation_tokens_per_second: 83.493
    aligner_load_seconds: 0.148
    alignment_seconds: 30.423
  translations: []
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
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
    generated_at: '2026-12-16T16:48:27.741241Z'
local_audio_cache:
  path: .cache/media/moonuncle/bili-bv1pokhz9e6y-li-haoyuan/source.m4a
  metadata_path: .cache/media/moonuncle/bili-bv1pokhz9e6y-li-haoyuan/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-16T16:35:48.554755Z'
  verified_at: '2026-12-16T16:35:48.554755Z'
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  size_bytes: 70295282
  duration_ms: 5218708
  sha256: cd9c36489b2b5189136e0377050975c735223dd01cd90d0e8e66775b39cd4e1f
last_verified_at: '2026-12-16'
---

# 李浩源：存储，周期，硅谷，伯克利，GPU，Agent，机器人，云计算，大数据，开源，A16Z

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1Pokhz9E6y/)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
