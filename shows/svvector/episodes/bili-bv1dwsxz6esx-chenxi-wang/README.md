---
schema_version: 1
kind: episode
id: "svvector:bili-bv1dwsxz6esx"
show_id: svvector
episode_key: bili-bv1dwsxz6esx
episode_number: null
slug: bili-bv1dwsxz6esx-chenxi-wang
release_type: regular
numbering:
  status: unknown
  checked_at: '2026-12-27'
  source: publisher-page
  url: https://www.bilibili.com/video/BV1dwSxz6EsX/
title: "硅谷坐标XRain Capital创始人王晨曦：前沿模型入局网络安全，竞争格局、龙头护城河与下一个巨头在哪里"
navigation_title: "王晨曦 · 谁能拿到企业安全预算"
catalog_keyword: "网络安全"
published_at: "2026-12-24T10:56:49+08:00"
duration_ms: 2223381
language: en
participants:
  - id: chenxi-wang
    name: 王晨曦
    aliases:
      - Chenxi Wang
    role: guest
    profile:
      headline: "Rain Capital 创始人、管理合伙人"
      affiliations:
        - organization: Rain Capital
          title: 创始人、管理合伙人
          status: current
      checked_at: '2026-12-27'
  - id: cao-qingyun
    name: 曹卿云
    aliases: []
    role: host
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1dwSxz6EsX/
    preferred: true
    title: "硅谷坐标XRain Capital创始人王晨曦：前沿模型入局网络安全，竞争格局、龙头护城河与下一个巨头在哪里"
    identifiers:
      bvid: BV1dwSxz6EsX
      aid: "117839021213640"
      cid: "44721111313"
      page: 1
  - platform: xiaoyuzhou
    kind: episode
    url: https://www.xiaoyuzhoufm.com/episode/6b2c8a98b91b5612de44ebac
    title: "#20 前沿模型入局网络安全，竞争格局、龙头护城河与下一个巨头在哪里| 对话硅谷Rain Capital 创始人王晨曦"
    identifiers:
      eid: "6b2c8a98b91b5612de44ebac"
      pid: "69a4b82b27e15c06061cfc2d"
      media_id: "69a4b82b27e15c06061cfc2d/nspt0k6an8URiJ0bCKwkJHkZRedS.m4a"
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
    sha256: "c0c82900a76d60b0c90985b10d0e2ecd98aaa273ed9ef6c27b1bff59ba1bae18"
transcript:
  path: transcript.en.md
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  selection_status: selected
  sha256: "c0c82900a76d60b0c90985b10d0e2ecd98aaa273ed9ef6c27b1bff59ba1bae18"
  language: en
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  generated_at: "2026-12-26T16:43:12.276115Z"
  translations:
    - language: zh-CN
      path: transcript.zh-CN.md
      source_language: en
      source_path: transcript.en.md
      alignment: segment
      status: machine
      engine: codex-subagent
      model: gpt-6-luna
      generated_at: '2026-12-26T16:47:54Z'
      source_sha256: c0c82900a76d60b0c90985b10d0e2ecd98aaa273ed9ef6c27b1bff59ba1bae18
      sha256: 69fb5ac7d93b89942768d3c44a82a9f96e12567560292b02fd9236719ad4a8f6
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    max_sentence_characters: 160
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 10
    final_leaf_chunk_count: 10
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 40960
    token_budget_scope: adaptive-bisect-per-leaf-v2
  quality:
    source_chunks: 10
    aligned_chunks: 10
    alignment_items: 5490
    sentence_segments: 381
    source_segments: 381
    refined_segments: 381
    rendered_blocks: 143
    rendered_lines: 381
  performance:
    model_load_seconds: 0.89
    transcription_seconds: 111.774
    prompt_tokens: 29086
    generation_tokens: 6436
    attempt_prompt_tokens: 29086
    attempt_generation_tokens: 6436
    generation_call_count: 10
    prompt_tokens_per_second: 260.222
    generation_tokens_per_second: 57.581
    aligner_load_seconds: 0.231
    alignment_seconds: 19.439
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
    generated_at: "2026-12-26T16:43:12.276115Z"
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
      planned_chunk_count: 10
      final_leaf_chunk_count: 10
      adaptive_split_count: 0
      adaptive_split_algorithm: adaptive-low-energy-bisect-v1
      adaptive_min_leaf_samples: 320000
      adaptive_max_depth: 4
      adaptive_max_split_count: 64
      adaptive_energy_window_samples: 1600
      adaptive_quantization: pcm-s16-round-half-away-v1
      adaptive_tie_break: energy-center-left-v1
      effective_total_token_budget: 40960
      token_budget_scope: adaptive-bisect-per-leaf-v2
    quality:
      source_chunks: 10
      aligned_chunks: 10
      alignment_items: 5490
      sentence_segments: 381
      source_segments: 381
      refined_segments: 381
      rendered_blocks: 143
      rendered_lines: 381
    performance:
      model_load_seconds: 0.89
      transcription_seconds: 111.774
      prompt_tokens: 29086
      generation_tokens: 6436
      attempt_prompt_tokens: 29086
      attempt_generation_tokens: 6436
      generation_call_count: 10
      prompt_tokens_per_second: 260.222
      generation_tokens_per_second: 57.581
      aligner_load_seconds: 0.231
      alignment_seconds: 19.439
  - id: bilibili-subtitles
    selection_status: candidate
    engine: bilibili-subtitles
    model: bilibili-ai-subtitle-zh
    generated_at: "2026-12-26T17:17:02.029377Z"
    artifacts:
      raw: asr/bilibili-subtitles/raw.json
      refined: asr/bilibili-subtitles/refined.json
      transcript: asr/bilibili-subtitles/transcript.zh-CN.md
    options:
      acquisition_method: platform-ai-subtitle
      access_context: authenticated
      language: zh-CN
      role: translation-reference
      version: english_v2
      payload_sha256: "5beccecc40b0c83e554bf57eed2326f626c03d2fc945fa8b4970cb0accc8ed11"
    quality:
      first_start_ms: 1480
      last_end_ms: 2223210
      max_edge_gap_seconds: 30
      rendered_lines: 668
      source_duration_ms: 2224000
      source_segments: 668
local_audio_cache:
  path: .cache/media/svvector/bili-bv1dwsxz6esx-chenxi-wang/source.m4a
  metadata_path: .cache/media/svvector/bili-bv1dwsxz6esx-chenxi-wang/source.metadata.json
  git_ignored: true
  acquired_at: "2026-12-26T16:36:50.860631Z"
  verified_at: "2026-12-26T16:36:50.860631Z"
  size_bytes: 21235251
  duration_ms: 2223381
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  sha256: ee420bd7eca5649324d208a01df435ac54282641a42ca6a6112e261238e43676
last_verified_at: '2026-12-27'
---

# 硅谷坐标XRain Capital创始人王晨曦：前沿模型入局网络安全，竞争格局、龙头护城河与下一个巨头在哪里

> 总结依据完整机器逐字稿撰写，尚未完成人工核听。播放器仅提供从英语翻译的[平台中文译轨](./asr/bilibili-subtitles/transcript.zh-CN.md)，没有独立英文轨。平台译轨已完整导入并保留原始分段，独立于下方按英语原声逐段对齐的中译稿。本机使用 Qwen3-ASR 转写英文，ForcedAligner 对齐时间，Codex Luna 逐段中译。已确认的识别修正见[校正规则](./asr/corrections.json)。

## 单集信息

- [硅谷坐标 SV-Vector](../../) · 2026-12-24 · [B 站正片](https://www.bilibili.com/video/BV1dwSxz6EsX/)
- 曹卿云主持，嘉宾为Rain Capital 创始人、管理合伙人 王晨曦。
- [阅读总结](./summary.zh-CN.md) · [英文逐字稿](./transcript.en.md) · [中文译稿](./transcript.zh-CN.md)

## 内容概览

王晨曦认为，AI 给企业安全带来的新开支会在模型实验室、现有厂商和新公司之间分配，谁能把模型接进客户的日常工作，谁就更有机会拿到预算。

## 章节概览

- [00:04:18] 客户环境与模型定制
- [00:05:26] 从签约客户到经常性收入
- [00:08:32] 既有厂商掌握的客户信息
- [00:12:28] 从银行采购者的角度看供应商
- [00:13:35] 安全市场与软件市场的规模之争
- [00:17:33] 每一百美元预算会流向哪里
- [00:20:25] 分散采购能否转向统一平台
- [00:28:07] 多智能体协作中的责任与记录
- [00:31:05] 临时身份给企业带来的新问题
- [00:36:19] 王晨曦给安全负责人的建议

## 核心议题

- 把一百美元企业安全预算摆上桌，主持人追问模型公司能拿走多少，王晨曦在给出估算后又解释了自己为什么不愿断言双方会平分。
- 从企业采购到多智能体协作，这场对话给出了一条判断产品价值的线索。除了交付结果，客户还需要知道系统做过哪些事。

## 来源核对

发布日期、时长和时间码均按 B 站视频版记录。 已对照[同集音频页面](https://www.xiaoyuzhoufm.com/episode/6b2c8a98b91b5612de44ebac)的节目说明。发布者将本集标为网络安全解读系列的第二期。这里保留系列信息，整档播客的正式期号未核定。节目开场含中文串词，主要访谈为英文。
B 站转载标记为 `no_reprint=0`，仓库不分发原始音视频。

## 待补充

- 核听剪辑断点、厂商和模型名称，复查并购、估值、市场规模及预算估算的口径，逐段校对译文。
