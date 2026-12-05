---
schema_version: 1
kind: episode
id: "yiqitietalk:1"
show_id: yiqitietalk
episode_key: "1"
episode_number: 1
slug: 1-sun-ruiyi-wu-xiangdong
release_type: regular
numbering:
  status: verified
  checked_at: 2026-08-07
  source: publisher-title
  note: "发布者原标题以正式期号 1 开头"
title: "在赛场狂奔，在播客走心，一起铁Talk"
navigation_title: "孙瑞一、吴向东 · 跑步媒体与播客初心"
catalog_keyword: "播客初心"
published_at: "2025-12-29T14:46:12.112Z"
duration_ms: 2171500
language: zh-CN
participants:
  - id: sun-ruiyi
    name: 孙瑞一
    role: host
  - id: wu-xiangdong
    name: 吴向东
    role: host
sources:
  - platform: xiaoyuzhou
    kind: episode
    title: "1 在赛场狂奔，在播客走心，一起铁Talk"
    url: https://www.xiaoyuzhoufm.com/episode/6952860114db1df9ef5c3a88
    preferred: true
    identifiers:
      eid: 6952860114db1df9ef5c3a88
      pid: 6951e312febad13106eb017e
      media_id: 6951e312febad13106eb017e/lqASNPLMT_7NLobFXSFObMq3Zwvr.m4a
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
    engine: qwen-asr-transformers
    model: Qwen/Qwen3-ASR-1.7B
    selection_status: selected
    sha256: 07bb2d906d6bd958931777ae26ff97fb43c943da7cadb9db562053b4e297ad4f
transcript:
  path: transcript.zh-CN.md
  platform_subtitle_access: no-anonymous-track
  translations: []
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr_cuda.py
  engine: qwen-asr-transformers
  model: Qwen/Qwen3-ASR-1.7B
  aligner: Qwen/Qwen3-ForcedAligner-0.6B
  options:
    language: Chinese
    temperature: 0.0
    max_tokens_per_chunk: 2048
    chunk_duration_seconds: 120.0
    chunk_context_seconds: 5.0
    boundary_reconciliation: forced-alignment-time-crossover-v3
    alignment_coverage_guard: active-audio-coverage-v1
    aligned_gap_guard: low-energy-gap-v1
    max_sentence_characters: 160
    backend: transformers
    qwen_asr_version: "0.0.6"
    torch_version: "2.11.0"
    device: "cuda:0"
    dtype: bfloat16
    attention_implementation: sdpa
    max_inference_batch_size: 1
    final_outro_exemption_seconds: 17.0
  generated_at: "2026-08-08T23:17:41.136498Z"
  quality:
    source_chunks: 19
    aligned_chunks: 19
    alignment_items: 10467
    sentence_segments: 395
    refined_segments: 394
    rendered_blocks: 69
    rendered_lines: 394
  performance:
    model_load_seconds: 2.798
    transcription_seconds: 499.196
    aligner_load_seconds: 1.844
    alignment_seconds: 65.218
    cuda_device_name: NVIDIA RTX A2000 8GB Laptop GPU
    cuda_total_memory_bytes: 8589475840
    asr_cuda_peak_memory_bytes: 5108148224
    aligner_cuda_peak_memory_bytes: 4541754880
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
  - id: qwen3-asr-1.7b-cuda
    selection_status: selected
    engine: qwen-asr-transformers
    model: Qwen/Qwen3-ASR-1.7B
    aligner: Qwen/Qwen3-ForcedAligner-0.6B
    generated_at: "2026-08-08T23:17:41.136498Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
local_audio_cache:
  path: .cache/media/yiqitietalk/1-sun-ruiyi-wu-xiangdong/source.m4a
  metadata_path: .cache/media/yiqitietalk/1-sun-ruiyi-wu-xiangdong/source.metadata.json
  git_ignored: true
  acquired_at: "2026-08-07T12:47:14.692330Z"
  verified_at: "2026-08-07T12:47:14.692330Z"
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  size_bytes: 35120094
  duration_ms: 2171500
  sha256: be1fb75de46787e1d3f4752b1c3cd06838e819904a6909503262ef9a7d5d5485
last_verified_at: 2026-08-07
---

# 在赛场狂奔，在播客走心，一起铁Talk

> 本页保留小宇宙发布者简介与章节形成的概览；另有依据完整 Windows 本机 Qwen3-ASR 机器逐字稿整理的总结草稿。逐字稿和总结均未做人工核听，专有名词、说话人和高影响事实尚未核查。

## 单集信息

- 节目：一起铁TALK 第 1 期
- 出场人物：孙瑞一（主播）、吴向东（主播）
- 发布时间：2025-12-29T14:46:12.112Z
- 小宇宙标示时长：00:36:11
- 本地音轨：00:36:11.500（AAC、44.1 kHz、双声道）
- 来源：[小宇宙单集页](https://www.xiaoyuzhoufm.com/episode/6952860114db1df9ef5c3a88)
- 字幕状态：匿名页面没有公开字幕文本、字幕轨或字幕 URL；未使用 cookies 或登录态
- 本地来源：公开 M4A 已下载，并通过身份、大小、时长、媒体探测和 SHA-256 校验

## 发布者简介

> 我是孙瑞一，我的搭档是吴向东。
> 很多时候，大家习惯在手机屏幕里看我，在成绩单上看他。一个在奔波，一个在冲刺。但剥离掉那些热血的标签，我们其实和所有人一样，也有跑不动的时候，也有想停下来大声说话的瞬间。
> 开这档播客，起名《一起铁Talk》，是想给那些在生活中“狂奔”的人，找一个可以原地休息的角落。
> 这里会有关于跑步的专业和执着，但更多的是关于生活的褶皱与真相。我们会邀请一些朋友来坐坐，不聊配速，聊聊他们如何穿过人生的那段长坡。因为比起跑得快，我们更关心大家在这个加速的世界里，如何走得更久更开心。
> 如果你在这里听到了某种共鸣，欢迎点赞、关注并分享。
> 《一起铁Talk》，第一期。生活虽然辛苦，但好在，我们都在一起。

## 章节概览

> 以下时间码和标题来自小宇宙发布者简介。

- [00:01:03] — 我们最近在干嘛？
- [00:04:08] — 媒体的挑战，如何问出有价值和独特的问题？
- [00:07:23] — 我们这个节目的尺度能有多大？能说张水华吗？
- [00:10:00] — 跑步绝对是最具国民性的运动，而这项运动在中国还有巨大潜力。
- [00:16:19] — 比赛现场的鲜活与真实是运动之外更动人的内容。
- [00:18:51] — 一个资深马拉松运动员还在热爱跑步吗？
- [00:21:56] — 日复一日的苦练、受伤、心态拉扯，运动的痛苦应该被展现吗？
- [00:31:51] — 我们会用播客在这里呈现更鲜活的真实。

## 核心议题

- 体育采访的准备、提问方法与真实表达
- 大众跑步、青少年运动习惯与长期参与
- 训练痛苦、体感调整与成绩反馈
- 赛场内容、当事人保护与播客表达尺度

## 待补充

- [x] 核实正式期号、EID、PID 与媒体身份
- [x] 确认单集为匿名可访问的公开免费内容
- [x] 获取公开音轨并完成编码、时长、大小和哈希校验
- [x] 使用 Windows 本机 Qwen3-ASR 与 ForcedAligner 生成机器逐字稿
- [ ] 校对专有名词、断句和识别错误
- [ ] 增加说话人区分
- [x] 基于完整机器逐字稿生成总结草稿
- [ ] 核听总结引用的关键片段并完成必要事实核查
