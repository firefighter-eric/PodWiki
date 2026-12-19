# PodWiki AI 质检报告 — Batch 008（第 36–40 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为 `dwarkesh` 双语单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 36 | `dwarkesh:youtube-6d44475f48783342535545` | [youtube-6d44475f48783342535545-dylan-patel-compute](../../shows/dwarkesh/episodes/youtube-6d44475f48783342535545-dylan-patel-compute/summary.zh-CN.md) | 7 H2 / 117 ts / 0 缺失；1706 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `gemini-4-neon-medium` + `gpt-6-luna` 91 段修订；记录 `fleet→车队` 与 `Dylan/迪伦` 译名待精修 |
| 37 | `dwarkesh:youtube-5041496856664762524541` | [youtube-5041496856664762524541-ada-palmer-innovation](../../shows/dwarkesh/episodes/youtube-5041496856664762524541-ada-palmer-innovation/summary.zh-CN.md) | 7 H2 / 110 ts / 0 缺失；2083 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `gemini-4-neon-medium` + `gpt-6-luna` 6 段修订 |
| 38 | `dwarkesh:youtube-6e314539495a6676474d41` | [youtube-6e314539495a6676474d41-dario-amodei-2026](../../shows/dwarkesh/episodes/youtube-6e314539495a6676474d41-dario-amodei-2026/summary.zh-CN.md) | 7 H2 / 30 ts / 0 缺失；1480 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:84` 过期“中文自动轨”说明为 `gemini-4-neon-medium` + `gpt-6-luna` 4 段修订；移除无赞助口播对应的模板句 |
| 39 | `dwarkesh:youtube-61523230465743436a4173` | [youtube-61523230465743436a4173-ilya-sutskever-2025](../../shows/dwarkesh/episodes/youtube-61523230465743436a4173-ilya-sutskever-2025/summary.zh-CN.md) | 7 H2 / 29 ts / 0 缺失；903 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:86` 过期“YouTube 自动翻译”说明为 `antigravity-subagent`（`gemini-4-neon-medium`） |
| 40 | `dwarkesh:youtube-382d626f42735763723541` | [youtube-382d626f42735763723541-satya-nadella-2025](../../shows/dwarkesh/episodes/youtube-382d626f42735763723541-satya-nadella-2025/summary.zh-CN.md) | 7 H2 / 26 ts / 0 缺失；966 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:85` 过期“YouTube 自动翻译”说明为 `gemini-4-neon-medium` + `gpt-6-luna` 7 段修订；记录 `transcript.zh-CN.md:479` 漏译 `DeepMind` 待下轮精修 |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核专名、译稿漏译/重词（尤其 `satya-nadella-2025` L479 `DeepMind`）及高影响数字。
