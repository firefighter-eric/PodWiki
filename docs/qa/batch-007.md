# PodWiki AI 质检报告 — Batch 007（第 31–35 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为 `dwarkesh` 双语单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 31 | `dwarkesh:youtube-73524b4247564656594177` | [youtube-73524b4247564656594177-david-reich](../../shows/dwarkesh/episodes/youtube-73524b4247564656594177-david-reich/summary.zh-CN.md) | 7 H2 / 106 ts / 0 缺失；1513 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `gemini-4-neon-medium` + `gpt-6-luna` 10 段修订；记录 `data` 未译与 `[15]` 多余省略号 |
| 32 | `dwarkesh:youtube-786d6b53663549532d7a77` | [youtube-786d6b53663549532d7a77-reiner-pope-training-serving](../../shows/dwarkesh/episodes/youtube-786d6b53663549532d7a77-reiner-pope-training-serving/summary.zh-CN.md) | 7 H2 / 106 ts / 0 缺失；2191 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `codex-subagent`（`gpt-6-luna`）；统一 `白板`→`黑板` |
| 33 | `dwarkesh:youtube-487262713636587174436f` | [youtube-487262713636587174436f-jensen-huang](../../shows/dwarkesh/episodes/youtube-487262713636587174436f-jensen-huang/summary.zh-CN.md) | 7 H2 / 25 ts / 0 缺失；1104 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:80` 过期“YouTube 自动翻译轨”描述为 `gemini-4-neon-medium` + `gpt-6-luna` 修订；`自动字幕`→`发布者英文字幕（及机器译稿）`；记录 `[33–36]` 修订边界重词待精修 |
| 34 | `dwarkesh:youtube-6d795038556a414d31706b` | [youtube-6d795038556a414d31706b-michael-nielsen](../../shows/dwarkesh/episodes/youtube-6d795038556a414d31706b-michael-nielsen/summary.zh-CN.md) | 7 H2 / 110 ts / 0 缺失；1305 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期“平台机器翻译”描述为 `antigravity-subagent`（`gemini-4-neon-medium`） |
| 35 | `dwarkesh:youtube-5138466b70693138515855` | [youtube-5138466b70693138515855-terence-tao](../../shows/dwarkesh/episodes/youtube-5138466b70693138515855-terence-tao/summary.zh-CN.md) | 7 H2 / 63 ts / 0 缺失；893 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期“平台机器翻译”描述为 `gemini-4-neon-medium` + `gpt-6-luna` 2 段修订 |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核专名、修订边界重词及高影响数字。
