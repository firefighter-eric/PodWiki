---
schema_version: 1
kind: episode
id: sv101:262
show_id: sv101
episode_key: '262'
episode_number: 262
slug: 262-claude-riemann
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-25'
  source: publisher-feed
title: Claude证明黎曼猜想背后：AI数学、Lean验证、与数学研究之美【硅谷101播客】
navigation_title: 刘抒睿、Yuanshan、Tian Lin · AI数学与黎曼猜想
catalog_keyword: 黎曼猜想
published_at: '2026-11-30T08:00:00+08:00'
duration_ms: 6500544
language: zh-CN
participants:
  - id: yiwen
    name: Yiwen
    aliases: []
    role: host
  - id: liu-shurui
    name: 刘抒睿
    aliases: []
    role: guest
  - id: yuanshan
    name: Yuanshan
    aliases: []
    role: guest
  - id: tian-lin
    name: Tian Lin
    aliases:
      - 林天
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: Claude证明黎曼猜想背后：AI数学、Lean验证、与数学研究之美【硅谷101播客】
    url: https://www.bilibili.com/video/BV1s51mzME55/
    preferred: true
    identifiers:
      bvid: BV1s51mzME55
      aid: '117702236639649'
      cid: '44035410034'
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
    sha256: 2de60b07dc9c7df973ffaccef3068626719d5f355def52d9057f9d65fc963026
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
    planned_chunk_count: 28
    final_leaf_chunk_count: 28
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 114688
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-24T17:32:03.150894Z'
  access_context: anonymous
  quality:
    source_chunks: 28
    aligned_chunks: 28
    alignment_items: 37223
    sentence_segments: 881
    source_segments: 881
    refined_segments: 881
    rendered_blocks: 221
    rendered_lines: 881
  performance:
    model_load_seconds: 0.192
    transcription_seconds: 262.148
    prompt_tokens: 85016
    generation_tokens: 23942
    attempt_prompt_tokens: 85016
    attempt_generation_tokens: 23942
    generation_call_count: 28
    prompt_tokens_per_second: 324.306
    generation_tokens_per_second: 91.33
    aligner_load_seconds: 0.208
    alignment_seconds: 38.461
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
    generated_at: '2026-12-24T17:32:03.150894Z'
local_audio_cache:
  path: .cache/media/sv101/262-claude-riemann/source.m4a
  metadata_path: .cache/media/sv101/262-claude-riemann/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-24T17:17:59.873081Z'
  verified_at: '2026-12-24T17:17:59.873081Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 98609419
  duration_ms: 6500544
  sha256: 728f4c6b2083fccf6d255b2e3fcf39abfaaf6f83ae0b3d352192e879709d3455
last_verified_at: '2026-12-25'
---

# Claude证明黎曼猜想背后：AI数学、Lean验证、与数学研究之美【硅谷101播客】

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1s51mzME55/)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
