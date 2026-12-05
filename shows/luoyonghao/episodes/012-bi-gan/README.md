---
schema_version: 1
kind: episode
id: "luoyonghao:012"
show_id: luoyonghao
episode_key: "012"
episode_number: 12
slug: 012-bi-gan
release_type: regular
numbering:
  status: verified
  checked_at: 2026-08-09
  source: publisher-rss-description
  url: https://feed.xyzfm.space/wmnkvmrpwuww
title: "【正片】导演毕赣×罗永浩！清醒、深刻、独一无二的造梦者"
navigation_title: "毕赣 · 电影创作与造梦方法"
catalog_keyword: "电影美学"
published_at: "2025-11-28T12:00:00+08:00"
duration_ms: 12116330
language: zh-CN
participants:
  - id: luo-yonghao
    name: "罗永浩"
    aliases: []
    role: host
  - id: bi-gan
    name: "毕赣"
    aliases: []
    role: guest
sources:
  - platform: bilibili
    kind: video
    title: "【正片】导演毕赣×罗永浩！清醒、深刻、独一无二的造梦者"
    url: https://www.bilibili.com/video/BV1ECSuBUEqt/
    preferred: true
    identifiers:
      bvid: BV1ECSuBUEqt
      aid: "115622566496056"
      cid: "34313669194"
      page: 1
workflow:
  metadata: verified
  summary: draft
  transcript: machine
summary_basis:
  - publisher-description
  - publisher-chapters
  - complete-machine-transcript
summary:
  path: summary.zh-CN.md
  language: zh-CN
  source_transcript:
    path: transcript.zh-CN.md
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: b53b80e240ae585fe49d3f1221b3de52f49a5f032e56fd2bcd7cb87944cdaf82
transcript:
  path: transcript.zh-CN.md
  platform_subtitle_access: no-anonymous-track-login-indicated
  platform_subtitle_languages: []
  automatic_caption_languages: []
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    language: Chinese
    temperature: 0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240
    max_sentence_characters: 160
  generated_at: "2026-08-09T14:53:53.377662Z"
  quality:
    source_chunks: 51
    aligned_chunks: 51
    alignment_items: 60994
    sentence_segments: 1846
    refined_segments: 1844
    rendered_blocks: 403
    rendered_lines: 1844
  performance:
    model_load_seconds: 1.521
    transcription_seconds: 721.475
    prompt_tokens: 158437
    generation_tokens: 42849
    prompt_tokens_per_second: 219.579
    generation_tokens_per_second: 59.385
    aligner_load_seconds: 0.164
    alignment_seconds: 90.338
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
    generated_at: "2026-08-09T14:53:53.377662Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
local_audio_cache:
  path: .cache/media/luoyonghao/012-bi-gan/source.m4a
  metadata_path: .cache/media/luoyonghao/012-bi-gan/source.metadata.json
  git_ignored: true
  recovered_at: "2026-08-09T12:32:01.236527Z"
  verified_at: "2026-08-09T12:32:01.236527Z"
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 194767532
  duration_ms: 12116330
  sha256: 8a537cb4bc0ed79c0700d0420ad1df0d3d17e878b6b76e0862f5ed792cce5491
last_verified_at: 2026-08-09
---

# 【正片】导演毕赣×罗永浩！清醒、深刻、独一无二的造梦者

> 本页保留发布者材料形成的内容提纲，并已基于完整 Qwen3-ASR 机器逐字稿形成独立总结草稿；逐字稿与总结均未完成人工审核。

## 单集信息

- 节目：罗永浩的十字路口（第 12 期）
- 主持人：罗永浩
- 嘉宾：毕赣
- 发布时间：2025-11-28 12:00:00（UTC+8）
- Bilibili 视频时长：03:21:56
- 来源：[Bilibili 视频](https://www.bilibili.com/video/BV1ECSuBUEqt/)
- 来源状态：公开单 P；匿名访问未发现公开字幕轨；规范本地音频及 media sidecar 已完成身份、大小、时长与 SHA-256 核验
- 本地音频：AAC、48 kHz、双声道、194,767,532 字节
- 编号状态：发布者材料明确为第 12 期
- 逐字稿：[Qwen3-ASR 机器初稿](./transcript.zh-CN.md)
- 总结：[基于完整机器稿的总结草稿](./summary.zh-CN.md)
- 当前状态：机器逐字稿与独立总结草稿均已生成，等待人工核听

## 内容概览

发布者以毕赣的电影美学和创作直觉为核心，讨论他如何形成自己的表达体系，并把抽象的艺术理念与生命体验讲述清楚。

## 章节概览

- `[00:00:00]` 凯里往事
- `[00:23:03]` 创作经历
- `[00:54:24]` 首次拍片
- `[01:08:24]` 发掘演员
- `[01:23:19]` 路边野餐
- `[02:02:10]` 海外得奖
- `[02:13:57]` 前辈认可
- `[02:32:01]` 地球夜晚
- `[02:36:39]` 狂野时代
- `[03:04:12]` 戛纳摘奖

## 核心议题

- 电影美学与创作直觉
- 个人表达体系的形成
- 艺术理念与生命体验

## 待补充

- [x] 核对 BVID、aid、cid、page、正式期号与参与者
- [x] 检查匿名访问可见的平台字幕轨并记录边界
- [x] 获取公开音轨并完成编码、时长、大小和哈希校验
- [x] 生成完整 Qwen3-ASR 机器逐字稿及 v2 产物哈希链
- [x] 基于完整机器稿形成独立总结草稿
- [ ] 核听关键片段、校对专有名词并核查高影响事实
