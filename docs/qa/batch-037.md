# Batch 037 独立 Gemini QA 报告（181–185 / 238）

- 质检范围：5 篇中文单集 `summary.zh-CN.md` 对照各自 `transcript.zh-CN.md` 与 `README.md` 独立核对
- 质检方式：5 个并行只读 `research` 子代理分别完成逐篇通读核查，主代理复核并落实修改
- 审核状态边界：未升级任何 `workflow` 字段（均保持 `metadata: verified`、`transcript: machine`、`summary: draft`）

## 汇总表

| 编号 | Episode | 处理级别 | 已落实修改 | 留存记录／待人工复核 |
| --- | --- | --- | --- | --- |
| 181 | `yiqitietalk:11`（申加升 / 李鹏程） | LOW | `:74` 精确越野备赛表述（“改为每天一练，单次长课有时可达七八小时”） | 咖啡因方案（5m）、专注与 GPS（5.7m）、租房训练（4.7m）仅入导航未展正文；`申加升`/`巴斯`/`萨洛门` 多变体误识待校对 |
| 182 | `luoyonghao:bili-bv1cfqubme2v`（杨笠） | MED | `:69`/`:100` 区分罗永浩自身“看到年轻支持者委屈而多做一点”与杨笠“牵挂支持者而多录两年”；`:143` 后补官方章节 `[01:52:12]` 回看“拍灯”事件；`:206` 更新实测 `aligned.json.gz`/`refined.json` 哈希 | `[01:57:02]–[02:00:20]` 存在 3m18s 未标点长段合并双方发言；省略多段 7–8m 支线；`杨笠`→`杨丽`、`童漠男`→`童爸男` 等专名待校对 |
| 183 | `svvector:bili-bv1smxjbieex`（程暨杨） | LOW | `:62` 去除未明言的对比表述；`:100` 还原仿真到现实的“力度、角度、重力或传感器处理延迟问题” | `README.md` `asr_artifacts.refined.sha256` 过期（`a5eef827...` vs 磁盘 `b2320412...`，留待后续专项 PR）；`[00:17:20]` Capex 分项和（$620B）与口述（$650B）有差异；`SRAM`→`astronaut` 待校对 |
| 184 | `yiqitietalk:10`（张唯雅） | LOW | `:65` 补充“训练与”赛后补给；`:89` 补充 `[00:23:18]`/`[00:50:41]`/`[00:52:20]` 锚点；`:132` 修正编辑记录引用 README 时间戳（`[01:09:58]` → `01:10:00`） | `张唯雅`/`吴向东`/`迈胜` 多种同音错识及 `Huberman`→`护边曼` 待校对 |
| 185 | `svvector:002`（Alan Du / M12） | LOW | `:45` “新增约八千亿美元收入” → “产生约八千亿美元总体营收” | `README.md` `asr_artifacts.refined.sha256` 过期（`4908f195...` vs 磁盘 `460cb909...`，留待后续专项 PR）；`Agent`→`A阵`、`Atlassian`→`了拉线` 等专名待校对 |

## 验证

- `uv run --no-sync python scripts/validate.py`
- `git diff --check`
