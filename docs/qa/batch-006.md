# PodWiki AI 质检报告 — Batch 006（第 26–30 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为 `dwarkesh` 双语单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 26 | `dwarkesh:youtube-546679507368674d627567` | [youtube-546679507368674d627567-grant-sanderson](../../shows/dwarkesh/episodes/youtube-546679507368674d627567-grant-sanderson/summary.zh-CN.md) | 7 H2 / 88 ts / 0 缺失；1176 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级时间戳错误**：`[00:53:34]` 指向 Cursor 赞助商口播，已改为 `[00:53:50]`（L51、L86）；更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期“平台机器翻译”描述为 `antigravity-subagent`（`gemini-4-neon-medium`） |
| 27 | `dwarkesh:youtube-55314672686b4c516e4349` | [youtube-55314672686b4c516e4349-ada-palmer-machiavelli](../../shows/dwarkesh/episodes/youtube-55314672686b4c516e4349-ada-palmer-machiavelli/summary.zh-CN.md) | 7 H2 / 105 ts / 0 缺失；1534 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级元数据漂移**：更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `antigravity-subagent`（`gemini-4-neon-medium`）；导航 `[00:36:00]`→`[00:36:13]` |
| 28 | `dwarkesh:youtube-4a6a2d6b42487a556f6873` | [youtube-4a6a2d6b42487a556f6873-alex-imas-phil-trammell](../../shows/dwarkesh/episodes/youtube-4a6a2d6b42487a556f6873-alex-imas-phil-trammell/summary.zh-CN.md) | 7 H2 / 67 ts / 0 缺失；878 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级时间戳错误**：3 处 `[00:19:31]` 指向 Jane Street 赞助商广告，已改为 `[00:19:37]`；更新 `README.md:114` 与 `summary.zh-CN.md:3` 过期“平台机器翻译”描述为 `gemini-4-neon-medium` + `gpt-6-luna` 4 段修订；记录 `#300` 漏译 `six months` |
| 29 | `dwarkesh:youtube-6f496b33522d734d58356f` | [youtube-6f496b33522d734d58356f-reiner-pope-chip-design](../../shows/dwarkesh/episodes/youtube-6f496b33522d734d58356f-reiner-pope-chip-design/summary.zh-CN.md) | 7 H2 / 57 ts / 0 缺失；756 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期“平台机器翻译”描述为 `gemini-4-neon-medium` + `gpt-6-luna` 3 段修订；导航 `[01:11:30]`→`[01:11:49]`；记录 L748–751 修订边界重词待精修 |
| 30 | `dwarkesh:youtube-585f5a565350635a687477` | [youtube-585f5a565350635a687477-eric-jang](../../shows/dwarkesh/episodes/youtube-585f5a565350635a687477-eric-jang/summary.zh-CN.md) | 7 H2 / 142 ts / 0 缺失；1609 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `gemini-4-neon-medium` + `gpt-6-luna` 8 段修订；记录 `[593–594]`/`[1069–1070]`/`[1457–1458]` 修订边界轻度重词待精修 |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核专名、修订边界重词及高影响数字。
