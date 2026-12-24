---
schema_version: 1
kind: episode
id: luoyonghao:xiaoyuzhou-6b0e25198006ecbdc5ffe607
show_id: luoyonghao
episode_key: xiaoyuzhou-6b0e25198006ecbdc5ffe607
episode_number: null
slug: xiaoyuzhou-6b0e25198006ecbdc5ffe607-zhang-guowei
release_type: regular
numbering:
  status: not-in-publisher-feed
  checked_at: '2026-12-25'
  source: publisher-page
title: 张国伟×罗永浩！用貌似最不正经的方式，坚持生命中最认真对待的事
navigation_title: 张国伟 · 跳高生涯、喜剧表达与退役生活
catalog_keyword: 跳高
published_at: '2026-12-01T13:07:05+08:00'
duration_ms: 7890600
language: zh-CN
participants:
  - id: luo-yonghao
    name: 罗永浩
    aliases: []
    role: host
  - id: zhang-guowei
    name: 张国伟
    aliases: []
    role: guest
sources:
  - platform: xiaoyuzhou
    kind: episode
    title: 张国伟×罗永浩！用貌似最不正经的方式，坚持生命中最认真对待的事
    url: https://www.xiaoyuzhoufm.com/episode/6b0e25198006ecbdc5ffe607
    preferred: true
    identifiers:
      eid: 6b0e25198006ecbdc5ffe607
      pid: 68981df29e7bcd326eb91d88
      media_id: 68981df29e7bcd326eb91d88/lrEzVkTQiI20l4JA_UWQCuVCYOgD.m4a
  - platform: bilibili
    kind: video
    title: 【正片】张国伟×罗永浩！用貌似最不正经的方式，坚持生命中最认真对待的事
    url: https://www.bilibili.com/video/BV11J1hzfE5G/
    preferred: false
    identifiers:
      bvid: BV11J1hzfE5G
      aid: '117708444139931'
      cid: '44067982063'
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
    sha256: f37018fa1066ccce72fe374dcbb8ba640e51f66819c453b7a124f1bbae3decb0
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
    planned_chunk_count: 33
    final_leaf_chunk_count: 33
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 135168
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-24T17:43:28.515350Z'
  access_context: anonymous
  quality:
    source_chunks: 33
    aligned_chunks: 33
    alignment_items: 40314
    sentence_segments: 1640
    source_segments: 1640
    refined_segments: 1638
    rendered_blocks: 251
    rendered_lines: 1638
  performance:
    model_load_seconds: 0.183
    transcription_seconds: 318.584
    prompt_tokens: 103175
    generation_tokens: 30216
    attempt_prompt_tokens: 103175
    attempt_generation_tokens: 30216
    generation_call_count: 33
    prompt_tokens_per_second: 323.855
    generation_tokens_per_second: 94.845
    aligner_load_seconds: 0.212
    alignment_seconds: 43.389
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
    generated_at: '2026-12-24T17:43:28.515350Z'
local_audio_cache:
  path: .cache/media/luoyonghao/xiaoyuzhou-6b0e25198006ecbdc5ffe607-zhang-guowei/source.m4a
  metadata_path: .cache/media/luoyonghao/xiaoyuzhou-6b0e25198006ecbdc5ffe607-zhang-guowei/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-24T17:19:00.983143Z'
  verified_at: '2026-12-24T17:19:00.983143Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 253979998
  duration_ms: 7890600
  sha256: d64ca4c4b421f711b631c050d9520a84cf0b70217cd356bf5d7fbfdc204eea68
last_verified_at: '2026-12-25'
---

# 张国伟×罗永浩！用貌似最不正经的方式，坚持生命中最认真对待的事

> 逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 生成，保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。两者待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.xiaoyuzhoufm.com/episode/6b0e25198006ecbdc5ffe607)

## 待审核

- 待人工核听、专名校对、说话人归属与高影响事实核查。
