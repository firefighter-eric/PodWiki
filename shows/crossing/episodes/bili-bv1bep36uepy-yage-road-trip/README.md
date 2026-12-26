---
schema_version: 1
kind: episode
id: "crossing:bili-bv1bep36uepy"
show_id: crossing
episode_key: bili-bv1bep36uepy
episode_number: null
slug: bili-bv1bep36uepy-yage-road-trip
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1bEp36uEPy/
title: "【十字路口】“有了AI，我感觉自己强得可怕！”｜对谈鸭哥【视频播客】"
navigation_title: "鸭哥 · 公路上的 AI 日常"
catalog_keyword: "公路播客"
published_at: "2026-10-12T00:00:00+08:00"
duration_ms: 4352107
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: yage
    name: 鸭哥
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1bEp36uEPy/
    title: "【十字路口】“有了AI，我感觉自己强得可怕！”｜对谈鸭哥【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1bEp36uEPy
      aid: "117417694987952"
      cid: "42675733716"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "“有了AI，我感觉自己强得可怕！”｜对谈鸭哥"
    identifiers:
      guid: "6aca7f91e742e36efcc10957"
      apple_podcasts_id: "1729552193"
      episode_id: "1000795288709"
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
    sha256: "e94aaac112da3a517ff70044d21e571428f22fceab394a215d06caf171cd0f48"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  selection_status: selected
  sha256: "e94aaac112da3a517ff70044d21e571428f22fceab394a215d06caf171cd0f48"
  generated_at: "2026-12-26T07:29:15.138397Z"
  translations: []
  options:
    max_sentence_characters: 160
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
  quality:
    source_chunks: 19
    aligned_chunks: 19
    alignment_items: 21358
    sentence_segments: 604
    source_segments: 604
    refined_segments: 604
    rendered_blocks: 147
    rendered_lines: 604
  performance:
    model_load_seconds: 0.196
    transcription_seconds: 168.242
    prompt_tokens: 56922
    generation_tokens: 14910
    attempt_prompt_tokens: 56922
    attempt_generation_tokens: 14910
    generation_call_count: 19
    prompt_tokens_per_second: 338.334
    generation_tokens_per_second: 88.622
    aligner_load_seconds: 0.14
    alignment_seconds: 27.61
  access_context: anonymous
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
    generated_at: "2026-12-26T07:29:15.138397Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
    options:
      max_sentence_characters: 160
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
    quality:
      source_chunks: 19
      aligned_chunks: 19
      alignment_items: 21358
      sentence_segments: 604
      source_segments: 604
      refined_segments: 604
      rendered_blocks: 147
      rendered_lines: 604
    performance:
      model_load_seconds: 0.196
      transcription_seconds: 168.242
      prompt_tokens: 56922
      generation_tokens: 14910
      attempt_prompt_tokens: 56922
      attempt_generation_tokens: 14910
      generation_call_count: 19
      prompt_tokens_per_second: 338.334
      generation_tokens_per_second: 88.622
      aligner_load_seconds: 0.14
      alignment_seconds: 27.61
local_audio_cache:
  path: .cache/media/crossing/bili-bv1bep36uepy-yage-road-trip/source.m4a
  metadata_path: .cache/media/crossing/bili-bv1bep36uepy-yage-road-trip/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T06:47:24.081094Z"
  verified_at: "2026-12-26T06:47:24.081094Z"
  size_bytes: 79223392
  duration_ms: 4352107
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  sha256: 42f1055cb668a0b9b90d52a72a180ae121d281d5a5b6046fac1cb762b44154a5
last_verified_at: '2026-12-26'
---

# 【十字路口】“有了AI，我感觉自己强得可怕！”｜对谈鸭哥【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。登录播放器未提供中文字幕轨，使用 B 站公开音轨在本机转写和对齐。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2026-10-12 · [B 站正片](https://www.bilibili.com/video/BV1bEp36uEPy/)
- 主播为杨远骋（Koji）。
- 嘉宾为鸭哥。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

从乌镇开往上海的路上，鸭哥拆开了自己那家“零人公司”的日常工作，讲清助手怎样找回旧资料、根据读者反馈改稿，以及哪些决定仍让他放心不下。

## 章节概览

- [00:26:18] 琐事减少之后的疲惫
- [00:31:14] 存下来以后还得找得着
- [00:42:46] 发完一篇文章以后让助手看见结果
- [00:47:53] 课程有收入，账号能否独立养活自己

## 核心议题

- 把几个月的录音留在本地，助手怎样找到当初谈过某个问题的那几分钟？
- 一个已有几千名关注者的账号给原有课程带来了收入，为什么鸭哥仍不愿说它能独立赚钱？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6aca7f91e742e36efcc10957`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=0`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
