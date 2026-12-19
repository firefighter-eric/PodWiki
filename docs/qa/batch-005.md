# PodWiki AI 质检报告 — Batch 005（第 21–25 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为双语单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 21 | `dwarkesh:youtube-5835307a657a4c46575749` | [youtube-5835307a657a4c46575749-ajeya-cotra](../../shows/dwarkesh/episodes/youtube-5835307a657a4c46575749-ajeya-cotra/summary.zh-CN.md) | 7 H2 / 99 ts / 0 缺失；1564 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级元数据漂移**：更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `antigravity-subagent`（`gemini-4-neon-medium`）+ `codex-subagent`（`gpt-6-luna`）22 段修订；30+22 段抽检质量良好 |
| 22 | `dwarkesh:youtube-61563236563155766b4a77` | [youtube-61563236563155766b4a77-dylan-patel-workforce](../../shows/dwarkesh/episodes/youtube-61563236563155766b4a77-dylan-patel-workforce/summary.zh-CN.md) | 7 H2 / 73 ts / 0 缺失；958 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级时间戳错误**：`[00:48:30]` 指向赞助商广告，已改为 `[00:48:51]`；更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期“平台机器翻译”描述为 `gemini-4-neon-medium` + `gpt-6-luna` 5 段修订 |
| 23 | `dwarkesh:youtube-2d5258443462547546546f` | [youtube-2d5258443462547546546f-ryan-greenblatt](../../shows/dwarkesh/episodes/youtube-2d5258443462547546546f-ryan-greenblatt/summary.zh-CN.md) | 7 H2 / 87 ts / 0 缺失；1737 段对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级溯源错误**：`summary.zh-CN.md:141` 仍写 YouTube 自动翻译轨，已更新为 `gemini-4-neon-medium` + `gpt-6-luna` 6 段修订 |
| 24 | `dwarkesh:youtube-516264624168614a6f4351` | [youtube-516264624168614a6f4351-adam-brown-relativity](../../shows/dwarkesh/episodes/youtube-516264624168614a6f4351-adam-brown-relativity/summary.zh-CN.md) | 7 H2 / 89 ts / 0 缺失；1098 段对齐 | `PASS_WITH_FIXES` | 更新 `README.md:110` 与 `summary.zh-CN.md:3` 过期 `Google Translate Advanced` 描述为 `antigravity-subagent`（`gemini-4-neon-medium`） |
| 25 | `sv101:bili-bv1hxts6bezh` | [bili-bv1hxts6bezh-nathan-lambert](../../shows/sv101/episodes/bili-bv1hxts6bezh-nathan-lambert/summary.zh-CN.md) | 7 H2 / 123 ts / 0 缺失；1135 段对齐 | `PASS_WITH_FIXES` | 修正 `summary.zh-CN.md:47` “美国 Cursor、Kimi、Fireworks”易误导表述，明确为“美国生态中 Cursor 使用 Kimi 模型、借助 Fireworks 等平台” |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核专名、数学公式/板书及高影响外部数字；`ajeya-cotra` L3 多余省略号、`dylan-patel-workforce` L401–403 轻度重词、`nathan-lambert` `[00:30:08]` 细节脑补与 `ryan-greenblatt` `[00:18:54]` “显著强于→适度强于”留待下轮译稿精修。
