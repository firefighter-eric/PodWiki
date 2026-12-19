# PodWiki AI 质检报告 — Batch 012（第 56–60 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/时间戳校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为中文单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 56 | `latetalk:188` | [188-liu-yilun-todd](../../shows/latetalk/episodes/188-liu-yilun-todd/summary.zh-CN.md) | 7 H2 / 50 ts / 0 缺失 | `PASS_WITH_FIXES` | **修复 HIGH 级陈旧哈希**：更新 `summary.zh-CN.md` 内 `transcript.zh-CN.md` SHA-256 为 `5c137a72...`；移除原文未出现的 `司法部`（改为 `FBI/国会质询及相关刑事调查线`）；导航 `[00:08:06]`→`[00:08:16]`；记录 `README.md:105` `refined.sha256` 陈旧哈希 |
| 57 | `moonuncle:bili-bv11ise6oeat` | [bili-bv11ise6oeat-liu-jun](../../shows/moonuncle/episodes/bili-bv11ise6oeat-liu-jun/summary.zh-CN.md) | 7 H2 / 36 ts / 0 缺失 | `PASS_WITH_FIXES` | 修正时间戳 `[00:21:21]`→`[00:18:40]`；明确“大厂直接去高中招人”为主持人月球大叔提出、嘉宾认同 |
| 58 | `latetalk:187` | [187-liu-songming](../../shows/latetalk/episodes/187-liu-songming/summary.zh-CN.md) | 7 H2 / 43 ts / 0 缺失 | `PASS_WITH_FIXES` | **修复 HIGH 级陈旧哈希**：更新 `summary.zh-CN.md` 内 `transcript.zh-CN.md` SHA-256 为 `92a87b5a...`；修正无依据限定“三阶段混合预训练”→“混合预训练（涵盖互联网视频、ego 视频以及真机遥操/跨本体数据）” |
| 59 | `zhangxiaojun:156` | [156-liang-qiwei](../../shows/zhangxiaojun/episodes/156-liang-qiwei/summary.zh-CN.md) | 7 H2 / 49 ts / 0 缺失 | `PASS_WITH_FIXES` | 替换原文未出现的“泛 IP 矩阵/跑酒局”为“新三板、资本运作、追逐各类风口项目”；“几乎零离职率”限定为“近几年几乎零离职率” |
| 60 | `svvector:bili-bv1upwh6weht` | [bili-bv1upwh6weht-zhou-mo-q3](../../shows/svvector/episodes/bili-bv1upwh6weht-zhou-mo-q3/summary.zh-CN.md) | 7 H2 / 46 ts / 0 缺失 | `PASS_WITH_FIXES` | 收紧谷歌广告增速口径；将“AI 视频生态”明确为“短剧 / AI 内容生态” |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核 Bilibili AI 字幕专名与外部数字。
