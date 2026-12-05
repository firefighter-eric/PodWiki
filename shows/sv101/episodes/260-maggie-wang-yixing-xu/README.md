---
schema_version: 1
kind: episode
id: sv101:260
show_id: sv101
episode_key: '260'
episode_number: 260
slug: 260-maggie-wang-yixing-xu
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-04'
  source: https://sv101.fireside.fm/274
title: 黄仁勋归来之际，深聊英伟达、CoreWeave和算力信用市场【硅谷101播客】
navigation_title: 徐熠兴、Maggie Wang · 英伟达与算力信用市场
catalog_keyword: 算力信用
published_at: '2026-11-25T10:30:00+08:00'
duration_ms: 5205056
language: zh-CN
participants:
  - id: yixing-xu
    name: 徐熠兴
    aliases:
      - Dr. Yixing Xu
    role: guest
    profile:
      headline: 前微软数据中心规划与能源战略专家
      affiliations:
        - organization: 微软
          title: 数据中心规划与能源战略专家
          status: former
      checked_at: '2026-12-04'
  - id: maggie-wang
    name: Maggie Wang
    aliases: []
    role: guest
    profile:
      headline: Anoris Capital 创始人及 CEO、前花旗全球结构性信贷与私募信贷研究主管
      affiliations:
        - organization: Anoris Capital
          title: 创始人及 CEO
          status: current
        - organization: 花旗
          title: 全球结构性信贷与私募信贷研究主管
          status: former
      checked_at: '2026-12-04'
  - id: yiwen
    name: Yiwen
    aliases: []
    role: host
  - id: hongjun
    name: 泓君
    aliases: []
    role: host
sources:
  - platform: bilibili
    kind: video
    url: https://www.bilibili.com/video/BV1H7yzzgEcZ/
    preferred: true
    title: 黄仁勋归来之际，深聊英伟达、CoreWeave和算力信用市场【硅谷101播客】
    identifiers:
      bvid: BV1H7yzzgEcZ
      aid: '117674654898013'
      cid: '43900668566'
      page: 1
  - platform: website
    kind: episode
    url: https://sv101.fireside.fm/274
    preferred: false
    title: E260｜黄仁勋归来之际，深聊英伟达、CoreWeave和算力信用市场
    identifiers:
      feed_url: https://feeds.fireside.fm/sv101/rss
      guid: 34b5fd41-4431-485c-98e6-c8a7008b2d62
workflow:
  metadata: verified
  summary: draft
  transcript: machine
summary_basis:
  - complete-machine-transcript
local_audio_cache:
  path: .cache/media/sv101/260-maggie-wang-yixing-xu/source.m4a
  metadata_path: .cache/media/sv101/260-maggie-wang-yixing-xu/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-04T15:44:09.608101Z'
  verified_at: '2026-12-04T15:44:09.608101Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 89245422
  duration_ms: 5205056
  sha256: 2a9ad220d0f95700e76bb5c6d8ac8255f2977d2f91357def5e2acbd9bc3b745c
last_verified_at: '2026-12-04'
transcript:
  path: transcript.zh-CN.md
  translations: []
  acquisition_method: audio-asr
  asr_script: scripts/transcribe_qwen3_asr.py
  engine: mlx-audio
  model: mlx-community/Qwen3-ASR-1.7B-8bit
  aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
  options:
    temperature: 0.0
    max_tokens_per_chunk: 4096
    chunk_duration_seconds: 240.0
    planned_chunk_count: 22
    final_leaf_chunk_count: 22
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 90112
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-04T16:01:06.875278Z'
  quality:
    source_chunks: 0
    aligned_chunks: 22
    alignment_items: 0
    sentence_segments: 662
    source_segments: 662
    refined_segments: 662
    rendered_blocks: 178
    rendered_lines: 662
  performance:
    model_load_seconds: 0.183
    transcription_seconds: 183.271
    prompt_tokens: 68064
    generation_tokens: 17109
    attempt_prompt_tokens: 68064
    attempt_generation_tokens: 17109
    generation_call_count: 22
    prompt_tokens_per_second: 371.385
    generation_tokens_per_second: 93.354
    aligner_load_seconds: 0.217
    alignment_seconds: 27.345
  access_context: anonymous
asr_artifacts:
  raw:
    path: asr/qwen3-asr/raw.json
    git_ignored: false
    format: podwiki-qwen3-asr-raw-v1
    sha256: 6d6346e63c993c719d16c36b526d771cecef3e87785d5a88d42b521cd01162db
  aligned:
    path: asr/qwen3-asr/aligned.json.gz
    git_ignored: false
    format: podwiki-qwen3-asr-aligned-v1
    sha256: 3d9c5ba354fec492d17736a8ede57d379c6be2c1e2067ee0b42c064d9579a377
  refined:
    path: asr/qwen3-asr/refined.json
    git_ignored: false
    format: podwiki-asr-refined-v1
    sha256: 8f9ff9e256e684567f9190608e3f9298a80dfd384a5e8db386126bb88bba76bc
  transcript:
    path: asr/qwen3-asr/transcript.zh-CN.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
    sha256: f340e2fa4d227fc11ed23375d15aa045d1a220317cecf5c7435b01a453df91bc
  renderer: scripts/render_asr_transcript.py
asr_runs:
  - id: qwen3-asr
    selection_status: selected
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    aligner: mlx-community/Qwen3-ForcedAligner-0.6B-8bit
    artifacts:
      raw: asr/qwen3-asr/raw.json
      aligned: asr/qwen3-asr/aligned.json.gz
      refined: asr/qwen3-asr/refined.json
      transcript: asr/qwen3-asr/transcript.zh-CN.md
    generated_at: '2026-12-04T16:01:06.875278Z'
summary:
  path: summary.zh-CN.md
  language: zh-CN
  source_transcript:
    path: transcript.zh-CN.md
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: f340e2fa4d227fc11ed23375d15aa045d1a220317cecf5c7435b01a453df91bc
---

# 黄仁勋归来之际，深聊英伟达、CoreWeave和算力信用市场【硅谷101播客】

> 逐字稿由本地 Apple Silicon MLX `Qwen3-ASR-1.7B-8bit` + `Qwen3-ForcedAligner-0.6B-8bit` 生成，保持 `machine` 状态；全文总结基于完整机器逐字稿生成，保持 `draft` 状态。两者均待人工审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1H7yzzgEcZ/)

## 待审核

- 待人工核听、专有名词与数字校对、说话人归属和高影响事实核查。
