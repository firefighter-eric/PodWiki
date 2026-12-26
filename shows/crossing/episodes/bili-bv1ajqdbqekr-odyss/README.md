---
schema_version: 1
kind: episode
id: "crossing:bili-bv1ajqdbqekr"
show_id: crossing
episode_key: bili-bv1ajqdbqekr
episode_number: null
slug: bili-bv1ajqdbqekr-odyss
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1aJqdBqEKr/
title: "你的下一个可穿戴设备，是挂脖子上的健康伙伴？| 对谈潘宇扬：AI项链Odyss创始人&李一豪：CreekStone合伙人"
navigation_title: "潘宇扬、李一豪 · 可穿戴健康设备"
catalog_keyword: "Odyss"
published_at: "2025-12-19T14:55:21+08:00"
duration_ms: 6093903
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: pan-yuyang
    name: 潘宇扬
    aliases: []
    role: guest
  - id: li-yihao
    name: 李一豪
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1aJqdBqEKr/
    title: "【十字路口】你的下一个可穿戴设备，是挂在脖子上的“健康伙伴”？| 对谈潘宇扬Chris：AI 项链 Odssy 创始人 & 李一豪：CreekStone 合伙人"
    preferred: true
    identifiers:
      bvid: BV1aJqdBqEKr
      aid: "115744905890091"
      cid: "34836316370"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "你的下一个可穿戴设备，是挂脖子上的健康伙伴？| 对谈潘宇扬：AI项链Odyss创始人&李一豪：CreekStone合伙人"
    identifiers:
      guid: "6920398d6018cc2c98f11625"
      apple_podcasts_id: "1729552193"
      episode_id: "1000737998996"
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
    sha256: "a84f40e6d3ff18fdc78525e68e01d0b284a53c0d47bd61f9a48105a98ff43db4"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  selection_status: selected
  sha256: "a84f40e6d3ff18fdc78525e68e01d0b284a53c0d47bd61f9a48105a98ff43db4"
  generated_at: "2026-12-26T08:42:48.068917Z"
  translations: []
  options:
    max_sentence_characters: 160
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
  quality:
    source_chunks: 26
    aligned_chunks: 26
    alignment_items: 33853
    sentence_segments: 963
    source_segments: 963
    refined_segments: 963
    rendered_blocks: 210
    rendered_lines: 963
  performance:
    model_load_seconds: 0.186
    transcription_seconds: 252.495
    prompt_tokens: 79690
    generation_tokens: 22762
    attempt_prompt_tokens: 79690
    attempt_generation_tokens: 22762
    generation_call_count: 26
    prompt_tokens_per_second: 315.61
    generation_tokens_per_second: 90.148
    aligner_load_seconds: 0.216
    alignment_seconds: 36.936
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
    generated_at: "2026-12-26T08:42:48.068917Z"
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
    quality:
      source_chunks: 26
      aligned_chunks: 26
      alignment_items: 33853
      sentence_segments: 963
      source_segments: 963
      refined_segments: 963
      rendered_blocks: 210
      rendered_lines: 963
    performance:
      model_load_seconds: 0.186
      transcription_seconds: 252.495
      prompt_tokens: 79690
      generation_tokens: 22762
      attempt_prompt_tokens: 79690
      attempt_generation_tokens: 22762
      generation_call_count: 26
      prompt_tokens_per_second: 315.61
      generation_tokens_per_second: 90.148
      aligner_load_seconds: 0.216
      alignment_seconds: 36.936
local_audio_cache:
  path: .cache/media/crossing/bili-bv1ajqdbqekr-odyss/source.m4a
  metadata_path: .cache/media/crossing/bili-bv1ajqdbqekr-odyss/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T06:51:45.353374Z"
  verified_at: "2026-12-26T06:51:45.353374Z"
  size_bytes: 81252207
  duration_ms: 6093903
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  sha256: 3fabe3d21044ccfa078ce6322c0b694dc2829040ff88a06c8f2eba511a20ae35
last_verified_at: '2026-12-26'
---

# 你的下一个可穿戴设备，是挂脖子上的健康伙伴？| 对谈潘宇扬：AI项链Odyss创始人&李一豪：CreekStone合伙人

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。登录播放器未提供中文字幕轨，使用 B 站公开音轨在本机转写和对齐。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2025-12-19 · [B 站正片](https://www.bilibili.com/video/BV1aJqdBqEKr/)
- 主播为杨远骋（Koji）。
- 嘉宾为潘宇扬、李一豪。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

潘宇扬带来一条能记录饮食的 Odyss 项链，和投资人李一豪聊起为什么选脖子、为什么装了摄像头却拿掉相册，以及怎样判断一件电子产品有人愿意天天戴。

## 章节概览

- [00:05:50] 和旧眼镜竞争的成本
- [00:18:23] 谁在看摄像头拍到的东西
- [00:25:18] 吃饭时要不要盯着手机
- [01:01:46] 工程师、设计师和试戴者

## 核心议题

- 端起碗来喝完最后一口汤，镜头只拍到碗底，这份记录还剩下什么信息？
- 一款带摄像头的设备，放弃让人翻看照片的功能，能给设计团队换来什么？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `6920398d6018cc2c98f11625`。发布日期和时间码取自 B 站视频版。项目英文名在 B 站标题与发布者节目介绍中拼写不一，本页采用播客目录的 Odyss。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
