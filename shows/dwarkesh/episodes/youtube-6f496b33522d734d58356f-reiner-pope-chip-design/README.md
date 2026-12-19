---
schema_version: 1
kind: episode
id: dwarkesh:youtube-6f496b33522d734d58356f
show_id: dwarkesh
episode_key: youtube-6f496b33522d734d58356f
episode_number: null
slug: youtube-6f496b33522d734d58356f-reiner-pope-chip-design
release_type: regular
numbering:
  status: not-in-publisher-feed
  checked_at: '2026-09-23'
  source: https://www.youtube.com/watch?v=oIk3R-sMX5o
title: Chip design from the bottom up – Reiner Pope
navigation_title: Reiner Pope · 从晶体管到AI芯片
catalog_keyword: 芯片设计
published_at: '2026-05-23T00:11:28+08:00'
duration_ms: 4819000
language: en
participants:
  - id: reiner-pope
    name: Reiner Pope
    aliases: []
    role: guest
  - id: dwarkesh-patel
    name: Dwarkesh Patel
    aliases: []
    role: host
sources:
  - platform: youtube
    kind: video
    url: https://www.youtube.com/watch?v=oIk3R-sMX5o
    title: Chip design from the bottom up – Reiner Pope
    preferred: true
    identifiers:
      video_id: oIk3R-sMX5o
      channel_id: UCXl4i9dYBrFOabk0xGmbkRA
      playlist_id: PLd7-bHaQwnthaNDpZ32TtYONGVk95-fhF
  - platform: website
    kind: episode
    url: https://www.dwarkesh.com/p/reiner-pope-2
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
    sha256: 4ad8be7dae66d7941b66f58f06a7938a8a8a7708d3ccd79c0865db81276c5891
transcript:
  path: transcript.en.md
  acquisition_method: publisher-subtitle
  asr_script: scripts/import_youtube_captions.py
  engine: youtube-subtitles
  model: publisher-subtitles-en
  generated_at: '2026-09-22T16:22:13.087885Z'
  access_context: authenticated
  quality:
    source_segments: 756
    rendered_lines: 756
  translations:
    - language: zh-CN
      path: transcript.zh-CN.md
      source_language: en
      source_path: transcript.en.md
      alignment: segment
      status: machine
      generated_at: '2026-12-07T18:48:21Z'
      source_sha256: 4ad8be7dae66d7941b66f58f06a7938a8a8a7708d3ccd79c0865db81276c5891
      sha256: 3df34bda3dd0a09cd020bcbb869f1ed6c8e1e850d50c9036e5542ceec7f46fc4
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

# Chip design from the bottom up – Reiner Pope

> 已从授权登录态的平台字幕生成完整逐字稿，状态为 `machine`。中文总结基于所选完整英语稿；逐段中文译稿由 `antigravity-subagent`（`gemini-4-neon-medium`）生成并包含 `codex-subagent`（`gpt-6-luna`）的 3 段修订，状态为 `machine`，详见[翻译载荷](./translation.zh-CN.json)。

## 单集信息

- 总结：[查看总结](./summary.zh-CN.md)
- 正式逐字稿：[查看英文逐字稿](./transcript.en.md)
- 中文译稿：[查看逐段译稿](./transcript.zh-CN.md)
- 原始节目：[发布者完整单集](https://www.youtube.com/watch?v=oIk3R-sMX5o)

## 待审核

- 回听核对机器字幕中的专有名词、数字和说话人归属。
- 审核总结的观点归属、限制条件和原文定位。
- 逐段核对中文机器译文，特别是术语、否定词与语气。
