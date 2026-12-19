# PodWiki AI 质检报告 — Batch 011（第 51–55 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/时间戳校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为中文单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 51 | `sv101:260` | [260-maggie-wang-yixing-xu](../../shows/sv101/episodes/260-maggie-wang-yixing-xu/summary.zh-CN.md) | 7 H2 / 69 ts / 0 缺失 | `PASS_WITH_FIXES` | 收窄 Fortune 500 口径为“在 Anthropic 上的支出仍不到其开支的 0.1%–1%”；记录 `README.md:156` `refined.sha256` 陈旧哈希（`d216c78` 遗留） |
| 52 | `sv101:259` | [259-atlas-wang-wei-wu](../../shows/sv101/episodes/259-atlas-wang-wei-wu/summary.zh-CN.md) | 7 H2 / 102 ts / 0 缺失 | `PASS_WITH_FIXES` | 修正回本倍数表述（“本金翻五倍（400% 收益）”）；记录 `README.md:152` `refined.sha256` 陈旧哈希（`0cab48f` 遗留）与 `复合→负和`/`回撤→回测` 等 ASR 校对项 |
| 53 | `latetalk:189` | [189-gu-quanquan](../../shows/latetalk/episodes/189-gu-quanquan/summary.zh-CN.md) | 7 H2 / 41 ts / 0 缺失 | `PASS_WITH_FIXES` | **修复 HIGH 级陈旧哈希**：更新 `summary.zh-CN.md` 内 `transcript.zh-CN.md` SHA-256 为 `2edb9764...`；修正 2 处偏移时间戳（`[00:23:41]`→`[00:24:48]`、`[00:21:32]`→`[01:24:21]`）；软化“45B 放大 50 倍”为开放研究问题 |
| 54 | `zhangxiaojun:157` | [157-cai-wei](../../shows/zhangxiaojun/episodes/157-cai-wei/summary.zh-CN.md) | 7 H2 / 40 ts / 0 缺失 | `PASS_WITH_FIXES` | **修复 HIGH 级陈旧哈希**：更新 `summary.zh-CN.md` 内 `transcript.zh-CN.md` SHA-256 为 `20afdc2d...`；修正“方向比目标更重要”原话与“蚂蚁投资部独立决策投资了 Today（齐俊元团队）”；记录 `README.md:93` `refined.sha256` 差异 |
| 55 | `luoyonghao:bili-bv182sm6gera` | [bili-bv182sm6gera-chen-xiaoqing](../../shows/luoyonghao/episodes/bili-bv182sm6gera-chen-xiaoqing/summary.zh-CN.md) | 7 H2 / 44 ts / 0 缺失 | `PASS_WITH_FIXES` | 拆分“素人先遣探店”与“板朋菜”两个独立概念；将“历史剧”精确为“历史类纪录片中演员再现拍摄”并明确归属罗永浩提议、陈晓卿认同 |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核 ASR 专名与外部数字。
- 多集发现的 `README.md` `asr_artifacts.refined.sha256` 陈旧哈希（来自历史 `d216c78` / `0cab48f` 迁移）将另开专项核对。
