---
schema_version: 1
kind: episode
id: "zhangxiaojun:111"
show_id: zhangxiaojun
episode_key: "111"
episode_number: 111
slug: 111-li-yifan
release_type: regular
numbering:
  status: verified
  checked_at: 2026-08-09
  source: publisher-rss
  url: https://www.xiaoyuzhoufm.com/episode/6894bd22638b0158797c2fc5
title: "对话禾赛李一帆：你仔细想行业的机会来自哪？是国家、民族的机会"
navigation_title: "李一帆 · 激光雷达创业十一年"
catalog_keyword: "激光雷达"
published_at: "2025-08-08T18:43:29+08:00"
duration_ms: 11163413
language: zh-CN
participants:
  - id: zhang-xiaojun
    name: 张小珺
    role: host
  - id: li-yifan
    name: 李一帆
    role: guest
sources:
  - platform: xiaoyuzhou
    kind: episode
    title: "111. 李一帆口述激光雷达11年创业史：你仔细想行业的机会来自哪？是国家、民族的机会"
    url: https://www.xiaoyuzhoufm.com/episode/6894bd22638b0158797c2fc5
    preferred: false
    identifiers:
      eid: 6894bd22638b0158797c2fc5
      pid: 626b46ea9cbbf0451cf5a962
      media_id: 626b46ea9cbbf0451cf5a962/lsY_eB_blWIDr4_1n5aV4zDgB5mL.m4a
      feed_url: https://feed.xyzfm.space/dk4yh3pkpjp3
      guid: 6894bd22638b0158797c2fc5
  - platform: bilibili
    kind: video
    title: "对话禾赛李一帆：你仔细想行业的机会来自哪？是国家、民族的机会"
    url: https://www.bilibili.com/video/BV1vMtUzJEC7/
    preferred: true
    identifiers:
      bvid: BV1vMtUzJEC7
      aid: "114992632368942"
      cid: "31611423763"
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
    sha256: 2a49959489582ee0322e933ac156c87b6afa4997241f58bc29014cea21d5f6fd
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
    temperature: 0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240
    planned_chunk_count: 47
    final_leaf_chunk_count: 47
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 192512
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: "2026-08-09T21:55:12.302505Z"
  quality:
    source_chunks: 47
    aligned_chunks: 47
    alignment_items: 56394
    sentence_segments: 1729
    refined_segments: 1727
    rendered_blocks: 379
    rendered_lines: 1727
  performance:
    model_load_seconds: 0.183
    transcription_seconds: 539.115
    prompt_tokens: 145973
    generation_tokens: 38692
    attempt_prompt_tokens: 145973
    attempt_generation_tokens: 38692
    generation_call_count: 47
    prompt_tokens_per_second: 270.764
    generation_tokens_per_second: 71.769
    aligner_load_seconds: 0.174
    alignment_seconds: 79.239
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
    generated_at: "2026-08-09T21:55:12.302505Z"
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
local_audio_cache:
  path: .cache/media/zhangxiaojun/111-li-yifan/source.m4a
  metadata_path: .cache/media/zhangxiaojun/111-li-yifan/source.metadata.json
  git_ignored: true
  acquired_at: "2026-08-09T12:33:49.892361Z"
  verified_at: "2026-08-09T12:33:49.892361Z"
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 187768427
  duration_ms: 11163413
  sha256: 7a4119c866fe3ea0930f9ff7a44f9076ef5f6cda36b3c55f265bc2fa060b0a9e
last_verified_at: 2026-08-09
---

# 对话禾赛李一帆：你仔细想行业的机会来自哪？是国家、民族的机会

> 本页保留发布者简介与章节形成的概览，并已基于完整 Qwen3-ASR 机器逐字稿形成独立总结草稿；逐字稿与总结均未完成人工审核。

## 单集信息

- 节目：张小珺商业访谈录 #111
- 主持人：张小珺
- 嘉宾：李一帆
- Bilibili 发布时间：2025-08-08 18:43:29（UTC+8）
- Bilibili 视频时长：03:06:03；官方 RSS 音频时长：03:08:32
- RSS 正式标题：李一帆口述激光雷达 11 年创业史：你仔细想行业的机会来自哪？是国家、民族的机会
- 来源：[发布者 RSS 单集页](https://www.xiaoyuzhoufm.com/episode/6894bd22638b0158797c2fc5)、[Bilibili 视频](https://www.bilibili.com/video/BV1vMtUzJEC7/)
- 来源状态：公开单 P；匿名状态未发现公开字幕轨，平台返回 `need_login: false` 与空 tracks；未登录且未绕过访问控制；规范本地音频及 media sidecar 已完成身份、大小、时长与 SHA-256 核验
- 完整性核验：冻结 manifest 将发布者 Bilibili 上传映射到 RSS 第 111 期；发布者简介称本集为“3 小时访谈”和“11 年创业口述史”，并列出从技术课到“最后的快问快答”的贯穿式章节。本地所选音轨从快问快答、技术课和正式访谈连续覆盖至尾声快答和文化输出讨论。Bilibili 与 RSS 记录时长相差约 148.587 秒，上述证据支持将其视为完整官方视频播客版，而非片段或高光版。本集没有专用跨平台声学抽样证据；该映射不证明两版逐句相同，也不据此推断具体内容差异
- 本地音频：AAC、48 kHz、双声道、187,768,427 字节
- 正式期号：发布者 RSS 标题明确标注 `111.`，GUID 为 `6894bd22638b0158797c2fc5`
- 逐字稿：[Qwen3-ASR 机器初稿](./transcript.zh-CN.md)
- 总结：[基于完整机器稿的总结草稿](./summary.zh-CN.md)
- 当前状态：机器逐字稿与独立总结草稿均已生成，等待人工核听

## 内容概览

禾赛联合创始人、CEO 李一帆口述公司从天然气和粉尘检测试错，转向激光雷达，再从无人车小量市场进入量产车与机器人的十一年路径，并讨论芯片化、安全件、创始人治理、硬科技马拉松和中国企业全球化。

## 核心议题

- 激光雷达原理、ASIC 芯片化和设计降本
- 从低质量营收到找到产品市场匹配
- 三位创始人的股权、分工和信息决策
- RoboTaxi、量产车、安全件和纯视觉辩论
- 硬科技长期竞争、全球化、品牌与文化输出

## 待补充

- [x] 通过发布者 RSS 标题、GUID、enclosure 与时长核对正式第 111 期
- [x] 核对 Bilibili BVID、aid、cid、page 与发布者账号
- [x] 检查匿名访问可见的平台字幕轨，且未绕过登录控制
- [x] 获取公开音轨并完成编码、时长、大小和哈希核验
- [x] 生成完整 Qwen3-ASR 机器逐字稿及 adaptive v2 产物哈希链
- [x] 基于完整机器稿形成独立总结草稿
- [ ] 核听专有名词、多人衔接与识别错误，并核查激光雷达性能与安全、融资收入、客户与投资、专利诉讼、行业排名、国际政策与其他高影响事实
