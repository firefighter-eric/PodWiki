---
schema_version: 1
kind: episode
id: sv101:259
show_id: sv101
episode_key: '259'
episode_number: 259
slug: 259-atlas-wang-wei-wu
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-04'
  source: https://sv101.fireside.fm/273
title: 机械神教与反人性策略：华尔街量化巨头的AI之路【硅谷101播客】
navigation_title: Atlas Wang、Wei Wu · 华尔街量化巨头的 AI 之路
catalog_keyword: 量化 AI
published_at: '2026-11-23T08:00:00+08:00'
duration_ms: 9064213
language: zh-CN
participants:
  - id: atlas-wang
    name: Atlas Wang
    aliases: []
    role: guest
    profile:
      headline: XTX Markets 研究总监、德州大学奥斯汀分校终身副教授
      affiliations:
        - organization: XTX Markets
          title: 研究总监
          status: current
        - organization: 德州大学奥斯汀分校
          title: 终身副教授
          status: current
      checked_at: '2026-12-04'
  - id: wei-wu
    name: Wei Wu
    aliases: []
    role: guest
    profile:
      headline: 初创公司联合创始人，曾任职于 DRW、亚马逊及学术机构
      affiliations:
        - organization: DRW
          status: former
        - organization: 亚马逊
          status: former
      checked_at: '2026-12-04'
  - id: hongjun
    name: 泓君
    aliases: []
    role: host
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1UPyEztEnH/
    preferred: true
    title: 机械神教与反人性策略：华尔街量化巨头的AI之路【硅谷101播客】
    identifiers:
      bvid: BV1UPyEztEnH
      aid: '117662491351914'
      cid: '43841292050'
      page: 1
  - platform: website
    kind: episode
    url: https://sv101.fireside.fm/273
    preferred: false
    title: E259｜机械神教与反人性策略：华尔街量化巨头的AI之路
    identifiers:
      feed_url: https://feeds.fireside.fm/sv101/rss
      guid: bc105fa7-23de-4c70-a338-6d70daf9aed1
workflow:
  metadata: verified
  summary: draft
  transcript: machine
summary_basis:
  - complete-machine-transcript
local_audio_cache:
  path: .cache/media/sv101/259-atlas-wang-wei-wu/source.m4a
  metadata_path: .cache/media/sv101/259-atlas-wang-wei-wu/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-04T15:44:27.260259Z'
  verified_at: '2026-12-04T15:44:27.260259Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 151485935
  duration_ms: 9064213
  sha256: 1d44e78a85d35a90c892b9e4bea270ef30575cf457b2cf5ddd7622a9c5fe5f00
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
    planned_chunk_count: 38
    final_leaf_chunk_count: 38
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 155648
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-04T15:57:28.038415Z'
  quality:
    source_chunks: 0
    aligned_chunks: 38
    alignment_items: 0
    sentence_segments: 1122
    source_segments: 1122
    refined_segments: 1122
    rendered_blocks: 307
    rendered_lines: 1122
  performance:
    model_load_seconds: 0.185
    transcription_seconds: 311.05
    prompt_tokens: 118525
    generation_tokens: 28619
    attempt_prompt_tokens: 118525
    attempt_generation_tokens: 28619
    generation_call_count: 38
    prompt_tokens_per_second: 381.048
    generation_tokens_per_second: 92.008
    aligner_load_seconds: 0.225
    alignment_seconds: 47.97
  access_context: anonymous
asr_artifacts:
  raw:
    path: asr/qwen3-asr/raw.json
    git_ignored: false
    format: podwiki-qwen3-asr-raw-v1
    sha256: 957b967174f834456721325a50f2a328cb0f4943c7ad943d1a375669d4c00ae3
  aligned:
    path: asr/qwen3-asr/aligned.json.gz
    git_ignored: false
    format: podwiki-qwen3-asr-aligned-v1
    sha256: 1c6ea88b17aa5243f458fa791db3912784374a393a47d042b288d5507c85e0f0
  refined:
    path: asr/qwen3-asr/refined.json
    git_ignored: false
    format: podwiki-asr-refined-v1
    sha256: 6c08c0a1912cd42ce17f4919487cd6b9bc28903c0f796c067fc185bd7c0b1574
  transcript:
    path: asr/qwen3-asr/transcript.zh-CN.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
    sha256: f8f288d67e5fc4b1c8bd5382f25598df1deb1ead249580089f708f164f6b5011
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
    generated_at: '2026-12-04T15:57:28.038415Z'
summary:
  path: summary.zh-CN.md
  language: zh-CN
  source_transcript:
    path: transcript.zh-CN.md
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: f8f288d67e5fc4b1c8bd5382f25598df1deb1ead249580089f708f164f6b5011
---

# 机械神教与反人性策略：华尔街量化巨头的AI之路【硅谷101播客】

> 逐字稿由本地 Apple Silicon MLX `Qwen3-ASR-1.7B-8bit` + `Qwen3-ForcedAligner-0.6B-8bit` 生成，保持 `machine` 状态；全文总结基于完整机器逐字稿生成，保持 `draft` 状态。两者均待人工审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1UPyEztEnH/)

## 待审核

- 待人工核听、专有名词与数字校对、说话人归属和高影响事实核查。
