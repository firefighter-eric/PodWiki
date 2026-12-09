---
schema_version: 1
kind: episode
id: "luoyonghao:027"
show_id: luoyonghao
episode_key: "027"
episode_number: 27
slug: 027-li-xiang
release_type: regular
numbering:
  status: verified
  checked_at: 2026-08-07
  source: publisher-description
  url: https://www.xiaoyuzhoufm.com/episode/6a037114e1eb34a939471baf
title: "【正片】李想×罗永浩！李想的理想：通过 AI 技术，让普通人也过上富豪的生活"
navigation_title: "李想 · AI、具身智能与 L9 Livis"
catalog_keyword: "具身智能"
published_at: "2026-05-13T12:00:00+08:00"
duration_ms: 8544619
language: zh-CN
participants:
  - id: luo-yonghao
    name: 罗永浩
    role: host
  - id: li-xiang
    name: 李想
    role: guest
    profile:
      headline: "理想汽车创始人"
      affiliations:
        - organization: "理想汽车"
          title: "创始人"
          status: current
      checked_at: "2026-08-07"
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1LD5T6pEp4/
    preferred: true
    identifiers:
      bvid: BV1LD5T6pEp4
      aid: "116560580643017"
      cid: "38290523891"
      page: 1
  - platform: xiaoyuzhou
    kind: episode
    url: https://www.xiaoyuzhoufm.com/episode/6a037114e1eb34a939471baf
    preferred: false
    identifiers:
      eid: 6a037114e1eb34a939471baf
      pid: 68981df29e7bcd326eb91d88
      media_id: 68981df29e7bcd326eb91d88/lifY6z4XND4-vT9qQvxv_Pccs7FP.m4a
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
    sha256: 03465d1ba4128e0db446b378d0b5bcf385436b6cc568ceb1fc51945f6d321751
transcript:
  path: transcript.zh-CN.md
  platform_subtitle_access: no-anonymous-public-track
  platform_subtitle_languages: []
  automatic_caption_languages: []
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    language: Chinese
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    max_sentence_characters: 160
  generated_at: "2026-08-06T19:54:39.171769Z"
  quality:
    source_chunks: 36
    aligned_chunks: 36
    alignment_items: 47128
    sentence_segments: 1508
    refined_segments: 1506
    rendered_blocks: 280
    rendered_lines: 1506
  performance:
    model_load_seconds: 1.822
    transcription_seconds: 358.565
    prompt_tokens: 111732
    generation_tokens: 32735
    prompt_tokens_per_second: 311.613
    generation_tokens_per_second: 91.296
    aligner_load_seconds: 0.241
    alignment_seconds: 71.156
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
    options:
      language: Chinese
      temperature: 0.0
      max_tokens_per_chunk: 4096
      chunk_duration_seconds: 240.0
      max_sentence_characters: 160
    generated_at: "2026-08-06T19:54:39.171769Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
    quality:
      source_chunks: 36
      aligned_chunks: 36
      alignment_items: 47128
      sentence_segments: 1508
      refined_segments: 1506
      rendered_blocks: 280
      rendered_lines: 1506
    performance:
      model_load_seconds: 1.822
      transcription_seconds: 358.565
      prompt_tokens: 111732
      generation_tokens: 32735
      prompt_tokens_per_second: 311.613
      generation_tokens_per_second: 91.296
      aligner_load_seconds: 0.241
      alignment_seconds: 71.156
local_audio_cache:
  path: .cache/media/luoyonghao/027-li-xiang/source.m4a
  metadata_path: .cache/media/luoyonghao/027-li-xiang/source.metadata.json
  git_ignored: true
  acquired_at: "2026-08-06T18:51:10.174099Z"
  verified_at: "2026-08-06T18:51:10.174099Z"
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 128591938
  duration_ms: 8544619
  sha256: d6a07248ea92b9303c97592021f980e2a6dabba7ecef2fb8aaed89c817da4393
last_verified_at: 2026-08-07
---

# 李想 × 罗永浩：AI、具身智能与 L9 Livis

## 单集信息

- 节目：罗永浩的十字路口（第 27 期）
- 主持人：罗永浩
- 嘉宾：李想，理想汽车创始人
- 发布时间：2026-05-13 12:00:00（UTC+8）
- 本地音频时长：02:22:24.619（AAC、48 kHz、双声道）
- 来源：[发布者视频](https://www.bilibili.com/video/BV1LD5T6pEp4/)、[官方播客单集页](https://www.xiaoyuzhoufm.com/episode/6a037114e1eb34a939471baf)
- 字幕状态：匿名访问未发现公开字幕轨
- 来源边界：发布者标记禁止转载；音轨仅保存在本地忽略目录
- 本地来源：独立音轨已下载，并通过媒体探测、时长、大小和 SHA-256 校验
- 逐字稿：[Qwen3-ASR 机器初稿](./transcript.zh-CN.md)
- 总结：[基于完整机器稿的结构化总结草稿](./summary.zh-CN.md)
- 处理状态：Qwen3-ASR 逐字稿与结构化总结草稿均已生成

## 内容概览

李想再次做客《罗永浩的十字路口》，介绍理想汽车从汽车公司向 AI 与具身智能公司转型的阶段性进展。对话以新一代旗舰 SUV L9 Livis 为切入口，涉及自研马赫 M100 芯片、全线控底盘和 800V 主动式悬架等产品与工程选择。

节目进一步讨论具身智能、无人驾驶、汽车行业的长期竞争、AI 时代的人才标准和组织调整。发布者把这些技术与经营议题收束到李想的长期愿景：通过 AI 技术降低高端能力与体验的获取门槛。

## 发布者章节概览

- 00:00:00 — 学 AI 是当下最重要的
- 00:17:19 — 聊聊具身智能
- 00:36:27 — 汽车行业终极问题
- 00:47:46 — 关于 AI 的愿景和决心
- 00:53:25 — 关于 L9 Livis
- 01:13:36 — 理想自研芯片
- 01:27:22 — 新的品牌认知
- 01:37:42 — AI 时代顶级人才
- 02:04:45 — 新能源车企出海
- 02:16:25 — 理想未来可能出现的危机

## 核心议题

- 理想汽车向 AI 与具身智能公司的转型
- L9 Livis 的产品定位、底盘、悬架与智能能力
- 马赫 M100 自研芯片与量产车算力
- 无人驾驶与汽车行业的长期竞争逻辑
- AI 时代的人才标准、组织调整与品牌认知
- 新能源车企出海及理想汽车的潜在风险

## 待补充

- [x] 通过发布者描述核实正式期号
- [x] 核对规范来源、BVID、aid、cid 和 page
- [x] 检查匿名访问可见的平台字幕轨
- [x] 获取并验证本地独立音轨及来源 sidecar
- [x] 使用 Qwen3-ASR 与 ForcedAligner 生成机器逐字稿
- [x] 基于完整逐字稿完善结构化总结
- [ ] 校对专有名词、断句和说话人区分
- [ ] 核听关键片段并完成必要事实核查
- [ ] 将逐字稿和总结推进到人工审核状态

## ASR 运行记录

- 当前选中逐字稿：[Qwen3-ASR 版本](./transcript.zh-CN.md)
- 可追溯运行产物：[Qwen3-ASR run](./asr/qwen3-asr/transcript.zh-CN.md)
- 模型：`mlx-community/Qwen3-ASR-1.7B-8bit`
- 对齐器：`mlx-community/Qwen3-ForcedAligner-0.6B-8bit`
