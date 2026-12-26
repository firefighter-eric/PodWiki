---
schema_version: 1
kind: episode
id: latetalk:191
show_id: latetalk
episode_key: '191'
episode_number: 191
slug: 191-coins-bis
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-26'
  source: publisher-feed
title: 详解COINS和BIS算力新规：遏制中国前沿科技的三连招
navigation_title: 刘夏艺、熊伟铭 · COINS 与 BIS 算力新规
catalog_keyword: 算力新规
published_at: '2026-11-30T07:00:00+08:00'
duration_ms: 6202131
language: zh-CN
participants:
  - id: liu-xiayi
    name: 刘夏艺
    aliases:
      - Clara
    role: guest
  - id: xiong-weiming
    name: 熊伟铭
    aliases:
      - Wayne
    role: guest
  - id: cheng-manqi
    name: 程曼祺
    aliases: []
    role: host
sources:
  - platform: xiaoyuzhou
    kind: episode
    title: '191: 详解COINS和BIS算力新规：遏制中国前沿科技的三连招'
    url: https://www.xiaoyuzhoufm.com/episode/6b0ca19f37f8a4a2184d1be0
    preferred: true
    identifiers:
      eid: 6b0ca19f37f8a4a2184d1be0
      pid: 61933ace1b4320461e91fd55
      media_id: 61933ace1b4320461e91fd55/lt4YHQf5tZ6d45FB9BaUl6tTZSH5.mp3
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
    sha256: 882b9558302dd41bc4e687ad587e582541a6530058985a80c1c58f738953a0d8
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
    planned_chunk_count: 26
    final_leaf_chunk_count: 26
    adaptive_split_count: 0
    adaptive_split_algorithm: "adaptive-low-energy-bisect-v1"
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: "pcm-s16-round-half-away-v1"
    adaptive_tie_break: "energy-center-left-v1"
    effective_total_token_budget: 106496
    token_budget_scope: "adaptive-bisect-per-leaf-v2"
    max_sentence_characters: 160
  generated_at: '2026-12-26T03:58:53.032471Z'
  access_context: anonymous
  quality:
    source_chunks: 26
    aligned_chunks: 26
    alignment_items: 36514
    sentence_segments: 1007
    source_segments: 1007
    refined_segments: 1007
    rendered_blocks: 204
    rendered_lines: 1007
  performance:
    model_load_seconds: 0.247
    transcription_seconds: 271.36
    prompt_tokens: 81100
    generation_tokens: 24797
    attempt_prompt_tokens: 81100
    attempt_generation_tokens: 24797
    generation_call_count: 26
    prompt_tokens_per_second: 298.865
    generation_tokens_per_second: 91.38
    aligner_load_seconds: 0.225
    alignment_seconds: 41.081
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
    generated_at: '2026-12-26T03:58:53.032471Z'
local_audio_cache:
  path: .cache/media/latetalk/191-coins-bis/source.m4a
  metadata_path: .cache/media/latetalk/191-coins-bis/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-26T03:50:25Z'
  verified_at: '2026-12-26T03:50:25Z'
  codec: mp3
  sample_rate_hz: 48000
  channels: 1
  size_bytes: 99726397
  duration_ms: 6202131
  sha256: a4c4267e65425e22b1eccddca4bbf43c2a7b691cb4e29042216b1cd7904f6f75
last_verified_at: '2026-12-26'
---

# 详解COINS和BIS算力新规：遏制中国前沿科技的三连招

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.xiaoyuzhoufm.com/episode/6b0ca19f37f8a4a2184d1be0)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
