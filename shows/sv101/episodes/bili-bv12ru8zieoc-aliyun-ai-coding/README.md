---
schema_version: 1
kind: episode
id: sv101:bili-bv12ru8zieoc
show_id: sv101
episode_key: bili-bv12ru8zieoc
episode_number: null
slug: bili-bv12ru8zieoc-aliyun-ai-coding
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: bilibili
title: 代码不再稀缺：AI如何真正成为一家企业的生产力？｜对话阿里云【101对话】
navigation_title: 韩鸿源、丁宇、周琦 · AI Coding 与企业生产力
catalog_keyword: 提效悖论
published_at: '2026-12-18T11:07:27+08:00'
duration_ms: 4305237
language: zh-CN
participants:
  - id: han-hongyuan
    name: 韩鸿源
    aliases: []
    role: guest
  - id: ding-yu
    name: 丁宇
    aliases: []
    role: guest
  - id: zhou-qi
    name: 周琦
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: 代码不再稀缺：AI如何真正成为一家企业的生产力？｜对话阿里云【101对话】
    url: https://www.bilibili.com/video/BV12rU8ziEoc/
    preferred: true
    identifiers:
      bvid: BV12rU8ziEoc
      aid: '117805047357304'
      cid: '44544165370'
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
    sha256: d9424e75307bf81814cbbf26ef530ae2f3de133bd13006603961fd7f3ebe33f1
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
    planned_chunk_count: 18
    final_leaf_chunk_count: 18
    adaptive_split_count: 0
    adaptive_split_algorithm: "adaptive-low-energy-bisect-v1"
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: "pcm-s16-round-half-away-v1"
    adaptive_tie_break: "energy-center-left-v1"
    effective_total_token_budget: 73728
    token_budget_scope: "adaptive-bisect-per-leaf-v2"
    max_sentence_characters: 160
  generated_at: '2026-12-26T04:15:45.791948Z'
  access_context: anonymous
  quality:
    source_chunks: 18
    aligned_chunks: 18
    alignment_items: 24137
    sentence_segments: 579
    source_segments: 579
    refined_segments: 579
    rendered_blocks: 144
    rendered_lines: 579
  performance:
    model_load_seconds: 0.192
    transcription_seconds: 219.467
    prompt_tokens: 56295
    generation_tokens: 16155
    attempt_prompt_tokens: 56295
    attempt_generation_tokens: 16155
    generation_call_count: 18
    prompt_tokens_per_second: 256.508
    generation_tokens_per_second: 73.61
    aligner_load_seconds: 0.219
    alignment_seconds: 31.419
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
    generated_at: '2026-12-26T04:15:45.791948Z'
local_audio_cache:
  path: .cache/media/sv101/bili-bv12ru8zieoc-aliyun-ai-coding/source.m4a
  metadata_path: .cache/media/sv101/bili-bv12ru8zieoc-aliyun-ai-coding/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-26T03:51:38.797264Z'
  verified_at: '2026-12-26T03:51:38.797264Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 70266443
  duration_ms: 4305237
  sha256: d2708efe46b5173c0e772202d1de57e988c16e972adcd5505daa1f571d79a09f
last_verified_at: '2026-12-26'
---

# 代码不再稀缺：AI如何真正成为一家企业的生产力？｜对话阿里云【101对话】

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV12rU8ziEoc/)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
