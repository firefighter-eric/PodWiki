# PodWiki AI 质检报告 — Batch 013（第 61–65 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/时间戳校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为中文单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 61 | `latetalk:186` | [186-zhang-lu](../../shows/latetalk/episodes/186-zhang-lu/summary.zh-CN.md) | 7 H2 / 46 ts / 0 缺失 | `PASS_WITH_FIXES` | **修复 3 项 HIGH 级事实/外推错误**：区分总员工 `5300+` 与非核心员工；“筛选临床试验患者”更正为“从三五百个靶点中筛选最可能成功的两三个提高临床试验成功率”；移除无依据的“多模型路由/组合”改为“开源模型与本地化小模型” |
| 62 | `latetalk:185` | [185-li-zhaoyu](../../shows/latetalk/episodes/185-li-zhaoyu/summary.zh-CN.md) | 7 H2 / 43 ts / 0 缺失 | `PASS_WITH_FIXES` | 收窄“前沿模型厂仍在亏损”为“Anthropic 仍处于亏损状态”；补充边际成本时间戳 `[00:50:27]`；记录 2 处 ASR 否定反转与 `20~25年→%` 待核听 |
| 63 | `sv101:bili-bv1r1wl6cezo` | [bili-bv1r1wl6cezo-mo-linjian](../../shows/sv101/episodes/bili-bv1r1wl6cezo-mo-linjian/summary.zh-CN.md) | 7 H2 / 44 ts / 0 缺失 | `PASS_WITH_FIXES` | 明确 3 日留存/1 亿元激励为主持人提问引入；补充 `[00:10:45]` / `[00:37:53]` / `[00:38:29]` / `[00:38:46]` 时间戳 |
| 64 | `sv101:bili-bv1few46mezu` | [bili-bv1few46mezu-guo-jing](../../shows/sv101/episodes/bili-bv1few46mezu-guo-jing/summary.zh-CN.md) | 7 H2 / 41 ts / 0 缺失 | `PASS_WITH_FIXES` | 精确区分 OpenRouter 2023 秋季期与 2024 秋季同住关系；时间戳 `[00:07:28]`→`[00:07:39]` |
| 65 | `yiqitietalk:xiaoyuzhou-6aeca1ea5b7c4709bfe1b7bf` | [xiaoyuzhou-6aeca1ea5b7c4709bfe1b7bf-li-dalin-li-xiaoxia](../../shows/yiqitietalk/episodes/xiaoyuzhou-6aeca1ea5b7c4709bfe1b7bf-li-dalin-li-xiaoxia/summary.zh-CN.md) | 7 H2 / 55 ts / 0 缺失 | `PASS_WITH_FIXES` | 总结与时间戳准确无幻觉；记录 `README.md:216` `refined.json` 陈旧哈希（`d216c78` 遗留）待专项核对 |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核 ASR 专名与高影响数字。
