---
schema_version: 1
kind: episode
id: dwarkesh:youtube-5138466b70693138515855
show_id: dwarkesh
episode_key: youtube-5138466b70693138515855
episode_number: null
slug: youtube-5138466b70693138515855-terence-tao
release_type: regular
numbering:
  status: not-in-publisher-feed
  checked_at: '2026-09-23'
  source: https://www.youtube.com/watch?v=Q8Fkpi18QXU
title: Terence Tao – How the world’s top mathematician uses AI
navigation_title: Terence Tao · 数学家的AI工具与协作
catalog_keyword: 数学协作
published_at: '2026-03-21T00:29:48+08:00'
duration_ms: 5024000
language: en
participants:
  - id: terence-tao
    name: Terence Tao
    aliases: []
    role: guest
  - id: dwarkesh-patel
    name: Dwarkesh Patel
    aliases: []
    role: host
sources:
  - platform: youtube
    kind: video
    url: https://www.youtube.com/watch?v=Q8Fkpi18QXU
    title: Terence Tao – How the world’s top mathematician uses AI
    preferred: true
    identifiers:
      video_id: Q8Fkpi18QXU
      channel_id: UCXl4i9dYBrFOabk0xGmbkRA
      playlist_id: PLd7-bHaQwnthaNDpZ32TtYONGVk95-fhF
  - platform: website
    kind: episode
    url: https://www.dwarkesh.com/p/terence-tao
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
    sha256: 5ea7bd2af2e467b762a5d81bedae03db7bcb2efe4fbdecb0f52335f9762262bf
transcript:
  path: transcript.en.md
  acquisition_method: publisher-subtitle
  asr_script: scripts/import_youtube_captions.py
  engine: youtube-subtitles
  model: publisher-subtitles-en
  generated_at: '2026-09-22T16:29:57.256401Z'
  access_context: authenticated
  quality:
    source_segments: 893
    rendered_lines: 893
  translations:
    - language: zh-CN
      path: transcript.zh-CN.md
      source_language: en
      source_path: transcript.en.md
      alignment: segment
      status: machine
      generated_at: '2026-12-07T18:43:48Z'
      source_sha256: 5ea7bd2af2e467b762a5d81bedae03db7bcb2efe4fbdecb0f52335f9762262bf
      sha256: 2fca4d1c717daa2f01f6ba274e5fa594efed032ba56afc82bee415a7d621e158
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

# Terence Tao – How the world’s top mathematician uses AI

> 已从授权登录态的平台字幕生成完整逐字稿，状态为 `machine`。中文总结基于所选完整英语稿；逐段中文译稿由 `antigravity-subagent`（`gemini-4-neon-medium`）生成并包含 `codex-subagent`（`gpt-6-luna`）的 2 段修订，状态为 `machine`，详见[翻译载荷](./translation.zh-CN.json)。

## 单集信息

- 总结：[查看总结](./summary.zh-CN.md)
- 正式逐字稿：[查看英文逐字稿](./transcript.en.md)
- 中文译稿：[查看逐段译稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.youtube.com/watch?v=Q8Fkpi18QXU)

## 待审核

- 回听核对机器字幕中的专有名词、数字和说话人归属。
- 审核总结的观点归属、限制条件和原文定位。
- 逐段核对中文机器译文，特别是术语、否定词与语气。
