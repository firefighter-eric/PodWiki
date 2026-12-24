---
schema_version: 1
kind: episode
id: sv101:265
show_id: sv101
episode_key: '265'
episode_number: 265
slug: 265-skydive-astra
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-25'
  source: publisher-feed
title: AI十倍速的一周：聊聊Skydive、Astra6.3和被吃掉的垂直模型【硅谷101播客】
navigation_title: 黄东旭、Henry Yin · Skydive、Astra6.3 与垂直模型
catalog_keyword: Skydive
published_at: '2026-12-21T08:00:00+08:00'
duration_ms: 5417344
language: zh-CN
participants:
  - id: hongjun
    name: 泓君
    aliases: []
    role: host
  - id: huang-dongxu
    name: 黄东旭
    aliases: []
    role: guest
  - id: henry-yin
    name: Henry Yin
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: AI十倍速的一周：聊聊Skydive、Astra6.3和被吃掉的垂直模型【硅谷101播客】
    url: https://www.bilibili.com/video/BV1jTUdzdE18/
    preferred: true
    identifiers:
      bvid: BV1jTUdzdE18
      aid: '117821220658798'
      cid: '44627197990'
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
    sha256: 63d59c61ba55473f0f854030c45c0dd9e81be7157564560278c487aa293460fd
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
    planned_chunk_count: 23
    final_leaf_chunk_count: 23
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 94208
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-24T17:26:43.905988Z'
  access_context: anonymous
  quality:
    source_chunks: 23
    aligned_chunks: 23
    alignment_items: 27696
    sentence_segments: 840
    source_segments: 840
    refined_segments: 840
    rendered_blocks: 184
    rendered_lines: 840
  performance:
    model_load_seconds: 0.185
    transcription_seconds: 213.491
    prompt_tokens: 70842
    generation_tokens: 19008
    attempt_prompt_tokens: 70842
    attempt_generation_tokens: 19008
    generation_call_count: 23
    prompt_tokens_per_second: 331.826
    generation_tokens_per_second: 89.034
    aligner_load_seconds: 0.222
    alignment_seconds: 33.147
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
    generated_at: '2026-12-24T17:26:43.905988Z'
local_audio_cache:
  path: .cache/media/sv101/265-skydive-astra/source.m4a
  metadata_path: .cache/media/sv101/265-skydive-astra/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-24T17:17:54.646591Z'
  verified_at: '2026-12-24T17:17:54.646591Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 86893511
  duration_ms: 5417344
  sha256: db70cc855d5414588597505d75c37626b9c70634a4172ce944da6dc3c02202f5
last_verified_at: '2026-12-25'
---

# AI十倍速的一周：聊聊Skydive、Astra6.3和被吃掉的垂直模型【硅谷101播客】

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1jTUdzdE18/)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
