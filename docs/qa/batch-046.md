# Gemini AI QA Audit — Batch 046 (Episodes 226–230 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 226–230. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 226 | `luoyonghao:002` | `shows/luoyonghao/episodes/002-he-xiaopeng` | `LOW` | Yes (2 edits) | Tightened `[01:00:24]`→`[00:59:59]` and aligned robotics anatomy phrasing `身体`→`脊椎`. |
| 227 | `luoyonghao:001` | `shows/luoyonghao/episodes/001-li-xiang` | `LOW` | Yes (4 edits) | Refined 2019→early 2020 financing crisis wording, tightened `[03:42:13]`→`[03:40:26]/[03:41:59]`, added 5 omitted `主题导航` segments (`500 万以内最好家用 SUV`, MEGA market, etc.). |
| 228 | `zhangxiaojun:111` | `shows/zhangxiaojun/episodes/111-li-yifan` | `MED` | Yes (5 edits) | Fixed 2× typo `攅`→`攒`, fixed `李斐`→`李斌`, filled 11.6m `主题导航` gap (`[02:01:46]`–`[02:13:19]`), updated stale `refined.json` SHA-256 & clarified `aligned.json.gz` hash. |
| 229 | `whynottv:002` | `shows/whynottv/episodes/002-hu-yuanming` | `LOW` | Yes (3 edits) | Updated stale SHA-256 in `编辑记录` (`0a5cf7a6...`→`67ea3d4c...`), expanded ASR note, added 4 `主题导航` entries. |
| 230 | `zhangxiaojun:110` | `shows/zhangxiaojun/episodes/110-zheng-boyuan` | `LOW` | Yes (1 edit) | Fixed missing space `Search Agent围绕`→`Search Agent 围绕`. |

## Detailed Notes & Human-Review Backlog

### 1. `luoyonghao:002` (`002-he-xiaopeng`) — `LOW`
- **SHA-256**: Matches `README.md` (`fd05b043...e0d`).
- **Omissions**: Brand naming (`[00:36:12]–[00:42:38]`), role models (`[01:29:44]–[01:36:40]`), flying-car CEO invite (`[01:42:10]–[01:46:36]`), `老实` vs `精明` (`[02:04:25]–[02:10:14]`), AGI pessimism (`[02:33:32]–[02:40:29]`).
- **Notable ASR defects**: `于永福`→`于有福`, `Nokia`→`Lokia`, `蔚小理`→`魏小李`, `王凤英`→`风音`, `晚点`→`小婉`, `锤子科技`→`垂直科技`, `船票`→`传票`, `机器人`→`基辰`, `脑科学`→`老科学`, `[00:08]` `就没有买`→`没有卖`, `[01:17]` `零七年`→`一七年`.

### 2. `luoyonghao:001` (`001-li-xiang`) — `LOW`
- **SHA-256**: Matches `README.md` (`356b980f...d40`).
- **Notable ASR defects**: `汽车之家`→`七家/七十家/汽车家`, `李想`→`理想/李林`, `蔚来`→`未来`, `MEGA`→`麦ga`, `钟睒睒`→`钟闪闪`, `CUDA`→`酷大`, `i8`→`艾巴`, `锤子科技`→`垂直科技`, `Macintosh`→`麦哲托什`.

### 3. `zhangxiaojun:111` (`111-li-yifan`) — `MED`
- **Lineage hashes**: `summary.zh-CN.md` L201 had stale `refined.json` (`6ed2dcb6...` vs actual `9bbb8b6e...`), and listed uncompressed `aligned.json` hash without `.gz` hash (`6f9ad845...`). Updated in place.
- **Notable ASR defects**: `禾赛`→`何赛/何塞/和赛`, `向少清`→`夏少清`, `孙恺`→`孙凯/松凯`, `Velodyne`→`VelaN/Barratt`, `RoboTaxi`→`罗伯塔自己`, `1550纳米`→`幺五零纳米`, `安全件`→`安全键`, `99.5%`→`95.5%` (`[01:17:59]`), `两百万美金`→`两万美金` (`[01:22:59]`).

### 4. `whynottv:002` (`002-hu-yuanming`) — `LOW`
- **Stale hash**: `summary.zh-CN.md` L202 had `0a5cf7a6...`, updated to `67ea3d4c...`.
- **Notable ASR defects**: `胡渊鸣`→`胡延明/胡彦明/岳明`, `Meshy`→`Mesh/Macy/Matchy`, `WhynotTV`→`Yonder TV`, `DiffTaichi`→`deep tech`, `ARR`→`AR`, `Gaussian Splatting`→`Gaussian Splitting`, `NeRF`→`Nerve`, `Jensen Huang`→`Johnson/丁森荒`, `Andrej Karpathy`→`Andric Parth`.

### 5. `zhangxiaojun:110` (`110-zheng-boyuan`) — `LOW`
- **SHA-256**: Matches `README.md` (`1a95a4b2...e43`).
- **Omissions**: Pretraining data rewriting (`[00:36:33]–[00:44:12]`), ChatGPT Agent reaction (`[00:19:06]–[00:24:17]`).
- **Notable ASR defects**: `Manus`→`Minus/Minas`, `Qwen3-Coder`→`Qwen Three Code/坤三Coder`, `Windsurf`→`WinSurf/WeSearch`, `Claude`→`cloud`, `Kimi`→`TikTok`, `MuonClip`→`Moon Clip`, `BrowseComp`→`browser camp`, `Mind2Web`→`Man to Up`, `verifiable reward`→`Referral Reward`, `multi-agent`→`茅台 agent`.
