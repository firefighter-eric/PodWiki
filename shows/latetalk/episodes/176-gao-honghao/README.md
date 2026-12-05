---
schema_version: 1
kind: episode
id: "latetalk:176"
show_id: latetalk
episode_key: "176"
episode_number: 176
slug: 176-gao-honghao
release_type: regular
numbering:
  status: verified
  checked_at: 2026-08-07
  source: publisher-website
  note: "晚点聊官网与小宇宙均明确标为 176 期"
title: "姚顺雨，来到腾讯 300 天【晚点聊LateTalk】"
navigation_title: "高洪浩 · 腾讯混元 300 天的组织变化"
catalog_keyword: "腾讯混元"
published_at: "2026-08-01T10:46:49+08:00"
duration_ms: 5967083
language: zh-CN
participants:
  - id: cheng-manqi
    name: 程曼祺
    role: host
    aliases:
      - 曼祺
  - id: gao-honghao
    name: 高洪浩
    role: guest
    profile:
      headline: "《晚点 LatePost》主笔"
      affiliations:
        - organization: "晚点 LatePost"
          title: "主笔"
          status: current
      checked_at: "2026-08-07"
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1DDGu6VEzo/
    preferred: true
    identifiers:
      bvid: BV1DDGu6VEzo
      aid: "117017927619892"
      cid: "40489322442"
      page: 1
  - platform: website
    kind: episode
    url: https://podcast.latepost.com/176
    identifiers:
      episode_number: "176"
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
    sha256: f1a27004e97a8c43ba819e7febee6e4f48e7687e0e35ab01908bd4ba1c0a6395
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
  generated_at: "2026-08-07T08:29:58.450932Z"
  quality:
    source_chunks: 25
    aligned_chunks: 25
    alignment_items: 30853
    sentence_segments: 824
    refined_segments: 824
    rendered_blocks: 204
    rendered_lines: 824
  performance:
    model_load_seconds: 2.337
    transcription_seconds: 223.036
    prompt_tokens: 78024
    generation_tokens: 20830
    prompt_tokens_per_second: 349.831
    generation_tokens_per_second: 93.394
    aligner_load_seconds: 0.235
    alignment_seconds: 51.436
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
    generated_at: "2026-08-07T08:29:58.450932Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
local_audio_cache:
  path: .cache/media/latetalk/176-gao-honghao/source.m4a
  metadata_path: .cache/media/latetalk/176-gao-honghao/source.metadata.json
  git_ignored: true
  extractor: BiliBili
  acquired_at: "2026-08-07T08:23:02.867512Z"
  verified_at: "2026-08-07T08:23:02.867512Z"
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 73996808
  duration_ms: 5967083
  sha256: 7082a098c1ecf723343b76e2b53a2cbc54734ac1dd5c870056a0895f469ee9bd
last_verified_at: 2026-08-07
---

# 姚顺雨，来到腾讯 300 天【晚点聊LateTalk】

> 本页保留发布者简介形成的内容提纲，并已基于完整 Qwen3-ASR 机器逐字稿形成独立总结草稿；逐字稿与总结均未完成人工审核。姚顺雨是本期讨论对象，并未参加录制。

## 单集信息

- 节目：晚点聊 LateTalk #176
- 主持人：程曼祺
- 嘉宾：高洪浩，《晚点 LatePost》主笔（身份来自发布者节目页）
- 讨论对象：姚顺雨（未参加本期录制）
- 发布时间：2026-08-01 10:46:49（UTC+8）
- Bilibili 平台时长：01:39:28
- 来源：[Bilibili 视频](https://www.bilibili.com/video/BV1DDGu6VEzo/) · [官方节目页](https://podcast.latepost.com/176)
- 字幕状态：未发现匿名公开字幕轨；平台同时提示字幕查询需要登录，未使用 cookies 或登录态
- 本地 Bilibili 音轨：01:39:27.083（AAC、48 kHz、双声道）
- 逐字稿：[Qwen3-ASR 机器初稿](./transcript.zh-CN.md)
- 总结：[基于完整机器稿的总结草稿](./summary.zh-CN.md)
- 当前状态：机器逐字稿与独立总结草稿均已生成，等待人工核听

## 内容概览

本期不是对姚顺雨的访谈，而是程曼祺与长期跟踪腾讯、字节发展的《晚点 LatePost》主笔高洪浩，围绕姚顺雨加入腾讯后的约 300 天展开讨论。发布者简介把重点放在混元的组织与产品变化、微信 WeLM 与混元的关系，以及算力约束和国内大模型竞争下腾讯是否需要走出“联邦制”。

## 章节概览

Bilibili 匿名元数据未提供平台章节。

## 核心议题

- 姚顺雨加入后混元团队的变化及其组织背景
- 微信 WeLM、腾讯混元与集团内部协作的关系
- 算力约束对模型路线和资源配置的影响
- 大公司“联邦制”与集中协调之间的取舍
- 腾讯在国内大模型竞争中的位置

## 待补充

- [x] 核对 BVID、aid、cid、page、正式期号与参与者
- [x] 确认姚顺雨是讨论对象而非本期嘉宾
- [x] 检查匿名访问可见的平台字幕轨并记录边界
- [x] 获取公开音轨并完成编码、时长、大小和哈希校验
- [x] 生成 Qwen3-ASR 机器逐字稿及旧版产物哈希链
- [x] 基于完整机器稿形成独立总结草稿
- [ ] 核听关键片段、校对专有名词并核查高影响事实
