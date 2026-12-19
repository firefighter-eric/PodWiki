# PodWiki AI 质检报告 — Batch 001（第 1–5 / 238 集）

- **质检日期**：2026-12-19
- **执行方式**：自动化结构/时间戳/哈希校验 + 5 个并行 Gemini 质检子代理（`research` 只读审核，主代理核实后统一修改）
- **状态约束**：本批次仅进行 AI 质检与事实/措辞/编辑记录修订，不构成人工审核；全部单集 `workflow` 保持 `metadata: verified`、`transcript: machine`、`summary: draft`。

## 批次结果总览

| # | 单集 ID | 目录 | 自动化检查 | Gemini 质检结论 | 主要发现与处理 |
| ---: | --- | --- | --- | --- | --- |
| 1 | `zhangxiaojun:160` | [160-qi-junyuan](../../shows/zhangxiaojun/episodes/160-qi-junyuan/summary.zh-CN.md) | 7 H2 / 79 ts / 0 缺失 | `PASS_WITH_FIXES` | 4 处模型参数量级由“百亿级”更正为原文“几百亿参数级”；补齐“软件集中、硬件分散”归属说明；在编辑记录补充 `milestone`（原稿作“master”“马斯克”） |
| 2 | `sv101:264` | [264-ai-safety-cryptography](../../shows/sv101/episodes/264-ai-safety-cryptography/summary.zh-CN.md) | 7 H2 / 136 ts / 0 缺失 | `PASS_WITH_FIXES` | 删除原文未出现的“抑郁或”（仅保留“癫痫患者”）；修正“上千个 Markdown Skill 协同攻击”因果表述；“10 月 27 日”改为“10 月 27 日左右”；细化 `00:49:44` 处 `Look` 指代待回听说明 |
| 3 | `svvector:xiaoyuzhou-6b14963c1cf81347ed838e4e` | [xiaoyuzhou-6b14963c1cf81347ed838e4e-zhang-jiaheng](../../shows/svvector/episodes/xiaoyuzhou-6b14963c1cf81347ed838e4e-zhang-jiaheng/summary.zh-CN.md) | 7 H2 / 67 ts / 0 缺失 | `PASS_WITH_FIXES` | 明确“网络安全是比编程更大、更严肃的市场”为主持人转述 OpenAI Greg 的观点；补充 `直接贡献→攻击`、`不入/步入大模型`、`舒尔的算法`、`时间表示`、`达摩克里斯之剑/疯魔`、`白客` 等 ASR 校对项 |
| 4 | `moonuncle:bili-bv1pokhz9e6y` | [bili-bv1pokhz9e6y-li-haoyuan](../../shows/moonuncle/episodes/bili-bv1pokhz9e6y-li-haoyuan/summary.zh-CN.md) | 7 H2 / 80 ts / 0 缺失 | `PASS_WITH_FIXES` | 区分 Fireworks 模型分发冷启动与通用 KV Cache 推理数据层；AMP Lab 改为“约七八十个工位”；补充 `Nebula`、`N SSD`、`方顶`、`易购` 等 ASR 校对项 |
| 5 | `dwarkesh:youtube-54624b6b4e31636573546f` | [youtube-54624b6b4e31636573546f-daniel-kokotajlo-ege-erdil](../../shows/dwarkesh/episodes/youtube-54624b6b4e31636573546f-daniel-kokotajlo-ege-erdil/summary.zh-CN.md) | 7 H2 / 77 ts / 0 缺失；双语 SHA-256 一致；30 段抽检 0 漏译 | `PASS_WITH_FIXES` | 拆分 Daniel `70% → 100%` 推演与 Anthropic S-1 评论的归属；将“成本泛化”改为中性表述并标待回听；移除原文未提及的 `2025 年初`；收紧两处赞助口播时间戳（`[00:40:07]`、`[01:00:13]`） |

## 剩余人工审核项

- 以上 5 集仍需人工回听核对 ASR 专名与同音词（详见各集 `summary.zh-CN.md` 的 `编辑记录`）、说话人切换归属以及嘉宾引用的外部高影响数字与案例。
