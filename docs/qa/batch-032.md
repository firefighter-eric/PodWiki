# Batch 032 独立 Gemini QA 报告（156–160 / 238）

- 质检范围：5 篇中文单集 `summary.zh-CN.md` 对照各自 `transcript.zh-CN.md` 与 `README.md` 独立核对
- 质检方式：5 个并行只读 `research` 子代理分别完成逐篇通读核查，主代理复核并落实修改
- 审核状态边界：未升级任何 `workflow` 字段（均保持 `metadata: verified`、`transcript: machine`、`summary: draft`）

## 汇总表

| 编号 | Episode | 处理级别 | 已落实修改 | 留存记录／待人工复核 |
| --- | --- | --- | --- | --- |
| 156 | `xuhuazhe:bili-bv1jr7u6ne2h`（景林） | LOW | `:57` 润色“并回应主持人关于时间窗口与过早进入的追问” | `README.md` `asr_artifacts.refined.sha256` 过期（`fb9cd073...` vs 磁盘 `bc2760bd...`，留待后续专项 PR）；`景林`→`井琳`、`宇树`→`语数`、`黄仁勋`→`黄瑞轩` 等专名待校对 |
| 157 | `sv101:bili-bv1dy7c6newm`（田渊栋） | LOW | `:63` 精确化 runway 为“一两年到两三年”；`:84` 补齐对“员工蒸馏”的雇佣条款态度与“消极怠工或埋雷”担忧 | 省略 8 位联创背景（3.7m）、语言高于视觉上限论证（3m）及多家 Neolabs 对比；`Anthropic`/`AMI Labs`/`JEPA` 等专名误识较多 |
| 158 | `svvector:bili-bv14jen66ekc`（Kenny Zhang） | LOW | `:25` 润色“尚未独立核实”；`:134` 修正引用时间戳（`[00:14:34]` → `[00:15:13]`/`[00:16:10]`） | `README.md` `asr_artifacts.refined.sha256` 过期（`4724dfe7...` vs 磁盘 `4641838e...`，留待后续专项 PR）；FluidStack 定位在嘉宾前后表述略有差异；`CoreWeave`/`Nebius` 等多写法待校对 |
| 159 | `luoyonghao:bili-bv1guv46aejg`（X 情绪稳定） | LOW | `:61`/`:94` 精确“AI 影评”为“疑似 AI 生成的电影解说文案”并还原提醒者被围攻；`:142`/`:145` 修正两处主题导航标题以匹配实际时间点 | `summary.zh-CN.md:197` 所记 `aligned.json.gz`/`refined.json` 哈希为迁移前旧值（留待专项哈希审计统一处理）；多处喜剧人名与平台名丢词待校对 |
| 160 | `zhangxiaojun:143`（何小鹏） | LOW | `:44` 还原原话“转型晚三天，可能成功概率提高了百分之十五”并前移 `[00:37:51]`→`[00:37:58]`；`:65` 明确“18–24 个月”为小鹏自身 L4 估计；`:121` 修正编辑记录中过期 `transcript.zh-CN.md` SHA-256（`e1b2a122...` → `10e687e2...`） | 省略 GX 定价/外观争议（4.5m）及地平线/域融合讨论（3.7m）；`VLA`→`VIA`/`VI`、`蔚小理`→`魏小李`、`Tier 1`→`TOY` 等待校对 |

## 验证

- `uv run --no-sync python scripts/validate.py`
- `git diff --check`
