---
schema_version: 1
kind: episode
id: "svvector:bili-bv11ipb6repf"
show_id: svvector
episode_key: bili-bv11ipb6repf
episode_number: null
slug: bili-bv11ipb6repf-ion-stoica
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-27'
  source: publisher-page
  url: https://www.bilibili.com/video/BV11ipB6rEPf/
title: "硅谷坐标 x Ion Stoica教授（Databricks、Anyscale、LMArena 联合创始人）｜开源vs闭源、基础设施创业的机会"
navigation_title: "Ion Stoica · 开源模型何时够用"
catalog_keyword: "LMArena"
published_at: "2026-10-14T02:58:19+08:00"
duration_ms: 1010688
language: en
participants:
  - id: ion-stoica
    name: Ion Stoica
    aliases: []
    role: guest
    profile:
      headline: "加州大学伯克利分校教授，Databricks、Anyscale 和 LMArena 联合创始人"
      affiliations:
        - organization: 加州大学伯克利分校
          title: 教授
          status: current
      checked_at: '2026-12-27'
  - id: cao-qingyun
    name: 曹卿云
    aliases: []
    role: host
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV11ipB6rEPf/
    preferred: true
    title: "硅谷坐标 x Ion Stoica教授（Databricks、Anyscale、LMArena 联合创始人）｜开源vs闭源、基础设施创业的机会"
    identifiers:
      bvid: BV11ipB6rEPf
      aid: "117435126520634"
      cid: "42719186909"
      page: 1
  - platform: xiaoyuzhou
    kind: episode
    url: https://www.xiaoyuzhoufm.com/episode/6ad5ab590e4e410a05bf00d0
    title: "#16 AI 实验室的护城河只有资本｜对话 Databricks 联合创始人、伯克利教授 Ion Stoica"
    identifiers:
      eid: "6ad5ab590e4e410a05bf00d0"
      pid: "69a4b82b27e15c06061cfc2d"
      media_id: "69a4b82b27e15c06061cfc2d/ljAjbToSg8S1jfIgYY9VASRNPsU4.m4a"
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
    sha256: "33e3272913eb60e4cca49c6621f296cf4daeb9a0f0b27da4dd42dea8c4ef0ad7"
transcript:
  path: transcript.en.md
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  selection_status: selected
  sha256: "33e3272913eb60e4cca49c6621f296cf4daeb9a0f0b27da4dd42dea8c4ef0ad7"
  language: en
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  generated_at: "2026-12-26T16:32:25.569956Z"
  translations:
    - language: zh-CN
      path: transcript.zh-CN.md
      source_language: en
      source_path: transcript.en.md
      alignment: segment
      status: machine
      engine: codex-subagent
      model: gpt-6-luna
      generated_at: '2026-12-26T16:33:20Z'
      source_sha256: 33e3272913eb60e4cca49c6621f296cf4daeb9a0f0b27da4dd42dea8c4ef0ad7
      sha256: e4ddf547c50d530b05b2c57e553228e91345ef17d29fa985d6e98b8e4e210bfa
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    max_sentence_characters: 160
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 5
    final_leaf_chunk_count: 5
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 20480
    token_budget_scope: adaptive-bisect-per-leaf-v2
  quality:
    source_chunks: 5
    aligned_chunks: 5
    alignment_items: 2454
    sentence_segments: 165
    source_segments: 165
    refined_segments: 165
    rendered_blocks: 63
    rendered_lines: 165
  performance:
    model_load_seconds: 0.526
    transcription_seconds: 49.0
    prompt_tokens: 13230
    generation_tokens: 2947
    attempt_prompt_tokens: 13230
    attempt_generation_tokens: 2947
    generation_call_count: 5
    prompt_tokens_per_second: 270.002
    generation_tokens_per_second: 60.143
    aligner_load_seconds: 0.229
    alignment_seconds: 8.859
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
    generated_at: "2026-12-26T16:32:25.569956Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.en.md
    options:
      max_sentence_characters: 160
      temperature: 0.0
      max_tokens_per_chunk: 4096
      chunk_duration_seconds: 240.0
      planned_chunk_count: 5
      final_leaf_chunk_count: 5
      adaptive_split_count: 0
      adaptive_split_algorithm: adaptive-low-energy-bisect-v1
      adaptive_min_leaf_samples: 320000
      adaptive_max_depth: 4
      adaptive_max_split_count: 64
      adaptive_energy_window_samples: 1600
      adaptive_quantization: pcm-s16-round-half-away-v1
      adaptive_tie_break: energy-center-left-v1
      effective_total_token_budget: 20480
      token_budget_scope: adaptive-bisect-per-leaf-v2
    quality:
      source_chunks: 5
      aligned_chunks: 5
      alignment_items: 2454
      sentence_segments: 165
      source_segments: 165
      refined_segments: 165
      rendered_blocks: 63
      rendered_lines: 165
    performance:
      model_load_seconds: 0.526
      transcription_seconds: 49.0
      prompt_tokens: 13230
      generation_tokens: 2947
      attempt_prompt_tokens: 13230
      attempt_generation_tokens: 2947
      generation_call_count: 5
      prompt_tokens_per_second: 270.002
      generation_tokens_per_second: 60.143
      aligner_load_seconds: 0.229
      alignment_seconds: 8.859
local_audio_cache:
  path: .cache/media/svvector/bili-bv11ipb6repf-ion-stoica/source.m4a
  metadata_path: .cache/media/svvector/bili-bv11ipb6repf-ion-stoica/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T16:24:18.324504Z"
  verified_at: "2026-12-26T16:24:18.324504Z"
  size_bytes: 11327221
  duration_ms: 1010688
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  sha256: 20ad6d7173d1f6b70b2c54303a91758ec1e308c3af7f57b6c83c68f8c9b85200
last_verified_at: '2026-12-27'
---

# 硅谷坐标 x Ion Stoica教授（Databricks、Anyscale、LMArena 联合创始人）｜开源vs闭源、基础设施创业的机会

> 总结依据完整机器逐字稿撰写，尚未完成人工核听。视频画面带有字幕，登录播放器未提供可导出的独立字幕轨。本机使用 Qwen3-ASR 转写英文，ForcedAligner 对齐时间，Codex Luna 逐段中译。已确认的识别修正见[校正规则](./asr/corrections.json)。

## 单集信息

- [硅谷坐标 SV-Vector](../../) · 2026-10-14 · [B 站正片](https://www.bilibili.com/video/BV11ipB6rEPf/)
- 曹卿云主持，嘉宾为加州大学伯克利分校教授，Databricks、Anyscale 和 LMArena 联合创始人 Ion Stoica。
- [阅读总结](./summary.zh-CN.md) · [英文逐字稿](./transcript.en.md) · [中文译稿](./transcript.zh-CN.md)

## 内容概览

Ion Stoica 建议先问模型能否完成眼前的任务，再去看更高的分数能为使用它的人多解决什么问题。

## 章节概览

- [00:00:50] AI 基础设施为什么越来越复杂
- [00:03:09] 后训练与多模态数据的创业机会
- [00:05:54] 从多家云厂商获得 GPU 之后
- [00:07:30] 资本、收入和人才流动
- [00:09:52] 开源模型与任务门槛
- [00:11:22] 从讲解难题看产品品味
- [00:14:08] 开放权重之外还有什么可以开放
- [00:15:23] Arena 为什么重视真实任务

## 核心议题

- 他从多家云厂商供应 GPU 的现实出发，解释了基础设施创业者为什么还能找到值得单独做的工作。
- 他用城市间开车、给人讲难题两个日常例子，说明一项能力达到要求之后，用户的判断标准会怎样变化。

## 来源核对

发布日期、时长和时间码均按 B 站视频版记录。 已对照[同集音频页面](https://www.xiaoyuzhoufm.com/episode/6ad5ab590e4e410a05bf00d0)的节目说明。发布者在节目页提供完整视频链接。原简介把 Arena 一章标到片长之外，实际对话在片尾讨论了真人评测。章节按视频原声重新定位。
B 站转载标记为 `no_reprint=0`，仓库不分发原始音视频。

## 待补充

- 核听术语和引语，复核 Linux 类比、GPU 跨云调度、速度示例及 Arena 的评测范围，逐段校对译文。
