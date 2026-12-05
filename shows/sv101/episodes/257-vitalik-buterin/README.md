---
schema_version: 1
kind: episode
id: sv101:257
show_id: sv101
episode_key: '257'
episode_number: 257
slug: 257-vitalik-buterin
release_type: regular
numbering:
  status: verified
  checked_at: '2026-12-04'
  source: https://sv101.fireside.fm/271
title: 对话Vitalik：AI安全背后的哲学思想，有效利他主义如何影响硅谷？【硅谷101播客】
navigation_title: Vitalik Buterin、Afra · AI 安全与有效利他主义
catalog_keyword: 有效利他
published_at: '2026-10-29T08:00:00+08:00'
duration_ms: 6760043
language: zh-CN
participants:
  - id: vitalik-buterin
    name: Vitalik Buterin
    aliases:
      - Vitalik
    role: guest
    profile:
      headline: 以太坊联合创始人
      affiliations:
        - organization: 以太坊
          title: 联合创始人
          status: current
      checked_at: '2026-12-04'
  - id: afra
    name: Afra
    aliases: []
    role: guest
    profile:
      headline: 科技记者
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
    url: https://www.bilibili.com/video/BV1dsso6UEiV/
    preferred: true
    title: 对话Vitalik：AI安全背后的哲学思想，有效利他主义如何影响硅谷？【硅谷101播客】
    identifiers:
      bvid: BV1dsso6UEiV
      aid: '117521176860560'
      cid: '43137501164'
      page: 1
  - platform: website
    kind: episode
    url: https://sv101.fireside.fm/271
    preferred: false
    title: E257｜对话Vitalik：AI安全背后的哲学思想，有效利他主义如何影响硅谷？
    identifiers:
      feed_url: https://feeds.fireside.fm/sv101/rss
      guid: 7a1e61d3-f02c-498b-ac84-cf68f59b4ca9
workflow:
  metadata: verified
  summary: draft
  transcript: machine
summary_basis:
  - complete-machine-transcript
local_audio_cache:
  path: .cache/media/sv101/257-vitalik-buterin/source.m4a
  metadata_path: .cache/media/sv101/257-vitalik-buterin/source.metadata.json
  git_ignored: true
  acquired_at: '2026-12-04T15:44:33.512002Z'
  verified_at: '2026-12-04T15:44:33.512002Z'
  codec: aac
  sample_rate_hz: 48000
  channels: 2
  size_bytes: 110481814
  duration_ms: 6760043
  sha256: b3860e86d28e50d0b834ef7bd478ae18749d93149c6982aef79a530e499a5ecf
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
    planned_chunk_count: 29
    final_leaf_chunk_count: 29
    adaptive_split_count: 0
    adaptive_split_algorithm: adaptive-low-energy-bisect-v1
    adaptive_min_leaf_samples: 320000
    adaptive_max_depth: 4
    adaptive_max_split_count: 64
    adaptive_energy_window_samples: 1600
    adaptive_quantization: pcm-s16-round-half-away-v1
    adaptive_tie_break: energy-center-left-v1
    effective_total_token_budget: 118784
    token_budget_scope: adaptive-bisect-per-leaf-v2
    max_sentence_characters: 160
  generated_at: '2026-12-04T15:51:17.676248Z'
  quality:
    source_chunks: 0
    aligned_chunks: 29
    alignment_items: 0
    sentence_segments: 778
    source_segments: 778
    refined_segments: 778
    rendered_blocks: 230
    rendered_lines: 778
  performance:
    model_load_seconds: 0.241
    transcription_seconds: 218.391
    prompt_tokens: 88407
    generation_tokens: 19803
    attempt_prompt_tokens: 88407
    attempt_generation_tokens: 19803
    generation_call_count: 29
    prompt_tokens_per_second: 404.811
    generation_tokens_per_second: 90.677
    aligner_load_seconds: 0.239
    alignment_seconds: 36.693
  access_context: anonymous
asr_artifacts:
  raw:
    path: asr/qwen3-asr/raw.json
    git_ignored: false
    format: podwiki-qwen3-asr-raw-v1
    sha256: 3e2935a1b580a247401dada49d571de8203956883aad1970d53289d44ce9018b
  aligned:
    path: asr/qwen3-asr/aligned.json.gz
    git_ignored: false
    format: podwiki-qwen3-asr-aligned-v1
    sha256: 2d9c2adb6f661f144626212cf03dd82d902bfbe3f23eb184cef10396aa892e36
  refined:
    path: asr/qwen3-asr/refined.json
    git_ignored: false
    format: podwiki-asr-refined-v1
    sha256: 24b699b9a805d4f282e5f20c490b6039381fe1bacbb6929ef772c77805df55fe
  transcript:
    path: asr/qwen3-asr/transcript.zh-CN.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
    sha256: b4f169088c57536075ba13457562b4799cc9adcff9a588bf12f76ed4894a71fa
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
    generated_at: '2026-12-04T15:51:17.676248Z'
summary:
  path: summary.zh-CN.md
  language: zh-CN
  source_transcript:
    path: transcript.zh-CN.md
    engine: mlx-audio
    model: mlx-community/Qwen3-ASR-1.7B-8bit
    selection_status: selected
    sha256: b4f169088c57536075ba13457562b4799cc9adcff9a588bf12f76ed4894a71fa
---

# 对话Vitalik：AI安全背后的哲学思想，有效利他主义如何影响硅谷？【硅谷101播客】

> 逐字稿由本地 Apple Silicon MLX `Qwen3-ASR-1.7B-8bit` + `Qwen3-ForcedAligner-0.6B-8bit` 生成，保持 `machine` 状态；全文总结基于完整机器逐字稿生成，保持 `draft` 状态。两者均待人工审核。

## 单集信息

- 总结：[查看全文总结](./summary.zh-CN.md)
- 逐字稿：[查看中文逐字稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.bilibili.com/video/BV1dsso6UEiV/)

## 待审核

- 待人工核听、专有名词与数字校对、说话人归属和高影响事实核查。
