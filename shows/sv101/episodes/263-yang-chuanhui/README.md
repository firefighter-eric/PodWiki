---
schema_version: 1
kind: episode
id: sv101:263
show_id: sv101
episode_key: '263'
episode_number: 263
slug: 263-yang-chuanhui
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-04'
  source: https://sv101.fireside.fm/277
title: 数据成为AI投资新焦点：数据库如何被Agent重做｜对话OceanBase CTO 杨传辉【硅谷101播客】
navigation_title: 杨传辉 · 数据库如何被 Agent 重做
catalog_keyword: OceanBase
published_at: '2026-12-02T08:00:00+08:00'
duration_ms: 3346517
language: zh-CN
participants:
  - id: yang-chuanhui
    name: 杨传辉
    aliases: []
    role: guest
    profile:
      headline: OceanBase CTO
      affiliations:
        - organization: OceanBase
          title: CTO
          status: current
      checked_at: '2026-12-04'
  - id: yiwen
    name: Yiwen
    aliases: []
    role: host
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1fN1qzYE9y/
    preferred: true
    title: 数据成为AI投资新焦点：数据库如何被Agent重做｜对话OceanBase CTO 杨传辉【硅谷101播客】
    identifiers:
      bvid: BV1fN1qzYE9y
      aid: '117711313047836'
      cid: '44080369645'
      page: 1
  - platform: website
    kind: episode
    url: https://sv101.fireside.fm/277
    preferred: false
    title: E263｜数据成为AI投资新焦点：数据库如何被Agent重做｜对话OceanBase CTO 杨传辉
    identifiers:
      feed_url: https://feeds.fireside.fm/sv101/rss
      guid: d7fb0d26-b036-4b72-89db-cbe5babc3e57
workflow:
  metadata: verified
  summary: draft
  transcript: machine
summary_basis:
  - complete-machine-transcript
local_audio_cache:
  path: .cache/media/sv101/263-yang-chuanhui/source.m4a
  metadata_path: .cache/media/sv101/263-yang-chuanhui/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-04T15:43:33.959519Z'
  verified_at: '2026-12-04T15:43:33.959519Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 49649116
  duration_ms: 3346517
  sha256: 7320c19abdccd5a5af803287fc3d7f1f9ad92e66404a6f6cf4b75d0d10f5a589
last_verified_at: '2026-12-04'
transcript:
  path: transcript.zh-CN.md
  translations: []
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 14
    final_leaf_chunk_count: 14
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 57344
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-04T16:07:29.605089Z'
  quality:
    source_chunks: 0
    aligned_chunks: 14
    alignment_items: 0
    sentence_segments: 448
    source_segments: 448
    refined_segments: 448
    rendered_blocks: 112
    rendered_lines: 448
  performance:
    model_load_seconds: 0.183
    transcription_seconds: 117.051
    prompt_tokens: 43760
    generation_tokens: 10990
    attempt_prompt_tokens: 43760
    attempt_generation_tokens: 10990
    generation_call_count: 14
    prompt_tokens_per_second: 373.855
    generation_tokens_per_second: 93.891
    aligner_load_seconds: 0.175
    alignment_seconds: 17.607
  access_context: anonymous
asr_artifacts:
  raw:
    path: asr/qwen3-asr/raw.json
    git_ignored: false
    format: podwiki-qwen3-asr-raw-v1
    sha256: 25515336c2e8f1415fb3d29cb3795b0fdda47ccc513320571fbca161eab51a94
  aligned:
    path: asr/qwen3-asr/aligned.json.gz
    git_ignored: false
    format: podwiki-qwen3-asr-aligned-v1
    sha256: c853d6044a07a505a65077ce93f7b3cfcda225d1c1265904a03beb0abd94615e
  refined:
    path: asr/qwen3-asr/refined.json
    git_ignored: false
    format: podwiki-asr-refined-v1
    sha256: cc3792b01822af5cb69418159f4da8357584cba4b52a9b738f76a8e202252b8f
  transcript:
    path: asr/qwen3-asr/transcript.zh-CN.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
    sha256: e6ca8da1e24767185b3535f0620b9601e56caf39c4e3b82c817e6be4c1c9b050
  renderer: scripts/render_asr_transcript.py
asr_runs:
  - id: qwen3-asr
    selection_status: selected
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
    generated_at: '2026-12-04T16:07:29.605089Z'
summary:
  path: summary.zh-CN.md
  language: zh-CN
  source_transcript:
    path: transcript.zh-CN.md
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: e6ca8da1e24767185b3535f0620b9601e56caf39c4e3b82c817e6be4c1c9b050
---

# 数据成为AI投资新焦点：数据库如何被Agent重做｜对话OceanBase CTO 杨传辉【硅谷101播客】

> 逐字稿由本地 Apple Silicon MLX `Qwen3-ASR-1.7B-8bit` + `Qwen3-ForcedAligner-0.6B-8bit` 生成，保持 `machine` 状态；全文总结基于完整机器逐字稿生成，保持 `draft` 状态。两者均待人工审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1fN1qzYE9y/)

## 待审核

- 待人工核听、专有名词与数字校对、说话人归属和高影响事实核查。
