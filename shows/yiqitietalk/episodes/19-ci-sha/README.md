---
schema_version: 1
kind: episode
id: "yiqitietalk:19"
show_id: yiqitietalk
episode_key: "19"
episode_number: 19
slug: 19-ci-sha
release_type: regular
numbering:
  status: verified
  checked_at: 2026-08-07
  source: publisher-title
  note: "发布者原标题以正式期号 19 开头"
title: "此沙与吴向东的首次越野赛"
navigation_title: "此沙 · 演艺工作与首次越野"
catalog_keyword: "云顶30"
published_at: "2026-07-20T00:00:00.000Z"
duration_ms: 1901200
language: zh-CN
participants:
  - id: ci-sha
    name: 此沙
    role: participant
  - id: wu-xiangdong
    name: 吴向东
    role: host
sources:
  - platform: xiaoyuzhou
    kind: episode
    title: "19 此沙与吴向东的首次越野赛"
    url: https://www.xiaoyuzhoufm.com/episode/6a5cd2586356eb2d9be50430
    preferred: true
    identifiers:
      eid: 6a5cd2586356eb2d9be50430
      pid: 6951e312febad13106eb017e
      media_id: 6951e312febad13106eb017e/lhxtAphRfqlnmADx5TdvCEbwyo-j.m4a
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
    sha256: 011b1e0e5781063ec6faeecdef9b64235af73cfe48447b5031b3319f67ce3946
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
    final_outro_exemption_seconds: 0.0
  generated_at: "2026-08-09T01:02:17.272946Z"
  quality:
    source_chunks: 16
    aligned_chunks: 16
    alignment_items: 9511
    sentence_segments: 334
    refined_segments: 333
    rendered_blocks: 62
    rendered_lines: 333
  performance:
    model_load_seconds: 6.428
    transcription_seconds: 465.93
    aligner_load_seconds: 1.779
    alignment_seconds: 58.579
    cuda_device_name: NVIDIA RTX A2000 8GB Laptop GPU
    cuda_total_memory_bytes: 8589475840
    asr_cuda_peak_memory_bytes: 5108148224
    aligner_cuda_peak_memory_bytes: 4549374976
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
    generated_at: "2026-08-09T01:02:17.272946Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
local_audio_cache:
  path: .cache/media/yiqitietalk/19-ci-sha/source.m4a
  metadata_path: .cache/media/yiqitietalk/19-ci-sha/source.metadata.json
  git_ignored: true
  acquired_at: "2026-08-07T12:53:29.755876Z"
  verified_at: "2026-08-07T12:53:29.755876Z"
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  size_bytes: 30748681
  duration_ms: 1901200
  sha256: 5e8d3b7dfb8d85373987ea99e63b13b6ca81ba312e250ad06856fd3c1df3101d
last_verified_at: 2026-08-07
---

# 此沙与吴向东的首次越野赛

> 本页保留小宇宙发布者简介与章节形成的概览；另有依据完整 Windows 本机 Qwen3-ASR 机器逐字稿整理的总结草稿。逐字稿和总结均未做人工核听，专有名词与高影响事实尚未核查。

## 单集信息

- 节目：一起铁TALK 第 19 期
- 出场人物：此沙（一般参与者）、吴向东（主播）
- 发布时间：2026-07-20 00:00:00（UTC）
- 小宇宙标示时长：00:31:41
- 本地音轨：00:31:41.200（AAC、44.1 kHz、双声道）
- 来源：[小宇宙单集页](https://www.xiaoyuzhoufm.com/episode/6a5cd2586356eb2d9be50430)
- 字幕状态：匿名页面没有公开字幕文本、字幕轨或字幕 URL；未使用 cookies 或登录态
- 本地来源：公开 M4A 已下载，并通过身份、大小、时长、媒体探测和 SHA-256 校验

## 内容概览

在崇礼 168 超级越野赛云顶 30 组中，此沙和吴向东都完成了个人第一次越野赛。发布者简介称，两人在比赛中面对海拔、陡坡和技术性下坡，也遇到多段意外的赛道事件；本期围绕他们的比赛复盘、运动体验，以及竞技体育与演艺工作的异同展开。

## 章节概览

> 以下时间码和标题来自小宇宙发布者简介。

- [00:01:25] — 此沙的成长背景和越野
- [00:03:30] — 此沙与吴向东讨论当天最难走的路段体验
- [00:06:01] — 三人交流越野跑成绩与轻松的赛事氛围
- [00:12:52] — 此沙跑步的秘诀
- [00:16:21] — 拳击和越野，此沙更喜欢哪一个
- [00:25:25] — 竞技体育与演艺工作的相同与不同
- [00:27:02] — 三人对越野赛事中多元场景的印象
- [00:30:33] — 崇礼越野初体验之后，大家还想一起跑什么

## 核心议题

- 第一次越野赛面对的地形、体能与技术挑战
- 此沙的运动背景与跑步习惯
- 拳击、越野和演艺工作的共通处与差异
- 赛事现场的体验与下一步跑步计划

## 待补充

- [x] 核实正式期号、EID、PID 与媒体身份
- [x] 确认单集为匿名可访问的公开免费内容
- [x] 获取公开音轨并完成编码、时长、大小和哈希校验
- [x] 使用 Windows 本机 Qwen3-ASR 与 ForcedAligner 生成机器逐字稿
- [ ] 校对专有名词、断句和识别错误
- [ ] 增加说话人区分
- [x] 基于完整机器逐字稿生成总结草稿
- [ ] 核听总结引用的关键片段并完成必要事实核查
