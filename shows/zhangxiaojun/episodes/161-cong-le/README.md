---
schema_version: 1
kind: episode
id: zhangxiaojun:161
show_id: zhangxiaojun
episode_key: '161'
episode_number: 161
slug: 161-cong-le
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-25'
  source: publisher-feed
title: 对斯坦福丛乐的6小时访谈：AI4S、科学史、鱼竿的重要性、孤独与反直觉、基因的秘密和人类教育的未来
navigation_title: 丛乐 · AI4S、科学史、基因编辑与教育
catalog_keyword: AI4S
published_at: '2026-12-21T17:03:54+08:00'
duration_ms: 22071400
language: zh-CN
participants:
  - id: zhang-xiaojun
    name: 张小珺
    aliases: []
    role: host
  - id: cong-le
    name: 丛乐
    aliases:
      - Le Cong
    role: guest
sources:
  - platform: xiaoyuzhou
    kind: episode
    title: 161. 对斯坦福丛乐的6小时访谈：AI4S、科学史、鱼竿的重要性、孤独与反直觉、基因的秘密和人类教育的未来
    url: https://www.xiaoyuzhoufm.com/episode/6b28e2f7f59d3cbe22727da9
    preferred: true
    identifiers:
      eid: 6b28e2f7f59d3cbe22727da9
      pid: 626b46ea9cbbf0451cf5a962
      media_id: 626b46ea9cbbf0451cf5a962/nsW8-ciWie3c37qmkbT5rw0yrcS0.m4a
  - platform: bilibili
    kind: video
    title: 对斯坦福丛乐的6小时访谈：AI4S、科学史、鱼竿的重要性、孤独与反直觉、基因的秘密和人类教育的未来
    url: https://www.bilibili.com/video/BV17uUZzAEJi/
    preferred: false
    identifiers:
      bvid: BV17uUZzAEJi
      aid: '117822042735942'
      cid: '44629822750'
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
    sha256: bae32ebac3bad8fb0c96b5f8a9e06a01c11de8215d1afc44cf578db71f53d41e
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
    planned_chunk_count: 92
    final_leaf_chunk_count: 92
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 376832
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-24T17:56:29.042419Z'
  access_context: anonymous
  quality:
    source_chunks: 92
    aligned_chunks: 92
    alignment_items: 92564
    sentence_segments: 2057
    source_segments: 2057
    refined_segments: 2056
    rendered_blocks: 766
    rendered_lines: 2056
  performance:
    model_load_seconds: 0.192
    transcription_seconds: 642.784
    prompt_tokens: 288593
    generation_tokens: 59622
    attempt_prompt_tokens: 288593
    attempt_generation_tokens: 59622
    generation_call_count: 92
    prompt_tokens_per_second: 448.974
    generation_tokens_per_second: 92.756
    aligner_load_seconds: 0.212
    alignment_seconds: 109.132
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
    generated_at: '2026-12-24T17:56:29.042419Z'
local_audio_cache:
  path: .cache/media/zhangxiaojun/161-cong-le/source.m4a
  metadata_path: .cache/media/zhangxiaojun/161-cong-le/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-24T17:19:14.131988Z'
  verified_at: '2026-12-24T17:19:14.131988Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 357286289
  duration_ms: 22071400
  sha256: c9c8cc4505788d6f7167b6e2163d57af37fa8e7aa82b5627d7ae7856e4ab65a4
last_verified_at: '2026-12-25'
---

# 对斯坦福丛乐的6小时访谈：AI4S、科学史、鱼竿的重要性、孤独与反直觉、基因的秘密和人类教育的未来

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.xiaoyuzhoufm.com/episode/6b28e2f7f59d3cbe22727da9)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
