---
schema_version: 1
kind: episode
id: dwarkesh:youtube-6d44475f48783342535545
show_id: dwarkesh
episode_key: youtube-6d44475f48783342535545
episode_number: null
slug: youtube-6d44475f48783342535545-dylan-patel-compute
release_type: regular
numbering:
  status: not-in-publisher-feed
  checked_at: '2026-09-23'
  source: https://www.youtube.com/watch?v=mDG_Hx3BSUE
title: Dylan Patel — The single biggest bottleneck to scaling AI compute
navigation_title: Dylan Patel · AI算力扩张的瓶颈
catalog_keyword: 算力瓶颈
published_at: '2026-03-14T00:26:57+08:00'
duration_ms: 9044000
language: en
participants:
  - id: dylan-patel
    name: Dylan Patel
    aliases: []
    role: guest
  - id: dwarkesh-patel
    name: Dwarkesh Patel
    aliases: []
    role: host
sources:
  - platform: youtube
    kind: video
    url: https://www.youtube.com/watch?v=mDG_Hx3BSUE
    title: Dylan Patel — The single biggest bottleneck to scaling AI compute
    preferred: true
    identifiers:
      video_id: mDG_Hx3BSUE
      channel_id: UCXl4i9dYBrFOabk0xGmbkRA
      playlist_id: PLd7-bHaQwnthaNDpZ32TtYONGVk95-fhF
  - platform: website
    kind: episode
    url: https://www.dwarkesh.com/p/dylan-patel
    preferred: false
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
    engine: youtube-subtitles
    model: publisher-subtitles-en
    selection_status: selected
    sha256: 436077c2f4249b558e17fc1f823e59c92e60fc459e2e133ec7bdd61ce4debacd
transcript:
  path: transcript.en.md
  acquisition_method: publisher-subtitle
  asr_script: scripts/import_youtube_captions.py
  engine: youtube-subtitles
  model: publisher-subtitles-en
  generated_at: '2026-09-22T16:31:07.141218Z'
  access_context: authenticated
  quality:
    source_segments: 1706
    rendered_lines: 1706
  translations:
    - language: zh-CN
      path: transcript.zh-CN.md
      source_language: en
      source_path: transcript.en.md
      alignment: segment
      status: machine
      generated_at: '2026-12-07T18:48:31Z'
      source_sha256: 436077c2f4249b558e17fc1f823e59c92e60fc459e2e133ec7bdd61ce4debacd
      sha256: 5c8f76050445cf2c97e357c960bfe15893079ee77c215b2f8e7f29fe532c2323
      engine: antigravity-subagent
      model: gemini-4-neon-medium
asr_artifacts:
  raw:
    path: asr/youtube-subtitles/raw.json
    git_ignored: false
    format: podwiki-youtube-subtitle-raw
  refined:
    path: asr/youtube-subtitles/refined.json
    git_ignored: false
    format: podwiki-youtube-subtitle-refined
  transcript:
    path: asr/youtube-subtitles/transcript.en.md
    git_ignored: false
    format: podwiki-transcript-markdown-v1
  renderer: scripts/import_youtube_captions.py
asr_runs:
  - id: youtube-subtitles
    selection_status: selected
    engine: youtube-subtitles
    model: publisher-subtitles-en
    artifacts:
      raw: asr/youtube-subtitles/raw.json
      refined: asr/youtube-subtitles/refined.json
      transcript: asr/youtube-subtitles/transcript.en.md
local_audio_cache: null
last_verified_at: '2026-09-23'
---

# Dylan Patel — The single biggest bottleneck to scaling AI compute

> 英文正式稿来自已授权访问的完整发布者字幕，状态为 `machine`；总结依据该完整英文稿，状态为 `draft`。逐段中文译稿由 `antigravity-subagent`（`gemini-4-neon-medium`）生成并包含 `codex-subagent`（`gpt-6-luna`）的 91 段修订，状态为 `machine`，待人工审核。来源、修订与生成时间保存在[翻译载荷](./translation.zh-CN.json)。

## 单集信息

- 总结：[查看总结](./summary.zh-CN.md)
- 正式逐字稿：[查看英文逐字稿](./transcript.en.md)
- 中文译稿：[查看逐段译稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.youtube.com/watch?v=mDG_Hx3BSUE)

## 待审核

- 回听核对字幕中的专有名词、数字和说话人归属。
- 审核总结的观点归属、限制条件和原文定位。
- 逐段核对中文机器译文，特别是术语、否定词、跨字幕句子和语气。
