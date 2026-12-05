---
schema_version: 1
kind: episode
id: "latetalk:bili-bv1gsgd6senu"
show_id: latetalk
episode_key: bili-bv1gsgd6senu
episode_number: null
slug: bili-bv1gsgd6senu-wang-tao
release_type: special
numbering:
  status: not-in-publisher-feed
  checked_at: 2026-08-07
  source: publisher-rss
  note: "晚点聊官方 RSS 未收录该 LatePost 合作视频，使用规范 BVID 稳定键"
title: "对话深庭纪王弢：人形之外，具身还有另一种答案【晚点LatePost】"
navigation_title: "王弢 · 具身户外陪伴机器人的另一种答案"
catalog_keyword: "深庭纪"
published_at: "2026-07-23T11:49:27+08:00"
duration_ms: 3534200
language: zh-CN
participants:
  - id: guo-haiwei
    name: 郭海惟
    role: host
  - id: wang-tao
    name: 王弢
    role: guest
    profile:
      headline: "深庭纪创始人兼 CEO"
      affiliations:
        - organization: "深庭纪"
          title: "创始人兼 CEO"
          status: current
      checked_at: "2026-08-07"
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1GsgD6sEnU/
    preferred: true
    identifiers:
      bvid: BV1GsgD6sEnU
      aid: "116967226741148"
      cid: "40339705749"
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
    sha256: f0d5171a845e03871649c4f70ff15bddce4bc8e7cfd82f5e446e65a3c987eef0
transcript:
  path: transcript.zh-CN.md
  platform_subtitle_access: no-anonymous-track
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
  generated_at: "2026-08-07T10:35:36.894950Z"
  quality:
    source_chunks: 15
    aligned_chunks: 15
    alignment_items: 17223
    sentence_segments: 504
    refined_segments: 503
    rendered_blocks: 121
    rendered_lines: 503
  performance:
    model_load_seconds: 1.71
    transcription_seconds: 142.614
    prompt_tokens: 46217
    generation_tokens: 11615
    prompt_tokens_per_second: 324.083
    generation_tokens_per_second: 81.447
    aligner_load_seconds: 0.227
    alignment_seconds: 30.911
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
    generated_at: "2026-08-07T10:35:36.894950Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
local_audio_cache:
  path: .cache/media/latetalk/bili-bv1gsgd6senu-wang-tao/source.m4a
  metadata_path: .cache/media/latetalk/bili-bv1gsgd6senu-wang-tao/source.metadata.json
  git_ignored: true
  extractor: BiliBili
  acquired_at: "2026-08-07T09:42:17.640013Z"
  verified_at: "2026-08-07T09:42:17.640013Z"
  codec: aac
  sample_rate_hz: 44100
  channels: 2
  size_bytes: 62935521
  duration_ms: 3534200
  sha256: 453cdee82e07e5c213005528284bcfe06f59c06ecff1d30c2a5fbb5047c728ba
last_verified_at: 2026-08-07
---

# 对话深庭纪王弢：人形之外，具身还有另一种答案【晚点LatePost】

> 本页保留 Bilibili 发布者简介与封面人物标注形成的内容提纲，并已基于完整 Qwen3-ASR 机器逐字稿形成独立总结草稿；逐字稿与总结均未完成人工审核。

## 单集信息

- 收录范围：晚点聊 LateTalk Bilibili 频道合作视频（未进入 LateTalk 官方 RSS，无正式期号）
- 主持人：郭海惟，晚点作者
- 嘉宾：王弢，深庭纪创始人兼 CEO
- Bilibili 发布时间：2026-07-23 11:49:27（UTC+8）
- 来源：[Bilibili 视频](https://www.bilibili.com/video/BV1GsgD6sEnU/)
- 字幕状态：未发现匿名公开字幕轨；平台未要求登录，未使用 cookies 或登录态
- 逐字稿：[Qwen3-ASR 机器初稿](./transcript.zh-CN.md)
- 总结：[基于完整机器稿的总结草稿](./summary.zh-CN.md)
- 当前状态：机器逐字稿与独立总结草稿均已生成，等待人工核听

## 内容概览

发布者简介称，本期回顾王弢从斯坦福、Drive.ai 到小鹏汽车的经历，并讨论其再次创业选择具身户外陪伴机器人的原因，以及“生命感的图灵测试”这一产品目标。

## 章节概览

Bilibili 匿名元数据未提供平台章节；最终总结将以完整正式逐字稿中的实际时间码为准。

## 核心议题

- 从自动驾驶到户外陪伴机器人的创业转向
- 非人形具身产品的场景选择与产品形态
- 陪伴、生命感和机器人交互的设计目标
- 户外环境中的技术与商业落地边界

## 待补充

- [x] 核对 BVID、aid、cid、page、无正式期号状态与参与者
- [x] 检查匿名访问可见的平台字幕轨并记录边界
- [x] 获取公开音轨并完成编码、时长、大小和哈希校验
- [x] 生成 Qwen3-ASR 机器逐字稿及旧版产物哈希链
- [x] 基于完整机器稿形成独立总结草稿
- [ ] 核听关键片段、校对专有名词并核查高影响事实
