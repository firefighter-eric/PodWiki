# Batch 035 独立 Gemini QA 报告（171–175 / 238）

- 质检范围：5 篇中文单集 `summary.zh-CN.md` 对照各自 `transcript.zh-CN.md` 与 `README.md` 独立核对
- 质检方式：5 个并行只读 `research` 子代理分别完成逐篇通读核查，主代理复核并落实修改
- 审核状态边界：未升级任何 `workflow` 字段（均保持 `metadata: verified`、`transcript: machine`、`summary: draft`）

## 汇总表

| 编号 | Episode | 处理级别 | 已落实修改 | 留存记录／待人工复核 |
| --- | --- | --- | --- | --- |
| 171 | `yiqitietalk:13`（杨春龙） | MED | `:54` 补刷短视频锚点 `[00:41:55]`；`:83` 补黄岩九峰失利背景；`:91` 补齐 11.5m 全运会/跨省注册/兴奋剂解绑及 2019 北马转折；`:95` 增补开场导航；`:100` 广马前移 8s 至 `[00:17:05]` | `杨春龙`→`盐城龙`/`杨成龙`、`迈胜`→`卖肾`、`兴奋剂`→`县级` 等大量 ASR 错识待人工校对 |
| 172 | `svvector:005`（于让尘 / TeraHop） | LOW | `:98` 修正 24s 偏移（`[00:08:21]` → `[00:08:45]`）；`:120` 精确记录开场与正文的粗略时间口径 | `README.md` `asr_artifacts.refined.sha256` 过期（`f0472f0f...` vs 磁盘 `92162dcd...`，留待后续专项 PR）；`NPO/CPO`→`NPU/CPU/MPO`、`薄膜铌酸锂`→`薄膜铌酸铝`、`黄仁勋`→`金士煌` 待校对 |
| 173 | `zhangxiaojun:138`（罗福莉 / MiMo） | LOW | `:50`/`:90` 修正 RL Infra 引用时间戳；`:94` 去掉非原话引号“生产力变革之年”；`:100`/`:105`/`:111`–`:112` 修正三处主题导航标题与偏移 | 省略 DeepSeek vs Qwen 演进（17m）及 Frontier Lab 定义（4.5m）正文展开；`[01:39:44]` Flash API 输入价格疑颠倒（`$1.01`/`$0.30`），待回听 |
| 174 | `zhangxiaojun:137`（洪乐潼 / Axiom） | LOW | `:141` 修正编辑记录中过期 `transcript.zh-CN.md` SHA-256（`e2004fdf...` → `95daea3c...`，与 `README.md` 一致） | 省略女性创始人经历（6m）、Ken Ono 与拉马努金（5m）、DeepSeek Prover 与中美 AI（5.5m）；`Axiom`/`Ken Ono`/`Lean` 等大量专名待校对 |
| 175 | `luoyonghao:025`（梁建章） | LOW | `:30` 移除错位 `[01:42:35]` 改引 `[00:13:48]`；`:56` 区分“十年前国际化”与“八年前收购 `trip.com`”；`:70`/`:100` 区分公共政策主张与携程内部辅助生育福利；`:102` 补 AI 难以短期替代考试筛选职能的保留态度 | 省略机器人带娃辩论（17m）、5 亿创生基金（5.5m）、《永生之后》（5m）；`CUSPEA`→`CASPER`、`季琦`→`纪奇`、`辛顿`→`心疼` 等待校对 |

## 验证

- `uv run --no-sync python scripts/validate.py`
- `git diff --check`
