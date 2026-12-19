# PodWiki AI 质检报告 — Batch 003（第 11–15 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/双语对齐/SHA-256 校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次全部 5 集为缺失 `engine`/`model` 元数据的双语单集；全部 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`（未冒充 `reviewed`）。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 11 | `dwarkesh:youtube-5379484d35684e5041456f` | [youtube-5379484d35684e5041456f-paul-christiano](../../shows/dwarkesh/episodes/youtube-5379484d35684e5041456f-paul-christiano/summary.zh-CN.md) | 7 H2 / 51 ts / 0 缺失；1355 段双语对齐 | `PASS_WITH_FIXES` | **修复 HIGH 级问题**：重新对齐 `transcript.zh-CN.md` L1322–L1343（原错位 1 行且重复句）、统一 `豁免检定`/`保罗`、同步更新 `README.md` SHA-256；修正 `summary.zh-CN.md` L97（`edited`→`machine`）；将 `"12 hours ahead of China"` 与 Hacktron/Cathedral 归属纠正为主持人 Dwarkesh |
| 12 | `dwarkesh:youtube-66304a5f45655734324c6f` | [youtube-66304a5f45655734324c6f-robert-caro](../../shows/dwarkesh/episodes/youtube-66304a5f45655734324c6f-robert-caro/summary.zh-CN.md) | 7 H2 / 37 ts / 0 缺失；545 段双语对齐 | `PASS_WITH_FIXES` | 修正 `transcript.zh-CN.md` 3 处误译（`三州大桥管理局`→`三区大桥管理局`）与 `Ia Drang` 译名（`德浪河谷战役`）并同步 SHA-256；移除总结无依据外推 `融资、`；修正 `[00:37:18]`→`[00:36:36]` 及主持人提问归属 |
| 13 | `dwarkesh:youtube-667259534f4b764e696945` | [youtube-667259534f4b764e696945-intel-tour](../../shows/dwarkesh/episodes/youtube-667259534f4b764e696945-intel-tour/summary.zh-CN.md) | 7 H2 / 47 ts / 0 缺失；848 段双语对齐 | `PASS_WITH_FIXES` | 补充缺失时间戳 `[01:00:45] [01:03:31] [01:05:51]`；`最多支撑 2 倍`→`大概能支撑 2 倍`；补全 `全套配套设备`；收紧 `[00:14:52]` 主题导航标签；标记 `participants` 未列 Kevin Fischer / Jack Kavalieros / Tyler Osborn |
| 14 | `dwarkesh:youtube-4c775151376e4243475373` | [youtube-4c775151376e4243475373-si-sheppard](../../shows/dwarkesh/episodes/youtube-4c775151376e4243475373-si-sheppard/summary.zh-CN.md) | 7 H2 / 70 ts / 0 缺失；1218 段双语对齐 | `PASS_WITH_FIXES` | 26 段分层抽检质量良好；记录 `README.md` 与 `translation.zh-CN.json` 的 `status`/`generated_at` 漂移及 `huey tlatoani` 译名不统一待后续元数据归一化批次统一处理 |
| 15 | `sv101:252` | [252-eight-sleep](../../shows/sv101/episodes/252-eight-sleep/summary.zh-CN.md) | 7 H2 / 62 ts / 0 缺失；574 段双语对齐 | `PASS_WITH_FIXES` | 修正 `README.md` 正文中“原有中文段落保持原样”与 `[00:02:40]`/`[00:39:27]` 实际规范化的表述差异；记录 `README.md` 与 `translation.zh-CN.json` 的 `status`/`generated_at` 漂移待统一对齐 |

## 剩余人工审核项

- 以上 5 集均为 `machine`/`draft`，仍需人工审核专名、历史/财务数字与说话人归属。
- `dwarkesh:si-sheppard` 与 `sv101:252` 的 `README.md` vs `translation.zh-CN.json` `status`/`generated_at` 漂移及 `README.md` 缺失 `engine`/`model` 字段，留待专项元数据同步或人工复核时统一更新。
