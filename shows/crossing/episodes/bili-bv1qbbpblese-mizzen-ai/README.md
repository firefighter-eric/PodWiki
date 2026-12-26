---
schema_version: 1
kind: episode
id: "crossing:bili-bv1qbbpblese"
show_id: crossing
episode_key: bili-bv1qbbpblese
episode_number: null
slug: bili-bv1qbbpblese-mizzen-ai
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1QbBpBLESE/
title: "【十字路口】在「缓慢、昂贵且分散」的市场，AI 的机会最性感 | 对谈 Mizzen AI 孙克强&李一豪【视频播客】"
navigation_title: "孙克强、李一豪 · 分散市场的生意"
catalog_keyword: "Mizzen"
published_at: "2025-12-22T15:49:39+08:00"
duration_ms: 2650122
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: sun-keqiang
    name: 孙克强
    aliases: []
    role: guest
  - id: li-yihao
    name: 李一豪
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1QbBpBLESE/
    title: "【十字路口】在「缓慢、昂贵且分散」的市场，AI 的机会最性感 | 对谈 Mizzen AI 孙克强&李一豪【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1QbBpBLESE
      aid: "115762102536009"
      cid: "34900412776"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "在「缓慢、昂贵且分散」的市场，AI 的机会最性感 | 对谈 Mizzen AI 孙克强&李一豪"
    identifiers:
      guid: "69358bf44ef12f9fe9638add"
      apple_podcasts_id: "1729552193"
      episode_id: "1000740079733"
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
    sha256: "4eacd3917fc81e3aabc6b2e7b28749606ecd4965029f37bb097f75245a382d2b"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  selection_status: selected
  sha256: "4eacd3917fc81e3aabc6b2e7b28749606ecd4965029f37bb097f75245a382d2b"
  generated_at: "2026-12-26T08:41:30.177028Z"
  translations: []
  options:
    max_sentence_characters: 160
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 12
    final_leaf_chunk_count: 12
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 49152
    token_budget_scope: adaptive-bisect-per-leaf-v2
  quality:
    source_chunks: 12
    aligned_chunks: 12
    alignment_items: 13642
    sentence_segments: 318
    source_segments: 318
    refined_segments: 318
    rendered_blocks: 91
    rendered_lines: 318
  performance:
    model_load_seconds: 0.195
    transcription_seconds: 96.412
    prompt_tokens: 34671
    generation_tokens: 8650
    attempt_prompt_tokens: 34671
    attempt_generation_tokens: 8650
    generation_call_count: 12
    prompt_tokens_per_second: 359.612
    generation_tokens_per_second: 89.719
    aligner_load_seconds: 0.217
    alignment_seconds: 15.934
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
    generated_at: "2026-12-26T08:41:30.177028Z"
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
      planned_chunk_count: 12
      final_leaf_chunk_count: 12
      adaptive_split_count: 0
      adaptive_split_algorithm: adaptive-low-energy-bisect-v1
      adaptive_min_leaf_samples: 320000
      adaptive_max_depth: 4
      adaptive_max_split_count: 64
      adaptive_energy_window_samples: 1600
      adaptive_quantization: pcm-s16-round-half-away-v1
      adaptive_tie_break: energy-center-left-v1
      effective_total_token_budget: 49152
      token_budget_scope: adaptive-bisect-per-leaf-v2
    quality:
      source_chunks: 12
      aligned_chunks: 12
      alignment_items: 13642
      sentence_segments: 318
      source_segments: 318
      refined_segments: 318
      rendered_blocks: 91
      rendered_lines: 318
    performance:
      model_load_seconds: 0.195
      transcription_seconds: 96.412
      prompt_tokens: 34671
      generation_tokens: 8650
      attempt_prompt_tokens: 34671
      attempt_generation_tokens: 8650
      generation_call_count: 12
      prompt_tokens_per_second: 359.612
      generation_tokens_per_second: 89.719
      aligner_load_seconds: 0.217
      alignment_seconds: 15.934
local_audio_cache:
  path: .cache/media/crossing/bili-bv1qbbpblese-mizzen-ai/source.m4a
  metadata_path: .cache/media/crossing/bili-bv1qbbpblese-mizzen-ai/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T06:51:35.541089Z"
  verified_at: "2026-12-26T06:51:35.541089Z"
  size_bytes: 34453941
  duration_ms: 2650122
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  sha256: 48e197f6a38f95d20e312071c5fc5230404714a487d1c11103318540a2c378af
last_verified_at: '2026-12-26'
---

# 【十字路口】在「缓慢、昂贵且分散」的市场，AI 的机会最性感 | 对谈 Mizzen AI 孙克强&李一豪【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。登录播放器未提供中文字幕轨，使用 B 站公开音轨在本机转写和对齐。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2025-12-22 · [B 站正片](https://www.bilibili.com/video/BV1QbBpBLESE/)
- 主播为杨远骋（Koji）。
- 嘉宾为孙克强、李一豪。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

孙克强和李一豪从一次茶饮品牌的用户访谈说起，讨论 AI 能接手哪些研究工作、为什么还得找到真实的人，以及一个擅长回答问题的模型要怎样学会追问。

## 章节概览

- [00:03:07] 跟上开发速度的用户研究
- [00:20:19] 从一杯茶问起
- [00:25:20] 模型能替谁回答
- [00:29:03] 把答案当作问题的反馈

## 核心议题

- 产品几天就能改一版，团队怎么知道改动解决了谁的问题？
- 如果受访者只说了一句挺好，主持人下一句该问什么，又该怎么判断问得好不好？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `69358bf44ef12f9fe9638add`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
