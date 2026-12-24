---
schema_version: 1
kind: episode
id: moonuncle:bili-bv1rmm9zdef3
show_id: moonuncle
episode_key: bili-bv1rmm9zdef3
episode_number: null
slug: bili-bv1rmm9zdef3-zeze
release_type: regular
numbering:
  status: not-in-publisher-feed
  checked_at: '2026-12-25'
  source: publisher-page
title: 泽泽：斯坦福，生物，Claude，机器人，癌症疫苗，打印器官，虚拟细胞，脑机接口，抗衰老，太空实验
navigation_title: 泽泽 · AI 生物科研、打印器官与抗衰老
catalog_keyword: 打印器官
published_at: '2026-12-17T13:50:06+08:00'
duration_ms: 5540746
language: zh-CN
participants:
  - id: moonuncle
    name: 月球大叔
    aliases: []
    role: host
  - id: zeze
    name: 泽泽
    aliases:
      - Zeze
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: 泽泽：斯坦福，生物，Claude，机器人，癌症疫苗，打印器官，虚拟细胞，脑机接口，抗衰老，太空实验
    url: https://www.bilibili.com/video/BV1rmm9zdEF3/
    preferred: true
    identifiers:
      bvid: BV1rmm9zdEF3
      aid: '117800030962464'
      cid: '44490886165'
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
    sha256: dce956a6578c114f99d39e2bc8281678dff147459e98299878863c1acf0a0453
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
    planned_chunk_count: 24
    final_leaf_chunk_count: 24
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 98304
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-24T17:22:20.735113Z'
  access_context: anonymous
  quality:
    source_chunks: 24
    aligned_chunks: 24
    alignment_items: 27835
    sentence_segments: 716
    source_segments: 716
    refined_segments: 716
    rendered_blocks: 188
    rendered_lines: 716
  performance:
    model_load_seconds: 0.451
    transcription_seconds: 215.704
    prompt_tokens: 72463
    generation_tokens: 19395
    attempt_prompt_tokens: 72463
    attempt_generation_tokens: 19395
    generation_call_count: 24
    prompt_tokens_per_second: 335.938
    generation_tokens_per_second: 89.915
    aligner_load_seconds: 0.211
    alignment_seconds: 34.049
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
    generated_at: '2026-12-24T17:22:20.735113Z'
local_audio_cache:
  path: .cache/media/moonuncle/bili-bv1rmm9zdef3-zeze/source.m4a
  metadata_path: .cache/media/moonuncle/bili-bv1rmm9zdef3-zeze/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-24T17:17:13.898959Z'
  verified_at: '2026-12-24T17:17:13.898959Z'
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  size_bytes: 71553701
  duration_ms: 5540746
  sha256: c9f915c59e1ab4bf7fcf085171520f4c3b4477739bed308b5d2035bcaaab1cda
last_verified_at: '2026-12-25'
---

# 泽泽：斯坦福，生物，Claude，机器人，癌症疫苗，打印器官，虚拟细胞，脑机接口，抗衰老，太空实验

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1rmm9zdEF3/)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
