# PodWiki AI 质检报告 — Batch 010（第 46–50 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次含最后 3 集双语单集（至此 **全部 39 集双语单集 QA 完成**）+ 2 集中文单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 46 | `dwarkesh:youtube-4e6c6b6b33676c61705f55` | [youtube-4e6c6b6b33676c61705f55-dario-amodei-2023](../../shows/dwarkesh/episodes/youtube-4e6c6b6b33676c61705f55-dario-amodei-2023/summary.zh-CN.md) | 7 H2 / 39 ts / 0 缺失；1209 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:93` 过期“中文自动轨”说明为 `antigravity-subagent`（`gemini-4-neon-medium`）；明确 `[01:45:56]` 为“商业化营收窗口与 Anthropic 长期利益信托” |
| 47 | `dwarkesh:youtube-5966316f3054517a727938` | [youtube-5966316f3054517a727938-ilya-sutskever-2023](../../shows/dwarkesh/episodes/youtube-5966316f3054517a727938-ilya-sutskever-2023/summary.zh-CN.md) | 7 H2 / 25 ts / 0 缺失；501 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:84` 过期“YouTube 自动翻译”说明为 `gemini-4-neon-medium`；补充权重安全时间戳 `[00:33:18]` |
| 48 | `dwarkesh:youtube-6b4e73693558564454544d` | [youtube-6b4e73693558564454544d-marc-andreessen](../../shows/dwarkesh/episodes/youtube-6b4e73693558564454544d-marc-andreessen/summary.zh-CN.md) | 7 H2 / 29 ts / 0 缺失；887 段对齐 | `PASS_WITH_FIXES` | 更新 `summary.zh-CN.md:91` 过期“YouTube 自动翻译”说明为 `gemini-4-neon-medium` + `gpt-6-luna` 3 段修订；`过度 staffing`→`人员过度冗余`；修正 3 处导航偏移（`[01:02:10]`、`[01:08:00]`、`[01:15:04]`） |
| 49 | `sv101:263` | [263-yang-chuanhui](../../shows/sv101/episodes/263-yang-chuanhui/summary.zh-CN.md) | 7 H2 / 60 ts / 0 缺失 | `PASS_WITH_FIXES` | 总结与时间戳无幻觉；**记录 `README.md:137` `asr_artifacts.refined.sha256` 与磁盘文件差异**（历史 `corrections` 迁移遗留），待专项哈希核对 |
| 50 | `sv101:261` | [261-korean-beauty](../../shows/sv101/episodes/261-korean-beauty/summary.zh-CN.md) | 7 H2 / 117 ts / 0 缺失 | `PASS_WITH_FIXES` | 明确 Kelly/寒笑 归属；移除原文未出现的缩写 `CPNP` 改为“欧盟化妆品产品通报网站登记”；**记录 `README.md:146` `asr_artifacts.refined.sha256` 与磁盘文件差异**待专项哈希核对 |

## 里程碑

- 至此，**仓库全部 39 集双语单集（`dwarkesh` + `sv101` + `svvector`）均已完成 Gemini AI 质检**！
- 剩余 **188 集**均为中文单集（`Batch 011–048`）。
