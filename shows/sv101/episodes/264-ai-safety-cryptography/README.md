---
schema_version: 1
kind: episode
id: sv101:264
show_id: sv101
episode_key: '264'
episode_number: 264
slug: 264-ai-safety-cryptography
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-16'
  source: publisher-feed
title: 密码破译、模型成精、操控人类，聊聊AI安全与人机共存的未来【硅谷101播客】
navigation_title: 李筱健、张璐 · AI 安全、密码恐慌与人机共存
catalog_keyword: AI安全
published_at: '2026-12-08T08:00:00+08:00'
duration_ms: 6024085
language: zh-CN
participants:
  - id: hongjun
    name: 泓君
    aliases: []
    role: host
  - id: li-xiaojian
    name: 李筱健
    aliases:
      - Luke
    role: guest
  - id: zhang-lu
    name: 张璐
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: 密码破译、模型成精、操控人类，聊聊AI安全与人机共存的未来【硅谷101播客】
    url: https://www.bilibili.com/video/BV1Q4kRzhEcy/
    preferred: true
    identifiers:
      bvid: BV1Q4kRzhEcy
      aid: '117747551837638'
      cid: '44265113887'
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
    sha256: 552503ef7a1fd4ddc5eaa82fe56a479d66bbbd08e46b675e897739ec4963ec0f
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
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 106496
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-16T16:54:48.107258Z'
  access_context: anonymous
  quality:
    source_chunks: 26
    aligned_chunks: 26
    alignment_items: 34700
    sentence_segments: 749
    source_segments: 749
    refined_segments: 749
    rendered_blocks: 209
    rendered_lines: 749
  performance:
    model_load_seconds: 0.198
    transcription_seconds: 314.318
    prompt_tokens: 78782
    generation_tokens: 21904
    attempt_prompt_tokens: 78782
    attempt_generation_tokens: 21904
    generation_call_count: 26
    prompt_tokens_per_second: 250.644
    generation_tokens_per_second: 69.687
    aligner_load_seconds: 0.24
    alignment_seconds: 57.334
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
    generated_at: '2026-12-16T16:54:48.107258Z'
local_audio_cache:
  path: .cache/media/sv101/264-ai-safety-cryptography/source.m4a
  metadata_path: .cache/media/sv101/264-ai-safety-cryptography/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-16T16:35:57.681163Z'
  verified_at: '2026-12-16T16:35:57.681163Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 98192364
  duration_ms: 6024085
  sha256: 04a45252108a6a66240f6c8e42893069dd720b856e12aab8e40b23ac7761efeb
last_verified_at: '2026-12-16'
---

# 密码破译、模型成精、操控人类，聊聊AI安全与人机共存的未来【硅谷101播客】

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1Q4kRzhEcy/)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
