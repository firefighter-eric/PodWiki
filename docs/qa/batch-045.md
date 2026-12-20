# Gemini AI QA Audit — Batch 045 (Episodes 221–225 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 221–225. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 221 | `luoyonghao:005` | `shows/luoyonghao/episodes/005-zhou-hongyi` | `LOW` | Yes (5 edits) | Tightened `[00:37:46]`→`[00:37:36]`, added 3 `主题导航` segments (抖音涨粉、模型路由与开源学术飞轮、Manus/Monica), clarified `阅读边界` wording. |
| 222 | `whynottv:003` | `shows/whynottv/episodes/003-chen-tianqi` | `LOW` | Yes (3 edits) | Updated stale SHA-256 in `编辑记录` (`faa71039...`→`6192e39e...`), aligned `[00:39:03]`→`[00:41:11]` and `[02:06:51]`→`[02:06:26]`. |
| 223 | `luoyonghao:004` | `shows/luoyonghao/episodes/004-ren-ke` | `LOW` | Yes (1 edit) | Clarified `被周云鹏的经纪人听见` (not random audience member). |
| 224 | `luoyonghao:003` | `shows/luoyonghao/episodes/003-he-guangzhi` | `MED` | Yes (4 edits) | Fixed `同行`→`前同事` (2 places), `赛季中段`→`第一轮及前两期`, added 4 omitted `主题导航` segments. Logged `README.md` L161 wrong hometown (`苏北` vs `山东菏泽郓城`). |
| 225 | `zhangxiaojun:113` | `shows/zhangxiaojun/episodes/113-yang-zhilin` | `LOW` | Yes (3 edits) | Clarified `人类文明的放大器` attribution and `可能首个公开 Agentic 模型` hedge; added 3 `主题导航` entries. |

## Detailed Notes & Human-Review Backlog

### 1. `luoyonghao:005` (`005-zhou-hongyi`) — `LOW`
- **SHA-256**: Matches `README.md` (`57608034...f461`).
- **Notable ASR defects**: `罗永浩`→`罗文浩/龙浩`, `Yann LeCun`→`杨乐坤`, `智谱`→`质谱`, `Manus`→`Minus/Minas`, `Agent`→`A G/A君/A群`, `arXiv`→`A V A VIX`, `SSI`→`S S S L`, `Rokid`→`Rocket`, `3Q大战`→`三块大战`, `贾跃亭`→`假会计`. Speaker math slip at L943 (`0.99^10 ≈ 10%`, actually `~90.4%`).

### 2. `whynottv:003` (`003-chen-tianqi`) — `LOW`
- **Stale hash**: `summary.zh-CN.md` L199 had `faa71039...`, updated to `6192e39e...`.
- **Notable ASR defects**: Negation slip `[02:04:27]` `我会要当CEO`→`不要当CEO`; number drop `[01:15:40]` `一个月`→`十一个月`; `NOIP`→`NYP`, `Alex Krizhevsky`→`Alex Gajoski`, `Theano`→`Ciena`, `NVIDIA`→`有video`, `tax fraud`→`text fraud`, `MLPerf`→`mloperf`, `WebLLM/MLC`→`WebM/MOC`, `XGrammar`→`ask grammar`, `Claude Code`→`Cloud Code`.

### 3. `luoyonghao:004` (`004-ren-ke`) — `LOW`
- **SHA-256**: Matches `README.md` (`500cab65...d153`).
- **Repetition loop**: Lines 2543–2561 (`[03:25:41]`–`[03:25:47]`) repeat preceding 凤凰传奇 dialogue verbatim with 18 lines collapsed onto `[03:25:47]`.
- **Notable ASR defects**: `仁科`→`任科/人科`, `海丰`→`海风`, `捷胜`→`杰盛/节省`, `打口碟`→`打狗碟/打火唱片`, `《真还传》`→`《甄嬛传》`, `左小祖咒`→`左手诅咒`, `《县城记》`→`《相城记》`, `阿那亚`→`阿拉亚`, `《乐夏》`→`月下`.

### 4. `luoyonghao:003` (`003-he-guangzhi`) — `MED`
- **`README.md` factual discrepancy (L161)**: Publisher overview says `从苏北走向上海`, whereas in transcript `[01:14:28]–[01:14:42]` 何广智 states he is from **山东菏泽郓城** (left for follow-up metadata PR).
- **Notable ASR defects**: `何广智`→`广志/广州`, `周奇墨`→`期末/周清末`, `徐志胜`→`智胜/知胜`, `呼兰`→`护栏/胡兰`, `程璐`→`成路/成露`, `笑果`→`效果`, `开放麦`→`开方麦/开网漫`, `穷门`→`琼门`, `郓城`→`运城`, `领笑员`→`领香员/领导员`.

### 5. `zhangxiaojun:113` (`113-yang-zhilin`) — `LOW`
- **SHA-256**: Matches `README.md` (`817f91a0...294f`).
- **Notable ASR defects**: `Kimi`→`TikTok/Tini/Kimmy`, `植麟`→`志林` (L10), `Manus`→`Minus`, `Claude`→`Cloud`, `Muon`→`Miuon/Miu`, `SWE-bench`→`思维辨识/three bench`, `max logit`→`max logic`, `RL`→`I O/I L` (repeatedly across org section), `ARR`→`AI` (L500), negation slip at T:719 (`只要没往上爬`).
