# Gemini AI QA Audit — Batch 041 (Episodes 201–205 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 201–205. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 201 | `yiqitietalk:3` | `shows/yiqitietalk/episodes/3-zhang-deshun` | `MED` | Yes (3 edits) | Clarified noon-nap cue, removed duplicate `[00:19:18]`, fixed false editorial claim that `张德顺` was misrecognized as `张德胜` (0 hits; actual errors are `顺子`→`孙子` etc.). |
| 202 | `luoyonghao:017` | `shows/luoyonghao/episodes/017-liu-zhenyun` | `MED` | Yes (3 edits) | Cleaned line 3 disclaimer wording, added `[03:45:59]`, updated stale `aligned.json.gz` & `refined.json` SHA-256 lineage in `编辑记录`. |
| 203 | `yiqitietalk:2` | `shows/yiqitietalk/episodes/2-li-jian` | `MED` | Yes (4 edits) | Replaced off-topic `[00:37:41]`→`[00:37:00]`; fixed 3 speaker-attribution conflations (吴向东 vs 李健). |
| 204 | `luoyonghao:016` | `shows/luoyonghao/episodes/016-chen-mian` | `LOW` | Yes (3 edits) | Updated stale `aligned.json.gz` & `refined.json` SHA-256 hashes in `编辑记录`, refined 360 full-time PM phrasing, added 2 `主题导航` entries (`[02:33:55]`, `[02:38:24]`). |
| 205 | `zhangxiaojun:129` | `shows/zhangxiaojun/episodes/129-zhang-peng` | `LOW` | Yes (2 edits) | Added explicit DeepSeek timing for scaling back To C promotion and `[01:59:09]` anchor. |

## Detailed Notes & Human-Review Backlog

### 1. `yiqitietalk:3` (`3-zhang-deshun`) — `MED`
- **SHA-256**: Matches `README.md` (`b15fb41b...af2937`). `asr_artifacts.refined` has no `sha256` field.
- **Omissions**: `00:41:10–00:58:33` (~17m marriage, `董老师` support, RenShou Half vs weddings; only nav `[00:41:44]`), `00:24:15–00:28:11` (~4m Yunnan camp life), `00:19:39–00:21:22` (overtraining hematuria example).
- **Metadata/ASR notes**: Co-host `Sir毅` (`跑友大爆炸`, L3) missing from `README.md` `participants`. ASR defects: `顺子/顺老板`→`孙子/孙老板`, `仁寿半马`→`人寿办马`, `HRV`→`HRB`, `呈贡`→`陈供`/`成功`, `会泽`→`惠泽`, `全运会`→`全会`, `完不了赛`→`玩不了赛`.

### 2. `luoyonghao:017` (`017-liu-zhenyun`) — `MED`
- **Lineage hashes**: `summary.zh-CN.md` line 118 had stale `aligned.json.gz` (`43d6fb26...` vs actual `694a4618...`) and `refined.json` (`2abe5d5b...` vs actual `504cf52c...`). Updated in place. `transcript.zh-CN.md` and `raw.json` match.
- **Omissions**: `[01:47:30]–[01:54:40]` (~7.2m, peers & 500–600B micro-drama market), `[02:18:30]–[02:42:00]` (~23.5m folded into 1 nav line), `[02:44:49]–[02:57:00]` (~12m Beijing directions & accent shame), `[03:46:40]–[03:54:50]` (~8.2m story vs literature), `[04:06:16]–[04:14:34]` (~8.3m writer gatherings).
- **Notable ASR defects**: `饿成那样了`→`恶成那样了`, `一个馍`→`一个模型`, `排长挠我` (`[03:39:58]`), `延津`→`眼睛`/`盐津`, `《离骚》`→`李骚`, `张玮玮和郭龙`→`张伟伟和国龙`, `《塔铺》`→`塔布`, `苏童`→`舒同`, `《咸的玩笑》`→`闲在万窍`/`现在玩笑`, `新乡`→`新疆`, `王朔`→`王硕`, `乞力马扎罗的雪`→`千里马扎罗山上的雪`.

### 3. `yiqitietalk:2` (`2-li-jian`) — `MED`
- **SHA-256**: Matches `README.md` (`1ef67724...24d8`). `asr_artifacts.refined` has no `sha256` field.
- **Metadata/Participants**: Co-host `孙一`（跑野大爆炸）omitted from `README.md` `participants`.
- **Omissions**: `[00:31:02]–[00:35:14]` (2020 Nanjing cramp controversy), `[00:52:40]–[00:56:09]` (awkward media questions), `[01:04:21]–[01:10:16]` (2:14 self-positioning & “发好人卡”), `[01:13:26]–[01:20:41]` (gratitude & long-video legacy).
- **Notable ASR defects**: `跑野大爆炸`→`跑友大爆炸`, `李健`→`李建`, `昂跑`→`安跑`/`熬跑`, `呈贡`→`成功`/`陈国`, `氮舱/高压氧舱`→`蛋仓/高压养仓`, `出场费`→`腰间肥`, `PB/话痨`→`P P/画劳`, `I人/E人`→`矮人/艺人`, `LSD`→`S D`. High-impact race times (`十二分四十多秒`→likely 13:4x; `二二零`→likely `2:10`).

### 4. `luoyonghao:016` (`016-chen-mian`) — `LOW`
- **Lineage hashes**: `summary.zh-CN.md` line 154 had stale `aligned.json.gz` (`626cdd13...` vs actual `7140cdc8...`) and `refined.json` (`8829ac96...` vs actual `ddbfefa7...`). Updated in place. `transcript.zh-CN.md` and `raw.json` match.
- **Omissions**: Added `[02:33:55]` (Lovart DAU/cash-flow caveat) and `[02:38:24]` (Luo’s accelerator tangent) to `主题导航`.
- **Notable ASR defects**: `Lovart`→`Lavert`/`Lavaert`/`老伴儿` etc., `LiblibAI`→`利不利`/`leap leap`, `每日优鲜`→`每日优先`/`每日签`, `ofo`→`OPPO`, `Manus`→`Mars`, `《真还传》`→`《甄嬛传》`, `李泽湘`→`李志香`, `剪映`→`剪影`/`检验`, `social`→`搜索`, missing recommended guest names at `[03:41:37]`–`[03:43:32]`.

### 5. `zhangxiaojun:129` (`129-zhang-peng`) — `LOW`
- **SHA-256**: Matches `README.md` (`e2992a77...bbdd`). `refined.json` not pinned in `README.md`.
- **Omissions**: `[00:47:38]–[00:57:14]` (~9.5m 百模大战 & L0/L1/L2 vertical-model debate), `[01:05:40]–[01:10:13]` (headcount 200→400→800+ & peer evals), `[01:37:42]–[01:41:27]` (主权 AI/智力平权), `[01:56:45]–[02:02:08]` (DeepSeek timing & boring/engineering culture), `[02:18:20]–[02:23:35]` (3 personal stories).
- **Notable ASR defects**: `智谱`→`质谱`/`知谱`, `AMiner`→`MINA`, `GLM`→`GM`/`GGM`, `ChatGLM`→`ChatGEM`, `MaaS`→`MARS`/`Mass`, `SLIME`→`SLAM`, `张钹院士`→`张鹏院士` (collides with guest name!), `唐杰`→`唐江`, `杨植麟`→`志凌`/`杨志林`, `Windsurf`/`Cerebras`→`WinServ`/`Servas`, `The Bitter Lesson`→`The Better Lesson`.
