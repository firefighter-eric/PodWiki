---
schema_version: 1
kind: episode
id: "crossing:bili-bv1lpyjbteq3"
show_id: crossing
episode_key: bili-bv1lpyjbteq3
episode_number: null
slug: bili-bv1lpyjbteq3-zhang-fan
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-26'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1LPyJBtEQ3/
title: "【十字路口】他看到了什么？| 对谈张帆：前智谱COO，元理智能创始人/CEO ——为何笃信 AI 的机会在 ToB？【视频播客】"
navigation_title: "张帆 · 企业服务的机会"
catalog_keyword: "元理智能"
published_at: "2025-11-19T14:08:42+08:00"
duration_ms: 5101029
language: zh-CN
participants:
  - id: yang-yuancheng
    name: 杨远骋
    aliases:
      - Koji
    role: host
  - id: zhang-fan
    name: 张帆
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1LPyJBtEQ3/
    title: "【十字路口】他看到了什么？| 对谈张帆：前智谱COO，元理智能创始人/CEO ——为何笃信 AI 的机会在 ToB？【视频播客】"
    preferred: true
    identifiers:
      bvid: BV1LPyJBtEQ3
      aid: "115574852094408"
      cid: "34105001056"
      page: 1
  - platform: rss
    kind: feed-item
    url: https://feed.xyzfm.space/68fyjknth9hj
    title: "他看到了什么？| 对谈张帆：前智谱COO，元理智能创始人/CEO ——为何笃信 AI 的机会在 ToB？"
    identifiers:
      guid: "691952ddcbba038b42bd9077"
      apple_podcasts_id: "1729552193"
      episode_id: "1000736961229"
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
    sha256: "8d849ae27bdda574cd4981797096edea3595731b3c2940a9862ebd4c048f0615"
transcript:
  path: transcript.zh-CN.md
  language: zh-CN
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  selection_status: selected
  sha256: "8d849ae27bdda574cd4981797096edea3595731b3c2940a9862ebd4c048f0615"
  generated_at: "2026-12-26T08:46:16.115952Z"
  translations: []
  options:
    max_sentence_characters: 160
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 22
    final_leaf_chunk_count: 22
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 90112
    token_budget_scope: adaptive-bisect-per-leaf-v2
  quality:
    source_chunks: 22
    aligned_chunks: 22
    alignment_items: 27165
    sentence_segments: 697
    source_segments: 697
    refined_segments: 697
    rendered_blocks: 172
    rendered_lines: 697
  performance:
    model_load_seconds: 0.18
    transcription_seconds: 191.822
    prompt_tokens: 66713
    generation_tokens: 17512
    attempt_prompt_tokens: 66713
    attempt_generation_tokens: 17512
    generation_call_count: 22
    prompt_tokens_per_second: 347.786
    generation_tokens_per_second: 91.293
    aligner_load_seconds: 0.213
    alignment_seconds: 29.732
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
    generated_at: "2026-12-26T08:46:16.115952Z"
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
      planned_chunk_count: 22
      final_leaf_chunk_count: 22
      adaptive_split_count: 0
      adaptive_split_algorithm: adaptive-low-energy-bisect-v1
      adaptive_min_leaf_samples: 320000
      adaptive_max_depth: 4
      adaptive_max_split_count: 64
      adaptive_energy_window_samples: 1600
      adaptive_quantization: pcm-s16-round-half-away-v1
      adaptive_tie_break: energy-center-left-v1
      effective_total_token_budget: 90112
      token_budget_scope: adaptive-bisect-per-leaf-v2
    quality:
      source_chunks: 22
      aligned_chunks: 22
      alignment_items: 27165
      sentence_segments: 697
      source_segments: 697
      refined_segments: 697
      rendered_blocks: 172
      rendered_lines: 697
    performance:
      model_load_seconds: 0.18
      transcription_seconds: 191.822
      prompt_tokens: 66713
      generation_tokens: 17512
      attempt_prompt_tokens: 66713
      attempt_generation_tokens: 17512
      generation_call_count: 22
      prompt_tokens_per_second: 347.786
      generation_tokens_per_second: 91.293
      aligner_load_seconds: 0.213
      alignment_seconds: 29.732
local_audio_cache:
  path: .cache/media/crossing/bili-bv1lpyjbteq3-zhang-fan/source.m4a
  metadata_path: .cache/media/crossing/bili-bv1lpyjbteq3-zhang-fan/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T06:51:53.915245Z"
  verified_at: "2026-12-26T06:51:53.915245Z"
  size_bytes: 67543061
  duration_ms: 5101029
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  sha256: cbaa63c56f174eef054167150c10a43caa6a9140d4e4da3d4a31f3ad44505ce9
last_verified_at: '2026-12-26'
---

# 【十字路口】他看到了什么？| 对谈张帆：前智谱COO，元理智能创始人/CEO ——为何笃信 AI 的机会在 ToB？【视频播客】

> 总结依据本集完整中文机器逐字稿撰写，尚未人工核听。登录播放器未提供中文字幕轨，使用 B 站公开音轨在本机转写和对齐。部分可确认的识别错误保存在[校正规则](./asr/corrections.json)中。

## 单集信息

- [十字路口Crossing](../../) · 2025-11-19 · [B 站正片](https://www.bilibili.com/video/BV1LPyJBtEQ3/)
- 主播为杨远骋（Koji）。
- 嘉宾为张帆。
- [阅读总结](./summary.zh-CN.md) · [中文逐字稿](./transcript.zh-CN.md)

## 内容概览

张帆回看妙计旅行和智谱的经历，用排一趟跨城旅行、接一张客户订单和复盘一小时销售对话，解释元理智能为什么要从企业里的一份具体工作做起。

## 章节概览

- [00:03:08] 行程表背后还有什么
- [00:30:33] 先决定哪些事暂时放下
- [00:50:14] 没成交能说明哪句话错了
- [01:12:41] 旧记录以后的下一条数据

## 核心议题

- 一个助手能排出很漂亮的行程，距离把游客一路送到目的地还差多少事？
- 销售聊了一百句话，顾客最后没买，系统怎么知道其中哪句说得好？

## 来源核对

[节目目录](https://feed.xyzfm.space/68fyjknth9hj)中的单集标识为 `691952ddcbba038b42bd9077`。发布日期和时间码取自 B 站视频版。
B 站的转载标记为 `no_reprint=1`，仓库不分发原始音视频。

## 待补充

- 人工核听发言归属、专有名词和数字，核实可能影响判断的事实。
