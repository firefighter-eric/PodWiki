# PodWiki AI 质检报告 — Batch 009（第 41–45 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为 `dwarkesh` 双语单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 41 | `dwarkesh:youtube-6c58555a7679616a636959` | [youtube-6c58555a7679616a636959-andrej-karpathy](../../shows/dwarkesh/episodes/youtube-6c58555a7679616a636959-andrej-karpathy/summary.zh-CN.md) | 7 H2 / 27 ts / 0 缺失；1806 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:85` 过期“YouTube 自动翻译”说明为 `antigravity-subagent`（`gemini-4-neon-medium`） |
| 42 | `dwarkesh:youtube-7259586551625475566c30` | [youtube-7259586551625475566c30-mark-zuckerberg-2025](../../shows/dwarkesh/episodes/youtube-7259586551625475566c30-mark-zuckerberg-2025/summary.zh-CN.md) | 7 H2 / 28 ts / 0 缺失；675 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:85` 过期“YouTube 自动翻译”说明为 `antigravity-subagent`（`gemini-4-neon-medium`） |
| 43 | `dwarkesh:youtube-34474c537a755958683677` | [youtube-34474c537a755958683677-satya-nadella-2025](../../shows/dwarkesh/episodes/youtube-34474c537a755958683677-satya-nadella-2025/summary.zh-CN.md) | 7 H2 / 25 ts / 0 缺失；716 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:86` 过期“YouTube 自动翻译”说明为 `gemini-4-neon-medium` + `gpt-6-luna` 2 段修订 |
| 44 | `dwarkesh:youtube-62633675465639434a4767` | [youtube-62633675465639434a4767-mark-zuckerberg-2024](../../shows/dwarkesh/episodes/youtube-62633675465639434a4767-mark-zuckerberg-2024/summary.zh-CN.md) | 7 H2 / 22 ts / 0 缺失；682 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:84` 过期“YouTube 自动翻译”说明为 `gemini-4-neon-medium` + `gpt-6-luna` 2 段修订；记录 `比/高于` 冗余 |
| 45 | `dwarkesh:youtube-71546f674e555633434149` | [youtube-71546f674e555633434149-demis-hassabis](../../shows/dwarkesh/episodes/youtube-71546f674e555633434149-demis-hassabis/summary.zh-CN.md) | 7 H2 / 25 ts / 0 缺失；640 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:85` 过期“YouTube 自动翻译”说明为 `gemini-4-neon-medium` + `gpt-6-luna` 44 段修订；**记录 `[468–469]` 句界错位及 6 处修订边界重词待精修** |

## 剩余人工审核项

- **`demis-hassabis` `[468–469]`**：需重对齐 `transcript.zh-CN.md` 与 `translation.zh-CN.json` 并同步 `README.md`/`refined.json` SHA-256。
- 其余 5 集常规专名、术语与高影响数字仍需人工审核。
