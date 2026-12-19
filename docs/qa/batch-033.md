# Batch 033 独立 Gemini QA 报告（161–165 / 238）

- 质检范围：5 篇中文单集 `summary.zh-CN.md` 对照各自 `transcript.zh-CN.md` 与 `README.md` 独立核对
- 质检方式：5 个并行只读 `research` 子代理分别完成逐篇通读核查，主代理复核并落实修改
- 审核状态边界：未升级任何 `workflow` 字段（均保持 `metadata: verified`、`transcript: machine`、`summary: draft`）

## 汇总表

| 编号 | Episode | 处理级别 | 已落实修改 | 留存记录／待人工复核 |
| --- | --- | --- | --- | --- |
| 161 | `latetalk:166`（许华哲 / 破壳） | LOW | `:3` 与 `:99` 修正过期 `transcript.zh-CN.md` SHA-256（`3b2a560f...` → `d0173ac4...`，与 `README.md` 一致）；`:71` 补 `agency` 出处 `[02:20:09]`；`:84` 主题导航前移 60s（`[01:29:45]` → `[01:28:42]`） | 省略公司命名/科学家创业辩护（11m）与自动驾驶归纳偏置（8m）；`阅读边界` 中 `Eric Jang` 未列但正文出现；多处英文专名误识待校对 |
| 162 | `luoyonghao:028`（郑执） | LOW | `:40` “很久萤火虫”收紧为“近十分钟萤火虫”；`:75` 还原定稿后计划细节；`:100` 导航 `[00:03:18]`→`[00:03:31]`；`:160` 更新编辑记录中 `aligned.json.gz`/`refined.json` 为实测磁盘哈希（`f9edcb8b...`/`c7b75aa0...`） | 省略李沧东等导演讨论（5m）、选角幕后（10m）、高考与发表（11m）；`郑执`→`郑植/正值`、`仙症`→`先证`、`阿乙`→`阿姨` 等专名待校对 |
| 163 | `sv101:bili-bv1jclw61e2d`（Andrew Dai） | LOW | `:41` “小规模测试”→“大量测试”；`:56` “参与”→“联合主导”；`:70` “操作方向盘”→“理解方向盘用途”；`:77` “重新学习”→“学习” | 省略 MaskGAN/Noam 回归/谷歌导师短段；`GLaM`→`GLM`、`Quoc Le`→`库克勒`、`Character.AI`→`Caltech AI` 等高频英中误识待校对 |
| 164 | `moonuncle:bili-bv1ttlc6hekt`（朱邦华 / RadixArk） | LOW | `:64` 补齐“预训练、后训练到推理的完整生命周期（现阶段先从推理与后训练切入）”；`:70` 补 SGLang 怀疑态度锚点 `[00:11:25]` | 省略 DeepSeek V4 适配/中美差距（8m）、Starling 7B（9m）、伯克利学术经历（17m）等；`[01:28:13]` 将 `SGLang` 误识为 `Hugging Face` 需重点校对 |
| 165 | `latetalk:164`（吴明辉 / 明略） | LOW | `:29` 消歧“1 亿元人民币的 token 费用”；`:36` “误改”→“刚加入就能改掉”；`:50` 区分王虹情况与主播补充“未参加奥赛”；`:57`/`:67` 补齐“若回款拿不回来”条件限定 | 省略 OpenClaw/章鱼比喻（6m）、CL Bench（7m）等；`[01:26:07]` `Mistral`（疑为 `Mythos`）及 `OpenClaw`/`Manus` 等专名待回听 |

## 验证

- `uv run --no-sync python scripts/validate.py`
- `git diff --check`
