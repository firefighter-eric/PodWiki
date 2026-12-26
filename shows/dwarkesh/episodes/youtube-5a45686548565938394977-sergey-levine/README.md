---
schema_version: 1
kind: episode
id: dwarkesh:youtube-5a45686548565938394977
show_id: dwarkesh
episode_key: youtube-5a45686548565938394977
episode_number: null
slug: youtube-5a45686548565938394977-sergey-levine
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: https://www.dwarkesh.com/p/sergey-levine-2
title: "Are the big labs about to eat robotics? – Sergey Levine"
navigation_title: "Sergey Levine · 大模型与通用机器人"
catalog_keyword: "通用机器人"
published_at: '2026-12-22T17:17:06Z'
duration_ms: 4245673
language: en
participants:
  - id: sergey-levine
    name: Sergey Levine
    aliases: []
    role: guest
  - id: dwarkesh-patel
    name: Dwarkesh Patel
    aliases: []
    role: host
sources:
  - platform: youtube
    kind: video
    url: https://www.youtube.com/watch?v=ZEheHVY89Iw
    preferred: true
    title: "Are the big labs about to eat robotics? – Sergey Levine"
    identifiers:
      video_id: ZEheHVY89Iw
      channel_id: UCXl4i9dYBrFOabk0xGmbkRA
      playlist_id: PLd7-bHaQwnthaNDpZ32TtYONGVk95-fhF
  - platform: rss
    kind: feed-item
    url: https://www.dwarkesh.com/p/sergey-levine-2
    preferred: false
    title: "Sergey Levine – Will we unlock general-purpose robotics in 2027?"
    identifiers:
      guid: substack:post:230458923
      feed_url: https://api.substack.com/feed/podcast/69345.rss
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
    sha256: 0ad215673972434b2ce6150300f2349418a77207152005cba17ad9159e1e2d3e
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
    planned_chunk_count: 18
    final_leaf_chunk_count: 18
    adaptive_split_count: 0
    adaptive_split_algorithm: "adaptive-low-energy-bisect-v1"
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: "pcm-s16-round-half-away-v1"
    adaptive_tie_break: "energy-center-left-v1"
    effective_total_token_budget: 73728
    token_budget_scope: "adaptive-bisect-per-leaf-v2"
    max_sentence_characters: 160
  generated_at: '2026-12-26T04:26:23.527149Z'
  access_context: anonymous
  quality:
    source_chunks: 18
    aligned_chunks: 18
    alignment_items: 14448
    sentence_segments: 714
    source_segments: 714
    refined_segments: 713
    rendered_blocks: 403
    rendered_lines: 713
  performance:
    model_load_seconds: 0.195
    transcription_seconds: 229.623
    prompt_tokens: 55522
    generation_tokens: 16739
    attempt_prompt_tokens: 55522
    attempt_generation_tokens: 16739
    generation_call_count: 18
    prompt_tokens_per_second: 241.797
    generation_tokens_per_second: 72.898
    aligner_load_seconds: 0.213
    alignment_seconds: 23.575
  translations:
    - language: zh-CN
      path: transcript.zh-CN.md
      source_language: en
      source_path: transcript.en.md
      alignment: segment
      status: machine
      engine: antigravity-subagent
      model: gemini-flash
      generated_at: '2026-12-26T04:29:00+00:00'
      source_sha256: 0ad215673972434b2ce6150300f2349418a77207152005cba17ad9159e1e2d3e
      sha256: feed643bc4c6640ec2c58ba2f91f92eccfac38d41bf600b2b69502036c5979f5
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
    generated_at: '2026-12-26T04:26:23.527149Z'
local_audio_cache:
  path: .cache/media/dwarkesh/youtube-5a45686548565938394977-sergey-levine/source.m4a
  metadata_path: .cache/media/dwarkesh/youtube-5a45686548565938394977-sergey-levine/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-26T03:52:20Z'
  verified_at: '2026-12-26T03:52:20Z'
  codec: mp3
  sample_rate_hz: 44100
  channels: 2
  size_bytes: 67931889
  duration_ms: 4245673
  sha256: 9c4172cca0ce2551b83134839da507db54ace0dff53443145df1111b81e826de
last_verified_at: '2026-12-26'
---

# Are the big labs about to eat robotics? – Sergey Levine

> 英文逐字稿由本地 Apple Silicon / MLX Qwen3-ASR 1.7B 与 ForcedAligner 基于官方 Substack RSS 音频生成，中文译稿由 `antigravity-subagent`（`gemini-flash`）逐段对齐生成，均保持 `machine`；全文总结基于完整机器逐字稿生成，保持 `draft`。待人工核听与审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 英文逐字稿：[查看英文逐字稿](./transcript.en.md)
- 中文译稿：[查看中文译稿](./transcript.zh-CN.md)
- 原始节目：[YouTube](https://www.youtube.com/watch?v=ZEheHVY89Iw) · [Dwarkesh Podcast](https://www.dwarkesh.com/p/sergey-levine-2)

## 待审核

- 待人工核听、英文专名与中文译文校对、说话人归属及高影响事实核查。
