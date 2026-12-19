# PodWiki AI 质检报告 — Batch 004（第 16–20 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为双语单集（含剩余 3 集缺失 `engine`/`model` 元数据的双语单集及 2 集 `dwarkesh` 正文漂移单集）；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 16 | `svvector:bili-bv1jzgc6iejv` | [bili-bv1jzgc6iejv-lin-jieping](../../shows/svvector/episodes/bili-bv1jzgc6iejv-lin-jieping/summary.zh-CN.md) | 7 H2 / 147 ts / 0 缺失；631 段对齐 | `PASS_WITH_FIXES` | 总结与对齐干净；记录 `transcript.zh-CN.md` L290（`each`→疑漏译 `etch/刻蚀`）、L465（`1979` 句界错位）、`lumpy`/`Lam Research` 译名不统一待回听核对 |
| 17 | `sv101:bili-bv1pnku6de3v` | [bili-bv1pnku6de3v-vincent-koc](../../shows/sv101/episodes/bili-bv1pnku6de3v-vincent-koc/summary.zh-CN.md) | 7 H2 / 255 ts / 0 缺失；797 段对齐 | `PASS_WITH_FIXES` | `summary.zh-CN.md` L160 `五六人核心工程团队`→`五名产品与工程技术人员`；记录译稿 L764 `I'm done`（累瘫了）与 `Agent`/`智能体` 术语待统一 |
| 18 | `sv101:bili-bv1dzsczfemv` | [bili-bv1dzsczfemv-li-mu](../../shows/sv101/episodes/bili-bv1dzsczfemv-li-mu/summary.zh-CN.md) | 7 H2 / 132 ts / 0 缺失；340 段对齐 | `PASS_WITH_FIXES` | `summary.zh-CN.md` L70 `经过数月`→`耗时约半年到三个季度，才逐步推进到达到人类标准（80 分）的上线线`；全 340 段双语核查准确 |
| 19 | `dwarkesh:youtube-3641674f66695a4f576959` | [youtube-3641674f66695a4f576959-noam-brown](../../shows/dwarkesh/episodes/youtube-3641674f66695a4f576959-noam-brown/summary.zh-CN.md) | 7 H2 / 87 ts / 0 缺失；993 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级问题**：更新 `README.md:110` 与 `summary.zh-CN.md:3` 的过期 `Google Translate Advanced` 描述为 `antigravity-subagent`（`gemini-4-neon-medium`）+ `codex-subagent`（`gpt-6-luna`）8 段修订；修复 `transcript.zh-CN.md` L526–L527 Hugging Face 句意误译与 L499–L500 赞助词重复，同步更新 `README.md` 与 `asr/youtube-subtitles/refined.json` SHA-256 |
| 20 | `dwarkesh:youtube-5072536637494f59752d49` | [youtube-5072536637494f59752d49-ai-researchers](../../shows/dwarkesh/episodes/youtube-5072536637494f59752d49-ai-researchers/summary.zh-CN.md) | 7 H2 / 96 ts / 0 缺失；1233 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级元数据漂移**：更新 `README.md:118` 过期 `Google Translate Advanced（Gemini）` 描述为 `antigravity-subagent`（`gemini-4-neon-medium`）+ `codex-subagent`（`gpt-6-luna`）7 段修订 |

## 剩余人工审核项

- 以上 5 集仍需人工审核专名、术语统一与高影响外部数字。
- `svvector:lin-jieping`、`sv101:vincent-koc`、`sv101:li-mu` 3 集的 `README.md` 仍缺 `engine`/`model` 字段（未在无原始日志时猜测回填）。
