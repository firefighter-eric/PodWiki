---
schema_version: 1
kind: episode
id: "svvector:005"
show_id: svvector
episode_key: "005"
episode_number: 5
slug: 005-yu-rangchen
release_type: regular
numbering:
  status: verified
  checked_at: 2026-08-08
  source: publisher-xiaoyuzhou
  url: https://www.xiaoyuzhoufm.com/episode/69ebf1d71d989496e7729801
  note: "发布者小宇宙单集标题明确标注 EP05"
title: "硅谷坐标对话Terahop于让尘：AI 光互连的超级周期"
navigation_title: "于让尘 · AI 光互连超级周期"
catalog_keyword: "光互连"
published_at: "2026-04-25T07:22:23+08:00"
duration_ms: 2988352
language: zh-CN
participants:
  - id: cao-qingyun
    name: 曹卿云
    role: host
  - id: yu-rangchen
    name: 于让尘
    role: guest
    aliases:
      - Ryan Yu
    profile:
      headline: "TeraHop 营销副总裁、中华光电学会前主席"
      bio: "发布者介绍其拥有北京大学与宾夕法尼亚大学固体物理博士背景。"
      affiliations:
        - organization: "TeraHop"
          title: "营销副总裁"
          status: current
        - organization: "中华光电学会"
          title: "主席"
          status: former
      checked_at: "2026-08-08"
sources:
  - platform: xiaoyuzhou
    kind: episode
    url: https://www.xiaoyuzhoufm.com/episode/69ebf1d71d989496e7729801
    preferred: false
    identifiers:
      eid: 69ebf1d71d989496e7729801
      pid: 69a4b82b27e15c06061cfc2d
      media_id: 69a4b82b27e15c06061cfc2d/lgiznAZGLKP1Ae-_VBRTbR_DiYUj.m4a
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1kVoJBeE9h/
    preferred: true
    identifiers:
      bvid: BV1kVoJBeE9h
      aid: "116462249317401"
      cid: "37799790707"
      page: 1
workflow:
  metadata: verified
  summary: draft
  transcript: machine
summary_basis:
  - publisher-description
  - complete-machine-transcript
summary:
  path: summary.zh-CN.md
  language: zh-CN
  source_transcript:
    path: transcript.zh-CN.md
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: 778cb0ae6cd57b0b11255982f8cbbace5574ae2ddb591ab7c04d1e300dabb8bf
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
  generated_at: "2026-08-08T14:40:10.049260Z"
  quality:
    source_chunks: 13
    aligned_chunks: 13
    alignment_items: 13531
    sentence_segments: 309
    refined_segments: 309
    rendered_blocks: 103
    rendered_lines: 309
  performance:
    model_load_seconds: 1.866
    transcription_seconds: 98.218
    prompt_tokens: 39084
    generation_tokens: 9273
    prompt_tokens_per_second: 397.947
    generation_tokens_per_second: 94.416
    aligner_load_seconds: 0.221
    alignment_seconds: 19.442
  translations: []
asr_artifacts:
  raw:
    path: asr/qwen3-asr/raw.json
    git_ignored: false
    format: podwiki-raw-asr-json-v1
    sha256: 32bde59a496d9479ad45bfdb3eecbdb4d7acb8a5d76a481790790410d6fbbd5f
  aligned:
    path: asr/qwen3-asr/aligned.json.gz
    git_ignored: false
    format: podwiki-aligned-asr-json-v1
    sha256: 5ffdf82dbc736a94c6a5673476e7fb7894abec8017adbd01dbed22fb28cf9dfe
  refined:
    path: asr/qwen3-asr/refined.json
    git_ignored: false
    format: podwiki-refined-asr-json-v1
    sha256: f0472f0ff60938423080f9a4998ce23033eaa13178d2952547a697885f425c76
  transcript:
    path: asr/qwen3-asr/transcript.zh-CN.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
    sha256: 778cb0ae6cd57b0b11255982f8cbbace5574ae2ddb591ab7c04d1e300dabb8bf
  renderer: scripts/render_asr_transcript.py
asr_runs:
  - id: qwen3-asr-1.7b-8bit
    selection_status: selected
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
    generated_at: "2026-08-08T14:40:10.049260Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
local_audio_cache:
  path: .cache/media/svvector/005-yu-rangchen/source.m4a
  metadata_path: .cache/media/svvector/005-yu-rangchen/source.metadata.json
  git_ignored: true
  acquired_at: "2026-08-08T14:17:51.651746Z"
  verified_at: "2026-08-08T14:17:51.651746Z"
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 46266254
  duration_ms: 2988352
  sha256: 64750dccccbdade68d7183e3a181055486a87b88fb248455d03b99b592f8e79e
last_verified_at: 2026-08-08
---

# 硅谷坐标对话Terahop于让尘：AI 光互连的超级周期

> 本页保留 Bilibili 与发布者小宇宙单集页形成的来源概览，并已基于完整 Qwen3-ASR 机器逐字稿形成独立总结草稿。逐字稿与总结均未完成人工核听；技术缩写、产业数字和公司案例也尚未独立核查。

## 单集信息

- 节目：硅谷坐标 SV-Vector EP05
- 主持人：曹卿云
- 嘉宾：于让尘（Ryan Yu），发布者介绍为 TeraHop 营销副总裁、中华光电学会前主席，拥有北大与宾大固体物理博士背景
- 发布时间：2026-04-25 07:22:23（UTC+8）
- Bilibili 来源元数据时长：00:49:48.352
- 本地 Bilibili 音轨：00:49:48.352（AAC、48 kHz、双声道）
- 来源：[Bilibili 视频](https://www.bilibili.com/video/BV1kVoJBeE9h/)、[发布者小宇宙单集页](https://www.xiaoyuzhoufm.com/episode/69ebf1d71d989496e7729801)
- 编号状态：发布者小宇宙单集标题明确标注 `EP05`，因此核实 `episode_number: 5`，稳定 `episode_key` 保留为带前导零的 `"005"`
- 字幕状态：匿名访问未发现独立公开字幕轨；平台字幕元数据提示字幕能力需要登录，但这不能证明登录后一定存在字幕，处理过程未使用 cookies 或登录态
- 来源权利提示：Bilibili 公开元数据记录 `rights.no_reprint=1`；本页仅记录来源与研究材料，不转载原媒体。`download=1` 只是平台元数据字段，不视为项目取得转载或其他额外授权
- 本地来源：音轨已获取，并通过独立 ffprobe、文件大小和 SHA-256 校验
- 逐字稿：[Qwen3-ASR 机器初稿](./transcript.zh-CN.md)
- 总结：[基于完整机器稿的总结草稿](./summary.zh-CN.md)
- 处理状态：来源与音轨已核验；机器逐字稿为 `machine`，独立总结为 `draft`，均等待人工复核

## 内容概览

发布者简介称，过去三年多 AI 算力增长显著快于光连接总带宽，基础设施瓶颈正在从单纯的计算能力延伸到互连。本期由主持人曹卿云与于让尘讨论 AI 数据中心中的光互连技术、产业演进与供应链机会。

简介把讨论分为 Scale Up、Scale Out 和 Scale Across 三类互连场景，并比较可插拔、NPO 与 CPO 等技术路线。后续议题包括 12.8T 带宽、NVIDIA 对 Lumentum 与 Coherent 的产业投资信号、OCS 光交换，以及硅光、薄膜铌酸锂和 EML 激光器等技术方向。现已另行提供基于完整机器稿的总结；涉及增长倍数、投资金额和产业规模的数字仍按节目口述记录，尚未独立核查。

## 章节概览

> 以下时间码和标题来自 Bilibili 发布者简介。

- 00:00 — AI 时代的互连墙
- 03:05 — 光互连在 AI 算力中的不可替代性：脑灰质与脑白质
- 05:48 — AI 算力集群互连的 Scale Up / Out / Across
- 11:19 — 光进铜退的经济账
- 14:09 — 可插拔 / NPO / CPO 三条技术路线深度拆解
- 15:25 — 硅谷大厂的技术选择：谷歌、Meta、亚马逊、英伟达的路线差异
- 20:58 — 光方案的技术演进路线
- 26:10 — 12.8T 的带宽飞跃
- 27:26 — 英伟达 40 亿美金战投 Lumentum 与 Coherent 的产业信号
- 30:36 — OFC 多元协议与开放生态
- 34:55 — OCS 光交换与电交换：谷歌 10 年布局与行业机会
- 42:15 — 光模块厂商的未来布局
- 43:36 — 实现 400G per lane 的重要技术路线：硅光 / 薄膜铌酸锂 / EML 激光器
- 45:15 — 价值链重塑与发展瓶颈
- 48:44 — 光互连未来 5–10 年展望

## 核心议题

- AI 算力增长与数据中心互连带宽之间的结构性差距
- Scale Up、Scale Out 和 Scale Across 的场景与技术要求
- 可插拔、NPO、CPO 与 OCS 等光互连路线的取舍
- 云厂商和芯片公司的技术选择及供应链信号
- 硅光、薄膜铌酸锂、EML 激光器与高速光模块演进
- 光互连价值链的增长空间与现实瓶颈

## 待补充

- [x] 核对 Bilibili 视频的规范 URL、BVID、aid、cid 和 page
- [x] 通过发布者小宇宙单集标题核实 `EP05`
- [x] 检查匿名访问可见的平台字幕轨
- [x] 获取并独立验证本地音轨、来源 sidecar、大小和 SHA-256
- [x] 记录发布者 `rights.no_reprint=1` 的来源权利提示
- [x] 使用 Qwen3-ASR 与 ForcedAligner 生成机器逐字稿及旧版产物哈希链
- [ ] 校对主持人、嘉宾、专有名词、数字和断句
- [x] 基于完整机器逐字稿生成总结草稿
- [ ] 核听关键片段并完成必要事实核查
