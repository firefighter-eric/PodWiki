# PodWiki AI 质检报告 — Batch 002（第 6–10 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/时间戳/哈希校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次仅进行 AI 质检与事实/措辞/编辑记录修订，不构成人工审核；全部单集 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 6 | `zhangxiaojun:159` | [159-deng-yu](../../shows/zhangxiaojun/episodes/159-deng-yu/summary.zh-CN.md) | 7 H2 / 108 ts / 0 缺失 | `PASS_WITH_FIXES` | 移除非逐字原话引号；修正“二十年学习肯定不需要十年”对比口径；在编辑记录补充 `wave turbine`、`Cego零点`、`Massive AI`、`Bourgain/色散方程`、`Peter Hintz` 等数学术语 ASR 校对项 |
| 7 | `sv101:bili-bv1we12zvekc` | [bili-bv1we12zvekc-werner-vogels](../../shows/sv101/episodes/bili-bv1we12zvekc-werner-vogels/summary.zh-CN.md) | 7 H2 / 144 ts / 0 缺失 | `NEEDS_MANUAL_REVIEW` | 总结修正两处“Trainium 与 Inferentia”→仅 **Trainium** 支持 PyTorch 无修改运行；将“五万个智能体”时间戳从 `[00:46:17]` 修正为 `[00:46:49]`；“数百万美元”细化为“约 500 万美元”；**高优先级异常**：记录 `[00:52:58]` 句中断裂及至 `[00:55:49]` 的 **2 分 51 秒转写断档**待回听原音；标记 `README.md` `participants` 缺失主持人待核实 |
| 8 | `zhangxiaojun:158` | [158-shen-yikang](../../shows/zhangxiaojun/episodes/158-shen-yikang/summary.zh-CN.md) | 7 H2 / 96 ts / 0 缺失 | `PASS_WITH_FIXES` | 移除读者区未核实拼写 `HyperBo`（改为“Muon 等新型优化器”）；时间戳 `[00:39:35]` 提前至 `[00:39:33]` 以完整覆盖提问；在编辑记录补充 `attention一操又腻的`、`除了腾讯之外`（Attention）、`每个牛one`（neuron）、`密链/B链/一百锤炼` 等高影响 ASR 误识 |
| 9 | `sv101:bili-bv1jgyjzve9a` | [bili-bv1jgyjzve9a-robert-wright](../../shows/sv101/episodes/bili-bv1jgyjzve9a-robert-wright/summary.zh-CN.md) | 7 H2 / 176 ts / 0 缺失 | `PASS_WITH_FIXES` | 修正主题导航偏移 `[00:35:51]`→`[00:35:59]`；补充 `pulled around`/`selected process` 等 ASR 校对项；标记 `README.md` `participants` 缺失主持人 `Yiwen` 待对照发布者元数据核实 |
| 10 | `latetalk:190` | [190-cai-wei](../../shows/latetalk/episodes/190-cai-wei/summary.zh-CN.md) | 7 H2 / 79 ts / 0 缺失 | `PASS_WITH_FIXES` | 修正 `编辑记录` 中“对照了单集 `README.md` 发布者简介”的不实溯源（`README.md` 无该字段，明确标注 `2025-11-18` 与“蚂蚁集团副总裁”待复核外部来源） |

## 剩余高优先级人工审核项

- **`sv101:bili-bv1we12zvekc`**：回听原音 `00:51:46`–`00:55:49`，核实并补齐 **2 分 51 秒转写断档**与 `[00:52:58]` 截断句。
- **`sv101:bili-bv1we12zvekc` & `sv101:bili-bv1jgyjzve9a`**：对照发布者元数据核实并补齐 `README.md` `participants` 中的主持人条目。
- 其余 5 集常规 ASR 专名与外部数字核查项见各集 `编辑记录`。
