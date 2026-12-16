---
schema_version: 1
kind: episode
id: zhangxiaojun:158
show_id: zhangxiaojun
episode_key: '158'
episode_number: 158
slug: 158-shen-yikang
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-16'
  source: publisher-feed
title: 【2026年复盘】和沈驿康聊，黄仁勋、xAI内幕、RSI、持续学习、去中心化、预训练白盒、硅谷创业地图
navigation_title: 沈驿康 · 2026 AI 复盘、RSI 与硅谷创业地图
catalog_keyword: RSI
published_at: '2026-11-25T07:30:00+08:00'
duration_ms: 12156800
language: zh-CN
participants:
  - id: zhang-xiaojun
    name: 张小珺
    aliases: []
    role: host
  - id: shen-yikang
    name: 沈驿康
    aliases: []
    role: guest
sources:
  - platform: xiaoyuzhou
    kind: episode
    title: 158.【2026年复盘】和沈驿康聊，黄仁勋、xAI内幕、RSI、持续学习、去中心化、预训练白盒、硅谷创业地图
    url: https://www.xiaoyuzhoufm.com/episode/6b05746801b0ab432eddab62
    preferred: true
    identifiers:
      eid: 6b05746801b0ab432eddab62
      pid: 626b46ea9cbbf0451cf5a962
      media_id: 626b46ea9cbbf0451cf5a962/lo59f0zXlNXrDkwHxIAtSKKZ8KF0.m4a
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
    sha256: b1bb10fed1a6ca85a169ae5bd5ad9d831ae614e78715972d8c77ed4c8ad4904d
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
    planned_chunk_count: 51
    final_leaf_chunk_count: 51
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 208896
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-16T17:12:26.052920Z'
  access_context: anonymous
  quality:
    source_chunks: 51
    aligned_chunks: 51
    alignment_items: 60650
    sentence_segments: 1430
    source_segments: 1430
    refined_segments: 1430
    rendered_blocks: 418
    rendered_lines: 1430
  performance:
    model_load_seconds: 0.217
    transcription_seconds: 449.81
    prompt_tokens: 158963
    generation_tokens: 38008
    attempt_prompt_tokens: 158963
    attempt_generation_tokens: 38008
    generation_call_count: 51
    prompt_tokens_per_second: 353.4
    generation_tokens_per_second: 84.498
    aligner_load_seconds: 0.244
    alignment_seconds: 69.184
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
    generated_at: '2026-12-16T17:12:26.052920Z'
local_audio_cache:
  path: .cache/media/zhangxiaojun/158-shen-yikang/source.m4a
  metadata_path: .cache/media/zhangxiaojun/158-shen-yikang/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-16T16:36:13.711486Z'
  verified_at: '2026-12-16T16:36:13.711486Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 196791212
  duration_ms: 12156800
  sha256: 73e1d53788fa8ccfff351524caa5f49ef39b19985734744cd6d0da8007f612ff
last_verified_at: '2026-12-16'
---

# 【2026年复盘】和沈驿康聊，黄仁勋、xAI内幕、RSI、持续学习、去中心化、预训练白盒、硅谷创业地图

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.xiaoyuzhoufm.com/episode/6b05746801b0ab432eddab62)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
