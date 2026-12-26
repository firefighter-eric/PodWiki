---
schema_version: 1
kind: episode
id: sv101:bili-bv1hhkwztewv
show_id: sv101
episode_key: bili-bv1hhkwztewv
episode_number: null
slug: bili-bv1hhkwztewv-deedy-das
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: bilibili
title: 硅谷疯狂且失灵的估值体系，与Neolabs的未来｜对话Menlo Ventures合伙人Deedy Das 【101视频播客】
navigation_title: Deedy Das · 硅谷估值体系与 Neolabs
catalog_keyword: Neolabs
published_at: '2026-12-04T12:33:51+08:00'
duration_ms: 5922069
language: en
participants:
  - id: deedy-das
    name: Deedy Das
    aliases: []
    role: guest
  - id: yiwen
    name: Yiwen
    aliases: []
    role: host
sources:
  - platform: bilibili
    kind: video
    title: 硅谷疯狂且失灵的估值体系，与Neolabs的未来｜对话Menlo Ventures合伙人Deedy Das 【101视频播客】
    url: https://www.bilibili.com/video/BV1HhkWztEWv/
    preferred: true
    identifiers:
      bvid: BV1HhkWztEWv
      aid: '117726127332063'
      cid: '44153573154'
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
    path: transcript.en.md
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: 9159cff1f06467d488c8806e7acd738009b6fd2451f77d88abef4df2829ab356
transcript:
  path: transcript.en.md
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 25
    final_leaf_chunk_count: 25
    adaptive_split_count: 0
    adaptive_split_algorithm: "adaptive-low-energy-bisect-v1"
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: "pcm-s16-round-half-away-v1"
    adaptive_tie_break: "energy-center-left-v1"
    effective_total_token_budget: 102400
    token_budget_scope: "adaptive-bisect-per-leaf-v2"
    max_sentence_characters: 160
  generated_at: '2026-12-26T04:21:53.063732Z'
  access_context: anonymous
  quality:
    source_chunks: 25
    aligned_chunks: 25
    alignment_items: 19504
    sentence_segments: 1344
    source_segments: 1344
    refined_segments: 1337
    rendered_blocks: 489
    rendered_lines: 1337
  performance:
    model_load_seconds: 0.182
    transcription_seconds: 310.933
    prompt_tokens: 77440
    generation_tokens: 23273
    attempt_prompt_tokens: 77440
    attempt_generation_tokens: 23273
    generation_call_count: 25
    prompt_tokens_per_second: 249.057
    generation_tokens_per_second: 74.849
    aligner_load_seconds: 0.221
    alignment_seconds: 34.075
  translations:
    - language: zh-CN
      path: transcript.zh-CN.md
      source_language: en
      source_path: transcript.en.md
      alignment: segment
      status: machine
      engine: antigravity-subagent
      model: gemini-flash
      generated_at: '2026-12-26T04:25:00+00:00'
      source_sha256: 9159cff1f06467d488c8806e7acd738009b6fd2451f77d88abef4df2829ab356
      sha256: 5f49b39e56ef6019c17700e673d5204fc866e07240d2062e733c06510504f922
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
    path: asr/qwen3-asr/transcript.en.md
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
      transcript: asr/qwen3-asr/transcript.en.md
    generated_at: '2026-12-26T04:21:53.063732Z'
local_audio_cache:
  path: .cache/media/sv101/bili-bv1hhkwztewv-deedy-das/source.m4a
  metadata_path: .cache/media/sv101/bili-bv1hhkwztewv-deedy-das/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-04T15:43:26.433503Z'
  verified_at: '2026-12-04T15:43:26.433503Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 102101775
  duration_ms: 5922069
  sha256: 90dfb3318c42ebfc2ea4a40c1c9fb648c649d06db709f60af16e19e6cdd96297
last_verified_at: '2026-12-26'
---

# 硅谷疯狂且失灵的估值体系，与Neolabs的未来｜对话Menlo Ventures合伙人Deedy Das 【101视频播客】

> 英文原声逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，中文译稿由 `antigravity-subagent`（`gemini-flash`）逐段对齐生成，均保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 英文逐字稿：[查看英文逐字稿](./transcript.en.md)
- 中文译稿：[查看中文译稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1HhkWztEWv/)

## 待审核

- 待人工核听、英文专名与中文译文校对、说话人归属及高影响事实核查。
