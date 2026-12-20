# Batch 025 独立 Gemini QA 报告（121–125 / 238）

- 质检范围：5 篇中文单集 `summary.zh-CN.md` 对照各自 `transcript.zh-CN.md` 与 `README.md` 独立核对
- 质检方式：5 个并行只读 `research` 子代理分别完成逐篇通读核查，主代理复核并落实修改
- 审核状态边界：未升级任何 `workflow` 字段（均保持 `metadata: verified`、`transcript: machine`、`summary: draft`）

## 汇总表

| 编号 | Episode | 处理级别 | 已落实修改 | 留存记录／待人工复核 |
| --- | --- | --- | --- | --- |
| 121 | `zhangxiaojun:148`（游凯超 / vLLM） | MED | `:57` 修正错位主题时间戳（`[01:32:11]` → `[01:28:35]`）；`:76` 纠正被写反的上下文窗口预测（“可能增长” → “大概率停留在百万级、不必再大幅增长，仅生物化学等个别自然科学领域可能需千万至亿级”） | 省略了约 10m 中国社区搭建、10m 创立 Inferact 幕后及 Token 异质性等较长段落（超长访谈压缩）；ASR 将 `Ion Stoica` 在 `[00:37:02]`、`[00:38:36]` 两次误识为 `Ilya Sutskever`，`vLLM`、`Inferact`、`Woosuk Kwon` 等高频专名待校对 |
| 122 | `zhangxiaojun:bili-bv1nb3u6teru`（廖恒） | LOW | `:11` 梳理“处理器与通信两条主线 + 三轮产业变化”表述；`:102` 引用嘉宾回应 `[04:21:37]` 替代主持人引导语 `[04:21:28]` | 4h38m 访谈存在多处合理压缩（如 DEC/VLIW、NPO 7.2T 光模块、书单等）；ASR 将 `SIMT/SIMD` 合并为 `CMD`、`昇腾`→`升腾`、`灵衢`→`零区`、`TileLang`→`Towlan`、`CANN`→`Can` 等，已记入人工校对清单 |
| 123 | `latetalk:172`（曹旭东 / Momenta） | MED | `:3` 与 `:145` 修正过期 `transcript.zh-CN.md` SHA-256（`028e6216...` → `62a2a212...`，与 `README.md` 一致）；`:110` 修正主题导航 33s 偏移（`[00:38:36]` → `[00:38:03]`）；`:25` 与 `:141` 收紧原话表述（“决定做就没有致命性阻力”）；`:149` 删除与 `:141` 重复的免责声明 | 轻资产 Robotaxi 与 5 年排序（Van>Truck>Taxi）、早期实习经历、SenseTime/Anthropic 段落压缩较多；ASR 在 `[02:01:18]`/`[02:02:13]` 将 `Momenta` 误识为 `OpenAI`、`Anthropic`→`astrapi`、`城区 NOA`→`城区N V`、`VLA`→`L A`，待重点回听 |
| 124 | `luoyonghao:bili-bv1bagb6gegn`（X 心理标签） | LOW | `:33` 补“人段合一”出处时间戳 `[00:15:10]`；`:67` 修正说话人归属（“话多/抖腿”来自曹国与现场参与者，史里芬仅举例“说话太快”）；`:154` 主题导航 `[02:25:21]` → `[02:25:42]`；`:174` 编辑记录更新为实测磁盘 `aligned.json.gz`/`refined.json` 哈希并标注差异 | 磁盘 `aligned.json.gz`/`refined.json` 与原编辑记录哈希不一致（疑似压缩/重序列化差异，留待专项哈希审计统一核查）；多处脱口秀专名同音错识（`垂直科技`→`锤子科技`、`林建熙`→`林简七`、`鲁内高潮`→`颅内高潮`） |
| 125 | `latetalk:bili-bv1gsgd6senu`（王弢 / 深庭纪） | LOW | `:52` 精确化“具体模型清单”（嘉宾仅口述“十来个”模型）；`:143` 编辑记录补充典型 ASR 错识与 `[00:47:27]` 疑似漏否定词线索 | `[00:54:36]–[00:57:31]` 亲自配音段落未展开于正文；`[00:47:27]` “我们会去做”疑似漏“不”，建议优先回听确认 |

## 验证

- `uv run --no-sync python scripts/validate.py`
- `git diff --check`
