# Gemini AI QA Audit — Batch 040 (Episodes 196–200 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 196–200. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 196 | `yiqitietalk:5` | `shows/yiqitietalk/episodes/5-yao-miao` | `LOW` | Yes (5 edits) | Fixed `[00:31:22]`→`[00:31:01] [00:31:17]`, added `[00:59:19]`, replaced wrong-topic `[00:51:04]`→`[00:51:56] [00:54:05]`, attributed Kenya rehab/medical limits to 吴向东, updated `主题导航` `- [00:31:01]`. |
| 197 | `whynottv:004` | `shows/whynottv/episodes/004-weng-jiayi` | `LOW` | Yes (5 edits) | Added `[00:55:08]`, removed unverified `、工具调用`, updated `[00:58:22]`→`[00:58:37] [01:02:07]`, refined `WebGPT 之后的浏览任务`, updated `主题导航` `- [00:16:19]`. |
| 198 | `luoyonghao:018` | `shows/luoyonghao/episodes/018-jiang-qiming-shuang-xuetao` | `LOW` | Yes (3 edits) | Added two omitted publisher-chapter segments to `主题导航` (`[01:09:35]` 手语学习, `[02:17:11]` 外形讨论与黑帮片类型); updated `aligned.json.gz` & `refined.json` SHA-256 lineage in `编辑记录`. |
| 199 | `zhangxiaojun:131` | `shows/zhangxiaojun/episodes/131-yin-qi` | `LOW` | Yes (3 edits) | Added `[01:30:02]` for “坐冷板凳”, aligned “一年内落地”→“一年内构建出来”, added `[00:35:53]` for unconverged robot form factor. |
| 200 | `yiqitietalk:4` | `shows/yiqitietalk/episodes/4-jia-e-ren-jia` | `MED` | Yes (4 edits) | Fixed speaker attribution (吴向东 vs 贾俄仁加) on physiological indicators/body feel & management cost examples; removed duplicate `[01:01:53]` and `[00:05:46]`. |

## Detailed Notes & Human-Review Backlog

### 1. `yiqitietalk:5` (`5-yao-miao`) — `LOW`
- **Omissions**: 6m 九帅 cameo (`[01:01:40]`–`[01:07:55]`).
- **Metadata note**: Spoken intro says `第四期` vs publisher metadata `5`.
- **Reader-facing hygiene**: Clean.

### 2. `whynottv:004` (`004-weng-jiayi`) — `LOW`
- **Notable ASR defects**: Likely digit error `[01:24:20]` `二四年八月`→`二二年八月`; `需要 token` likely `需要 tool call` (verify audio).
- **Reader-facing hygiene**: Clean.

### 3. `luoyonghao:018` (`018-jiang-qiming-shuang-xuetao`) — `LOW`
- **Lineage hashes**: `summary.zh-CN.md` line 126 previously listed decompressed `aligned` hash (`21bf1528...`) instead of `.gz` hash (`99a2d04d...`) and stale `refined.json` hash (`f1221fcb...` vs actual `9d0fc4eb...`). Updated in place. `transcript.zh-CN.md` and `raw.json` match.
- **Additional omissions**: `[00:33:07]–[00:37:05]` (Li Xueqin stand-up & NE dialect), `[01:28:28]–[01:35:02]` (front-row theater awkwardness & “瞟台”), `[01:20:07]–[01:23:28]` (Luo’s VHS memories).
- **Additional ASR typos**: `《飞鸭》`→《飞行家》, `沈佳宇`→神奇阿宇, `丹尼戴刘易斯`→丹尼尔·戴-刘易斯, `普通国人`→普通工人, `示威`→式微, `《中山花城》《收获》`→《钟山》《花城》《收获》, `《冻疯狂冻城》`→疑似《疯狂动物城》, `歪马送酒` vs `外卖送酒`.

### 4. `zhangxiaojun:131` (`131-yin-qi`) — `LOW`
- **SHA-256**: Matches `README.md` (`9a21b117...`). `asr_artifacts.refined` has no `sha256` field.
- **Omissions**: `[00:40:00]–[00:43:51]` (Coding/Chatbot unattractiveness for Chinese startups), `[01:24:01]–[01:34:10]` (AI 1.0 四小龙 vs 幻方, 旷视 alumni, 朱啸虎 critique; ~19m nav gap `01:17:39`→`01:37:04`), `[00:48:25]–[00:51:32]` (智驾 Tier 1 endgame), `[01:40:26]–[01:41:57]` (To B ≈ To G).
- **Notable ASR defects**: `Waymo`→`威马` (`line 429`), `On Intelligence`→`《Unintelligence》` (`line 103`), `印奇`→`应奇`/`运气`, `阶跃星辰`→`接月`/`杰越`/`节约` etc., `旷视`→`旷世`, `幻方`→`换方`, `具身智能`→`巨声`/`巨深`, `VLA`→`V L E`, `scaling law`→`skin落`, `vibe coding`→`web coding`, `应届毕业生`→`硬件毕业生`.
- **Potential negation slip**: `[00:24:12]` `Gemini Flash其实也证明，就说其实肯定参数量越大越好啊` (contradicts preceding sentence); `[01:49:29]` `所以现在进不算早，进的太早。`

### 5. `yiqitietalk:4` (`4-jia-e-ren-jia`) — `MED`
- **SHA-256**: Matches `README.md` and `summary.zh-CN.md` (`35f876c0...`). `asr_artifacts` omits per-artifact `sha256`.
- **Omissions**: `[00:37:07]–[00:45:45]` (~8.5m, fatherhood & 体制内 vs 体制外 trade-offs), `[00:26:41]–[00:36:57]` (~10m, Kenya talent/competition & training takeaways), `[00:05:11]–[00:10:45]` (~5.5m, Boston 2:10:20 & Berlin DNF overtraining specifics), `[01:08:45]–[01:11:22]` (investments & 2010 gold mining).
- **Notable ASR defects**: `贾俄仁加`→`贾人家`/`假人家`/`贾鹅`, `管油胜`→`管永生`, `大迫杰`→`大伯姐`/`大伯杰`, `贝克勒`→`贝克特`, `伊滕`→`伊藤`/`伊坦`, `埃尔多雷特`→`阿尔多利特`, `瓦伦西亚`→`瓦隆西亚`, `法特莱克跑`→`法拉利克跑`, `柏林`→`伯利`/`博的`, `东羚`→`东林`/`多林`, `UTMB`→`U2M B`.
