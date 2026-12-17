---
schema_version: 1
kind: episode
id: sv101:bili-bv1we12zvekc
show_id: sv101
episode_key: bili-bv1we12zvekc
episode_number: null
slug: bili-bv1we12zvekc-werner-vogels
release_type: regular
numbering:
  status: not-in-publisher-feed
  checked_at: '2026-12-16'
  source: publisher-page
title: 独家对话亚马逊CTO Werner Vogels：全球最大云计算巨头，如何建造下一个AI时代？【101视频播客】
navigation_title: Werner Vogels · 亚马逊云如何建造下一个 AI 时代
catalog_keyword: AWS
published_at: '2026-11-30T07:30:00+08:00'
duration_ms: 4504277
language: zh-CN
participants:
  - id: werner-vogels
    name: Werner Vogels
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: 独家对话亚马逊CTO Werner Vogels：全球最大云计算巨头，如何建造下一个AI时代？【101视频播客】
    url: https://www.bilibili.com/video/BV1We12zvEKc/
    preferred: true
    identifiers:
      bvid: BV1We12zvEKc
      aid: '117700860843458'
      cid: '44032197439'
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
    sha256: f34065b1a5109b0a47691b1ab89ddf8d219fecd15754aa5b7224489cbf1991b1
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
    planned_chunk_count: 19
    final_leaf_chunk_count: 19
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 77824
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-16T17:01:49.451063Z'
  access_context: anonymous
  quality:
    source_chunks: 19
    aligned_chunks: 19
    alignment_items: 14759
    sentence_segments: 885
    source_segments: 885
    refined_segments: 882
    rendered_blocks: 282
    rendered_lines: 882
  performance:
    model_load_seconds: 0.195
    transcription_seconds: 187.265
    prompt_tokens: 58900
    generation_tokens: 14956
    attempt_prompt_tokens: 58900
    attempt_generation_tokens: 14956
    generation_call_count: 19
    prompt_tokens_per_second: 314.528
    generation_tokens_per_second: 79.866
    aligner_load_seconds: 0.237
    alignment_seconds: 22.422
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
    generated_at: '2026-12-16T17:01:49.451063Z'
local_audio_cache:
  path: .cache/media/sv101/bili-bv1we12zvekc-werner-vogels/source.m4a
  metadata_path: .cache/media/sv101/bili-bv1we12zvekc-werner-vogels/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-16T16:35:44.454096Z'
  verified_at: '2026-12-16T16:35:44.454096Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 72097186
  duration_ms: 4504277
  sha256: 8f06401b839664d1491375e38f8949452b003641a3e5691f6e0086621492f048
last_verified_at: '2026-12-16'
---

# 独家对话亚马逊CTO Werner Vogels：全球最大云计算巨头，如何建造下一个AI时代？【101视频播客】

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1We12zvEKc/)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
